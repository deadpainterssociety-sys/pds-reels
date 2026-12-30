"""Resolve a story's visual plan against its narration timeline and publish it to the Remotion studio.

usage: python pipeline/build_story.py <story>
reads   story.json (images, maps, shots, overlays, sfx, music, nocap) + build/timeline.json (aligned narration)
writes  build/resolved.json, studio/public/stories/<slug>/* (resized images, depth maps), studio/src/reel/stories.ts

ANCHORS (any time field): "line" = line start · "line$" = line end · "line.k" = start of word k (0-based) ·
  "line.k$" = end of word k · a number = seconds · append "+0.2" / "-0.05" to offset.
  Cuts land best ~0.03–0.08 s BEFORE the word they illustrate ("myth.8-0.05").
POSES: "full" | "full@1.05" | "<point>@<zoom>" | "x,y@zoom" | [x, y, z]. z = 1 fills the 9:16 frame (cover);
  z < 1 shows the whole image smaller (use with "frame": true); points are 0..1 image coordinates.
IMAGE "file": path relative to the story folder, or "tex:<name>" for a generated texture in studio/public/tex.
"""
import json, os, re, sys, glob, subprocess
from PIL import Image, ImageFilter
from srgb import open_rgb
from paths import ROOT, PIPE, PUBLIC, STUDIO, STORIES, story_dir

sdir = story_dir(sys.argv[1])
st = json.load(open(os.path.join(sdir, "story.json")))
slug = st["slug"]
tl = json.load(open(os.path.join(sdir, "build", "timeline.json")))
L = {l["id"]: l for l in tl["lines"]}
pub = os.path.join(PUBLIC, "stories", slug); os.makedirs(pub, exist_ok=True)
MAIN = st["meta"]["image"]
LOOP = bool(st.get("loop")) and st.get("format") != "long"   # E7 (Gigi, 30 Dec 2026): no ending, the last frame runs into the first
LONG = st.get("format") == "long"   # 16:9 long-form: bigger images, no whoosh on every cut, no NEXT card, 16:9 maps


def T(a):
    if isinstance(a, (int, float)): return float(a)
    m = re.fullmatch(r"\s*([^+\-]+?)\s*(([+-])\s*([\d.]+))?\s*", str(a))
    if not m: raise SystemExit(f"bad anchor: {a}")
    base, off = m.group(1), (float(m.group(4)) * (1 if m.group(3) == "+" else -1) if m.group(2) else 0.0)
    if re.fullmatch(r"[\d.]+", base): return float(base) + off
    end = base.endswith("$"); base = base.rstrip("$")
    try:
        if "." in base:
            lid, k = base.split("."); w = L[lid]["words"][int(k)]
            return round((w["e"] if end else w["s"]) + off, 3)
        return round((L[base]["e"] if end else L[base]["s"]) + off, 3)
    except (KeyError, IndexError):
        raise SystemExit(f"anchor '{a}' does not exist in the timeline (line ids: {list(L)})")


# ---------- images ----------
images = {}
for name, spec in st["images"].items():
    f = spec["file"]
    src = os.path.join(PUBLIC, "tex", f[4:] + ".jpg") if f.startswith("tex:") else os.path.join(sdir, f)
    if (not os.path.exists(src) or os.path.getsize(src) < 1000) and spec.get("fallback_file"):
        print(f"!! {name}: using fallback {spec['fallback_file']}"); src = os.path.join(sdir, spec["fallback_file"])
    if not os.path.exists(src) or os.path.getsize(src) < 1000:
        if spec.get("optional"): print("skip missing optional image", name); continue
        raise SystemExit(f"missing image {name}: {src}  (run pipeline/fetch_images.py)")
    im = open_rgb(src)
    if spec.get("crop"):  # [left, top, right, bottom] fractions to trim (museum labels, inventory numbers, scan borders)
        l, t_, r, b = spec["crop"]
        im = im.crop((round(im.width * l), round(im.height * t_), round(im.width * (1 - r)), round(im.height * (1 - b))))
    s = spec.get("long", 3600 if LONG else 2600) / max(im.size)
    if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    elif spec.get("upscale", 1) > 1:  # small sources: modest upscale + unsharp so close-ups survive
        s = min(s, spec["upscale"]); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    out = os.path.join(pub, f"{name}.jpg"); im.save(out, quality=92)
    rec = {"src": f"stories/{slug}/{name}.jpg", "w": im.width, "h": im.height}
    if spec.get("depth"):
        dp = os.path.join(pub, f"{name}_depth.png")
        if not os.path.exists(dp) or os.path.getmtime(dp) < os.path.getmtime(src):
            subprocess.run([sys.executable, os.path.join(PIPE, "depth.py"), out, dp], check=True)
        rec["depth"] = f"stories/{slug}/{name}_depth.png"
    images[name] = rec
    print(f"image {name}: {im.width}x{im.height}{' +depth' if spec.get('depth') else ''}")


def pose(p, img):
    if isinstance(p, list): return [float(v) for v in p]
    m = re.fullmatch(r"([\w.,\-]+)(@([\d.]+))?", p)
    key, z = m.group(1), float(m.group(3) or 1)
    if key == "full": return [0.5, 0.5, z]
    if key == "whole":   # the whole picture inside the frame (contain, not cover): "whole@1.04" = 4 % closer than that
        im = images[img]; FW, FH = (1920, 1080) if LONG else (1080, 1920)
        return [0.5, 0.5, round(min(FW / im["w"], FH / im["h"]) / max(FW / im["w"], FH / im["h"]) * z, 4)]
    if "," in key: x, y = key.split(","); return [float(x), float(y), z]
    pts = st["images"][img].get("points", {})
    if key not in pts: raise SystemExit(f"point '{key}' not defined for image '{img}'")
    return [pts[key][0], pts[key][1], z]


# ---------- maps (precomputed SVG paths) ----------
maps = {}
for mid, spec in st.get("maps", {}).items():
    sp, mp = os.path.join(sdir, "build", f"map_{mid}_spec.json"), os.path.join(sdir, "build", f"map_{mid}.json")
    json.dump({**spec, **({"size": [1920, 1080]} if LONG else {})}, open(sp, "w"))
    subprocess.run(["node", "tools/map.mjs", sp, mp], cwd=STUDIO, check=True, capture_output=True)
    maps[mid] = json.load(open(mp))

# ---------- shots ----------
shots, flashes, shakes, cuts = [], [], [], []
for s in st["shots"]:
    img = s.get("img", MAIN)
    if s.get("kind") == "map": img = img if img in images else MAIN
    if img not in images and s.get("fallback"): img = s["fallback"]
    o = {"t": T(s["at"]), "img": img, "from": pose(s.get("from", "full"), img), "to": pose(s.get("to", s.get("from", "full")), img)}
    for k in ("gray", "dim", "contrast", "dolly", "sway", "frame", "kind", "fade", "img2", "labels", "room", "imgs"):
        if k in s: o[k] = s[k]
    if s.get("kind") == "map":
        m = s["map"]
        o["map"] = {"id": m["id"], "pins": [{"city": p["city"], "t": T(p["at"]), **({"label": p["label"]} if "label" in p else {})} for p in m["pins"]]}
        if "route" in m: o["map"]["route"] = {"from": m["route"]["from"], "to": m["route"]["to"], "t0": T(m["route"]["at"]), "t1": T(m["route"]["to_at"]),
                                 **({"path": m["route"]["path"]} if m["route"].get("path") else {})}
    if s.get("kind") == "peel":
        o["peel"] = {"t0": T(s["peel"]["at"]), "t1": T(s["peel"]["to"]), "under": s["peel"]["under"]}
    if s.get("hit") == "big": flashes.append(o["t"]); shakes.append(o["t"])
    shots.append(o); cuts.append((o["t"], s.get("hit"), s.get("whoosh", not LONG)))
shots.sort(key=lambda x: x["t"])
if LOOP:   # the last shot lands exactly on the first frame, still moving the way shot 1 starts to move: no seam, no stop
    a, z = shots[0], shots[-1]
    if z["img"] != a["img"] or z.get("kind") == "map": raise SystemExit(f"loop: the last shot must show '{a['img']}' like shot 1 (it shows '{z['img']}')")
    if len(shots) < 3: raise SystemExit("loop: a Short needs at least 3 shots")
    k = min(1.6, max(0.3, (tl["duration"] - z["t"]) / max(0.4, shots[1]["t"] - a["t"])))
    r = max(0.9, min(1.1, (a["from"][2] / a["to"][2]) ** k))
    z["from"] = [round(a["from"][i] - (a["to"][i] - a["from"][i]) * k, 4) for i in (0, 1)] + [round(max(a["from"][2] * r, min(1.5, a["from"][2])), 4)]
    z["to"] = list(a["from"])
    for f in ("gray", "dim", "contrast", "frame", "kind", "sway"):
        z.pop(f, None)
        if f in a: z[f] = a[f]
    z.pop("dolly", None)
    if a.get("dolly"): z["dolly"] = [a["dolly"][0], a["dolly"][0]]
    print(f"loop: the last shot ({tl['duration'] - z['t']:.1f} s) runs into shot 1")
for a, b in zip(shots, shots[1:]):
    if b["t"] - a["t"] < 0.35: print(f"!! very short shot at {a['t']:.2f}s ({b['t'] - a['t']:.2f}s) — intended?")

# ---------- overlays ----------
overlays = []
# long videos leave out: big date banners (Gigi, 21 Nov 2026: dates go in the narration), detail circles and the museum
# pin (29 Nov 2026: circles "look very unelegant"; the film ends on a clean frame of the painting) - Shorts keep them
LONG_DROP = {"year": "big date card", "ring": "detail circle", "hotspot": "detail circle", "pin": "museum pin"}
dropped = [f"{LONG_DROP[ov['type']]} {ov.get('text') or ov.get('point') or ''}".strip() for ov in st.get("overlays", []) if LONG and ov["type"] in LONG_DROP]
if dropped: print(f"!! long video: left out {len(dropped)} overlay(s) Shorts-only since 21/29 Nov: {', '.join(dropped)}")
for ov in st.get("overlays", []):
    if LONG and ov["type"] in LONG_DROP: continue
    o = {k: v for k, v in ov.items() if k not in ("from", "to", "at")}
    o["t0"] = T(ov.get("from", ov.get("at")))
    o["t1"] = T(ov["to"]) if "to" in ov else o["t0"] + 2.5
    if "shade" in ov: o["shade"] = T(ov["shade"])   # cut overlay: when the removed strips get tinted
    if isinstance(ov.get("point"), str):
        pt = st["images"][ov.get("img", MAIN)]["points"][ov["point"]]; o["point"] = {"x": pt[0], "y": pt[1]}
    overlays.append(o)

if LONG:   # the film's title and a chapter card never share the screen (Gigi, 29 Nov 2026): ≥ 0.8 s between cards
    cards = sorted((o for o in overlays if o["type"] in ("title", "chapter")), key=lambda o: o["t0"])
    for a, b in zip(cards, cards[1:]):
        if b["t0"] < a["t1"] + 0.8:
            nb = round(a["t1"] + 0.8, 3)
            print(f"!! long video: {b['type']} '{b.get('text')}' collided with {a['type']} '{a.get('text')}': moved from {b['t0']:.2f} to {nb:.2f} s (give the title its own pause)")
            b["t1"] = round(max(b["t1"], nb + 2.2), 3); b["t0"] = nb


def next_teaser():
    """Text for the silent NEXT card: the `teaser` of the next story on the schedule (PLAYBOOK §1, 1 Nov).
    story.json "next": "<text>" overrides it; "next": false switches the card off (manual builds outside the schedule)."""
    if "next" in st: return (st["next"] or "").strip() or None
    try: sch = sorted(json.load(open(os.path.join(ROOT, "schedule.json"))), key=lambda e: e["date"])
    except (OSError, ValueError): return None
    idx = [i for i, e in enumerate(sch) if e["slug"] == slug]
    if not idx: return None
    for e in sch[idx[0] + 1:]:                     # the next reel in posting order (two a day: the evening one is "next")
        try: status = json.load(open(os.path.join(STORIES, e["slug"], "state.json"))).get("status", "draft")
        except (OSError, ValueError): status = "draft"
        if status in ("rejected", "skipped", "posted"): continue
        try: return (json.load(open(os.path.join(STORIES, e["slug"], "story.json"))).get("teaser") or "").strip() or None
        except (OSError, ValueError): return None   # the next story isn't written yet: no card (never tease the wrong day)
    return None


def full_film():
    """a trailer Short (story.json "related_long"): its end card points to the long video instead of tomorrow's reel -
    the long one's thumbnail and title, and an arrow down to YouTube's Related video link (YouTube's own advice: a visual
    cue in the last seconds). The thumbnail is the long's out/thumb_a.jpg (committed with it)."""
    lg = st.get("related_long")
    if LONG or not lg: return None
    try: lst = json.load(open(os.path.join(STORIES, lg, "story.json")))
    except (OSError, ValueError): print(f"!! related_long '{lg}': no such story"); return None
    title = (lst.get("youtube", {}).get("titles") or [lst.get("meta", {}).get("painting", "")])[0]
    card = {"type": "next", "kicker": "THE FULL FILM", "text": title, "arrow": True}
    th = os.path.join(STORIES, lg, "out", "thumb_a.jpg")
    if os.path.exists(th):
        im = Image.open(th).convert("RGB"); im.thumbnail((760, 760), Image.LANCZOS)
        im.save(os.path.join(pub, "fullfilm.jpg"), quality=90); card["img"] = f"stories/{slug}/fullfilm.jpg"
    else: print(f"!! related_long '{lg}': no out/thumb_a.jpg yet, the full-film card shows the title only")
    return card


film = full_film()
teaser = None if (LONG or film or LOOP) else next_teaser()
film_line = next((l for l in tl["lines"][:-1] if "film on our channel" in l["text"].lower()), None) if LOOP else None
if film and LOOP:   # a looping trailer Short: the film card sits on the line that announces it, inside the story, never at the end
    if not film_line: raise SystemExit('loop + related_long: say "The whole story is a film on our channel." before the last beat')
    after = next(l["s"] for l in tl["lines"] if l["s"] > film_line["s"])
    overlays.append({**film, "t0": round(film_line["s"] - 0.1, 3), "t1": round(after - 0.1, 3)})
    print(f"FULL FILM card: {film['text']} ({film_line['s']:.1f}-{after:.1f} s)")
elif film:
    t0 = round(tl["lines"][-1]["e"] + 0.6, 3)
    if tl["duration"] - t0 < 1.8: print(f"!! the FULL FILM card gets only {tl['duration'] - t0:.1f} s: set \"tail\": 2.6")
    overlays.append({**film, "t0": t0, "t1": tl["duration"] + 1})
    print(f"FULL FILM card: {film['text']}" + (" (with thumbnail)" if film.get("img") else ""))
elif teaser:
    t0 = round(tl["lines"][-1]["e"] + 0.6, 3)   # after the last caption has gone
    if tl["duration"] - t0 < 1.2: print(f"!! the NEXT card gets only {tl['duration'] - t0:.1f} s: set \"tail\": 2.2 and re-run from step 1")
    overlays.append({"type": "next", "kicker": "NEXT", "text": teaser, "t0": t0, "t1": tl["duration"] + 1})
    print(f"NEXT card: {teaser}")
elif LOOP: print("NEXT card: none (this Short loops)")
elif not LONG:
    print("NEXT card: none (no teaser for the next scheduled story)")
for f in st.get("flashes", []): flashes.append(T(f))
nocap = [[T(a), T(b)] for a, b in st.get("nocap", [])]
if film_line: nocap.append([round(film_line["s"] - 0.3, 3), round(film_line["e"] + 1.7, 3)])   # the card carries these words
words = [{"line": l["id"], "words": [{"w": w["w"], "s": w["s"], "e": w["e"], **({"em": 1} if w.get("em") else {})} for w in l["words"]]}
         for l in tl["lines"]]
sfx = [{"t": T(x["at"]), "fx": x["fx"], "gain": x.get("gain", 0.5)} for x in st.get("sfx", [])]
music = dict(st.get("music", {}))
if "sections" in music: music["sections"] = {k: [T(a), T(b)] for k, (a, b) in music["sections"].items()}
if "heartbeat" in music: music["heartbeat"] = [T(music["heartbeat"][0]), T(music["heartbeat"][1])]
if "segments" in music: music["segments"] = [{**g, "t": T(g["at"])} for g in music["segments"]]
if "drops" in music: music["drops"] = [[T(a), T(b)] for a, b in music["drops"]]

resolved = {"slug": slug, "format": st.get("format", "reel"), "duration": tl["duration"], "audio": f"stories/{slug}/audio.wav", "images": images, "shots": shots,
            "overlays": overlays, "flashes": sorted(flashes), "shakes": sorted(shakes), "words": words, "nocap": nocap, "maps": maps,
            "style": st.get("style", {}), "cuts": cuts, "sfx": sfx, "music": music,
            "loop": LOOP, "silent": bool(st.get("silent"))}   # FORMULAS.md F3: captions only, the narration is muted in the mix
json.dump(resolved, open(os.path.join(sdir, "build", "resolved.json"), "w"), ensure_ascii=False)

# ---------- publish every built story to the studio (one composition per story: reel-<slug>) ----------
allst = {}
for rj in sorted(glob.glob(os.path.join(STORIES, "*", "build", "resolved.json"))):
    d = json.load(open(rj))
    for k in ("cuts", "sfx", "music"): d.pop(k, None)
    allst[d["slug"]] = d
open(os.path.join(STUDIO, "src", "reel", "stories.ts"), "w").write(
    "// generated by pipeline/build_story.py — do not edit\nexport const STORIES: Record<string, any> = " + json.dumps(allst, ensure_ascii=False) + ";\n")
print(f"resolved {slug}: {len(shots)} shots, {len(overlays)} overlays, {tl['duration']:.1f} s")
