"""RGSS3 Audio module — real BGM/BGS/ME/SE playback via SDL_mixer.

Maps the four RGSS3 audio channels to SDL_mixer:

- **BGM** (background music) → music stream (``Mix_*Music``). One at a time.
- **BGS** (background sound) → a dedicated channel group. One at a time.
- **ME**  (musical effect)   → music stream with auto-resume of BGM.
- **SE**  (sound effect)     → chunk channels (up to 16 simultaneous).

File extensions may be omitted (RGSS3 spec). The engine searches for
``.ogg``, ``.mp3``, ``.wav``, ``.mid`` in that order.

Volume is 0–100 in RGSS3, mapped to 0–128 (``MIX_MAX_VOLUME``) for
SDL_mixer. A global master volume multiplier (default 0.5) scales all
output so the game doesn't blast at full volume.
"""

from __future__ import annotations

import os
from typing import Any

import ctypes
import sdl2
from sdl2 import sdlmixer as _mix

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

#: SDL_mixer max volume (per-channel / music).
_MIX_MAX_VOLUME = 128

#: Master volume in decibels (attenuation from full).
#: -12 dB ≈ 25% linear amplitude. Human hearing is logarithmic, so dB
#: scaling feels natural: -6 dB sounds "half as loud", -12 dB "a quarter".
_MASTER_VOLUME_DB = -12.0

#: Per-channel volume curve exponent. RGSS3 volume is 0–100 linear, but
#: human loudness perception is logarithmic. A power curve (v^2) maps
#: linear sliders to perceptual loudness: vol=50 → 25% perceived.
_VOLUME_CURVE = 2.0

#: Channel group reserved for BGS playback.
_BGS_GROUP = 0

#: First channel available for SE playback.
_SE_CHANNEL_START = 1

#: Number of simultaneous SE channels.
_SE_CHANNELS = 16

#: File extensions to try when the given filename has no extension.
_AUDIO_EXTENSIONS = (".ogg", ".mp3", ".wav", ".mid", ".midi")


def _search_paths() -> list[str]:
    """Directories to search for audio files — CWD + game directory."""
    from engine.rgss import archive
    game_dir = archive.get_game_dir()
    return ["", game_dir] if game_dir else [""]

# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------

_initialized: bool = False

# Currently playing BGM (music stream).
_bgm_music: Any = None  # Mix_Music*
_bgm_name: str | None = None
_bgm_volume: int = 100
_bgm_pitch: int = 100

# Saved BGM for ME auto-resume.
_saved_bgm_name: str | None = None
_saved_bgm_volume: int = 100
_saved_bgm_pitch: int = 100

# Currently playing BGS (chunk on BGS group channel).
_bgs_chunk: Any = None  # Mix_Chunk*
_bgs_channel: int = -1
_bgs_name: str | None = None
_bgs_volume: int = 80
_bgs_pitch: int = 100

# Currently playing ME (music stream — replaces BGM temporarily).
_me_music: Any = None  # Mix_Music*
_me_name: str | None = None

# Cached SE chunks: {filename: Mix_Chunk*}
_se_cache: dict[str, Any] = {}

# C callback type for music-finished hook (must be kept alive).
_MUSIC_FINISHED_CB = ctypes.CFUNCTYPE(None)
_music_finished_cb: Any = None


# ---------------------------------------------------------------------------
# Initialization
# ---------------------------------------------------------------------------

def init() -> None:
    """Initialize SDL_mixer. Called once at engine startup."""
    global _initialized
    if _initialized:
        return

    # Initialize SDL audio subsystem (Graphics may have already done SDL_INIT_VIDEO).
    sdl2.SDL_InitSubSystem(sdl2.SDL_INIT_AUDIO)

    flags = _mix.MIX_INIT_OGG | _mix.MIX_INIT_MP3 | _mix.MIX_INIT_MID
    _mix.Mix_Init(flags)

    # Open the audio device: 44100 Hz, default format, stereo, 4096-sample buffer.
    if _mix.Mix_OpenAudio(44100, _mix.MIX_DEFAULT_FORMAT, 2, 4096) != 0:
        import sys

        print(
            f"[Audio] Mix_OpenAudio failed: {_mix.Mix_GetError().decode('utf-8', 'replace')}",
            file=sys.stderr,
        )
        return

    # Allocate channels: 1 for BGS + N for SE.
    _mix.Mix_AllocateChannels(1 + _SE_CHANNELS)

    # Reserve channel 0 for BGS.
    _mix.Mix_ReserveChannels(1)

    # Set master volume — scales ALL audio output (music + channels).
    # Specified in dB, converted to linear for SDL_mixer.
    _mix.Mix_MasterVolume(int(_db_to_linear(_MASTER_VOLUME_DB) * _MIX_MAX_VOLUME))

    # Set a music-finished hook so ME auto-resumes BGM.
    # Must use CFUNCTYPE to create a proper C callback.
    global _music_finished_cb
    _music_finished_cb = _MUSIC_FINISHED_CB(_music_finished_hook)
    _mix.Mix_HookMusicFinished(_music_finished_cb)

    _initialized = True


def shutdown() -> None:
    """Shut down SDL_mixer and free all resources."""
    global _initialized, _bgm_music, _bgs_chunk, _me_music

    if not _initialized:
        return

    _mix.Mix_HaltMusic()
    _mix.Mix_HaltChannel(-1)

    if _bgm_music:
        _mix.Mix_FreeMusic(_bgm_music)
        _bgm_music = None
    if _me_music:
        _mix.Mix_FreeMusic(_me_music)
        _me_music = None
    if _bgs_chunk:
        _mix.Mix_FreeChunk(_bgs_chunk)
        _bgs_chunk = None
    for chunk in _se_cache.values():
        _mix.Mix_FreeChunk(chunk)
    _se_cache.clear()

    _mix.Mix_CloseAudio()
    _mix.Mix_Quit()
    _initialized = False


# ---------------------------------------------------------------------------
# Path resolution
# ---------------------------------------------------------------------------

def _resolve_path(filename: str) -> str | None:
    """Find *filename* on disk (game dir, RTP dir, or CWD), trying extensions if needed."""
    from engine.rgss import archive

    name = str(filename).replace("\\", "/")

    # If the file already has an extension, try it directly.
    _, ext = os.path.splitext(name)
    if ext:
        loose = archive.resolve_loose(name)
        if loose is not None:
            return loose
        for prefix in _search_paths():
            candidate = os.path.join(prefix, name) if prefix else name
            if os.path.isfile(candidate):
                return candidate
        archive.log_missing_asset("audio", name)
        return None

    # No extension — try each audio extension.
    for try_ext in _AUDIO_EXTENSIONS:
        full = name + try_ext
        loose = archive.resolve_loose(full)
        if loose is not None:
            return loose
        for prefix in _search_paths():
            candidate = os.path.join(prefix, full) if prefix else full
            if os.path.isfile(candidate):
                return candidate
    archive.log_missing_asset("audio", name)
    return None


def _db_to_linear(db: float) -> float:
    """Convert decibels to linear amplitude multiplier.

    0 dB = 1.0 (full), -6 dB ≈ 0.5, -12 dB ≈ 0.25, -20 dB ≈ 0.1.
    """
    return 10.0 ** (db / 20.0)


def _scale_volume(volume: int) -> int:
    """Map RGSS3 volume (0–100) to SDL_mixer volume (0–128).

    Applies a perceptual power curve (``v^2``) to the RGSS3 volume so
    linear sliders feel natural, then scales by the master volume
    (converted from dB to linear).
    """
    v = int(volume) if volume else 100
    v = max(0, min(100, v))
    # Perceptual curve: (v/100)^2
    perceptual = (v / 100.0) ** _VOLUME_CURVE
    master = _db_to_linear(_MASTER_VOLUME_DB)
    return int(perceptual * master * _MIX_MAX_VOLUME)


# ---------------------------------------------------------------------------
# Music-finished hook (ME → BGM auto-resume)
# ---------------------------------------------------------------------------

def _music_finished_hook() -> None:
    """Called by SDL_mixer when music finishes.

    If the finished music was an ME, resume the BGM that was playing before.
    """
    global _me_music, _me_name
    if _me_name is not None:
        # ME finished — free it and resume BGM.
        if _me_music:
            _mix.Mix_FreeMusic(_me_music)
            _me_music = None
        _me_name = None
        _resume_bgm()


def _resume_bgm() -> None:
    """Resume BGM playback after an ME finishes."""
    global _bgm_music
    if _saved_bgm_name is None:
        return
    path = _resolve_path(_saved_bgm_name)
    if path is None:
        return
    _bgm_music = _mix.Mix_LoadMUS(path.encode("utf-8"))
    if _bgm_music:
        _mix.Mix_VolumeMusic(_scale_volume(_saved_bgm_volume))
        _mix.Mix_PlayMusic(_bgm_music, -1)


# ---------------------------------------------------------------------------
# BGM (background music)
# ---------------------------------------------------------------------------

def bgm_play(name: str, volume: int = 100, pitch: int = 100, pos: int = 0) -> None:
    """Start BGM playback. *name* is a path like ``"Audio/BGM/Theme1"``."""
    global _bgm_music, _bgm_name, _bgm_volume, _bgm_pitch, _saved_bgm_name

    if not _initialized:
        return

    # Stop current BGM.
    _mix.Mix_HaltMusic()
    if _bgm_music:
        _mix.Mix_FreeMusic(_bgm_music)
        _bgm_music = None

    # Empty name = stop BGM.
    if not name:
        _bgm_name = None
        _saved_bgm_name = None
        return

    path = _resolve_path(name)
    if path is None:
        _bgm_name = None
        return

    _bgm_music = _mix.Mix_LoadMUS(path.encode("utf-8"))
    if not _bgm_music:
        import sys

        print(
            f"[Audio] bgm_play: Mix_LoadMUS failed for {path}: "
            f"{_mix.Mix_GetError().decode('utf-8', 'replace')}",
            file=sys.stderr,
        )
        return

    _bgm_name = name
    _bgm_volume = volume
    _bgm_pitch = pitch
    _saved_bgm_name = name
    _saved_bgm_volume = volume
    _saved_bgm_pitch = pitch

    _mix.Mix_VolumeMusic(_scale_volume(volume))
    _mix.Mix_PlayMusic(_bgm_music, -1)

    # Set playback position if supported (ogg/wav).
    if pos > 0:
        _mix.Mix_SetMusicPosition(pos)


def bgm_stop() -> None:
    """Stop BGM playback."""
    global _bgm_music, _bgm_name, _saved_bgm_name
    if not _initialized:
        return
    _mix.Mix_HaltMusic()
    if _bgm_music:
        _mix.Mix_FreeMusic(_bgm_music)
        _bgm_music = None
    _bgm_name = None
    _saved_bgm_name = None


def bgm_fade(time_ms: int) -> None:
    """Fade out BGM over *time_ms* milliseconds."""
    global _bgm_music, _bgm_name, _saved_bgm_name
    if not _initialized:
        return
    _mix.Mix_FadeOutMusic(int(time_ms))
    _bgm_name = None
    _saved_bgm_name = None


def bgm_pos() -> int:
    """Get BGM playback position (ogg/wav only). Returns 0 if not supported."""
    if not _initialized:
        return 0
    pos = _mix.Mix_GetMusicPosition(None)
    return int(pos) if pos >= 0 else 0


# ---------------------------------------------------------------------------
# BGS (background sound)
# ---------------------------------------------------------------------------

def bgs_play(name: str, volume: int = 80, pitch: int = 100, pos: int = 0) -> None:
    """Start BGS playback on the reserved BGS channel."""
    global _bgs_chunk, _bgs_channel, _bgs_name, _bgs_volume, _bgs_pitch
    if not _initialized:
        return

    # Stop current BGS.
    if _bgs_chunk:
        _mix.Mix_HaltChannel(0)
        _mix.Mix_FreeChunk(_bgs_chunk)
        _bgs_chunk = None

    if not name:
        _bgs_name = None
        return

    path = _resolve_path(name)
    if path is None:
        _bgs_name = None
        return

    _bgs_chunk = _mix.Mix_LoadWAV(path.encode("utf-8"))
    if not _bgs_chunk:
        import sys

        print(
            f"[Audio] bgs_play: Mix_LoadWAV failed for {path}: "
            f"{_mix.Mix_GetError().decode('utf-8', 'replace')}",
            file=sys.stderr,
        )
        return

    _bgs_name = name
    _bgs_volume = volume
    _bgs_pitch = pitch

    _mix.Mix_VolumeChunk(_bgs_chunk, _scale_volume(volume))
    _bgs_channel = _mix.Mix_PlayChannel(0, _bgs_chunk, -1)


def bgs_stop() -> None:
    """Stop BGS playback."""
    global _bgs_chunk, _bgs_name
    if not _initialized:
        return
    _mix.Mix_HaltChannel(0)
    if _bgs_chunk:
        _mix.Mix_FreeChunk(_bgs_chunk)
        _bgs_chunk = None
    _bgs_name = None


def bgs_fade(time_ms: int) -> None:
    """Fade out BGS over *time_ms* milliseconds."""
    global _bgs_chunk, _bgs_name
    if not _initialized:
        return
    _mix.Mix_FadeOutChannel(0, int(time_ms))
    _bgs_name = None


def bgs_pos() -> int:
    """Get BGS playback position (ogg/wav only). Returns 0 if not supported."""
    return 0


# ---------------------------------------------------------------------------
# ME (musical effect)
# ---------------------------------------------------------------------------

def me_play(name: str, volume: int = 100, pitch: int = 100) -> None:
    """Start ME playback. BGM is temporarily stopped and auto-resumes after."""
    global _me_music, _me_name, _bgm_music
    if not _initialized:
        return

    # Stop current ME if any.
    if _me_name is not None:
        _mix.Mix_HaltMusic()
        if _me_music:
            _mix.Mix_FreeMusic(_me_music)
            _me_music = None
        _me_name = None

    if not name:
        return

    path = _resolve_path(name)
    if path is None:
        return

    # Pause BGM (don't free it — ME hook will resume).
    if _bgm_music and _bgm_name:
        _mix.Mix_PauseMusic()

    _me_music = _mix.Mix_LoadMUS(path.encode("utf-8"))
    if not _me_music:
        import sys

        print(
            f"[Audio] me_play: Mix_LoadMUS failed for {path}: "
            f"{_mix.Mix_GetError().decode('utf-8', 'replace')}",
            file=sys.stderr,
        )
        # Resume BGM since ME couldn't play.
        if _bgm_music and _bgm_name:
            _mix.Mix_ResumeMusic()
        return

    _me_name = name
    _mix.Mix_VolumeMusic(_scale_volume(volume))
    _mix.Mix_PlayMusic(_me_music, 1)  # play once


def me_stop() -> None:
    """Stop ME playback and resume BGM."""
    global _me_music, _me_name
    if not _initialized:
        return
    if _me_name is not None:
        _mix.Mix_HaltMusic()
        if _me_music:
            _mix.Mix_FreeMusic(_me_music)
            _me_music = None
        _me_name = None
        _resume_bgm()


def me_fade(time_ms: int) -> None:
    """Fade out ME over *time_ms* milliseconds."""
    global _me_music, _me_name
    if not _initialized:
        return
    if _me_name is not None:
        _mix.Mix_FadeOutMusic(int(time_ms))
        # The music-finished hook will free _me_music and resume BGM.


# ---------------------------------------------------------------------------
# SE (sound effect)
# ---------------------------------------------------------------------------

def se_play(name: str, volume: int = 80, pitch: int = 100) -> None:
    """Play a sound effect on a free SE channel."""
    if not _initialized:
        return
    if not name:
        return

    path = _resolve_path(name)
    if path is None:
        return

    # Cache chunks by path for performance.
    chunk = _se_cache.get(path)
    if chunk is None:
        chunk = _mix.Mix_LoadWAV(path.encode("utf-8"))
        if not chunk:
            import sys

            print(
                f"[Audio] se_play: Mix_LoadWAV failed for {path}: "
                f"{_mix.Mix_GetError().decode('utf-8', 'replace')}",
                file=sys.stderr,
            )
            return
        _se_cache[path] = chunk

    # Set per-play volume on the chunk BEFORE playing so it doesn't
    # blast at full volume (128) before the channel volume takes effect.
    # Chunks are cached, but we set the volume every time before playing,
    # so the value is always correct for the current call.
    vol = _scale_volume(volume)
    _mix.Mix_VolumeChunk(chunk, vol)
    # Play on first free SE channel (>= _SE_CHANNEL_START).
    channel = _mix.Mix_PlayChannel(-1, chunk, 0)


def se_stop() -> None:
    """Stop all SE playback."""
    if not _initialized:
        return
    # Halt all channels except the BGS channel (0).
    for ch in range(_SE_CHANNEL_START, _SE_CHANNEL_START + _SE_CHANNELS):
        _mix.Mix_HaltChannel(ch)


# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

def setup_midi() -> None:
    """Prepare MIDI playback (RGSS3 ``Audio.setup_midi``).

    SDL_mixer handles MIDI natively via Timidity on Windows, so this is a
    no-op. Called by ``SceneManager.run`` if ``$data_system.opt_use_midi``.
    """
    pass
