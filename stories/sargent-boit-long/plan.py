"""Writes story.json for the long video of 2 Jan 2027 (16:9, E4 arm B): Sargent's The Daughters of Edward Darley Boit (Museum of Fine Arts, Boston). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/sargent-boit-long/plan.py"""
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

YT = {"titles": ["Someone Is MISSING From This Family Portrait", "What Happened to the Two Girls in the Dark?"],
      "description_lead": "John Singer Sargent painted The Daughters of Edward Darley Boit in Paris in 1882 (oil on canvas, Museum of Fine Arts, Boston). Julia, four, sits in the light with her doll; Mary Louisa, eight, stands alone; Jane, twelve, and Florence, fourteen, stand back in the dark between two vases six feet tall. There are no parents, and the mirror at the back shows only a window, the opposite of Velázquez's Las Meninas, which Sargent had copied in Madrid in 1879. The critic Philippe Burty called the picture 'cold and cruel' and saw 'an abrupt black hole' in it. Jane later broke down at eighteen; Florence, a pioneer of golf in Boston, was sent to an institution during the First World War and died two years later. Sargent first showed the painting as 'Portraits of Children'. The Boits had two more: a small son buried in Rome, and Neddie, their firstborn, who lived from about the age of five in an institution in Barre, Massachusetts, and died there in 1888. The historian Kathryn Irving has suggested that Sargent may have kept the empty space in the picture for him.",
      "hashtags": ["#arthistory", "#johnsingersargent", "#darkart"],
      "credits": ["John Singer Sargent, The Daughters of Edward Darley Boit, 1882 (Museum of Fine Arts, Boston); Mrs. Edward Darley Boit, 1887 (Museum of Fine Arts, Boston); Self-Portrait, 1886 (Aberdeen Art Gallery): public domain, via Wikimedia Commons.",
                  "Details of The Daughters of Edward Darley Boit, photographed in Paris in 2025: photos by David.Monniaux, CC BY-SA 4.0, via Wikimedia Commons (cropped).",
                  "Diego Velázquez, Las Meninas, 1656 (Museo del Prado, Madrid); one of the two Boit vases, Japan, 19th century (Museum of Fine Arts, Boston); André Brouillet, Une leçon clinique à la Salpêtrière, 1887; Edward Darley Boit, Poppi in the Casentino, Tuscany (Museum of Fine Arts, Boston): public domain, via Wikimedia Commons.",
                  "Music: Saint-Saëns, Aquarium · Seattle Youth Symphony, cond. Vilem Sokol (CC BY-SA 2.0); Vivaldi, Winter, I · The Modena Chamber Orchestra (public domain); Chopin, Waltz in A minor, B. 150 · Aya Higuchi (public domain); Grieg, The Death of Åse · Musopen Symphony (public domain); Saint-Saëns, The Swan · Matilda Colliard and Stefano Ligoratti (CC BY 4.0): via Musopen and Wikimedia Commons."],
      "thumbnail": {"image": "boit", "focus": [0.43, 0.42], "span": 0.42},
      "intro_chapter": "These Four Sisters Are Disappearing", "outro_chapter": "The Painting Alone",
      "sources": ["https://collections.mfa.org/objects/31782/the-daughters-of-edward-darley-boit",
                  "https://www.lrb.co.uk/v32/n15/ruth-bernard-yeazell/maisies-sisters",
                  "https://muse.jhu.edu/pub/1/article/929784",
                  "https://preprint.press.jhu.edu/bhm/sites/default/files/2024-01/Irving.pdf",
                  "https://pubmed.ncbi.nlm.nih.gov/38881470",
                  "https://americanart.si.edu/node/888",
                  "https://www.mfa.org/collections/publications/sargents-daughters",
                  "https://www.museodelprado.es/en/whats-on/exhibition/invited-work-the-daughters-of-edward-darley-boit/0f06721d-0577-4c66-af76-e0f4ed83bd14",
                  "https://www.metmuseum.org/art/collection/search/894914",
                  "https://www.wbur.org/news/2025/02/25/mfa-john-singer-sargent-edward-darley-boit",
                  "https://www.wbur.org/news/2010/03/15/mfa-prado",
                  "https://art.stanford.edu/news/looking-and-feeling-psychological-intensity-unusual-parisian-portrait"],
      "pinned_comment": "One critic dismissed this painting as 'four corners and a void', and nobody knows who said it. Who do you think belongs in the empty space? 👁️"}

story = {
 "slug": "sargent-boit-long", "format": "long", "slot": "2027-01-02", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "hidden", "experiment": {"id": "E4", "arm": "B"},
 "meta": {"painter": "John Singer Sargent", "born": 1856, "died": 1925, "painting": "The Daughters of Edward Darley Boit", "year": "1882",
          "museum": "Museum of Fine Arts, Boston", "city": "Boston", "image": "boit",
          "image_credit": "Museum of Fine Arts, Boston, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1925, "note": "Sargent d. 1925, Velázquez d. 1660, Boit d. 1915, Brouillet d. 1914: public domain. Close-up photographs of the "
            "painting by David.Monniaux, CC BY-SA 4.0 (credited). Music: Musopen public-domain recordings and CC BY / CC BY-SA recordings by their performers (credited)."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
