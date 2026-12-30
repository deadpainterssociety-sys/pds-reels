"""Score + SFX cut to the story's own timeline, mixed under the narration.

usage: python pipeline/score.py <story>    -> build/mix.wav (+ studio/public/stories/<slug>/audio.wav)

story.json "music": {
  "chords": [[38,45,50], ...]  MIDI voicings, one per bar (default D minor: Dm  Dm(maj7)  Bb  A)
  "bar": 5.0, "transpose": -2  (transpose per story so consecutive reels don't sound identical)
  "sections": {"cold": [a,b], "choir": [a,b], "drop": [a,b]}
        cold  = pad ducked + thin cold high drone (backstory / flashback)
        choir = eerie choir swell (the big reveal / emotional peak)
        drop  = near-silence (a comic beat: "Almost nobody cares.")
  "heartbeat": [a,b]  accelerating heartbeat (tension before a reveal)
}
Automatic SFX: whoosh on every cut ("whoosh": false on a shot to skip), "hit": "big" -> reverse sting + big impact
(+ flash/shake in the video), "hit": "small" -> small impact, tick on every map pin.
Extra cues: "sfx": [{"at": anchor, "fx": "chime|impact|impact_big|whoosh|tick|riser|sting|shutter|heartbeat|pop", "gain": 0.5}]
Classical recordings: "tracks" (see the comment above the tracks code), with "music_db", "duck_db", "pad": false,
"whooshes": false to match (long videos, from 11 Nov 2026).
Classical recordings keep their stereo width (25 Dec 2026).
Loudness: the mono mix is normalised to -14 LUFS (≈ -11 LUFS once written as identical stereo channels).
"""
import json, os, sys, shutil
import numpy as np, soundfile as sf
from scipy import signal
import pyloudnorm as pyln
import sound as S
from paths import PUBLIC, story_dir

SR = S.SR
sdir = story_dir(sys.argv[1])
rs = json.load(open(os.path.join(sdir, "build", "resolved.json")))
v, vsr = sf.read(os.path.join(sdir, "build", "voice.wav"), dtype="float32")
v = signal.resample_poly(v, SR, vsr); D = len(v) / SR
M = rs.get("music", {})
t = np.arange(len(v)) / SR


def mask(a, b, fade=0.6):
    m = ((t >= a) & (t < b)).astype(float); k = int(fade * SR) | 1
    return signal.fftconvolve(m, np.hanning(k) / np.hanning(k).sum(), mode="same")   # FFT: same result, fast on 10-minute mixes


tr = M.get("transpose", 0); bar = M.get("bar", 5.0)
seq = M.get("chords", [[38, 45, 50], [38, 45, 49], [34, 41, 50], [33, 40, 49]])
segs = sorted(M.get("segments", []), key=lambda g: g["t"])   # long-form: a new progression per chapter, same instruments
def seg_at(x):
    g = [s for s in segs if s["t"] <= x + 1e-6]
    return (g[-1].get("chords", seq), g[-1].get("transpose", tr), g[-1]["t"]) if g else (seq, tr, 0.0)
music = np.zeros(len(t)); drone = np.zeros(len(t))
for i in range(int(D / bar) + 2):
    sq, tp, t0 = seg_at(i * bar); j = int(round((i * bar - t0) / bar))
    S.place(music, S.pad([n + tp for n in sq[j % len(sq)]], bar * 1.5, 900), i * bar, 0.55)
for k, g in enumerate([{"t": 0.0, "chords": seq, "transpose": tr}] + segs):   # sub drone on each section's root, crossfaded
    a = g["t"]; b = segs[k]["t"] if k < len(segs) else D + 1
    root = g.get("chords", seq)[0][0] + g.get("transpose", tr) - 12
    drone += np.sin(2 * np.pi * S.midi(root) * t) * 0.16 * mask(a, b, 2.0)
music += drone
sec = M.get("sections", {})
if "cold" in sec:
    m = mask(*sec["cold"]); music *= 1 - 0.65 * m
    music += S.lp((np.sin(2 * np.pi * 220 * t) + np.sin(2 * np.pi * 233.1 * t)) * 0.03, 1800) * m
if "choir" in sec:
    ch = S.choir(D, transpose=tr)[: len(t)]; music += np.pad(ch, (0, len(t) - len(ch))) * mask(*sec["choir"], 1.2) * 1.4
if "heartbeat" in M:
    a, b = M["heartbeat"]; tt = a
    while tt < b: S.place(music, S.heartbeat(), tt, 0.9); tt += max(0.5, 0.86 - 0.08 * (tt - a))
music = S.reverb(music, 2.6, 0.3)
if "drop" in sec: music *= 1 - 0.85 * mask(*sec["drop"], 0.25)
music /= np.abs(music).max() + 1e-9


# Classical recordings instead of (or over) the synthesized pad: "tracks" in story.json music (long videos, 11 Nov 2026).
#   {"file": "src/music/x.ogg", "from": "c1a" | "c1a$" | 12.5 | "c1a+2", "to": ..., "start": seconds into the recording | "auto",
#    "gain_db": 0, "fade_in": 2.5, "fade_out": 4, "credit": "Chopin, Prelude Op. 28 No. 4 · Ivan Ilić · CC BY 3.0"}
# Each recording is levelled to the same loudness, faded at both ends, and ducked under the voice like the pad.
def _at(x):
    if isinstance(x, (int, float)): return float(x)
    tl = json.load(open(os.path.join(sdir, "build", "timeline.json")))
    m = __import__("re").match(r"^(.+?)(\$?)([+-][\d.]+)?$", str(x))
    ln = next(l for l in tl["lines"] if l["id"] == m.group(1))
    return (ln["e"] if m.group(2) else ln["s"]) + float(m.group(3) or 0)


LOOP, LEAD_IN = bool(rs.get("loop")), None   # E7 (30 Dec 2026): the music doesn't end, its last moment leads into its first
side = np.zeros(len(t))   # the recordings' stereo width (L-R)/2; `music` is the mono mid. Everything below that shapes the
                          # mid shapes the side too, and it is added back at the very end (25 Dec 2026: real stereo music;
                          # on a mono speaker the mix is exactly what it was)
if M.get("tracks"):
    import subprocess
    if not M.get("pad"): music = np.zeros(len(t))
    for tr in M["tracks"]:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(sdir, tr["file"]), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        lr = np.frombuffer(raw, np.float32).reshape(-1, 2); st0 = tr.get("start", 0)
        if st0 == "auto":   # the first note: where the sound first passes -45 dB, minus 0.05 s (25 Dec 2026)
            env = np.sqrt(signal.fftconvolve(lr.mean(1) ** 2, np.ones(SR // 100) / (SR // 100), mode="same").clip(0))
            st0 = max(0.0, float(np.argmax(env > 10 ** (-45 / 20))) / SR - 0.05); print(f"{os.path.basename(tr['file'])}: first note at {st0:.2f} s")
        if LOOP and _at(tr["from"]) < 0.05 and (tr.get("to") is None or _at(tr["to"]) >= D - 0.05):   # one piece over the whole loop
            import loop_music
            mono = lr.mean(1)
            if tr.get("start", 0) != "auto":   # a chosen spot: slide it a little to where the end joins the start best
                b = loop_music.best_start(mono, SR, D, float(st0))
                if b: print(f"loop: {os.path.basename(tr['file'])} starts at {b[1]:.2f} s instead of {float(st0):.2f} s (joins itself best there)"); st0 = b[1]
            q = lambda s: 20 * np.log10(np.sqrt(np.mean(mono[int(s * SR):int((s + 1.2) * SR)] ** 2)) + 1e-6) if int((s + 1.2) * SR) <= len(mono) else -120
            jump = lambda s: q(s + D - 1.2) - q(s)
            if tr.get("start", 0) == "auto" and abs(jump(float(st0))) > 7:   # a quiet opening under a loud end: start later in the piece
                b = loop_music.open_start(mono, SR, D, float(st0))
                if b: print(f"loop: {os.path.basename(tr['file'])} jumps {jump(float(st0)):+.0f} dB from end to start, so it starts at {b[1]:.2f} s instead"); st0 = b[1]
            if abs(jump(float(st0))) > 7: print(f"!! loop: the music jumps {jump(float(st0)):+.0f} dB from its end to its start, the replay will be heard as a restart: python pipeline/loop_music.py {tr['file']} {D:.1f}")
        i_st = int(float(st0) * SR); before = lr[max(0, i_st - int(0.45 * SR)): i_st]   # what the recording plays just before our start
        lr = lr[i_st:]
        a, w = lr.mean(1), (lr[:, 0] - lr[:, 1]) / 2
        lufs = pyln.Meter(SR).integrated_loudness(a[: int(D * SR)] if LOOP and len(a) > D * SR else a[: SR * 120] if len(a) > SR * 120 else a)
        g = 10 ** ((-23.0 - lufs + float(tr.get("gain_db", 0))) / 20); a = a * g; w = w * g          # every recording at the same loudness
        t0 = _at(tr["from"]); t1 = min(D, _at(tr["to"]) if tr.get("to") is not None else D)
        n = max(0, min(len(a), int((t1 - t0) * SR))); a = a[:n]; w = w[:n]
        fi, fo = int(float(tr.get("fade_in", 2.5)) * SR), int(float(tr.get("fade_out", 4)) * SR)
        if LOOP and t0 < 0.05: fi = min(fi, int(0.02 * SR)); LEAD_IN = (before.mean(1) * g, (before[:, 0] - before[:, 1]) / 2 * g) if len(before) else None
        if LOOP and t1 >= D - 0.05: fo = 0
        if LOOP and t1 >= D - 0.05 and n < int((t1 - t0) * SR) - SR // 10: print(f"!! loop: the recording runs out {(t1 - t0) - n / SR:.1f} s before the end: start it earlier or loop a longer piece")
        for x in (a, w):
            if fi and n: x[:min(fi, n)] *= np.linspace(0, 1, min(fi, n))
            if fo and n: x[-min(fo, n):] *= np.linspace(1, 0, min(fo, n))
        i0 = int(t0 * SR); music[i0:i0 + n] += a[: len(music) - i0]; side[i0:i0 + n] += w[: len(side) - i0]
        print(f"track {os.path.basename(tr['file'])}: {t0:.1f}-{t0 + n / SR:.1f} s")
    if LOOP:
        loud = lambda x: float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0
        if LEAD_IN is not None and len(LEAD_IN[0]) > SR // 5 and loud(LEAD_IN[0]) > 0.15 * loud(music):   # crossfade into the bar before our start
            n = len(LEAD_IN[0]); x = np.linspace(0, np.pi / 2, n)
            music[-n:] = music[-n:] * np.cos(x) + LEAD_IN[0] * np.sin(x); side[-n:] = side[-n:] * np.cos(x) + LEAD_IN[1] * np.sin(x); print(f"loop: music crossfades into its own start ({n / SR:.2f} s)")
        else:   # the piece starts from silence: stop on the breath before the first note
            n = int(0.12 * SR); k = np.linspace(1, 0, n); music[-n:] *= k; side[-n:] *= k; print("loop: music cuts to its first note")
    music *= 10 ** (23.0 / 20) / 10; side *= 10 ** (23.0 / 20) / 10   # back to roughly the pad's scale (peak ~1 for a -23 LUFS piano)
    if "drop" in sec and not M.get("pad"): k = 1 - 0.95 * mask(*sec["drop"], 0.25); music *= k; side *= k       # the silences stay silent
    if M.get("heartbeat") and not M.get("pad"):                                                 # and the heartbeats stay
        a, b = M["heartbeat"]; tt = a
        while tt < b: S.place(music, S.heartbeat() * float(M.get("heartbeat_gain", 0.25)), tt, 0.9); tt += max(0.5, 0.86 - 0.08 * (tt - a))
    music = np.clip(music, -1.5, 1.5); side = np.clip(side, -1.0, 1.0)
# "drops": [[a, b], …] the music cuts to silence just before a line that must land (long videos, 28 Nov 2026: the
# Etternitum study; 0.5–1.0 s, fades of 0.15 s). Works with the pad and with recordings.
for a, b in M.get("drops", []): k = 1 - 0.97 * mask(a, b, 0.15); music *= k; side *= k

fx = np.zeros(len(t))
for i, (ct, hit, wh) in enumerate(rs["cuts"]):
    # soft by design (Gigi, 15 Nov 2026): reveals get a cushioned low thud, plain cuts only a faint dark breath
    if hit == "big": S.place(fx, S.sting_reverse(), ct - 0.95, 0.16); S.place(fx, S.impact_soft(True), ct, 0.6)
    elif hit == "small": S.place(fx, S.impact_soft(False), ct, 0.28)
    elif wh and i > 0 and M.get("whooshes", True): S.place(fx, S.whoosh_soft(0.6), ct - 0.38, 0.14)
for sh in rs["shots"]:
    if sh.get("kind") == "map":
        for p in sh["map"]["pins"]: S.place(fx, S.tick() * 2, p["t"], 0.6)
FX = {"chime": S.chime, "impact": lambda: S.impact_soft(False), "impact_big": lambda: S.impact_soft(True), "whoosh": lambda: S.whoosh_soft(0.6),
      "tick": lambda: S.lp(S.tick(), 5000) * 1.2, "riser": lambda: S.riser(1.6), "sting": S.sting_reverse, "shutter": S.camera_shutter,
      "heartbeat": S.heartbeat, "pop": S.pop, "snip": S.snip}
for x in rs["sfx"]:
    lead = 1.6 if x["fx"] == "riser" else 0.95 if x["fx"] == "sting" else 0   # risers/stings END on the anchor
    S.place(fx, FX[x["fx"]](), x["t"] - lead, x["gain"])
fx /= max(1.0, np.abs(fx).max())

if rs.get("silent"):   # FORMULAS.md F3 (caption Short): the voice only times the captions; music and effects carry the sound
    side *= 10 ** (M.get("music_db", -12) / 20)
    mix = music * 10 ** (M.get("music_db", -12) / 20) + fx * 10 ** (M.get("fx_db", -6.5) / 20)
else:
    long = rs.get("format") == "long" or bool(M.get("tracks"))   # recordings: a steady bed under the voice that breathes only in real pauses
    duck = S.duck_env(v, M.get("duck_db", -10), rel=float(M.get("duck_release", 1.0 if long else 0.35)), hold=float(M.get("duck_hold", 0.7 if long else 0.0)))
    side *= 10 ** (M.get("music_db", -12) / 20) * duck
    mix = v + music * 10 ** (M.get("music_db", -12) / 20) * duck + fx * 10 ** (M.get("fx_db", -6.5) / 20)
fade = int((0.01 if LOOP else 0.8) * SR); mix[-fade:] *= np.linspace(1, 0, fade); side[-fade:] *= np.linspace(1, 0, fade)
g = 10 ** ((-14.0 - pyln.Meter(SR).integrated_loudness(mix)) / 20); mix *= g; side *= g   # measured on the mono mix, as before
soft = lambda x: np.where(np.abs(x) > 0.7, np.sign(x) * (0.7 + 0.28 * np.tanh((np.abs(x) - 0.7) / 0.28)), x)   # soft clip
L, R = soft(mix + side), soft(mix - side)
out = os.path.join(sdir, "build", "mix.wav")
sf.write(out, np.stack([L, R], 1).astype(np.float32), SR)
pub = os.path.join(PUBLIC, rs["audio"]); os.makedirs(os.path.dirname(pub), exist_ok=True); shutil.copy(out, pub)
print(f"mix {D:.1f} s, peak {max(np.abs(L).max(), np.abs(R).max()):.2f}, stereo width {np.sqrt(np.mean(side ** 2) / (np.mean(mix ** 2) + 1e-12)):.2f}")
