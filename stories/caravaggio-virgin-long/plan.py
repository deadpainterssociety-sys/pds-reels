"""Writes story.json for the long video of 3 Dec 2026 (16:9): Caravaggio's Death of the Virgin (Louvre). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/caravaggio-virgin-long/plan.py"""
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

YT = {"titles": ["The Church Refused This Painting of the Virgin Mary", "Caravaggio Painted the Mother of God as a Corpse"],
      "description_lead": "Around 1601–1606 Caravaggio painted the Death of the Virgin for the chapel of the papal lawyer Laerzio Cherubini in Santa Maria della Scala, Rome, a church of the Discalced (barefoot) Carmelites. No angels, no glory: a swollen body in a red dress, a hanging arm, bare feet, a halo as thin as a hair. The friars refused it. Giovanni Baglione wrote that the Madonna was swollen and with bare legs, Giovan Pietro Bellori that she looked like the swollen corpse of an ordinary dead woman, and the physician Giulio Mancini hinted that the model was a prostitute (later rumours of a corpse from the Tiber are only rumours). In May 1606 Caravaggio killed a man and fled Rome. On the advice of the young Peter Paul Rubens, Duke Vincenzo Gonzaga of Mantua bought the painting; it was shown in Rome for one week in April 1607, passed to Charles I of England, the banker Everhard Jabach and, in 1671, Louis XIV. Carlo Saraceni's first replacement was refused too; his second, with angels, is still in the church.",
      "hashtags": ["#arthistory", "#caravaggio", "#louvre"],
      "credits": ["Paintings by Caravaggio (Musée du Louvre, Paris; Sant'Agostino, Rome; Galleria Borghese, Rome): public domain, via Wikimedia Commons.",
                  "Carlo Saraceni, The Dormition of the Virgin (The Metropolitan Museum of Art, CC0) and The Death of the Virgin (Santa Maria della Scala, Rome): public domain, via Wikimedia Commons.",
                  "Ottavio Leoni, portraits of Caravaggio and of Giovanni Baglione (Rijksmuseum, CC0); Carlo Maratta, Giovan Pietro Bellori; Rubens, self-portrait; Frans Pourbus the Younger, Vincenzo Gonzaga; Anthony van Dyck, Charles I; Charles Le Brun, Everhard Jabach and his family (The Met, CC0); Hyacinthe Rigaud, Louis XIV; G. B. Falda, Santa Maria della Scala (1667–69); Thomas Allom, the Grande Galerie of the Louvre: public domain, via Wikimedia Commons.",
                  "Music: Allegri, Miserere (Ensamble Escénico Vocal, CC BY 3.0); Bach, Goldberg Variations: Aria (Kimiko Ishizaka) and Passacaglia in C minor (Awadagin Pratt); Mozart, Requiem: Lacrimosa (Bruno Walter, 1956); Monteverdi, L'Orfeo: Toccata; Palestrina, Agnus Dei: public domain, via Wikimedia Commons."],
      "thumbnail": {"image": "virgin", "focus": [0.80, 0.62], "span": 0.32, "words": "Too DEAD for Heaven?"},
      "intro_chapter": "Too Dead", "outro_chapter": "Where She Lies Today",
      "sources": ["https://collections.louvre.fr/en/ark:/53355/cl010062304",
                  "https://www.louvre.fr/en/oeuvre-notices/death-virgin",
                  "https://pop.culture.gouv.fr/notice/joconde/000PE024735",
                  "https://www.metmuseum.org/art/collection/search/438690",
                  "https://www.collezionegalleriaborghese.it/en/opere/madonna-and-child-with-saint-anne-madonna-dei-palafrenieri",
                  "https://www.storiadellarterivista.it/blog/caravaggio-lena-and-maddalena-antognetti-a-history-to-be-rewritten/",
                  "https://www.treccani.it/enciclopedia/giulio-mancini_(Dizionario-Biografico)/",
                  "https://www.britannica.com/biography/Caravaggio/Continued-successes-and-the-murder-of-Tomassoni",
                  "https://www.britannica.com/biography/Caravaggio",
                  "https://www.aboutartonline.com/some-clarifications-regarding-article-by-c-renzi-on-the-death-of-the-virgin-and-on-the-way-of-using-models-by-caravaggio-original-text-in-english-with-italian-version/",
                  "https://www.newstatesman.com/culture/art-design/2024/03/the-last-crimes-of-caravaggio",
                  "https://faith.nd.edu/madonna-of-loreto-caravaggio/",
                  "https://en.wikipedia.org/wiki/Death_of_the_Virgin_(Caravaggio)"],
      "pinned_comment": "Caravaggio's patron had paid him 280 scudi for this painting, the highest fee of his Roman career, and the friars still sent it back.\n\nWould you have prayed in front of her, or refused her too? 👁️"}

story = {
 "slug": "caravaggio-virgin-long", "format": "long", "slot": "2026-12-03", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "sacred-strange",
 "meta": {"painter": "Caravaggio", "born": 1571, "died": 1610, "painting": "Death of the Virgin", "year": "1601–1606",
          "museum": "Louvre", "city": "Paris", "image": "virgin",
          "image_credit": "Musée du Louvre, Paris, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1610, "note": "Caravaggio d. 1610, Saraceni d. 1620, Rubens d. 1640, Pourbus, Van Dyck, Le Brun, Rigaud, Maratta, Leoni, Falda, Allom: "
            "all public domain. Music: Palestrina, Monteverdi, Bach, Mozart, Allegri; public-domain recordings except Allegri's Miserere "
            "(Ensamble Escénico Vocal, CC BY 3.0, credited)."},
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
