"""Writes story.json for the long video of 10 Dec 2026 (16:9): Sargent's Madame X (Metropolitan Museum of Art). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/sargent-madamex-long/plan.py"""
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

YT = {"titles": ["One Fallen Strap Destroyed This Woman's Name", "Why Did Paris Laugh at This Woman's Body?"],
      "description_lead": "John Singer Sargent's Madame X (1883–84, The Metropolitan Museum of Art, New York) is a portrait of Virginie Amélie Avegno Gautreau (1859–1915), a Louisiana-born 'professional beauty' of Paris society, famous for her lavender-powdered skin and rouged ears. Nobody paid Sargent to paint her: he asked, writing that she was 'waiting for someone to propose this homage to her beauty'. With her agreement he painted the right jeweled strap of her gown slipping off her shoulder. At the Salon of May 1884 the portrait was mocked: his friend Ralph Curtis wrote that 'she looks decomposed. All the women jeer', Le Figaro joked 'One more struggle and the lady will be free', and her mother made a scene in his studio: 'My daughter is lost, all Paris mocks her, she will die of grief.' Sargent refused to withdraw it, repainted the strap after the Salon, kept the picture in his studio for more than twenty years and settled in London. Gautreau sat again with bare shoulders for Gustave Courtois (1891) and in 1905 told Sargent the Kaiser thought her portrait the most fascinating likeness of a woman he had ever seen. In January 1916, after her death, Sargent offered the painting to the Met for £1,000 ('I suppose it is the best thing I have done') and asked that it not be called by her name: she became Madame X.",
      "hashtags": ["#arthistory", "#sargent", "#madamex"],
      "credits": ["John Singer Sargent, Madame X (Madame Pierre Gautreau), 1883–84, and his drawings of Madame Gautreau (The Metropolitan Museum of Art, Open Access, CC0); Madame Gautreau Drinking a Toast (Isabella Stewart Gardner Museum); Study of Mme Gautreau (Tate); Self-Portrait, 1886 (Aberdeen Art Gallery); Self-Portrait, 1907 (Uffizi): public domain, via Wikimedia Commons.",
                  "Gustave Courtois, Madame Gautreau, 1891 (Musée d'Orsay); Antonio de La Gandara, Madame Pierre Gautreau, 1898; Jean Béraud, Leaving the Salon at the Palais de l'Industrie, c. 1890 (Musée Carnavalet): public domain, via Wikimedia Commons.",
                  "Photographs: Madame X at the Salon of 1884; Adolphe Giraudon, Sargent in his studio, c. 1885; Virginie Avegno, c. 1878; Neurdein, the Champs-Élysées, c. 1885–90; T. H. Voigt, Wilhelm II, 1905; Auguste Léveillé, Salon de 1884 (Paris Musées, CC0): public domain, via Wikimedia Commons.",
                  "Music: Fauré, Élégie (Hans Goldstein, cello, Eli Kalman, piano, CC BY-SA 2.0); Debussy, Première Arabesque (Patrizia Prati, CC BY-SA 4.0); Satie, Gnossienne No. 3 (La Pianista, CC BY-SA 3.0); Chopin, Nocturne Op. 55 No. 1 (Luke Faulkner, Musopen, CC0); Massenet, Méditation from Thaïs (Wasei Duo: David Hernando Vitores, Kayoko Morimoto, CC BY-SA 4.0): via Wikimedia Commons."],
      "thumbnail": {"image": "mx", "focus": [0.52, 0.178]},
      "intro_chapter": "The Woman in Black", "outro_chapter": "The Painting Alone",
      "sources": ["https://www.metmuseum.org/art/collection/search/12127",
                  "https://www.metmuseum.org/perspectives/how-madame-x-came-to-the-met",
                  "https://www.metmuseum.org/essays/revealing-madame-x",
                  "https://archive.org/details/johnsargent00char",
                  "https://www.bbc.com/culture/article/20141222-who-was-the-mysterious-madame-x",
                  "https://smarthistory.org/sargent-madame-x-madame-pierre-gautreau/",
                  "https://www.musee-orsay.fr/fr/artistes/oeuvres/134423/M",
                  "https://www.metmuseum.org/essays/john-singer-sargent-1856-1925",
                  "https://www.metmuseum.org/art/collection/search/20012492",
                  "https://collectionapi.metmuseum.org/public/collection/v1/objects/12127",
                  "https://archive.org/download/johnsargent00char/johnsargent00char_djvu.txt",
                  "https://web.archive.org/web/20141007112348/http://smarthistory.khanacademy.org/sargents-madame-x-madame-pierre-gautreau.html",
                  "https://en.wikipedia.org/wiki/Portrait_of_Madame_X"],
      "pinned_comment": "In a letter to a friend, Sargent described his sitter's skin as \"a uniform lavender or blotting-paper colour all over\"… and still called her \"the Portrait of a Great Beauty\".\n\nWas the scandal about the strap, or about her? 👁️"}

story = {
 "slug": "sargent-madamex-long", "format": "long", "slot": "2026-12-10", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "hidden", "experiment": {"id": "E4", "arm": "A"},
 "meta": {"painter": "John Singer Sargent", "born": 1856, "died": 1925, "painting": "Madame X (Virginie Amélie Avegno Gautreau)", "year": "1883–1884",
          "museum": "Metropolitan Museum of Art", "city": "New York", "image": "mx",
          "image_credit": "The Metropolitan Museum of Art, New York (Open Access, CC0), via Wikimedia Commons"},
 "rights": {"creator_died": 1925, "note": "Sargent d. 1925, Courtois d. 1923, La Gandara d. 1917, Béraud d. 1935, Léveillé d. 1900, Neurdein and "
            "Giraudon photographs (19th c.), T. H. Voigt photograph 1905, anonymous photograph c. 1878: public domain (Met images CC0). Music: Fauré, "
            "Debussy, Satie, Chopin, Massenet (composers d. before 1925); recordings PD/CC0/CC BY/CC BY-SA by their performers (credited), no famous "
            "performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
