"""Writes story.json for the long video of 4 Jan 2027 (16:9): Henry Fuseli's The Nightmare (Detroit Institute of Arts). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/fuseli-nightmare-long/plan.py"""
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

YT = {"titles": ["Freud Kept This Demon on His Wall", "Who Is the Woman Under the Demon?"],
      "description_lead": "Henry Fuseli's The Nightmare (1781, Detroit Institute of Arts) shows a demon sitting on a sleeping woman. Everybody asks what the demon is. This film asks who she is. Fuseli, a former preacher from Zurich, had wanted to marry Anna Landolt; her father said no, and in June 1779 he wrote to her uncle, the famous Lavater, that he had had her in bed with him in a dream and that nobody else could touch her. Two years later he painted this. London was shocked in 1782, cartoonists borrowed the demon, Mary Shelley put the same bed in Frankenstein, and in the 1920s a print of it hung in Sigmund Freud's apartment in Vienna. Then, in Detroit, restorers took off a piece of canvas that covered the back of the painting, and found a portrait of a woman looking straight at us. The art historian H. W. Janson thought she was Anna. Many scholars agree; nobody can prove it.",
      "hashtags": ["#arthistory", "#fuseli", "#thenightmare"],
      "credits": ["Henry Fuseli, The Nightmare and Portrait of a Lady (Detroit Institute of Arts), The Nightmare, 1790–91 (Goethe-Museum, Frankfurt), The Nightmare, drawing (British Museum), Self-portrait, 1780s (Victoria and Albert Museum), Silence (Kunsthaus Zürich), Portrait of the artist's wife, and A Woman Sitting by the Window, 1802 (National Gallery of Art, Washington): public domain or CC0, via Wikimedia Commons.",
                  "James Northcote, Henry Fuseli, 1778 (National Portrait Gallery, London); Johann Kaspar Lavater, engraving, and P. A. Martini after J. H. Ramberg, The Exhibition of the Royal Academy, 1787 (Rijksmuseum, CC0); Lavater, Hess and Fuseli visiting Spalding in Barth, engraving; Joshua Reynolds, Horace Walpole; John Chapman, The Night Mare, 1799 (British Museum); George Cruikshank, The Night Mayor; John Opie, Mary Wollstonecraft (National Portrait Gallery, London); Richard Rothwell, Mary Shelley (Bodleian Libraries); Theodor von Holst, frontispiece to Frankenstein, 1831; Max Halberstadt, Sigmund Freud, 1921; title pages of A Vindication of the Rights of Woman and Frankenstein; Detroit Institute of Arts, postcard, Tichnor Brothers: public domain, via Wikimedia Commons.",
                  "The Nightmare, engraving for Erasmus Darwin's The Botanic Garden: photo Wellcome Collection, CC BY 4.0, via Wikimedia Commons.",
                  "Music, via Wikimedia Commons: " + " | ".join(dict.fromkeys(t["credit"] for t in MUSIC.get("tracks", [])))],
      "thumbnail": {"image": "nightmare", "focus": [0.5, 0.388], "span": 0.70, "at": [0.5, 0.5]},
      "intro_chapter": "Who Is She?", "outro_chapter": "The Painting Alone",
      "sources": ["https://dia.org/collection/nightmare/45573",
                  "https://venuemahs-ojs-baylor.tdl.org/venuemahs/article/download/72/42",
                  "https://revistas.ucm.es/index.php/ARIS/en/article/download/87917/4564456566950/4564456700346",
                  "https://openscholar.uga.edu/nanna/record/12873/files/davison_melanie_201605_ma.pdf",
                  "https://www.gutenberg.org/ebooks/38591",
                  "https://www.gutenberg.org/ebooks/16199",
                  "https://www.gutenberg.org/ebooks/84",
                  "https://www.gutenberg.org/ebooks/2040",
                  "https://www.gutenberg.org/ebooks/10671",
                  "https://jamanetwork.com/journals/jamapsychiatry/fullarticle/481994",
                  "https://chronicle250.com/1782",
                  "https://enjoyer.com/henry-fuseli-the-nightmare-painting-detroit/",
                  "https://arsmagazine.com/producto/la-obra-la-pesadilla-de-fussli-un-demonio-en-mi-jardin/",
                  "https://collections.vam.ac.uk/item/O125436/",
                  "https://www.merriam-webster.com/dictionary/nightmare",
                  "https://medlineplus.gov/ency/article/000801.htm"],
      "pinned_comment": "Fuseli's first drawing of this scene, dated March 1781, had no horse at all. He only added it in the painting.\n\nLook at the demon's face and then at Fuseli's self-portrait: do YOU see the same man? 👁️"}

story = {
 "slug": "fuseli-nightmare-long", "format": "long", "slot": "2027-01-04", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark-legend",
 "meta": {"painter": "Henry Fuseli", "born": 1741, "died": 1825, "painting": "The Nightmare", "year": "1781",
          "museum": "Detroit Institute of Arts", "city": "Detroit", "image": "nightmare",
          "image_credit": "Detroit Institute of Arts, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1825, "note": "Fuseli d. 1825, Northcote d. 1831, Opie d. 1807, Reynolds d. 1792, Rothwell d. 1868, Holst d. 1844, Cruikshank d. 1878, Halberstadt d. 1940: public domain. Rijksmuseum and NGA scans CC0. One Wellcome Collection photograph (CC BY 4.0) credited on screen and in the description. Music: Musopen and performer-released recordings; Meditation from Thaïs is CC BY-SA 4.0 (Wasei Dúo): no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
