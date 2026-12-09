# Visual plan for the long video of 12 Dec 2026 (E4 arm B): Bruegel's Suicide of Saul (Kunsthistorisches Museum, Vienna).
# Executed by plan.py: A, sh, ov, IM, MUSIC, SFX are in scope. Images and music only for now (shots once the voice is timed).
P = lambda **kw: kw
SAUL = "File:The Suicide of Saul, 1562.jpg"
IM.update({
 # the main panel (src/saul.jpg = the 46,391-px Commons scan, decoded at 1/4 and resized to 3840 px), and five detail crops
 # cut from the same scan at 11,598 px (src/ledge.jpg etc.): Saul and the armour-bearer are 2 % of the panel's width
 "saul": P(file="src/saul.jpg", commons=SAUL, depth=True, long=3840,
     points={"king": [0.112, 0.645], "bearer": [0.068, 0.62], "pair": [0.095, 0.645], "ledge": [0.12, 0.62], "camel": [0.542, 0.354],
             "castle": [0.47, 0.18], "fire": [0.22, 0.24], "town": [0.3, 0.29], "river": [0.5, 0.37], "pass": [0.6, 0.58],
             "army": [0.72, 0.7], "spears": [0.8, 0.55], "archer": [0.545, 0.45], "stone": [0.31, 0.94], "center": [0.5, 0.5],
             "left": [0.3, 0.55]}),
 "ledge": P(file="src/ledge.jpg", commons=SAUL, points={"king": [0.6, 0.45], "body": [0.62, 0.48], "bearer": [0.36, 0.38],
     "pair": [0.47, 0.42], "center": [0.5, 0.5]}),
 "camels": P(file="src/camels.jpg", commons=SAUL, points={"camel": [0.42, 0.62], "column": [0.5, 0.55], "center": [0.5, 0.5]}),
 "stone": P(file="src/stone.jpg", commons=SAUL, points={"text": [0.52, 0.72], "center": [0.5, 0.55]}),
 "archers": P(file="src/archers.jpg", commons=SAUL, points={"archer": [0.57, 0.58], "rock": [0.52, 0.5], "center": [0.5, 0.5]}),
 "fire": P(file="src/fire.jpg", commons=SAUL, points={"flames": [0.38, 0.35], "town": [0.55, 0.6], "center": [0.5, 0.5]}),
 "bruegel": P(file="src/bruegel.jpg", commons="File:Portret van de schilder Pieter Brueghel (I), Johannes Wierix (attributed to), 1572 RP-P-1907-593.jpg",
     points={"face": [0.42, 0.24], "body": [0.45, 0.3]}),
 "dorewitch": P(file="src/dorewitch.jpg", commons="File:075.Saul and the Witch of Endor.jpg",
     points={"ghost": [0.2, 0.3], "saul": [0.72, 0.5], "center": [0.5, 0.45]}),
 "doredeath": P(file="src/doredeath.jpg", commons="File:076.The Death of Saul.jpg", points={"saul": [0.42, 0.6], "center": [0.5, 0.5]}),
 "purgatorio": P(file="src/purgatorio.jpg", commons="File:Purgatorio Canto 12 (148974491).jpg",
     points={"poets": [0.5, 0.45], "floor": [0.5, 0.7], "center": [0.5, 0.5]}),
 "angels": P(file="src/angels.jpg", commons="File:Pieter Bruegel I-Fall of rebel Angels (merge).jpg",
     points={"michael": [0.5, 0.45], "monsters": [0.45, 0.78], "center": [0.5, 0.5]}),
 "buyer": P(file="src/buyer.jpg", commons="File:Pieter Bruegel the Elder - The Painter and the Buyer, ca. 1566 - Google Art Project.jpg",
     points={"face": [0.3, 0.3], "center": [0.5, 0.4]}),
 "mander": P(file="src/mander.jpg", commons="File:Portret van Karel van Mander, RP-P-1907-454.jpg", points={"face": [0.47, 0.38], "body": [0.47, 0.42]}),
 "rubens": P(file="src/rubens.jpg", commons="File:Peter Paul Rubens - Self-Portrait (Kunsthistorisches Museum).jpg",
     points={"face": [0.47, 0.23], "body": [0.45, 0.3]}),
})

# ---------------------------------------------------------------- shots
# cold open: the king first (colour, close), the reveal of the whole panel on "killing", the camels, the ledge, the question
sh(0, "saul", "pair@2.8", "pair@2.7")   # the lead: 3 s of music on the dead king
sh(A("cold1", "killing", off=-0.1), "saul", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("cold2", "They", off=-0.1), "camels", "column@1.1", "camel@1.2", fade=0.8)
sh(A("cold3"), "ledge", "center@1.0", "pair@1.1", fade=0.8)
sh(A("cold4"), "saul", "left@1.4", "left@1.5", fade=0.8)
sh(A("cold4", end=True, off=0.1), "saul", "whole@1.0", "whole@1.03", kind="image", dim=0.3, fade=1.2)
# I. Not Dinosaurs: the bait, settled; the idea
sh(A("c1a"), "saul", "pass@1.5", "pass@1.6", fade=1.2)
sh(A("c1a", "And", off=-0.1), "camels", "column@1.0", "camel@1.1", fade=1.0)
sh(A("c1b"), "camels", "camel@1.15", "camel@1.25", gray=0.6, fade=1.0)
sh(A("c1b", "It", off=-0.1), "saul", "whole@1.0", "whole@1.04", kind="image", gray=0.4, fade=1.0)
sh(A("c1c"), "camels", "camel@1.35", "camel@1.45", fade=1.0)
sh(A("c1d"), "saul", "center@1.45", "ledge@1.6", fade=1.0)
sh(A("c1i"), "saul", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c1i", "And", off=-0.1), "saul", "ledge@1.9", "ledge@2.05", fade=1.0)
# II. Look Left: from the grand to the ledge
sh(A("c2a"), "saul", "town@1.6", "town@1.7", fade=1.2)
sh(A("c2a", "a", 2, off=-0.1), "fire", "center@1.0", "flames@1.1", fade=1.0)
sh(A("c2b"), "saul", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c2c"), "saul", "army@1.6", "army@1.7", fade=1.0)
sh(A("c2c", "And", off=-0.1), "saul", "spears@1.9", "spears@2.0", fade=1.0)
sh(A("c2d"), "saul", "left@1.6", "ledge@1.8", fade=1.0)
sh(A("c2e"), "ledge", "pair@1.15", "king@1.3", fade=1.0)
sh(A("c2f", "The", 2, off=-0.1), "doredeath", "center@0.62", "center@0.64", frame=True, fade=1.0)
sh(A("c2f", "His", off=-0.1), "archers", "rock@1.1", "archer@1.2", fade=1.0)
sh(A("c2g"), "ledge", "pair@1.3", "bearer@1.4", fade=1.0)
sh(A("c2g", "So", off=-0.1), "ledge", "king@1.5", "king@1.6", fade=1.0)
sh(A("c2h"), "ledge", "bearer@1.5", "bearer@1.6", fade=1.0)
sh(A("c2h", "The", off=-0.1), "ledge", "pair@1.2", "pair@1.3", fade=1.0)
sh(A("c2i"), "stone", "center@1.0", "text@1.1", dim=-0.3, fade=1.0)
sh(A("c2i", "And", 2, off=-0.1), "stone", "text@1.15", "text@1.25", dim=-0.3, fade=1.0)
sh(A("c2j"), "saul", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
# III. The Witch: the night before, then pride
sh(A("c3a"), "dorewitch", "center@1.0", "center@1.06", fade=1.2)
sh(A("c3b"), "dorewitch", "saul@1.3", "saul@1.4", fade=1.0)
sh(A("c3c"), "dorewitch", "center@1.15", "ghost@1.25", fade=1.0)
sh(A("c3c", "He", off=-0.1), "dorewitch", "ghost@1.35", "ghost@1.45", fade=1.0)
sh(A("c3d"), "dorewitch", "ghost@1.6", "ghost@1.7", fade=1.0)
sh(A("c3e"), "ledge", "king@1.5", "king@1.6", gray=0.3, fade=1.0)
sh(A("c3f"), "purgatorio", "center@1.0", "floor@1.1", fade=1.2)
sh(A("c3g"), "angels", "center@1.0", "michael@1.1", fade=1.0)
sh(A("c3g", "turning", off=-0.1), "angels", "monsters@1.4", "monsters@1.5", fade=1.0)
sh(A("c3h"), "saul", "whole@1.0", "whole@1.04", kind="image", fade=1.0)
sh(A("c3h", "punished", off=-0.1), "ledge", "pair@1.15", "pair@1.25", fade=1.0)
sh(A("c3i"), "saul", "center@1.25", "center@1.15", fade=1.0)
# IV. The Speck: the human crack, the owner, the answer, the circle back
sh(A("c4a"), "bruegel", "body@0.62", "body@0.64", frame=True, fade=1.2)
sh(A("c4a", "His", off=-0.1), "mander", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4a", "he", 2, off=-0.1), "buyer", "center@0.7", "center@0.72", frame=True, fade=1.0)
sh(A("c4b"), "buyer", "face@1.3", "face@1.4", fade=1.0)
sh(A("c4c", "It", off=-0.1), "rubens", "body@0.62", "body@0.64", frame=True, fade=1.0)
sh(A("c4c", "By", off=-0.1), "saul", "center@1.2", "center@1.28", fade=1.0)
sh(A("c4d"), "saul", "ledge@1.8", "ledge@1.95", fade=1.0)
sh(A("c4d", "Because", off=-0.1), "saul", "whole@1.0", "whole@1.04", kind="image", hit="big")
sh(A("c4e"), "saul", "army@1.4", "army@1.5", fade=1.0)
sh(A("c4f"), "ledge", "king@1.45", "king@1.6", fade=1.0)
sh(A("c4f", "Four", off=-0.1), "camels", "column@1.1", "camel@1.2", fade=1.0)
sh(A("c4f", "And", 2, off=-0.1), "saul", "pair@2.6", "pair@2.75", fade=1.0)
# the closing frame (Gigi, 29 Nov 2026): the whole painting alone, clean, with the music, then the end screen
sh(A("c4f", end=True, off=0.3), "saul", "whole@1.0", "whole@1.04", kind="image", fade=1.6)

# ---------------------------------------------------------------- overlays (bare minimum: no stamps, no date cards, no circles, no pin)
CH = [("cold4", "c1a", "I", "Not Dinosaurs"), ("c1i", "c2a", "II", "Look Left"), ("c2j", "c3a", "III", "The Witch"),
      ("c3i", "c4a", "IV", "Where Nobody Looks")]
ov("title", A("cold4", end=True, off=0.2), A("cold4", end=True, off=2.4), kicker="PIETER BRUEGEL · 1562", text="The Suicide of Saul")
CHAT = lambda prev: 3.2 if prev == "cold4" else 0.35
for prev, nxt, n, name in CH:
    ov("chapter", A(prev, end=True, off=CHAT(prev)), A(nxt, off=1.6), kicker=f"CHAPTER {n}", text=name)
ov("label", A("c2f", "The", 2, off=0.3), A("c2f", "His", off=-0.3), text="DORÉ · THE DEATH OF SAUL")
ov("label", A("c3b", off=0.2), A("c3b", end=True, off=0.2), text="DORÉ · THE WITCH OF ENDOR")
ov("quote", A("c3f", "Dante", off=0.2), A("c3f", end=True, off=0.6), text="O Saul! how fallen upon thy proper sword / Didst thou appear there lifeless in Gilboa",
   kicker="DANTE · PURGATORIO XII")
ov("label", A("c3g", off=0.3), A("c3g", end=True, off=0.3), text="FALL OF THE REBEL ANGELS")
ov("lower", A("c4a", off=2.0), A("c4a", "His", off=-0.3), text="Pieter Bruegel", sub="ENGRAVED PORTRAIT · 1572")
ov("lower", A("c4a", "His", off=0.3), A("c4a", "he", 2, off=-0.3), text="Karel van Mander", sub="HIS FIRST BIOGRAPHER · 1604")
ov("label", A("c4a", "he", 2, off=0.3), A("c4b", end=True, off=0.3), text="A BRUEGEL DRAWING")
ov("lower", A("c4c", "It", off=0.3), A("c4c", "By", off=-0.3), text="Peter Paul Rubens", sub="SELF-PORTRAIT · KUNSTHISTORISCHES MUSEUM")
ov("end", A("c4f", end=True, off=5.6), A("c4f", end=True, off=25.6), kicker="NEXT", text="")

# ---------------------------------------------------------------- sound: soft chapter thuds; a lamentation, a viol consort, an organ passacaglia
SFX += [{"at": A(prev, end=True, off=CHAT(prev)), "fx": "impact", "gain": 0.2} for prev, _, _, _ in CH]
CM = {"m_tallis.ogg": "File:The Tudor Consort - 07 - Thomas Tallis - Lamentations I.ogg",
      "m_dowland.ogg": "File:John Dowland (1563-1626) - M. George Whitehead His Almand, Lachrimae, No.21 for Treble, Tenor & Bass Viols with Great Bass Violone in G 1604.ogg",
      "m_dowland2.ogg": "File:John Dowland (1563-1626) - Mistress Nichols Almand à5, Lachrimae, No.20 for Treble, Tenor & Bass Viols with Great Bass Violone in G.ogg",
      "m_passacaglia.mp3": "File:1009-Bach-Passacaglia c-moll 582.mp3"}
T = lambda f, frm, to, credit, **kw: {"file": f"src/music/{f}", "commons": CM[f], "from": frm, **({"to": to} if to is not None else {}), "start": kw.pop("start", 0),
                                     "gain_db": kw.pop("gain_db", 0), "fade_in": kw.pop("fade_in", 2.5), "fade_out": kw.pop("fade_out", 3.0), "credit": credit}
TALLIS = "Tallis, Lamentations I · The Tudor Consort, CC BY 3.0"
TALLIS_OPEN, TALLIS_END = 0.69, 220.0   # 0.74 s of silence at the head (measured); 285-305 s is the loudest passage (-13 dB in 5-s windows): it lands on the payoff and the closing frame
MUSIC.update({
 "pad": False, "whooshes": False, "music_db": -8.0, "duck_db": -7, "fx_db": -12, "transpose": 0, "bar": 5.5,
 "_tracks_note": "Cue sheet (9 Dec 2026): Tallis's Lamentations (a lament sung for a fallen city, written in Bruegel's lifetime) "
                 "opens on the dead king and carries the cold open and chapter I; Dowland's Lachrimae for viols (Flemish-era consort "
                 "music) walks the eye through the landscape down to the ledge; Bach's C-minor Passacaglia on the organ is the night "
                 "at Endor and the pride; Tallis returns for the last chapter and plays out under the end screen.",
 "tracks": [
  T("m_tallis.ogg", 0, A("c2a", off=1.5), TALLIS, start=TALLIS_OPEN, fade_in=0.1),
  T("m_dowland.ogg", A("c1i", end=True, off=-0.5), A("c2h", off=1.5), "Dowland, Lachrimae: M. George Whitehead His Almand · Phillipwserna, CC BY-SA 4.0", start=0.0, gain_db=-6),
  T("m_dowland2.ogg", A("c2g", end=True, off=-0.5), A("c3a", off=1.5), "Dowland, Lachrimae: Mistress Nichols Almand · Phillipwserna, CC BY-SA 4.0", start=0.0, gain_db=-6),
  T("m_passacaglia.mp3", A("c2j", end=True, off=-0.5), A("c4a", off=1.5), "Bach, Passacaglia in C minor, BWV 582 · Andreas Arand (organ), CC BY-SA 4.0", start=1.45, gain_db=0),
  T("m_tallis.ogg", A("c3i", end=True, off=-0.5), None, TALLIS, start=TALLIS_END, gain_db=0, fade_out=8.0),
 ],
 "drops": [[A("cold4", off=-0.9), A("cold4")], [A("c3e", off=-0.9), A("c3e")], [A("c4d", "Because", off=-0.9), A("c4d", "Because")]],
})
