# Visual plan for the long video of 24 Dec 2026: Holbein's The Body of the Dead Christ in the Tomb (Kunstmuseum Basel).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "christ": P(file="src/christ.jpg", commons="File:Holbein — Dead Christ.jpg", depth=True, long=3840,
             points={"face": [0.085, 0.45], "eye": [0.075, 0.42], "mouth": [0.14, 0.3], "torso": [0.32, 0.4], "wound": [0.35, 0.36],
                     "hand": [0.5, 0.68], "finger": [0.53, 0.76], "legs": [0.7, 0.5], "feet": [0.9, 0.4], "inscr": [0.87, 0.2], "center": [0.5, 0.5]}),
 "head": P(file="src/head.jpg", commons="File:The Body of the Dead Christ in the Tomb (detail, head) by Hans Holbein d. j.jpg",
           points={"face": [0.36, 0.45], "eye": [0.31, 0.45], "mouth": [0.46, 0.32], "chest": [0.78, 0.45], "center": [0.5, 0.5]}),
 "feet": P(file="src/feet.jpg", commons="File:The Body of the Dead Christ in the Tomb (detail, feet) by Hans Holbein d. J..jpg",
           points={"foot": [0.8, 0.42], "inscr": [0.66, 0.22], "center": [0.5, 0.5]}),
 "twin": P(file="src/twin.jpg", commons="File:The Body of the Dead Christ in the Tomb, and a detail, by Hans Holbein the Younger.jpg",
           points={"top": [0.5, 0.17], "face2": [0.27, 0.7], "torso2": [0.5, 0.66], "wound2": [0.6, 0.66], "hand2": [0.78, 0.72], "center": [0.5, 0.5]}),
 "gallery": P(file="src/gallery.jpg", commons="File:The Body of the Dead Christ in the Tomb (Holbein der Jüngere) Basel.jpg", credit="Photo: Moleskine, CC BY-SA 4.0",
              points={"panel": [0.5, 0.36], "center": [0.5, 0.45]}),
 "weyden": P(file="src/weyden.jpg", commons="File:Weyden-descendimiento-prado-Ca-1435.jpg", points={"christ": [0.45, 0.47], "center": [0.5, 0.56]}),
 "selfp": P(file="src/selfp.jpg", commons="File:Hans Holbein the Younger, self-portrait.jpg", points={"face": [0.43, 0.4], "center": [0.5, 0.45]}),
 "basel": P(file="src/basel.jpg", commons="File:Basel 1493.jpg", points={"city": [0.45, 0.4], "river": [0.45, 0.75], "center": [0.5, 0.5]}),
 "erasmus": P(file="src/erasmus.jpg", commons="File:Holbein, Hans - Desiderius Erasmus - Kunstmuseum Basel.jpg", points={"face": [0.62, 0.32], "hands": [0.22, 0.82], "center": [0.5, 0.5]}),
 "amerbach": P(file="src/amerbach.jpg", commons="File:Portrait of Boniface Amerbach, by Hans Holbein the Younger.jpg", points={"face": [0.44, 0.35], "center": [0.5, 0.45]}),
 "family": P(file="src/family.jpg", commons="File:Retrato de la esposa del artista con sus dos hijos, por Hans Holbein el Joven.jpg",
             points={"wife": [0.56, 0.26], "kids": [0.58, 0.6], "center": [0.55, 0.45]}),
 "riot": P(file="src/riot.jpg", commons="File:Constantin Guise - Der Bildersturm am Basler Münster 1529.jpg", points={"crowd": [0.5, 0.8], "center": [0.5, 0.55]}),
 "supper": P(file="src/supper.jpg", commons="File:The Last Supper, by Hans Holbein the Younger.jpg", points={"christ": [0.5, 0.42], "table": [0.5, 0.58], "center": [0.5, 0.5]}),
 "henry": P(file="src/henry.jpg", commons="File:Portrait of King Henry VIII of England (1491–1547), by Hans Holbein the Younger (Thyssen-Bornemisza Museum, Madrid).jpg",
            points={"face": [0.58, 0.3], "center": [0.5, 0.45]}),
 "young": P(file="src/young.jpg", commons="File:Trutovsky 004.jpg", points={"face": [0.5, 0.48], "center": [0.5, 0.5]}),
 "dostoevsky": P(file="src/dostoevsky.jpg", commons="File:Vasily Perov - Портрет Ф.М.Достоевского - Google Art Project.jpg",
                 points={"face": [0.56, 0.3], "hands": [0.22, 0.8], "center": [0.5, 0.5]}),
 "anna": P(file="src/anna.jpg", commons="File:Anna Dostoyevskaya in 1871.jpg", points={"face": [0.5, 0.38], "center": [0.5, 0.45]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and the payoff (c5g)
# cold open: the face first (colour, close), the reveal of the whole strip on line 2, the museum, the writer, the eye
sh(A("cold1"), "christ", "face@1.3", "face@1.38")
sh(A("cold2"), "christ", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold3"), "gallery", "panel@1.0", "panel@1.05", fade=0.8)
sh(A("cold4"), "dostoevsky", "face@1.0", "face@1.06", gray=0.3, fade=0.8)
sh(A("cold5"), "head", "eye@1.2", "eye@1.28", fade=0.8)
# I. Look Closer: the shape, the face, the others, the secret, the skin, the hand, the feet, the date, the river
sh(A("c1a"), "christ", "whole@0.96", "whole@1.0", kind="image", fade=1.2)
sh(A("c1a", "The", 2, off=-0.1), "christ", "face@1.0", "legs@1.0", fade=1.0)
sh(A("c1b"), "head", "face@1.1", "face@1.2", fade=1.0)
sh(A("c1b", "The", 2, off=-0.1), "head", "mouth@1.25", "mouth@1.35", fade=1.0)
sh(A("c1c"), "weyden", "center@1.0", "center@1.05", dim=0.2, fade=1.0)
sh(A("c1c", "and", 2, off=-0.1), "weyden", "christ@1.5", "christ@1.6", fade=1.0)
sh(A("c1d"), "christ", "face@1.0", "face@1.08", fade=1.0)
sh(A("c1d", "God", off=-0.1), "christ", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c1d", "leaves", off=-0.3), "head", "eye@1.35", "eye@1.45", fade=1.0)
sh(A("c1e"), "twin", "face2@2.0", "face2@2.1", fade=1.0)
sh(A("c1e", "The", 5, off=-0.1), "feet", "foot@1.15", "foot@1.25", fade=1.0)
sh(A("c1f"), "christ", "hand@1.4", "hand@1.5", fade=1.0)
sh(A("c1f", "And", off=-0.1), "twin", "hand2@2.15", "hand2@2.25", fade=1.0)
sh(A("c1g"), "feet", "foot@1.0", "foot@1.08", fade=1.0)
sh(A("c1g", "And", off=-0.1), "feet", "inscr@1.35", "inscr@1.45", fade=1.0)
sh(A("c1g", "Infrared", off=-0.1), "feet", "inscr@1.55", "inscr@1.65", fade=1.0)
sh(A("c1h"), "basel", "river@1.2", "river@1.27", gray=1, dim=0.25, fade=1.0)
sh(A("c1h", "An", off=-0.1), "christ", "torso@1.1", "torso@1.16", fade=1.0)
# II. A Tomb in Basel: the painter, the city, Erasmus, Amerbach, the pilgrim's book, what it was for
sh(A("c2a"), "selfp", "face@0.62", "face@0.64", frame=True, gray=0.3, fade=1.2)
sh(A("c2a", "The", off=-0.1), "erasmus", "face@1.15", "face@1.25", gray=0.3, fade=1.0)
sh(A("c2b"), "amerbach", "face@1.0", "face@1.08", gray=0.3, fade=1.0)
sh(A("c2c"), "erasmus", "hands@1.3", "hands@1.4", gray=0.4, fade=1.0)
sh(A("c2c", "Perhaps", off=-0.1), "christ", "face@1.0", "torso@1.0", fade=1.0)
sh(A("c2d"), "gallery", "panel@1.1", "panel@1.16", fade=1.0)
sh(A("c2d", "The", 2, off=-0.1), "christ", "torso@1.0", "torso@1.05", fade=1.0)
# III. The Fire: the Reformation, England, the family, the riot, the broken Last Supper, London, the city's purchase
sh(A("c3a"), "basel", "center@1.0", "center@1.06", gray=1, dim=0.25, fade=1.2)
sh(A("c3b"), "erasmus", "face@1.3", "face@1.4", gray=0.5, fade=1.0)
sh(A("c3b", "Two", off=-0.1), "family", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c3c"), "family", "center@1.0", "center@1.05", fade=1.0)
sh(A("c3c", "Look", off=-0.1), "family", "wife@1.45", "wife@1.55", fade=1.0)
sh(A("c3d"), "riot", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c3d", "Crowds", off=-0.1), "riot", "crowd@0.8", "crowd@0.84", frame=True, fade=1.0)
sh(A("c3d", "Several", off=-0.1), "supper", "center@1.0", "center@1.06", gray=0.5, fade=1.0)
sh(A("c3d", "A", off=-0.1), "supper", "christ@1.3", "christ@1.4", gray=0.5, fade=1.0)
sh(A("c3e"), "christ", "whole@0.98", "whole@1.02", kind="image", fade=1.2)
sh(A("c3e", "In", off=-0.1), "henry", "face@1.0", "face@1.07", gray=0.3, fade=1.0)
sh(A("c3e", "His", off=-0.1), "family", "kids@1.35", "kids@1.45", gray=0.5, fade=1.0)
sh(A("c3e", "He", 3, off=-0.1), "selfp", "face@0.7", "face@0.73", frame=True, gray=0.6, fade=1.0)
sh(A("c3f"), "gallery", "center@1.0", "center@1.06", fade=1.0)
sh(A("c3f", "Today", off=-0.1), "christ", "face@1.1", "face@1.17", fade=1.0)
# IV. The Writer: the firing squad, the letter, Basel 1867, Anna, the bench, the chair
sh(A("c4a"), "young", "face@0.62", "face@0.64", frame=True, gray=1, fade=1.2)
sh(A("c4a", "At", off=-0.1), "young", "face@0.7", "face@0.73", frame=True, gray=1, fade=1.0)
sh(A("c4a", "Instead", off=-0.1), "dostoevsky", "hands@1.2", "hands@1.28", gray=0.6, fade=1.0)
sh(A("c4b"), "dostoevsky", "face@1.0", "face@1.08", gray=0.3, fade=1.0)
sh(A("c4b", "and", 2, off=-0.1), "dostoevsky", "face@1.15", "face@1.25", gray=0.3, fade=1.0)
sh(A("c4c"), "anna", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c4d"), "gallery", "panel@1.0", "panel@1.06", fade=1.0)
sh(A("c4d", "She", off=-0.1), "anna", "face@0.7", "face@0.73", frame=True, fade=1.0)
sh(A("c4d", "When", off=-0.1), "christ", "whole@0.98", "whole@1.02", kind="image", fade=1.0)
sh(A("c4e"), "head", "eye@1.2", "eye@1.3", fade=1.0)
sh(A("c4e", "She", 3, off=-0.1), "dostoevsky", "hands@1.3", "hands@1.4", gray=0.3, fade=1.0)
sh(A("c4e", "He", off=-0.1), "gallery", "panel@1.1", "panel@1.16", fade=1.0)
sh(A("c4f"), "anna", "face@0.76", "face@0.79", frame=True, fade=1.0)
sh(A("c4f", "For", off=-0.1), "christ", "feet@1.1", "feet@1.17", fade=1.0)
sh(A("c4f", "For", 2, off=-0.1), "head", "face@1.15", "face@1.25", fade=1.0)
# V. The Question: the novel, the copy over the door, the cry, the dying young man, the believer, the answer, the face
sh(A("c5a"), "dostoevsky", "center@0.62", "center@0.64", frame=True, gray=0.4, fade=1.2)
sh(A("c5b"), "christ", "legs@1.0", "legs@1.06", gray=0.7, fade=1.0)
sh(A("c5b", "Its", off=-0.1), "christ", "face@1.1", "face@1.17", gray=0.4, fade=1.0)
sh(A("c5b", "Then", off=-0.1), "head", "eye@1.4", "eye@1.5", gray=0.3, fade=1.0)
sh(A("c5c"), "christ", "torso@1.0", "torso@1.06", fade=1.0)
sh(A("c5d"), "twin", "face2@2.0", "face2@2.1", fade=1.0)
sh(A("c5d", "He", off=-0.1), "twin", "wound2@2.2", "wound2@2.3", fade=1.0)
sh(A("c5e"), "dostoevsky", "face@1.15", "face@1.25", gray=0.3, fade=1.0)
sh(A("c5e", "The", 3, off=-0.6), "christ", "whole@0.98", "whole@1.02", kind="image", fade=1.0)
sh(A("c5f"), "christ", "face@1.0", "face@1.07", fade=1.0)
sh(A("c5g"), "christ", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("c5g", "No", off=-0.1), "head", "mouth@1.25", "mouth@1.35", fade=1.0)
sh(A("c5h"), "young", "face@0.62", "face@0.64", frame=True, gray=1, fade=1.0)
sh(A("c5h", "he", off=-0.1), "head", "face@1.1", "face@1.2", fade=1.0)
sh(A("c5i"), "head", "eye@1.3", "eye@1.4", fade=1.0)
sh(A("c5i", "Holbein", off=-0.1), "christ", "face@1.2", "face@1.28", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5i", end=True, off=0.3), "christ", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "Look Closer"), ("c1h", "c2a", "II", "A Tomb in Basel"), ("c2d", "c3a", "III", "The Fire"),
      ("c3f", "c4a", "IV", "The Writer"), ("c4f", "c5a", "V", "The Question")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="HANS HOLBEIN THE YOUNGER · 1521–22", text="The Body of the Dead Christ in the Tomb")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
GCRED = "Photo: Moleskine, CC BY-SA 4.0 · Wikimedia Commons"
ov("label", A("cold3", off=0.4), A("cold3", end=True, off=0.3), text="KUNSTMUSEUM BASEL · TODAY")
ov("credit", A("cold3", off=0.2), A("cold3", end=True, off=0.6), text=GCRED)
ov("label", A("c1c", off=0.4), A("c1c", "and", 2, off=-0.3), text="VAN DER WEYDEN · c. 1435")
ov("label", A("c1h", off=0.4), A("c1h", "An", off=-0.3), text="BASEL ON THE RHINE · 1493")
ov("lower", A("c2a", off=0.4), A("c2a", "The", off=-0.3), text="Hans Holbein the Younger", sub="1497/98–1543 · SELF-PORTRAIT, c. 1542")
ov("lower", A("c2b", off=0.4), A("c2b", end=True, off=0.6), text="Bonifacius Amerbach", sub="HIS FRIEND · PORTRAIT BY HOLBEIN, 1519")
ov("credit", A("c2d", off=0.2), A("c2d", "The", 2, off=-0.2), text=GCRED)
ov("label", A("c3c", off=0.4), A("c3c", "Look", off=-0.3), text="THE PAINTER'S FAMILY · 1528")
ov("label", A("c3d", off=0.4), A("c3d", "Several", off=-0.3), text="BASEL 1529 · A LATER VIEW")
ov("label", A("c3d", "Several", off=0.4), A("c3d", end=True, off=0.3), text="THE LAST SUPPER · c. 1525")
ov("credit", A("c3f", off=0.2), A("c3f", "Today", off=-0.2), text=GCRED)
ov("quote", A("c3f", "Today", off=-0.2), A("c3f", end=True, off=0.1), text="The realistic depiction of the body of an executed man.",
   sub="KUNSTMUSEUM BASEL")
ov("label", A("c4a", off=0.4), A("c4a", "Instead", off=-0.3), text="PORTRAIT DRAWING · 1847")
ov("lower", A("c4b", off=0.4), A("c4b", "and", 2, off=-0.3), text="Fyodor Dostoevsky", sub="1821–1881 · PORTRAIT BY VASILY PEROV, 1872")
ov("lower", A("c4c", off=0.4), A("c4c", end=True, off=0.6), text="Anna Dostoevskaya", sub="HIS WIFE · PHOTOGRAPH, 1871")
ov("credit", A("c4d", off=0.2), A("c4d", "She", off=-0.2), text=GCRED)
ov("credit", A("c4e", "He", off=0.2), A("c4e", end=True, off=0.6), text=GCRED)
ov("quote", A("c5f", off=0.3), A("c5f", end=True, off=1.0), text="To confront Christian faith with everything that negated it.",
   sub="JOSEPH FRANK · DOSTOEVSKY: A WRITER IN HIS TIME")
ov("end", A("c5i", end=True, off=5.6), A("c5i", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]

CM = {"m_tallis.ogg": "File:The Tudor Consort - 07 - Thomas Tallis - Lamentations I.ogg",
      "m_agnus.ogg": "File:Palestrina Agnus Dei from Missa in Festis Apostolorum.ogg",
      "m_catacomb.ogg": "File:Modest Mussorgsky - pictures at an exhibition - viii. catacombae. sepulcrum romanum - largo.ogg",
      "m_castle.ogg": "File:Modest Mussorgsky - pictures at an exhibition - ii. il vecchio castello - andante.ogg",
      "m_miserere.ogg": "File:Allegri - Miserere Mei, Deus - Ensamble Escénico Vocal (audio).ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (14 Dec 2026): Tallis's Lamentations of Jeremiah (sung at Tenebrae, the days the dead Christ lies in the tomb) for the cold open and the looking, its first note at 0 s (silence measured: 0.74 s); Palestrina's Agnus Dei (Holbein's century) for Basel and Amerbach, from 24 s (the first 24 s measure −34 dB); Mussorgsky's Catacombae (Sepulcrum romanum, a tomb) for the riot and Holbein's exile (113 s for ~90 s); Mussorgsky's Old Castle (Russian, Dostoevsky's century; −31…−41 dB, +5 dB) under the writer; Allegri's Miserere (Tenebrae again) for the question and the ending, from its first note (silence 0.26 s), so its loud verse (−15/−16 dB at 100–110 s) swells under the closing frame. (The Pathétique was dropped: the claim filter's 'Pathé' pattern matches its title.) Loudness in 5-s windows: Tallis −17…−34, Agnus −17…−25, Catacombae −16…−36, , Old Castle −31…−41, Miserere −14…−30.",
 "tracks": [
  T("m_tallis.ogg", 0, A("c2a", off=1.5), "Tallis, Lamentations of Jeremiah I · The Tudor Consort (Free Music Archive), CC BY 3.0", start=0.69, fade_in=0.1),
  T("m_agnus.ogg", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), "Palestrina, Agnus Dei from Missa in Festis Apostolorum, public domain", start=24.0),
  T("m_catacomb.ogg", A("c2d", end=True, off=-0.5), A("c4a", off=1.5), "Mussorgsky, Pictures at an Exhibition, Catacombae (Musopen), public domain"),
  T("m_castle.ogg", A("c3f", end=True, off=-0.5), A("c5a", off=1.5), "Mussorgsky, Pictures at an Exhibition, The Old Castle (Musopen), public domain", gain_db=5),
  T("m_miserere.ogg", A("c4f", end=True, off=-0.5), None, "Allegri, Miserere mei, Deus · Ensamble Escénico Vocal, CC BY 3.0", start=0.21, fade_in=1.5, fade_out=8.0),
 ],
 "drops": [[A("c1d", off=-0.9), A("c1d")], [A("c5e", off=-0.9), A("c5e")], [A("c5g", off=-0.9), A("c5g")]],
})
