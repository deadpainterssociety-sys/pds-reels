# Visual plan for the long video of 14 Dec 2026: Artemisia Gentileschi's Judith Slaying Holofernes (Uffizi). Executed by plan.py:
# A, sh, ov, IM, MUSIC, SFX are in scope. Guided looking is the spine (chapter I, the signature and bracelet in IV, the circle
# in V stay on the painting); calm cuts, soft sounds, bare-minimum text (Gigi, 28 Nov 2026), no date cards, no circles, no pin.
# Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "judith": P(file="src/judith.jpg", commons="File:Artemisia Gentileschi - Giuditta decapita Oloferne - Google Art Project.jpg", depth=True, long=3840, points={"jface": [0.845, 0.34], "jchest": [0.83, 0.41], "maid": [0.52, 0.25], "maidarms": [0.49, 0.40], "holo": [0.53, 0.665], "hairhand": [0.58, 0.63], "hilt": [0.46, 0.54], "grip": [0.52, 0.59], "blood": [0.56, 0.57], "arms": [0.63, 0.50], "bracelet": [0.71, 0.595], "trio": [0.64, 0.47], "sheet": [0.40, 0.75], "corner": [0.74, 0.86], "legs": [0.2, 0.40], "upper": [0.62, 0.40], "center": [0.5, 0.5]}),
 "bracelet": P(file="src/bracelet.jpg", commons="File:Artemisia gentileschi, giuditta decapita oloferne, 1620-21 ca., 03 bracciale.jpg", credit="Photo: Sailko, CC BY 3.0", points={"cameo": [0.52, 0.52], "arm": [0.42, 0.6], "center": [0.5, 0.5]}),
 "naples": P(file="src/naples.jpg", commons="File:Gentileschi Artemisia Judith Beheading Holofernes Naples.jpg", points={"jface": [0.73, 0.27], "maid": [0.33, 0.13], "arms": [0.55, 0.40], "head": [0.35, 0.58], "center": [0.5, 0.45]}),
 "carav": P(file="src/carav.jpg", commons="File:Caravaggio - Giuditta e Oloferne (ca. 1599).jpg", points={"jface": [0.73, 0.19], "holo": [0.47, 0.30], "arms": [0.62, 0.33], "maid": [0.87, 0.30], "center": [0.55, 0.45]}),
 "pittura": P(file="src/pittura.jpg", commons="File:Self-portrait as the Allegory of Painting (La Pittura) - Artemisia Gentileschi.jpg", points={"face": [0.7, 0.28], "hand": [0.40, 0.88], "brush": [0.55, 0.12], "brushhand": [0.24, 0.13], "center": [0.5, 0.5]}),
 "lute": P(file="src/lute.jpg", commons="File:Artemisia Gentileschi - Self-Portrait as a Lute Player.JPG", points={"face": [0.56, 0.25], "center": [0.5, 0.45]}),
 "catherine": P(file="src/catherine.jpg", commons="File:Self-Portrait as Saint Catherine of Alexandria (Gentileschi).jpg", points={"face": [0.55, 0.28], "center": [0.5, 0.45]}),
 "orazio": P(file="src/orazio.jpg", commons="File:Anthony van Dyck - Portrait of Orazio Gentileschi, c1627-1635 - British Museum -Gg,2.238.jpg", points={"face": [0.47, 0.25], "center": [0.5, 0.45]}),
 "tassi": P(file="src/tassi.jpg", commons="File:Agostino Tassi, Shipyard.jpg", points={"arch": [0.45, 0.40], "center": [0.5, 0.5]}),
 "galileo": P(file="src/galileo.jpg", commons="File:Justus Sustermans - Portrait of Galileo Galilei, 1636.jpg", points={"face": [0.47, 0.25], "center": [0.5, 0.45]}),
 "cosimo": P(file="src/cosimo.jpg", commons="File:Allori, Cristofano - Portrait of Cosimo II de' Medici.jpg", points={"face": [0.43, 0.24], "body": [0.45, 0.42], "center": [0.5, 0.5]}),
 "pitti": P(file="src/pitti.jpg", commons="File:Gentileschi judith1.jpg", points={"face": [0.58, 0.16], "basket": [0.16, 0.72], "center": [0.5, 0.45]}),
 "detroit": P(file="src/detroit.jpg", commons="File:Artemisia Gentileschi Judith Maidservant DIA.jpg", points={"face": [0.28, 0.21], "candle": [0.2, 0.32], "center": [0.5, 0.5]}),
 "popolo": P(file="src/popolo.jpg", commons="File:Veduta di dentro di S. Maria del' Popolo restaurata et adornata da N.S. Papa Alessandro VII, GP00310.jpg", points={"nave": [0.5, 0.45], "center": [0.5, 0.45]}),
 "piazza": P(file="src/piazza.jpg", commons="File:Piazza del Popolo te Rome Piazza del' Popolo abbellita da N. S. papa Alesandro VII (titel op object) Moderne gebouwen te Rome (serietitel) Il nuovo teatro di Roma Moderna (serietitel) Magesyn der Italiaense gebouwen , RP-P-1957-653-54-1.jpg", points={"church": [0.62, 0.45], "square": [0.5, 0.5], "center": [0.5, 0.5]}),
 "peter": P(file="src/peter.jpg", commons="File:Crucifixion of Saint Peter-Caravaggio (c.1600).jpg", long=3840, points={"face": [0.8, 0.48], "center": [0.5, 0.5]}),
 "pittiview": P(file="src/pittiview.jpg", commons="File:Pandolfo Reschi - View of the Palazzo Pitti - WGA19316.jpg", points={"center": [0.5, 0.5]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves (push in),
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal and on the finished painting (IV)
# cold open: the upside-down face and her hand first (colour, close), the reveal on line 2, the painter, Rome, the question
sh(A("cold1"), "judith", "holo@2.2", "holo@2.32")
sh(A("cold2"), "judith", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold2", "She", 3, off=-0.1), "judith", "arms@1.5", "arms@1.6", fade=0.8)
sh(A("cold3"), "pittura", "face@0.62", "face@0.64", frame=True, fade=0.8)
sh(A("cold4"), "piazza", "square@1.0", "square@1.05", gray=1, dim=0.25, fade=0.8)
sh(A("cold5"), "judith", "trio@1.15", "trio@1.22", fade=0.8)
# I. Look at Her Arms: the story, then the looking, from the maid to the face; the idea
sh(A("c1a"), "judith", "whole@0.96", "whole@1.0", kind="image", fade=1.2)
sh(A("c1b"), "judith", "legs@1.3", "legs@1.4", fade=1.0)
sh(A("c1b", "A", 2, off=-0.1), "judith", "jface@1.6", "jface@1.72", fade=1.0)
sh(A("c1b", "general", off=-0.4), "judith", "holo@1.6", "holo@1.72", fade=1.0)
sh(A("c1c"), "judith", "maid@1.8", "maid@1.95", fade=1.0)
sh(A("c1c", "She", 2, off=-0.1), "judith", "maidarms@1.7", "maidarms@1.82", fade=1.0)
sh(A("c1d"), "judith", "arms@1.6", "arms@1.72", fade=1.0)
sh(A("c1d", "One", off=-0.1), "judith", "grip@1.9", "grip@2.02", fade=1.0)
sh(A("c1e"), "judith", "blood@2.3", "blood@2.45", fade=1.0)
sh(A("c1e", "onto", off=-0.1), "judith", "jchest@2.2", "jchest@2.35", fade=1.0)
sh(A("c1f"), "judith", "jface@2.4", "jface@2.55", fade=1.0)
sh(A("c1g"), "judith", "trio@1.1", "trio@1.18", fade=1.0)
sh(A("c1h"), "pittura", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c1h", "And", off=-0.1), "pittiview", "center@0.62", "center@0.64", frame=True, gray=1, fade=1.0)
sh(A("c1h", "Her", 2, off=-0.1), "judith", "jface@1.5", "jface@1.6", fade=1.0)
# II. The Ring: Rome, the lesson, the rape, the trial, the verdict (the past in grey)
sh(A("c2a"), "piazza", "church@1.1", "church@1.17", gray=1, dim=0.25, fade=1.2)
sh(A("c2a", "Her", 2, off=-0.1), "lute", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c2b"), "orazio", "face@1.3", "face@1.38", dim=0.2, fade=1.0)
sh(A("c2b", "Two", off=-0.1), "peter", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2c"), "tassi", "arch@1.05", "arch@1.12", gray=0.6, dim=-0.3, fade=1.0)
sh(A("c2d"), "popolo", "nave@1.0", "nave@1.06", gray=1, dim=0.25, fade=1.0)
sh(A("c2d", "And", off=-0.1), "judith", "sheet@1.6", "sheet@1.7", gray=0.7, fade=1.0)
sh(A("c2e"), "judith", "hilt@2.2", "hilt@2.35", gray=0.5, fade=1.0)
sh(A("c2f"), "catherine", "face@1.0", "face@1.08", gray=0.4, fade=1.0)
sh(A("c2g"), "piazza", "square@1.15", "square@1.22", gray=1, dim=0.25, fade=1.0)
sh(A("c2g", "Artemisia", off=-0.1), "pittura", "face@1.2", "face@1.3", gray=0.4, fade=1.0)
sh(A("c2h"), "pittura", "brushhand@1.4", "brushhand@1.5", gray=0.6, fade=1.0)
sh(A("c2i"), "bracelet", "cameo@1.0", "cameo@1.08", gray=0.5, fade=1.0)
sh(A("c2j"), "catherine", "face@1.2", "face@1.3", gray=0.3, fade=1.0)
sh(A("c2k"), "tassi", "center@1.0", "center@1.06", gray=1, dim=-0.2, fade=1.0)
sh(A("c2l"), "pittiview", "center@0.62", "center@0.64", frame=True, gray=0.5, fade=1.0)
# III. The Sword: the first Judith, the tracing, the reading, Caravaggio, Florence, the duke
sh(A("c3a"), "naples", "center@1.0", "center@1.05", fade=1.2)
sh(A("c3b"), "naples", "arms@1.3", "arms@1.4", fade=1.0)
sh(A("c3b", "When", off=-0.1), "judith", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c3c"), "naples", "jface@1.5", "jface@1.6", fade=1.0)
sh(A("c3c", "Some", off=-0.1), "lute", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c3c", "She", off=-0.1), "judith", "holo@1.7", "holo@1.82", fade=1.0)
sh(A("c3d"), "carav", "center@1.0", "center@1.05", fade=1.0)
sh(A("c3d", "She", off=-0.1), "carav", "arms@1.35", "arms@1.45", fade=1.0)
sh(A("c3e"), "judith", "upper@1.4", "upper@1.5", fade=1.0)
sh(A("c3f"), "pittiview", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c3f", "She", 2, off=-0.1), "galileo", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c3f", "And", 2, off=-0.1), "pittura", "face@1.1", "face@1.18", fade=1.0)
sh(A("c3g"), "cosimo", "body@0.62", "body@0.64", frame=True, fade=1.0)
# IV. Too Violent: the finished painting, the signature, the bracelet, the blood, the court, the lost name
sh(A("c4a"), "judith", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("c4b"), "judith", "corner@1.4", "corner@1.5", dim=-0.3, fade=1.0)
sh(A("c4c"), "judith", "bracelet@2.2", "bracelet@2.35", fade=1.0)
sh(A("c4c", "An", off=-0.1), "bracelet", "cameo@1.05", "cameo@1.13", fade=1.0)
sh(A("c4c", "A", 2, off=-0.1), "bracelet", "arm@1.0", "arm@1.08", fade=1.0)
sh(A("c4d"), "judith", "blood@2.1", "blood@2.25", fade=1.0)
sh(A("c4d", "her", off=-0.1), "galileo", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c4d", "It's", off=-0.1), "judith", "blood@2.35", "blood@2.48", fade=1.0)
sh(A("c4e"), "cosimo", "face@1.2", "face@1.3", gray=0.4, fade=1.0)
sh(A("c4e", "It", off=-0.1), "judith", "trio@1.1", "trio@1.18", gray=0.6, fade=1.0)
sh(A("c4f"), "cosimo", "body@0.62", "body@0.64", frame=True, gray=0.6, fade=1.0)
sh(A("c4f", "In", 2, off=-0.1), "galileo", "face@1.1", "face@1.18", fade=1.0)
sh(A("c4g"), "judith", "jface@1.5", "jface@1.6", fade=1.0)
sh(A("c4g", "But", off=-0.1), "pittiview", "center@0.62", "center@0.64", frame=True, gray=1, fade=1.0)
sh(A("c4h"), "judith", "upper@1.1", "upper@1.17", gray=0.5, fade=1.0)
sh(A("c4h", "As", off=-0.1), "carav", "jface@1.4", "jface@1.5", gray=0.5, fade=1.0)
sh(A("c4i"), "judith", "corner@1.5", "corner@1.6", dim=-0.3, fade=1.0)
sh(A("c4i", "It", off=-0.1), "judith", "jface@1.6", "jface@1.7", fade=1.0)
# V. What a Woman Can Do: Judith again and again, Naples, the letters, the answer, the circle
sh(A("c5a"), "pitti", "center@0.62", "center@0.64", frame=True, fade=1.2)
sh(A("c5a", "By", off=-0.1), "detroit", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c5b"), "catherine", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c5c"), "pittura", "brush@1.1", "brush@1.18", fade=1.0)
sh(A("c5c", "A", 3, off=-0.1), "pittura", "face@1.2", "face@1.3", fade=1.0)
sh(A("c5d"), "lute", "face@1.0", "face@1.08", fade=1.0)
sh(A("c5d", "And", off=-0.1), "catherine", "face@1.1", "face@1.18", fade=1.0)
sh(A("c5e"), "judith", "holo@1.5", "holo@1.6", fade=1.0)
sh(A("c5f"), "judith", "trio@1.0", "trio@1.06", fade=1.0)
sh(A("c5f", "Her", 2, off=-0.1), "lute", "face@1.1", "face@1.18", fade=1.0)
sh(A("c5f", "And", off=-0.1), "judith", "jface@1.6", "jface@1.7", fade=1.0)
sh(A("c5g"), "judith", "arms@1.4", "arms@1.5", fade=1.0)
sh(A("c5g", "And", 2, off=-0.1), "judith", "upper@1.2", "upper@1.28", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5g", end=True, off=0.3), "judith", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "Look at Her Arms"), ("c1h", "c2a", "II", "The Ring"), ("c2l", "c3a", "III", "The Sword"),
      ("c3g", "c4a", "IV", "Too Violent"), ("c4i", "c5a", "V", "I Will Show You")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="ARTEMISIA GENTILESCHI · c. 1620", text="Judith Slaying Holofernes")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("c1h", "And", off=0.3), A("c1h", "Her", 2, off=-0.3), text="PALAZZO PITTI · FLORENCE")
ov("label", A("c2a", off=0.4), A("c2a", "Her", 2, off=-0.3), text="ROME · PIAZZA DEL POPOLO")
ov("lower", A("c2a", "Her", 2, off=0.6), A("c2a", end=True, off=0.6), text="Artemisia Gentileschi", sub="1593–c. 1653 · SELF-PORTRAIT AS A LUTE PLAYER")
ov("lower", A("c2b", off=0.6), A("c2b", "Two", off=-0.3), text="Orazio Gentileschi", sub="1563–1639 · DRAWN BY VAN DYCK")
ov("label", A("c2b", "Two", off=0.3), A("c2b", end=True, off=0.6), text="CARAVAGGIO · ST PETER")
ov("label", A("c2c", off=0.4), A("c2c", end=True, off=0.6), text="A PAINTING BY TASSI")
ov("quote", A("c2i", "This", off=-0.2), A("c2i", end=True, off=1.0), text="This is the ring that you give me and these are your promises.",
   sub="ARTEMISIA TO TASSI · TRIAL, 1612")
ov("label", A("c3a", off=0.4), A("c3a", end=True, off=0.6), text="HER FIRST JUDITH · NAPLES")
ov("label", A("c3d", off=0.4), A("c3d", "She", off=-0.3), text="CARAVAGGIO · ROME, c. 1599")
ov("lower", A("c3f", "She", 2, off=0.4), A("c3f", "And", 2, off=-0.3), text="Galileo Galilei", sub="1564–1642 · BY JUSTUS SUSTERMANS")
ov("lower", A("c3g", off=0.4), A("c3g", end=True, off=1.0), text="Cosimo II de' Medici", sub="GRAND DUKE OF TUSCANY · 1609–1621")
ov("credit", A("c4c", "An", off=0.2), A("c4c", end=True, off=0.6), text="Photo: Sailko, CC BY 3.0")
ov("label", A("c5a", off=0.4), A("c5a", "By", off=-0.3), text="JUDITH · PALAZZO PITTI")
ov("label", A("c5a", "By", off=0.3), A("c5a", end=True, off=0.6), text="JUDITH · DETROIT")
ov("quote", A("c5d", "I", off=-0.2), A("c5d", end=True, off=1.0), text="I will show Your Illustrious Lordship what a woman can do.",
   sub="ARTEMISIA GENTILESCHI · LETTER, 1649")
ov("end", A("c5g", end=True, off=5.6), A("c5g", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; Italian Baroque music
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_summer.ogg": "File:The Modena Chamber Orchestra - Vivaldi's Summer, RV 315 - II. Adagio.ogg",
      "m_miserere.ogg": "File:Allegri - Miserere Mei, Deus - Ensamble Escénico Vocal (audio).ogg",
      "m_ninfa.ogg": "File:Monteverdi - Lamento della Ninfa.ogg",
      "m_combatt.ogg": "File:Monteverdi - Combattimento - Battle music.ogg",
      "m_winter.ogg": "File:The Modena Chamber Orchestra - Vivaldi's Winter, RV 297 - III. Allegro.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (10 Dec 2026), Italian Baroque: Vivaldi's Summer adagio (uneasy, with its storm bursts; the first burst lands near "
                 "the idea, c1g) for the cold open and the looking; Allegri's Miserere, the Roman chant, for the rape and the trial; "
                 "Monteverdi's Lamento della Ninfa (a woman's lament, 1638) for the first Judith and Florence; the battle music of his "
                 "Combattimento (1624: a knight kills a woman warrior) for the court, the money and the lost name; Vivaldi's Winter finale "
                 "for the letters and the ending, its last loud pages set under the closing frame and the end screen. Loudness in "
                 "10-s windows: Summer −17…−46 (+6), Miserere −11…−41 (−4), Ninfa −20…−52 (+4, from 95 s), Combattimento −17…−35, "
                 "Winter −16…−45 (from 73 s, fades over its last 8 s).",
 "tracks": [
  T("m_summer.ogg", 0, A("c2a", off=1.5), "Vivaldi, Summer RV 315, II. Adagio · The Modena Chamber Orchestra (Musopen), public domain", start=0.43, gain_db=6, fade_in=0.1),
  T("m_miserere.ogg", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), "Allegri, Miserere mei, Deus · Ensamble Escénico Vocal, CC BY 3.0", start=0.2, gain_db=-4),
  T("m_ninfa.ogg", A("c2l", end=True, off=-0.5), A("c4a", off=1.5), "Monteverdi, Lamento della Ninfa · recording by Commons user Trisdee, CC BY 2.5", start=95.0, gain_db=4),
  T("m_combatt.ogg", A("c3g", end=True, off=-0.5), A("c5a", off=1.5), "Monteverdi, Il combattimento di Tancredi e Clorinda (battle music) · recording by Commons user Trisdee, CC BY 2.5", start=0.0),
  T("m_winter.ogg", A("c4i", end=True, off=-0.5), None, "Vivaldi, Winter RV 297, III. Allegro · The Modena Chamber Orchestra (Musopen), public domain", start=73.0, fade_out=8.0),
 ],
 "drops": [[A("c1g", off=-0.9), A("c1g")], [A("c4h", "As", off=-0.9), A("c4h", "As")], [A("c5f", off=-0.9), A("c5f")]],
})
