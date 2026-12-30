# Visual plan for the long video of 7 Jan 2027: William Hogarth's Marriage A-la-Mode (National Gallery, London).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Points found by looking (grid.py).
P = lambda **kw: kw
F = lambda k, c, pts, **kw: IM.update({k: P(file=f"src/{k}.jpg", commons="File:" + c, points={"center": [0.5, 0.5], **pts}, **kw)})
F("s1", "William Hogarth - Marriage A-la-Mode 1 The Marriage Settlement.jpg",
  {"earl": [0.79, 0.57], "earltree": [0.81, 0.72], "tree": [0.8, 0.86], "foot": [0.68, 0.84], "house": [0.76, 0.34], "alderman": [0.48, 0.58], "gold": [0.66, 0.68],
   "goldbags": [0.53, 0.78], "table": [0.62, 0.6], "sofa": [0.2, 0.58], "groom": [0.12, 0.56], "neck": [0.112, 0.526], "bride": [0.24, 0.56], "ring": [0.29, 0.65],
   "lawyer": [0.29, 0.5], "dogs": [0.12, 0.87], "scene": [0.5, 0.58]}, depth=True, long=3840)
F("s2", "William Hogarth - Marriage A-la-Mode 2 The Tête à Tête.jpg",
  {"clock": [0.92, 0.22], "wife": [0.56, 0.48], "husband": [0.87, 0.52], "neck": [0.884, 0.481], "cap": [0.9, 0.71], "sword": [0.86, 0.88], "steward": [0.13, 0.46],
   "bills": [0.08, 0.57], "couple": [0.7, 0.55]}, long=3840)
F("s3", "William Hogarth - Marriage A-la-Mode 3 The Inspection.jpg",
  {"skull": [0.13, 0.62], "skeleton": [0.65, 0.35], "man": [0.6, 0.52], "neck": [0.61, 0.512], "pair": [0.66, 0.55], "girl": [0.735, 0.54], "girlwhole": [0.73, 0.68],
   "woman": [0.44, 0.45], "chest": [0.433, 0.455], "pills": [0.48, 0.62], "smile": [0.59, 0.495], "group": [0.58, 0.52]}, long=3840)
F("s4", "William Hogarth - Marriage A-la-Mode 4 The Toilette.jpg",
  {"lawyer": [0.78, 0.58], "crown": [0.37, 0.24], "countess": [0.63, 0.58], "ticket": [0.71, 0.63], "horns": [0.86, 0.8], "coral": [0.578, 0.655], "left": [0.28, 0.58], "room": [0.5, 0.62]}, long=3840)
F("s5", "William Hogarth - Marriage A-la-Mode 5 The Bagnio.jpg",
  {"masks": [0.24, 0.86], "husband": [0.57, 0.46], "wife": [0.44, 0.58], "window": [0.28, 0.5], "neck": [0.555, 0.43], "mirror": [0.55, 0.41], "pair": [0.5, 0.53], "door": [0.9, 0.42]}, long=3840)
F("s6", "William Hogarth - Marriage A-la-Mode 6 The Lady's Death.jpg",
  {"table": [0.82, 0.62], "dog": [0.87, 0.61], "paper": [0.47, 0.86], "father": [0.17, 0.5], "ring": [0.165, 0.555], "cheek": [0.316, 0.54], "kiss": [0.32, 0.52],
   "legs": [0.4, 0.68], "bottle": [0.5, 0.885], "left": [0.28, 0.55], "window": [0.84, 0.36], "nurse": [0.35, 0.53]}, long=3840)
F("pug", "Self-portrait with a Pug Dog (Tramp) by William Hogarth.jpg", {"face": [0.5, 0.3]})
F("thornhill", "Sir James Thornhill by Jonathan Richardson.jpg", {"face": [0.5, 0.35]})
F("jane", "Mrs Jane Hogarth.jpg", {"face": [0.5, 0.35]})
F("tyburn", "Pl. 11. The idle 'prentice executed at Tyburn - DPLA - c7050c05739c048b9752e48e288ad9b2.jpg", {"gallows": [0.6, 0.35]}, long=3840)
F("hospital", "The Foundling Hospital, Holborn, London; a bird's-eye view o Wellcome M0013522.jpg", {}, credit="Photo: Wellcome Collection, CC BY 4.0", long=3840)
F("foundlings", "(The Foundlings) (BM Cc,1.122).jpg", {})
W = dict(kind="image")
# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and on the child's cheek (c5f)
sh(0, "s1", "earl@2.0", "earl@2.15")   # from 0 s: the lead is music alone on his face (a first shot anchored to "cold1" shows a blown-up blur for 3 s)
sh(A("cold2"), "s1", "whole@1.0", "whole@1.03", hit="big", **W)
sh(A("cold2", "The", off=-0.1), "s1", "table@1.6", "table@1.68", fade=0.8)
sh(A("cold3", off=-0.5), "s1", "groom@2.0", "groom@2.1", fade=1.0)
sh(A("cold3", "Nobody", off=-0.1), "s1", "neck@2.85", "neck@3.0", fade=1.0)
sh(A("cold4", "So", off=-0.1), "s1", "scene@1.0", "scene@1.05", fade=1.2)
# I. The Sale
sh(A("c1a"), "s1", "earl@1.7", "earl@1.78", fade=1.2)
sh(A("c1a", "His", off=-0.1), "s1", "foot@2.0", "foot@2.1", fade=1.0, dim=-0.15)
sh(A("c1a", "One", off=0.3), "s1", "earltree@1.5", "earltree@1.58", fade=1.0)
sh(A("c1a", "It", off=-0.2), "s1", "tree@2.3", "tree@2.42", fade=1.0, dim=-0.1)
sh(A("c1b"), "s1", "house@2.0", "house@2.15", fade=1.0, dim=-0.15)
sh(A("c1c"), "s1", "alderman@1.9", "alderman@2.0", fade=1.0)
sh(A("c1c", "gold", off=-0.5), "s1", "goldbags@1.6", "goldbags@1.7", fade=1.0, dim=-0.1)
sh(A("c1d"), "s1", "scene@1.0", "scene@1.04", fade=1.0)
sh(A("c1d", "And", off=-0.2), "s1", "sofa@1.6", "sofa@1.66", fade=1.0)
sh(A("c1e"), "s1", "bride@2.1", "bride@2.2", fade=1.0)
sh(A("c1e", "He", off=-0.1), "s1", "groom@1.8", "groom@1.9", fade=1.0)
sh(A("c1e", "only", off=-0.3), "s1", "lawyer@2.1", "lawyer@2.2", fade=1.0)
sh(A("c1f"), "s1", "dogs@2.0", "dogs@2.1", fade=1.0, dim=-0.15)
sh(A("c1g"), "s1", "neck@2.4", "neck@2.6", fade=1.0)
sh(A("c1g", "The", off=-0.1), "s1", "groom@1.7", "groom@1.78", fade=1.0)
sh(A("c1h"), "s1", "table@1.3", "table@1.38", fade=1.0)
sh(A("c1h", "But", off=-0.2), "s1", "whole@1.0", "whole@1.03", fade=1.2, **W)
# II. The Morning After
sh(A("c2a"), "pug", "face@1.0", "face@1.07", fade=1.2)
sh(A("c2b", "Her", off=-0.1), "thornhill", "face@1.0", "face@1.06", fade=1.0, gray=0.8)
sh(A("c2b", "They", off=-0.1), "jane", "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c2b", "About", off=-0.1), "s2", "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c2c"), "s2", "wife@1.7", "wife@1.85", fade=1.0)
sh(A("c2d"), "s2", "husband@1.7", "husband@1.76", fade=1.0)
sh(A("c2d", "There's", off=-0.6), "s2", "cap@2.3", "cap@2.42", fade=1.0)
sh(A("c2e", off=-0.5), "s2", "sword@2.3", "sword@2.38", fade=1.0, dim=-0.1)
sh(A("c2e", "And", off=-0.2), "s2", "neck@2.8", "neck@2.9", fade=1.0)
sh(A("c2f"), "s2", "steward@1.6", "steward@1.68", fade=1.0)
sh(A("c2f", "His", off=-0.1), "s2", "bills@2.5", "bills@2.62", fade=1.0)
sh(A("c2g"), "s2", "center@1.0", "center@1.05", fade=1.0)
sh(A("c2g", "It", off=-0.1), "s2", "couple@1.35", "couple@1.43", fade=1.0)
# III. The Girl
sh(A("c3a"), "s3", "whole@1.0", "whole@1.03", fade=1.2, **W)
sh(A("c3b", off=-0.4), "s3", "skull@2.0", "skull@2.08", fade=1.0, dim=-0.2)
sh(A("c3b", "and", off=-0.1), "s3", "skeleton@2.0", "skeleton@2.08", fade=1.0, dim=-0.3)
sh(A("c3b", "come", off=0.1), "s3", "man@1.9", "man@1.98", fade=1.0)
sh(A("c3c", off=-0.3), "s3", "girlwhole@1.3", "girlwhole@1.38", fade=1.0)
sh(A("c3c", "She's", off=-0.1), "s3", "girl@2.2", "girl@2.32", fade=1.0)
sh(A("c3d"), "s3", "group@1.2", "group@1.28", fade=1.0)
sh(A("c3e"), "s3", "woman@1.7", "woman@1.8", fade=1.0)
sh(A("c3e", "But", off=-0.1), "s3", "chest@2.7", "chest@2.85", fade=1.0, dim=-0.1)
sh(A("c3e", "And", off=-0.7), "s3", "woman@2.7", "woman@2.8", fade=1.0)
sh(A("c3f"), "s3", "center@1.0", "center@1.05", fade=1.0)
sh(A("c3g"), "s3", "man@1.6", "man@1.66", fade=1.0)
sh(A("c3g", "They're", off=-0.1), "s3", "pills@2.3", "pills@2.4", fade=1.0, dim=-0.1)
sh(A("c3g", "He", off=-0.1), "s3", "smile@2.4", "smile@2.6", fade=1.0)
sh(A("c3h"), "s3", "girl@1.8", "girl@1.88", fade=1.0)
sh(A("c3h", "You", 2, off=-0.1), "s3", "girl@2.1", "girl@2.25", fade=1.0, gray=0.6)
# IV. The Ticket
sh(A("c4a"), "s4", "lawyer@1.8", "lawyer@1.88", fade=1.2)
sh(A("c4b"), "s4", "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c4b", "crown", off=-0.3), "s4", "crown@1.7", "crown@1.78", fade=1.0)
sh(A("c4c"), "s4", "ticket@1.7", "ticket@1.78", fade=1.0)
sh(A("c4c", "Down", off=-0.1), "s4", "horns@2.2", "horns@2.34", fade=1.0)
sh(A("c4d"), "s4", "countess@1.6", "countess@1.66", fade=1.0)
sh(A("c4d", "A", off=-0.3), "s4", "coral@2.8", "coral@2.95", fade=1.0)
sh(A("c4e"), "s4", "left@1.3", "left@1.36", fade=1.0)
sh(A("c4f"), "s5", "masks@2.0", "masks@2.1", fade=1.2, dim=-0.35)
sh(A("c4f", "And", off=-0.1), "s5", "whole@1.0", "whole@1.03", fade=1.0, dim=-0.3, **W)
sh(A("c4g", "There's", off=-0.5), "s5", "pair@1.7", "pair@1.82", fade=1.0, dim=-0.3)
sh(A("c4g", "And", off=0.0), "s5", "window@2.1", "window@2.2", fade=1.0, dim=-0.4)
sh(A("c4h"), "s5", "mirror@2.4", "mirror@2.65", fade=1.0, dim=-0.35)
sh(A("c4h", "And", off=-0.1), "s5", "neck@2.8", "neck@2.92", fade=1.0, dim=-0.35)
sh(A("c4i", "The", off=-0.1), "tyburn", "center@1.0", "center@1.06", fade=1.0, dim=0.3)
# V. The Last Bill
sh(A("c5a"), "s6", "table@1.3", "table@1.4", fade=1.2)
sh(A("c5a", "dog", off=-0.3), "s6", "dog@2.3", "dog@2.4", fade=1.0, dim=-0.1)
sh(A("c5b"), "s6", "paper@2.2", "paper@2.4", fade=1.0, dim=-0.1)
sh(A("c5b", "bottle", off=-0.3), "s6", "bottle@2.7", "bottle@2.85", fade=1.0, dim=-0.15)
sh(A("c5c"), "s6", "father@1.5", "father@1.56", fade=1.0)
sh(A("c5c", "Look", off=-0.2), "s6", "ring@2.6", "ring@2.75", fade=1.0)
sh(A("c5d"), "s6", "father@1.7", "father@1.8", fade=1.0)
sh(A("c5d", "So", off=-0.1), "s6", "left@1.9", "left@2.0", fade=1.0)
sh(A("c5e"), "s5", "husband@1.6", "husband@1.66", fade=1.0, gray=0.7, dim=-0.3)
sh(A("c5e", "She", off=-0.2), "s6", "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c5f"), "s6", "cheek@2.85", "cheek@3.0", hit="big")
sh(A("c5g", "Now", off=-0.1), "s6", "legs@2.4", "legs@2.5", fade=1.0, dim=-0.15)
sh(A("c5g", "This", off=-0.9), "s6", "kiss@1.9", "kiss@1.98", fade=1.0)
sh(A("c5h", off=-0.9), "s1", "table@1.5", "table@1.56", fade=1.0, gray=0.5)
sh(A("c5h", "It", off=0.2), "s6", "nurse@1.5", "nurse@1.56", fade=1.0)
sh(A("c5h", "family", off=-1.0), "s1", "tree@1.8", "tree@1.88", fade=1.0, dim=-0.1)
sh(A("c5i", off=-0.6), "pug", "face@1.2", "face@1.26", fade=1.0)
sh(A("c5i", "In", off=-0.1), "hospital", "center@1.0", "center@1.05", fade=1.0, dim=0.2)
sh(A("c5i", "He", off=-0.1), "foundlings", "center@1.0", "center@1.05", fade=1.0, dim=0.2)
sh(A("c5i", "But", off=-0.1), "hospital", "center@1.4", "center@1.48", fade=1.0, dim=0.3, gray=1)
sh(A("c5j"), "s6", "cheek@2.0", "cheek@2.12", fade=1.0)
sh(A("c5k"), "s6", "left@1.2", "left@1.28", fade=1.0)
sh(A("c5l", off=-1.0), "s1", "earltree@1.2", "earltree@1.3", fade=1.2)
sh(A("c5l", "boy", off=-0.8), "s1", "groom@1.9", "groom@2.0", fade=1.0)
sh(A("c5m"), "s1", "table@1.2", "table@1.26", fade=1.0)
sh(A("c5m", "Somebody", 2, off=-0.1), "s1", "neck@2.1", "neck@2.22", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5m", end=True, off=0.6), "s1", "whole@1.0", "whole@1.04", fade=1.6, **W)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold4", "c1a", "I", "The Sale"), ("c1h", "c2a", "II", "The Morning After"), ("c2g", "c3a", "III", "The Girl"),
      ("c3h", "c4a", "IV", "The Ticket"), ("c4i", "c5a", "V", "The Last Bill")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.3), kicker="WILLIAM HOGARTH · ABOUT 1743", text="Marriage A-la-Mode")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("lower", A("c2b", "They", off=0.3), A("c2b", "About", off=-0.4), text="Jane Hogarth", sub="PORTRAIT BY HER HUSBAND")
ov("label", A("c2b", "About", off=1.2), A("c2c", off=-0.2), text="SCENE 2 OF 6")
ov("label", A("c3b", off=0.4), A("c3b", "and", off=-0.3), text="SCENE 3 OF 6")
ov("label", A("c4b", off=0.6), A("c4b", "crown", off=-0.6), text="SCENE 4 OF 6")
ov("label", A("c4f", "And", off=0.6), A("c4g", off=-0.2), text="SCENE 5 OF 6")
ov("label", A("c5a", "and", off=0.4), A("c5a", "dog", off=-0.6), text="SCENE 6 OF 6")
ov("label", A("c5i", "In", off=0.6), A("c5i", "He", off=-0.4), text="THE FOUNDLING HOSPITAL")
ov("credit", A("c5i", "In", off=0.6), A("c5i", "He", off=-0.4), text="Photo: Wellcome Collection, CC BY 4.0")
ov("quote", A("c5k", "The", off=-0.1), A("c5k", end=True, off=0.9), text="…her child, the melancholy production of an unfortunate marriage.", sub="FROM THE FIRST OWNER'S PAPERS")
ov("end", A("c5m", end=True, off=5.9), A("c5m", end=True, off=25.9), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
LIB = {p["id"]: p for p in json.load(open(os.path.join(HERE, "..", "..", "pipeline", "music_library.json")))["pieces"]}
def T(k, frm, to, **kw):
    c = LIB[k]["commons"]
    return {"file": f"src/music/{k}.{c.rsplit('.', 1)[1]}", "commons": c, "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
            "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.0), "fade_out": kw.pop("fade_out", 3.0), "credit": LIB[k]["credit"]}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "tracks": [   # Zadok's strings creep in alone, silence before "So who pays", and the choir (96.4 s) bursts in under the title
  T("zadok", 0, A("cold4", end=True), start=66.0, fade_in=0.05, fade_out=0.6, gain_db=9),
  T("zadok", A("cold4", end=True, off=0.05), A("c1a", off=2.0), start=96.3, fade_in=0.05, gain_db=-2),
  T("winter2", A("cold4", end=True, off=3.0), A("c2a", off=1.5), start=0.9, gain_db=10),
  T("morning", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), gain_db=3),
  T("gymno1", A("c2g", end=True, off=-0.5), A("c4a", off=1.5)),
  T("anitra", A("c3h", end=True, off=-0.5), A("c4f", off=1.0), start=5.1, gain_db=11),
  T("summer3", A("c4e", end=True, off=-0.6), A("c5a", off=1.5), start=1.0, gain_db=-2),
  T("nocturne20", A("c4i", end=True, off=-0.5), A("c5f", off=-1.0), start=0.95, fade_out=0.8),
  T("air", A("c5f", end=True, off=0.05), None, start=3.95, gain_db=0, fade_in=0.05, fade_out=8.0),
 ],
 "drops": [[A("cold4", "So", off=-0.8), A("cold4", end=True)], [A("c3c", off=-0.8), A("c3c")], [A("c5f", off=-1.0), A("c5f")]],
})
