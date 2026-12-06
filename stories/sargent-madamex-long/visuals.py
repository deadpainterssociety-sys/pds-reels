# Visual plan for the long video of 10 Dec 2026: Sargent's Madame X (Metropolitan Museum of Art). Executed by plan.py: A, sh,
# ov, IM, MUSIC, SFX are in scope. Guided looking is the spine (chapter I, the strap in IV, the circle in V stay on the
# painting); calm cuts, soft sounds, bare-minimum text (Gigi, 28 Nov 2026), no date cards, no circles, no pin (29 Nov).
# Points found by looking (grid.py).
P = lambda **kw: kw
IM.update({
 "mx": P(file="src/mx.jpg", commons="File:Madame X (Madame Pierre Gautreau) MET DT278076.jpg", depth=True, long=3840,
     points={"face": [0.535, 0.19], "eye": [0.545, 0.183], "ear": [0.475, 0.185], "crescent": [0.50, 0.13], "head": [0.50, 0.17], "lips": [0.555, 0.21], "neck": [0.50, 0.245], "rstrap": [0.35, 0.29], "lstrap": [0.585, 0.28], "shoulders": [0.47, 0.29], "bust": [0.47, 0.31], "waist": [0.48, 0.42], "rhand": [0.25, 0.535], "lhand": [0.68, 0.55], "table": [0.17, 0.60], "upper": [0.48, 0.27], "center": [0.5, 0.5], "skirt": [0.55, 0.75], "sig": [0.85, 0.96]}),
 "sketch1": P(file="src/sketch1.jpg", commons="File:Madame X (Madame Pierre Gautreau) MET DT225562.jpg", points={"face": [0.62, 0.33], "center": [0.5, 0.45]}),
 "salon84": P(file="src/salon84.jpg", commons="File:Portrait of Madame X (original hanging strap).jpg", points={"face": [0.55, 0.16], "strap": [0.33, 0.29], "body": [0.5, 0.35], "center": [0.5, 0.5]}),
 "study": P(file="src/study.jpg", commons="File:John Singer Sargent, Study of Mme Gautreau.jpg", points={"face": [0.5, 0.2], "body": [0.5, 0.35], "center": [0.5, 0.5]}),
 "toast": P(file="src/toast.jpg", commons="File:Madame Gautreau Drinking a Toast.jpg", points={"face": [0.62, 0.32], "center": [0.5, 0.5]}),
 "courtois": P(file="src/courtois.jpg", commons="File:Gustave Courtois - Portrait de Mme Gautreau.jpg", points={"face": [0.45, 0.18], "shoulder": [0.48, 0.3], "body": [0.5, 0.35], "center": [0.5, 0.5]}),
 "gandara": P(file="src/gandara.jpg", commons="File:Antoniodelagandara- Madame Pierre Gautreau 1898.jpg", points={"face": [0.6, 0.15], "body": [0.5, 0.3], "center": [0.5, 0.5]}),
 "young": P(file="src/young.jpg", commons="File:Virginie-avegno-1878-pd-photo.jpg", points={"face": [0.5, 0.2], "body": [0.5, 0.3], "center": [0.5, 0.5]}),
 "self86": P(file="src/self86.jpg", commons="File:Self-portrait - 1886 - John Singer Sargent.jpg", points={"face": [0.5, 0.4], "center": [0.5, 0.5]}),
 "self07": P(file="src/self07.jpg", commons="File:Sargent, John SInger (1856-1925) - Self-Portrait 1907 b.jpg", points={"face": [0.5, 0.3], "center": [0.5, 0.45]}),
 "atelier": P(file="src/atelier.jpg", commons="File:John Singer Sargent in atelier.jpg", points={"man": [0.77, 0.45], "painting": [0.65, 0.38], "pface": [0.655, 0.25], "center": [0.5, 0.5]}),
 "sortie": P(file="src/sortie.jpg", commons="File:Béraud - La sortie du Salon, au Palais de l'Industrie, Vers 1890.jpg", points={"crowd": [0.4, 0.6], "center": [0.5, 0.5]}),
 "peristyle": P(file="src/peristyle.jpg", commons="File:Salon de 1884. Le péristyle du premier étage du Palais de l'Industrie. QB.841.jpg", points={"crowd": [0.5, 0.55], "center": [0.5, 0.45]}),
 "champs": P(file="src/champs.jpg", commons="File:Paris, l'Avenue des Champs Elysees, vue prise de l'Arc, c1885-90.jpg", points={"center": [0.5, 0.5], "avenue": [0.5, 0.55]}),
 "kaiser": P(file="src/kaiser.jpg", commons="File:Kaiser Wilhelm II in spanischer Uniform, 1905. Foto T. H. Voigt.jpg", points={"face": [0.5, 0.2], "body": [0.5, 0.35], "center": [0.5, 0.5]}),
 "met266": P(file="src/met266.jpg", commons="File:Madame X (Madame Pierre Gautreau) MET 266150.jpg", points={"face": [0.5, 0.3], "center": [0.5, 0.45]}),
 "met192": P(file="src/met192.jpg", commons="File:Madame X (Madame Pierre Gautreau) MET 192614.jpg", points={"head": [0.58, 0.25], "figure": [0.55, 0.42], "center": [0.5, 0.5]}),
 "met202": P(file="src/met202.jpg", commons="File:Madame X (Madame Pierre Gautreau) MET DT202019.jpg", points={"head": [0.55, 0.2], "figure": [0.5, 0.45], "center": [0.5, 0.5]}),
})

# ---------------------------------------------------------------- shots: one per thought (5–8 s), slow single-direction moves,
# zoom ≤ 3.0 on the painting, ~1.0 s crossfades; hard cuts with a hit only on the reveal and the payoff
# cold open: her profile first (colour, close), the reveal of the whole figure on "Look", the skin, the Salon photo, the question
sh(A("cold1"), "mx", "face@2.3", "face@2.2")
sh(A("cold2"), "mx", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold2", "Powdered", off=-0.1), "mx", "shoulders@1.6", "shoulders@1.7", fade=0.8)
sh(A("cold3"), "salon84", "body@0.62", "body@0.64", frame=True, gray=1, fade=0.8)
sh(A("cold3", "The", off=-0.1), "champs", "avenue@1.0", "avenue@1.06", gray=1, fade=0.8)
sh(A("cold4"), "mx", "face@1.6", "face@1.7", fade=0.8)
sh(A("cold5"), "mx", "upper@1.0", "upper@1.05", fade=0.8)
# I. The Professional Beauty: the idea, then the looking, from the skin to the fallen strap
sh(A("c1a"), "mx", "whole@0.96", "whole@1.0", kind="image", fade=1.2)
sh(A("c1b"), "mx", "upper@1.0", "upper@1.08", fade=1.0)
sh(A("c1b", "It", 2, off=-0.1), "mx", "face@1.5", "face@1.62", fade=1.0)
sh(A("c1c"), "mx", "upper@1.15", "upper@1.25", fade=1.0)
sh(A("c1c", "A", 3, off=-0.1), "mx", "neck@1.4", "neck@1.5", fade=1.0)
sh(A("c1d"), "mx", "shoulders@1.6", "shoulders@1.72", fade=1.0)
sh(A("c1d", "The", off=-0.1), "mx", "neck@1.85", "neck@1.97", fade=1.0)
sh(A("c1e"), "mx", "ear@2.4", "ear@2.55", fade=1.0)
sh(A("c1f"), "mx", "crescent@2.4", "crescent@2.55", fade=1.0)
sh(A("c1g"), "mx", "lhand@1.8", "lhand@1.95", fade=1.0)
sh(A("c1g", "She", off=-0.1), "mx", "center@1.0", "center@1.06", fade=1.0)
sh(A("c1h"), "mx", "shoulders@1.4", "shoulders@1.5", fade=1.0)
sh(A("c1h", "When", off=-0.1), "mx", "rstrap@2.0", "rstrap@2.15", fade=1.0)
# II. Prodigious Talent: who she was, the painter, the letters, the strap
sh(A("c2a"), "young", "body@0.62", "body@0.64", frame=True, fade=1.2)
sh(A("c2a", "Her", 2, off=-0.1), "met202", "figure@1.0", "figure@1.06", dim=0.3, fade=1.0)
sh(A("c2b"), "toast", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2b", "An", off=-0.1), "toast", "face@1.3", "face@1.4", fade=1.0)
sh(A("c2c"), "self86", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c2d"), "sketch1", "face@1.0", "face@1.06", dim=0.3, fade=1.0)
sh(A("c2d", "Tell", off=-0.1), "met266", "face@1.0", "face@1.06", dim=0.3, fade=1.0)
sh(A("c2e"), "met192", "figure@1.0", "figure@1.06", dim=0.3, fade=1.0)
sh(A("c2e", "he", 2, off=-0.1), "met192", "head@1.3", "head@1.4", dim=0.3, fade=1.0)
sh(A("c2f"), "study", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c2f", "he", 2, off=-0.1), "salon84", "strap@0.62", "strap@0.64", frame=True, gray=1, fade=1.0)
sh(A("c2g"), "mx", "face@1.3", "face@1.4", gray=0.4, fade=1.0)
# III. The Salon: the crowd, the jeers, the mother
sh(A("c3a"), "peristyle", "center@1.0", "center@1.07", gray=1, dim=0.2, fade=1.2)
sh(A("c3a", "The", 3, off=-0.1), "sortie", "center@1.0", "center@1.06", fade=1.0)
sh(A("c3a", "The", 5, off=-0.1), "salon84", "body@0.62", "body@0.64", frame=True, gray=1, fade=1.0)
sh(A("c3b"), "sortie", "crowd@1.2", "crowd@1.3", gray=0.6, fade=1.0)
sh(A("c3c"), "mx", "upper@1.1", "upper@1.18", gray=0.6, fade=1.0)
sh(A("c3d"), "mx", "face@1.8", "face@1.92", fade=1.0)
sh(A("c3d", "The", 3, off=-0.1), "mx", "neck@2.0", "neck@2.12", gray=0.4, fade=1.0)
sh(A("c3e"), "mx", "rstrap@1.9", "rstrap@2.02", gray=0.6, fade=1.0)
sh(A("c3f"), "mx", "face@1.5", "face@1.6", fade=1.0)
sh(A("c3f", "Her", 2, off=-0.1), "mx", "shoulders@1.6", "shoulders@1.72", fade=1.0)
sh(A("c3g"), "young", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c3g", "My", off=-0.1), "mx", "face@2.0", "face@2.15", gray=0.3, fade=1.0)
sh(A("c3h"), "self86", "face@0.62", "face@0.64", frame=True, gray=0.3, fade=1.0)
sh(A("c3h", "He", off=-0.1), "mx", "whole@0.95", "whole@0.98", kind="image", fade=1.0)
# IV. The Strap Goes Up: the repaint, the studio, Courtois, the Kaiser
sh(A("c4a"), "mx", "rstrap@1.6", "rstrap@1.72", fade=1.2)
sh(A("c4b"), "mx", "rstrap@2.1", "rstrap@2.25", fade=1.0)
sh(A("c4c"), "atelier", "painting@1.0", "painting@1.07", fade=1.0)
sh(A("c4c", "The", 2, off=-0.1), "atelier", "man@1.2", "man@1.3", fade=1.0)
sh(A("c4d"), "atelier", "pface@1.5", "pface@1.6", fade=1.0)
sh(A("c4e"), "mx", "face@1.6", "face@1.7", fade=1.0)
sh(A("c4f"), "courtois", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4f", "The", off=-0.1), "courtois", "face@1.0", "face@1.07", fade=1.0)
sh(A("c4g"), "gandara", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4g", "The", off=-0.1), "kaiser", "body@0.62", "body@0.64", frame=True, gray=1, fade=1.0)
sh(A("c4g", "He", 2, off=-0.1), "self07", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c4h"), "mx", "face@1.4", "face@1.5", fade=1.0)
sh(A("c4h", "Now", off=-0.1), "mx", "upper@1.0", "upper@1.06", fade=1.0)
# V. Her Name: the legend, the sale, the name, the circle
sh(A("c5a"), "mx", "face@1.6", "face@1.7", gray=0.7, dim=0.2, fade=1.2)
sh(A("c5b"), "sketch1", "face@1.1", "face@1.16", dim=0.3, fade=1.0)
sh(A("c5c"), "self07", "face@0.62", "face@0.64", frame=True, fade=1.0)
sh(A("c5c", "I", off=-0.1), "mx", "whole@0.95", "whole@0.98", kind="image", fade=1.0)
sh(A("c5d"), "mx", "face@1.5", "face@1.6", fade=1.0)
sh(A("c5e"), "mx", "center@1.0", "center@1.06", fade=1.0)
sh(A("c5f"), "mx", "face@1.6", "face@1.7", fade=1.0)
sh(A("c5f", "He", off=-0.1), "mx", "rhand@1.6", "rhand@1.7", fade=1.0)
sh(A("c5f", "She", 3, off=-0.1), "mx", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("c5g"), "mx", "rstrap@1.8", "rstrap@1.9", fade=1.0)
sh(A("c5g", "The", 2, off=-0.1), "mx", "neck@1.6", "neck@1.7", fade=1.0)
sh(A("c5g", "Today", off=-0.1), "mx", "upper@1.1", "upper@1.18", fade=1.0)
sh(A("c5g", "And", off=-0.1), "mx", "face@1.7", "face@1.8", fade=1.2)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c5g", end=True, off=0.3), "mx", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold5", "c1a", "I", "The Professional Beauty"), ("c1h", "c2a", "II", "Prodigious Talent"), ("c2g", "c3a", "III", "The Salon"),
      ("c3h", "c4a", "IV", "The Strap Goes Up"), ("c4h", "c5a", "V", "Her Name")]
ov("title", A("cold5", end=True, off=0.2), A("cold5", end=True, off=2.4), kicker="JOHN SINGER SARGENT · 1883–1884", text="Madame X")
CHAT = lambda prev: 3.2 if prev == "cold5" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("lower", A("c2a", off=0.6), A("c2a", "Her", 2, off=-0.3), text="Virginie Amélie Gautreau", sub="1859–1915 · PHOTOGRAPHED c. 1878")
ov("label", A("c2b", off=0.3), A("c2b", "An", off=-0.3), text="SARGENT · HER TOAST · 1883")
ov("lower", A("c2c", off=0.6), A("c2c", end=True, off=0.6), text="John Singer Sargent", sub="1856–1925 · SELF-PORTRAIT, 1886")
ov("label", A("c2d", off=0.3), A("c2d", "Tell", off=-0.3), text="SARGENT'S SKETCH OF HER")
ov("label", A("c2f", off=0.3), A("c2f", "he", 2, off=-0.3), text="UNFINISHED STUDY · TATE")
ov("label", A("c2f", "he", 2, off=0.3), A("c2f", end=True, off=0.6), text="AT THE SALON · 1884")
ov("label", A("c3a", off=0.4), A("c3a", "The", 3, off=-0.3), text="THE SALON · PARIS 1884")
ov("quote", A("c3d", "The", 3, off=-0.2), A("c3d", end=True, off=1.0), text="I was disappointed in the colour. She looks decomposed. All the women jeer.",
   sub="RALPH CURTIS · LETTER, 1884")
ov("label", A("c4c", off=0.4), A("c4c", "The", 2, off=-0.3), text="SARGENT'S STUDIO · c. 1885")
ov("label", A("c4f", off=0.4), A("c4f", "The", off=-0.3), text="GUSTAVE COURTOIS · 1891")
ov("label", A("c4g", off=0.4), A("c4g", "The", off=-0.3), text="LA GANDARA · 1898")
ov("lower", A("c4g", "The", off=0.4), A("c4g", "He", 2, off=-0.3), text="Wilhelm II", sub="GERMAN EMPEROR · 1888–1918")
ov("quote", A("c5c", "I", off=-0.2), A("c5c", end=True, off=1.0), text="I suppose it is the best thing I have done.",
   sub="JOHN SINGER SARGENT · TO THE MET, 1916")
ov("end", A("c5g", end=True, off=5.6), A("c5g", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; French music of her Paris
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_elegie.ogg": "File:Faure - Elegie.ogg",
      "m_arabesque.ogg": "File:Claude Debussy - Première Arabesque - Patrizia Prati.ogg",
      "m_gnoss3.ogg": "File:Gnossienne 3 (Satie).ogg",
      "m_nocturne.ogg": "File:Chopin - Nocturne-op-55-no-1.ogg",
      "m_medit.ogg": "File:Jules Massenet - Meditation from Thais - David Hernando Vitores - Kayoko Morimoto (Wasei Duo).ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (6 Dec 2026): Fauré's Élégie (Paris, 1880: her city, the years of the portrait) opens on her profile and "
                 "carries the looking; Debussy's first Arabesque for the young painter and his letters; Satie's third Gnossienne, "
                 "strange and mocking, for the Salon; Chopin's F-minor nocturne, Op. 55 No. 1 (Musopen) for the strap, the studio and her "
                 "pride; Massenet's Méditation from Thaïs (1894, a courtesan's change of heart) for the sale and the name, its "
                 "climax set on the payoff, and it plays out under the end screen. Loudness in 5-s windows: Élégie −18…−33 dB, "
                 "Arabesque −28…−39 (+8), Gnossienne −29…−46 (+12), Nocturne −28…−35 (+7), Méditation −12…−30 (−6).",
 "tracks": [
  T("m_elegie.ogg", 0, A("c2a", off=1.5), "Fauré, Élégie · Hans Goldstein (cello), Eli Kalman (piano), CC BY-SA 2.0", start=3.1, fade_in=0.1),
  T("m_arabesque.ogg", A("c1h", end=True, off=-0.5), A("c3a", off=1.5), "Debussy, Première Arabesque · Patrizia Prati, CC BY-SA 4.0", start=2.3, gain_db=8),
  T("m_gnoss3.ogg", A("c2g", end=True, off=-0.5), A("c4a", off=1.5), "Satie, Gnossienne No. 3 · La Pianista, CC BY-SA 3.0", start=0.0, gain_db=11),
  T("m_nocturne.ogg", A("c3h", end=True, off=-0.5), A("c5a", off=1.5), "Chopin, Nocturne in F minor, Op. 55 No. 1 · Luke Faulkner (Musopen), CC0", start=2.55, gain_db=7, fade_in=0.1),
  T("m_medit.ogg", A("c4h", end=True, off=-0.5), None, "Massenet, Méditation from Thaïs · David Hernando Vitores, Kayoko Morimoto (Wasei Duo), CC BY-SA 4.0", start=35.0, gain_db=-6, fade_out=8.0),
 ],
 "drops": [[A("c1b", off=-0.9), A("c1b")], [A("c4e", off=-0.9), A("c4e")], [A("c5f", "She", 3, off=-0.9), A("c5f", "She", 3)]],
})
