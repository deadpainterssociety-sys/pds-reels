r"""Shared helpers for the automatic pipeline. Everything is stored in the repo, so every GitHub Actions job is stateless:

  config.json                    settings (timezone, publish window, platforms, buffer...)
  schedule.json                  [{"date": "2026-11-03", "slug": "caravaggio-goliath"}]   one reel per day
  stories/<slug>/state.json      {"status": ..., per-platform ids/urls, revision notes}
  automation/bot_state.json      Telegram update offset, linked chat id, pending "changes" request

Story status flow:
  draft -> built -> sent -> approved -> posted          (draft = written + checked by Claude, not rendered yet)
                     |  \-> skipped                     (you pressed Skip)
                     \-> revising -> sent               (you asked for changes; Claude redoes it and sends it again)
"""
import datetime, json, os, re, sys, zoneinfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = json.load(open(os.path.join(ROOT, "config.json")))
TZ = zoneinfo.ZoneInfo(CONFIG.get("timezone", "Europe/Madrid"))
ACTIVE = ("draft", "built", "sent", "revising", "approved")


def now():
    fake = os.environ.get("DPS_NOW")          # tests: pretend it is this local time ("2026-11-02T18:05")
    return datetime.datetime.fromisoformat(fake).replace(tzinfo=TZ) if fake else datetime.datetime.now(TZ)
def today(): return now().date().isoformat()


def jload(path, default):
    p = os.path.join(ROOT, path)
    return json.load(open(p)) if os.path.exists(p) else default


def jsave(path, data):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    tmp = p + ".tmp"; json.dump(data, open(tmp, "w"), indent=1, ensure_ascii=False); os.replace(tmp, p)


def schedule(): return jload("schedule.json", [])
def save_schedule(s): jsave("schedule.json", sorted(s, key=lambda e: e["date"]))   # stable: same-day order = slot order


# Posting slots (Madrid time). Two a day from 5 Nov 2026: the first scheduled reel of a day goes out at slots[0],
# the second at slots[1]. A reel approved late goes out as soon as it's approved (until publish_until).
# "slots_from" in config.json changes them from a date on ({"2027-01-01": ["17:00", "21:00"]}): the latest date reached wins,
# so a change can be saved days ahead and the reels written for those days are planned with their own slots (25 Dec 2026).
def slots(date=None):
    d = date or today(); s = CONFIG.get("slots") or [CONFIG.get("publish_window", ["18:00"])[0]]
    for k, v in sorted((CONFIG.get("slots_from") or {}).items()):
        if k <= d and v: s = v
    return list(s)
def per_day(date=None): return len(slots(date))
def publish_until(): return CONFIG.get("publish_until") or CONFIG.get("publish_window", ["", "22:30"])[1]
DROPPED = ("rejected", "skipped")


def day_entries(date, sch=None):
    """that day's reels that still count (not rejected/skipped), in slot order"""
    return [e for e in (sch if sch is not None else schedule()) if e["date"] == date and state(e["slug"])["status"] not in DROPPED]


def slot_time(slug):
    d = date_for(slug)
    if not d: return slots()[0]
    names = [e["slug"] for e in day_entries(d)]
    i = names.index(slug) if slug in names else 0
    return slots(d)[min(i, per_day(d) - 1)]


def slug_for(date):
    for e in schedule():
        if e["date"] == date: return e["slug"]
    return None


def date_for(slug):
    for e in schedule():
        if e["slug"] == slug: return e["date"]
    return None


def state(slug): return jload(f"stories/{slug}/state.json", {"status": "draft"})


def set_state(slug, **kv):
    s = state(slug); s.update(kv); s["updated"] = now().isoformat(timespec="seconds")
    jsave(f"stories/{slug}/state.json", s); return s


def story(slug): return jload(f"stories/{slug}/story.json", {})


def upcoming(statuses=ACTIVE, from_date=None):
    """scheduled stories from a date on (default today) whose status is in `statuses`, in date order"""
    d0 = from_date or today()
    return [e for e in schedule() if e["date"] >= d0 and state(e["slug"])["status"] in statuses]


def out_dir(slug): return os.path.join(ROOT, "stories", slug, "out")


def captions(slug):
    """parse out/caption.txt (written by pipeline/finalize.py) -> {instagram, tiktok, youtube_title, youtube_desc}"""
    txt = open(os.path.join(out_dir(slug), "caption.txt")).read()
    sec = {m.group(1): m.group(2).strip() for m in re.finditer(r"=== (INSTAGRAM|TIKTOK|YOUTUBE)[^\n]*===\n(.*?)(?=\n=== |\Z)", txt, re.S)}
    yt = sec.get("YOUTUBE", "")
    title = yt.splitlines()[0].replace("Title:", "").strip() if yt else ""
    desc = yt.split("Description:\n", 1)[1].strip() if "Description:\n" in yt else ""
    return {"instagram": sec.get("INSTAGRAM", ""), "tiktok": sec.get("TIKTOK", ""), "youtube_title": title, "youtube_desc": desc}


def title_of(slug):
    st = story(slug); m = st.get("meta", {})
    q = re.sub(r"<[^>]+>", "", st.get("cover", {}).get("question", ""))
    return f"{m.get('painter', slug)}, {m.get('painting', '')} — “{q}”".strip()


# ---------------------------------------------------------------- Shorts <-> long videos (YouTube "Related video" links)
def _norm_title(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", re.sub(r"\(.*?\)", "", t or "")).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return re.sub(r"^(the|a|an|portrait of( the)?) ", "", t)


def same_painting(a, b):
    """two story.json dicts about the same painting: same painter's surname and the same title (a Short's title may add
    a detail in brackets or after the long one's: 'The Garden of Earthly Delights (right panel, Hell)'), or the same main file"""
    ma, mb = a.get("meta", {}), b.get("meta", {})
    main = lambda st, m: (st.get("images", {}).get(m.get("image"), {}) or {}).get("commons")
    if main(a, ma) and main(a, ma) == main(b, mb): return True
    sur = lambda m: (_norm_title(m.get("painter", "")).split() or [""])[-1]
    if not sur(ma) or sur(ma) != sur(mb): return False
    ta, tb = _norm_title(ma.get("painting")), _norm_title(mb.get("painting"))
    return bool(ta and tb) and (ta == tb or ta.startswith(tb + " ") or tb.startswith(ta + " "))


def _story_slugs(): return sorted(d for d in os.listdir(os.path.join(ROOT, "stories")) if os.path.isfile(os.path.join(ROOT, "stories", d, "story.json")))
def is_long(slug): return slug.endswith("-long") or story(slug).get("format") == "long"
def is_main_short(slug):   # an English Short of the main channel (not a long video, not the Spanish edition)
    return not is_long(slug) and not slug.endswith("-es") and not str(story(slug).get("lang", "en")).startswith("es")


def long_public(slug):
    s = state(slug)
    try: return bool(s.get("youtube_url")) and datetime.datetime.fromisoformat(s["publish_at"]) <= now()
    except (KeyError, ValueError, TypeError): return False


def long_title(slug):
    t = story(slug).get("youtube", {}).get("titles") or [""]
    return t[0] or story(slug).get("meta", {}).get("painting", slug)


def long_for_short(slug):
    """the long video a Short belongs to: story.json "related_long" (a trailer Short; false = none), else the long video
    of the same painting (newest first)"""
    st = story(slug)
    if "related_long" in st: return st["related_long"] or None
    for d in sorted((d for d in _story_slugs() if is_long(d)), reverse=True):
        if same_painting(st, story(d)): return d
    return None


def shorts_for_long(slug):
    """English main-channel Shorts of the same painting as this long video (any status), oldest first"""
    lg = story(slug)
    return [d for d in _story_slugs() if is_main_short(d) and long_for_short(d) == slug
            and (story(d).get("related_long") == slug or same_painting(story(d), lg))]


# Sources (Gigi, 28 Nov 2026: "prioritise reliable sources, less Wikipedia"; pedants caught shaky claims). These may
# help you find leads but never carry a claim alone: every fact needs at least one source outside this list.
WEAK_SOURCES = ("wikipedia.org", "wikiwand.com", "wikimedia.org", "wikiart.org", "fandom.com", "thecollector.com",
                "artincontext.org", "dailyartmagazine.com", "mymodernmet.com", "artst.org", "artble.com", "totallyhistory.com",
                "medium.com", "substack.com", "blogspot.", "wordpress.", "tumblr.com", "reddit.com", "quora.com", "pinterest.",
                "youtube.com", "youtu.be", "facebook.com", "instagram.com", "tiktok.com", "twitter.com", "x.com", "threads.net",
                "listverse.com", "ranker.com", "allthatsinteresting.com", "boredpanda.com", "grunge.com", "ripleys.com",
                "ancient-origins.net", "historyofyesterday.com", "owlcation.com", "ebsco.com/research-starters")


def source_domains(src):
    """the URLs of a fact's "source" field ("https://a ; https://b"), as lowercase host+path strings"""
    return [re.sub(r"^https?://(www\.)?", "", u.strip().lower()) for u in re.findall(r"https?://[^\s;,]+", src or "")]


def weak_source(url):
    h = "." + url.split("/")[0]
    for w in WEAK_SOURCES:
        if "/" in w and ("." + url).find("." + w) >= 0: return True
        if w.endswith(".") and ("." + w) in h + ".": return True
        if not w.endswith(".") and "/" not in w and h.endswith("." + w): return True
    return False


def unsourced_facts(facts):
    """the claims whose sources are all weak (or have no URL at all): each needs a museum, scholar, archive, catalogue,
    book or serious newspaper behind it"""
    return [f.get("claim", "?") for f in facts if not any(not weak_source(u) for u in source_domains(f.get("source", "")))]


def risky_music(st):
    """recordings that risk a Content ID claim (pipeline/music_blocklist.json; Gigi, 5 Dec 2026)"""
    b = json.load(open(os.path.join(ROOT, "pipeline", "music_blocklist.json")))
    out = []
    for t in (st.get("music") or {}).get("tracks", []):
        c = t.get("commons", "") or ""
        if c in b["claimed"] or any(re.search(p, c, re.I) for p in b["risky_patterns"]): out.append(c)
    return out


# --- music variety (Gigi, 25 Dec 2026: "I feel you are using the same three tracks in every short, and that DOES look
# copy paste"): no piece twice within MUSIC_GAP days, Shorts and films counted apart.
MUSIC_GAP = {"short": 10, "long": 14}


def music_library(): return jload("pipeline/music_library.json", {"pieces": []})["pieces"]


def music_pieces(st):
    """the pieces a story uses: the library's name when the recording is in it ("also" = our earlier recordings of it), else the file"""
    ids = {f: p["piece"] for p in music_library() for f in [p["commons"], *p.get("also", [])]}
    return {ids.get(t.get("commons"), t.get("commons") or os.path.basename(t.get("file", ""))) for t in (st.get("music") or {}).get("tracks") or []}


def music_near(date, long=False, but=None):
    """{piece: (slug, date)} used by the other Shorts (or films) within MUSIC_GAP days of a date, before or after it"""
    d0 = datetime.date.fromisoformat(date); gap = MUSIC_GAP["long" if long else "short"]; out = {}
    if long: near = [(s, story(s).get("slot")) for s in _story_slugs() if is_long(s)]
    else: near = [(e["slug"], e["date"]) for e in schedule() if state(e["slug"])["status"] not in DROPPED]
    for s, d in sorted((x for x in near if x[1] and x[0] != but), key=lambda x: x[1]):
        if abs((datetime.date.fromisoformat(d) - d0).days) <= gap:
            for p in music_pieces(story(s)): out[p] = (s, d)
    return out


def repeated_music(st, date, long=False):
    """["Satie, Gnossienne No. 1 (ingres-odalisque-back, 2026-12-26)", …] pieces this story shares with its neighbours"""
    if not date: return []
    near = music_near(date, long, st.get("slug"))
    return [f"{p} ({near[p][0]}, {near[p][1]})" for p in sorted(music_pieces(st)) if p in near]


# --- borrowed fame (Gigi, 25 Dec 2026: the Dead Christ film "talks about how it tormented Dostoevsky, and you didn't
# mention it in the title"): a world-famous name the film says 3+ times must be in title A or B.
FAMOUS = ("Dostoevsky", "Tolstoy", "Hitler", "Stalin", "Lenin", "Mussolini", "Göring", "Goebbels", "Napoleon", "Marie Antoinette",
          "Queen Victoria", "Henry VIII", "Robespierre", "Rasputin", "Dalí", "Picasso", "Van Gogh", "Monet", "Frida",
          "Warhol", "Freud", "Jung", "Nietzsche", "Marx", "Darwin", "Einstein", "Galileo", "Newton", "Kafka", "Proust", "Wilde",
          "Shakespeare", "Dickens", "Dante", "Poe", "Twain", "Hemingway", "Orwell", "Virginia Woolf", "Sylvia Plath", "Baudelaire",
          "Goethe", "Voltaire", "Casanova", "Sade", "Mozart", "Beethoven", "Wagner", "Rachmaninoff", "Chopin", "Bowie", "Lady Gaga",
          "Beyoncé", "Madonna Ciccone", "Hitchcock", "Tarkovsky", "Scorsese", "Churchill", "Kennedy", "Trump", "Putin", "Obama",
          "Dracula", "Jack the Ripper")


def famous_untitled(st, titles, least=3):
    """[(name, times)] famous names the narration says `least`+ times that neither title has (never the painter's own)"""
    txt = " ".join(ph[0] for l in st.get("lines", []) for ph in l.get("perf", [])).replace("*", ""); own = st.get("meta", {}).get("painter", "")
    n = [(f, len(re.findall(rf"\b{re.escape(f)}\b", txt))) for f in FAMOUS if f not in own]
    return sorted(((f, k) for f, k in n if k >= least and not any(re.search(rf"\b{re.escape(f)}\b", t, re.I) for t in titles)), key=lambda x: -x[1])


def missing_chirp_ipa(st):
    """names the final voice may mangle with no chirp_ipa (Gigi, 5 Dec 2026: "Stasiak" came out "S-T-A-shak"):
    every ipa key and every word with a non-English letter, minus story/global chirp_ipa"""
    g = {k: v for k, v in ((json.load(open(os.path.join(ROOT, "pipeline", "pronounce.json"))).get("en-us") or {}).get("chirp_ipa", {})).items() if not k.startswith("_")}
    have = {**g, **(st.get("chirp_ipa") or {})}
    names = set(st.get("ipa") or {})
    for l in st.get("lines", []):
        for ph in l.get("perf", []):
            for w in re.findall(r"[^\W\d_][\w'’-]*", ph[0].replace("*", "")):
                w = re.sub(r"['’]s$", "", w)
                if any(ord(c) > 127 and c.isalpha() for c in w): names.add(w)
    return sorted(n for n in names if n not in have and re.sub(r"['’]s$", "", n) not in have)


def anglicised_ipa(st):
    """story chirp_ipa entries that contradict the checked global ones (7 Dec 2026: Millet as mɪˈleɪ = "Millais")"""
    g = (json.load(open(os.path.join(ROOT, "pipeline", "pronounce.json"))).get("en-us") or {}).get("chirp_ipa", {})
    return [k for k, v in (st.get("chirp_ipa") or {}).items() if k in g and not k.startswith("_") and v != g[k]]


def hyphen_respellings(st):
    return [k for k, v in (st.get("chirp_say") or {}).items() if re.search(r"[A-Za-z]-[A-Za-z]", v or "")]


def env(name, required=True):
    v = os.environ.get(name, "").strip()
    if required and not v: raise SystemExit(f"missing secret/env {name}")
    return v


def gh_output(**kv):
    """write step outputs for GitHub Actions (or print when run by hand)"""
    path = os.environ.get("GITHUB_OUTPUT")
    lines = "".join(f"{k}={v}\n" for k, v in kv.items())
    if path: open(path, "a").write(lines)
    print(lines, end="")


def set_github_secret(name, value):
    """store/rotate a token as an Actions secret. Needs GH_PAT (fine-grained token on this repo with Secrets: read & write).
    The value goes through stdin, never the command line or the log."""
    import subprocess
    pat = os.environ.get("GH_PAT", "").strip()
    if not pat: print(f"!! cannot save {name}: add the GH_PAT secret (see SETUP.md)"); return False
    repo = os.environ.get("GITHUB_REPOSITORY")
    cmd = ["gh", "secret", "set", name] + (["--repo", repo] if repo else [])
    subprocess.run(cmd, input=value, text=True, check=True, env={**os.environ, "GH_TOKEN": pat}, capture_output=True)
    print(f"saved secret {name}"); return True


def die(msg): print("ERROR:", msg, file=sys.stderr); sys.exit(1)
