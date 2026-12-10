"""Writes story.json for the long video of 14 Dec 2026 (16:9): Artemisia Gentileschi's Judith Slaying Holofernes (Uffizi). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/gentileschi-judith-long/plan.py"""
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

YT = {"titles": ["Tortured to Prove Her Rape… Then She Painted THIS", "Who Is This Woman REALLY Killing?"],
      "description_lead": "Artemisia Gentileschi's Judith Slaying Holofernes (c. 1620, Uffizi Gallery, Florence) shows a woman and her maid holding a general down on his bed while she cuts through his neck. At seventeen, in Rome, Artemisia was raped by her teacher, the painter Agostino Tassi; at the 1612 trial she was put to the thumbscrews to test her word and told him, 'This is the ring that you give me, and these are your promises.' Tassi was convicted and sentenced to exile, but came back to Rome. She married, moved to Florence, signed as Artemisia Lomi, became in 1616 the first woman admitted to the city's academy of artists, and painted this Judith for Grand Duke Cosimo II de' Medici. Its violence caused strong reactions: it was not exhibited in the Grand Duke's gallery, and she was paid late, with help from her friend Galileo. Signed in the lower right corner, it was probably listed without a painter's name in the palace inventories and entered the Uffizi in 1774 as a Caravaggio. Decades later, writing to a Sicilian collector, she promised: 'I will show Your Illustrious Lordship what a woman can do.'",
      "hashtags": ["#arthistory", "#artemisiagentileschi", "#uffizi"],
      "credits": ["Artemisia Gentileschi, Judith Slaying Holofernes (Uffizi, Florence; Museo di Capodimonte, Naples), Judith and Her Maidservant (Palazzo Pitti, Florence; Detroit Institute of Arts), Self-Portrait as a Lute Player (Wadsworth Atheneum), Self-Portrait as Saint Catherine of Alexandria (National Gallery, London), Self-Portrait as the Allegory of Painting (Royal Collection): public domain, via Wikimedia Commons.",
                  "Caravaggio, Judith Beheading Holofernes (Palazzo Barberini, Rome) and Crucifixion of Saint Peter (Santa Maria del Popolo, Rome); Anthony van Dyck, Orazio Gentileschi (British Museum); Agostino Tassi, Shipyard; Justus Sustermans, Galileo Galilei; Cristofano Allori, Cosimo II de' Medici; Pandolfo Reschi, View of Palazzo Pitti; Giovanni Battista Falda, Piazza del Popolo and Santa Maria del Popolo (Rijksmuseum, CC0): public domain, via Wikimedia Commons.",
                  "Detail of Judith's bracelet (Uffizi): photo Sailko, CC BY 3.0, via Wikimedia Commons.",
                  "Music: Vivaldi, Summer RV 315 (II. Adagio) and Winter RV 297 (III. Allegro) · The Modena Chamber Orchestra (Musopen), public domain; Allegri, Miserere mei, Deus · Ensamble Escénico Vocal, CC BY 3.0; Monteverdi, Lamento della Ninfa and the battle music of Il combattimento di Tancredi e Clorinda · recordings by Wikimedia Commons user Trisdee, CC BY 2.5: via Wikimedia Commons."],
      "thumbnail": {"image": "judith", "focus": [0.62, 0.465], "span": 0.49},
      "intro_chapter": "The Woman with the Sword", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.uffizi.it/en/artworks/judith-beheading-holofernes",
                  "https://sigecweb.beniculturali.it/sigec/item/print/ICCD16215655",
                  "https://resources.metmuseum.org/resources/metpublications/pdf/Becoming_Artemisia_The_Metropolitan_Museum_Journal_v_39_2004.pdf",
                  "https://nationalgallery.org.uk/exhibitions/artemisia/artemisia-in-her-own-words",
                  "https://www.nationalgallery.org.uk/exhibitions/past/artemisia/judith-beheading-holofernes",
                  "https://www.nationalgeographic.com/history/history-magazine/article/artist-artemisia-gentileschi-shocked-17th-century-italy",
                  "https://artsandculture.google.com/asset/judith-and-holofernes/oQF3gDEYNkutBA",
                  "https://www.britannica.com/EBchecked/topic/1426041/Judith-Beheading-Holofernes",
                  "https://www.1fmediaproject.net/new/wp-content/uploads/2011/09/04-Testo-Solinas.pdf",
                  "https://catalogo.fondazionezeri.unibo.it/scheda/opera/47515/Merisi%20Michelangelo%2C%20Giuditta%20e%20Oloferne",
                  "https://news.artnet.com/art-world/art-bites-gentileschi-galileo-2458092",
                  "https://www.pressreader.com/usa/the-guardian-usa/20240307/282145001306916",
                  "https://data.isiscb.org/isis/authority/CBA000124886/",
                  "https://en.wikipedia.org/wiki/Judith_Slaying_Holofernes_(Artemisia_Gentileschi,_Naples)"],
      "pinned_comment": "At her rape trial in 1612, Artemisia told the judges she could not write and could only read a little. Forty years later she was writing to collectors: \"a woman's name raises doubts until her work is seen.\"\n\nWho do YOU think Judith is killing? 👁️"}

story = {
 "slug": "gentileschi-judith-long", "format": "long", "slot": "2026-12-14", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Artemisia Gentileschi", "born": 1593, "died": 1653, "painting": "Judith Slaying Holofernes", "year": "c. 1620",
          "museum": "Uffizi Gallery", "city": "Florence", "image": "judith",
          "image_credit": "Gallerie degli Uffizi, Florence, via Google Arts & Culture and Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1653, "note": "Artemisia Gentileschi d. c. 1653, Caravaggio d. 1610, Van Dyck d. 1641, Tassi d. 1644, Sustermans d. 1681, Allori d. 1621, Reschi d. 1699, Falda d. 1678: public domain (Rijksmuseum prints CC0). Bracelet detail photo by Sailko, CC BY 3.0 (credited on screen and in the description). Music: Vivaldi, Allegri, Monteverdi (d. before 1745); recordings released by their performers (Musopen public domain; CC BY), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
