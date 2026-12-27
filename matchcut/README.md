# Match-cut Shorts: prototypes (27 Dec 2026, not scheduled)

Gigi, 27 Dec: "Should we drastically change the approach? ... a match cut edit of peoples faces? Or a match cut edit going
from circle to circle in famous paintings?" Two prototypes were made for her to judge:

- `rembrandt.py` → rembrandt-grows-old.mp4, 15.9 s: 28 painted self-portraits (1628-1669), eyes locked at one point
  (dlib landmarks, `rem_lm.json`), one per pulse of Vivaldi's Winter I (0.393 s), his age as the only text, music stops on
  the last one ("He died that year."). Ages from the museums' dates; "about" dates are approximate.
- `circles.py` → follow-the-circle.mp4, 14.2 s: 22 works, one circle at the same place and size (`circ.json`: centre x, y
  as fractions, radius as a fraction of the width), cuts on Handel's Zadok the Priest from 86.15 s, faster and faster, the
  choir (96.75 s) enters on Redon's eye-balloon. Credit: St Matthew's Concert Choir, CC BY 3.0.

Sources are in the private releases `reel-lab-rembrandt`, `reel-lab-rembrandt2`, `reel-lab-circles`, `reel-lab-music`
(`python3 automation/release.py download-src <name>`, then move the folder to /tmp/mc/<name>; the scripts read from there).
Fonts: the EB Garamond / Jost woff2 of studio/public/fonts saved as ttf in /tmp/mc/fonts.

What makes them work: same place and same size in every frame; hard cuts only, on the beat (cut 10-25 ms before it); one
short line at the start and one at the end; never a nude (Vitruvian Man and Circe were taken out for that); where a painting
ends inside the frame it fades to black, never streaks; check the loudness: the climax must be louder than the build-up.
