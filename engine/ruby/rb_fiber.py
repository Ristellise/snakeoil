"""Ruby ``Fiber`` class — cooperative coroutines via OS threads.

Per ``.tmp/rgss/sc_fiber.html`` Ruby 1.9's ``Fiber`` is a non-preemptive
lightweight thread (coroutine / semicoroutine).  ``Fiber.new { |*args| ... }``
creates a fiber whose block does not run yet; ``fiber.resume(*args)`` switches
into it; ``Fiber.yield(*args)`` switches back to the parent (the caller of
``resume``).

Implementation: one daemon OS thread per *started* fiber + two
``threading.Event``s for the baton-pass handoff.  The OS preserves each
fiber's call stack, so ``Fiber.yield`` works at any call depth — the decisive
property, since the game yields ~5 frames deep behind dynamic
``send("command_#{code}")`` dispatch.

Key lifecycle guarantees:
- **Lazy thread creation**: ``Fiber.new`` does not spawn an OS thread until the
  first ``resume()``.  RGSS3's ``Game_Interpreter#command_117`` calls
  ``child.setup(...)`` (creating a fiber) and then runs ``child.run`` directly
  without ever resuming it; lazy creation ensures never-resumed fibers cost
  zero threads and zero live-cap slots.
- **Automatic cleanup of abandoned suspended fibers**: the worker thread holds
  only a detached ``_FiberState`` (no strong reference to the ``Fiber``
  wrapper).  When an abandoned ``Fiber`` is garbage-collected, a
  ``weakref.finalize`` hook wakes its parked thread with ``_FiberAbandoned``
  so it unwinds and exits cleanly.
"""

from __future__ import annotations

import gc
import sys
import threading
import weakref
from typing import Any

from .metaprogramming import RubyObject

#: Engine policy: maximum simultaneous live (started) fibers.
CAP = 256

_live_lock = threading.Lock()
_live_count = 0
_current_state: _FiberState | None = None


class FiberError(Exception):
    """Ruby ``FiberError`` — raised on fiber misuse (dead/running/root yield)."""


class _FiberAbandoned(BaseException):
    """Internal control-flow signal waking a parked thread whose Fiber was GC'd."""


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


class _FiberState:
    """Detached runtime state shared between a ``Fiber`` and its OS thread.

    Kept separate from ``Fiber`` so the running thread (anchored in
    ``threading._active``) never holds a strong reference to ``Fiber`` itself.
    """

    __slots__ = (
        "block",
        "resume_event",
        "yield_event",
        "alive",
        "running",
        "cancelled",
        "resume_value",
        "yield_value",
        "exception",
        "thread",
    )

    def __init__(self, block: Any) -> None:
        self.block = block
        self.resume_event = threading.Event()
        self.yield_event = threading.Event()
        self.alive = True
        self.running = False
        self.cancelled = False
        self.resume_value: tuple = ()
        self.yield_value: tuple = ()
        self.exception: tuple | None = None
        self.thread: threading.Thread | None = None


def _cancel_state(state: _FiberState) -> None:
    """Finalizer callback: wake a parked fiber thread so it exits cleanly."""
    if state.alive and state.thread is not None:
        state.cancelled = True
        state.resume_event.set()


def _run_fiber(state: _FiberState) -> None:
    """Worker thread entry point — run the fiber block until completion or GC."""
    state.resume_event.wait()
    state.resume_event.clear()
    result: Any = None
    abandoned = False
    try:
        if state.cancelled:
            abandoned = True
        else:
            result = state.block(*state.resume_value)
    except _FiberAbandoned:
        abandoned = True
    except BaseException:
        state.exception = sys.exc_info()
    finally:
        state.alive = False
        state.block = None
        global _live_count
        with _live_lock:
            _live_count -= 1
        if not abandoned and state.exception is None:
            state.yield_value = (result,)
        state.yield_event.set()


class Fiber(RubyObject):
    """Ruby ``Fiber`` — cooperative coroutine backed by a lazy daemon OS thread."""

    def __init__(self, block: Any) -> None:
        self._state = _FiberState(block)
        self._thread: threading.Thread | None = None
        self._finalizer: weakref.finalize | None = None

    def _ensure_started(self) -> None:
        """Spawn the backing OS thread on first ``resume()``."""
        state = self._state
        if state.thread is not None:
            return

        global _live_count
        with _live_lock:
            if _live_count >= CAP:
                # Reclaim any cyclic garbage / abandoned fibers before failing
                pass
            else:
                _live_count += 1
                started = True
        if not locals().get("started"):
            gc.collect()
            # Give newly woken abandoned threads a brief moment to decrement
            for _ in range(20):
                with _live_lock:
                    if _live_count < CAP:
                        _live_count += 1
                        break
                threading.Event().wait(0.005)
            else:
                raise FiberError(
                    f"live fiber cap exceeded: {_live_count} (engine limit {CAP})"
                )

        t = threading.Thread(target=_run_fiber, args=(state,), daemon=True)
        state.thread = t
        self._thread = t
        self._finalizer = weakref.finalize(self, _cancel_state, state)
        t.start()

    # -- public API --------------------------------------------------------

    def resume(self, *args: Any) -> Any:
        """``fiber.resume(*args)`` — switch into the fiber.

        ``args`` become the block params (first resume) or the return value of
        the ``Fiber.yield`` that paused it (later resumes).  Returns the value
        passed to the next ``Fiber.yield``, or the block's final value.
        """
        state = self._state
        if not state.alive:
            raise FiberError("dead fiber called")
        if state.running:
            raise FiberError("double resume")

        self._ensure_started()

        global _current_state
        parent = _current_state
        _current_state = state
        state.running = True
        state.resume_value = args
        state.resume_event.set()
        state.yield_event.wait()
        state.yield_event.clear()
        _current_state = parent
        state.running = False

        if not state.alive and state.thread is not None:
            state.thread.join(timeout=0.1)

        if state.exception is not None:
            exc = state.exception
            state.exception = None
            raise exc[1].with_traceback(exc[2])
        return _pack(state.yield_value)

    @classmethod
    def yield_(cls, *args: Any) -> Any:
        """``Fiber.yield(*args)`` — switch back to the parent fiber.

        ``args`` become the return value of ``resume`` on the parent.  The next
        ``resume``'s args become the return value of this ``yield``.
        """
        global _current_state
        state = _current_state
        if state is None:
            raise FiberError("can't yield from root fiber")
        state.yield_value = args
        state.yield_event.set()
        state.resume_event.wait()
        state.resume_event.clear()
        if state.cancelled:
            raise _FiberAbandoned()
        _current_state = state
        return _pack(state.resume_value)

    def alive(self) -> bool:
        """``fiber.alive?`` — whether the fiber's block has not yet finished."""
        return self._state.alive
