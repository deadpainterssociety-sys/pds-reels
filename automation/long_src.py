"""Original files from Wikimedia Commons for a long video, fetched on a GitHub runner (workflow long-src.yml).

Long videos are rendered by Claude outside CI, where Wikimedia answers HTTP 429 to almost every original download from
the shared cloud address. A runner gets them patiently, and the files are kept with the story's sources in its private
release (reel-<slug> src.tar, `release.py upload-src`), so they are not lost when a session ends. Claude then restores
them with `python automation/release.py download-src <slug>` (or `gh api` for a large src.tar).

usage (CI): python automation/long_src.py <slug> "name=File:Title.jpg|music/m_x=File:Piece.ogg|…" [--minutes 40]
  each file lands in stories/<slug>/src/<name><extension of the original>; images that stay refused after half the time
  fall back to the largest standard-width thumbnail (audio has none: originals only). Prints what it got.
  "name=?van Eyck Arnolfini" searches Commons on the runner and fetches the 2 best matches as name_1, name_2
  ("?3 …" = 3 of them): for when this machine's address is rate-limited for searches too.
"""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import commons as C

slug, spec = sys.argv[1], sys.argv[2]
limit = 60 * (float(sys.argv[sys.argv.index("--minutes") + 1]) if "--minutes" in sys.argv else 40)
src = os.path.join(ROOT, "stories", slug, "src")
jobs = {}
for item in filter(None, (x.strip() for x in spec.split("|"))):
    name, title = item.split("=", 1)
    jobs[name.strip()] = title.strip()


def ranked(q, k):
    """the k best-ranked Commons images (≥ 1200 px) for a search; patient with the API's "maxlag" answers"""
    for i in range(10):
        r = C.api(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=20, prop="imageinfo", iiprop="size|mime")
        if "error" in r: time.sleep(5 + 3 * i); continue
        ps = [x for x in r.get("query", {}).get("pages", {}).values() if x.get("imageinfo", [{}])[0].get("mime") in ("image/jpeg", "image/png")
              and min(x["imageinfo"][0]["width"], x["imageinfo"][0]["height"]) >= 1200]
        return [x["title"] for x in sorted(ps, key=lambda x: x.get("index", 99))[:k]]
    return []


for name, title in list(jobs.items()):   # "name=?a search" or "name=?3 a search": fetch the 2 (or 3) best matches (27 Dec 2026)
    if not title.startswith("?"): continue
    del jobs[name]; q = title[1:].strip(); k = 2
    if q[:2].strip().isdigit() and q[1] == " ": k, q = int(q[0]), q[2:]
    for j, t in enumerate(ranked(q, k)): jobs[f"{name}_{j + 1}"] = t; print(f"search {name}_{j + 1}: {t}", flush=True)
    time.sleep(2)
info = {}
for name, title in jobs.items():
    try: info[name] = C.info(title)
    except (SystemExit, KeyError) as e: print(f"!! {name}: {title} {e}")
    time.sleep(1)
todo = {n: t for n, t in jobs.items() if n in info}
t0 = time.time()
while todo and time.time() - t0 < limit:
    for name in list(todo):
        i = info[name]; ext = os.path.splitext(i["url"])[1].lower()
        path = os.path.join(src, name + ext)
        if os.path.exists(path) and os.path.getsize(path) > 1000: del todo[name]; continue
        data, how = None, "original"
        huge = ext in (".jpg", ".jpeg", ".png") and i["w"] * i["h"] > 40e6 and i["w"] > C.STD_WIDTHS[0]   # 3840 px is plenty for a video
        try:
            data = C.fetch(C.thumb_url(i["url"], C.STD_WIDTHS[0]) if huge else i["url"], tries=1)
            if huge: how = f"thumb {C.STD_WIDTHS[0]}px"
        except Exception: data = None
        if data is None and ext in (".jpg", ".jpeg", ".png", ".tif", ".tiff") and time.time() - t0 > limit / 2:
            for w in C.STD_WIDTHS:
                if w >= i["w"]: continue
                try:
                    data = C.fetch(C.thumb_url(i["url"], w) + (".jpg" if ext in (".tif", ".tiff") else ""), tries=1)
                    how = f"thumb {w}px"; path = os.path.join(src, name + (".jpg" if ext in (".tif", ".tiff") else ext)); break
                except Exception: time.sleep(3)
        if data and len(data) > 1000:
            os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "wb").write(data); del todo[name]
            print(f"{name}{ext}: {how}, {len(data) // 1024} KB, {i['w']}x{i['h']} ({i['license']}) {i['title']}", flush=True)
        time.sleep(6)
    if todo: time.sleep(15)
print("missing:", list(todo) or "none")
