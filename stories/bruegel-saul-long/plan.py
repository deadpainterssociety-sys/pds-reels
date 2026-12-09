"""Writes story.json for the long video of 12 Dec 2026 (16:9, E4 arm B): Bruegel's The Suicide of Saul (Kunsthistorisches Museum, Vienna). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/bruegel-saul-long/plan.py"""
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

YT = {"titles": ["This 'Dinosaur' Painting Hides a King's SUICIDE", "Where Is the Dead King in This Painting?"],
      "description_lead": "Online, people swear Pieter Bruegel the Elder's The Suicide of Saul (1562, oil on oak, 34.7 × 55.6 cm, Kunsthistorisches Museum, Vienna) shows dinosaurs. The word dinosaur was coined in 1842; the long-necked animals among the horsemen are most likely camels, painted without a real one to copy. The panel's real subject is pushed into a corner: on a rocky ledge at the left, King Saul lies with a sword through him, and his armour-bearer, a sword through his own body, follows him (1 Samuel 31), while the Philistine army pours through the pass and nobody looks. The night before, the Bible says, Saul went in disguise to the witch of Endor, and the ghost of Samuel told him he and his sons would die the next day. Bruegel wrote his source on a stone at the bottom: SAVL. XXXI CAPIT. — BRVEGEL. M.CCCCC.LXII. The museum lists punished pride, the foolishness of the world and vanity among its meanings; Dante had pictured Saul among the proud in Purgatorio XII, and in the same year Bruegel painted The Fall of the Rebel Angels. Bruegel died in 1569; his first biographer, Karel van Mander, says he had his wife destroy some drawings before his death. The panel probably belonged to Rubens and was in the imperial gallery in Vienna by 1783.",
      "hashtags": ["#arthistory", "#bruegel", "#vienna"],
      "credits": ["Pieter Bruegel the Elder, The Suicide of Saul, 1562 (Kunsthistorisches Museum, Vienna), with details from the same scan; The Fall of the Rebel Angels, 1562 (Royal Museums of Fine Arts of Belgium, Brussels); The Painter and the Buyer, c. 1565 (Albertina, Vienna): public domain, via Wikimedia Commons.",
                  "Attributed to Johannes Wierix, portrait of Pieter Bruegel, 1572; Nicolaes Lastman, portrait of Karel van Mander (Rijksmuseum, Amsterdam): public domain / CC0, via Wikimedia Commons.",
                  "Peter Paul Rubens, Self-Portrait (Kunsthistorisches Museum, Vienna); Gustave Doré, Saul and the Witch of Endor, The Death of Saul (Doré's Bible) and Purgatorio, canto XII: public domain, via Wikimedia Commons.",
                  "Quote: Dante, Purgatorio XII, tr. Henry Wadsworth Longfellow (public domain).",
                  "Music: Tallis, Lamentations I (The Tudor Consort, CC BY 3.0); Dowland, Lachrimae: M. George Whitehead His Almand and Mistress Nichols Almand (Phillipwserna, CC BY-SA 4.0); J. S. Bach, Passacaglia in C minor, BWV 582 (Andreas Arand, organ, CC BY-SA 4.0): via Wikimedia Commons."],
      "thumbnail": {"image": "ledge", "focus": [0.52, 0.42], "span": 0.6},
      "intro_chapter": "A King in the Corner", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.khm.at/en/objectdb/detail/322/",
                  "https://www.khm.at/en/digital/artists/pieter-bruegel-the-elder",
                  "https://www.biblegateway.com/passage/?search=1+Samuel+28&version=KJV",
                  "https://www.biblegateway.com/passage/?search=1+Samuel+31&version=KJV",
                  "https://ccel.org/ccel/dante/divinecomedy.xii_1.html",
                  "https://artsandculture.google.com/story/9gXx-oPTgMeLKg",
                  "https://artsandculture.google.com/story/6AWhCF4SxJ9-LQ",
                  "https://www.nhm.ac.uk/discover/how-dinosaurs-got-their-name.html",
                  "https://www.lindahall.org/experience/digital-exhibitions/paper-dinosaurs/03-early-restorations/04-the-word-dinosaur-is-coined-1842/",
                  "https://www.iflscience.com/some-people-think-this-old-painting-proves-dinosaurs-walked-around-with-humans-72367",
                  "https://www.britannica.com/biography/Saul",
                  "https://www.britannica.com/biography/Peter-Paul-Rubens",
                  "https://en.wikipedia.org/wiki/The_Suicide_of_Saul"],
      "pinned_comment": "Look at the bottom of the panel: Bruegel wrote \"SAVL. XXXI CAPIT.\" on a stone, the chapter of the Bible where the king falls on his sword. Did you find the king before we showed you? 👁️"}

story = {
 "slug": "bruegel-saul-long", "format": "long", "slot": "2026-12-12", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "hidden", "experiment": {"id": "E4", "arm": "B"},
 "meta": {"painter": "Pieter Bruegel the Elder", "born": 1525, "died": 1569, "painting": "The Suicide of Saul", "year": "1562",
          "museum": "Kunsthistorisches Museum", "city": "Vienna", "image": "saul",
          "image_credit": "Kunsthistorisches Museum, Vienna, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1569, "note": "Bruegel d. 1569; all images are public-domain paintings and prints (artists d. before 1900). "
            "Music: Tallis (d. 1585), Dowland (d. 1626), Bach (d. 1750); recordings CC BY / CC BY-SA released by their performers "
            "or uploaders (credited), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
