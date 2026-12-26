# Visual plan for the long video of 2 Jan 2027 (E4 arm B): Sargent's The Daughters of Edward Darley Boit (MFA, Boston).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope.
P = lambda **kw: kw
C1 = "photo by David.Monniaux, CC BY-SA 4.0"
IM.update({
 # the whole painting: the MFA's own scan (2002 px, the cleanest); the close-ups: 6960-px gallery photographs of the canvas
 "boit": P(file="src/boit.jpg", commons="File:The Daughters of Edward Darley Boit, John Singer Sargent, 1882 (unfree frame crop).jpg", depth=True, long=3840,
     points={"center": [0.5, 0.5], "julia": [0.61, 0.76], "mary": [0.14, 0.50], "flor": [0.385, 0.37], "pair": [0.45, 0.42], "vase": [0.31, 0.45],
             "mirror": [0.69, 0.18], "void": [0.67, 0.40], "empty": [0.79, 0.42], "florface": [0.40, 0.335], "upper": [0.5, 0.36], "lower": [0.5, 0.68], "vaser": [0.86, 0.40]}),
 "julia": P(file="src/julia.jpg", commons="File:Sargent IMG 9027.jpg", long=3840, credit=C1, points={"face": [0.52, 0.42], "eyes": [0.52, 0.38]}),
 "doll": P(file="src/doll.jpg", commons="File:Sargent IMG 9049.jpg", long=3840, credit=C1, points={"doll": [0.50, 0.58], "center": [0.52, 0.48], "face": [0.57, 0.28]}),
 "maryl": P(file="src/maryl.jpg", commons="File:Sargent IMG 9050.jpg", long=3840, credit=C1, points={"face": [0.55, 0.17], "body": [0.55, 0.25]}),
 "two": P(file="src/two.jpg", commons="File:Sargent IMG 9048.jpg", long=3840, credit=C1,
     points={"pair": [0.52, 0.25], "jane": [0.59, 0.17], "hands": [0.54, 0.33]}),
 "vase": P(file="src/vase.jpg", commons="File:SC218371 - vase with birds and flowers.jpg", points={"top": [0.5, 0.26], "belly": [0.5, 0.62], "center": [0.5, 0.5]}),
 "mother": P(file="src/mother.jpg", commons="File:John Singer Sargent - Mrs. Edward Darley Boit (Mary Louisa Cushing) - 63.2688 - Museum of Fine Arts.jpg", points={"bust": [0.55, 0.30]}),
 "self": P(file="src/self.jpg", commons="File:John Singer Sargent, Autoportrait, 1886.jpg", points={"face": [0.50, 0.46]}),
 "meninas": P(file="src/meninas.jpg", commons="File:Las Meninas (1656), by Velazquez.jpg", long=3840, points={"girl": [0.50, 0.68], "mirror": [0.42, 0.56]}),
 "hysteria": P(file="src/hysteria.jpg", commons="File:Une leçon clinique à la Salpêtrière.jpg", points={"woman": [0.80, 0.50], "center": [0.5, 0.5]}),
 "poppi": P(file="src/poppi.jpg", commons="File:Edward Darley Boit - Poppi in the Casentino, Tuscany - Google Art Project.jpg", points={"center": [0.5, 0.55]}),
})
D = -0.35   # the gallery photograph of the two eldest is dark: brightened
# ---------------------------------------------------------------- shots
sh(0, "julia", "eyes@1.0", "eyes@1.08")   # the lead: 3 s of music on Julia's eyes
sh(A("cold1", "disappearing", off=-0.1), "boit", "whole@1.0", "whole@1.03", kind="image", hit="big")
sh(A("cold2"), "doll", "center@1.0", "center@1.05", fade=0.8)
sh(A("cold2", "The", 3, off=-0.1), "boit", "pair@1.7", "pair@1.78", fade=0.8)
sh(A("cold2", "And", off=-0.1), "boit", "flor@2.1", "flor@2.2", fade=0.8)
sh(A("cold3"), "boit", "upper@1.0", "upper@1.05", fade=0.8)
sh(A("cold4"), "boit", "empty@2.1", "empty@2.2", dim=-0.2, fade=0.8)
sh(A("cold4", end=True, off=0.1), "boit", "whole@1.0", "whole@1.03", kind="image", dim=0.3, fade=1.2)
# I. Four Girls
sh(A("c1a"), "boit", "julia@1.4", "julia@1.5", fade=1.2)
sh(A("c1a", "The", 2, off=-0.1), "julia", "face@1.0", "face@1.08", fade=1.0)
sh(A("c1b"), "doll", "doll@1.4", "doll@1.5", fade=1.0)
sh(A("c1b", "As", off=-0.1), "doll", "face@1.5", "face@1.6", fade=1.0)
sh(A("c1c"), "boit", "mary@1.5", "mary@1.58", fade=1.0)
sh(A("c1c", "Red", off=-0.1), "maryl", "body@1.13", "body@1.2", fade=1.0)
sh(A("c1c", "Nobody", off=-0.1), "boit", "upper@1.0", "upper@1.04", fade=1.0)
sh(A("c1d"), "boit", "pair@1.5", "pair@1.6", fade=1.0)
sh(A("c1d", "The", 2, off=-0.1), "two", "jane@2.5", "jane@2.6", dim=D, fade=1.0)
sh(A("c1e"), "boit", "flor@1.8", "flor@1.88", fade=1.0)
sh(A("c1e", "She", off=-0.1), "boit", "vase@1.5", "vase@1.56", fade=1.0)
sh(A("c1e", "You", off=-0.1), "boit", "florface@2.8", "florface@2.92", fade=1.0)
sh(A("c1f"), "boit", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c1f", "Here", off=-0.1), "two", "pair@1.75", "pair@1.85", dim=D, fade=1.0)
sh(A("c1g"), "boit", "lower@1.0", "lower@1.06", fade=1.0)
# II. A Black Hole
sh(A("c2a"), "self", "face@1.35", "face@1.42", kind="image", fade=1.2)
sh(A("c2a", "in", 3, off=-0.1), "mother", "bust@0.62", "bust@0.64", frame=True, fade=1.0)
sh(A("c2b"), "meninas", "girl@1.0", "girl@1.06", fade=1.0)
sh(A("c2b", "There", off=-0.1), "meninas", "mirror@2.2", "mirror@2.35", fade=1.0)
sh(A("c2c"), "boit", "mirror@1.5", "mirror@1.65", dim=-0.15, fade=1.0)
sh(A("c2c", "There", off=-0.1), "boit", "mirror@2.1", "mirror@2.25", dim=-0.15, fade=1.0)
sh(A("c2d"), "boit", "whole@1.0", "whole@1.03", kind="image", gray=0.5, fade=1.0)
sh(A("c2d", "Cold", off=-0.1), "two", "hands@1.6", "hands@1.72", dim=-0.1, gray=0.6, fade=1.0)
sh(A("c2d", "He", 2, off=-0.1), "boit", "void@1.4", "void@1.52", fade=1.0)
sh(A("c2e"), "boit", "center@1.0", "center@1.05", fade=1.0)
sh(A("c2e", "The", 2, off=-0.1), "boit", "vase@1.6", "vase@1.68", fade=1.0)
sh(A("c2f"), "vase", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
sh(A("c2f", "When", off=-0.1), "vase", "belly@1.0", "belly@1.06", kind="image", fade=1.0)
sh(A("c2f", "A", 2, off=-0.1), "vase", "top@1.0", "top@1.08", kind="image", fade=1.0)
sh(A("c2g"), "doll", "center@1.0", "center@1.06", fade=1.0)
sh(A("c2g", "Just", off=-0.1), "boit", "whole@1.0", "whole@1.03", kind="image", fade=1.0)
# III. Two in the Dark
sh(A("c3a"), "boit", "upper@1.1", "upper@1.18", fade=1.2)
sh(A("c3a", "Because", off=-0.1), "two", "pair@1.7", "pair@1.78", dim=D, fade=1.0)
sh(A("c3b", "They", off=-0.1), "hysteria", "woman@1.3", "woman@1.4", kind="image", gray=1, fade=1.0)
sh(A("c3c"), "two", "jane@2.45", "jane@2.6", dim=D, fade=1.0)
sh(A("c3d"), "boit", "flor@1.7", "flor@1.8", fade=1.0)
sh(A("c3d", "She", 2, off=-0.1), "boit", "flor@1.9", "flor@2.0", fade=1.0)
sh(A("c3e"), "boit", "flor@2.1", "flor@2.2", gray=0.4, fade=1.0)
sh(A("c3e", "Crazy", off=-0.1), "boit", "florface@2.6", "florface@2.75", gray=0.7, fade=1.0)
sh(A("c3e", "Two", off=-0.1), "boit", "vase@1.4", "vase@1.46", gray=1, dim=0.2, fade=1.0)
sh(A("c3f"), "maryl", "face@1.15", "face@1.22", fade=1.0)
sh(A("c3f", "were", off=-0.1), "doll", "center@1.05", "center@1.12", fade=1.0)
sh(A("c3f", "But", off=-0.1), "boit", "empty@1.8", "empty@1.95", dim=-0.15, fade=1.2)
# IV. The Missing Child
sh(A("c4a"), "boit", "whole@1.0", "whole@1.03", kind="image", fade=1.2)
sh(A("c4a", "But", off=-0.1), "boit", "lower@1.05", "lower@1.12", fade=1.0)
sh(A("c4b"), "boit", "upper@1.05", "upper@1.12", fade=1.0)
sh(A("c4b", "The", off=-0.1), "boit", "empty@2.1", "empty@2.2", dim=-0.2, fade=1.0)
sh(A("c4c"), "boit", "empty@2.25", "empty@2.45", dim=-0.2, fade=1.0)
sh(A("c4d"), "mother", "bust@0.62", "bust@0.64", frame=True, gray=0.5, fade=1.0)
sh(A("c4d", "His", off=-0.1), "poppi", "center@1.0", "center@1.05", kind="image", dim=0.25, gray=0.3, fade=1.0)
sh(A("c4e"), "boit", "center@1.0", "center@1.06", fade=1.0)
sh(A("c4e", "He", 2, off=-0.1), "boit", "empty@2.1", "empty@2.2", gray=1, fade=1.0)
sh(A("c4f"), "boit", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("c4f", "One", off=-0.1), "boit", "empty@1.7", "empty@1.9", dim=-0.2, fade=1.2)
sh(A("c4g"), "two", "pair@1.75", "pair@1.85", dim=D, fade=1.0)
sh(A("c4g", "And", off=-0.1), "boit", "empty@2.1", "empty@2.18", dim=-0.2, fade=1.0)
sh(A("c4h"), "doll", "face@1.5", "face@1.6", fade=1.0)
sh(A("c4h", "where", off=-0.1), "julia", "eyes@1.0", "eyes@1.08", fade=1.0)
sh(A("c4h", end=True, off=0.3), "boit", "whole@1.0", "whole@1.04", kind="image", fade=1.6)   # the closing frame

# ---------------------------------------------------------------- overlays (bare minimum)
CH = [("cold4", "c1a", "I", "Four Girls"), ("c1g", "c2a", "II", "A Black Hole"), ("c2g", "c3a", "III", "Two in the Dark"), ("c3f", "c4a", "IV", "The Missing Child")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.4), kicker="JOHN SINGER SARGENT · 1882", text="The Daughters of Edward Darley Boit")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("lower", A("c2a", "He", off=-0.2), A("c2a", "in", 3, off=-0.5), text="John Singer Sargent", sub="SELF-PORTRAIT · 1886")
ov("lower", A("c2a", "in", 3, off=0.5), A("c2a", end=True, off=0.8), text="Mary Louisa Boit", sub="THE GIRLS' MOTHER · BY SARGENT")
ov("quote", A("c2d", "Cold", off=-0.1), A("c2d", "He", 2, off=-0.4), text="… cold and cruel. They disturb me.", sub="PHILIPPE BURTY · PARIS CRITIC")
ov("label", A("c2b", off=0.3), A("c2b", "There", off=-0.3), text="VELÁZQUEZ · MADRID · 1656")
ov("label", A("c3b", "They", off=0.6), A("c3b", end=True, off=-0.6), text="PARIS · 1887")
ov("label", A("c4d", "His", off=0.4), A("c4d", end=True, off=0.6), text="WATERCOLOUR BY E. D. BOIT")
for l, w, l2, e in (("cold2", None, "cold2", ("The", 3)), ("c1a", ("The", 2), "c1a", None), ("c1c", ("Red", 1), "c1c", ("Nobody", 1)), ("c1d", ("The", 2), "c1d", None)):
    ov("credit", A(l, *(w or (None,)), off=0.3), A(l2, *e, off=-0.3) if e else A(l2, end=True, off=0.2), text=C1)
ov("end", A("c4h", end=True, off=5.6), A("c4h", end=True, off=25.6), kicker="NEXT", text="")
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]

# ---------------------------------------------------------------- music
CM = {"m_aquarium.ogg": "File:Saint-Saens - The Carnival of the Animals - 07 Aquarium.ogg",
      "m_winter.ogg": "File:The Modena Chamber Orchestra - Vivaldi's Winter, RV 297 - I. Allegro non molto.ogg",
      "m_waltz.flac": "File:Chopin - Waltz No. 19 in A minor, B. 150 (Aya Higuchi).flac",
      "m_aase.flac": "File:Grieg - Peer Gynt Suite No. 1, Op. 46 - II. The Death of Aase (Musopen Symphony).flac",
      "m_swan.ogg": "File:Camille Saint-Saëns - Le Cygne (No. 13) - Matilda Colliard and Stefano Ligoratti.ogg"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (26 Dec 2026): Saint-Saëns' Aquarium, a children's piece turned uncanny, for the cold open and the four girls; Vivaldi's "
                 "Winter for the empty mirror and the cold critic; Chopin's Waltz in A minor for the two eldest (Jane was the pianist); Grieg's Death of Åse "
                 "for the missing brother (its swell, 45-130 s, under the answer); Saint-Saëns' Swan (the same suite as the opening) for the last look. "
                 "5-s windows: Aquarium -34, Winter -40 then -24, Waltz -23, Åse -32 to -23, Swan -21 dB, hence the gains.",
 "tracks": [
  T("m_aquarium.ogg", 0, A("c2a", off=1.5), "Saint-Saëns, Aquarium · Seattle Youth Symphony, cond. Vilem Sokol (CC BY-SA 2.0)", start=0.06, gain_db=9, fade_in=0.1),
  T("m_winter.ogg", A("c1g", end=True, off=-0.5), A("c3a", off=1.5), "Vivaldi, Winter: I. Allegro non molto · The Modena Chamber Orchestra (public domain)", start=14.0, gain_db=0),
  T("m_waltz.flac", A("c2g", end=True, off=-0.5), A("c4a", off=1.5), "Chopin, Waltz in A minor, B. 150 · Aya Higuchi (public domain)", start=0.25, gain_db=-2),
  T("m_aase.flac", A("c3f", end=True, off=-0.5), A("c4h", off=1.5), "Grieg, The Death of Åse · Musopen Symphony (public domain)", start=45.0, gain_db=1),
  T("m_swan.ogg", A("c4g", end=True, off=-0.5), None, "Saint-Saëns, The Swan · Matilda Colliard and Stefano Ligoratti (CC BY 4.0)", start=1.0, gain_db=-3, fade_out=8.0),
 ],
 "drops": [[A("cold4", off=-0.9), A("cold4")], [A("c2c", "And", off=-0.8), A("c2c", "And")], [A("c4b", "The", off=-0.9), A("c4b", "The")], [A("c4g", "And", off=-0.8), A("c4g", "And")]],
})
