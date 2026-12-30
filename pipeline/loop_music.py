"""Where should a recording start so that its end runs into its own beginning? (looping Shorts, E7, 30 Dec 2026)

For a Short of D seconds that starts at second s, the listener hears s+D and then s again: the best s is where the music
around s+D sounds like the music around s (same level, same harmony, same beat position).
usage: python pipeline/loop_music.py <recording> <D seconds> [from] [to]     the ten best starts, best first
score.py calls best_start() by itself around the story's own "start" (± 2.5 s).
"""
import sys
import numpy as np
from scipy import signal

HOP = 0.02


def features(a, sr):
    x = signal.resample_poly(a, 11025, sr) if sr != 11025 else a; sr = 11025
    n = 2048; h = int(HOP * sr); f, t, Z = signal.stft(x, sr, nperseg=n, noverlap=n - h, boundary="zeros"); P = np.abs(Z)
    lvl = 20 * np.log10(np.sqrt((P ** 2).sum(0)) + 1e-6)
    ok = (f > 60) & (f < 2500); pc = np.round(12 * np.log2(f[ok] / 440.0)).astype(int) % 12
    C = np.stack([P[ok][pc == k].sum(0) for k in range(12)]); C = C / (np.linalg.norm(C, axis=0) + 1e-9)
    on = np.maximum(0, np.diff(np.log1p(100 * P), axis=1, prepend=np.log1p(100 * P[:, :1]))).sum(0); on = on / (np.percentile(on, 99) + 1e-9)
    return lvl, C, np.clip(on, 0, 1)


def costs(F, D, lo, hi, step=0.1, w=1.2):
    lvl, C, on = F; k = int(w / HOP); out = []
    for s in np.arange(max(lo, w), hi, step):
        i, j = int(s / HOP), int((s + D) / HOP)
        if j + 5 >= len(lvl): break
        # what follows the seam is s…s+w; what would have followed without a loop is s+D…; what precedes is s+D-w…s+D vs s-w…s
        m = min(k, len(lvl) - j - 1)
        dl = abs(lvl[j - k:j].mean() - lvl[i:i + k].mean())                                 # the level step the listener hears
        dc = 1 - (C[:, i - k:i] * C[:, j - k:j]).sum(0).mean() + (1 - (C[:, i:i + m] * C[:, j:j + m]).sum(0).mean() if m > 5 else 0.5)
        do = np.abs(signal.convolve(on[i - k:i + m], np.ones(5) / 5, "same") - signal.convolve(on[j - k:j + m], np.ones(5) / 5, "same")).mean()
        out.append((dl / 6 + dc * 1.5 + do * 4, round(float(s), 2), round(float(dl), 1)))
    return out


def _best(F, D, lo, hi, start, pull, step):
    r = [(c + pull * abs(s - start), s, dl) for c, s, dl in costs(F, D, lo, hi, step)]
    return min(r) if r else None


def best_start(a, sr, D, start, span=2.5):
    """around a chosen spot"""
    return _best(features(a, sr), D, start - span, start + span, start, 0.10, 0.02)


def open_start(a, sr, D, start, reach=90.0):
    """the opening doesn't join its end: the best spot in the first `reach` seconds, the earlier the better"""
    F = features(a, sr); b = _best(F, D, start, start + reach, start, 0.006, 0.1)
    return _best(F, D, b[1] - 0.12, b[1] + 0.12, b[1], 0.0, 0.02) if b else None


if __name__ == "__main__":
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "11025", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32); D = float(sys.argv[2]); T = len(a) / 11025
    lo = float(sys.argv[3]) if len(sys.argv) > 3 else 0; hi = float(sys.argv[4]) if len(sys.argv) > 4 else T
    R = sorted(costs(features(a, 11025), D, lo, hi)); got = []
    for c, s, dl in R:
        if all(abs(s - g) > 1.5 for g in got): got.append(s); print(f"start {s:7.2f}  match {c:.2f} (lower is better)  level step {dl:.1f} dB")
        if len(got) == 10: break
