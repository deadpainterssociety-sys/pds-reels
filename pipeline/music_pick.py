"""Pick the music: well-known classical pieces in claim-safe recordings, minus everything our other videos used lately.

usage: python pipeline/music_pick.py [mood words …] [--date YYYY-MM-DD] [--long] [--all]
  python pipeline/music_pick.py horror madness            what is free around the next free slot, best mood match first
  python pipeline/music_pick.py --long --date 2027-01-07  for a film: what the films within 14 days don't use
The list lives in pipeline/music_library.json (viral pieces marked ★). Gigi, 25 Dec 2026: popular, varied, high quality.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "automation"))
from common import music_library, music_near, today

a = sys.argv[1:]; long = "--long" in a; every = "--all" in a
date = a[a.index("--date") + 1] if "--date" in a else None
moods = [x.lower() for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--date")]
if not date:
    import plan
    date = today() if long else plan.next_slots(1)[0][0]
near = music_near(date, long); L = music_library()
score = lambda p: sum(any(m in x.lower() for x in p["moods"] + [p["piece"], p["family"]]) for m in moods)
free = [p for p in L if every or p["piece"] not in near]
print(f"{len(free)} of {len(L)} pieces free for a {'film' if long else 'Short'} on {date}" + (f" (not used by the others within {14 if long else 10} days)" if not every else ""))
for p in sorted(free, key=lambda p: (-score(p), not p["viral"]))[: 60 if every or not moods else 14]:
    print(f"{'★' if p['viral'] else ' '} {p['id']:<16} {p['piece']}  [{p['family']}; {', '.join(p['moods'])}]" + (f"\n{'':19}{p['cues']}" if p.get("cues") else ""))
    if moods and score(p): print(f"{'':19}" + json.dumps({"file": "src/music/m_" + p["id"] + os.path.splitext(p["commons"])[1], "commons": p["commons"], "from": 0, "start": "auto", "gain_db": 0, "fade_in": 0.05, "fade_out": 1.5, "credit": p["credit"]}, ensure_ascii=False))
