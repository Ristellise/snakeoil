"""RGSS3 Audio module — BGM/BGS/ME/SE playback via Urusai (SoLoud).

Maps the four RGSS3 audio channels onto a single ``urusai.Soloud`` mixer:

- **BGM** (background music) → looping ``WavStream`` (supports Ogg Vorbis
  ``LOOPSTART`` / ``LOOPLENGTH`` tags, real-time pitch, seeking, and fadeout).
- **BGS** (background sound) → looping ``WavStream`` (independent of BGM, with
  pitch, seeking, and fadeout).
- **ME**  (musical effect)   → one-shot ``WavStream`` that pauses BGM while
  playing and auto-resumes BGM on completion (checked per frame in ``update``).
- **SE**  (sound effect)     → cached ``Wav`` buffers with polyphonic playback,
  real-time pitch, and short-window same-SE debouncing per the RGSS3 spec.

Audio files are resolved in RGSS3 priority order: loose game/RTP files first,
then decrypted in-memory from ``Game.rgss3a`` via ``load_mem``. File extensions
may be omitted (tries ``.ogg``, ``.mp3``, ``.wav``, ``.flac``).
"""

from __future__ import annotations

import atexit
import os
import sys
import time

from urusai import Soloud, Wav, WavStream

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: Master volume in decibels (attenuation from full).
#: -6 dB ≈ 50% linear amplitude, applied globally via ``set_global_volume``.
_MASTER_VOLUME_DB = -6.0

#: RGSS3 playback position unit (sample frames per second).
_RGSS_SAMPLE_RATE = 44100.0

#: Minimum interval between identical SE plays (RGSS3 anti-choppy filter).
_SE_DEBOUNCE_SEC = 0.015

#: Maximum number of decoded SE ``Wav`` buffers retained in memory.
_SE_CACHE_LIMIT = 128

#: File extensions to try when the given filename has no extension.
_AUDIO_EXTENSIONS = (".ogg", ".mp3", ".wav", ".flac")
_UNSUPPORTED_EXTENSIONS = (".mid", ".midi")


# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------

_initialized: bool = False
_atexit_registered: bool = False
_soloud: Soloud | None = None

# Currently playing BGM.
_bgm_stream: WavStream | None = None
_bgm_handle: int = 0
_bgm_key: str | None = None
_bgm_volume: float = 1.0
_bgm_paused_for_me: bool = False

# Currently playing BGS.
_bgs_stream: WavStream | None = None
_bgs_handle: int = 0
_bgs_key: str | None = None
_bgs_volume: float = 0.8

# Currently playing ME.
_me_stream: WavStream | None = None
_me_handle: int = 0

# Streams currently fading out: list of (voice_handle, WavStream) reaped once done.
_fading_streams: list[tuple[int, WavStream]] = []

# Cached SE buffers: {cache_key: Wav}
_se_cache: dict[str, Wav] = {}
_se_last_play: dict[str, float] = {}

# Unsupported-format files already warned about.
_warned_unsupported: set[str] = set()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _search_paths() -> list[str]:
    """Directories to search for loose audio files — CWD + game directory."""
    from engine.rgss import archive

    game_dir = archive.get_game_dir()
    return ["", game_dir] if game_dir else [""]


def _db_to_linear(db: float) -> float:
    """Convert decibels to linear amplitude multiplier (-6 dB ≈ 0.5)."""
    return 10.0 ** (db / 20.0)


def _clamp_volume(volume: int | float | None) -> float:
    """Map RGSS3 volume (0–100) to linear SoLoud gain (0.0–1.0)."""
    v = 100.0 if volume is None else float(volume)
    if v <= 0.0:
        return 0.0
    return min(1.0, v / 100.0)


def _clamp_pitch(pitch: int | float | None) -> float:
    """Map RGSS3 pitch percentage (typically 50–150) to playback speed ratio."""
    p = 100.0 if pitch is None else float(pitch)
    return max(0.1, min(4.0, p / 100.0))


def _resolve_asset(filename: str) -> tuple[str, str | None, bytes | None] | None:
    """Locate *filename* as a loose file or an in-archive entry.

    Returns ``(cache_key, loose_path, archive_bytes)`` or ``None`` if missing.
    """
    from engine.rgss import archive

    name = str(filename).replace("\\", "/")
    if not name:
        return None

    _, ext = os.path.splitext(name)
    candidates = (name,) if ext else tuple(name + e for e in _AUDIO_EXTENSIONS)

    # 1. Loose files (game dir, RTP dir, CWD) take priority over archive entries.
    for cand in candidates:
        loose = archive.resolve_loose(cand)
        if loose is not None:
            return (loose, loose, None)
        for prefix in _search_paths():
            path = os.path.join(prefix, cand) if prefix else cand
            if os.path.isfile(path):
                return (path, path, None)

    # 2. Encrypted .rgss3a archive entry.
    for cand in candidates:
        data = archive.read(cand)
        if data is not None:
            return (f"archive:{cand.lower()}", None, data)

    # 3. Check for MIDI (not synthesized by SoLoud) so we log a clear once-only note.
    midi_cands = (name,) if ext.lower() in _UNSUPPORTED_EXTENSIONS else tuple(
        name + e for e in _UNSUPPORTED_EXTENSIONS
    )
    for cand in midi_cands:
        if archive.resolve_loose(cand) is not None or archive.contains(cand):
            key = cand.lower()
            if key not in _warned_unsupported:
                _warned_unsupported.add(key)
                print(
                    f"[Audio] Skipping unsupported MIDI asset: {cand}",
                    file=sys.stderr,
                )
            return None

    archive.log_missing_asset("audio", name)
    return None


def _load_stream(filename: str) -> tuple[str, WavStream] | None:
    """Load *filename* into a new ``WavStream`` from disk or archive memory."""
    resolved = _resolve_asset(filename)
    if resolved is None:
        return None
    key, path, data = resolved
    stream = WavStream()
    if path is not None:
        # Load compressed file into RAM once so the real-time audio thread never
        # stalls on disk I/O while scripts preload textures from disk/archive.
        err = stream.load_to_mem(path)
    else:
        assert data is not None
        err = stream.load_mem(data, len(data), True, False)
    if err != 0:
        stream.close()
        print(
            f"[Audio] Failed to load stream {filename!r} (code {err})",
            file=sys.stderr,
        )
        return None
    return (key, stream)


def _load_wav(filename: str) -> tuple[str, Wav] | None:
    """Load (or retrieve cached) ``Wav`` for SE playback."""
    resolved = _resolve_asset(filename)
    if resolved is None:
        return None
    key, path, data = resolved
    cached = _se_cache.get(key)
    if cached is not None:
        return (key, cached)

    wav = Wav()
    if path is not None:
        err = wav.load(path)
    else:
        assert data is not None
        err = wav.load_mem(data, len(data), True, False)
    if err != 0:
        wav.close()
        print(
            f"[Audio] Failed to load SE {filename!r} (code {err})",
            file=sys.stderr,
        )
        return None

    # Evict oldest cached SE if cache exceeds cap (only when idle).
    if len(_se_cache) >= _SE_CACHE_LIMIT and _soloud is not None:
        oldest_key = next(iter(_se_cache))
        oldest_wav = _se_cache.pop(oldest_key)
        _soloud.stop_audio_source(oldest_wav)
        oldest_wav.close()

    _se_cache[key] = wav
    return (key, wav)


def _retire_stream(handle: int, stream: WavStream | None) -> None:
    """Stop *handle* and immediately close *stream*."""
    if _soloud is not None and handle:
        _soloud.stop(handle)
    if stream is not None:
        stream.close()


def _reap_fading_streams() -> None:
    """Free any fading ``WavStream`` objects whose voices have finished."""
    if _soloud is None or not _fading_streams:
        return
    still_active: list[tuple[int, WavStream]] = []
    for handle, stream in _fading_streams:
        if _soloud.is_valid_voice_handle(handle):
            still_active.append((handle, stream))
        else:
            stream.close()
    _fading_streams[:] = still_active


def _resume_bgm_after_me(fade_in_sec: float = 0.5) -> None:
    """Resume BGM that was paused for an ME."""
    global _bgm_paused_for_me
    if not _bgm_paused_for_me:
        return
    _bgm_paused_for_me = False
    if _soloud is None or not _bgm_handle:
        return
    if not _soloud.is_valid_voice_handle(_bgm_handle):
        return
    if fade_in_sec > 0.0 and _bgm_volume > 0.0:
        _soloud.set_volume(_bgm_handle, 0.0)
        _soloud.set_pause(_bgm_handle, 0)
        _soloud.fade_volume(_bgm_handle, _bgm_volume, fade_in_sec)
    else:
        _soloud.set_volume(_bgm_handle, _bgm_volume)
        _soloud.set_pause(_bgm_handle, 0)


# ---------------------------------------------------------------------------
# Initialization / Lifecycle
# ---------------------------------------------------------------------------

def init() -> None:
    """Initialize Urusai (SoLoud). Called once at engine startup."""
    global _initialized, _atexit_registered, _soloud
    if _initialized:
        return

    sl = Soloud()
    driver_env = os.environ.get("SDL_AUDIODRIVER", "").strip().lower()
    want_null = driver_env in ("dummy", "null")

    backend = Soloud.NULLDRIVER if want_null else Soloud.AUTO
    err = sl.init(Soloud.CLIP_ROUNDOFF, backend, 48000)
    if err != 0 and backend != Soloud.NULLDRIVER:
        print(
            f"[Audio] Urusai audio init failed (code {err}); falling back to null driver",
            file=sys.stderr,
        )
        err = sl.init(Soloud.CLIP_ROUNDOFF, Soloud.NULLDRIVER, 48000)

    if err != 0:
        print(f"[Audio] Urusai init failed (code {err})", file=sys.stderr)
        sl.close()
        return

    sl.set_main_resampler(Soloud.RESAMPLER_CATMULLROM)
    sl.set_global_volume(_db_to_linear(_MASTER_VOLUME_DB))
    _soloud = sl
    _initialized = True

    if not _atexit_registered:
        atexit.register(shutdown)
        _atexit_registered = True


def update() -> None:
    """Per-frame housekeeping: ME → BGM auto-resume and fading stream cleanup."""
    global _me_stream, _me_handle
    if not _initialized or _soloud is None:
        return

    if _me_handle and not _soloud.is_valid_voice_handle(_me_handle):
        _me_handle = 0
        if _me_stream is not None:
            _me_stream.close()
            _me_stream = None
        _resume_bgm_after_me(fade_in_sec=0.5)

    if _fading_streams:
        _reap_fading_streams()


def shutdown() -> None:
    """Shut down Urusai and release all audio streams and buffers."""
    global _initialized, _soloud
    global _bgm_stream, _bgm_handle, _bgm_key, _bgm_paused_for_me
    global _bgs_stream, _bgs_handle, _bgs_key
    global _me_stream, _me_handle

    if not _initialized or _soloud is None:
        return

    _soloud.stop_all()

    if _bgm_stream is not None:
        _bgm_stream.close()
        _bgm_stream = None
    _bgm_handle = 0
    _bgm_key = None
    _bgm_paused_for_me = False

    if _bgs_stream is not None:
        _bgs_stream.close()
        _bgs_stream = None
    _bgs_handle = 0
    _bgs_key = None

    if _me_stream is not None:
        _me_stream.close()
        _me_stream = None
    _me_handle = 0

    for _, stream in _fading_streams:
        stream.close()
    _fading_streams.clear()

    for wav in _se_cache.values():
        wav.close()
    _se_cache.clear()
    _se_last_play.clear()

    _soloud.deinit()
    _soloud.close()
    _soloud = None
    _initialized = False


# ---------------------------------------------------------------------------
# BGM (background music)
# ---------------------------------------------------------------------------

def bgm_play(name: str, volume: int = 100, pitch: int = 100, pos: int = 0) -> None:
    """Start BGM playback. *name* is a path like ``"Audio/BGM/Theme1"``."""
    global _bgm_stream, _bgm_handle, _bgm_key, _bgm_volume, _bgm_paused_for_me
    if not _initialized or _soloud is None:
        return

    if not name:
        bgm_stop()
        return

    vol = _clamp_volume(volume)
    spd = _clamp_pitch(pitch)
    start_pos = int(pos) if pos else 0

    # If the exact same track is already playing (and no explicit seek), smoothly
    # update volume/pitch without restarting from the beginning (RGSS3 behavior).
    if (
        start_pos <= 0
        and _bgm_key is not None
        and _bgm_handle
        and _soloud.is_valid_voice_handle(_bgm_handle)
    ):
        resolved = _resolve_asset(name)
        if resolved is not None and resolved[0] == _bgm_key:
            _bgm_volume = vol
            if not _bgm_paused_for_me:
                _soloud.set_volume(_bgm_handle, vol)
            _soloud.set_relative_play_speed(_bgm_handle, spd)
            return

    loaded = _load_stream(name)
    _retire_stream(_bgm_handle, _bgm_stream)
    _bgm_handle = 0
    _bgm_stream = None
    _bgm_key = None

    if loaded is None:
        _bgm_paused_for_me = False
        return

    key, stream = loaded
    stream.set_looping(1)
    stream.set_inaudible_behavior(1, 0)

    # Start paused so pitch and seek take effect cleanly before the first sample.
    handle = _soloud.play(stream, vol, 0.0, 1)
    _soloud.set_inaudible_behavior(handle, 1, 0)
    _soloud.set_relative_play_speed(handle, spd)
    if start_pos > 0:
        _soloud.seek(handle, start_pos / _RGSS_SAMPLE_RATE)

    _bgm_stream = stream
    _bgm_handle = handle
    _bgm_key = key
    _bgm_volume = vol

    # Keep paused if an ME is currently active; update() will resume it after ME.
    if _me_handle and _soloud.is_valid_voice_handle(_me_handle):
        _bgm_paused_for_me = True
    else:
        _bgm_paused_for_me = False
        _soloud.set_pause(handle, 0)


def bgm_stop() -> None:
    """Stop BGM playback."""
    global _bgm_stream, _bgm_handle, _bgm_key, _bgm_paused_for_me
    if not _initialized or _soloud is None:
        return
    _retire_stream(_bgm_handle, _bgm_stream)
    _bgm_handle = 0
    _bgm_stream = None
    _bgm_key = None
    _bgm_paused_for_me = False


def bgm_fade(time_ms: int) -> None:
    """Fade out BGM over *time_ms* milliseconds."""
    global _bgm_stream, _bgm_handle, _bgm_key, _bgm_paused_for_me
    if not _initialized or _soloud is None:
        return
    if not _bgm_handle or _bgm_stream is None:
        return
    secs = max(0.0, float(time_ms) / 1000.0)
    if secs <= 0.0 or _bgm_paused_for_me:
        bgm_stop()
        return
    _soloud.fade_volume(_bgm_handle, 0.0, secs)
    _soloud.schedule_stop(_bgm_handle, secs)
    _fading_streams.append((_bgm_handle, _bgm_stream))
    _bgm_handle = 0
    _bgm_stream = None
    _bgm_key = None
    _bgm_paused_for_me = False


def bgm_pos() -> int:
    """Get BGM playback position in RGSS3 sample frames (0 if stopped)."""
    if not _initialized or _soloud is None or not _bgm_handle:
        return 0
    if not _soloud.is_valid_voice_handle(_bgm_handle):
        return 0
    pos_sec = _soloud.get_stream_position(_bgm_handle)
    return max(0, int(pos_sec * _RGSS_SAMPLE_RATE))


# ---------------------------------------------------------------------------
# BGS (background sound)
# ---------------------------------------------------------------------------

def bgs_play(name: str, volume: int = 80, pitch: int = 100, pos: int = 0) -> None:
    """Start BGS playback."""
    global _bgs_stream, _bgs_handle, _bgs_key, _bgs_volume
    if not _initialized or _soloud is None:
        return

    if not name:
        bgs_stop()
        return

    vol = _clamp_volume(volume)
    spd = _clamp_pitch(pitch)
    start_pos = int(pos) if pos else 0

    if (
        start_pos <= 0
        and _bgs_key is not None
        and _bgs_handle
        and _soloud.is_valid_voice_handle(_bgs_handle)
    ):
        resolved = _resolve_asset(name)
        if resolved is not None and resolved[0] == _bgs_key:
            _bgs_volume = vol
            _soloud.set_volume(_bgs_handle, vol)
            _soloud.set_relative_play_speed(_bgs_handle, spd)
            return

    loaded = _load_stream(name)
    _retire_stream(_bgs_handle, _bgs_stream)
    _bgs_handle = 0
    _bgs_stream = None
    _bgs_key = None

    if loaded is None:
        return

    key, stream = loaded
    stream.set_looping(1)
    stream.set_inaudible_behavior(1, 0)

    handle = _soloud.play(stream, vol, 0.0, 1)
    _soloud.set_inaudible_behavior(handle, 1, 0)
    _soloud.set_relative_play_speed(handle, spd)
    if start_pos > 0:
        _soloud.seek(handle, start_pos / _RGSS_SAMPLE_RATE)
    _soloud.set_pause(handle, 0)

    _bgs_stream = stream
    _bgs_handle = handle
    _bgs_key = key
    _bgs_volume = vol


def bgs_stop() -> None:
    """Stop BGS playback."""
    global _bgs_stream, _bgs_handle, _bgs_key
    if not _initialized or _soloud is None:
        return
    _retire_stream(_bgs_handle, _bgs_stream)
    _bgs_handle = 0
    _bgs_stream = None
    _bgs_key = None


def bgs_fade(time_ms: int) -> None:
    """Fade out BGS over *time_ms* milliseconds."""
    global _bgs_stream, _bgs_handle, _bgs_key
    if not _initialized or _soloud is None:
        return
    if not _bgs_handle or _bgs_stream is None:
        return
    secs = max(0.0, float(time_ms) / 1000.0)
    if secs <= 0.0:
        bgs_stop()
        return
    _soloud.fade_volume(_bgs_handle, 0.0, secs)
    _soloud.schedule_stop(_bgs_handle, secs)
    _fading_streams.append((_bgs_handle, _bgs_stream))
    _bgs_handle = 0
    _bgs_stream = None
    _bgs_key = None


def bgs_pos() -> int:
    """Get BGS playback position in RGSS3 sample frames (0 if stopped)."""
    if not _initialized or _soloud is None or not _bgs_handle:
        return 0
    if not _soloud.is_valid_voice_handle(_bgs_handle):
        return 0
    pos_sec = _soloud.get_stream_position(_bgs_handle)
    return max(0, int(pos_sec * _RGSS_SAMPLE_RATE))


# ---------------------------------------------------------------------------
# ME (musical effect)
# ---------------------------------------------------------------------------

def me_play(name: str, volume: int = 100, pitch: int = 100) -> None:
    """Start ME playback. BGM is paused and auto-resumes when the ME finishes."""
    global _me_stream, _me_handle, _bgm_paused_for_me
    if not _initialized or _soloud is None:
        return

    # Stop any currently playing ME first.
    if _me_handle or _me_stream is not None:
        _retire_stream(_me_handle, _me_stream)
        _me_handle = 0
        _me_stream = None

    if not name:
        _resume_bgm_after_me(fade_in_sec=0.0)
        return

    loaded = _load_stream(name)
    if loaded is None:
        _resume_bgm_after_me(fade_in_sec=0.0)
        return

    _, stream = loaded
    stream.set_looping(0)

    # Pause BGM while the ME plays.
    if _bgm_handle and _soloud.is_valid_voice_handle(_bgm_handle) and not _bgm_paused_for_me:
        _soloud.set_pause(_bgm_handle, 1)
        _bgm_paused_for_me = True

    vol = _clamp_volume(volume)
    spd = _clamp_pitch(pitch)
    handle = _soloud.play(stream, vol, 0.0, 1)
    _soloud.set_relative_play_speed(handle, spd)
    _soloud.set_pause(handle, 0)

    _me_stream = stream
    _me_handle = handle


def me_stop() -> None:
    """Stop ME playback and resume BGM immediately."""
    global _me_stream, _me_handle
    if not _initialized or _soloud is None:
        return
    if _me_handle or _me_stream is not None:
        _retire_stream(_me_handle, _me_stream)
        _me_handle = 0
        _me_stream = None
    _resume_bgm_after_me(fade_in_sec=0.0)


def me_fade(time_ms: int) -> None:
    """Fade out ME over *time_ms* milliseconds (BGM resumes once done)."""
    if not _initialized or _soloud is None or not _me_handle:
        return
    secs = max(0.0, float(time_ms) / 1000.0)
    if secs <= 0.0:
        me_stop()
        return
    _soloud.fade_volume(_me_handle, 0.0, secs)
    _soloud.schedule_stop(_me_handle, secs)


# ---------------------------------------------------------------------------
# SE (sound effect)
# ---------------------------------------------------------------------------

def se_play(name: str, volume: int = 80, pitch: int = 100) -> None:
    """Play a sound effect with real-time pitch and rapid-repeat debouncing."""
    if not _initialized or _soloud is None or not name:
        return

    loaded = _load_wav(name)
    if loaded is None:
        return
    key, wav = loaded

    now = time.monotonic()
    if now - _se_last_play.get(key, 0.0) < _SE_DEBOUNCE_SEC:
        return
    _se_last_play[key] = now

    vol = _clamp_volume(volume)
    spd = _clamp_pitch(pitch)
    handle = _soloud.play(wav, vol, 0.0, 1)
    _soloud.set_relative_play_speed(handle, spd)
    _soloud.set_pause(handle, 0)


def se_stop() -> None:
    """Stop all active SE playback."""
    if not _initialized or _soloud is None:
        return
    for wav in _se_cache.values():
        _soloud.stop_audio_source(wav)


# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

def setup_midi() -> None:
    """Prepare MIDI playback (RGSS3 ``Audio.setup_midi`` — no-op under Urusai)."""
    pass
