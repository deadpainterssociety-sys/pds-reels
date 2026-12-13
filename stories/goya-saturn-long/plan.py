"""Writes story.json for the long video of 21 Dec 2026 (16:9): Goya's Saturn Devouring His Son (Prado). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/goya-saturn-long/plan.py"""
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

YT = {"titles": ["Goya Painted THIS on His Dining Room Wall", "Why Does This Monster Look SO Afraid?"],
      "description_lead": "Francisco de Goya's Saturn Devouring His Son (c. 1820–1823, Museo del Prado, Madrid) is one of the fourteen 'Black Paintings' he painted in oil straight onto the walls of the Quinta del Sordo, the farmhouse outside Madrid he bought in February 1819, aged 72, long after an illness in 1792–93 had left him deaf. He never signed, dated or named them. Saturn hung on the ground floor, in the room historians take to be the dining room. After nearly dying at the end of 1819 (his Self-Portrait with Dr Arrieta thanks the doctor who saved him), Goya covered earlier landscapes with a goat preaching to witches, two old men over a bowl of soup, two men fighting with clubs, a half-buried dog, and the god who eats his children so none of them can replace him. In 1823 he gave the house to his grandson and in 1824 left for Bordeaux, where he drew an old man on two sticks, 'I am still learning', and died in 1828. In 1873 Baron Émile d'Erlanger bought the house and had the murals torn off the walls by a Prado restorer; J. Laurent's photographs, taken just before, show what was lost and repainted, including Saturn's eyes. Shown in Paris in 1878 to little acclaim, the paintings were given to Spain in 1881.",
      "hashtags": ["#arthistory", "#goya", "#prado"],
      "credits": ["Paintings and drawings by Francisco de Goya (Museo del Prado, Madrid; Minneapolis Institute of Art; Metropolitan Museum of Art, CC0): public domain, via Wikimedia Commons.",
                  "Peter Paul Rubens, Saturn (Museo del Prado); Vicente López, Portrait of Goya (Museo del Prado); the Quinta del Sordo, photograph by Manuel Asenjo, c. 1900; the Palais du Trocadéro, Exposition universelle, Paris 1878, by Isidore Laurent Deroy (Gallica): public domain, via Wikimedia Commons.",
                  "Saturn on the wall of the Quinta del Sordo: photograph by J. Laurent, 1874, Fototeca del IPCE (Ministerio de Cultura de España), CC BY-SA 2.5 es, via Wikimedia Commons.",
                  "Music: Brahms, Tragic Overture, Op. 81 · Musopen Symphony (Musopen), public domain; Beethoven, Piano Sonata No. 14 'Moonlight', I. Adagio sostenuto · Paul Pitman (Musopen), public domain; Mussorgsky, Night on Bald Mountain (Musopen), public domain; Chopin, Piano Sonata No. 2, Op. 35 (Musopen), CC0; Granados, Intermezzo from Goyescas · United States Marine Band, public domain: via Wikimedia Commons."],
      "thumbnail": {"image": "saturn", "focus": [0.46, 0.26], "span": 0.3},
      "intro_chapter": "The Monster's Eyes", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.museodelprado.es/en/the-collection/art-work/saturn/18110a75-b0e7-430c-bc73-2a4d55893bd6",
                  "https://fundaciongoyaenaragon.es/eng/obra/saturno-devorando-a-un-hijo/660",
                  "https://fundaciongoyaenaragon.es/eng/obra/la-leocadia/654",
                  "https://fundaciongoyaenaragon.es/eng/obra/aun-aprendo-g-54/1753",
                  "https://www.nationalgeographic.com/history/article/goya-and-the-black-paintings",
                  "https://stephenphelan.co.uk/articles/the-black-paintings/",
                  "https://www.publico.es/culturas/cara-oculta-pinturas-negras.html",
                  "https://collections.artsmia.org/art/1226/self-portrait-with-dr-arrieta-francisco-jose-de-goya-y-lucientes",
                  "https://www.museodelprado.es/en/the-collection/art-work/saturn-devouring-a-son/d022fed3-6069-4786-b59f-4399a2d74e50",
                  "https://utpictura18.univ-amu.fr/en/notice/820-saturn-devouring-his-children-cycle-of-the-torre-parada-rubens",
                  "https://www.eeweems.com/goya/lubow5.html",
                  "https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0130%3Acard%3D453",
                  "https://www.metmuseum.org/en/art/collection/search/381365",
                  "https://en.wikipedia.org/wiki/Black_Paintings"],
      "pinned_comment": "The plates J. Laurent took before the murals came off the walls show a Saturn who looks astonished, straight at the viewer; the eyes in the Prado today were partly repainted by the restorer.\n\nWhat do YOU see in his eyes: hunger, madness or fear? 👁️"}

story = {
 "slug": "goya-saturn-long", "format": "long", "slot": "2026-12-21", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Francisco de Goya", "born": 1746, "died": 1828, "painting": "Saturn Devouring His Son", "year": "c. 1820–1823",
          "museum": "Museo del Prado", "city": "Madrid", "image": "saturn",
          "image_credit": "Museo del Prado, Madrid, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1828, "note": "Goya d. 1828, Rubens d. 1640, Vicente López d. 1850, Manuel Asenjo d. 1916, Isidore Laurent Deroy d. 1886: public domain (the Met's print CC0). J. Laurent's 1874 photograph of Saturn in situ: Fototeca del IPCE, CC BY-SA 2.5 es (credited on screen and in the description). Music: Brahms, Beethoven, Mussorgsky, Chopin, Granados (d. before 1917); Musopen recordings (public domain / CC0) and the U.S. Marine Band (public domain), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
