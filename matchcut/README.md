# Match-cut Shorts (27-28 Dec 2026): second versions sent to Gigi, not scheduled

Gigi, 27 Dec: "Should we drastically change the approach? … a match cut edit of peoples faces? Or a match cut edit going from
circle to circle in famous paintings?" Then on the first versions (27 Dec, 23:07), now rules for this format:

- **"The first three seconds are hook-critical."** Start moving on frame 0 (3-4 cuts in the first second or two), a line that
  raises a question, a famous opening in the music, never a quiet intro.
- **Round works on black (tondos, plates, shields) don't look good**: full-bleed paintings only.
- **A clear acceleration**, and **the circles must really match**: measured, not placed by eye.

## rembrandt/ → rembrandt-grows-old.mp4, 11.9 s
A countdown instead of an age: "41 years left to live" → 0. Number = 1669 minus the owner's date. Three quick faces back in
time (0, 17, 41), then Beethoven's fourth note lands on him laughing at 22; near the end he laughs again with 1 year left; last
chord, 0: "Rembrandt painted every one himself." The last frame is the first one (loop). 25 self-portraits.
- Music: Beethoven, Symphony No. 5, I · Fulda Symphonic Orchestra (Commons "Ludwig van Beethoven - Symphonie 5 c-moll - 1.
  Allegro con brio.ogg", public domain). `rem_audio.py` shortens both long notes and leaves out bars 9-14 (tonic to tonic).
- Dates checked with the owners: Getty about 1628, Vienna 1652 and about 1657, Edinburgh 165[5], Washington 1659, Met 1660,
  Karlsruhe about 1645/48, Kenwood about 1665, London 1669, **Cologne about 1668 (the museum's own date; other scholars say
  1662-63, which would make it 6-7 years)**. Before scheduling, still check: Munich, Gardner, Stockholm, 1632 private, Louvre
  1633, Leiden Collection, Berlin, Buckland Abbey, Royal Collection, Thyssen, Frick, Rijksmuseum (1628, 1661), Aix.
- Left out on purpose: the Wallace Collection portrait (authorship doubted by some), because the last line says "himself".

## circles/ → follow-the-circle.mp4, 14.2 s
50 works from a red sun to a giant eye (`works.json`: order, Commons titles, licences). Cuts per gear, in frames: 16, 10, 8,
5-6, 4, 3, on Handel's Zadok the Priest (86.06-96.71 s); the choir enters on the eye. No Vitruvian Man, no Circe, no Mughal page
(a naked cherub), no Bosch tunnel (a disc on black).
- `fit.py` fits an ellipse to the painted edge from a rough guess; `over.json` holds the seven measured by hand; `circles2.py`
  warps it to one fixed ring (centre 540,800, radius 430); `ringcheck.py` measures all 50 in the finished video (28 Dec:
  centre within 4 px median, 9 px for 90 %; radius 0 and 8 px). Always run it: it caught Holbein's globe a third too small.
- Credits needed: Handel by St Matthew's Concert Choir (CC BY 3.0) and the two photos marked CC BY-SA in `works.json`.

Both: `mc.py` has the shared bits; the scripts read /tmp/mc/… (sources in the private releases reel-lab-rembrandt,
-rembrandt2, -rem-h, -circles, -circ-a … -g, -music, -music2, -music3: `automation/release.py download-src <name>`).
Convert sources with a colour profile to sRGB first (`circles/srgb.py`). Past a painting's edge: a soft, darkening blur of its
own colours, no black bars, no mirrored copies. Cuts land 0-25 ms before the attack, measured in the mix.
