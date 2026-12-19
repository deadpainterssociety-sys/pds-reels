# Visual plan for the long video of 26 Dec 2026 (E4 arm B): Leonardo's Lady with an Ermine (Czartoryski Museum, Kraków).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope.
P = lambda **kw: kw
IM.update({
 # the main panel (MNK's own scan, 2936 × 4000) and a 6000 × 8000 crop of the Google Art Project scan for the face close-ups
 "ermine": P(file="src/ermine.jpg", commons="File:Leonardo da Vinci (1452-1519) - Lady with an Ermine – Portrait of Cecilia Gallerani (ca. 1473–1536) - MNK XII-209 - National Museum Kraków.jpg",
     depth=True, long=3840, points={"eyes": [0.59, 0.245], "face": [0.585, 0.29], "bust": [0.56, 0.40], "pair": [0.57, 0.43], "hand": [0.46, 0.70],
                                    "ermhead": [0.585, 0.615], "paw": [0.645, 0.715], "ermbody": [0.53, 0.74], "inscr": [0.17, 0.06],
                                    "back": [0.25, 0.22], "center": [0.5, 0.5]}),
 "head": P(file="src/head.jpg", commons="File:Lady with an Ermine head.jpg", long=3840,
     points={"eyes": [0.71, 0.45], "face": [0.65, 0.52], "mouth": [0.68, 0.62], "center": [0.5, 0.5]}),
 "purity": P(file="src/purity.jpg", commons="File:Leonardo da Vinci - The ermine as a symbol of purity, c1494 - Fitzwilliam Museum.jpg", points={"center": [0.58, 0.5]}),
 "pala": P(file="src/pala.jpg", commons="File:Pala sforzesca.jpg", points={"lud": [0.22, 0.56], "bea": [0.77, 0.58], "couple": [0.5, 0.62], "center": [0.5, 0.5]}),
 "ludovico": P(file="src/ludovico.jpg", commons="File:Ludovico Sforza by G.A. de Predis (Donatus Grammatica).jpg", points={"face": [0.35, 0.25], "body": [0.45, 0.32]}),
 "isabella": P(file="src/isabella.jpg", commons="File:Busto d'Isabella d'Este - Leonardo da Vinci.png", points={"face": [0.62, 0.28], "body": [0.55, 0.30]}),
 "leonardo": P(file="src/leonardo.jpg", commons="File:Leonardo da Vinci - presumed self-portrait - WGA12798.jpg", points={"face": [0.55, 0.38], "body": [0.52, 0.32]}),
 "bellincioni": P(file="src/bellincioni.jpg", commons="File:Bellincioni, Bernardo – Rime, 1493 – BEIC IE5674519.jpg", points={"center": [0.5, 0.42]}),
 "adam": P(file="src/adam.jpg", commons="File:Unknown - Portrait of Prince Adam Jerzy Czartoryski (1770–1861) - MNK XII-A-613 - National Museum Kraków.jpg", points={"face": [0.53, 0.3], "body": [0.5, 0.3]}),
 "wawel40": P(file="src/wawel40.jpg", commons="File:Wehrmacht soldiers with Teutonic banners, Wawel Castle 1940.jpg", points={"banners": [0.5, 0.42], "center": [0.5, 0.6]}),
 "frankwawel": P(file="src/frankwawel.jpg", commons="File:Niemieccy generałowie z wizytą u gubernatra Hansa Franka na Wawelu.jpg", points={"men": [0.55, 0.42], "center": [0.5, 0.45]}),
 "return46": P(file="src/return46.jpg", commons="File:Return of Lady with an Ermine.jpg", points={"painting": [0.5, 0.42], "center": [0.5, 0.5]}),
})

# ---------------------------------------------------------------- shots
# cold open: the ermine's head first (colour, close), the reveal of the whole panel on "pet", the claws, her face, the castle, the hand
sh(0, "ermine", "ermhead@1.9", "ermhead@2.0")   # the lead: 3 s of music on the animal
sh(A("cold1", "pet", off=-0.1), "ermine", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("cold2"), "ermine", "paw@1.8", "paw@1.9", fade=0.8)
sh(A("cold2", "The", off=-0.1), "ermine", "face@1.3", "face@1.4", fade=0.8)
sh(A("cold3", "Hitler's", off=-0.1), "frankwawel", "men@1.0", "men@1.05", kind="image", gray=1, fade=0.8)
sh(A("cold4"), "ermine", "hand@1.5", "hand@1.54", fade=0.8)
sh(A("cold4", end=True, off=0.1), "ermine", "whole@1.0", "whole@1.03", kind="image", dim=0.3, fade=1.2)
# I. Look at Her
sh(A("c1a"), "head", "face@1.0", "face@1.08", fade=1.2)
sh(A("c1a", "She", 2, off=-0.1), "head", "eyes@1.12", "eyes@1.22", fade=1.0)
sh(A("c1b"), "bellincioni", "center@0.72", "center@0.74", frame=True, gray=0.4, dim=0.3, fade=1.0)
sh(A("c1c"), "ermine", "hand@1.5", "hand@1.6", fade=1.0)
sh(A("c1c", "It", off=-0.1), "ermine", "hand@1.65", "hand@1.75", fade=1.0)
sh(A("c1g"), "ermine", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c1g", "A", 1, off=-0.1), "ermine", "pair@1.0", "pair@1.06", fade=1.0)
sh(A("c1d"), "ermine", "ermhead@1.6", "ermhead@1.7", fade=1.0)
sh(A("c1d", "And", off=-0.1), "ermine", "paw@1.9", "paw@2.0", fade=1.0)
sh(A("c1e"), "ermine", "ermbody@1.4", "ermbody@1.5", fade=1.0)
sh(A("c1e", "It", 2, off=-0.1), "ermine", "ermhead@1.8", "ermhead@1.9", fade=1.0)
# II. The Duke's Girl: Leonardo, Ludovico, Cecilia, the wedding, the letter
sh(A("c2a"), "leonardo", "body@0.62", "body@0.64", frame=True, gray=0.3, fade=1.2)
sh(A("c2a", "man", off=-0.3), "ludovico", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c2a", "And", off=-0.1), "ermine", "bust@1.2", "bust@1.3", fade=1.0)
sh(A("c2b"), "head", "face@1.0", "face@1.08", fade=1.0)
sh(A("c2b", "Not", off=-0.1), "head", "face@1.1", "face@1.17", gray=0.4, fade=1.0)
sh(A("c2c"), "pala", "couple@1.0", "couple@1.05", kind="image", fade=1.0)
sh(A("c2c", "That", off=-0.1), "ermine", "pair@1.0", "pair@1.06", fade=1.0)
sh(A("c2c", "And", 1, off=-0.1), "ermine", "whole@1.0", "whole@1.04", kind="image", gray=0.5, dim=0.2, fade=1.0)
sh(A("c2d"), "isabella", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c2d", "She", off=-0.1), "ermine", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c2e"), "head", "face@1.05", "face@1.12", fade=1.0)
sh(A("c2f"), "head", "eyes@1.15", "eyes@1.24", fade=1.0)
# III. Hitler's Lawyer: the prince, the black background and the wrong name, the war, Frank, the return
sh(A("c3a"), "adam", "body@0.62", "body@0.64", frame=True, fade=1.2)
sh(A("c3a2"), "ermine", "back@1.1", "back@1.2", fade=1.0)
sh(A("c3a2", "And", off=-0.1), "ermine", "inscr@1.5", "inscr@1.6", fade=1.0)
sh(A("c3b"), "wawel40", "banners@1.0", "banners@1.05", kind="image", gray=1, fade=1.0)
sh(A("c3b", "The", 4, off=-0.1), "ermine", "whole@1.0", "whole@1.04", kind="image", gray=0.6, dim=0.2, fade=1.0)
sh(A("c3c"), "frankwawel", "center@1.0", "center@1.05", kind="image", gray=1, fade=1.0)
sh(A("c3d"), "ermine", "face@1.2", "face@1.28", gray=0.4, fade=1.0)
sh(A("c3e"), "wawel40", "center@1.0", "center@1.05", kind="image", gray=1, dim=0.2, fade=1.0)
sh(A("c3e", "The", 3, off=-0.1), "head", "eyes@1.15", "eyes@1.24", fade=1.0)
sh(A("c3f"), "return46", "center@0.8", "center@0.82", frame=True, gray=1, fade=1.0)
sh(A("c3f", "That", off=-0.1), "ermine", "whole@1.0", "whole@1.03", kind="image", gray=0.5, dim=0.2, fade=1.0)
# IV. What She Holds: the answer and the circle back
sh(A("c4a"), "ermine", "ermhead@1.4", "ermhead@1.5", fade=1.2)
sh(A("c4b"), "ludovico", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4b", "After", off=-0.1), "ermine", "ermhead@1.6", "ermhead@1.7", fade=1.0)
sh(A("c4c"), "ermine", "pair@1.0", "pair@1.05", fade=1.0)
sh(A("c4d"), "head", "face@1.0", "face@1.08", fade=1.0)
sh(A("c4d", "And", off=-0.1), "purity", "center@1.25", "center@1.3", kind="image", dim=0.25, fade=1.0)
sh(A("c4e"), "ermine", "pair@1.0", "pair@1.05", fade=1.0)
sh(A("c4f"), "ermine", "ermhead@1.5", "ermhead@1.6", fade=1.0)
sh(A("c4f", "His", off=-0.1), "ermine", "face@1.2", "face@1.28", gray=0.8, fade=1.0)
sh(A("c4f", "Then", 2, off=-0.1), "ermine", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("c4g"), "ermine", "pair@1.0", "pair@1.06", fade=1.0)
sh(A("c4h"), "head", "eyes@1.1", "eyes@1.2", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c4h", end=True, off=0.3), "ermine", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold4", "c1a", "I", "Look at Her"), ("c1e", "c2a", "II", "The Duke's Girl"), ("c2f", "c3a", "III", "Hitler's Lawyer"),
      ("c3f", "c4a", "IV", "What She Holds")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.4), kicker="LEONARDO DA VINCI · c. 1490", text="Lady with an Ermine")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("c1b", off=0.3), A("c1b", end=True, off=0.2), text="COURT POET'S RHYMES · 1493")
ov("lower", A("c2a", off=0.6), A("c2a", "man", off=-0.6), text="Leonardo da Vinci", sub="PRESUMED SELF-PORTRAIT")
ov("lower", A("c2a", "man", off=0.4), A("c2a", "And", off=-0.3), text="Ludovico Sforza", sub="BY G. A. DE PREDIS")
ov("lower", A("c2b", off=0.3), A("c2b", "Not", off=-0.3), text="Cecilia Gallerani", sub="ABOUT SIXTEEN")
ov("label", A("c2c", off=0.3), A("c2c", "That", off=-0.3), text="SFORZA ALTARPIECE · 1494")
ov("lower", A("c2d", "Isabella", off=0.2), A("c2d", "She", off=-0.3), text="Isabella d'Este", sub="BY LEONARDO · 1499–1500")
ov("quote", A("c2e", "it", 2, off=-0.2), A("c2e", end=True, off=0.6), text="It was painted when I was still at so young and imperfect an age.", sub="CECILIA GALLERANI · 29 APRIL 1498")
ov("label", A("c3a", off=0.3), A("c3a", end=True, off=0.2), text="PRINCE CZARTORYSKI")
ov("label", A("c3b", off=0.3), A("c3b", "The", 4, off=-0.3), text="WAWEL CASTLE · 1940")
ov("label", A("c3f", off=0.3), A("c3f", "That", off=-0.3), text="KRAKÓW · APRIL 1946")
ov("label", A("c4d", "And", off=0.3), A("c4d", end=True, off=0.2), text="LEONARDO · ERMINE · c. 1494")
ov("end", A("c4h", end=True, off=5.6), A("c4h", end=True, off=25.6), kicker="NEXT", text="")
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]

# ---------------------------------------------------------------- music (composers d. before 1956; recordings released by their performers)
CM = {"m_agnus.ogg": "File:Palestrina Agnus Dei from Missa in Festis Apostolorum.ogg",
      "m_prelude.ogg": "File:Anonymous -- Prelude (Magdalena Tomsinska).ogg",
      "m_nocturne.ogg": "File:Chopin, Nocturne in C-sharp minor, Op. Posth.ogg",
      "m_moonlight.ogg": "File:Ludwig van Beethoven - sonata no. 14 in c sharp minor 'moonlight', op. 27 no. 2 - i. adagio sostenuto.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (19 Dec 2026): Palestrina's Agnus Dei (Missa in Festis Apostolorum) under the cold open and the looking, started at 22 s "
                 "where the voices open up (the file's first 25 s sit at -31 dB RMS, then -16); an anonymous Renaissance lute prelude for Milan, "
                 "Cecilia and the letter; Chopin's Nocturne in C-sharp minor (Polish, posth.) for Poland, the war and Frank; Beethoven's 'Moonlight' "
                 "adagio for the answer and the closing frame. Measured in 5-s windows: Agnus -16, prelude -28, nocturne -23, Moonlight -33 dB, hence the gains.",
 "tracks": [
  T("m_agnus.ogg", 0, A("c2a", off=1.5), "Palestrina, Agnus Dei from Missa in Festis Apostolorum (public domain)", start=22.0, gain_db=-8, fade_in=0.1),
  T("m_prelude.ogg", A("c1e", end=True, off=-0.5), A("c2e", off=1.5), "Anonymous, Prelude · Magdalena Tomsinska, Collegium Vocale Bydgoszcz (CC BY 3.0)", start=4.0, gain_db=3),
  T("m_nocturne.ogg", A("c2d", end=True, off=-0.5), A("c4a", off=1.5), "Chopin, Nocturne in C-sharp minor, Op. posth. (CC BY 3.0)", start=0.0, gain_db=-2),
  T("m_moonlight.ogg", A("c3f", end=True, off=-0.5), None, "Beethoven, Piano Sonata No. 14 'Moonlight', I (public domain)", start=0.0, gain_db=7, fade_out=8.0),
 ],
 "drops": [[A("cold4", off=-0.9), A("cold4")], [A("c1g", off=-0.9), A("c1g")], [A("c3c", off=-0.9), A("c3c")], [A("c4c", off=-0.9), A("c4c")]],
})
