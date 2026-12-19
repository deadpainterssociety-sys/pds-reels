"""Writes story.json for the long video of 26 Dec 2026 (16:9, E4 arm B): Leonardo's Lady with an Ermine (Czartoryski Museum, National Museum in Kraków). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/leonardo-ermine-long/plan.py"""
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

YT = {"titles": ["Leonardo Painted the Duke's Teenage Mistress", "Is This Girl Holding Her LOVER?"],
      "description_lead": "Leonardo da Vinci's Lady with an Ermine (c. 1489–1491, oil on wood panel, Czartoryski Museum, National Museum in Kraków) shows Cecilia Gallerani, about sixteen, the mistress of Ludovico Sforza, who ruled Milan. She turns away as if someone has just come in; her long hand rests on an ermine, a wild weasel no court lady kept as a pet. In 1488 Ludovico had received the Order of the Ermine from the King of Naples and was nicknamed 'the white ermine'; the Greek word for the animal, galê, echoes her surname, and the ermine was a sign of purity. In January 1491 Ludovico married Beatrice d'Este; Cecilia bore his son that year and was sent away from court. In 1498 Beatrice's sister Isabella d'Este borrowed the portrait, and Cecilia warned her it was 'painted when I was still at so young and imperfect an age'. Bought in Italy around 1800 by Prince Adam Jerzy Czartoryski, it was seized by the Nazis in 1939 and hung in Hans Frank's office in Wawel Castle; the Monuments Men brought it back to Kraków in April 1946. In 2014 Pascal Cotte's scans suggested the ermine was added in stages: first no animal, then a thinner grey one, then the white one we see.",
      "hashtags": ["#arthistory", "#leonardodavinci", "#ladywithanermine"],
      "credits": ["Leonardo da Vinci, Lady with an Ermine, c. 1489–1491 (Czartoryski Museum, National Museum in Kraków), with a detail from the Google Art Project scan; Leonardo, The Ermine as a Symbol of Purity, c. 1494 (Fitzwilliam Museum, Cambridge); Leonardo, Portrait of Isabella d'Este, 1499–1500 (Louvre); presumed self-portrait of Leonardo (Biblioteca Reale, Turin): public domain, via Wikimedia Commons.",
                  "Giovanni Ambrogio de Predis, Ludovico Sforza (Donatus Grammatica, Biblioteca Trivulziana, Milan); Master of the Pala Sforzesca, Sforza Altarpiece, c. 1494 (Pinacoteca di Brera, Milan); Bernardo Bellincioni, Rime, 1493 (BEIC); Portrait of Prince Adam Jerzy Czartoryski (National Museum in Kraków): public domain, via Wikimedia Commons.",
                  "Wawel Castle, 1940, and Hans Frank with German generals at Wawel (Polish National Digital Archive); the return of Lady with an Ermine to Kraków, April 1946 (Monuments, Fine Arts, and Archives program): public domain, via Wikimedia Commons.",
                  "Music: Palestrina, Agnus Dei from Missa in Festis Apostolorum (public domain); Anonymous, Prelude, played by Magdalena Tomsinska, Collegium Vocale Bydgoszcz (CC BY 3.0); Chopin, Nocturne in C-sharp minor, Op. posth. (CC BY 3.0); Beethoven, Piano Sonata No. 14 'Moonlight', I (public domain): via Wikimedia Commons."],
      "thumbnail": {"image": "ermine", "focus": [0.57, 0.44], "span": 0.41},
      "intro_chapter": "This Is Not a Pet", "outro_chapter": "The Painting Alone",
      "sources": ["https://mnk.pl/en/collections/lady-with-an-ermine/",
                  "https://www.gutenberg.org/cache/epub/25622/pg25622.txt",
                  "https://www.finestresullarte.info/en/works-and-artists/leonardo-da-vinci-s-lady-with-an-ermine-the-first-portrait-in-modern-history",
                  "https://www.theartnewspaper.com/2017/02/01/the-history-of-leonardos-lady",
                  "https://www.theartnewspaper.com/news/behind-the-scenes-of-polands-euro100m-art-deal",
                  "https://www.nationalgeographic.com/history/article/ermine-weasel-stoat-royal-renaissance-robes",
                  "https://daily.jstor.org/lady-with-an-ermine-meets-nazi-art-thief-hans-frank",
                  "https://encyclopedia.ushmm.org/content/en/article/hans-frank",
                  "https://www.pbs.org/newshour/arts/why-finding-nazi-looted-art-is-a-question-of-justice",
                  "https://www.latimes.com/archives/la-xpm-2003-apr-01-et-muchnic1-story.html",
                  "https://time.com/3447660/scientist-secrets-from-leonardo-da-vinci-painting-lady-with-an-ermine",
                  "https://www.foxnews.com/science/scientist-unlocks-da-vinci-paintings-secrets",
                  "https://en.wikipedia.org/wiki/Lady_with_an_Ermine"],
      "pinned_comment": "Cecilia lent her portrait to Isabella d'Este in 1498 and warned her it no longer looked like her. She was about twenty-five. Would you have sent it? 👁️"}

story = {
 "slug": "leonardo-ermine-long", "format": "long", "slot": "2026-12-26", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "hidden", "experiment": {"id": "E4", "arm": "B"},
 "meta": {"painter": "Leonardo da Vinci", "born": 1452, "died": 1519, "painting": "Lady with an Ermine", "year": "c. 1489–1491",
          "museum": "Czartoryski Museum (National Museum in Kraków)", "city": "Kraków", "image": "ermine",
          "image_credit": "National Museum in Kraków, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1519, "note": "Leonardo d. 1519; paintings and drawings by Leonardo, Ambrogio de Predis, Titian, the Master of the Pala Sforzesca, "
            "and 18th–19th-century portraits: public domain. Wartime photographs (Wawel 1940, the 1946 return, US Army/MFAA): public domain. "
            "Music: Renaissance and Chopin recordings released by their performers (CC0 / CC BY / CC BY-SA, credited); no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
