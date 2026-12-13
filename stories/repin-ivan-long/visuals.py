# Visual plan for the long video of 19 Dec 2026 (E4 arm B): Repin's Ivan the Terrible and His Son Ivan (State Tretyakov Gallery, Moscow).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope.
P = lambda **kw: kw
IV = "File:Répine Ivan le Terrible et son fils Ivan principale version 1883 - 1885.jpg"
IM.update({
 # the main canvas (2992 × 2328, the best full scan on Commons), and the gallery's own 2018 photograph of the faces (2448 × 3264,
 # taken after the pole attack: sharp up top, the losses in the son's robe below) for the close-ups of the eyes and the wound
 "ivan": P(file="src/ivan.jpg", commons=IV, depth=True, long=3840,
     points={"eyes": [0.505, 0.30], "faces": [0.51, 0.35], "wound": [0.535, 0.35], "son": [0.505, 0.41], "pair": [0.55, 0.5],
             "floorhand": [0.63, 0.70], "floor": [0.55, 0.8], "staff": [0.65, 0.92], "chair": [0.12, 0.47], "center": [0.5, 0.5]}),
 "damage": P(file="src/damage.jpg", commons="File:Ivan the Terrible killing his son 2018 vandalism damage.jpg", long=3264,
     points={"ieyes": [0.42, 0.1], "iface": [0.4, 0.13], "wound": [0.6, 0.25], "blood": [0.6, 0.33], "son": [0.5, 0.33],
             "faces": [0.48, 0.22], "tear": [0.6, 0.8], "center": [0.5, 0.5]}),
 "gallery": P(file="src/gallery.jpg", commons="File:Moscou, galerie Tretiakov Ivan le Terrible et son fils, par Ilya Repine.jpg",
     points={"center": [0.5, 0.5], "faces": [0.5, 0.35]}),
 "slashed": P(file="src/slashed.jpg", commons="File:Ivan the Terrible & son - destroyed.jpg", points={"center": [0.5, 0.42]}),
 "sketch82": P(file="src/sketch82.jpg", commons="File:Ivan the Terrible killing his son (sketch, 1882, GRM).jpg", points={"center": [0.5, 0.45]}),
 "sketch": P(file="src/sketch.jpg", commons="File:Répine Ivan le Terrible et son fils Ivan esquisse sur toile 1882-1899.jpg",
     points={"figures": [0.66, 0.5], "center": [0.5, 0.5]}),
 "garshin": P(file="src/garshin.jpg", commons="File:Vsevolod Mikhailovich Garshin (1855–1888) MET DT2556.jpg", long=3722,
     points={"face": [0.56, 0.2], "body": [0.58, 0.27]}),
 "garshin83": P(file="src/garshin83.jpg", commons="File:Garshin by Repin 1883.jpg", points={"face": [0.55, 0.33], "body": [0.55, 0.36]}),
 "myas83": P(file="src/myas83.jpg", commons="File:Myasoyedov by Repin 1883.jpg", points={"face": [0.6, 0.42], "body": [0.55, 0.42]}),
 "boots": P(file="src/boots.jpg", commons="File:Tsarevich's boots by Repin.jpg", points={"center": [0.5, 0.5]}),
 "interior": P(file="src/interior.jpg", commons="File:Interior by Repin (1883, GTG).jpg", points={"center": [0.5, 0.5]}),
 "alex3": P(file="src/alex3.jpg", commons="File:Kramskoy Alexander III.jpg", points={"face": [0.5, 0.2], "body": [0.5, 0.27]}),
 "bomb": P(file="src/bomb.jpg", commons="File:The assassination of Alexander II of Russia on March 1 1881.jpg", long=3840,
     points={"blast": [0.45, 0.25], "center": [0.5, 0.4]}),
 "rimsky": P(file="src/rimsky.jpg", commons="File:Walentin Alexandrowitsch Serow 004.jpg", points={"face": [0.6, 0.33], "center": [0.55, 0.4]}),
 "repin": P(file="src/repin.jpg", commons="File:1915 Repin Selbstportrait Nationalgalerie Prag anagoria.jpg", long=3840,
     points={"face": [0.4, 0.14], "body": [0.42, 0.25]}),
 "fyodor": P(file="src/fyodor.jpg", commons="File:Feodor I of Russia (parsuna, 1630s, Moscow History museum).jpg", points={"face": [0.5, 0.42], "body": [0.5, 0.45]}),
})

# ---------------------------------------------------------------- shots
# cold open: the tsar's eyes first (colour, close), the reveal of the whole canvas on "killed", the faces, the knife, the question
sh(0, "ivan", "eyes@2.6", "eyes@2.7")   # the lead: 3 s of music on his eyes
sh(A("cold1", "killed", off=-0.1), "ivan", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("cold2"), "ivan", "pair@1.5", "pair@1.6", fade=0.8)
sh(A("cold2", "slashed", off=-0.1), "slashed", "center@0.66", "center@0.68", frame=True, gray=1, fade=0.8)
sh(A("cold3"), "damage", "faces@1.15", "faces@1.25", fade=0.8)
sh(A("cold3", end=True, off=0.1), "ivan", "whole@1.0", "whole@1.03", kind="image", dim=0.3, fade=1.2)
# I. Look at His Eyes
sh(A("c1a"), "damage", "ieyes@1.55", "ieyes@1.65", fade=1.2)
sh(A("c1a", "They", 2, off=-0.1), "damage", "iface@1.3", "iface@1.4", fade=1.0)
sh(A("c1b"), "ivan", "pair@1.5", "pair@1.6", fade=1.0)
sh(A("c1b", "The", off=-0.1), "damage", "wound@1.45", "wound@1.55", fade=1.0)
sh(A("c1c"), "damage", "blood@1.6", "blood@1.7", fade=1.0)
sh(A("c1d"), "ivan", "floor@1.5", "floor@1.6", fade=1.0)
sh(A("c1d", "And", off=-0.1), "ivan", "staff@1.8", "staff@1.9", fade=1.0)
sh(A("c1e"), "sketch82", "center@0.72", "center@0.74", frame=True, gray=0.4, fade=1.0)
sh(A("c1f"), "damage", "son@1.4", "son@1.5", fade=1.0)
sh(A("c1f", "One", off=-0.1), "ivan", "floorhand@1.9", "floorhand@2.0", fade=1.0)
sh(A("c1i"), "ivan", "pair@1.3", "pair@1.4", fade=1.0)
sh(A("c1i", "His", 2, off=-0.1), "ivan", "faces@1.9", "faces@2.05", fade=1.0)
# II. A Bloody Year: the painter, 1881, 1581, the dynasty, the fear, the sitters
sh(A("c2a"), "repin", "body@0.62", "body@0.64", frame=True, fade=1.2)
sh(A("c2b"), "bomb", "center@1.0", "center@1.06", kind="image", gray=1, dim=0.25, fade=1.0)
sh(A("c2c"), "rimsky", "center@1.0", "face@1.1", gray=0.3, fade=1.0)
sh(A("c2c", "He", off=-0.1), "sketch", "center@1.0", "figures@1.1", gray=0.5, dim=-0.3, fade=1.0)
sh(A("c2c", "He", 2, off=-0.1), "ivan", "eyes@2.0", "eyes@2.1", gray=0.5, fade=1.0)
sh(A("c2d"), "sketch", "figures@1.2", "figures@1.3", gray=0.6, dim=-0.3, fade=1.0)
sh(A("c2d", "young", off=-0.5), "damage", "son@1.3", "son@1.4", gray=0.4, fade=1.0)
sh(A("c2e"), "interior", "center@0.78", "center@0.8", frame=True, gray=0.5, fade=1.0)
sh(A("c2e", "Historians", off=-0.1), "ivan", "whole@1.0", "whole@1.04", kind="image", gray=0.6, fade=1.0)
sh(A("c2f"), "fyodor", "body@0.62", "body@0.64", frame=True, gray=0.5, fade=1.0)
sh(A("c2f", "When", off=-0.1), "ivan", "chair@1.5", "chair@1.6", gray=0.4, fade=1.0)
sh(A("c2g"), "ivan", "eyes@2.2", "eyes@2.32", fade=1.0)
sh(A("c2h"), "boots", "center@0.8", "center@0.82", frame=True, fade=1.0)
sh(A("c2i"), "myas83", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c2i", "a", 1, off=-0.1), "garshin", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c2i", "Garshin", 2, off=-0.1), "damage", "son@1.5", "son@1.6", fade=1.0)
# III. Banned by a Tsar: the turn
sh(A("c3a"), "gallery", "center@1.0", "center@1.05", kind="image", gray=0.4, fade=1.2)
sh(A("c3b"), "alex3", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c3b", "Remember", off=-0.1), "bomb", "blast@1.15", "blast@1.25", kind="image", gray=1, dim=0.25, fade=1.0)
sh(A("c3d"), "ivan", "pair@1.2", "pair@1.3", gray=0.5, fade=1.0)
sh(A("c3d", "It", 2, off=-0.1), "ivan", "whole@1.0", "whole@1.04", kind="image", gray=0.5, dim=0.2, fade=1.0)
sh(A("c3e"), "damage", "ieyes@1.4", "ieyes@1.52", fade=1.0)
sh(A("c3f"), "ivan", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
# IV. Enough Blood: the knife, the letter, the pole; the answer and the circle back
sh(A("c4a"), "damage", "faces@1.2", "faces@1.3", fade=1.2)
sh(A("c4a", "Three", off=-0.1), "slashed", "center@0.72", "center@0.74", frame=True, gray=1, fade=1.0)
sh(A("c4c"), "ivan", "whole@1.0", "whole@1.04", kind="image", gray=0.6, dim=0.2, fade=1.0)
sh(A("c4c", "And", off=-0.1), "repin", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4d"), "ivan", "pair@1.3", "pair@1.4", fade=1.0)
sh(A("c4d", "They", off=-0.1), "damage", "son@1.3", "son@1.4", fade=1.0)
sh(A("c4d", "The", off=-0.1), "gallery", "center@1.0", "center@1.04", kind="image", fade=1.0)
sh(A("c4e"), "damage", "center@1.0", "tear@1.1", fade=1.0)
sh(A("c4e", "In", 2, off=-0.1), "damage", "tear@1.15", "tear@1.25", fade=1.0)
sh(A("c4f"), "ivan", "faces@1.6", "faces@1.7", fade=1.0)
sh(A("c4f", "Not", off=-0.1), "ivan", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("c4f", "A", 3, off=-0.1), "ivan", "faces@1.8", "faces@1.9", fade=1.0)
sh(A("c4g"), "damage", "ieyes@1.5", "ieyes@1.62", fade=1.0)
sh(A("c4g", "The", off=-0.1), "ivan", "eyes@2.4", "eyes@2.52", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c4g", end=True, off=0.3), "ivan", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold3", "c1a", "I", "Look at His Eyes"), ("c1i", "c2a", "II", "A Bloody Year"), ("c2i", "c3a", "III", "Banned by a Tsar"),
      ("c3f", "c4a", "IV", "Enough Blood")]
ov("title", A("cold3", end=True, off=0.2), A("cold3", end=True, off=2.4), kicker="ILYA REPIN · 1885", text="Ivan and His Son")
CHAT = lambda prev: 3.2 if prev == "cold3" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("c1e", off=0.3), A("c1e", end=True, off=0.2), text="FIRST SKETCH · 1882")
ov("lower", A("c2a", off=0.6), A("c2a", end=True, off=0.3), text="Ilya Repin", sub="SELF-PORTRAIT · 1915")
ov("label", A("c2c", off=0.3), A("c2c", "He", off=-0.3), text="RIMSKY-KORSAKOV BY SEROV")
ov("label", A("c2f", off=0.3), A("c2f", "When", off=-0.3), text="TSAR FYODOR I")
ov("lower", A("c2i", off=0.3), A("c2i", "a", 1, off=-0.3), text="Grigory Myasoyedov", sub="REPIN'S STUDY FOR THE TSAR · 1883")
ov("lower", A("c2i", "a", 1, off=0.3), A("c2i", "Garshin", 2, off=-0.3), text="Vsevolod Garshin", sub="BY REPIN · 1884 · THE MET")
ov("lower", A("c3b", off=0.4), A("c3b", "Remember", off=-0.3), text="Alexander III", sub="BY IVAN KRAMSKOI · 1886")
ov("end", A("c4g", end=True, off=5.6), A("c4g", end=True, off=25.6), kicker="NEXT", text="")
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]

# ---------------------------------------------------------------- music (Musopen recordings; composers d. before 1956)
CM = {"m_path1.ogg": "File:Tchaikovsky, Symphony No. 6 In B Minor, Op. 74, 'Pathetique' - I. Adagio, Allegro Non Troppo.ogg",
      "m_catacombae.ogg": "File:Modest Mussorgsky - pictures at an exhibition - viii. catacombae. sepulcrum romanum - largo.ogg",
      "m_easter.flac": "File:Rimsky Korsakov - Russian Easter Festival Overture, Op. 36 (Musopen Symphony).flac",
      "m_path4.ogg": "File:Tchaikovsky, Symphony No. 6 in B minor, Op. 74, 'Pathetique' - IV. Finale Adagio lamentoso.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (13 Dec 2026): the Pathétique's dark Adagio opening (Tchaikovsky, 1893) under the cold open and the looking; "
                 "Mussorgsky's Catacombae (Pictures at an Exhibition, 1874) for 1881 and 1581, the bloody year and the old crime; "
                 "Rimsky-Korsakov's Russian Easter Overture (Orthodox chant themes, 1888) for the ban; the Pathétique's lamenting finale for the "
                 "attacks and the answer, started at 166 s so its climax (≈255–275 s in the file, -20 dB RMS in 5-s windows) lands on the closing "
                 "frame. Measured: the recordings sit around -35 dB RMS, Catacombae around -20 dB, hence the gains.",
 "tracks": [
  T("m_path1.ogg", 0, A("c2a", off=1.5), "Tchaikovsky, Symphony No. 6 'Pathétique', I · Musopen (CC0)", start=0.87, gain_db=8, fade_in=0.1),
  T("m_catacombae.ogg", A("c1i", end=True, off=-0.5), A("c3a", off=1.5), "Mussorgsky, Pictures at an Exhibition: Catacombae · Musopen", start=0.0, gain_db=-6),
  T("m_easter.flac", A("c2i", end=True, off=-0.5), A("c4a", off=1.5), "Rimsky-Korsakov, Russian Easter Festival Overture · Musopen Symphony", start=0.25, gain_db=6),
  T("m_path4.ogg", A("c3f", end=True, off=-0.5), None, "Tchaikovsky, Symphony No. 6 'Pathétique', IV · Musopen (CC0)", start=166.0, gain_db=4, fade_out=8.0),
 ],
 "drops": [[A("cold3", off=-0.9), A("cold3")], [A("c1i", off=-0.9), A("c1i")], [A("c3d", off=-0.9), A("c3d")], [A("c4f", "Not", off=-0.9), A("c4f", "Not")]],
})
