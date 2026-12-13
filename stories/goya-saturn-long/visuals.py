# Visual plan for the long video of 21 Dec 2026: Goya's Saturn Devouring His Son (Prado). Executed by plan.py:
# A, sh, ov, IM, MUSIC, SFX are in scope. Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "saturn": P(file="src/saturn.jpg", commons="File:Francisco de Goya, Saturno devorando a su hijo (1819-1823).jpg", depth=True, long=3840, points={"eyes": [0.38, 0.175], "face": [0.39, 0.21], "mouth": [0.42, 0.26], "blood": [0.5, 0.31], "hands": [0.52, 0.41], "upper": [0.45, 0.3], "torso": [0.52, 0.36], "knee": [0.2, 0.72], "center": [0.5, 0.45]}),
 "laurent": P(file="src/laurent.jpg", commons="File:Pinturas Negras de Goya, Saturno, foto de Laurent en 1874, VN-03194 P.jpg", credit="Photo: J. Laurent, 1874 · Fototeca IPCE, CC BY-SA 2.5 es", points={"face": [0.43, 0.19], "upper": [0.45, 0.3], "center": [0.48, 0.4]}),
 "rubens": P(file="src/rubens.jpg", commons="File:Rubens saturn.jpg", points={"face": [0.67, 0.36], "baby": [0.7, 0.42], "center": [0.5, 0.4]}),
 "arrieta": P(file="src/arrieta.jpg", commons="File:Francisco Goya Self-Portrait with Dr Arrieta MIA 5214.jpg", points={"doctor": [0.5, 0.28], "goya": [0.67, 0.33], "glass": [0.6, 0.43], "pair": [0.58, 0.32], "shadows": [0.12, 0.42], "sheet": [0.6, 0.78], "center": [0.5, 0.42]}),
 "self1815": P(file="src/self1815.jpg", commons="File:Autorretrato Goya 1815.jpg", points={"face": [0.49, 0.27], "center": [0.5, 0.4]}),
 "carlos": P(file="src/carlos.jpg", commons="File:La familia de Carlos IV, Francisco de Goya.jpg", points={"center": [0.5, 0.42]}),
 "thirdmay": P(file="src/thirdmay.jpg", commons="File:El Tres de Mayo, by Francisco de Goya, from Prado (cropped).jpg", points={"center": [0.5, 0.5]}),
 "quinta": P(file="src/quinta.jpg", commons="File:Quinta del Sordo 1900.jpg", points={"center": [0.5, 0.5]}),
 "leocadia": P(file="src/leocadia2.jpg", commons="File:La Leocadia (Goya).jpg", points={"face": [0.3, 0.15], "figure": [0.3, 0.3], "mound": [0.6, 0.5], "center": [0.45, 0.4]}),
 "sabbath": P(file="src/sabbath.jpg", commons="File:Francisco de Goya y Lucientes - Witches' Sabbath (The Great He-Goat).jpg", points={"goat": [0.25, 0.25], "crowd": [0.62, 0.35], "center": [0.5, 0.45]}),
 "soup": P(file="src/soup.jpg", commons="File:Viejos comiendo sopa.jpg", points={"face": [0.35, 0.33], "face2": [0.72, 0.55], "center": [0.5, 0.45]}),
 "cudgels": P(file="src/cudgels.jpg", commons="File:Francisco de Goya y Lucientes - Duelo a garrotazos.jpg", points={"men": [0.3, 0.42], "center": [0.45, 0.45]}),
 "dog": P(file="src/dog.jpg", commons="File:Goya Dog.jpg", points={"head": [0.4, 0.8], "sky": [0.5, 0.45], "center": [0.5, 0.6]}),
 "ferdinand": P(file="src/ferdinand.jpg", commons="File:Francisco Goya - Portrait of Ferdinand VII of Spain in his robes of state (1815) - Prado.jpg", points={"face": [0.51, 0.17], "body": [0.5, 0.4], "center": [0.5, 0.45]}),
 "trocadero": P(file="src/trocadero.jpg", commons="File:Exposition universelle. Paris, 1878. Palais du Trocadéro, 1878 - Gallica.jpg", points={"center": [0.5, 0.5]}),
 "aun": P(file="src/aun.jpg", commons="File:Goya - Aun aprendo, D04151.jpg", points={"face": [0.43, 0.42], "text": [0.78, 0.13], "center": [0.5, 0.48]}),
 "pilgrimage": P(file="src/pilgrimage.jpg", commons="File:Peregrinación a la fuente de San Isidro.jpg", points={"center": [0.5, 0.45]}),
 "lopez": P(file="src/lopez.jpg", commons="File:Vicente López Y Portaña 001.jpg", points={"face": [0.62, 0.25], "center": [0.55, 0.35]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal (cold2) and the payoff (c5c)
# cold open: the face first (colour, close), the reveal on line 2, the house, the eyes
sh(A("cold1"), "saturn", "face@1.5", "face@1.6")
sh(A("cold2"), "saturn", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold2", "Now", off=-0.1), "saturn", "mouth@1.6", "mouth@1.7", fade=0.8)
sh(A("cold3"), "quinta", "center@0.62", "center@0.64", frame=True, gray=1, fade=0.8)
sh(A("cold4"), "saturn", "upper@1.2", "upper@1.28", fade=0.8)
sh(A("cold5"), "saturn", "eyes@1.8", "eyes@1.92", fade=0.8)
# I. Look at His Eyes: the size, the myth, the hands, the blood, Rubens, the eyes, the idea
sh(A("c1a"), "saturn", "whole@0.96", "whole@1.0", kind="image", fade=1.2)
sh(A("c1b"), "saturn", "torso@1.15", "torso@1.22", fade=1.0)
sh(A("c1b", "So", off=-0.1), "saturn", "mouth@1.5", "mouth@1.6", fade=1.0)
sh(A("c1f"), "saturn", "eyes@2.4", "eyes@2.55", fade=1.0)
sh(A("c1g"), "saturn", "eyes@2.7", "eyes@2.85", fade=1.0)
sh(A("c1h"), "saturn", "upper@1.1", "upper@1.18", fade=1.0)
sh(A("c1h", "And", off=-0.1), "saturn", "mouth@1.5", "mouth@1.6", fade=1.0)
sh(A("c1c"), "saturn", "hands@1.8", "hands@1.92", fade=1.0)
sh(A("c1d"), "saturn", "blood@2.0", "blood@2.12", fade=1.0)
sh(A("c1d", "Everything", off=-0.1), "saturn", "knee@1.3", "knee@1.38", fade=1.0)
sh(A("c1e"), "rubens", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c1e", "His", off=-0.1), "rubens", "face@1.3", "face@1.4", fade=1.0)
sh(A("c1e", "Goya's", off=-0.1), "saturn", "face@1.5", "face@1.6", fade=1.0)
sh(A("c1i"), "saturn", "upper@1.15", "upper@1.2", fade=1.0)
# II. The Deaf Man's House: the farmhouse, the painter, Leocadia, the illness, Arrieta (the past in grey)
sh(A("c2a"), "quinta", "center@0.62", "center@0.64", frame=True, gray=1, fade=1.2)
sh(A("c2a", "He", off=-0.1), "self1815", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c2b"), "carlos", "center@1.0", "center@1.05", gray=0.5, fade=1.0)
sh(A("c2b", "He", 2, off=-0.1), "thirdmay", "center@1.0", "center@1.05", gray=0.6, fade=1.0)
sh(A("c2b", "since", off=-0.4), "self1815", "face@1.2", "face@1.28", gray=0.3, fade=1.0)
sh(A("c2c"), "quinta", "center@1.0", "center@1.05", gray=1, dim=0.2, fade=1.0)
sh(A("c2d"), "leocadia", "figure@1.2", "figure@1.28", gray=0.3, fade=1.0)
sh(A("c2e"), "arrieta", "goya@1.5", "goya@1.6", gray=0.4, fade=1.0)
sh(A("c2f"), "arrieta", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c2f", "His", off=-0.1), "arrieta", "pair@1.3", "pair@1.4", fade=1.0)
sh(A("c2f", "Behind", off=-0.1), "arrieta", "shadows@1.6", "shadows@1.7", dim=-0.3, fade=1.0)
sh(A("c2g"), "arrieta", "sheet@1.3", "sheet@1.4", fade=1.0)
sh(A("c2h"), "sabbath", "center@1.0", "center@1.05", fade=1.0)
# III. Fourteen Nightmares: the walls, Leocadia, the goat, the soup, the clubs, the dog, the table, no names
sh(A("c3a"), "dog", "sky@1.2", "sky@1.27", fade=1.2)
sh(A("c3b"), "pilgrimage", "center@1.0", "center@1.05", fade=1.0)
sh(A("c3c"), "leocadia", "face@1.3", "face@1.4", fade=1.0)
sh(A("c3d"), "sabbath", "goat@1.5", "goat@1.6", fade=1.0)
sh(A("c3d", "preaches", off=-0.1), "sabbath", "crowd@1.4", "crowd@1.5", fade=1.0)
sh(A("c3e"), "soup", "face@1.4", "face@1.5", fade=1.0)
sh(A("c3f"), "cudgels", "men@1.3", "men@1.38", fade=1.0)
sh(A("c3f", "And", off=-0.1), "dog", "head@1.6", "head@1.72", fade=1.0)
sh(A("c3g"), "saturn", "whole@1.0", "whole@1.03", kind="image", fade=1.2)
sh(A("c3h"), "saturn", "upper@1.2", "upper@1.3", fade=1.0)
sh(A("c3i"), "sabbath", "crowd@1.2", "crowd@1.28", gray=0.4, fade=1.0)
# IV. The Eyes Are Not His: exile, fifty years of ruin, the baron, the strappo, Laurent's plate, the repainted eyes, Paris
sh(A("c4a"), "ferdinand", "body@0.62", "body@0.64", frame=True, gray=0.6, fade=1.2)
sh(A("c4a", "The", 2, off=-0.1), "self1815", "face@1.0", "face@1.06", gray=0.6, fade=1.0)
sh(A("c4b"), "saturn", "upper@1.0", "upper@1.05", gray=0.8, dim=-0.2, fade=1.0)
sh(A("c4c"), "cudgels", "center@1.0", "center@1.05", gray=0.6, fade=1.0)
sh(A("c4c", "He", off=-0.1), "dog", "head@1.0", "head@1.05", gray=0.6, fade=1.0)
sh(A("c4d"), "saturn", "knee@1.3", "knee@1.4", gray=0.6, fade=1.0)
sh(A("c4e"), "laurent", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c4f"), "laurent", "upper@0.82", "upper@0.86", frame=True, fade=1.0)
sh(A("c4g"), "saturn", "face@1.6", "face@1.7", fade=1.0)
sh(A("c4g", "Including", off=-0.1), "saturn", "eyes@2.2", "eyes@2.32", fade=1.0)
sh(A("c4h"), "saturn", "eyes@2.4", "eyes@2.5", fade=1.0)
sh(A("c4h", "In", off=-0.1), "laurent", "face@0.95", "face@1.0", frame=True, fade=1.0)
sh(A("c4i"), "trocadero", "center@1.0", "center@1.05", gray=1, dim=0.25, fade=1.0)
sh(A("c4i", "Three", off=-0.1), "saturn", "whole@0.96", "whole@1.0", kind="image", fade=1.0)
# V. I Am Still Learning: the drawing, Bordeaux, the answer, the circle
sh(A("c5a"), "aun", "center@0.62", "center@0.64", frame=True, fade=1.2)
sh(A("c5a", "Above", off=-0.1), "aun", "face@1.1", "face@1.18", fade=1.0)
sh(A("c5b"), "lopez", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c5b", "His", off=-0.1), "quinta", "center@0.62", "center@0.64", frame=True, gray=1, fade=1.0)
sh(A("c5c"), "saturn", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("c5c", "father", off=-0.4), "saturn", "mouth@1.4", "mouth@1.5", fade=1.0)
sh(A("c5c", "and", off=-0.1), "saturn", "face@1.6", "face@1.7", fade=1.0)
sh(A("c5d"), "saturn", "eyes@1.9", "eyes@2.02", fade=1.0)
sh(A("c5d", "And", off=-0.1), "saturn", "eyes@2.1", "eyes@2.2", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5d", end=True, off=0.3), "saturn", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "Look at His Eyes"), ("c1i", "c2a", "II", "The Deaf Man's House"), ("c2h", "c3a", "III", "Fourteen Nightmares"),
      ("c3i", "c4a", "IV", "Not His Eyes"), ("c4i", "c5a", "V", "Still Learning")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="FRANCISCO DE GOYA · c. 1820–1823", text="Saturn Devouring His Son")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("cold3", off=0.4), A("cold3", end=True, off=0.3), text="QUINTA DEL SORDO · c. 1900")
ov("label", A("c1e", off=0.4), A("c1e", "His", off=-0.3), text="RUBENS · SATURN, 1636–38")
ov("quote", A("c1g", "a", 3, off=-0.2), A("c1g", end=True, off=1.0), text="A kind of shock at his own monstrousness.",
   sub="A GUIDE AT THE PRADO · THE GUARDIAN, 2019")
ov("lower", A("c2a", "He", off=0.4), A("c2a", end=True, off=0.6), text="Francisco de Goya", sub="1746–1828 · SELF-PORTRAIT, 1815")
ov("label", A("c2b", off=0.4), A("c2b", "He", 2, off=-0.3), text="CHARLES IV AND FAMILY · 1800")
ov("label", A("c2b", "He", 2, off=0.3), A("c2b", "And", off=-0.3), text="THE THIRD OF MAY 1808")
ov("lower", A("c2f", "His", off=0.4), A("c2f", "Behind", off=-0.3), text="Eugenio García Arrieta", sub="HIS DOCTOR · SELF-PORTRAIT WITH DR ARRIETA, 1820")
ov("label", A("c4a", off=0.4), A("c4a", "The", 2, off=-0.3), text="FERDINAND VII · 1815")
ov("credit", A("c4e", off=0.2), A("c4f", end=True, off=0.6), text="Photo: J. Laurent, 1874 · Fototeca IPCE, CC BY-SA 2.5 es")
ov("credit", A("c4h", "In", off=0.2), A("c4h", end=True, off=0.6), text="Photo: J. Laurent, 1874 · Fototeca IPCE, CC BY-SA 2.5 es")
ov("label", A("c4i", off=0.4), A("c4i", "Hardly", off=-0.3), text="PALAIS DU TROCADÉRO · 1878")
ov("label", A("c5a", off=0.4), A("c5a", "Above", off=-0.3), text="BORDEAUX · c. 1825")
ov("lower", A("c5b", off=0.4), A("c5b", "His", off=-0.3), text="Goya at eighty", sub="PORTRAIT BY VICENTE LÓPEZ, 1826")
ov("end", A("c5d", end=True, off=5.6), A("c5d", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; music of the 19th century
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_tragic.flac": "File:Brahms - Tragic Overture, Op. 81 (Musopen Symphony).flac",
      "m_moon.ogg": "File:Ludwig van Beethoven - sonata no. 14 in c sharp minor 'moonlight', op. 27 no. 2 - i. adagio sostenuto.ogg",
      "m_bald.ogg": "File:Modest Mussorgsky - night on bald mountain.ogg",
      "m_chopin.ogg": "File:Frederic Chopin Piano Sonata No.2 in B flat minor Op35 - I Grave Doppio Movimento.ogg",
      "m_goyescas.ogg": "File:Intermezzo from Goyescas - U.S. Marine Band.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (13 Dec 2026), nineteenth-century music around Goya: Brahms's Tragic Overture (its two opening chords on the first frame) for the cold open and the looking; Beethoven's Moonlight adagio (a deaf composer under the deaf painter) for the house and the illness; Mussorgsky's Night on Bald Mountain (a witches' sabbath) for the fourteen walls; Chopin's Sonata No. 2 (the funeral-march sonata), first movement, for the exile, the strappo and the repainted eyes; the Intermezzo from Granados's Goyescas (1916, music written after Goya) for the ending, started at 59 s so its last loud pages (−18…−21 dB, from ~112 s) swell under the closing frame and the end screen. Loudness in 5-s windows: Tragic −15…−35, Moonlight −30…−39 (+6), Bald Mountain −17…−41, Chopin −16…−36, Goyescas −13…−45; leading silences measured (Moonlight 4.54 s, Chopin 3.32 s).",
 "tracks": [
  T("m_tragic.flac", 0, A("c2a", off=1.5), "Brahms, Tragic Overture, Op. 81 · Musopen Symphony (Musopen), public domain", start=0.0, fade_in=0.1, gain_db=-2),
  T("m_moon.ogg", A("c1i", end=True, off=-0.5), A("c3a", off=1.5), "Beethoven, Piano Sonata No. 14 'Moonlight', I. Adagio sostenuto · Paul Pitman (Musopen), public domain", start=4.49, gain_db=6),
  T("m_bald.ogg", A("c2h", end=True, off=-0.5), A("c4a", off=1.5), "Mussorgsky, Night on Bald Mountain (Musopen), public domain", start=4.0, gain_db=2),
  T("m_chopin.ogg", A("c3i", end=True, off=-0.5), A("c5a", off=1.5), "Chopin, Piano Sonata No. 2, Op. 35, I. Grave (Musopen), CC0", start=3.27),
  T("m_goyescas.ogg", A("c4i", end=True, off=-0.5), None, "Granados, Intermezzo from Goyescas · United States Marine Band, public domain", start=59.0, fade_out=8.0),
 ],
 "drops": [[A("c1h", off=-0.9), A("c1h")], [A("c4g", off=-0.9), A("c4g")], [A("c5c", off=-0.9), A("c5c")]],
})
