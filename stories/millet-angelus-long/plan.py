"""Writes story.json for the long video of 7 Dec 2026 (16:9): Millet's The Angelus (Musée d'Orsay). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/millet-angelus-long/plan.py"""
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

YT = {"titles": ["Dalí Was Sure This Painting Hid a Dead Child", "Are These Farmers Praying Over a Coffin?"],
      "description_lead": "Jean-François Millet's The Angelus (1857–1859, Musée d'Orsay, Paris) looks like the calmest picture in France: two farmers stop digging potatoes at dusk to pray when the church bell of Chailly rings. In a letter of 1865 Millet said he painted it remembering how his grandmother made them stop work in the fields to say the Angelus for the poor dead. Ordered around 1857 by the American Thomas Gold Appleton, who never collected it, it sold for about a thousand francs; a Belgian owner traded it away because its 'eternal ringing' bothered him. On 1 July 1889 the Louvre and the American Art Association fought over it at the Secrétan sale: 553,000 francs, a record for a modern painting, to cries of 'Vive la France!'. The government refused to pay, the painting toured the United States, and Alfred Chauchard bought it back for 750,000 francs and left it to the Louvre (1909). In August 1932 a man slashed it with a knife. That June, Salvador Dalí, who had stared at a copy of it as a schoolboy in Figueres, says the image came back to him; he wrote The Tragic Myth of Millet's Angelus, saw the woman as a praying mantis and became sure the two were praying over their dead son's coffin. The X-ray the Louvre made at his request shows a dark shape in the ground at their feet; Dalí said it was the coffin. Nobody has proven it (Dawn Adès, The Dalí Museum's Avant-garde Studies, 2016).",
      "hashtags": ["#arthistory", "#millet", "#dali"],
      "credits": ["Jean-François Millet, The Angelus (Musée d'Orsay, Paris), The Gleaners (Musée d'Orsay), Man with a Hoe (J. Paul Getty Museum), Millet's Family Home at Gruchy (Museum of Fine Arts, Boston), The Church at Gréville (Musée d'Orsay): public domain, via Wikimedia Commons.",
                  "Charles Albert Waltner, The Angelus, etching after Millet, 1881 (The Metropolitan Museum of Art, CC0); print after The Angelus, 1867 (Rijksmuseum, CC0); Félix Ziem, Barbizon, twilight (Petit Palais / Paris Musées, CC0): via Wikimedia Commons.",
                  "Photographs: Nadar, Jean-François Millet, 1856–1858 (Bibliothèque nationale de France); Agence Rol, the funeral of Alfred Chauchard, 1909, and the Louvre, 1932 (BnF / Gallica); Photoglob Co., Exposition Universelle, Paris, 1889; Lluís Marià Vidal, Figueres, 1900s (Arxiu del Centre Excursionista de Catalunya): public domain, via Wikimedia Commons.",
                  "Sir William Jardine, The Naturalist's Library, Entomology, plate 8 (Mantis religiosa), 1840: public domain, via Wikimedia Commons.",
                  "Music: Gounod, Ave Maria (choir recording by Jgmo30, CC0); Satie, Gymnopédie No. 1 (Michael Laucke, public domain); Chopin, Nocturne in C minor, B. 108 (Diana Hughes, public domain); Satie, Gnossienne No. 1 (Jmfayard, CC BY-SA 3.0); Chopin, Prelude in E minor, Op. 28 No. 4 (Ivan Ilić, CC BY 3.0): via Wikimedia Commons.",
                  "Salvador Dalí's paintings and photographs of him are still in copyright and are not shown."],
      "thumbnail": {"image": "angelus", "focus": [0.585, 0.29], "span": 0.155},
      "intro_chapter": "The Calmest Picture in France", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.musee-orsay.fr/fr/oeuvres/langelus-345",
                  "https://pba.lille.fr/var/www/storage/original/application/293d69e2460e4b29ca4133dc4e11b937.pdf",
                  "https://www.napoleon.org/histoire-des-2-empires/tableaux/langelus/",
                  "https://www.napoleon.org/en/essential_napoleon/key_painting/files/476631.asp",
                  "https://thedali.org/wp-content/uploads/2016/11/proceedings-ADES-en_edits_11.25.16_final.pdf",
                  "https://www.vangoghmuseum.nl/en/about/news-and-press/press-releases/jean-francois-millets-the-angelus-for-the-first-time-in-the-netherlands",
                  "https://www.theartnewspaper.com/2019/10/04/the-artist-whom-van-gogh-most-admiredand-whose-work-fetched-record-prices",
                  "https://time.com/archive/6767119/art-stabbed-at-prayers/",
                  "https://www.slam.org/explore-the-collection/millet-and-modern-art/",
                  "https://archive.org/details/lavieetloeuvrede00sensuoft",
                  "https://archive.org/details/gri_33125007586635",
                  "https://archive.org/details/in.ernet.dli.2015.76092",
                  "https://prod.centrepompidou.fr/media/document/cb/a5/cba53af99502c04e87e30cffa7754821/normal.pdf",
                  "https://museoreinasofia.es/en/collections/artwork/angelus-arquitectonico-de-millet-millets-architectonic-angelus",
                  "https://revistas.uma.es/index.php/boletin-de-arte/article/download/7978/14027",
                  "https://www.newadvent.org/cathen/01486b.htm"],
      "pinned_comment": "When Millet's friend first saw the finished painting and said \"It's the Angelus!\", Millet answered: \"Yes, that's it… you can hear the bell.\"\n\nDo you see a basket of potatoes, or a grave? 👁️"}

story = {
 "slug": "millet-angelus-long", "format": "long", "slot": "2026-12-07", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark-legend", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Jean-François Millet", "born": 1814, "died": 1875, "painting": "The Angelus", "year": "1857–1859",
          "museum": "Musée d'Orsay", "city": "Paris", "image": "angelus",
          "image_credit": "Musée d'Orsay, Paris, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1875, "note": "Millet d. 1875, Waltner d. 1925, Ziem d. 1911, Nadar d. 1910, Agence Rol and Photoglob photographs (1889–1932, "
            "PD per BnF/Commons), Vidal d. 1922, Jardine 1840: public domain. Dalí (d. 1989) is narrated, never shown. Music: Gounod, Satie, Chopin "
            "(composers d. before 1926); recordings CC0/PD/CC BY/CC BY-SA by their uploaders (credited), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
