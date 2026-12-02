# Visual plan for the long video of 5 Dec 2026 (E4 arm B): Stasiak's Allegory of Satan (National Museum in Kraków).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Guided looking is the spine (chapters I, II and the end stay
# on the painting); one shot per thought, slow single-direction moves, 0.8–1.2 s crossfades, bare-minimum text, no circles,
# no pin, no date cards (Gigi, 28–29 Nov 2026). Points found by looking (pipeline/grid.py, crops of the staff and the skulls).
P = lambda **kw: kw
IM.update({
 "satan": P(file="src/satan.jpg", commons="File:Stasiak, Ludwik (1858-1924) - Alegory of Satan (Lord of the World) - MNK II-b-3252 - National Museum Kraków.jpg", depth=True, long=3840,
     points={"face": [0.475, 0.175], "upper": [0.5, 0.27], "coin": [0.33, 0.295], "chain": [0.49, 0.255], "wingL": [0.17, 0.25], "wingR": [0.83, 0.25],
             "lionL": [0.31, 0.43], "box": [0.48, 0.66], "throne": [0.5, 0.55], "staff": [0.65, 0.16], "staffhead": [0.665, 0.07], "jester": [0.665, 0.045],
             "skulls": [0.5, 0.85], "skullsL": [0.25, 0.81], "knight": [0.24, 0.75], "hats": [0.14, 0.80], "crown": [0.38, 0.875],
             "cockade": [0.69, 0.82], "felt": [0.82, 0.89], "coins": [0.53, 0.90], "lower": [0.5, 0.80], "center": [0.5, 0.5]}),
 "photo1909": P(file="src/photo1909.jpg", commons="File:Ludwik Stasiak (-1909).jpg", points={"face": [0.46, 0.36], "body": [0.47, 0.30]}),
 "alchemist": P(file="src/alchemist.jpg", commons="File:Ludwik Stasiak - Autoportret Alchemik 1923.jpg", points={"face": [0.38, 0.33], "center": [0.5, 0.5]}),
 "stanczyk": P(file="src/stanczyk.jpg", commons="File:Jan Matejko - Stańczyk - MP 433 - National Museum in Warsaw.jpg", depth=True,
     points={"face": [0.505, 0.34], "body": [0.5, 0.48], "ball": [0.9, 0.32], "center": [0.5, 0.5]}),
 "stanczyk2": P(file="src/stanczyk2.jpg", commons="File:Jan Matejko - Stańczyk Faking a Toothache - MNK IX-6 - National Museum Kraków.jpg",
     points={"jester": [0.56, 0.35], "pair": [0.48, 0.36], "center": [0.5, 0.5]}),
 "levoca": P(file="src/levoca.jpg", commons="File:Ludwik Stasiak - Church service in Levoča - MP 1285 MNW - National Museum in Warsaw.jpg",
     points={"women": [0.70, 0.45], "center": [0.5, 0.5]}),
 "rynek": P(file="src/rynek.jpg", commons="File:Ludwik Stasiak - Rynek w Bochni w nocy 1896.jpg", points={"statue": [0.62, 0.25], "center": [0.5, 0.5]}),
 "zielna": P(file="src/zielna.jpg", commons="File:Ludwik Stasiak - Matka Boska Zielna.jpg", points={"face": [0.37, 0.22], "body": [0.4, 0.33], "center": [0.5, 0.5]}),
 "matejko": P(file="src/matejko.jpg", commons="File:Jan Matejko - Self-portrait - MP 434 - National Museum in Warsaw.jpg", points={"face": [0.55, 0.28], "body": [0.5, 0.30]}),
 "altar": P(file="src/altar.jpg", commons="File:Leon jan wyczo321kowski high altarpiece by veit stoss in st marys basi061111).jpg", points={"center": [0.5, 0.45]}),
})

# ---------------------------------------------------------------- shots
# cold open: the smile first (colour, close), the reveal on "smiling", the coin, the skulls, the staff, the question
sh(0, "satan", "face@2.6", "face@2.5")   # the lead: 3 s of music on the smile
sh(A("cold1", "smiling", off=-0.1), "satan", "upper@1.0", "upper@1.04", hit="big", dolly=[0, 0.03])
sh(A("cold2", "Just", off=-0.1), "satan", "face@1.6", "face@1.7", fade=0.8)
sh(A("cold3"), "satan", "coin@2.2", "coin@2.32", fade=0.8)
sh(A("cold3", "At", off=-0.1), "satan", "skullsL@1.7", "skullsL@1.8", fade=0.8)
sh(A("cold4"), "satan", "staffhead@2.2", "jester@2.32", fade=0.8)
sh(A("cold5"), "satan", "face@1.9", "face@2.0", fade=0.8)
sh(A("cold5", end=True, off=0.1), "satan", "whole@1.0", "whole@1.03", kind="image", dim=0.3, fade=1.2)
# I. Lord of the World: the idea, then the guided looking from his face down to what he sits on
sh(A("c1a"), "satan", "lower@1.0", "upper@1.0", fade=1.2)
sh(A("c1b"), "satan", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c1i"), "satan", "coin@1.5", "coin@1.6", fade=1.0)
sh(A("c1i", "And", off=-0.1), "satan", "skulls@1.3", "skulls@1.4", fade=1.0)
sh(A("c1c"), "satan", "face@2.2", "face@2.32", fade=1.0)
sh(A("c1c", "He", off=-0.1), "satan", "face@2.4", "face@2.5", fade=1.0)
sh(A("c1d"), "satan", "coin@2.4", "coin@2.55", fade=1.0)
sh(A("c1e"), "satan", "chain@2.2", "chain@2.32", fade=1.0)
sh(A("c1f"), "satan", "wingL@1.3", "wingR@1.3", fade=1.0)
sh(A("c1g"), "satan", "lionL@2.0", "lionL@2.1", fade=1.0)
sh(A("c1g", "And", off=-0.1), "satan", "box@1.6", "box@1.7", fade=1.0)
sh(A("c1g", "His", off=-0.1), "satan", "throne@1.15", "throne@1.2", fade=1.0)
# II. Now Look Down: the skulls, from the grand to the plain
sh(A("c2a"), "satan", "skulls@1.2", "skulls@1.3", fade=1.2)
sh(A("c2b"), "satan", "knight@2.2", "knight@2.35", fade=1.0)
sh(A("c2c"), "satan", "hats@2.2", "hats@2.35", fade=1.0)
sh(A("c2d"), "satan", "crown@2.4", "crown@2.55", fade=1.0)
sh(A("c2e"), "satan", "cockade@2.2", "cockade@2.3", fade=1.0)
sh(A("c2e", "And", off=-0.1), "satan", "felt@2.0", "felt@2.1", fade=1.0)
sh(A("c2f"), "satan", "coins@2.2", "coins@2.35", fade=1.0)
sh(A("c2g"), "satan", "skulls@1.1", "skulls@1.18", fade=1.0)
sh(A("c2g", "He", off=-0.1), "satan", "face@1.6", "face@1.7", fade=1.0)
sh(A("c2h"), "satan", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
# III. The Jester: the painter (briefly), the history as a reveal, the twist on the staff
sh(A("c3a"), "satan", "face@1.4", "face@1.5", gray=0.4, dim=0.3, fade=1.2)
sh(A("c3b"), "photo1909", "body@0.62", "body@0.64", frame=True, gray=1, fade=1.0)
sh(A("c3b", "He", off=-0.1), "matejko", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c3b", "and", off=-0.1), "levoca", "center@1.0", "women@1.08", fade=1.0)
sh(A("c3c"), "zielna", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c3c", "And", off=-0.1), "satan", "face@1.5", "face@1.6", fade=1.0)
sh(A("c3d"), "rynek", "center@0.62", "center@0.64", frame=True, gray=0.6, fade=1.0)
sh(A("c3e"), "stanczyk2", "pair@1.2", "jester@1.3", fade=1.0)
sh(A("c3f"), "stanczyk", "center@1.0", "body@1.08", fade=1.0)
sh(A("c3f", "Behind", off=-0.1), "stanczyk", "ball@1.5", "ball@1.6", fade=1.0)
sh(A("c3f", "Only", off=-0.1), "stanczyk", "face@1.8", "face@1.9", fade=1.0)
sh(A("c3g"), "satan", "staff@1.3", "staff@1.4", fade=1.2)
sh(A("c3g", "museum's", off=-0.1), "satan", "staffhead@2.0", "staffhead@2.12", fade=1.0)
sh(A("c3g", "Stańczyk", off=-0.1), "satan", "jester@2.7", "jester@2.95", fade=0.8)
# IV. The Coin: the human crack, the museum, the answer, the circle back to the smile
sh(A("c4a"), "alchemist", "center@0.7", "center@0.72", frame=True, fade=1.2)
sh(A("c4b"), "altar", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c4b", "One", off=-0.1), "photo1909", "body@0.7", "body@0.72", frame=True, gray=1, dim=0.15, fade=1.0)
sh(A("c4c"), "satan", "whole@1.0", "whole@1.04", kind="image", fade=1.2)
sh(A("c4c", "When", off=-0.1), "satan", "wingL@1.2", "wingL@1.28", gray=0.3, fade=1.0)
sh(A("c4d"), "satan", "jester@2.2", "jester@2.3", fade=1.0)
sh(A("c4d", "Showing", off=-0.1), "satan", "upper@1.0", "upper@1.04", hit="big")
sh(A("c4e", "But", off=-0.1), "satan", "jester@2.4", "jester@2.5", fade=1.0)
sh(A("c4f"), "satan", "coin@2.0", "coin@2.1", fade=1.0)
sh(A("c4g"), "satan", "face@2.2", "face@2.32", fade=1.0)
sh(A("c4g", "The", 2, off=-0.1), "satan", "coin@2.2", "coin@2.3", fade=1.0)
sh(A("c4g", "He", off=-0.1), "satan", "face@2.45", "face@2.55", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c4g", end=True, off=0.3), "satan", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "Lord of the World"), ("c1g", "c2a", "II", "Now Look Down"), ("c2h", "c3a", "III", "The Jester"),
      ("c3h", "c4a", "IV", "The Coin")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="LUDWIK STASIAK · c. 1900", text="Allegory of Satan")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("lower", A("c3b", off=0.4), A("c3b", "He", off=-0.3), text="Ludwik Stasiak", sub="PAINTER · PHOTOGRAPHED BEFORE 1909")
ov("lower", A("c3b", "He", off=0.3), A("c3b", "and", off=-0.3), text="Jan Matejko", sub="1838–1893 · SELF-PORTRAIT")
ov("label", A("c3b", "and", off=0.2), A("c3b", end=True, off=0.3), text="CHURCH SERVICE IN LEVOČA")
ov("label", A("c3d", off=0.3), A("c3d", end=True, off=0.4), text="BOCHNIA AT NIGHT · 1896")
ov("lower", A("c3e", "Stańczyk", off=0.2), A("c3e", end=True, off=0.3), text="Stańczyk", sub="ROYAL JESTER · BY JAN MATEJKO")
ov("label", A("c4a", off=0.3), A("c4a", end=True, off=0.4), text="SELF-PORTRAIT · 1923")
ov("label", A("c4b", off=0.3), A("c4b", "One", off=-0.3), text="ST MARY'S ALTAR · KRAKÓW")
ov("end", A("c4g", end=True, off=5.6), A("c4g", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; the devil's waltz, a funeral march, a mazurka
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
DANSE_OPEN, DANSE_END = 21.0, 300.0   # 21 s: the solo violin enters under the reveal; 300 s: the climax (305–385, measured) lands on "Showing him off" and the closing frame, the dawn ending (390+) under the end screen
CM = {"m_danse.flac": "File:Saint-Saëns - Danse macabre (Fourestier, 1953).flac",
      "m_funeral.ogg": "File:Chopin Pitman sonata no 2 in b flat minor funeral march III marche funebre lento.ogg",
      "m_mazurka.flac": "File:Chopin - Mazurka No. 13 in A minor, Op. 17 No. 4 (Edward Neeman).flac"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
DANSE = "Saint-Saëns, Danse macabre · Louis Fourestier, 1953, public domain"
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (2 Dec 2026): Saint-Saëns' Danse macabre (Death's waltz) opens on the smile and plays the devil's "
                 "chapter; Chopin's funeral march walks among the skulls; Chopin's A-minor mazurka (Poland that lived on as a memory) "
                 "carries the painter and the jester; the Danse macabre returns at its climax for the payoff and plays out "
                 "with its dawn ending under the end screen. Loudness measured in 5-s windows (see DANSE_OPEN / DANSE_END).",
 "tracks": [
  T("m_danse.flac", 0, A("c2a", off=1.5), DANSE, start=DANSE_OPEN, fade_in=0.1),
  T("m_funeral.ogg", A("c1g", end=True, off=-0.5), A("c3a", off=1.5), "Chopin, Piano Sonata No. 2: Funeral March · Pitman, public domain", start=0.0, gain_db=1),
  T("m_mazurka.flac", A("c2h", end=True, off=-0.5), A("c4a", off=1.5), "Chopin, Mazurka in A minor, Op. 17 No. 4 · Edward Neeman, public domain", start=0.0, gain_db=3),
  T("m_danse.flac", A("c3h", end=True, off=-0.5), None, DANSE, start=DANSE_END, gain_db=-1, fade_out=8.0),
 ],
 "drops": [[A("cold5", off=-0.9), A("cold5")], [A("c3g", "Stańczyk", off=-0.9), A("c3g", "Stańczyk")],
           [A("c4d", "Showing", off=-0.9), A("c4d", "Showing")]],
})
