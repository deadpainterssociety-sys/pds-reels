# Visual plan for the long video of 3 Dec 2026: Caravaggio's Death of the Virgin (Louvre). Executed by plan.py: A, sh, ov, IM,
# MUSIC, SFX are in scope. Guided looking is the spine (chapter I and the circle in V stay on the painting); calm cuts, soft
# sounds, bare-minimum text (Gigi, 28 Nov 2026), no date cards. Points found by looking (pipeline/grid.py).
P = lambda **kw: kw
IM.update({
 "virgin": P(file="src/virgin.jpg", commons="File:Death of the Virgin-Caravaggio (1606).jpg", depth=True, long=3840,
     points={"face": [0.80, 0.61], "halo": [0.815, 0.60], "arm": [0.90, 0.675], "hand": [0.91, 0.695], "belly": [0.63, 0.645],
             "body": [0.70, 0.645], "touch": [0.55, 0.625], "magd": [0.70, 0.74], "magdbody": [0.75, 0.80], "basin": [0.33, 0.95],
             "weeper": [0.63, 0.49], "oldman": [0.45, 0.45], "baldleft": [0.26, 0.46], "john": [0.37, 0.60], "green": [0.80, 0.44],
             "heads": [0.14, 0.42], "feet": [0.24, 0.70], "afeet": [0.46, 0.845], "lfoot": [0.13, 0.94], "curtain": [0.55, 0.15], "beam": [0.5, 0.05],
             "mourners": [0.50, 0.50], "bed": [0.66, 0.66], "lower": [0.55, 0.72], "center": [0.5, 0.55], "upper": [0.5, 0.42]}),
 "magd": P(file="src/magd.jpg", commons="File:Death of the Virgin-Caravaggio (1606) (focus on Magdalena).jpg",
     points={"head": [0.45, 0.17], "lap": [0.45, 0.55], "center": [0.5, 0.45]}),
 "leoni": P(file="src/leoni.jpg", commons="File:Ritratto di Caravaggio (Ottavio Leoni).jpg", points={"face": [0.48, 0.32], "body": [0.5, 0.42]}),
 "church": P(file="src/church.png", commons="File:Chiesa di Santa Maria della Scala dei PP Carmelitani Scalzi nella regione di Trastevere by Giovanni Battista Falda (1667-1669).png",
     points={"facade": [0.68, 0.48], "center": [0.5, 0.5], "caption": [0.5, 0.9]}),
 "saraceni": P(file="src/saraceni.jpg", commons="File:Carlo Saraceni - Mort de la Vierge.jpg",
     points={"mary": [0.40, 0.45], "hands": [0.40, 0.50], "angels": [0.45, 0.13], "center": [0.5, 0.45]}),
 "loreto": P(file="src/loreto.jpg", commons="File:Madonna di Loreto-Caravaggio (c.1604-6).jpg", depth=True,
     points={"madonna": [0.32, 0.19], "feet": [0.70, 0.93], "pilgrims": [0.62, 0.62], "center": [0.5, 0.5]}),
 "palaf": P(file="src/palaf.jpg", commons="File:Madonna and Child with St. Anne-Caravaggio (c. 1605-6).jpg", depth=True,
     points={"madonna": [0.43, 0.40], "anne": [0.69, 0.26], "center": [0.5, 0.48]}),
 "baglione": P(file="src/baglione.jpg", commons="File:Portret van Giovanni Baglioni Eques Joannes Balionus Romanus pictor (titel op object), RP-P-1907-235.jpg",
     points={"face": [0.48, 0.33], "body": [0.5, 0.45]}),
 "bellori": P(file="src/bellori.jpg", commons="File:Carlo Maratta - Portrait of Giovan Pietro Bellori.jpg", points={"face": [0.40, 0.26], "body": [0.5, 0.45], "book": [0.62, 0.86]}),
 "rubens": P(file="src/rubens.jpg", commons="File:Rubens self portrait.jpg", points={"face": [0.55, 0.40], "body": [0.5, 0.48]}),
 "gonzaga": P(file="src/gonzaga.jpg", commons="File:Frans Pourbus (II) - Portrait of Vincenzo Gonzaga, Duke of Mantua.jpg", points={"face": [0.52, 0.30], "body": [0.52, 0.45]}),
 "goliath": P(file="src/goliath.jpg", commons="File:David with the Head of Goliath-Caravaggio (1610).jpg", depth=True, points={"sword": [0.22, 0.82], "head": [0.72, 0.85], "david": [0.45, 0.2]}),
 "charles": P(file="src/charles.jpg", commons="File:Sir Anthony Van Dyck - Charles I (1600-49) - Google Art Project.jpg",
     points={"left": [0.25, 0.33], "mid": [0.52, 0.30], "right": [0.80, 0.33], "center": [0.5, 0.42]}),
 "jabach": P(file="src/jabach.jpg", commons="File:Everhard Jabach (1618–1695) and His Family MET DP352819.jpg", points={"face": [0.42, 0.38], "family": [0.58, 0.52]}),
 "louis": P(file="src/louis.jpg", commons="File:Rigaud Hyacinthe - Louis XIV, roi de France.jpg", points={"face": [0.29, 0.21], "body": [0.42, 0.45]}),
 "saraceni1": P(file="src/saraceni1.jpg", commons="File:The Dormition of the Virgin - MET DP-18895-001.jpg", points={"mary": [0.52, 0.28], "center": [0.5, 0.5]}),
 "galerie": P(file="src/galerie.jpg", commons="File:Grande Galerie Louvre by Thomas Allom.jpg", points={"center": [0.5, 0.55], "far": [0.5, 0.45]}),
})

# ---------------------------------------------------------------- shots (about one per phrase group; slow moves)
# cold open: her face first (colour, close), the reveal on "dead", the room, the refusal, the rumour, the buyers
sh(A("cold1"), "virgin", "face@2.6", "face@2.45")
sh(A("cold1", "dead", off=-0.1), "virgin", "center@1.0", "center@1.04", hit="big", dolly=[0, 0.03])
sh(A("cold2", "Just", off=-0.1), "virgin", "belly@1.8", "belly@1.95", fade=0.6)
sh(A("cold2", "with", off=-0.1), "virgin", "basin@2.2", "basin@2.35", dim=-0.2, fade=0.5)
sh(A("cold3"), "virgin", "mourners@1.5", "mourners@1.6", fade=0.6)
sh(A("cold3", "refused", off=-0.1), "church", "facade@1.0", "facade@1.08", gray=1, dim=0.3, fade=0.5)
sh(A("cold4"), "virgin", "face@2.0", "face@2.15", fade=0.8)
sh(A("cold5"), "gonzaga", "face@1.3", "face@1.4", fade=0.5)
sh(A("cold5", "two", off=-0.1), "charles", "center@1.0", "mid@1.1", fade=0.5)
sh(A("cold5", "banker", off=-0.1), "jabach", "face@1.6", "face@1.7", fade=0.5)
sh(A("cold5", "all", off=-0.1), "virgin", "center@1.0", "center@1.05", dim=0.3, fade=1.2)
# I. Look at Her: the guided looking, from harmless to hardest
sh(A("c1a"), "virgin", "upper@1.0", "upper@1.06", fade=1.0)
sh(A("c1b"), "virgin", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c1b", "she", off=-0.1), "virgin", "bed@1.6", "bed@1.7", fade=0.8)
sh(A("c1c"), "virgin", "face@3.0", "face@3.2", fade=0.8)
sh(A("c1c", "This", off=-0.1), "virgin", "face@3.6", "face@3.75", fade=0.6)
sh(A("c1d"), "virgin", "arm@2.6", "hand@2.8", fade=0.8)
sh(A("c1e"), "virgin", "belly@2.2", "belly@2.35", fade=0.8)
sh(A("c1e", "Now", off=-0.1), "virgin", "feet@2.2", "feet@2.35", dim=-0.25, fade=0.8)
sh(A("c1f"), "virgin", "body@1.6", "body@1.7", fade=0.8)
sh(A("c1f", "Look", off=-0.1), "virgin", "halo@3.4", "halo@3.6", fade=0.6)
sh(A("c1g"), "virgin", "weeper@2.4", "weeper@2.55", fade=0.8)
sh(A("c1g", "press", off=-0.1), "virgin", "john@2.4", "john@2.55", fade=0.6)
sh(A("c1g", "In", off=-0.1), "magd", "head@1.3", "lap@1.25", fade=0.8)
sh(A("c1h"), "virgin", "basin@2.6", "basin@2.8", dim=-0.2, fade=0.8)
sh(A("c1h", "Nothing", off=-0.1), "virgin", "lower@1.3", "lower@1.4", fade=0.8)
sh(A("c1i"), "virgin", "center@1.0", "center@1.04", fade=1.0)
sh(A("c1i", "and", off=-0.1), "virgin", "mourners@1.3", "mourners@1.4", fade=0.8)
sh(A("c1i", "If", off=-0.1), "virgin", "face@2.2", "face@2.35", fade=0.8)
# II. Rome, 1606: the painter, briefly and only what serves the idea
sh(A("c2a"), "leoni", "body@0.62", "body@0.64", frame=True, dim=0.5, fade=1.0)
sh(A("c2b"), "goliath", "sword@1.5", "sword@1.6", fade=0.8)
sh(A("c2b", "once", off=-0.1), "leoni", "face@1.3", "face@1.4", gray=0.5, fade=0.6)
sh(A("c2c"), "loreto", "center@1.0", "pilgrims@1.1", fade=1.0)
sh(A("c2c", "with", off=-0.1), "loreto", "feet@2.0", "feet@2.15", fade=0.6)
sh(A("c2d", "another", off=-0.1), "palaf", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2d", "Eight", off=-0.1), "palaf", "anne@1.6", "anne@1.7", gray=0.5, fade=0.6)
sh(A("c2e"), "palaf", "madonna@1.8", "madonna@1.95", fade=0.8)
sh(A("c2e", "A", 2, off=-0.1), "palaf", "madonna@2.4", "madonna@2.5", gray=0.6, fade=0.8)
sh(A("c2f"), "leoni", "face@1.3", "face@1.4", gray=1, fade=0.8)
sh(A("c2f", "and", off=-0.1), "leoni", "body@0.62", "body@0.64", frame=True, gray=1, dim=0.2, fade=0.6)
# III. Sent Back
sh(A("c3a"), "church", "center@1.0", "facade@1.15", dim=0.5, fade=1.0)
sh(A("c3b", "Discalced", 2, off=-0.1), "virgin", "lfoot@2.2", "lfoot@2.35", dim=-0.2, fade=0.8)
sh(A("c3b", "And", off=-0.1), "virgin", "feet@2.4", "feet@2.55", dim=-0.25, fade=0.6)
sh(A("c3c"), "virgin", "center@1.0", "center@1.05", gray=0.7, fade=1.0)
sh(A("c3c", "But", off=-0.1), "virgin", "mourners@1.25", "mourners@1.32", gray=0.7, fade=0.8)
sh(A("c3d"), "virgin", "touch@2.0", "touch@2.1", gray=0.5, fade=0.8)
sh(A("c3d", "Years", off=-0.1), "virgin", "face@2.8", "face@2.95", gray=0.3, fade=0.8)
sh(A("c3e"), "baglione", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c3e", "wrote", off=-0.1), "virgin", "belly@1.9", "lower@1.8", fade=0.8)
sh(A("c3f"), "bellori", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c3f", "said", off=-0.1), "virgin", "face@2.4", "face@2.55", fade=0.8)
sh(A("c3g"), "virgin", "hand@2.4", "hand@2.55", gray=0.4, dim=0.15, fade=1.0)
sh(A("c3g", "Historians", off=-0.1), "virgin", "mourners@1.3", "mourners@1.38", gray=0.5, fade=0.8)
sh(A("c3g", "But", off=-0.1), "virgin", "face@2.2", "face@2.4", fade=0.8)
sh(A("c3h"), "leoni", "face@1.4", "face@1.5", gray=1, fade=1.0)
sh(A("c3h", "He", 2, off=-0.1), "leoni", "body@0.62", "body@0.64", frame=True, gray=1, dim=0.2, fade=0.6)
sh(A("c3i"), "virgin", "face@1.6", "face@1.7", dim=0.25, fade=1.2)
# IV. A Prince's Prize
sh(A("c4a"), "virgin", "upper@1.1", "upper@1.15", fade=1.0)
sh(A("c4a", "Peter", off=-0.1), "rubens", "face@1.2", "face@1.3", fade=0.6)
sh(A("c4b", "And", off=-0.1), "gonzaga", "face@1.4", "face@1.5", fade=0.8)
sh(A("c4b", "It", off=-0.1), "gonzaga", "body@1.1", "body@1.2", fade=0.6)
sh(A("c4c"), "virgin", "center@1.0", "center@1.05", fade=1.0)
sh(A("c4c", "the", 3, off=-0.1), "virgin", "body@1.4", "body@1.5", fade=0.8)
sh(A("c4c", "And", off=-0.1), "virgin", "mourners@1.2", "mourners@1.3", fade=0.6)
sh(A("c4d"), "virgin", "face@2.4", "face@2.55", fade=0.8)
sh(A("c4d", "Perfect", off=-0.1), "virgin", "curtain@1.3", "curtain@1.4", fade=0.5)
sh(A("c4e"), "gonzaga", "face@1.6", "face@1.7", gray=0.5, fade=1.0)
sh(A("c4e", "King", off=-0.1), "charles", "center@1.0", "center@1.06", fade=0.8)
sh(A("c4e", "When", off=-0.1), "charles", "mid@1.6", "mid@1.7", gray=0.7, fade=0.6)
sh(A("c4e", "the", 3, off=-0.1), "jabach", "family@1.0", "face@1.3", fade=0.8)
sh(A("c4f"), "jabach", "face@1.6", "face@1.7", fade=0.8)
sh(A("c4f", "Louis", off=-0.1), "louis", "body@0.62", "body@0.64", frame=True, fade=0.8)
sh(A("c4f", "Sun", off=-0.1), "louis", "face@1.5", "face@1.6", fade=0.6)
# V. The Other Virgin: the comparison, the answer, the circle back to her face
sh(A("c5a"), "church", "facade@1.2", "facade@1.28", gray=0.6, dim=0.5, fade=1.0)
sh(A("c5a", "Carlo", off=-0.1), "saraceni1", "center@0.62", "center@0.64", frame=True, fade=0.8)
sh(A("c5a", "His", off=-0.1), "saraceni1", "mary@1.3", "mary@1.4", fade=0.6)
sh(A("c5b"), "saraceni", "center@0.62", "center@0.64", frame=True, fade=0.8)
sh(A("c5b", "Look", off=-0.1), "virgin", kind="pair", img2="saraceni", labels=["CARAVAGGIO", "SARACENI"], fade=0.8)
sh(A("c5b", "Her", off=-0.1), "saraceni", "mary@1.6", "mary@1.7", fade=0.6)
sh(A("c5b", "Above", off=-0.1), "saraceni", "angels@1.4", "angels@1.5", fade=0.6)
sh(A("c5b", "Nobody", off=-0.1), "saraceni", "center@1.0", "center@1.05", fade=0.6)
sh(A("c5c", "It", off=-0.1), "virgin", "face@2.0", "face@2.15", fade=1.0)
sh(A("c5d"), "virgin", "body@1.5", "body@1.6", fade=0.8)
sh(A("c5d", "One", off=-0.1), "virgin", "hand@2.0", "hand@2.1", fade=0.8)
sh(A("c5d", "They", off=-0.1), "virgin", "center@1.0", "center@1.04", hit="big")
sh(A("c5e"), "virgin", "bed@1.5", "bed@1.6", fade=1.0)
sh(A("c5e", "same", 2, off=-0.1), "virgin", "basin@2.2", "basin@2.35", dim=-0.2, fade=0.5)
sh(A("c5e", "same", 3, off=-0.1), "virgin", "weeper@2.2", "weeper@2.35", fade=0.5)
sh(A("c5f"), "virgin", "magd@1.8", "magd@1.9", fade=1.0)
sh(A("c5f", "Four", off=-0.1), "galerie", "far@1.0", "far@1.08", gray=0.3, dim=0.55, fade=1.0)
sh(A("c5f", "she", off=-0.1), "virgin", "face@2.6", "face@2.45", fade=1.2)
sh(A("ending"), "virgin", "center@1.0", "center@1.04", fade=1.2)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards)
CH = [("cold5", "c1a", "I", "Look at Her"), ("c1h", "c2a", "II", "Rome, 1606"), ("c2f", "c3a", "III", "Sent Back"),
      ("c3i", "c4a", "IV", "A Prince's Prize"), ("c4f", "c5a", "V", "The Other Virgin")]
ov("title", A("cold5", "all", off=-0.1), A("cold5", end=True, off=1.2), kicker="CARAVAGGIO · 1601–1606", text="The Death of the Virgin")
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=0.35), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("ring", A("c1e", "Bare", off=-0.2), A("c1e", end=True, off=0.6), point="feet", img="virgin", rx=180, ry=100, rot=0)
ov("ring", A("c1f", "thin", off=-0.2), A("c1f", end=True, off=0.6), point="halo", img="virgin", rx=170, ry=110, rot=0)
ov("ring", A("c1h", "copper", off=-0.1), A("c1h", "Nothing", off=-0.2), point="basin", img="virgin", rx=220, ry=90, rot=0)
ov("label", A("c2b"), A("c2b", "once", off=-0.15), text="DAVID AND GOLIATH · c. 1610")
ov("lower", A("c2a", off=1.7), A("c2a", end=True, off=0.5), text="Caravaggio", sub="1571–1610 · DRAWN BY OTTAVIO LEONI")
ov("label", A("c2c"), A("c2d", "another", off=-0.15), text="MADONNA OF LORETO · ROME")
ov("label", A("c2d", "another"), A("c2e", off=-0.15), text="ST PETER'S · APRIL 1606")
ov("label", A("c3a", off=1.8), A("c3a", end=True, off=0.6), text="SANTA MARIA DELLA SCALA")
ov("quote", A("c3d", "without", off=-0.3), A("c3d", "Years", off=-0.2), text="Without decorum, invention, or cleanliness.",
   sub="GIULIO MANCINI · LETTER TO HIS BROTHER")
ov("quote", A("c3e", "wrote", off=-0.1), A("c3e", end=True, off=1.0), text="With little decorum he made the Madonna swollen, and with bare legs.",
   sub="GIOVANNI BAGLIONE · 1642")
ov("lower", A("c3f", off=0.3), A("c3f", "said", off=-0.15), text="Giovan Pietro Bellori", sub="BIOGRAPHER · BY CARLO MARATTA")
ov("lower", A("c4a", "Peter", off=0.1), A("c4a", end=True, off=0.6), text="Peter Paul Rubens", sub="1577–1640 · SELF-PORTRAIT")
ov("lower", A("c4b", "And", off=0.1), A("c4b", "It", off=-0.15), text="Vincenzo Gonzaga", sub="DUKE OF MANTUA · BY FRANS POURBUS")
ov("label", A("c5a", "Carlo"), A("c5b", off=-0.15), text="SARACENI · FIRST VERSION")
ov("pin", A("ending", off=0.1), A("ending", end=True, off=0.5), text="MUSÉE DU LOUVRE · PARIS · DENON WING")
ov("end", A("ending", end=True, off=1.0), A("ending", end=True, off=21.0), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; sacred music from Rome and Mantua
SFX += [{"at": A(prev, end=True, off=0.35), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_miserere.ogg": "File:Allegri - Miserere Mei, Deus - Ensamble Escénico Vocal (audio).ogg",
      "m_agnus.ogg": "File:Palestrina Agnus Dei from Missa in Festis Apostolorum.ogg",
      "m_aria.ogg": "File:Goldberg Variations 01 Aria.ogg",
      "m_lacrimosa.ogg": "File:W. A. Mozart - Requiem, K. 626 (Bruno Walter, Wiener Philharmoniker, Wiener Staatsopernchor, 1956) - 08. Lacrimosa.ogg",
      "m_passacaglia.ogg": "File:20091104 Awadagin Pratt - Bach's Passacaglia and Fugue in C minor, BWV 582.ogg",
      "m_orfeo.ogg": "File:Orfeo - Toccata.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MIS = "Allegri, Miserere · Ensamble Escénico Vocal, CC BY 3.0"
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (28 Nov 2026): Allegri's Miserere (Rome, the Sistine Chapel) opens on her face; Bach's Goldberg aria under "
                 "the guided looking; Bach's Passacaglia for Caravaggio's Rome; Mozart's Lacrimosa for the refusal and the flight; "
                 "Monteverdi's Orfeo toccata (Mantua, 1607, the duke's own court) for the prince's prize; Palestrina's Agnus Dei for "
                 "the other Virgin; the Miserere's climax returns for the circle and plays out under the end screen.",
 "tracks": [
  T("m_miserere.ogg", 0, A("c1a", off=1.5), MIS, start=0.2, fade_in=0.1),
  T("m_aria.ogg", A("cold5", end=True, off=-0.5), A("c2a", off=1.5), "Bach, Goldberg Variations: Aria · Kimiko Ishizaka, public domain", start=1.75, gain_db=3),
  T("m_passacaglia.ogg", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), "Bach, Passacaglia in C minor, BWV 582 · Awadagin Pratt, public domain", start=60.0, gain_db=0),
  T("m_lacrimosa.ogg", A("c2f", end=True, off=-0.5), A("c4a", off=1.5), "Mozart, Requiem: Lacrimosa · Bruno Walter, Vienna Philharmonic, 1956, public domain", start=14.0, gain_db=-2),
  T("m_orfeo.ogg", A("c3i", end=True, off=-0.5), A("c5a", off=1.5), "Monteverdi, L'Orfeo: Toccata · Trisdee na Patalung, public domain", start=0.0, gain_db=0),
  T("m_agnus.ogg", A("c4f", end=True, off=-0.5), A("c5f", off=1.5), "Palestrina, Missa in festis Apostolorum: Agnus Dei · public domain", start=24.0, gain_db=-1),
  T("m_miserere.ogg", A("c5e", end=True, off=-0.5), None, MIS, start=228.0, gain_db=-1, fade_out=8.0),
 ],
 "drops": [[A("cold1", "And", off=-0.9), A("cold1", "And")], [A("c1i", off=-0.9), A("c1i")], [A("c5d", "They", off=-0.9), A("c5d", "They")]],
})
