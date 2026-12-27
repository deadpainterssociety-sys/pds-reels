# Visual plan for the long video of 4 Jan 2027: Henry Fuseli's The Nightmare (Detroit Institute of Arts).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Points found by looking (grid.py).
P = lambda **kw: kw
F = lambda k, c, pts, **kw: IM.update({k: P(file=f"src/{k}.jpg", commons="File:" + c, points={"center": [0.5, 0.5], **pts}, **kw)})
F("nightmare", "Johann Heinrich Füssli - The Nightmare 55.5.A-d1-2019-04-15.jpg",
  {"demonface": [0.665, 0.15], "demon": [0.68, 0.27], "both": [0.75, 0.36], "face": [0.85, 0.65], "head": [0.84, 0.6], "hand": [0.82, 0.88], "arm": [0.83, 0.78],
   "horse": [0.29, 0.24], "horseeyes": [0.27, 0.225], "table": [0.13, 0.64], "bed": [0.5, 0.66], "dark": [0.42, 0.2], "scene": [0.58, 0.36], "feet": [0.2, 0.55]}, depth=True, long=3840, crop=[0.009, 0.011, 0.009, 0.011])
F("lady", "Johann Heinrich Füssli - Portrait of a Lady - Detroit Institute of Arts 55.5.B.jpg",
  {"face": [0.51, 0.25], "bust": [0.5, 0.31], "curtain": [0.32, 0.22], "hand": [0.63, 0.32]})
F("version2", "The Nightmare (1790-1791) - Johann Heinrich Füssli.jpg", {"demon": [0.32, 0.37], "grin": [0.27, 0.37], "center": [0.5, 0.45]})
F("selfp", "Fuseli - Self-portrait, E.1028-1918.jpg", {"face": [0.46, 0.64], "eyes": [0.45, 0.55]}, crop=[0.05, 0.03, 0.05, 0.03])
F("northcote", "Henry Fuseli by James Northcote.jpg", {"face": [0.47, 0.31], "eyes": [0.52, 0.28]})
F("friends", "WP Lavater - Hess - Füssli - Spalding.jpg", {"table": [0.55, 0.42], "right": [0.74, 0.43], "center": [0.5, 0.42]}, long=3840)
F("lavater", "Portret van Johann Kaspar Lavater, RP-P-1908-3214.jpg", {"face": [0.55, 0.4]})
F("window", "Henry Fuseli, A Woman Sitting by the Window, 1802, NGA 33898.jpg", {"head": [0.5, 0.33], "center": [0.5, 0.45]})
F("silence", "Johann Heinrich Füssli 008.jpg", {"center": [0.5, 0.52], "head": [0.5, 0.42]})
F("ra", "Tentoonstelling in de Royal Academy in Londen in 1787, RP-P-OB-63.289.jpg", {"crowd": [0.52, 0.6], "wall": [0.5, 0.53], "left": [0.42, 0.6]}, long=3840)
F("walpole", "Horace Walpole.jpg", {"face": [0.52, 0.27], "center": [0.5, 0.35]})
F("sat1799", "The night mare. (BM 1868,0808.12511).jpg", {"rider": [0.42, 0.35], "center": [0.5, 0.48]})
F("satcruik", "The Night Mare Cruikshank.jpg", {"mayor": [0.65, 0.35], "center": [0.52, 0.48], "title": [0.5, 0.7]})
F("drawing", "Füssli - The Nightmare, 1781, 1885,0314.198.jpg", {"demon": [0.66, 0.28]}, crop=[0.04, 0.03, 0.04, 0.06])
F("darwinprint", "The Nightmare Wellcome L0034549.jpg", {"center": [0.48, 0.47]}, credit="Photo: Wellcome Collection, CC BY 4.0")
F("wollstonecraft", "Mary Wollstonecraft by John Opie from the National Portrait Gallery.jpg", {"face": [0.45, 0.29], "center": [0.48, 0.38]})
F("vindication", "A Vindication of the Rights of Woman title page.jpg", {"title": [0.5, 0.26]})
F("shelley", "Portrait of Mary Wollstonecraft Shelley (Bodleian).jpg", {"face": [0.46, 0.28], "center": [0.48, 0.35]})
F("frontis", "Frontispiece to Frankenstein 1831.jpg", {"victor": [0.72, 0.28], "center": [0.5, 0.4]})
F("frank1818", "Frankenstein 1818 edition title page.jpg", {"title": [0.5, 0.22]})
F("freud", "Sigmund Freud, by Max Halberstadt.jpg", {"face": [0.5, 0.3], "center": [0.5, 0.42]})
F("dia", "Detroit Institute of Arts, Detroit, Mich (65797).jpg", {"center": [0.5, 0.5]})
F("wife", "Füssli - Portrait of the artist's wife, Schiff 1085.jpg", {"face": [0.55, 0.33]})
N = "nightmare"
W = dict(kind="image")
# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and on the portrait at the back (c5c)
sh(A("cold1"), N, "demonface@2.2", "demonface@2.32")
sh(A("cold2"), N, "whole@1.0", "whole@1.03", hit="big", **W)
sh(A("cold2", "And", off=-0.1), N, "demonface@1.7", "demonface@1.8", fade=0.8)
sh(A("cold3"), N, "demon@1.3", "demon@1.38", fade=1.0)
sh(A("cold4"), N, "face@2.0", "face@2.1", fade=1.0)
sh(A("cold4", "The", off=0.1), N, "whole@1.0", "whole@1.03", fade=1.0, **W)
# I. On Her Chest: hand, head, table, horse, the word, the thing, sleep paralysis, the face, the idea
sh(A("c1a"), N, "hand@2.0", "hand@2.1", fade=1.2)
sh(A("c1a", "Now", off=-0.1), N, "head@2.0", "head@2.12", fade=1.0)
sh(A("c1b"), N, "table@2.2", "table@2.32", fade=1.0, dim=-0.25)
sh(A("c1b", "This", off=-0.1), N, "bed@1.05", "bed@1.1", fade=1.0)
sh(A("c1c"), N, "dark@1.4", "dark@1.46", fade=1.0)
sh(A("c1c", "Its", 2, off=-0.6), N, "horseeyes@2.6", "horseeyes@2.7", fade=1.0, dim=-0.2)
sh(A("c1d"), N, "horse@1.6", "horse@1.68", fade=1.0, dim=-0.1)
sh(A("c1d", "But", off=-0.1), "version2", "center@1.0", "center@1.04", fade=1.0, gray=0.8, dim=0.15)
sh(A("c1d", "It", off=-0.1), "drawing", "demon@1.7", "demon@1.8", fade=1.0, dim=-0.2)
sh(A("c1e"), N, "demon@1.5", "demon@1.6", fade=1.0)
sh(A("c1f"), "silence", "center@1.0", "center@1.05", fade=1.2, dim=-0.25)
sh(A("c1f", "Doctors", off=-0.1), N, "both@1.3", "both@1.38", fade=1.0)
sh(A("c1g"), N, "face@2.3", "face@2.42", fade=1.0)
sh(A("c1g", "And", off=-0.1), N, "head@1.5", "head@1.56", fade=1.0)
sh(A("c1h"), N, "whole@1.0", "whole@1.03", fade=1.0, **W)
# II. The Letter
sh(A("c2a"), "northcote", "face@1.0", "face@1.08", fade=1.2)
sh(A("c2b", "until", off=-0.1), "friends", "center@1.05", "center@1.12", fade=1.0, dim=0.2)
sh(A("c2b", "People", off=-0.1), "selfp", "eyes@1.12", "eyes@1.18", fade=1.0, dim=0.3)
sh(A("c2c"), "window", "center@1.05", "center@1.1", fade=1.0, dim=0.38)
sh(A("c2c", "She", off=-0.1), "window", "head@1.5", "head@1.58", fade=1.0, dim=0.25)
sh(A("c2c", "He", 3, off=-0.1), "northcote", "face@1.2", "face@1.28", fade=1.0, gray=0.7)
sh(A("c2e"), "northcote", "eyes@2.1", "eyes@2.22", fade=1.0, gray=0.4)
sh(A("c2f"), N, "face@1.8", "face@1.88", fade=1.0, gray=0.5)
sh(A("c2f", "Anyone", off=-0.3), N, "scene@1.0", "scene@1.05", fade=1.0, gray=0.5)
sh(A("c2g"), "selfp", "eyes@1.4", "eyes@1.5", fade=1.0, dim=0.3)
sh(A("c2h"), "silence", "head@1.3", "head@1.36", fade=1.0, dim=-0.2)
sh(A("c2h", "And", off=-0.1), "lavater", "face@1.25", "face@1.32", fade=1.0, dim=0.2)
sh(A("c2i", "And", off=-0.1), N, "bed@1.0", "bed@1.04", fade=1.0)
sh(A("c2i", "with", off=-0.1), N, "demon@1.5", "demon@1.6", fade=1.0)
# III. Twenty Guineas
sh(A("c3a"), "ra", "wall@1.42", "wall@1.48", fade=1.2, dim=0.15)
sh(A("c3b"), "ra", "left@2.0", "left@2.08", fade=1.0, dim=0.15)
sh(A("c3b", "This", off=-0.1), N, "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c3c"), "ra", "crowd@2.0", "crowd@2.1", fade=1.0, dim=0.15)
sh(A("c3c", "Horace", off=-0.1), "walpole", "face@1.0", "face@1.06", fade=1.0)
sh(A("c3c", "Shocking", off=-0.6), N, "demonface@2.4", "demonface@2.5", fade=0.8)
sh(A("c3d", "The", off=-0.1), "darwinprint", "center@1.05", "center@1.12", fade=1.0, dim=0.2)
sh(A("c3d", "Soon", off=-0.1), "sat1799", "center@1.1", "center@1.16", fade=1.0, dim=0.38)
sh(A("c3e"), "satcruik", "center@1.1", "center@1.16", fade=1.0, dim=0.2)
sh(A("c3e", "Fuseli", off=-0.1), "version2", "grin@1.5", "grin@1.6", fade=1.0)
sh(A("c3f"), N, "demonface@1.6", "demonface@1.7", fade=1.0)
sh(A("c3f", "The", 3, off=-0.1), N, "face@1.9", "face@2.0", fade=1.0)
# IV. The Wedding Night
sh(A("c4a"), "wollstonecraft", "face@1.0", "face@1.07", fade=1.2)
sh(A("c4b", "famous", off=-0.1), "vindication", "title@1.0", "title@1.05", fade=1.0, dim=0.25)
sh(A("c4b", "that", off=-0.1), "wollstonecraft", "face@1.7", "face@1.8", fade=1.0)
sh(A("c4b", "His", 2, off=-0.1), "wife", "face@1.0", "face@1.05", fade=1.0, dim=0.2)
sh(A("c4c"), "wollstonecraft", "center@1.0", "center@1.05", fade=1.0, gray=1)
sh(A("c4c", "They", off=-0.1), "shelley", "face@1.0", "face@1.06", fade=1.0)
sh(A("c4c", "And", off=-0.1), "frank1818", "title@1.0", "title@1.05", fade=1.0, dim=0.25)
sh(A("c4d"), "frontis", "center@1.0", "center@1.05", fade=1.0, dim=0.34)
sh(A("c4d", "and", off=-0.2), N, "both@1.05", "both@1.12", fade=1.0, gray=0.6)
sh(A("c4e", "But", off=-0.3), "shelley", "face@1.6", "face@1.68", fade=1.0)
sh(A("c4e", "the", off=-0.1), "frontis", "victor@1.5", "victor@1.6", fade=1.0)
sh(A("c4f"), N, "demonface@1.4", "demonface@1.5", fade=1.0, gray=0.5)
sh(A("c4f", "The", off=-0.1), "freud", "face@1.2", "face@1.27", fade=1.0)
sh(A("c4f", "He", off=-0.1), "freud", "face@1.9", "face@2.0", fade=1.0)
# V. The Other Side
sh(A("c5a"), "dia", "center@1.0", "center@1.06", fade=1.2)
sh(A("c5a", "His", off=-0.1), N, "whole@1.0", "whole@1.03", fade=1.0, **W)
sh(A("c5b"), N, "dark@1.0", "dark@1.05", fade=1.0, dim=0.2)
sh(A("c5b", "An", off=-0.1), N, "dark@1.7", "dark@1.78", fade=1.0, dim=0.45)
sh(A("c5c"), "lady", "whole@1.0", "whole@1.03", hit="big", **W)
sh(A("c5d"), "lady", "face@1.7", "face@1.76", fade=0.8)
sh(A("c5d", "The", off=-0.3), "lady", "curtain@1.3", "curtain@1.36", fade=1.0)
sh(A("c5d", "One", off=-0.1), "lady", "hand@1.6", "hand@1.68", fade=1.0)
sh(A("c5d", "And", off=-0.1), "lady", "face@2.0", "face@2.1", fade=1.0)
sh(A("c5e"), "lady", "bust@1.0", "bust@1.06", fade=1.0)
sh(A("c5e", "He", 2, off=-0.4), "lady", "face@1.5", "face@1.58", fade=1.0)
sh(A("c5f", "turn", off=-0.1), N, "whole@1.0", "whole@1.03", fade=1.2, **W)
sh(A("c5g"), N, "face@1.9", "face@1.98", fade=1.0)
sh(A("c5g", "And", off=-0.1), N, "demonface@1.7", "demonface@1.82", fade=1.0)
sh(A("c5g2"), "selfp", "face@1.08", "face@1.14", fade=1.0, dim=0.25)
sh(A("c5h"), N, "face@1.7", "face@1.76", fade=1.0)
sh(A("c5h", "He", off=-0.1), N, "both@1.2", "both@1.27", fade=1.0)
sh(A("c5i"), N, "scene@1.0", "scene@1.05", fade=1.0)
sh(A("c5i", "The", 2, off=-0.1), "lady", "whole@1.0", "whole@1.03", fade=1.0, dim=0.35, **W)
sh(A("c5j"), N, "demonface@1.5", "demonface@1.6", fade=1.0)
sh(A("c5j", "And", off=-0.1), "lady", "face@1.8", "face@1.9", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5j", end=True, off=0.6), N, "whole@1.0", "whole@1.04", fade=1.6, **W)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold4", "c1a", "I", "On Her Chest"), ("c1h", "c2a", "II", "The Letter"), ("c2i", "c3a", "III", "Twenty Guineas"),
      ("c3f", "c4a", "IV", "The Wedding Night"), ("c4f", "c5a", "V", "The Other Side")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.3), kicker="HENRY FUSELI · 1781", text="The Nightmare")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("lower", A("c2b", off=0.2), A("c2b", "until", off=-0.3), text="Henry Fuseli", sub="1741–1825 · PORTRAIT BY NORTHCOTE")
ov("label", A("c2c", off=0.4), A("c2c", "She", off=-0.3), text="DRAWING BY FUSELI · 1802")
ov("quote", A("c2f", "Anyone", off=0.0), A("c2f", end=True, off=0.8), text="Anyone who touches her now commits adultery and incest! She is mine, and I am hers.", sub="FUSELI TO LAVATER · 16 JUNE 1779")
ov("credit", A("c3d", "The", off=0.2), A("c3d", "Soon", off=-0.3), text="Photo: Wellcome Collection, CC BY 4.0")
ov("label", A("c3d", "Soon", off=0.4), A("c3e", off=-0.2), text="CARICATURE · 1799")
ov("label", A("c3e", "Fuseli", off=0.4), A("c3e", end=True, off=0.6), text="SECOND VERSION · 1790–91")
ov("lower", A("c4b", off=0.1), A("c4b", "famous", off=-0.2), text="Mary Wollstonecraft", sub="1759–1797 · PORTRAIT BY OPIE")
ov("lower", A("c4c", "Fuseli", off=0.0), A("c4c", "And", off=-0.3), text="Mary Shelley", sub="1797–1851 · PORTRAIT BY ROTHWELL")
ov("label", A("c4d", off=0.4), A("c4d", "and", off=-0.5), text="FRANKENSTEIN · 1831 EDITION")
ov("lower", A("c4f", "The", off=0.4), A("c4f", "Freud", 2, off=0.6), text="Sigmund Freud", sub="1856–1939 · PHOTOGRAPH, 1921")
ov("label", A("c5g2", off=0.4), A("c5g2", end=True, off=0.6), text="SELF-PORTRAIT · 1780s")
ov("end", A("c5j", end=True, off=5.9), A("c5j", end=True, off=25.9), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
LIB = {p["id"]: p for p in json.load(open(os.path.join(HERE, "..", "..", "pipeline", "music_library.json")))["pieces"]}
def T(k, frm, to, **kw):
    c = LIB[k]["commons"]
    return {"file": f"src/music/{k}.{c.rsplit('.', 1)[1]}", "commons": c, "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
            "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.0), "fade_out": kw.pop("fade_out", 3.0), "credit": LIB[k]["credit"]}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "tracks": [
  T("toccata565", 0, A("c1a", off=1.5), fade_in=0.05, gain_db=-5),
  T("summer1", A("cold4", end=True, off=2.8), A("c2a", off=1.5), gain_db=8),
  T("brahms3", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), start=0.33, gain_db=6),
  T("figaro", A("c2i", end=True, off=-0.5), A("c4a", off=1.5), gain_db=-3),
  T("thais", A("c3f", end=True, off=-0.5), A("c4d", off=1.0), start=0.28, gain_db=-1),
  T("coriolan", A("c4c", end=True, off=-0.6), A("c5a", off=1.5), gain_db=-3),
  T("clair_piano", A("c4f", end=True, off=-0.5), None, start=1.15, gain_db=4, fade_out=8.0),
 ],
 "drops": [[A("cold4", off=-0.8), A("cold4")], [A("c2f", off=-0.8), A("c2f")], [A("c5c", off=-1.0), A("c5c")]],
})
