"""Synthesizes clean procedural storm gale and calm high-altitude air beds (48 kHz stereo WAV, free)."""
import wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000


def write_wav(path, stereo):
    stereo = np.clip(stereo, -0.98, 0.98)
    pcm = (stereo * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def pink_filter(noise, alpha):
    # Simple FFT spectral shaping for smooth organic wind noise (fast, clean, no edge clicks).
    freqs = np.fft.rfftfreq(len(noise), 1.0 / SR)
    spec = np.fft.rfft(noise)
    spec *= 1.0 / np.maximum(freqs, 18.0) ** alpha
    return np.fft.irfft(spec, n=len(noise))


def bandpass(sig, lo, hi):
    freqs = np.fft.rfftfreq(len(sig), 1.0 / SR)
    spec = np.fft.rfft(sig)
    mask = (1.0 / (1.0 + (lo / np.maximum(freqs, 1.0)) ** 4)) * (1.0 / (1.0 + (freqs / hi) ** 4))
    return np.fft.irfft(spec * mask, n=len(sig))


def make_cyclone_wind(seconds=42.0):
    rng = np.random.default_rng(7)
    n = int(SR * seconds)
    t = np.linspace(0.0, seconds, n, endpoint=False)
    chans = []
    for c in range(2):
        # Deep rumbling cyclone body
        rumble = bandpass(pink_filter(rng.standard_normal(n), 0.7), 35, 190)
        rumble /= np.max(np.abs(rumble)) + 1e-8
        # Mid howling gale with slow sweeping swells
        howl = bandpass(pink_filter(rng.standard_normal(n), 0.5), 220, 950)
        howl /= np.max(np.abs(howl)) + 1e-8
        # High whistling wind over rigging
        whistle = bandpass(pink_filter(rng.standard_normal(n), 0.35), 1000, 2600)
        whistle /= np.max(np.abs(whistle)) + 1e-8

        phase = c * 0.9
        swell_lo = 0.65 + 0.35 * np.sin(2 * np.pi * t / 7.5 + phase)
        swell_hi = 0.45 + 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 5.2 + phase + 1.3)) ** 1.6
        gust = 0.8 + 0.2 * np.sin(2 * np.pi * t / 11.0 + 0.4)
        mix = (0.52 * rumble * swell_lo + 0.34 * howl * swell_hi + 0.12 * whistle * swell_hi) * gust
        mix = mix / (np.max(np.abs(mix)) + 1e-8) * 0.55
        chans.append(mix)
    write_wav(HERE / "cyclone_wind.wav", np.stack(chans, axis=1))
    print(f"Wrote cyclone_wind.wav ({seconds}s)")


def make_clear_air(seconds=7.0):
    rng = np.random.default_rng(19)
    n = int(SR * seconds)
    t = np.linspace(0.0, seconds, n, endpoint=False)
    chans = []
    for c in range(2):
        breeze = bandpass(pink_filter(rng.standard_normal(n), 0.75), 120, 900)
        breeze /= np.max(np.abs(breeze)) + 1e-8
        env = 0.75 + 0.25 * np.sin(2 * np.pi * t / 4.5 + c * 0.7)
        mix = breeze * env * 0.18
        chans.append(mix)
    write_wav(HERE / "clear_air.wav", np.stack(chans, axis=1))
    print(f"Wrote clear_air.wav ({seconds}s)")


if __name__ == "__main__":
    make_cyclone_wind()
    make_clear_air()
