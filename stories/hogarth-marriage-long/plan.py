"""Writes story.json for the long video of 7 Jan 2027 (16:9): William Hogarth's Marriage A-la-Mode (National Gallery, London). The script lives in
script.py; shots and overlays are anchored to words by text (see A()), so the plan survives script edits.
usage: python stories/hogarth-marriage-long/plan.py"""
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

NG = "https://www.nationalgallery.org.uk/paintings/william-hogarth-marriage-a-la-mode-"
YT = {"titles": ["This Is the Most Disturbing Wedding in Art", "What Is That Black Spot on the Groom's Neck?"],
      "description_lead": "William Hogarth's Marriage A-la-Mode (six paintings, about 1743, National Gallery, London) begins with a sale: a broke earl marries his son to the daughter of a rich London alderman. The groom has a black spot on his neck, Hogarth's sign for syphilis, and nobody in the room is looking at it. This film follows that spot through all six pictures and asks who pays for this marriage: the sick girl in the doctor's room, the husband, the lawyer Silvertongue, the bride whose father takes the ring off her finger while she dies, or somebody who wasn't born when the contract was signed. Hogarth himself had married in secret, without permission, and was a governor of London's Foundling Hospital, whose first notice, in 1741, refused any baby with the \"French Pox\".",
      "hashtags": ["#arthistory", "#hogarth", "#nationalgallery"],
      "credits": ["William Hogarth, Marriage A-la-Mode, 1–6, about 1743 (National Gallery, London); Self-portrait with a Pug Dog; Mrs Jane Hogarth; The Idle 'Prentice Executed at Tyburn, 1747; The Foundlings, engraved by F. Morellon de la Cave, 1739 (British Museum); Jonathan Richardson, Sir James Thornhill: public domain, via Wikimedia Commons.",
                  "The Foundling Hospital, a bird's-eye view, engraving by Nathaniel Parr: photo Wellcome Collection, CC BY 4.0, via Wikimedia Commons.",
                  "Music, via Wikimedia Commons: " + " | ".join(dict.fromkeys(t["credit"] for t in MUSIC.get("tracks", [])))],
      "thumbnail": {"image": "s1", "focus": [0.215, 0.545], "span": 0.32, "at": [0.5, 0.5]},
      "intro_chapter": "Who Pays?", "outro_chapter": "The Painting Alone",
      "sources": [NG + x for x in ("1-the-marriage-settlement", "2-the-tete-a-tete", "3-the-inspection", "4-the-toilette", "5-the-bagnio", "6-the-lady-s-death")] + [
                  "https://www.gutenberg.org/ebooks/51978",
                  "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Hogarth,_William_(1697-1764)",
                  "https://www.cambridge.org/core/product/B6847063F5F6FF0D96E8BACC2A4611E0/core-reader",
                  "https://hekint.org/2017/01/24/a-night-with-venus-a-lifetime-with-mercury-syphilis-among-the-british-aristocracy-in-william-hogarths-marriage-a-la-mode/",
                  "https://foundlingmuseum.org.uk/event/hogarths-children/",
                  "https://foundlingmuseum.org.uk/tokens-of-history/tokens-and-foundling-hospital/becoming-a-foundling-child/",
                  "https://coramstory.org.uk/explore/content/blog/admissions-to-the-foundling-hospital/"],
      "pinned_comment": "When Hogarth finally sold these six paintings, the buyer expected a room full of noblemen. He found only Hogarth and one friend, and took all six for 120 guineas.\n\nWho do YOU think pays the most in this story? 👁️"}

story = {
 "slug": "hogarth-marriage-long", "format": "long", "slot": "2027-01-07", "voice": "af_heart", "speed": 0.94, "tail": 26.0, "lead": 3.0,
 "hook_type": "dark",
 "meta": {"painter": "William Hogarth", "born": 1697, "died": 1764, "painting": "Marriage A-la-Mode: 1, The Marriage Settlement", "year": "about 1743",
          "museum": "National Gallery", "city": "London", "image": "s1",
          "image_credit": "The National Gallery, London, via Wikimedia Commons (public domain)"},
 "rights": {"creator_died": 1764, "note": "Hogarth d. 1764, Richardson d. 1745, Morellon de la Cave and Parr 18th century: public domain. One Wellcome Collection photograph (CC BY 4.0) credited on screen and in the description. Music: Musopen, US Air Force Band and performer-released recordings (Zadok the Priest CC BY 3.0, Gymnopédie CC BY-SA 4.0): no famous performers or label transfers."},
 "say": {}, "ipa": {}, "chirp_say": {},
 "lines": [{"id": lid, "perf": [[x, round(min(p * 1.3, 2.6) if p < 2 else p, 2), v] for x, p, v in perf]} for lid, perf in L],
 "images": IM, "shots": S, "overlays": O, "sfx": SFX, "music": MUSIC, "facts": FACTS, "next": False,
 "youtube": YT,
}
from script import SAY, IPA, CHIRP, CHIRP_IPA
story["say"].update(SAY); story["ipa"].update(IPA); story["chirp_say"].update(CHIRP); story["chirp_ipa"] = dict(CHIRP_IPA)
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1, ensure_ascii=False)
print(f"story.json: {len(L)} lines, {sum(len(w) for w in WORDS.values())} words, {len(S)} shots, {len(O)} overlays")
