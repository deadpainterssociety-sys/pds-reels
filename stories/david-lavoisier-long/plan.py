"""Writes story.json for the long video of 28 Dec 2026 (16:9): Jacques-Louis David's portrait of Antoine-Laurent and
Marie-Anne Lavoisier (Metropolitan Museum of Art). The script lives in script.py; shots and overlays are anchored to words by
text (see A()), so the plan survives script edits.
usage: python stories/david-lavoisier-long/plan.py"""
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
if os.path.exists(VISUALS): exec(open(VISUALS).read())   # images, shots, overlays, music

FACTS = json.load(open(os.path.join(HERE, "facts.json"))) if os.path.exists(os.path.join(HERE, "facts.json")) else []

HSCRED = "Silvia A. Centeno, Dorothy Mahon, Federico Carò and David Pullins, The Metropolitan Museum of Art, Heritage Science 9, 84 (2021), CC BY 4.0"
YT = {"titles": ["The Tax Man Under This Painting Lost His HEAD", "Who Is Hiding UNDER This Famous Couple?"],
      "description_lead": "Jacques-Louis David's portrait of Antoine-Laurent Lavoisier, the father of modern chemistry, and his wife and collaborator Marie-Anne Paulze (1788, The Metropolitan Museum of Art, New York) looks like a scene in a laboratory: glass and brass instruments, a pen, a portfolio of her drawings. But Lavoisier's fortune came from the General Farm, the private company that collected the king's taxes, and the couple paid David 7,000 livres for the picture (receipt of 16 December 1788). The portrait was withdrawn from the Salon of 1789 at the last minute and not shown in public until 1889. On 8 May 1794 Lavoisier was guillotined with his father-in-law and 26 other tax farmers; David, a deputy of the Convention, had voted for the king's death and sat on the Committee of General Security. In 2019–2021 the Met's conservators and scientists (Dorothy Mahon, Silvia A. Centeno, Federico Carò, David Pullins) found a first version under the paint: Marie-Anne in an enormous feathered hat of autumn 1787, Lavoisier in a brown suit and a red cloak at a gilt-bronze desk, bookshelves, a globe, and none of the scientific instruments.",
      "hashtags": ["#arthistory", "#jacqueslouisdavid", "#lavoisier"],
      "credits": ["Paintings and drawings by Jacques-Louis David (The Metropolitan Museum of Art, New York; Musée du Louvre, Paris; Royal Museums of Fine Arts of Belgium, Brussels): public domain, via Wikimedia Commons; details of the Lavoisier portrait: The Metropolitan Museum of Art, CC0.",
                  "Infrared reflectogram and macro X-ray fluorescence maps of the Lavoisier portrait: " + HSCRED + ".",
                  "Magasin des Modes Nouvelles, 10 November 1787 (Rijksmuseum, Amsterdam), CC0; Pietro Antonio Martini, Exposition au Salon du Louvre en 1787 (The Metropolitan Museum of Art), CC0; Jean-Louis Prieur, the toll gate of La Conférence burning, 12 July 1789, and the Barrière du Faubourg Saint-Martin (Musée Carnavalet, Paris Musées), CC0; Jean Houel, the taking of the Bastille, 1789 (Musée Carnavalet), CC0; Pierre-Antoine Demachy, An Execution on the Place de la Révolution (Musée Carnavalet), public domain; Joseph Boze, Jean-Paul Marat (Musée Carnavalet), public domain.",
                  "Marie-Anne Lavoisier, drawing of a respiration experiment, c. 1790; plates engraved by Marie-Anne Paulze Lavoisier for the Traité élémentaire de chimie, 1789; portrait of Joseph-Louis Lagrange; John D. Rockefeller Jr. (Library of Congress); L'Exposition universelle de Paris, 1889: public domain, via Wikimedia Commons.",
                  "Music: Mozart, String Quartet No. 15 in D minor, K421 (Musopen String Quartet); String Quartet No. 19, K465 'Dissonance' (Musopen String Quartet); Symphony No. 40 in G minor, K550 (Musopen Symphony): public domain, via Wikimedia Commons."],
      "thumbnail": {"image": "couple", "focus": [0.54, 0.36], "span": 0.4},
      "intro_chapter": "Another Couple", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.metmuseum.org/art/collection/search/436106",
                  "https://www.metmuseum.org/perspectives/david-lavoisier-conservation",
                  "https://www.metmuseum.org/press/news/2021/lavoisier-portrait-discoveries",
                  "https://doi.org/10.1186/s40494-021-00551-y",
                  "https://www.britannica.com/biography/Antoine-Lavoisier",
                  "https://www.sciencehistory.org/education/scientific-biographies/antoine-laurent-lavoisier/",
                  "https://blog.sciencemuseum.org.uk/celebrating-madame-lavoisier/",
                  "https://www.encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/lavoisier-marie-1758-1836",
                  "https://www.ngv.vic.gov.au/napoleon/art-and-design/jacques-louis-david.html",
                  "https://www.newstatesman.com/culture/2021/04/jacques-louis-david-view-from-luxembourg",
                  "https://jornal.usp.br/?p=913227",
                  "https://www.parismuseescollections.paris.fr/fr/musee-carnavalet/oeuvres/incendie-de-la-barriere-de-l-octroi-de-la-conference-actuel-64-avenue-de",
                  "https://www.metmuseum.org/essays/the-legacy-of-jacques-louis-david-1748-1825"],
      "pinned_comment": "Under the grey wall above Marie-Anne's head, the Met's scans found a black hat with red ribbons, feathers and flowers, the fashion of autumn 1787. David covered it with paint so thin and so well matched that nobody noticed for 230 years.\n\n"
                        "If you could have your portrait repainted, what would you ask the painter to leave out? 👁️"}

story = {
 "slug": "david-lavoisier-long", "format": "long", "slot": "2026-12-28", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "hidden", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "Jacques-Louis David", "born": 1748, "died": 1825,
          "painting": "Antoine-Laurent Lavoisier and Marie-Anne Lavoisier", "year": "1788",
          "museum": "Metropolitan Museum of Art", "city": "New York", "image": "couple",
          "image_credit": "The Metropolitan Museum of Art, New York, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1825, "note": "David d. 1825; Martini, Prieur, Houel, Demachy, Boze, Marie-Anne Lavoisier (d. 1836): public domain. Met, Rijksmuseum and Paris Musées files CC0. The IRR and MA-XRF figures come from an open-access article (Heritage Science 9:84, 2021, CC BY 4.0), credited on screen and in the description. Photograph of John D. Rockefeller Jr. (Library of Congress), public domain. Music: Mozart, Musopen recordings (public domain), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
