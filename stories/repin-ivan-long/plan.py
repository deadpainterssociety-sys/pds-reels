"""Writes story.json for the long video of 19 Dec 2026 (16:9, E4 arm B): Repin's Ivan the Terrible and His Son Ivan (State Tretyakov Gallery, Moscow). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/repin-ivan-long/plan.py"""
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

YT = {"titles": ["This Painting Shows a Tsar KILLING His Own Son", "Why Do People Keep Attacking This Painting?"],
      "description_lead": "Ilya Repin's Ivan the Terrible and His Son Ivan, 16 November 1581 (1883–1885, oil on canvas, 199.5 × 254 cm, State Tretyakov Gallery, Moscow) shows the tsar a moment after he has struck his son and heir with his staff: the bloodshot eyes, the hand pressed to the wound, the staff dropped on the carpet. Repin linked the idea to 1881, the year revolutionaries killed Alexander II with a bomb, and to a new piece by Rimsky-Korsakov called Revenge; he later admitted he was frightened of the canvas and hid it. The painter Grigory Myasoyedov sat for the tsar and the writer Vsevolod Garshin for the son. On 1 April 1885 Alexander III banned it from being shown or reproduced; the ban was lifted in July. In January 1913 the icon painter Abram Balashov slashed it three times across the faces, shouting 'Enough deaths, enough blood!', and Repin, 68, repainted the faces. In 2013 Orthodox activists asked for its removal as 'vile, slanderous and false'; in May 2018 a man smashed its glass with a metal pole and tore the canvas in three places. Restored, it went back on display in December 2024 in a vandal-proof case.",
      "hashtags": ["#arthistory", "#repin", "#ivantheterrible"],
      "credits": ["Ilya Repin, Ivan the Terrible and His Son Ivan, 1883–1885 (State Tretyakov Gallery, Moscow), with a gallery photograph of the 2018 damage, a 1913 photograph of the slashed canvas, a gallery view by Pierre André Leclercq (2018), the sketches of 1882 and 1883 (State Russian Museum; Tretyakov Gallery) and the studies Interior and The Tsarevich's Boots (1883): public domain, via Wikimedia Commons.",
                  "Ilya Repin, Self-Portrait, 1915 (National Gallery Prague); Vsevolod Garshin, 1884 (Metropolitan Museum of Art, CC0); studies of Garshin and Grigory Myasoyedov, 1883: public domain, via Wikimedia Commons.",
                  "Ivan Kramskoi, Alexander III, 1886; Valentin Serov, Nikolai Rimsky-Korsakov, 1898 (Tretyakov Gallery); Fyodor I, parsuna (State Historical Museum, Moscow); the assassination of Alexander II, engraving, 1881: public domain, via Wikimedia Commons.",
                  "Music: Tchaikovsky, Symphony No. 6 'Pathétique', I and IV (Musopen Symphony); Mussorgsky, Pictures at an Exhibition: Catacombae (Musopen); Rimsky-Korsakov, Russian Easter Festival Overture (Musopen Symphony): public domain, via Wikimedia Commons."],
      "thumbnail": {"image": "ivan", "focus": [0.53, 0.38], "span": 0.36},
      "intro_chapter": "A Father, a Tsar", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.vokrugsveta.ru/article/307548/",
                  "https://www.kommersant.ru/doc/7381400",
                  "https://www.tretyakovgallerymagazine.com/node/8318",
                  "https://www.rbth.com/arts/330317-ivan-terrible-and-his-son-painting",
                  "https://www.metmuseum.org/art/collection/search/437442",
                  "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/fyodor-ivanovich",
                  "https://lenta.ru/news/2013/10/03/ivanterrible/",
                  "https://www.smithsonianmag.com/smart-news/man-attacks-ivan-terrible-painting-blames-vodka-180969198/",
                  "https://www.theartnewspaper.com/2018/05/28/famous-russian-painting-of-ivan-the-terrible-vandalised-in-moscow",
                  "https://www.rferl.org/a/russian-sentenced-to-2-1-2-years-for-vandalizing-iconic-painting-of-ivan-the-terrible/29912342.html",
                  "https://www.themoscowtimes.com/2024/12/16/repin-painting-returns-to-moscows-tretyakov-gallery-nearly-7-years-after-vandal-attack-a87343",
                  "https://ru.wikipedia.org/wiki/Иван_Грозный_и_сын_его_Иван_16_ноября_1581_года"],
      "pinned_comment": "In 2018 the pole tore the son's robe in three places, but the faces and hands survived, the part the gallery called the most important. Would you have kept it on the wall? 👁️"}

story = {
 "slug": "repin-ivan-long", "format": "long", "slot": "2026-12-19", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "damage", "experiment": {"id": "E4", "arm": "B"},
 "meta": {"painter": "Ilya Repin", "born": 1844, "died": 1930, "painting": "Ivan the Terrible and His Son Ivan", "year": "1885",
          "museum": "State Tretyakov Gallery", "city": "Moscow", "image": "ivan",
          "image_credit": "State Tretyakov Gallery, Moscow, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1930, "note": "Repin d. 1930; all images are public-domain paintings, engravings and photographs of 2D works "
            "(artists d. before 1956; the Met portrait CC0). Music: Tchaikovsky (d. 1893), Mussorgsky (d. 1881), Rimsky-Korsakov "
            "(d. 1908); public-domain Musopen recordings, no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
