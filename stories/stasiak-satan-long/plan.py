"""Writes story.json for the long video of 5 Dec 2026 (16:9): Stasiak's Allegory of Satan (National Museum in Kraków). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/stasiak-satan-long/plan.py"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from script import L

WORDS = {lid: " ".join(p[0] for p in perf).replace("...", "…").split() for lid, perf in L}
norm = lambda w: re.sub(r"[^\w']", "", w.replace("*", "").lower())


def A(lid, word=None, nth=1, end=False, off=0.0):
    """anchor: line start, or the start (end=True: end) of the nth occurrence of `word` in line `lid`"""
    if lid not in WORDS: raise SystemExit(f"no line {lid}")
    if word is None: base = lid + ("$" if end else "")
    else:
        hits = [i for i, w in enumerate(WORDS[lid]) if norm(w) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"'{word}' (#{nth}) not in {lid}: {WORDS[lid]}")
        base = f"{lid}.{hits[nth - 1]}" + ("$" if end else "")
    return base + (f"{off:+.2f}" if off else "")


S, O, SFX = [], [], []
def sh(at, img, frm="full", to=None, **kw): S.append({"at": at, "img": img, "from": frm, "to": to or frm, **kw})
def ov(type, at, to, **kw): O.append({"type": type, "from": at, "to": to, **kw})

IM, MUSIC = {}, {}
VISUALS = os.path.join(HERE, "visuals.py")
if os.path.exists(VISUALS): exec(open(VISUALS).read())   # images, shots, overlays, music (written once the voice is timed)

FACTS = json.load(open(os.path.join(HERE, "facts.json"))) if os.path.exists(os.path.join(HERE, "facts.json")) else []

YT = {"titles": ["This Smiling Young Man Is the Devil", "Why Is the Devil Holding a Jester's Head?"],
      "description_lead": "Around 1900 the Polish painter Ludwik Stasiak (1858–1924), a pupil of Jan Matejko from the salt-mining town of Bochnia, known for peasants, pilgrimages and holy pictures, painted the devil as a cheerful young man in a burgundy robe: Allegory of Satan (Lord of the World), two metres tall, now in the National Museum in Kraków. He sits on a lion-headed throne set on a box of gold coins, holds up one coin, and at his feet lie the skulls of a king, a knight, the rich and the poor, still in their crowns, helmets and hats. The museum's own catalogue calls his staff a crosier and names the little golden head on top: Stańczyk, the royal jester who told Polish kings the truth, whom Matejko had painted in 1862.",
      "hashtags": ["#arthistory", "#devil", "#krakow"],
      "credits": ["Ludwik Stasiak, Allegory of Satan (Lord of the World), c. 1900, National Museum in Kraków (MNK II-b-3252): public domain, via Wikimedia Commons.",
                  "Ludwik Stasiak, Church Service in Levoča (National Museum in Warsaw), Matka Boska Zielna, The Market Square in Bochnia at Night (1896), Self-portrait as an Alchemist (1923); photograph of Ludwik Stasiak (before 1909): public domain, via Wikimedia Commons.",
                  "Leon Wyczółkowski, the high altar of Veit Stoss in St Mary's Basilica, Kraków: public domain, via Wikimedia Commons.",
                  "Music: Saint-Saëns, Danse macabre (Louis Fourestier, 1953); Chopin, Piano Sonata No. 2, Funeral March (Pitman); Chopin, Mazurka in A minor, Op. 17 No. 4 (Edward Neeman): public domain, via Wikimedia Commons.",
                  "Jan Matejko, Stańczyk (1862) and Self-portrait (National Museum in Warsaw), Stańczyk Faking a Toothache (National Museum in Kraków, CC0): public domain, via Wikimedia Commons."],
      "thumbnail": {"image": "satan", "focus": [0.475, 0.175], "span": 0.3, "words": "Why Is He SMILING?"},
      "intro_chapter": "The Smile", "outro_chapter": "The Last Look",
      "sources": ["https://zbiory.mnk.pl/en/search-result/advance/catalog/429353",
                  "https://nplp.pl/artykul/stasiak-ludwik/",
                  "https://bcs.bydgoszcz.pl/wystawy-bcs/kronikarz-swiatla",
                  "https://ampoleagle.com/ludwik-stasiak-a-painter-connected-br-to-polish-soil-and-salt-p9308-215.htm",
                  "https://www.national-geographic.pl/historia/stanczyk-pojawil-sie-na-plycie-lady-gagi-i-w-paryskim-luwrze-kim-naprawde-byl/",
                  "https://polskieradio.pl/395/7791/Artykul/3436034,matejko-painting-on-display-at-the-louvre-in-paris",
                  "https://artsandculture.google.com/asset/sta%C5%84czyk-jan-matejko/4AHFtRqeObzoRw",
                  "https://www.britannica.com/event/Partitions-of-Poland",
                  "https://britannica.com/place/Galicia-historical-region-Eastern-Europe",
                  "https://www.britannica.com/biography/Veit-Stoss",
                  "https://www.wikidata.org/wiki/Q104764275",
                  "https://ipn.gov.pl/pl/historia-z-ipn/archiwum/175192,Wspominamy-prezydenta-Gabriela-Narutowicza.pdf",
                  "https://en.wikipedia.org/wiki/Ludwik_Stasiak"],
      "pinned_comment": "One of the greatest admirers of Stasiak's books on Veit Stoss was the painter Eligiusz Niewiadomski, who in 1922 shot Poland's first president at an art gallery in Warsaw. Which skull at the devil's feet would you have been? 👁️"}

story = {
 "slug": "stasiak-satan-long", "format": "long", "slot": "2026-12-05", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "sacred-strange", "experiment": {"id": "E4", "arm": "B"},
 "meta": {"painter": "Ludwik Stasiak", "born": 1858, "died": 1924, "painting": "Allegory of Satan (Lord of the World)", "year": "c. 1900",
          "museum": "National Museum in Kraków", "city": "Kraków", "image": "satan",
          "image_credit": "National Museum in Kraków, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1924, "note": "Stasiak d. 1924, Matejko d. 1893: public domain (MNK and MNW files PD/CC0). "
            "Music: Saint-Saëns (d. 1921), Chopin (d. 1849); public-domain recordings."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
try: from script import SAY, IPA, CHIRP
except ImportError: SAY, IPA, CHIRP = {}, {}, {}
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
