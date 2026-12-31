# Match-cut Shorts (27-28 Dec 2026): approved by Gigi on 28 Dec; circles out Mon 28 Dec (Gigi: our 100th reel on Instagram), Rembrandt Wed 30 Dec, 21:00

Gigi, 27 Dec: "Should we drastically change the approach? … a match cut edit of peoples faces? Or a match cut edit going from
circle to circle in famous paintings?" Then on the first versions (27 Dec, 23:07), now rules for this format:

- **"The first three seconds are hook-critical."** Start moving on frame 0 (3-4 cuts in the first second or two), a line that
  raises a question, a famous opening in the music, never a quiet intro.
- **Round works on black (tondos, plates, shields) don't look good**: full-bleed paintings only.
- **A clear acceleration**, and **the circles must really match**: measured, not placed by eye.

## rembrandt/ → rembrandt-grows-old.mp4, 11.9 s
A countdown instead of an age: "41 years left to live" → 0. Number = 1669 minus the date of the portrait. Three quick faces back
in time (0, 17, 41), then Beethoven's fourth note lands on him laughing at 22; as an old man he laughs again (7 years left);
last chord, 0: "Rembrandt painted every one himself." The last frame is the first one (loop). 25 self-portraits.
- Music: Beethoven, Symphony No. 5, I · Fulda Symphonic Orchestra (Commons "Ludwig van Beethoven - Symphonie 5 c-moll - 1.
  Allegro con brio.ogg", public domain). `rem_audio.py` shortens both long notes and leaves out bars 9-14 (tonic to tonic).
- Dates checked (28 Dec): Getty about 1628; Munich and Gardner 1629; Stockholm 1630; Louvre INV 1744 signed 1633; Leiden Collection
  signed 1634; Berlin 1634; Buckland Abbey 1635 (given back to Rembrandt by the National Trust in 2014); London 1640 and 1669; Royal
  Collection signed 1642; Thyssen about 1642-43; Karlsruhe about 1645/48; Vienna 1652 and about 1657; Edinburgh 165[5]; Washington
  signed 1659; Aix about 1659; Met 1660; Kenwood about 1665; Mauritshuis 1669. **Cologne: about 1662/63 (most scholars, and a
  the museum curator's article of 2018); an old page of the museum's site says about 1668. We use 1662 = 7 years, never "1 year".**
  Rijksmuseum about 1628 and 1661, Frick 1658, the 1632 portrait (signed; Sotheby's). London 1669 is not in the video.
- Left out on purpose: the Wallace Collection portrait (authorship doubted by some), because the last line says "himself".

## circles/ → follow-the-circle.mp4, 14.2 s
50 works from a red sun to a giant eye (`works.json`: order, Commons titles, licences). Cuts per gear, in frames: 16, 10, 8,
5-6, 4, 3, on Handel's Zadok the Priest (86.06-96.71 s); the choir enters on the eye. No Vitruvian Man, no Circe, no Mughal page
(a naked cherub), no Bosch tunnel (a disc on black).
- `fit.py` fits an ellipse to the painted edge from a rough guess; `over.json` holds the seven measured by hand; `circles2.py`
  warps it to one fixed ring (centre 540,800, radius 430); `ringcheck.py` measures all 50 in the finished video (28 Dec:
  centre within 4 px median, 9 px for 90 %; radius 0 and 8 px). Always run it: it caught Holbein's globe a third too small.
- Credits needed: Handel by St Matthew's Concert Choir (CC BY 3.0) and the three photos marked CC BY-SA in `works.json` (Sower, Giotto's angel, Black Circle).

## animals/ → medieval-animals.mp4, 12.2 s (first version sent to Gigi on 31 Dec 2026, waiting for her yes)
Gigi, 30 Dec: "a super engaging video that loops (end = beginning) of how medieval europe painted animals". Deadpan cards: "This is
a cat." over a cat with a bearded man's face, then 21 more, all from ONE book. Four animals on 2 beats, eight on 1, ten on half
a beat, then the cat again from further away: "And what is *this?*" The replay answers "This is a cat." Same picture, same
framing and speed, same bar of music at the join. The eye(s) of every animal sit on 640,548.
- The book: Jacob van Maerlant, *Der naturen bloeme* ("The Flower of Nature"), a Dutch verse encyclopedia of about 1270; this copy The Hague, KB, national
  library, KA 16, about 1350, Flanders or Utrecht. Public domain (Commons, "Miniatures from Der naturen bloeme - KB KA 16" + the full pages).
- **The scribe names every animal under its picture; checked on the page (31 Dec):** "Musio dat es een cat" · "Testudo dats slecke in latijn / die in
  India so groot sijn" (a snail; in India they are so big) · "Foca dats een stier van der zee" (**the seal is "a bull of the sea": hence the
  horns**) · "Ostrea dats der oester name" · "Elephas dats dolifant" · "Cancer dats die kerviese in walsch" (**a crayfish**, not Commons' "lobster") · "Bubo
  dats hule" · "Papilio … es een worm die te vlieghen pleghet" (a worm that flies) · "Camaleon … es een serpent". Equus fluminis = river horse = hippo;
  Equus maris = sea horse; Camelus pardalis = giraffe ("camel-leopard": hence the humps). Left out as unclear: Perna, Stella, Chama, Istrix, Mantichora, the beaver.
- Commons' turtle (folio 127r) is mirrored; the page shows it the right way round, and so do we.
- `reg2.py` finds where each miniature sits on its own page (SIFT) and `animals.py` lays the sharp miniature over the enlarged page, so the frame is full of
  manuscript. `audio.py`: Saint-Saëns, Fossils (*The Carnival of the Animals*), 2.645-6.850 + 10.885-18.913 s of the recording = 24 beats that join themselves.
- Credit needed: "Saint-Saëns, Fossils · Seattle Youth Symphony, cond. Vilem Sokol, CC BY-SA 2.0". Sources: private releases lab-animals-c, -d, -music.
- Run: `audio.py <recording.wav> beats.npy <work>` then `animals.py <out.mp4> <work>/mix.wav <work>/grid.json`.
- Don't claim: that the painters had never seen these animals (cats!), or that this is how "all" of medieval Europe painted them.

All: `mc.py` has the shared bits; the scripts read /tmp/mc/… (sources in the private releases reel-lab-rembrandt,
-rembrandt2, -rem-h, -circles, -circ-a … -g, -music, -music2, -music3: `automation/release.py download-src <name>`).
Convert sources with a colour profile to sRGB first (`circles/srgb.py`). Past a painting's edge: a soft, darkening blur of its
own colours, no black bars, no mirrored copies. Cuts land 0-25 ms before the attack, measured in the mix.

## Publishing one
The video is made here, not by `build.yml`, so it goes in finished: `stories/<slug>/story.json` ("formula": "MC", "format": "matchcut",
"silent": true, texts, credits) + `out/<slug>.mp4` and `out/cover.jpg`; `python automation/plan.py add <slug> <date>`; then
`python automation/ready_short.py park <slug>` and start the `ready` workflow with the slug. It stores the files in the private release
and sends them to Telegram for review (or, with `approved: true`, only when Gigi has already said yes to that exact video, books them).
