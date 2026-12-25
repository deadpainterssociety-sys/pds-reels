"""Checks a long video's story before it is voiced and rendered (LONG.md; workflow longform.yml).
usage: python automation/validate_long.py <slug>      prints the problems; exit 1 if there are any
"""
import datetime, json, math, os, re, sys
from common import ROOT, unsourced_facts, source_domains, weak_source, risky_music, repeated_music, famous_untitled, missing_chirp_ipa, hyphen_respellings, anglicised_ipa


def words(t): return len(re.sub(r"[*_]", "", t).split())


def check(slug, light=False):
    """light: only the story itself (a fresh checkout has no src/, build/ or out/)"""
    d = os.path.join(ROOT, "stories", slug)
    p = []
    try: st = json.load(open(os.path.join(d, "story.json")))
    except (OSError, ValueError) as e: return [f"story.json unreadable: {e}"]
    if st.get("format") != "long": p.append('format must be "long"')
    for f in ("script.py", "plan.py", "visuals.py", "facts.json"):
        if not os.path.exists(os.path.join(d, f)): p.append(f"missing {f}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", st.get("slot", "")): p.append('top-level "slot": "YYYY-MM-DD" missing')
    # E4 (EXPERIMENTS.md, Gigi 28 Nov 2026): the Saturday film is the short arm, 4–6 minutes; Monday and Thursday stay 6–8
    short = False
    try:
        day = datetime.date.fromisoformat(st.get("slot", ""))
        if datetime.date(2026, 12, 5) <= day <= datetime.date(2027, 1, 2):
            short = day.weekday() == 5
            want = {"id": "E4", "arm": "B" if short else "A"}
            if {k: (st.get("experiment") or {}).get(k) for k in want} != want: p.append(f'"experiment": {json.dumps(want)} missing (E4: Saturday films are arm B, 4–6 min)')
        else: short = (st.get("experiment") or {}).get("id") == "E4" and st["experiment"].get("arm") == "B"
    except ValueError: pass
    lines = st.get("lines", [])
    texts = [" ".join(x[0] for x in l["perf"]) for l in lines]
    n = sum(words(t) for t in texts)
    if short and not 520 <= n <= 850: p.append(f"{n} spoken words (E4 arm B, 4–6 min: want 560–800)")
    if not short and not 800 <= n <= 1200: p.append(f"{n} spoken words (want 850–1,100)")
    if texts:
        first = re.sub(r"[*_]", "", texts[0])
        if words(first) > 12: p.append(f"line 1 has {words(first)} words (≤ 10: one claim about the painting)")
        if re.search(r"\b1\d{3}\b|\b20\d\d\b", first): p.append("line 1 has a date: dates go later")
        if re.match(r"\s*It hangs in", texts[-1]): p.append('long videos no longer end on "It hangs in…" (Gigi, 29 Nov 2026: Shorts only): end on the reflective line')
    facts = st.get("facts", [])
    if len(facts) < 18: p.append(f"{len(facts)} facts (want 20–30, one per narrated claim)")
    if any(not f.get("source", "").startswith("http") for f in facts): p.append("a fact without a source URL")
    # Gigi, 5 Dec 2026: pronunciation and music copyright
    miss = missing_chirp_ipa(st)
    if miss: p.append(f"no chirp_ipa for {', '.join(miss[:8])}: give every non-English name its IPA (BE VERY CAREFUL WITH PRONUNCIATION)")
    ang = anglicised_ipa(st)
    if ang: p.append(f"chirp_ipa for {', '.join(ang)} differs from the checked pronunciation in pipeline/pronounce.json: remove it from the story")
    hy = hyphen_respellings(st)
    if hy: p.append(f"hyphenated chirp_say respelling for {', '.join(hy)}: Chirp spells those out letter by letter; use chirp_ipa")
    rm = risky_music(st)
    if rm: p.append(f"recording at risk of a copyright claim: {rm[0][:90]} (famous performer/label transfer; pipeline/music_blocklist.json)")
    weak = unsourced_facts(facts)   # Gigi, 28 Nov 2026: reliable sources first, Wikipedia only as a pointer (LONG.md step 2)
    if weak: p.append(f"{len(weak)} fact(s) rest only on Wikipedia/blogs/social media: add a museum, scholar, archive, catalogue or serious newspaper URL, or cut the claim (first: {weak[0][:70]})")
    imgs = st.get("images", {})
    main = st.get("meta", {}).get("image")
    if main not in imgs: p.append("meta.image is not one of the images")
    for k, im in imgs.items():
        f = os.path.join(d, im.get("file", ""))
        if not light and not os.path.exists(f): p.append(f"image {k}: {im.get('file')} not downloaded")
    for t in st.get("music", {}).get("tracks", []):
        if not light and not os.path.exists(os.path.join(d, t.get("file", ""))): p.append(f"music {t.get('file')} not downloaded")
        if not t.get("credit"): p.append(f"music {t.get('file')} has no credit line")
    rep = repeated_music(st, st.get("slot"), long=True)   # Gigi, 25 Dec 2026: more creative with music
    if rep: p.append(f"music used by another film within 14 days: {'; '.join(rep)}. Pick others: python pipeline/music_pick.py --long <mood>")
    yt = st.get("youtube", {})
    titles = yt.get("titles", [])
    if len(titles) != 2: p.append("youtube.titles: two titles (A and B)")
    fam = famous_untitled(st, titles)   # Gigi, 25 Dec 2026: the Dead Christ film never named Dostoevsky in its title
    if fam and not yt.get("fame_note"): p.append(f"the film says {', '.join(f'{f} {k} times' for f, k in fam)} and no title does: put the famous name in title A (or, if it truly doesn't belong there, say why in youtube.fame_note)")
    for t in titles:
        if len(t) > 60: p.append(f"title over 60 characters: {t}")
    for k in ("description_lead", "hashtags", "credits", "sources", "thumbnail", "intro_chapter", "outro_chapter", "pinned_comment"):
        if not yt.get(k): p.append(f"youtube.{k} missing")
    ws = [u for x in yt.get("sources", []) for u in source_domains(x if isinstance(x, str) else json.dumps(x)) if weak_source(u)]
    if len(ws) > 2: p.append(f"youtube.sources lists {len(ws)} Wikipedia/blog links (max 2: the public list shows museums, scholars, archives, newspapers)")
    if re.search("[\\u2764\\u2665\\U0001F5A4\\U0001F90D\\U0001F90E\\U0001F9E1\\U0001F49B-\\U0001F49F\\U0001F493-\\U0001F498\\U0001FA75-\\U0001FA77]", json.dumps(yt, ensure_ascii=False)):
        p.append("a heart emoji in the youtube fields: our signature is 👁️ (PLAYBOOK, 23 Nov)")
    credits = " ".join(yt.get("credits", []))
    for k, im in imgs.items():
        c = im.get("credit")
        if c:
            author = re.search(r"photo (?:by )?([^,]+),", c)
            if author and author.group(1).strip() not in credits: p.append(f"CC image {k}: '{author.group(1).strip()}' missing from youtube.credits")
            if not any(o.get("type") == "credit" for o in st.get("overlays", [])): p.append("CC images need an on-screen credit overlay")
    ov = st.get("overlays", [])
    if any(o.get("type") == "year" for o in ov): p.append("big date cards (year overlays) are not allowed in long videos")
    ch = [o for o in ov if o.get("type") == "chapter"]
    if short and not 3 <= len(ch) <= 5: p.append(f"{len(ch)} chapter cards (E4 arm B: want 3–4)")
    if not short and not 4 <= len(ch) <= 7: p.append(f"{len(ch)} chapter cards (want 4–6)")
    # bare-minimum text on screen (Gigi, 28 Nov 2026: "it loses class and elegance"); LONG.md step 5
    cnt = lambda t: sum(1 for o in ov if o.get("type") == t)
    for t, mx in (("label", 6 if short else 8), ("lower", 4), ("quote", 2), ("stamp", 0)):
        if cnt(t) > mx: p.append(f"{cnt(t)} '{t}' overlays (max {mx}: bare-minimum text on screen)")
    if any(len(o.get("text", "")) > 28 for o in ov if o.get("type") == "label"): p.append("a label over 28 characters: place · year, nothing more")
    if any(len((o.get("text") or "").split()) > 4 for o in ch): p.append("a chapter card over 4 words")
    names = {o.get("text") for o in ch}
    if yt.get("outro_chapter") in names: p.append("outro_chapter repeats a chapter name")
    for t in ("ring", "hotspot", "pin"):   # Gigi, 29 Nov 2026: detail circles and the museum pin are Shorts-only
        if cnt(t) and not light: p.append(f"{cnt(t)} '{t}' overlay(s): not in long videos since 29 Nov (circles look unelegant; the film ends on a clean frame)")
    if not light: p += built_problems(d, st)
    if not light:
        for f in ("thumb_a.jpg", "thumb_b.jpg"):
            if not os.path.exists(os.path.join(d, "out", f)): p.append(f"out/{f} missing (python pipeline/thumb.py {slug})")
        if not os.path.exists(os.path.join(d, "build", "resolved.json")): p.append("never built (build_story.py)")
    return p


def built_problems(d, st):
    """checks on the built timing (build/resolved.json + build/timeline.json): Gigi, 29 Nov 2026"""
    p = []
    try: rs = json.load(open(os.path.join(d, "build", "resolved.json"))); tl = json.load(open(os.path.join(d, "build", "timeline.json")))
    except (OSError, ValueError): return p
    ov, shots, last = rs.get("overlays", []), rs.get("shots", []), tl["lines"][-1]["e"]
    cards = sorted((o for o in ov if o.get("type") in ("title", "chapter")), key=lambda o: o["t0"])
    for a, b in zip(cards, cards[1:]):
        if b["t0"] < a["t1"] + 0.8: p.append(f"'{a.get('text')}' and '{b.get('text')}' share the screen: the title and chapter cards need ≥ 0.8 s between them")
    end = next((o for o in ov if o.get("type") == "end"), None)
    if not end: p.append("no end screen overlay")
    else:   # the closing frame: ~5 s of the painting alone with the music, after the last line and before the end screen
        if end["t0"] - last < 4.5: p.append(f"only {end['t0'] - last:.1f} s between the last line and the end screen (want 5–6 s: the painting alone with the music)")
        sh = [x for x in shots if x["t"] < end["t0"] - 0.5]
        fin = sh[-1] if sh else None
        if not fin or fin["img"] != st.get("meta", {}).get("image") or fin["t"] > last + 0.8: p.append("the closing frame (from the last line to the end screen) must be ONE shot of the main painting")
        elif max(fin["from"][2], fin["to"][2]) > 1.15 or fin.get("gray") or fin.get("frame"): p.append("the closing frame shows the whole painting or most of it, in colour (pose \"whole\" or \"full@1.0\")")
        busy = [o.get("type") for o in ov if o.get("type") not in ("end", "credit") and o["t1"] > last + 0.6 and o["t0"] < end["t0"]]
        if busy: p.append(f"text on the closing frame: {', '.join(busy)} (it stays clean)")
    dur = [(b["t"] - a["t"], a) for a, b in zip(shots, shots[1:])]
    short = [x for x in dur if x[0] < 3.0 and x[1]["t"] > 12]
    if len(short) > 4: p.append(f"{len(short)} shots under 3 s after the cold open (max 4: let the pictures breathe; 5–8 s is the norm)")
    fast = [a["t"] for t, a in dur if t > 0 and abs(math.log(a["to"][2] / a["from"][2])) / t > 0.035]
    if fast: p.append(f"{len(fast)} shot(s) zoom faster than 3.5 %/s (at {', '.join(f'{x:.0f}' for x in fast[:5])} s): slower, gentler moves")
    return p


if __name__ == "__main__":
    slug = sys.argv[1]
    probs = check(slug)
    print("PROBLEMS:\n- " + "\n- ".join(probs) if probs else f"{slug}: OK")
    sys.exit(1 if probs else 0)
