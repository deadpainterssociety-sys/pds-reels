"""Writes story.json for the long video of 17 Dec 2026 (16:9): John Everett Millais's Ophelia (Tate Britain). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/millais-ophelia-long/plan.py"""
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

YT = {"titles": ["She Posed as a Drowning Girl… Then They Dug Her Up", "Is This Girl Dying… or in ECSTASY?"],
      "description_lead": "John Everett Millais's Ophelia (1851–2, Tate Britain, London) shows Shakespeare's Ophelia floating in a stream, singing as she drowns, her hands and lips open. Millais, 22, painted the river first, by the Hogsmill in Surrey, for five months; then, in his London studio, his model Elizabeth Siddal lay in a bath of water warmed by oil lamps, in an old silver-embroidered dress he bought for four pounds. One day the lamps went out and Millais, absorbed in his work, didn't notice: she stayed in the cold water until she was 'quite benumbed', fell ill, and her father threatened to sue for £50. The painting had already been sold, unfinished, for 300 guineas. Siddal became an artist and poet herself (John Ruskin offered her £150 a year for her work; she was the only woman in the Pre-Raphaelite exhibition of 1857), married Dante Gabriel Rossetti in 1860, lost a stillborn daughter in 1861 and died of a laudanum overdose on 11 February 1862, aged 32: 'accidental death', said the inquest; probably suicide, say scholars. Rossetti buried his unpublished poems in her coffin, and on the night of 5 October 1869 had her grave in Highgate Cemetery opened to get them back. Then came the legend that she was 'still beautiful', her red hair grown to fill the coffin: a fabrication, as a scholar puts it, that people wanted to believe.",
      "hashtags": ["#arthistory", "#millais", "#ophelia"],
      "credits": ["John Everett Millais, Ophelia (Tate Britain), John Ruskin (Ashmolean Museum, Oxford) and the 1866 engraving of Ophelia (Metropolitan Museum of Art, CC0); William Holman Hunt, Portrait of John Everett Millais: public domain, via Wikimedia Commons.",
                  "Elizabeth Siddal, Self-Portrait (1853–4) and St Agnes' Eve; Dante Gabriel Rossetti, Beata Beatrix (Tate Britain), Regina Cordium (1860) and drawings of Elizabeth Siddal (incl. Yale Center for British Art, CC0); Lewis Carroll, photograph of Dante Gabriel Rossetti (1863); Eugène Delacroix, The Death of Ophelia (Louvre): public domain, via Wikimedia Commons.",
                  "The Hogsmill River: photo Dudley Miles, CC BY-SA 3.0, via Wikimedia Commons.",
                  "Highgate West Cemetery, the Egyptian Avenue: photo Marathon (geograph.org.uk), CC BY-SA 2.0, via Wikimedia Commons.",
                  "The Rossetti family grave, Highgate Cemetery: photo Simon Edwards Esq, CC BY-SA 4.0, via Wikimedia Commons.",
                  "Bottle for opium tincture: Wellcome Collection, CC BY 4.0, via Wikimedia Commons."],
      "thumbnail": {"image": "ophelia", "focus": [0.36, 0.63], "span": 0.30},
      "intro_chapter": "The Drowning Girl", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.tate.org.uk/art/artworks/millais-ophelia-n01506/story-ophelia",
                  "https://www.tate.org.uk/tate-etc/issue-3-spring-2005/microtate-3",
                  "https://www.tate.org.uk/art/artworks/millais-ophelia-n01506",
                  "https://www.tate.org.uk/art/artworks/rossetti-beata-beatrix-n01279",
                  "https://archive.org/details/lifelettersofsir01milliala",
                  "https://www.connotations.de/article/lost-and-found-textual-and-intertextual-retrieval-in-dante-gabriel-rossettis-exhumation-letters-and-the-willowwood-sonnets/",
                  "https://rossettiarchive.iath.virginia.edu/docs/s472.raw.html",
                  "https://rossettiarchive.iath.virginia.edu/docs/s168.rap.html",
                  "https://rossettiarchive.iath.virginia.edu/docs/1-1870.exhum.raw.html",
                  "https://ashmolean.org/node/2795106",
                  "https://hekint.org/2021/09/17/a-very-victorian-drug/",
                  "https://www.sothebys.com/en/articles/the-tragic-death-of-dante-gabriel-rossettis-ethereal-muse-elizabeth-siddal",
                  "https://www.folger.edu/explore/shakespeares-works/hamlet/read/4/7/",
                  "https://www.folger.edu/explore/shakespeares-works/hamlet/read/5/1/"],
      "pinned_comment": "Before Ophelia, Millais spent five months on that riverbank, and joked in a letter that the wind might blow him in, so he would become \"intimate with the feelings of Ophelia when that lady sank to muddy death.\"\n\nWhen you look at her now, do you see a beautiful painting, or a woman in a cold bath? 👁️"}

story = {
 "slug": "millais-ophelia-long", "format": "long", "slot": "2026-12-17", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "John Everett Millais", "born": 1829, "died": 1896, "painting": "Ophelia", "year": "1851–2",
          "museum": "Tate Britain", "city": "London", "image": "ophelia",
          "image_credit": "Tate, London, via Google Arts & Culture and Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1896, "note": "Millais d. 1896, Siddal d. 1862, Rossetti d. 1882, Holman Hunt d. 1910, Delacroix d. 1863, Lewis Carroll d. 1898: public domain (the Met's engraving CC0). CC photos (Hogsmill River, Highgate Cemetery x2, Wellcome bottle) credited on screen and in the description. Music: recordings released by their performers (Musopen public domain; CC), no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
