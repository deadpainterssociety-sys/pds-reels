# Visual plan for the long video of 17 Dec 2026: Millais's Ophelia (Tate Britain). Executed by plan.py:
# A, sh, ov, IM, MUSIC, SFX are in scope. Guided looking is the spine (chapter I, the flowers in II, her face in III, the
# circle in V stay on the painting); calm cuts, soft sounds, bare-minimum text (Gigi, 28 Nov 2026), no date cards, no
# circles, no pin. Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "ophelia": P(file="src/ophelia.jpg", commons="File:John Everett Millais - Ophelia - Google Art Project.jpg", depth=True, long=3840, points={"face": [0.245, 0.60], "mouth": [0.27, 0.597], "rhand": [0.47, 0.575], "lhand": [0.345, 0.725], "hands": [0.40, 0.65], "neck": [0.31, 0.635], "chest": [0.35, 0.65], "dress": [0.70, 0.68], "fig": [0.45, 0.65], "willow": [0.38, 0.33], "roses": [0.64, 0.37], "bank": [0.14, 0.65], "water": [0.22, 0.55], "low": [0.5, 0.56], "center": [0.5, 0.5]}),
 "engraving": P(file="src/engraving.jpg", commons="File:Ophelia (Shakespeare, Hamlet, Act 4, Scene 7) MET DP319835.jpg", points={"fig": [0.44, 0.45], "center": [0.5, 0.45]}),
 "huntmillais": P(file="src/huntmillais.jpg", commons="File:Portrait of John Everett Millais by William Holman Hunt.jpg", points={"face": [0.55, 0.30], "center": [0.5, 0.45]}),
 "siddalself": P(file="src/siddalself.jpg", commons="File:Elizabeth Siddal - Self Portrait (1853-4).jpg", points={"face": [0.57, 0.42], "center": [0.5, 0.5]}),
 "beata": P(file="src/beata.jpg", commons="File:Dante Gabriel Rossetti - Beata Beatrix - Google Art Project.jpg", long=3840, points={"face": [0.45, 0.24], "bird": [0.66, 0.66], "hands": [0.62, 0.80], "center": [0.5, 0.45]}),
 "regina": P(file="src/regina.jpg", commons="File:Dante Gabriel Rossetti - Regina Cordium (1860).jpg", points={"face": [0.38, 0.32], "hair": [0.45, 0.30], "center": [0.5, 0.45]}),
 "ruskin": P(file="src/ruskin.jpg", commons="File:Millais Ruskin.jpg", points={"face": [0.62, 0.15], "fig": [0.60, 0.40], "center": [0.5, 0.5]}),
 "agnes": P(file="src/agnes.jpg", commons="File:Elizabeth Siddal - St Agnes' Eve.jpg", points={"fig": [0.50, 0.40], "center": [0.5, 0.45]}),
 "delacroix": P(file="src/delacroix.jpg", commons="File:Eugène Delacroix - La mort d'Ophélie, 1853 (Louvre).jpg", points={"fig": [0.58, 0.58], "center": [0.5, 0.5]}),
 "hogsmill": P(file="src/hogsmill.jpg", commons="File:Hogsmill River in Hogsmill LNR.JPG", credit="Photo: Dudley Miles, CC BY-SA 3.0", points={"water": [0.5, 0.62], "center": [0.5, 0.5]}),
 "highgate": P(file="src/highgate.jpg", commons="File:The Egyptian Avenue, Highgate West Cemetery - geograph.org.uk - 5870532.jpg", credit="Photo: Marathon, CC BY-SA 2.0", points={"avenue": [0.55, 0.50], "center": [0.5, 0.5]}),
 "grave": P(file="src/grave2.jpg", commons="File:Rossetti family grave in Highgate Cemetery.jpg", credit="Photo: Simon Edwards Esq, CC BY-SA 4.0", points={"stone": [0.79, 0.36], "center": [0.5, 0.5]}),
 "siddalyale": P(file="src/siddalyale.jpg", commons="File:Dante Gabriel Rossetti - Miss Elizabeth Siddal - B1975.4.681 - Yale Center for British Art.jpg", points={"face": [0.56, 0.12], "center": [0.5, 0.45]}),
 "bottle": P(file="src/bottle.jpg", commons="File:Empty bottle for opium tincture, London, England, 1880-1940 Wellcome L0058761.jpg", credit="Wellcome Collection, CC BY 4.0", points={"label": [0.5, 0.55], "center": [0.5, 0.5]}),
 "rossetti": P(file="src/rossetti.jpg", commons="File:Carrol, Lewis - Dante Gabriel Rossetti (1828-1882) (Zeno Fotografie).jpg", points={"face": [0.48, 0.30], "center": [0.5, 0.45]}),
 "siddalwindow": P(file="src/siddalwindow.jpg", commons="File:Dante Gabriel Rossetti - Portrait of Elizabeth Siddal, seated at a window.jpg", points={"face": [0.45, 0.14], "center": [0.5, 0.45]}),
 "millaisself": P(file="src/millaisself.jpg", commons="File:Millais - Self-Portrait.jpg", points={"face": [0.43, 0.22], "center": [0.5, 0.45]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and on the finished painting (c3h).
# The painting's top corners are arched (white in the file): wide shots use "low@1.12", which keeps them out of frame.
# cold open: her face first (colour, close), the reveal, the model, the grave, the question
sh(A("cold1"), "ophelia", "face@2.2", "face@2.3")
sh(A("cold2"), "ophelia", "low@1.12", "low@1.16", hit="big")
sh(A("cold2", "Her", 2, off=-0.1), "ophelia", "hands@1.6", "hands@1.7", fade=0.8)
sh(A("cold3"), "siddalself", "face@0.62", "face@0.64", frame=True, fade=0.8)
sh(A("cold3", "One", off=-0.1), "ophelia", "face@1.5", "face@1.58", gray=0.6, fade=0.8)
sh(A("cold4"), "highgate", "avenue@1.05", "avenue@1.1", gray=1, dim=0.2, fade=0.8)
sh(A("cold5"), "ophelia", "fig@1.2", "fig@1.26", fade=0.8)
# I. Look at Her Hands: the play, then the looking (dress, hands, mouth), the idea
sh(A("c1b"), "delacroix", "center@1.0", "center@1.05", fade=1.2)
sh(A("c1b", "She", 2, off=-0.1), "ophelia", "willow@1.8", "willow@1.88", fade=1.0)
sh(A("c1c"), "engraving", "fig@1.6", "fig@1.7", gray=1, dim=0.15, fade=1.0)
sh(A("c1c", "Then", off=-0.1), "ophelia", "water@1.3", "water@1.38", fade=1.0)
sh(A("c1d"), "ophelia", "low@1.12", "low@1.16", kind="image", fade=1.0)
sh(A("c1d", "Look", off=-0.1), "ophelia", "dress@1.5", "dress@1.6", fade=1.0)
sh(A("c1e"), "ophelia", "hands@1.7", "hands@1.82", fade=1.0)
sh(A("c1e", "A", off=-0.1), "ophelia", "rhand@2.4", "rhand@2.52", fade=1.0)
sh(A("c1f"), "ophelia", "mouth@2.8", "mouth@2.95", fade=1.0)
sh(A("c1g"), "ophelia", "chest@1.8", "chest@1.9", fade=1.0)
sh(A("c1g", "Another", off=-0.1), "ophelia", "face@2.4", "face@2.52", fade=1.0)
sh(A("c1h"), "ophelia", "low@1.12", "low@1.16", kind="image", fade=1.0)
sh(A("c1i"), "ophelia", "fig@1.4", "fig@1.5", fade=1.0)
sh(A("c1i", "And", off=-0.1), "ophelia", "face@1.7", "face@1.8", fade=1.0)
# II. The River: the painter, the Hogsmill, the letter, the flowers
sh(A("c2a"), "hogsmill", "water@1.0", "water@1.06", fade=1.2)
sh(A("c2b"), "huntmillais", "face@0.62", "face@0.64", frame=True, gray=0.3, fade=1.0)
sh(A("c2b", "painting", off=-0.1), "ophelia", "bank@1.3", "bank@1.36", fade=1.0)
sh(A("c2c"), "ophelia", "bank@1.4", "bank@1.5", fade=1.0)
sh(A("c2d"), "ophelia", "roses@1.8", "roses@1.88", fade=1.0)
sh(A("c2e"), "huntmillais", "face@1.2", "face@1.28", gray=0.3, fade=1.0)
sh(A("c2e", "and", off=-0.1), "ophelia", "water@1.5", "water@1.6", fade=1.0)
sh(A("c2f"), "ophelia", "low@1.12", "low@1.16", kind="image", fade=1.0)
sh(A("c2g"), "ophelia", "lhand@2.5", "lhand@2.62", fade=1.0)
sh(A("c2h"), "ophelia", "neck@2.8", "neck@2.95", fade=1.0)
sh(A("c2i"), "ophelia", "face@1.5", "face@1.58", fade=1.0)
# III. The Bath: Lizzie, the dress, the bath, the lamps, the bill, her face, the sale
sh(A("c3a"), "siddalself", "face@0.62", "face@0.64", frame=True, fade=1.2)
sh(A("c3a", "A", off=-0.1), "siddalwindow", "face@0.62", "face@0.64", frame=True, gray=0.4, fade=1.0)
sh(A("c3a", "Tall", off=-0.1), "regina", "face@1.1", "face@1.18", fade=1.0)
sh(A("c3b"), "ophelia", "chest@2.4", "chest@2.52", fade=1.0)
sh(A("c3c"), "engraving", "fig@1.75", "fig@1.85", gray=1, dim=0.15, fade=1.0)
sh(A("c3c", "Oil", off=-0.1), "siddalyale", "face@1.0", "face@1.06", gray=0.6, fade=1.0)
sh(A("c3d"), "ophelia", "water@1.6", "water@1.7", gray=0.6, fade=1.0)
sh(A("c3d", "Millais", off=-0.1), "huntmillais", "face@1.3", "face@1.38", gray=0.6, fade=1.0)
sh(A("c3e"), "ophelia", "face@1.8", "face@1.92", gray=0.5, fade=1.0)
sh(A("c3f"), "siddalyale", "face@1.1", "face@1.18", gray=0.6, fade=1.0)
sh(A("c3f", "In", off=-0.1), "millaisself", "face@0.62", "face@0.64", frame=True, gray=0.6, fade=1.0)
sh(A("c3g"), "ophelia", "face@2.4", "face@2.52", fade=1.0)
sh(A("c3g", "That's", off=-0.1), "ophelia", "face@2.8", "face@2.95", fade=1.0)
sh(A("c3h"), "ophelia", "low@1.12", "low@1.16", kind="image", hit="big")
sh(A("c3h", "The", 2, off=-0.1), "ophelia", "face@1.4", "face@1.48", fade=1.0)
# IV. Doubtful: the artist, Ruskin, 1857, Rossetti, laudanum, the death, the priest
sh(A("c4a"), "siddalself", "face@1.05", "face@1.12", fade=1.2)
sh(A("c4b"), "ruskin", "fig@0.62", "fig@0.64", frame=True, fade=1.0)
sh(A("c4c"), "agnes", "fig@0.62", "fig@0.64", frame=True, fade=1.0)
sh(A("c4d"), "rossetti", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c4d", "He", off=-0.1), "siddalyale", "face@1.0", "face@1.06", fade=1.0)
sh(A("c4d", "They", off=-0.1), "regina", "face@1.2", "face@1.28", fade=1.0)
sh(A("c4e"), "bottle", "label@1.0", "label@1.06", fade=1.0)
sh(A("c4e", "She", 2, off=-0.1), "siddalwindow", "face@0.62", "face@0.64", frame=True, gray=0.5, fade=1.0)
sh(A("c4f"), "siddalself", "face@1.2", "face@1.28", gray=0.6, fade=1.0)
sh(A("c4g"), "siddalyale", "face@1.1", "face@1.18", gray=0.8, fade=1.0)
sh(A("c4g", "She", off=-0.1), "bottle", "label@1.15", "label@1.22", gray=0.6, fade=1.0)
sh(A("c4g", "A", off=-0.1), "ophelia", "face@1.6", "face@1.7", gray=0.6, fade=1.0)
sh(A("c4h"), "rossetti", "face@1.1", "face@1.18", gray=0.4, fade=1.0)
sh(A("c4h", "Many", off=-0.1), "siddalself", "face@1.35", "face@1.43", gray=0.4, fade=1.0)
sh(A("c4i"), "delacroix", "fig@1.2", "fig@1.28", fade=1.0)
sh(A("c4i", "So", off=-0.1), "ophelia", "face@1.7", "face@1.8", fade=1.0)
# V. Still Beautiful: the coffin, the night, the book, the legend, the memorial, the answer, the circle
sh(A("c5a"), "rossetti", "face@0.62", "face@0.64", frame=True, gray=0.5, fade=1.2)
sh(A("c5a", "Into", off=-0.1), "regina", "hair@1.0", "hair@1.06", gray=0.7, dim=0.1, fade=1.0)
sh(A("c5b"), "rossetti", "face@1.15", "face@1.22", gray=0.5, fade=1.0)
sh(A("c5c"), "grave", "stone@1.0", "stone@1.06", fade=1.0)
sh(A("c5d"), "highgate", "avenue@1.05", "avenue@1.12", gray=0.6, dim=0.2, fade=1.0)
sh(A("c5d", "Rossetti", off=-0.1), "rossetti", "face@1.3", "face@1.38", gray=0.6, fade=1.0)
sh(A("c5e"), "grave", "stone@1.12", "stone@1.2", gray=0.5, fade=1.0)
sh(A("c5f"), "regina", "hair@1.1", "hair@1.18", fade=1.0)
sh(A("c5f", "That", 2, off=-0.1), "regina", "face@1.3", "face@1.38", fade=1.0)
sh(A("c5g"), "rossetti", "face@1.0", "face@1.06", gray=0.6, fade=1.0)
sh(A("c5h"), "siddalself", "face@1.0", "face@1.06", fade=1.0)
sh(A("c5h", "But", off=-0.1), "siddalyale", "face@1.1", "face@1.16", fade=1.0)
sh(A("c5i"), "ophelia", "fig@1.2", "fig@1.26", fade=1.0)
sh(A("c5i", "husband", off=-0.4), "beata", "face@1.0", "face@1.06", fade=1.0)
sh(A("c5i", "while", off=-0.1), "beata", "bird@1.3", "bird@1.4", fade=1.0)
sh(A("c5i", "And", off=-0.1), "grave", "stone@1.0", "stone@1.06", gray=0.4, fade=1.0)
sh(A("c5j"), "ophelia", "low@1.12", "low@1.16", kind="image", fade=1.0)
sh(A("c5k"), "ophelia", "hands@1.8", "hands@1.9", fade=1.0)
sh(A("c5k", "The", 2, off=-0.1), "ophelia", "mouth@2.6", "mouth@2.72", fade=1.0)
sh(A("c5k", "And", off=-0.1), "ophelia", "face@2.85", "face@2.97", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): most of the painting, clean, in colour, with the music, then the end screen
sh(A("c5k", end=True, off=0.3), "ophelia", "low@1.12", "low@1.15", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1b", "I", "Look at Her Hands"), ("c1i", "c2a", "II", "The River"), ("c2i", "c3a", "III", "The Bath"),
      ("c3h", "c4a", "IV", "Doubtful"), ("c4i", "c5a", "V", "Still Beautiful")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="JOHN EVERETT MILLAIS · 1851–2", text="Ophelia")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("cold4", off=0.3), A("cold4", end=True, off=0.6), text="HIGHGATE CEMETERY · LONDON")
ov("credit", A("cold4", off=0.3), A("cold4", end=True, off=0.6), text="Photo: Marathon, CC BY-SA 2.0")
ov("label", A("c1b", off=0.4), A("c1b", "She", 2, off=-0.3), text="DELACROIX · OPHELIA, 1853")
ov("label", A("c1c", off=0.4), A("c1c", "Then", off=-0.3), text="ENGRAVING AFTER MILLAIS")
ov("quote", A("c1i", off=-0.2), A("c1i", "And", off=-0.4), text="In our memory she will survive as a beautiful dead body.",
   sub="ELISABETH BRONFEN · TATE ETC.")
ov("label", A("c2a", off=0.4), A("c2a", end=True, off=0.8), text="HOGSMILL RIVER · SURREY")
ov("credit", A("c2a", off=0.4), A("c2a", end=True, off=0.8), text="Photo: Dudley Miles, CC BY-SA 3.0")
ov("lower", A("c2b", "John", off=0.2), A("c2b", "painting", off=-0.3), text="John Everett Millais", sub="1829–1896 · DRAWN BY HOLMAN HUNT, 1853")
ov("lower", A("c3a", off=0.4), A("c3a", "A", off=-0.3), text="Elizabeth Siddal", sub="1829–1862 · SELF-PORTRAIT")
ov("lower", A("c4b", off=0.3), A("c4b", end=True, off=0.6), text="John Ruskin", sub="1819–1900 · PAINTED BY MILLAIS")
ov("label", A("c4c", off=0.3), A("c4c", end=True, off=0.6), text="SIDDAL · ST AGNES' EVE")
ov("lower", A("c4d", "Dante", off=0.2), A("c4d", "He", off=-0.3), text="Dante Gabriel Rossetti", sub="1828–1882 · PHOTOGRAPHED BY LEWIS CARROLL")
ov("credit", A("c4e", off=0.3), A("c4e", "She", 2, off=-0.3), text="Wellcome Collection, CC BY 4.0")
ov("credit", A("c5c", off=0.3), A("c5c", end=True, off=0.6), text="Photo: Simon Edwards Esq, CC BY-SA 4.0")
ov("credit", A("c5d", off=0.3), A("c5d", "Rossetti", off=-0.3), text="Photo: Marathon, CC BY-SA 2.0")
ov("credit", A("c5e", off=0.3), A("c5e", end=True, off=0.6), text="Photo: Simon Edwards Esq, CC BY-SA 4.0")
ov("quote", A("c5g", off=0.3), A("c5g", end=True, off=1.0), text="All in the coffin was found quite perfect.",
   sub="ROSSETTI TO HIS BROTHER · 13 OCTOBER 1869")
ov("label", A("c5i", "husband", off=0.1), A("c5i", "And", off=-0.3), text="ROSSETTI · BEATA BEATRIX")
ov("credit", A("c5i", "And", off=0.3), A("c5i", end=True, off=0.6), text="Photo: Simon Edwards Esq, CC BY-SA 4.0")
ov("end", A("c5k", end=True, off=5.6), A("c5k", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; music changes at each turn
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_dream.ogg": "File:Robert Schumann - scenes from childhood, op. 15 - vii. dreaming.ogg",
      "m_arabesque.ogg": "File:Claude Debussy - Première Arabesque - Patrizia Prati.ogg",
      "m_gnossienne.ogg": "File:Erik Satie - Gnossienne no 1.ogg",
      "m_elegie.ogg": "File:Faure - Elegie.ogg",
      "m_nocturne.flac": "File:Chopin - Nocturne No. 21 in C minor, B. 108 (Diana Hughes).flac"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (12 Dec 2026): Schumann's Träumerei (a dream, for the drowning girl and the looking); Debussy's first "
                 "Arabesque (flowing water, for the river and the flowers); Satie's first Gnossienne (uneasy, for the bath going "
                 "cold); Fauré's Élégie (cello lament, for Lizzie's life and death); Chopin's C minor nocturne B. 108 for the coffin, "
                 "the legend and the ending, playing out under the closing frame and the end screen. RMS in 10-s windows: Träumerei "
                 "−31…−35 (+6 dB), Arabesque −31…−41 (+8), Gnossienne −18 (−3), Élégie −17…−30, Nocturne −17…−24 (−1). "
                 "Leading silences measured (silencedetect −50 dB): starts set just before the first note.",
 "tracks": [
  T("m_dream.ogg", 0, A("c2a", off=1.5), "Schumann, Kinderszenen op. 15, VII. Träumerei · Musopen, public domain", start=0.48, gain_db=6, fade_in=0.1),
  T("m_arabesque.ogg", A("c1i", end=True, off=-0.5), A("c3a", off=1.5), "Debussy, Première Arabesque · Patrizia Prati, CC BY-SA 4.0", start=2.33, gain_db=8),
  T("m_gnossienne.ogg", A("c2i", end=True, off=-0.5), A("c4a", off=1.5), "Satie, Gnossienne no. 1 · recording on Wikimedia Commons, CC BY-SA 3.0", start=0.0, gain_db=-3),
  T("m_elegie.ogg", A("c3h", end=True, off=-0.5), A("c5a", off=1.5), "Fauré, Élégie op. 24 · Hans Goldstein (cello), Eli Kalman (piano), CC BY-SA 2.0", start=3.1),
  T("m_nocturne.flac", A("c4i", end=True, off=-0.5), None, "Chopin, Nocturne in C minor, B. 108 · Diana Hughes, public domain", start=0.64, gain_db=-1, fade_out=8.0),
 ],
 "drops": [[A("c1h", off=-0.9), A("c1h")], [A("c4i", "Her", off=-0.9), A("c4i", "Her")], [A("c5j", off=-0.9), A("c5j")]],
})
