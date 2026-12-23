"""Writes story.json for the long video of 31 Dec 2026 (16:9): Raphael's Sistine Madonna (Gemäldegalerie Alte Meister, Dresden). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/raphael-sistine-long/plan.py"""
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

YT = {"titles": ["Baby Jesus Just Saw How He Will DIE", "Why Is Baby Jesus So TERRIFIED?"],
      "description_lead": "Raphael's Sistine Madonna (1512–1513, Gemäldegalerie Alte Meister, Dresden) is famous for the two bored angels at the bottom. Look up, and the mother and child are frightened. Pope Julius II almost certainly ordered the picture for the high altar of San Sisto, a monastery church in Piacenza. In 1754 the monks, short of money, sold it to Augustus III of Saxony and Poland, and it lost the thing it was painted to face. The philosopher Schopenhauer wrote of the child's horrified stare; Freud's patient 'Dora' stood in front of it for two hours and could not say why; Walter Benjamin repeated a theory that it was made for a dead pope's coffin; and in Moscow in 1955 the writer Vasily Grossman recognised the child's 'strange, unchildlike look' from Treblinka. In 1991 the art historian Andreas Prater explained the gaze: a crucifix stood on the choir screen opposite the altar. In 2020 the Dresden museum rebuilt that screen, and the frightened eyes met the cross again.",
      "hashtags": ["#arthistory", "#raphael", "#sistinemadonna"],
      "credits": ["Raphael, The Sistine Madonna (Gemäldegalerie Alte Meister, Dresden; Google Arts & Culture), Self-Portrait and Madonna del Cardellino (Uffizi), Small Cowper Madonna (National Gallery of Art, Washington), Portrait of Pope Julius II and The Mond Crucifixion (National Gallery, London): public domain, via Wikimedia Commons.",
                  "Louis de Silvestre, Portrait of Augustus III; Bernardo Bellotto, The Neumarkt in Dresden, 1747; view of the Dresden gallery, 1830; Karl Louis Preusser, In the Dresden Gallery, 1881; Ludwig Sigismund Ruhl, Arthur Schopenhauer, 1815; Max Halberstadt, Sigmund Freud, c. 1921; B. T. Babbitt advertising print, 1898 (Library of Congress); Vasily Grossman, Ogonyok, 1941; Institution of the Crib at Greccio, attributed to Giotto (Assisi); the Treblinka memorial, photo by Little Savage; cloister of San Sisto, photo by Andreaberselli (CC0): public domain or CC0, via Wikimedia Commons.",
                  "San Sisto, Piacenza, interior: photo Mongolo1984, CC BY-SA 4.0; the copy of the Sistine Madonna in San Sisto: photo Gppaless, CC BY-SA 4.0; Dresden from the town hall tower, 1945, and visitors in the Dresden gallery: photos Richard Peter, Deutsche Fotothek, CC BY-SA 3.0 de: via Wikimedia Commons.",
                  "Music: Domenico Scarlatti, Stabat Mater (Stabat Mater; Fac ut animae) and Alonso Lobo, Versa est in luctum · The Tudor Consort (Free Music Archive), CC BY 3.0; Vivaldi, Concerto for 2 Mandolins RV 532, Andante · The Modena Chamber Orchestra (Musopen), public domain; Chopin, Prelude Op. 28 No. 4 · Ivan Ilić, CC BY 3.0: via Wikimedia Commons."],
      "thumbnail": {"image": "sistine", "focus": [0.465, 0.195], "span": 0.23, "at": [0.52, 0.46]},
      "intro_chapter": "The Child's Eyes", "outro_chapter": "The Painting Alone",
      "sources": ["https://gemaeldegalerie.skd.museum/en/exhibitions/raphael-and-the-madonna/",
                  "https://gemaeldegalerie.skd.museum/en/exhibitions/archiv/the-sistine-madonna/",
                  "https://www.museivaticani.va/content/dam/museivaticani/pdf/eventi_novita/iniziative/spazioincontro/2011/Splendore_celeste_madonna_sistina_de.pdf",
                  "https://literaturkritik.de/koja-raffael-und-die-madonna,29149.html",
                  "https://www.murrer-rahmen.de/en/blog/raphael-s-em-sistine-madonna-em-and-her-frames.html",
                  "https://www.nationalgallery.org.uk/paintings/raphael-portrait-of-pope-julius-ii",
                  "https://www.gutenberg.org/files/28420/28420-8.txt",
                  "https://web.mit.edu/allanmc/www/benjamin.pdf",
                  "https://www.lacanonline.com/2014/08/the-dora-parallax/",
                  "https://apollo-magazine.com/?p=947623",
                  "https://www.tretyakovgallerymagazine.com/articles/1-2020-66/sistine-madonna-dresden-and-moscow",
                  "https://www.gw2ru.com/arts/3980-ussr-return-trophey-dresden-gallery",
                  "https://ahc.leeds.ac.uk/fine-art/events/event/2491/ukraine-on-my-mind-raphael-after-the-holocaust",
                  "https://jewishreviewofbooks.com/articles/164/lucky-grossman/",
                  "https://lareviewofbooks.org/article/vasily-grossman-from-front-line-stalingrad-treblinka-reporting/",
                  "https://www.finestresullarte.info/en/works-and-artists/the-greccio-nativity-scene-of-st-francis-according-to-giotto"],
      "pinned_comment": "The mist behind the Virgin is made of angels' faces, dozens of them. Most people never notice.\n\nWhen you look at the child's eyes, what do YOU see: fear, or something else? 👁️"}

story = {
 "slug": "raphael-sistine-long", "format": "long", "slot": "2026-12-31", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "sacred-strange", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Raphael", "born": 1483, "died": 1520, "painting": "The Sistine Madonna", "year": "1512–1513",
          "museum": "Gemäldegalerie Alte Meister", "city": "Dresden", "image": "sistine",
          "image_credit": "Gemäldegalerie Alte Meister, Dresden, via Wikimedia Commons / Google Arts & Culture (public domain)"},
 "rights": {"creator_died": 1520, "note": "Raphael d. 1520, Silvestre d. 1760, Bellotto d. 1780, Ruhl d. 1887, Preusser d. before 1910, Halberstadt d. 1940: public domain. Grossman's portrait (Ogonyok, 1941, unknown author) is PD-Russia on Commons. CC photographs (Mongolo1984, Gppaless: CC BY-SA 4.0; Richard Peter/Deutsche Fotothek: CC BY-SA 3.0 de) credited on screen and in the description. Grossman's essay is quoted in one short phrase (trans. Robert Chandler). Music: Scarlatti, Lobo, Vivaldi, Chopin (all d. before 1900); performer-released CC BY 3.0 recordings (The Tudor Consort, Ivan Ilić) and a Musopen recording: no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
