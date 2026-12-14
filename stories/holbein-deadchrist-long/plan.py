"""Writes story.json for the long video of 24 Dec 2026 (16:9): Holbein's The Body of the Dead Christ in the Tomb (Kunstmuseum Basel). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/holbein-deadchrist-long/plan.py"""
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

YT = {"titles": ["Holbein Painted God as a ROTTING Corpse", "Could This Painting Make You LOSE Your Faith?"],
      "description_lead": "Hans Holbein the Younger's The Body of the Dead Christ in the Tomb (1521–1522, Kunstmuseum Basel) shows Christ alone in a stone niche barely 30 centimetres high and two metres long: eyes and mouth open, the flesh turning green, a middle finger stretched over the edge of the slab, and no angels, mourners or light of Easter. X-rays show that the date Holbein painted at the feet first read 1522. His friend Bonifacius Amerbach probably paid for it; the Reformation's iconoclastic riot of 1529 smashed images all over Basel, and Holbein left for London, where he died in 1543. In August 1867 Fyodor Dostoevsky, who had faced a firing squad in 1849 and called himself 'a child of unfaith and scepticism', stood before the painting in Basel 'as if stunned'; his wife Anna feared an epileptic fit and led him to a bench, and he climbed on a chair to see it closer. In The Idiot (1868–69) a character cries: 'Why, a man's faith might be ruined by looking at that picture!'",
      "hashtags": ["#arthistory", "#holbein", "#dostoevsky"],
      "credits": ["Paintings and drawings by Hans Holbein the Younger (Kunstmuseum Basel; Uffizi, Florence; Museo Nacional Thyssen-Bornemisza, Madrid): public domain, via Wikimedia Commons (the full image of The Dead Christ: file by Gsimonov, CC0).",
                  "Rogier van der Weyden, The Descent from the Cross (Museo del Prado); Basel in the Nuremberg Chronicle, 1493; Constantin Guise, the iconoclasm at Basel Minster in 1529 (19th century); Konstantin Trutovsky, portrait drawing of Dostoevsky, 1847; Vasily Perov, Portrait of Dostoevsky, 1872 (Tretyakov Gallery); photograph of Anna Dostoevskaya, 1871: public domain, via Wikimedia Commons.",
                  "The Dead Christ in the Kunstmuseum Basel: photo Moleskine, CC BY-SA 4.0, via Wikimedia Commons.",
                  "Music: Tallis, Lamentations of Jeremiah I · The Tudor Consort (Free Music Archive), CC BY 3.0; Palestrina, Agnus Dei from Missa in Festis Apostolorum, public domain; Mussorgsky, Pictures at an Exhibition, Catacombae (Musopen), public domain; Mussorgsky, Pictures at an Exhibition, The Old Castle (Musopen), public domain; Allegri, Miserere mei, Deus · Ensamble Escénico Vocal, CC BY 3.0: via Wikimedia Commons."],
      "thumbnail": {"image": "twin", "focus": [0.3, 0.685], "span": 0.54},
      "intro_chapter": "God in a Box of Stone", "outro_chapter": "The Painting Alone",
      "sources": ["https://kunstmuseumbasel.ch/en/exhibitions/2021/holbein-and-dostojewski/texts",
                  "https://kunstmuseumbasel.ch/en/collection/history",
                  "https://kunstmuseumbasel.ch/en/exhibitions/2006/hans-holbein-the-younger",
                  "https://kunstmuseumbasel.ch/en/78",
                  "https://www.tate.org.uk/tate-etc/issue-8-autumn-2006/messages-master",
                  "https://spectator.com/?p=214919",
                  "https://www.mdpi.com/2077-1444/14/7/951",
                  "https://www.rct.uk/collection/912268",
                  "https://about.jstor.org/blog/dostoevsky-and-the-challenge-of-hans-holbeins-dead-christ",
                  "https://www.gutenberg.org/files/2638/2638-0.txt",
                  "https://archive.org/details/cu31924026648547",
                  "https://www.history.com/this-day-in-history/december-22/dostoevsky-reprieved-at-last-minute",
                  "https://christianhistoryinstitute.org/dailystory/permalink/reformation-mob-pointed-a-cannon-at-basel-cathedral",
                  "https://en.wikipedia.org/wiki/The_Body_of_the_Dead_Christ_in_the_Tomb"],
      "pinned_comment": "Anna Dostoevskaya wrote in her diary that she could not find the painting 'at all aesthetic', while her husband climbed on a chair to get closer.\n\nWould YOU have stayed in front of it, or walked on to the next room? 👁️"}

story = {
 "slug": "holbein-deadchrist-long", "format": "long", "slot": "2026-12-24", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "sacred-strange", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Hans Holbein the Younger", "born": 1497, "died": 1543, "painting": "The Body of the Dead Christ in the Tomb", "year": "1521–1522",
          "museum": "Kunstmuseum Basel", "city": "Basel", "image": "christ",
          "image_credit": "Kunstmuseum Basel, via Wikimedia Commons (public domain; file CC0)"},
 "rights": {"creator_died": 1543, "note": "Holbein d. 1543, Rogier van der Weyden d. 1464, Constantin Guise d. 1858, Trutovsky d. 1893, Perov d. 1882: public domain; the full Dead Christ file is CC0; the 1871 photograph of Anna Dostoevskaya is public domain. The gallery photograph of the painting in the Kunstmuseum Basel is CC BY-SA 4.0 (Moleskine), credited on screen and in the description. Music: Tallis, Palestrina, Allegri, Mussorgsky (all d. before 1900); The Tudor Consort (performer-released, CC BY 3.0, Free Music Archive), Ensamble Escénico Vocal (CC BY 3.0) and Musopen recordings (public domain): no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
