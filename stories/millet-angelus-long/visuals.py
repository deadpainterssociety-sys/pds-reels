# Visual plan for the long video of 7 Dec 2026: Millet's Angelus (Musée d'Orsay). Executed by plan.py: A, sh, ov, IM, MUSIC,
# SFX are in scope. Guided looking is the spine (chapter I, the mantis and the basket in IV, the circle in V stay on the
# painting); calm cuts, soft sounds, bare-minimum text (Gigi, 28 Nov 2026), no date cards, no circles, no pin (29 Nov).
# Dalí's works and photos are in copyright: never shown, narrated over Millet's painting. Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "angelus": P(file="src/angelus.jpg", commons="File:Jean-François Millet - The Angelus - Google Art Project.jpg", depth=True, long=3840,
     points={"mface": [0.335, 0.235], "mhat": [0.36, 0.42], "man": [0.36, 0.40], "wface": [0.585, 0.29], "whands": [0.595, 0.37],
             "woman": [0.63, 0.45], "couple": [0.47, 0.40], "basket": [0.535, 0.83], "feet": [0.47, 0.82], "ground": [0.50, 0.80],
             "fork": [0.21, 0.72], "barrow": [0.88, 0.62], "steeple": [0.745, 0.30], "sky": [0.55, 0.15], "center": [0.5, 0.5],
             "upper": [0.5, 0.38], "lower": [0.5, 0.65]}),
 "nadar": P(file="src/nadar.jpg", commons="File:Millet - btv1b105356825.jpg", points={"face": [0.47, 0.25], "body": [0.47, 0.42]}),
 "gleaners": P(file="src/gleaners.jpg", commons="File:Jean-François Millet - Gleaners - Google Art Project.jpg", depth=True,
     points={"center": [0.5, 0.5], "women": [0.55, 0.55]}),
 "sower": P(file="src/sower.jpg", commons="File:Jean-François Millet - The Sower - Google Art Project.jpg", depth=True, points={"face": [0.48, 0.14], "center": [0.5, 0.4]}),
 "hoe": P(file="src/hoe.jpg", commons="File:Millet, Jean-François - Man with a Hoe - Google Art Project.jpg", depth=True, points={"face": [0.45, 0.16], "center": [0.45, 0.45]}),
 "potato": P(file="src/potato.jpg", commons="File:Jean-François Millet - Potato Planters - Google Art Project.jpg", depth=True, points={"center": [0.5, 0.5]}),
 "waltner": P(file="src/waltner.jpg", commons="File:Angelus MET DP827872.jpg", points={"center": [0.5, 0.48], "couple": [0.45, 0.38]}),
 "print1867": P(file="src/print1867.jpg", commons="File:Angelus, RP-P-1902-A-22813.jpg", points={"print": [0.5, 0.42]}),
 "funeral": P(file="src/funeral.jpg", commons="File:(Obsèques d'Alfred) Chauchard, 10 juin 1909 (convoi mortuaire) - btv1b53109997v.jpg",
     points={"hearse": [0.40, 0.55], "center": [0.5, 0.55]}),
 "barbizon": P(file="src/barbizon.jpg", commons="File:Barbizon, le crépuscule, près de la porte aux Vaches, PPP337.jpg", points={"horizon": [0.5, 0.6]}),
 "louvre32": P(file="src/louvre32.jpg", commons="File:Pigeons au Louvre - btv1b53261968f.jpg", points={"center": [0.5, 0.45], "facade": [0.5, 0.3]}),
 "gruchy": P(file="src/gruchy.jpg", commons="File:Jean-François Millet - Millet's Family Home at Gruchy - 93.1461 - Museum of Fine Arts.jpg", points={"center": [0.5, 0.5]}),
 "greville": P(file="src/greville.jpg", commons="File:Jean-François Millet, L'Eglise de Gréville.jpg", points={"church": [0.55, 0.45]}),
 "mantis": P(file="src/mantis.jpg", commons="File:Jardine Naturalist's library Entomology Plate 8.jpg", points={"mantis": [0.48, 0.55], "head": [0.38, 0.45]}),
 "figueres": P(file="src/figueres.jpg", commons="File:Entrada al passeig de Figueres.jpeg", points={"center": [0.5, 0.5]}),
 "expo": P(file="src/expo.jpg", commons="File:Exposition Universal, 1889, Paris, France 3.jpg", points={"center": [0.5, 0.5]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, 1.0 s crossfades; hard cuts with a hit only on the reveal and the payoff
# cold open: her bowed face first (colour, close), the reveal on "Look", the horizon, the fortune and the knife, the question
sh(A("cold1"), "angelus", "wface@2.6", "wface@2.45")
sh(A("cold2"), "angelus", "full@1.0", "full@1.04", hit="big", dolly=[0, 0.03])
sh(A("cold2", "The", off=-0.1), "angelus", "steeple@1.6", "steeple@1.7", fade=0.8)
sh(A("cold3"), "expo", "center@1.0", "center@1.06", gray=0.7, fade=0.8)
sh(A("cold3", "and", off=-0.1), "angelus", "basket@2.0", "basket@2.12", gray=1, dim=-0.4, fade=0.8)
sh(A("cold4"), "angelus", "couple@1.3", "couple@1.38", fade=0.8)
# I. The Evening Bell: the idea, then the looking, from the light to the basket
sh(A("c1a"), "angelus", "upper@1.05", "upper@1.12", fade=1.2)
sh(A("c1b"), "angelus", "couple@1.4", "couple@1.5", fade=1.0)
sh(A("c1b", "It", 2, off=-0.1), "angelus", "wface@2.2", "wface@2.35", fade=1.0)
sh(A("c1c", "When", off=-0.1), "greville", "church@1.0", "church@1.08", gray=0.5, fade=1.0)
sh(A("c1c", "and", off=-0.1), "angelus", "ground@1.5", "ground@1.6", dim=-0.4, fade=1.0)
sh(A("c1e"), "angelus", "sky@1.4", "sky@1.5", fade=1.2)
sh(A("c1e", "Far", off=-0.1), "angelus", "steeple@2.2", "steeple@2.45", fade=1.0)
sh(A("c1f"), "angelus", "man@1.6", "man@1.72", fade=1.0)
sh(A("c1f", "The", 2, off=-0.1), "angelus", "woman@1.6", "woman@1.72", fade=1.0)
sh(A("c1f", "They", off=-0.1), "angelus", "couple@1.3", "couple@1.38", fade=1.0)
sh(A("c1g"), "angelus", "wface@2.5", "wface@2.7", dim=-0.15, fade=1.0)
sh(A("c1h"), "angelus", "fork@2.0", "fork@2.15", dim=-0.4, fade=1.0)
sh(A("c1h", "And", off=-0.1), "angelus", "basket@2.2", "basket@2.4", dim=-0.4, fade=1.0)
sh(A("c1h", "They", off=-0.1), "angelus", "feet@1.6", "feet@1.7", dim=-0.4, fade=1.0)
sh(A("c1i"), "waltner", "center@1.0", "center@1.06", gray=0.3, dim=0.25, fade=1.0)
sh(A("c1i", "On", off=-0.1), "print1867", "print@2.2", "print@2.32", dim=0.2, fade=1.0)
sh(A("c1i", "A", 2, off=-0.1), "angelus", "full@1.0", "full@1.05", fade=1.0)
# II. Nobody Wanted It: the painter, briefly, and the owner who couldn't stand the bell
sh(A("c2a"), "nadar", "body@0.62", "body@0.64", frame=True, dim=0.3, fade=1.2)
sh(A("c2a", "a", off=-0.1), "gruchy", "center@0.8", "center@0.83", frame=True, fade=1.0)
sh(A("c2b"), "barbizon", "horizon@1.0", "horizon@1.07", dim=0.3, fade=1.0)
sh(A("c2b", "and", off=-0.1), "gleaners", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2c"), "hoe", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2c", "says", off=-0.1), "nadar", "face@1.3", "face@1.4", gray=0.5, fade=1.0)
sh(A("c2d"), "angelus", "center@1.0", "center@1.06", gray=0.6, fade=1.0)
sh(A("c2e"), "angelus", "whole@0.9", "whole@0.93", kind="image", frame=True, fade=1.0)
sh(A("c2e", "It", 3, off=-0.1), "angelus", "basket@1.8", "basket@1.9", gray=0.4, dim=-0.4, fade=1.0)
sh(A("c2f"), "angelus", "upper@1.2", "upper@1.28", fade=1.0)
sh(A("c2f", "everyone", off=-0.1), "angelus", "steeple@1.8", "steeple@1.95", fade=1.0)
sh(A("c2g"), "angelus", "steeple@2.3", "steeple@2.5", fade=1.0)
sh(A("c2h"), "nadar", "face@1.4", "face@1.5", gray=1, fade=1.2)
# III. The Price of Prayer: the auction, America, the businessman, the Louvre
sh(A("c3a"), "expo", "center@1.0", "center@1.07", gray=0.6, fade=1.2)
sh(A("c3a", "When", off=-0.1), "angelus", "full@1.0", "full@1.05", fade=1.0)
sh(A("c3b"), "angelus", "couple@1.25", "couple@1.33", fade=1.0)
sh(A("c3b", "The", 3, off=-0.1), "angelus", "mhat@1.9", "mhat@2.05", fade=1.0)
sh(A("c3c"), "angelus", "center@1.0", "center@1.05", fade=1.0)
sh(A("c3c", "The", 2, off=-0.1), "angelus", "upper@1.2", "upper@1.27", fade=1.0)
sh(A("c3d"), "angelus", "wface@1.9", "wface@2.02", fade=1.0)
sh(A("c3d", "A", off=-0.1), "angelus", "barrow@1.6", "barrow@1.7", dim=-0.1, fade=1.0)
sh(A("c3e", "The", 2, off=-0.1), "angelus", "sky@1.3", "sky@1.4", gray=0.4, fade=1.0)
sh(A("c3f"), "angelus", "couple@1.2", "couple@1.28", fade=1.0)
sh(A("c3f", "His", off=-0.1), "funeral", "center@1.0", "hearse@1.08", fade=1.0)
sh(A("c3g"), "angelus", "full@1.0", "full@1.05", fade=1.2)
# IV. Dalí's Nightmare: the school copy, the vision, the knife, the mantis, the basket
sh(A("c4a"), "figueres", "center@1.0", "center@1.06", gray=1, fade=1.2)
sh(A("c4a", "A", 4, off=-0.1), "waltner", "center@1.0", "couple@1.12", gray=0.6, dim=0.2, fade=1.0)
sh(A("c4b"), "angelus", "couple@1.3", "couple@1.38", gray=0.3, fade=1.0)
sh(A("c4b", "and", off=-0.1), "angelus", "couple@1.4", "couple@1.48", gray=0.6, dim=0.2, fade=1.0)
sh(A("c4c"), "angelus", "mface@1.9", "mface@2.05", dim=0.1, fade=1.0)
sh(A("c4d"), "louvre32", "facade@1.0", "facade@1.07", gray=1, fade=1.0)
sh(A("c4e"), "angelus", "couple@1.3", "couple@1.38", fade=1.0)
sh(A("c4f"), "angelus", "woman@1.6", "woman@1.72", fade=1.0)
sh(A("c4f", "Dalí", off=-0.1), "mantis", "mantis@1.0", "mantis@1.08", dim=0.2, fade=1.0)
sh(A("c4g"), "angelus", "man@1.6", "man@1.72", fade=1.0)
sh(A("c4g", "The", 2, off=-0.1), "angelus", "mhat@2.2", "mhat@2.35", fade=1.0)
sh(A("c4i"), "angelus", "lower@1.1", "lower@1.18", fade=1.0)
sh(A("c4i", "Look", off=-0.1), "angelus", "ground@1.7", "ground@1.85", dim=-0.4, fade=1.0)
sh(A("c4i", "Dalí", off=-0.1), "angelus", "basket@2.3", "basket@2.5", dim=-0.4, fade=1.0)
sh(A("c4i", "A", off=-0.1), "angelus", "basket@2.6", "basket@2.8", gray=0.3, dim=-0.4, fade=1.0)
sh(A("c4j"), "angelus", "feet@1.7", "feet@1.8", dim=-0.4, fade=1.0)
# V. Under the Paint: the X-ray (the painting in grey, like a radiograph), the doubt, the answer, the circle
sh(A("c5a"), "angelus", "center@1.0", "center@1.06", gray=1, dim=0.2, fade=1.2)
sh(A("c5b"), "angelus", "basket@2.2", "basket@2.4", gray=1, dim=-0.4, fade=1.0)
sh(A("c5c"), "angelus", "feet@1.6", "feet@1.7", gray=0.6, dim=-0.4, fade=1.0)
sh(A("c5d"), "angelus", "full@1.0", "full@1.05", fade=1.0)
sh(A("c5d", "The", off=-0.1), "angelus", "lower@1.2", "lower@1.28", fade=1.0)
sh(A("c5d", "And", off=-0.1), "angelus", "wface@1.8", "wface@1.92", gray=0.3, fade=1.0)
sh(A("c5e"), "angelus", "couple@1.3", "couple@1.4", fade=1.0)
sh(A("c5e", "But", off=-0.1), "angelus", "sky@1.4", "sky@1.5", fade=1.0)
sh(A("c5f"), "angelus", "ground@1.4", "ground@1.5", dim=-0.4, fade=1.0)
sh(A("c5f", "Millet", off=-0.1), "angelus", "whands@2.2", "whands@2.35", fade=1.0)
sh(A("c5f", "Dalí", off=-0.1), "angelus", "basket@1.8", "basket@1.92", dim=-0.4, fade=1.0)
sh(A("c5f", "They", off=-0.1), "angelus", "full@1.0", "full@1.04", hit="big")
sh(A("c5g"), "angelus", "couple@1.3", "couple@1.4", fade=1.0)
sh(A("c5g", "And", off=-0.1), "angelus", "basket@2.0", "basket@2.12", dim=-0.4, fade=1.0)
sh(A("c5g", "Every", off=-0.1), "angelus", "steeple@1.7", "steeple@1.6", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5g", end=True, off=0.3), "angelus", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold4", "c1a", "I", "The Evening Bell"), ("c1i", "c2a", "II", "Nobody Wanted It"), ("c2h", "c3a", "III", "The Price of Prayer"),
      ("c3g", "c4a", "IV", "Dalí's Nightmare"), ("c4j", "c5a", "V", "Under the Paint")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.4), kicker="JEAN-FRANÇOIS MILLET · 1857–1859", text="The Angelus")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("quote", A("c1c", "to", off=-0.3), A("c1c", end=True, off=1.2), text="To recite the Angelus in honour of those poor dead souls.",
   sub="JEAN-FRANÇOIS MILLET · LETTER, 1865")
ov("label", A("c1c", "When", off=0.3), A("c1c", "and", off=-0.3), text="GRÉVILLE · PAINTED BY MILLET")
ov("label", A("c1i", off=0.3), A("c1i", "On", off=-0.3), text="ETCHING BY WALTNER · 1881")
ov("label", A("c1i", "On", off=0.3), A("c1i", "A", 2, off=-0.3), text="PRINT · 1867")
ov("lower", A("c2a", off=0.6), A("c2a", "a", off=-0.3), text="Jean-François Millet", sub="1814–1875 · PHOTOGRAPHED BY NADAR")
ov("label", A("c2a", "a", off=0.3), A("c2a", end=True, off=0.6), text="HIS FAMILY HOME · GRUCHY")
ov("label", A("c2c", off=0.3), A("c2c", "says", off=-0.3), text="MAN WITH A HOE · 1860–62")
ov("label", A("c3a", off=0.4), A("c3a", "When", off=-0.3), text="WORLD'S FAIR · PARIS 1889")
ov("label", A("c3f", "His", off=0.4), A("c3f", end=True, off=0.3), text="CHAUCHARD'S FUNERAL · 1909")
ov("label", A("c4a", off=0.4), A("c4a", "A", 4, off=-0.3), text="FIGUERES · 1900s")
ov("quote", A("c4b", "He", off=-0.2), A("c4b", end=True, off=0.9),
   text="This painting produced in me an obscure anguish, so poignant that the memory of those two motionless silhouettes pursued me for several years.",
   sub="SALVADOR DALÍ · THE SECRET LIFE, 1942")
ov("end", A("c5g", end=True, off=5.6), A("c5g", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; French prayer and piano, Satie for Dalí
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_ave.ogg": "File:Gounod's Ave Maria for Chorus.ogg",
      "m_gymno.flac": "File:Satie Gymnopedie No 1 performed by Michael Laucke.flac",
      "m_nocturne.flac": "File:Chopin - Nocturne No. 21 in C minor, B. 108 (Diana Hughes).flac",
      "m_gnoss.ogg": "File:Erik Satie - Gnossienne no 1.ogg",
      "m_prelude.ogg": "File:Ivan Ilić-Chopin Prelude Opus 28 n.4.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
AVE = "Gounod, Ave Maria (choir) · Jgmo30, CC0"
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (5 Dec 2026): Gounod's Ave Maria (Paris, 1853: the prayer the couple are saying) opens on her bowed face "
                 "and carries the looking; Satie's first Gymnopédie (written in 1888, the year before the sale) for the painter; "
                 "Chopin's C-minor nocturne for the auction and the fortune; Satie's first Gnossienne for Dalí's nightmare; "
                 "Chopin's E-minor prelude for the X-ray and the doubt; the Ave Maria returns for the circle and plays out "
                 "under the end screen. Loudness measured in 5-s windows: all steady (Ave −17…−22 dB, Gymnopédie −19…−22, "
                 "Nocturne −15…−24, Gnossienne −18 flat, Prelude −30…−35 with its swell at 55–70 s, hence +9 dB).",
 "tracks": [
  T("m_ave.ogg", 0, A("c2a", off=1.5), AVE, start=0.05, fade_in=0.1),
  T("m_gymno.flac", A("c1i", end=True, off=-0.5), A("c3a", off=1.5), "Satie, Gymnopédie No. 1 · Michael Laucke, public domain", start=0.1, gain_db=1),
  T("m_nocturne.flac", A("c2h", end=True, off=-0.5), A("c4a", off=1.5), "Chopin, Nocturne in C minor, B. 108 · Diana Hughes, public domain", start=0.65, gain_db=0),
  T("m_gnoss.ogg", A("c3g", end=True, off=-0.5), A("c5a", off=1.5), "Satie, Gnossienne No. 1 · Jmfayard, CC BY-SA 3.0", start=0.0, gain_db=0),
  T("m_prelude.ogg", A("c4j", end=True, off=-0.5), A("c5f", off=1.5), "Chopin, Prelude in E minor, Op. 28 No. 4 · Ivan Ilić, CC BY 3.0", start=0.55, gain_db=9),
  T("m_ave.ogg", A("c5e", end=True, off=-0.5), None, AVE, start=30.0, gain_db=0, fade_out=8.0),
 ],
 "drops": [[A("c1b", off=-0.9), A("c1b")], [A("c5b", off=-0.9), A("c5b")], [A("c5f", "They", off=-0.9), A("c5f", "They")]],
})
