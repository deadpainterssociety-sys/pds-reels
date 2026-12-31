"""Look through Wikimedia Commons for many pictures at once (31 Dec 2026, for the match-cut Shorts), on a GitHub runner
(workflow scout.yml): this chat's shared address is rate-limited. Small previews and a list go to the private release
reel-<slug> (src.tar), Claude looks at them there and then fetches the chosen originals with long-src.yml.

usage (CI): python automation/scout.py <slug> "cat:Medieval miniatures of cats|bestiary crocodile manuscript|…" [--n 60]
"""
import hashlib, json, os, sys, time, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import commons as C
slug, spec = sys.argv[1], sys.argv[2]; N = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 60
out = os.path.join(ROOT, "stories", slug, "src"); os.makedirs(out, exist_ok=True); LP = os.path.join(out, "list.json")
L = json.load(open(LP)) if os.path.exists(LP) else {}


def api(**p):
    for i in range(12):
        try: r = C.api(**p)
        except Exception as e: print("  api:", str(e)[:80]); time.sleep(10 + 5 * i); continue
        if "error" in r: time.sleep(5 + 3 * i); continue
        return r
    return {}


for q in filter(None, (x.strip() for x in spec.split("|"))):
    got, cont = [], {}
    while len(got) < N:
        g = dict(generator="categorymembers", gcmtitle="Category:" + q[4:], gcmtype="file", gcmlimit=50) if q.startswith("cat:") else dict(generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=min(50, N))
        r = api(action="query", prop="imageinfo", iiprop="size|mime|extmetadata", iiextmetadatafilter="LicenseShortName|ImageDescription|Artist", **g, **cont)
        for p in r.get("query", {}).get("pages", {}).values():
            i = (p.get("imageinfo") or [None])[0]
            if i and i.get("mime", "").startswith("image/") and i["mime"] != "image/svg+xml":
                md = {k: v["value"] for k, v in i.get("extmetadata", {}).items()}
                got.append(dict(t=p["title"], w=i["width"], h=i["height"], lic=md.get("LicenseShortName"), desc=str(md.get("ImageDescription", ""))[:400], artist=str(md.get("Artist", ""))[:120], rank=p.get("index", 0)))
        cont = r.get("continue") or {}
        if not cont: break
        time.sleep(1)
    L[q] = [x["t"] for x in sorted(got, key=lambda x: x["rank"])][:N]
    for x in got: L.setdefault("files", {})[x["t"]] = x
    print(f"{q}: {len(L[q])}", flush=True); json.dump(L, open(LP, "w"), ensure_ascii=False); time.sleep(1)
want = list(dict.fromkeys(t for q in L if q != "files" for t in L[q])); t0 = time.time(); miss = 0
for t in want:
    n = t[5:].replace(" ", "_"); m = hashlib.md5(n.encode()).hexdigest(); p = os.path.join(out, m[:12] + ".jpg"); x = L["files"][t]
    if os.path.exists(p) and os.path.getsize(p) > 500: continue
    url = f"https://upload.wikimedia.org/wikipedia/commons/{m[0]}/{m[:2]}/{urllib.parse.quote(n)}"
    if x["w"] > 500: url = C.thumb_url(url, 500) + (".jpg" if n.lower().endswith((".tif", ".tiff")) else "")
    try: open(p, "wb").write(C.fetch(url, tries=6))
    except Exception as e: miss += 1; print("  !!", t[:70], str(e)[:80], flush=True)
    time.sleep(0.6)
    if time.time() - t0 > 60 * 55: print("time is up"); break
print(f"{len(want)} files listed, {miss} missed, {round((time.time() - t0) / 60)} min")
