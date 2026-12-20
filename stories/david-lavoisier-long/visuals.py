# Visual plan for the long video of 28 Dec 2026: David's portrait of the Lavoisiers (Metropolitan Museum of Art).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Points found by looking (grid.py).
P = lambda **kw: kw
HS = "https://media.springernature.com/full/springer-static/image/art%3A10.1186%2Fs40494-021-00551-y/MediaObjects/40494_2021_551_Fig{}_HTML.jpg"
HSC = "Centeno, Mahon, Carò, Pullins, Heritage Science 2021, CC BY 4.0"
MET = "File:Antoine Laurent Lavoisier (1743–1794) and His Wife (Marie Anne Pierrette Paulze, 1758–1836) MET DP-13140-00{}.jpg"
IM.update({
 "couple": P(file="src/couple.jpg", commons="File:David - Portrait of Monsieur Lavoisier and His Wife.jpg", depth=True, long=3840,
             points={"her": [0.47, 0.30], "him": [0.61, 0.41], "both": [0.55, 0.37], "wall": [0.47, 0.25], "hat": [0.47, 0.27],
                     "ribbon": [0.435, 0.47], "pen": [0.6, 0.57], "cloth": [0.75, 0.72], "instr": [0.85, 0.5], "flask": [0.83, 0.86],
                     "folio": [0.08, 0.47], "shelves": [0.86, 0.36], "papers": [0.68, 0.6], "center": [0.5, 0.5]}),
 "faces": P(file="src/faces.jpg", commons=MET.format(2), points={"her": [0.37, 0.25], "him": [0.68, 0.41], "both": [0.5, 0.33], "center": [0.5, 0.45]}),
 "table": P(file="src/table.jpg", commons=MET.format(3), points={"gaso": [0.49, 0.4], "quills": [0.33, 0.78], "center": [0.5, 0.5]}),
 "floor": P(file="src/floor.jpg", commons=MET.format(4), points={"balloon": [0.5, 0.4], "shoe": [0.18, 0.6], "center": [0.5, 0.5]}),
 "irr": P(file="src/irr.jpg", url=HS.format(1), credit=HSC, crop=[0.505, 0.105, 0.0, 0.0], upscale=2,
          points={"her": [0.32, 0.25], "desk": [0.72, 0.65], "center": [0.5, 0.5]}),
 "hat": P(file="src/hat.jpg", url=HS.format(4), credit=HSC, crop=[0.0, 0.06, 0.56, 0.51], upscale=2.5,
          points={"hat": [0.62, 0.42], "face": [0.6, 0.8], "center": [0.5, 0.5]}),
 "cloak": P(file="src/cloak.jpg", url=HS.format(4), credit=HSC, crop=[0.0, 0.575, 0.55, 0.0], upscale=2.5,
            points={"cloak": [0.65, 0.45], "face": [0.44, 0.12], "center": [0.5, 0.5]}),
 "desk": P(file="src/desk.jpg", url=HS.format(4), credit=HSC, crop=[0.52, 0.70, 0.0, 0.0], upscale=2.5,
           points={"leg": [0.3, 0.5], "center": [0.5, 0.5]}),
 "fashion": P(file="src/fashion.jpg", commons="File:Magasin des Modes Nouvelles Françaises et Anglaises, 10 novembre 1787, 36e cahier, 2e année, Pl. 1, RP-P-2009-1663A.jpg",
              points={"hat": [0.55, 0.30], "figure": [0.55, 0.42], "center": [0.55, 0.5]}),
 "lab": P(file="src/lab.jpg", commons="File:Lavoisier humanexp.jpg", upscale=2, points={"her": [0.88, 0.6], "him": [0.72, 0.55], "center": [0.5, 0.5]}),
 "plates": P(file="src/plates.jpg", commons="File:Traité Élémentaire de Chimie - DPLA - 7f69f306652cefd113d85b858be8b900 (page 17).jpg",
             points={"sig": [0.86, 0.9], "fig": [0.7, 0.4], "center": [0.5, 0.5]}),
 "salon": P(file="src/salon.jpg", commons="File:Exposition au Salon du Louvre en 1787 Met DP-15578-001.jpg", points={"crowd": [0.5, 0.78], "walls": [0.5, 0.45], "center": [0.5, 0.5]}),
 "gate": P(file="src/gate.jpg", commons="File:Vue de Paris. Barrière du Faubg. St. Martin. G.1147.jpg", crop=[0.08, 0.08, 0.08, 0.22],
           points={"rotunda": [0.2, 0.72], "gate": [0.45, 0.72], "center": [0.5, 0.65]}),
 "fire": P(file="src/fire.jpg", commons="File:Incendie de la barrière de l'octroi de la Conférence, actuel 64, avenue de New-York, le 12 juillet 1789, 16ème arrondissement. 10ème Tableau du recueil des tableaux historiques de la Révolution française 1791-1817. G.27718.jpg",
           crop=[0.2, 0.17, 0.2, 0.27], points={"house": [0.3, 0.45], "crowd": [0.45, 0.78], "smoke": [0.5, 0.3], "center": [0.5, 0.5]}),
 "bastille": P(file="src/bastille.jpg", commons="File:Prise de la Bastille le 14 juillet 1789. Vue du côté de la porte au double pont-levis, entre la tour de la Bazinières et, D.1544.jpg",
               crop=[0.02, 0.02, 0.02, 0.04], points={"tower": [0.3, 0.38], "fight": [0.55, 0.75], "center": [0.5, 0.5]}),
 "brutus": P(file="src/brutus.jpg", commons="File:David Brutus.jpg", points={"brutus": [0.17, 0.6], "women": [0.75, 0.55], "center": [0.5, 0.5]}),
 "fermes": P(file="src/fermes.jpg", commons="File:La cour de l'Horloge à l'Hotel des Fermes, Paris Musées 20231004090732.jpg", crop=[0.02, 0.03, 0.02, 0.12],
             points={"door": [0.6, 0.5], "center": [0.5, 0.5]}),
 "david": P(file="src/david.jpg", commons="File:Jacques-Louis David - Self-portrait, 1794.jpg", points={"face": [0.5, 0.22], "center": [0.5, 0.45]}),
 "marat": P(file="src/marat.jpg", commons="File:Joseph Boze - Portrait de Jean-Paul Marat (1743-1793), homme politique - P28 - Musée Carnavalet.jpg", points={"face": [0.5, 0.3], "center": [0.5, 0.45]}),
 "bath": P(file="src/bath.jpg", commons="File:Death of Marat by David.jpg", points={"face": [0.13, 0.45], "letter": [0.7, 0.53], "center": [0.5, 0.55]}),
 "execution": P(file="src/execution.jpg", commons="File:Pierre-Antoine Demachy - Une exécution capitale, place de la Révolution - P1980 - Musée Carnavalet.jpg",
                crop=[0.03, 0.04, 0.03, 0.04], points={"guillotine": [0.47, 0.45], "crowd": [0.5, 0.72], "center": [0.5, 0.5]}),
 "lagrange": P(file="src/lagrange.png", commons="File:Portrait de Lagrange (tome 1 des Œuvres complètes).png", points={"face": [0.36, 0.38], "center": [0.5, 0.45]}),
 "rockefeller": P(file="src/rockefeller.jpg", commons="File:John D. Rockefeller Jr. cph.3a03736.jpg", points={"face": [0.42, 0.3], "center": [0.5, 0.45]}),
 "expo": P(file="src/expo.jpg", commons="File:Exposition Universelle de Paris 1889 - Universitäts- und Landesbibliothek Darmstadt.jpg", points={"tower": [0.6, 0.5], "center": [0.5, 0.5]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and the payoff (c5k)
C = "couple"
# cold open: her eyes first (colour, close), the reveal of the whole couple, his face, the grey wall, her eyes again
sh(0, C, "both@2.0", "both@2.1")
sh(A("cold2"), C, "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold3"), C, "him@2.0", "him@2.1", fade=0.9)
sh(A("cold4"), C, "wall@1.5", "wall@1.58", fade=0.9)
sh(A("cold5"), C, "her@2.4", "her@2.5", fade=0.9)
# I. The Perfect Couple
sh(A("c1a"), C, "whole@0.98", "whole@1.02", kind="image", fade=1.2)
sh(A("c1b"), C, "her@1.6", "her@1.7", fade=1.0)
sh(A("c1b", "She", 2, off=-0.1), C, "her@2.1", "her@2.2", fade=1.0)
sh(A("c1c"), C, "him@1.8", "him@1.9", fade=1.0)
sh(A("c1d"), "faces", "both@1.0", "both@1.06", fade=1.0)
sh(A("c1d", "And", off=-0.1), "lab", "center@1.0", "center@1.05", gray=1, fade=1.0)
sh(A("c1d", "drew", off=-0.3), "plates", "fig@1.1", "sig@1.18", dim=0.25, fade=1.0)
sh(A("c1e"), "table", "gaso@1.0", "gaso@1.07", fade=1.0)
sh(A("c1e", "And", 2, off=-0.1), C, "folio@1.5", "folio@1.6", fade=1.0)
sh(A("c1e", "from", off=-0.1), "david", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c1f"), "table", "center@1.0", "center@1.06", fade=1.0)
sh(A("c1f", "and", off=-0.1), C, "cloth@1.4", "cloth@1.5", fade=1.0)
sh(A("c1g"), C, "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c1g", "A", 3, off=-0.1), C, "both@1.3", "both@1.4", fade=1.0)
sh(A("c1g", "And", off=-0.1), C, "wall@1.25", "wall@1.35", fade=1.0)
# II. The Tax Man
sh(A("c2a"), "fermes", "center@1.0", "center@1.05", dim=0.25, fade=1.2)
sh(A("c2b"), "fermes", "door@1.2", "door@1.28", dim=0.25, fade=1.0)
sh(A("c2b", "Ordinary", off=-0.1), C, "him@1.5", "him@1.6", gray=0.3, fade=1.0)
sh(A("c2c"), "faces", "her@1.3", "her@1.4", fade=1.0)
sh(A("c2c", "To", off=-0.1), "faces", "both@1.1", "both@1.18", fade=1.0)
sh(A("c2d"), "gate", "center@1.0", "center@1.05", dim=0.25, fade=1.0)
sh(A("c2d", "but", off=-0.1), "gate", "gate@1.25", "gate@1.33", dim=0.25, fade=1.0)
sh(A("c2e"), C, "pen@1.6", "pen@1.7", fade=1.0)
sh(A("c2e", "For", 2, off=-0.1), "brutus", "center@1.0", "center@1.05", gray=0.3, fade=1.0)
sh(A("c2e", "Tax", off=-0.1), C, "whole@1.0", "whole@1.03", kind="image", fade=1.0)
# III. The Summer of 1789
sh(A("c3a"), "salon", "center@1.0", "center@1.05", dim=0.25, fade=1.2)
sh(A("c3b"), "fire", "center@1.0", "center@1.06", dim=0.2, fade=1.0)
sh(A("c3b", "Two", off=-0.1), "bastille", "tower@1.1", "tower@1.17", fade=1.0)
sh(A("c3c"), C, "him@1.4", "him@1.5", gray=0.3, fade=1.0)
sh(A("c3c", "He", 2, off=-0.1), "lab", "him@1.5", "him@1.58", gray=1, fade=1.0)
sh(A("c3d"), C, "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c3d", "At", off=-0.1), "salon", "crowd@1.3", "crowd@1.38", dim=0.25, fade=1.0)
sh(A("c3d", "The", 4, off=-0.1), C, "her@1.5", "her@1.6", fade=1.0)
sh(A("c3d", "It", 3, off=-0.1), "expo", "tower@1.0", "tower@1.06", gray=0.3, fade=1.0)
# IV. The Blade
sh(A("c4a"), "david", "face@0.62", "face@0.64", frame=True, fade=1.2)
sh(A("c4a", "He", off=-0.1), "david", "face@1.0", "face@1.07", fade=1.0)
sh(A("c4a", "He", 2, off=-0.1), "david", "face@1.1", "face@1.18", fade=1.0)
sh(A("c4b"), "marat", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c4b", "accused", off=-0.3), "gate", "rotunda@1.2", "rotunda@1.28", dim=0.25, gray=0.5, fade=1.0)
sh(A("c4b", "The", 2, off=-0.1), "bath", "face@1.0", "face@1.07", fade=1.0)
sh(A("c4c"), C, "him@1.6", "him@1.7", gray=0.6, fade=1.0)
sh(A("c4d"), "execution", "center@1.0", "center@1.05", fade=1.0)
sh(A("c4d", "Twenty-eight", off=-0.1), "execution", "guillotine@1.3", "guillotine@1.38", fade=1.0)
sh(A("c4d", "Antoine", off=-0.1), C, "him@2.0", "him@2.1", fade=1.0)
sh(A("c4e"), "lagrange", "face@0.62", "face@0.64", frame=True, gray=0.3, fade=1.0)
sh(A("c4e", "Only", off=-0.1), C, "him@2.2", "him@2.3", gray=0.5, fade=1.0)
sh(A("c4f"), "faces", "her@1.4", "her@1.5", gray=0.5, fade=1.0)
sh(A("c4g"), "david", "face@1.1", "face@1.18", fade=1.0)
sh(A("c4g", "From", off=-0.1), "david", "face@1.25", "face@1.33", gray=0.3, fade=1.0)
# V. Under the Paint
sh(A("c5a"), C, "her@1.5", "her@1.6", fade=1.2)
sh(A("c5b"), C, "both@1.2", "both@1.28", fade=1.0)
sh(A("c5b", "the", 1, off=-0.1), "faces", "her@1.4", "her@1.5", gray=0.3, fade=1.0)
sh(A("c5c"), C, "whole@0.98", "whole@1.02", kind="image", fade=1.0)
sh(A("c5c", "John", off=-0.1), "rockefeller", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c5c", "In", 3, off=-0.1), C, "center@1.0", "center@1.06", fade=1.0)
sh(A("c5d"), C, "wall@1.6", "wall@1.7", fade=1.0)
sh(A("c5e"), C, "hat@2.0", "hat@2.1", fade=1.0)
sh(A("c5e", "Red", off=-0.1), C, "ribbon@2.3", "ribbon@2.4", fade=1.0)
sh(A("c5e", "And", off=-0.1), C, "cloth@1.6", "cloth@1.7", fade=1.0)
sh(A("c5f"), "irr", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c5f", "The", 3, off=-0.1), "irr", "her@1.4", "her@1.48", kind="image", fade=1.0)
sh(A("c5g"), "hat", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c5h", "She", off=-0.1), "hat", "hat@1.3", "hat@1.38", kind="image", fade=1.0)
sh(A("c5h", "the", 1, off=-0.1), "fashion", "hat@1.5", "hat@1.58", fade=1.0)
sh(A("c5h", "Her", 2, off=-0.1), C, "ribbon@2.2", "ribbon@2.3", fade=1.0)
sh(A("c5i"), "cloak", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c5i", "Under", off=-0.1), "desk", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c5i", "Behind", off=-0.1), C, "shelves@1.3", "shelves@1.38", fade=1.0)
sh(A("c5j"), "table", "gaso@1.0", "gaso@1.06", fade=1.0)
sh(A("c5j", "The", 2, off=-0.1), "floor", "balloon@1.0", "balloon@1.06", fade=1.0)
sh(A("c5k"), C, "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("c5k", "A", off=-0.1), C, "both@1.3", "both@1.4", fade=1.0)
sh(A("c5l"), "faces", "both@1.0", "both@1.06", fade=1.0)
sh(A("c5l", "The", off=-0.1), C, "cloth@1.3", "cloth@1.38", fade=1.0)
sh(A("c5m"), C, "him@1.6", "him@1.7", fade=1.0)
sh(A("c5m", "Lavoisier", off=-0.1), "execution", "guillotine@1.4", "guillotine@1.48", gray=0.5, fade=1.0)
sh(A("c5n"), C, "her@1.8", "her@1.9", fade=1.0)
sh(A("c5n", "And", off=-0.1), C, "hat@1.6", "hat@1.68", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5n", end=True, off=0.3), C, "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "The Perfect Couple"), ("c1g", "c2a", "II", "The Tax Man"), ("c2e", "c3a", "III", "The Summer of 1789"),
      ("c3d", "c4a", "IV", "The Blade"), ("c4g", "c5a", "V", "Under the Paint")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="JACQUES-LOUIS DAVID · 1788", text="Antoine-Laurent and Marie-Anne Lavoisier")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
HSCR = "IRR / MA-XRF: Centeno, Mahon, Carò, Pullins, The Met · Heritage Science 2021 · CC BY 4.0"
ov("label", A("c1d", "And", off=0.4), A("c1d", "drew", off=-0.5), text="HER DRAWING · c. 1790")
ov("lower", A("c1e", "from", off=0.4), A("c1e", end=True, off=0.6), text="Jacques-Louis David", sub="1748–1825 · SELF-PORTRAIT, 1794")
ov("label", A("c2a", off=0.4), A("c2b", "Ordinary", off=-0.4), text="HÔTEL DES FERMES · PARIS")
ov("label", A("c2d", off=0.4), A("c2d", end=True, off=0.3), text="BARRIÈRE ST-MARTIN · PARIS")
ov("label", A("c2e", "For", 2, off=0.4), A("c2e", "Tax", off=-0.4), text="DAVID, BRUTUS · 1789")
ov("label", A("c3a", off=0.4), A("c3a", end=True, off=0.3), text="SALON DU LOUVRE · 1787")
ov("label", A("c3b", off=0.4), A("c3b", "Two", off=-0.4), text="PARIS · 12 JULY 1789")
ov("label", A("c4d", off=0.4), A("c4d", "Twenty-eight", off=-0.4), text="PLACE DE LA RÉVOLUTION")
ov("lower", A("c4b", off=0.4), A("c4b", "accused", off=-0.4), text="Jean-Paul Marat", sub="1743–1793 · PORTRAIT BY JOSEPH BOZE")
ov("lower", A("c4e", off=0.4), A("c4e", "Only", off=-0.4), text="Joseph-Louis Lagrange", sub="MATHEMATICIAN · 1736–1813")
ov("quote", A("c4e", "Only", off=0.0), A("c4e", end=True, off=0.6), text="Only a moment to chop off that head and a hundred years may not give us another like it.",
   sub="ATTRIBUTED TO LAGRANGE")
ov("quote", A("c4g", "From", off=0.3), A("c4g", end=True, off=1.0), text="No one could call me a bloodthirsty painter.", sub="DAVID, FROM PRISON, 1794")
ov("lower", A("c5c", "John", off=0.4), A("c5c", "In", 3, off=-0.4), text="John D. Rockefeller Jr.", sub="OWNER FROM 1925")
ov("label", A("c5h", "the", 1, off=0.4), A("c5h", "Her", 2, off=-0.4), text="FASHION PLATE · NOV. 1787")
ov("credit", A("c5f", off=0.2), A("c5f", end=True, off=0.6), text=HSCR)
ov("credit", A("c5g", off=0.2), A("c5h", "the", 1, off=-0.2), text=HSCR)
ov("credit", A("c5i", off=0.2), A("c5i", "Behind", off=-0.2), text=HSCR)
ov("end", A("c5n", end=True, off=5.6), A("c5n", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]

# ---------------------------------------------------------------- music (Musopen, public domain: Mozart, the 1780s)
CM = {"m_andante.flac": "File:Mozart - String Quartet No. 15 in D minor, K421 - II. Andante (Musopen String Quartet).flac",
      "m_dminor.flac": "File:Mozart - String Quartet No. 15 in D minor, K421 - I. Allegro moderato (Musopen String Quartet).flac",
      "m_sym40.flac": "File:Mozart - Symphony No. 40 in G minor, K550 - I. Molto allegro (Musopen Symphony).flac",
      "m_dissonance.flac": "File:Mozart - String Quartet No. 19 in C major, K465 'Dissonance' - I. Adagio - Allegro (Musopen String Quartet).flac",
      "m_sym40b.flac": "File:Mozart - Symphony No. 40 in G minor, K550 - II. Andante (Musopen Symphony).flac"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({"pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (20 Dec 2026), all Mozart from the years of the portrait, Musopen recordings: the D-minor quartet's Andante (K421) under the cold open and the looking, its first note at 0 s (silence 0.22 s); the same quartet's first movement for the money (silence 1.63 s); Symphony No. 40 (1788, the year of the portrait), first movement, for the summer of 1789 (silence 0.32 s); the slow, dissonant opening of the 'Dissonance' quartet (K465) under the Terror (silence 0.32 s); Symphony No. 40's Andante for the scan and the ending, from its first note (silence 0.44 s), so its loud passages (−18/−19 dB at 155–170 s) swell under the closing frame. Loudness in 5-s windows: K421/II −23…−39, K421/I −21…−33, K550/I −17…−36, K465/I −20…−38, K550/II −16…−40.",
 "tracks": [
  T("m_andante.flac", 0, A("c2a", off=1.5), "Mozart, String Quartet No. 15 in D minor, K421, II. Andante · Musopen String Quartet, public domain", start=0.17, fade_in=0.1),
  T("m_dminor.flac", A("c1g", end=True, off=-0.5), A("c3a", off=1.5), "Mozart, String Quartet No. 15 in D minor, K421, I. Allegro moderato · Musopen String Quartet, public domain", start=1.58),
  T("m_sym40.flac", A("c2e", end=True, off=-0.5), A("c4a", off=1.5), "Mozart, Symphony No. 40 in G minor, K550, I. Molto allegro · Musopen Symphony, public domain", start=0.27, gain_db=-2),
  T("m_dissonance.flac", A("c3d", end=True, off=-0.5), A("c5a", off=1.5), "Mozart, String Quartet No. 19, K465 'Dissonance', I. Adagio · Musopen String Quartet, public domain", start=0.27),
  T("m_sym40b.flac", A("c4g", end=True, off=-0.5), None, "Mozart, Symphony No. 40 in G minor, K550, II. Andante · Musopen Symphony, public domain", start=0.39, fade_in=1.5, fade_out=8.0),
 ],
 "drops": [[A("c1g", off=-0.9), A("c1g")], [A("c5g", off=-0.9), A("c5g")], [A("c5k", off=-0.9), A("c5k")]],
})
