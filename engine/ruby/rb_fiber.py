"""Ruby ``Fiber`` class — cooperative coroutines via OS threads.

Per ``.tmp/rgss/sc_fiber.html`` Ruby 1.9's ``Fiber`` is a non-preemptive
lightweight thread (coroutine / semicoroutine).  ``Fiber.new { |*args| ... }``
creates a fiber whose block does not run yet; ``fiber.resume(*args)`` switches
into it; ``Fiber.yield(*args)`` switches back to the parent (the caller of
``resume``).

Implementation: one daemon OS thread per fiber + two ``threading.Event``s
for the baton-pass handoff.  The OS preserves each fiber's call stack, so
``Fiber.yield`` works at any call depth — the decisive property, since the
game yields ~5 frames deep behind dynamic ``send("command_#{code}")``
dispatch.  Zero transpiler changes for the yield mechanism; the baton-pass
serializes execution to one thread at a time (see race-safety proof in
``todo/fiber-plan.md``).

The 256 live-fiber cap is **engine policy** (leak detection for abandoned
parked fibers), not a Ruby limit — Ruby has none.
"""

import sys
import threading
from typing import Any

from .metaprogramming import RubyObject

#: Engine policy: maximum simultaneous live fibers.  Hitting this always means
#: a leak (abandoned parked fibers), never legitimate game behavior.
CAP = 256

_live_lock = threading.Lock()
_live_count = 0
_current_fiber: "Fiber | None" = None


class FiberError(Exception):
    """Ruby ``FiberError`` — raised on fiber misuse (dead/running/root yield)."""


def _pack(args: tuple) -> Any:
    """Pack an args tuple into Ruby's multi-value return semantics.

    ``Fiber.yield()`` → ``nil``, ``Fiber.yield(x)`` → ``x``,
    ``Fiber.yield(x, y)`` → ``[x, y]``.  Same for ``resume``'s return.
    """
    if len(args) == 0:
        return None
    if len(args) == 1:
        return args[0]
    return args


class Fiber(RubyObject):
    """Ruby ``Fiber`` — cooperative coroutine backed by a daemon OS thread."""

    def __init__(self, block: Any) -> None:
        self._block = block
        self._resume_event = threading.Event()
        self._yield_event = threading.Event()
        self._alive = True
        self._running = False
        self._final_set = False
        self._resume_value: tuple = ()
        self._yield_value: tuple = ()
        self._exception: tuple | None = None

        global _live_count
        with _live_lock:
            if _live_count >= CAP:
                raise FiberError(
                    f"live fiber cap exceeded: {_live_count} (engine limit {CAP})"
                )
            _live_count += 1

        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    # -- thread body --------------------------------------------------------

    def _run(self) -> None:
        """Fiber thread body — wait for first resume, then run the block."""
        self._resume_event.wait()
        self._resume_event.clear()
        try:
            result = self._block(*self._resume_value)
        except BaseException:
            self._exception = sys.exc_info()
        finally:
            self._alive = False
            global _live_count
            with _live_lock:
                _live_count -= 1
            if self._exception is None:
                self._yield_value = (result,)
                self._final_set = True
            self._yield_event.set()

    # -- public API --------------------------------------------------------

    def resume(self, *args: Any) -> Any:
        """``fiber.resume(*args)`` — switch into the fiber.

        ``args`` become the block params (first resume) or the return value of
        the ``Fiber.yield`` that paused it (later resumes).  Returns the value
        passed to the next ``Fiber.yield``, or the block's final value.
        """
        if not self._alive:
            raise FiberError("dead fiber called")
        if self._running:
            raise FiberError("double resume")

        global _current_fiber
        parent = _current_fiber
        _current_fiber = self
        self._running = True
        self._resume_value = args
        self._resume_event.set()
        self._yield_event.wait()
        self._yield_event.clear()
        _current_fiber = parent
        self._running = False

        if self._exception is not None:
            exc = self._exception
            self._exception = None
            raise exc[1].with_traceback(exc[2])
        return _pack(self._yield_value)

    @classmethod
    def yield_(cls, *args: Any) -> Any:
        """``Fiber.yield(*args)`` — switch back to the parent fiber.

        ``args`` become the return value of ``resume`` on the parent.  The next
        ``resume``'s args become the return value of this ``yield``.
        """
        global _current_fiber
        f = _current_fiber
        if f is None:
            raise FiberError("can't yield from root fiber")
        f._yield_value = args
        f._yield_event.set()
        f._resume_event.wait()
        f._resume_event.clear()
        _current_fiber = f
        return _pack(f._resume_value)

    def alive(self) -> bool:
        """``fiber.alive?`` — whether the fiber's block has not yet finished."""
        return self._alive
