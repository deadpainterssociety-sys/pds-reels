# FORMULAS.md — the Shorts formulas we rotate

Gigi, 15 Nov 2026: the channel must never look like one template, and every formula is judged on the two numbers we
polish, **VVSA** (viewed vs swiped away) and **AVD** (average view duration), plus subscribers per 1,000 views. YouTube
does not monetize "content that looks like it's made with a template, or that may feel repetitive to viewers after
watching several videos in a row from the same channel" (monetization policy clarified July 2026; reviewers judge the
whole channel), so variety is also our insurance for the Partner Program review.

New formulas and changes come from the **breakout safari** (LAB.md): every week Claude studies art-history Shorts that
broke out for other channels and proposes changes here; Gigi's ✅ on Telegram writes them into the last section.

## The daily mix (from 1 Jan 2027; Gigi approved it on 25 Dec 2026)

Two Shorts a day, 17:00 and 21:00, one of each kind; `python automation/plan.py next` gives the formula of every free slot:

- **Reach Short: F5 and F3 in turn.** Silent, one glance. They bring the views (F3 led E3 by 29 % on engaged views) but few
  subscribers (0.8 per 1,000 views against 2.6 for the other formulas). F3 is never more than one Short in three.
- **Subscriber Short: F2, F2, then F1 or F4 in turn.** Narrated. F2 converts best (3.1 per 1,000 since 18 Nov).
- The reach Short takes 17:00 on odd dates and 21:00 on even dates, so the lab can compare the two slots.
- E6 (F5 only, one a day) runs to 29 Dec 2026; 30 and 31 Dec are one subscriber Short a day. E6 verdict (31 Dec): same
  ceiling as before (median 1,107 against 1,022 views), so F5 keeps its turn in the reach slot and does not become the main format.
- This replaces the rotation below and the 7 Dec rule ("one F3 every day").

## Rotation (until 31 Dec 2026; replaced by the daily mix)

- **The season started on 15 Nov 2026** (Gigi stopped E1 to start it): every story written from that night on follows
  the rotation. The reels already written before it (to 17 Nov, and 19 Nov 14:00) stay F1.
- Order: **F1 → F3 → F4 → F2**, then again. Each new story takes the formula after the one in the bottom row of
  STORY_QUEUE.md **Done** (an empty Formula cell = F1) and appends its own row there with its formula. The two reels of one day are never the same formula.
- **Test E3 (27 Nov to 10 Dec 2026, EXPERIMENTS.md):** every day has exactly one F3. Arm A stories are F3; arm B stories follow
  F1 → F4 → F2 without F3 (the formula after the last F1/F4/F2 row in Done). Two reels of one day: one of each arm. From
  11 Dec the normal rotation resumes from the bottom row of Done.
- Trailer Shorts (CLAUDE.md step 1, "Trailer Shorts") stay outside the rotation: F1 (F3 if the day's other reel is F1), their Done row goes just above the bottom row.
- Pick the story to fit the formula (some stories only work as F1): if no good story fits the formula today, take the next
  formula and say so in the run notes. Never force a weak story into a formula.
- Every formula keeps the standing rules: a true, sourced story with one throughline; painter dead 70+ years, a visitable
  museum, public-domain images; hook ≤ 12 words making a claim, no date; shot 1 a colour close-up of the main painting;
  `teaser`; the loop ("The loop" below: no ending); PLAYBOOK §4 rules.
- Record `"formula": "F3"` in story.json, plus the formula's own fields below. The lab compares the formulas on VVSA, AVD
  and subscribers per 1,000 views (LAB.md, "The three numbers we polish").

## The loop — every Short, every formula (test E7, from 31 Dec 2026; it overrides any older line about endings)

Evidence (our own retention curves, 30 Dec 2026, 78 Shorts): viewers leave about 3.5 times faster once the ending starts (5.3 %
of them a second, against 1.5 % just before), in 76 of 78 Shorts, and a quarter of those who reached the ending leave during
it. Gigi: "our reels show a too evident ending, so people leave before even finishing". So **a Short has no ending**:

- **`"loop": true`, `"next": false`**, `tail` 0.35 (narrated) or 0.6 (silent). No "It hangs in the …", no museum pin, no NEXT card,
  no summing up, no moral, no goodbye. The museum goes in the caption (added automatically from `meta`).
- **The last line is an open question of ≤ 10 words that LINE 1 ANSWERS** (id `loop`). Write lines 1 and last together and read them
  aloud one after the other: "So which one is the madman?" → "His head is being cut open, and he's wide awake." · "So why does the
  blood fly like that?" → "The blood in this beheading may follow Galileo's physics." · "Who do you still see?" → "Everyone
  knows these angels." · "So what is he doing in Hell?" → "One damned soul is biting into another man's neck." An unfinished
  sentence that line 1 completes works too ("And that is why…"). If line 1 doesn't answer it, rewrite the question; never bend a fact.
  Not a quiz for the comments, not "watch again", never a question the Short already answered.
- **The payoff comes late and the question follows at once**: payoff at 85–90 % of the length, a pause of ≤ 0.9 s, the question, cut.
  F2's coda goes BEFORE the payoff. Nothing in the picture or the music slows down at the end.
- **Picture**: the last shot starts with the last line (`"at": "loop-0.1"`), on shot 1's image and point. The build then moves it
  exactly into the first frame. Don't go back to that framing in the shot before: coming back early feels like an ending.
- **Music**: one track over the whole Short; the build drops the fades and joins its end to its start (it may slide `start` a
  little). Pick a stretch that is as loud at its end as at its start, or the replay sounds like a restart:
  `python pipeline/loop_music.py <recording> <seconds>` lists the best starts. A `!! loop: the music jumps…` line means: choose
  another start. Never a final chord.
- **Trailer Shorts**: "The whole story is a film on our channel." is said INSIDE the story, just before the last beat (the film card
  shows on that line); the last line is the loop question like in any Short.
- `"experiment": {"id": "E7", "arm": "B"}`. `validate.py` checks all of this. Caption, cover and `teaser` stay as before.

## F1 — The Story (our classic)

`"format": "reel"`. Narrated by Enceladus, 130–145 words, 59–69 s; hook → painting by 3 s → 4–7 backstory beats with
archive images → back to the painting → payoff → loop question. Everything in PLAYBOOK.md and CLAUDE.md steps 1–10.

## F2 — One Painting, Two Minutes (E2 arm B, approved by Gigi 11 Nov 2026)

`"format": "two-minute"`. 260–340 narrated words (≈ 110–150 s). The MAIN painting only for the whole reel (no archive
images or maps; the past = the same painting with `gray`); 3+ "Look at …" beats that move the eye to a detail; the hook
(≤ 12 words) promises one concrete payoff (two words, one sentence, a name) that the reel delivers at ~70 %; after the
payoff the loop question at once (any later echo goes before the payoff). Case study: Brushstroke Secrets'
Innocent X Short, 385k. In the rotation it replaces E2's A/B test: the lab compares F2 with F1 directly.

## F5 — The Bold Short (E6, 14 Dec 2026: every Short until 29 Dec; then half of the reach slots)

Evidence: after 89 Shorts, the median at 72 h has sat at ~1,000 views for six weeks (YouTube's first test audience) and
nothing broke out. Every Short that jumped (Parmigianino 3.8k, Anne of Cleves 3.7k, Vigée Le Brun, Repin, Massys) was a
silent caption Short about a body or a face that looks wrong or forbidden, readable in one glance with the sound off.
Viewers watch 65 % of our Shorts; Shorts that break out loop past 100 %. Gigi: "One bolder short / day. Not two."

F3's rules apply (`"format": "caption"`, `"silent": true`, channel font, caption cards, claim-safe music that no other Short used within 10 days), plus:
- **The topic is visible in one glance**: a famous (or instantly striking) painting where something is wrong, forbidden
  or hidden IN THE PICTURE: a deformed body, an impossible face, a nude that caused a scandal, a hidden skull, a
  disturbing detail. If the story needs words before the image means anything, it is not an F5 story.
- **The first second is visual**: shot 1 at 0 s is that detail, close and already moving, and card 1 (≤ 10 words) names
  what is wrong with it ("Her neck is far too long."). No title, no fade-in, nothing before the detail.
- **Short: 4–6 cards, 25–60 words, 13–24 s.** Every card raises the stakes; the last card before the ending is the
  twist or the cost.
- **It loops**: the LAST shot returns to the FIRST shot's image and point (same framing; it may drift the other way), the
  last card is the loop question ("The loop" above), `"next": false`, `tail` 0.6. The replay should feel like the same moment.
- **Cover**: the same detail, question ≤ 28 characters (PLAYBOOK §1).
- `"formula": "F5"` (E6 ended on 29 Dec 2026). validate.py checks the length, the loop and the tail.

## F3 — The Caption Short (first safari, 15 Nov 2026)

Evidence: the five art-history breakouts studied were 10–37 s long and four had no voice-over at all — one line of
burned-in text per image, over music: Past Cover "Queen Elizabeth make-up" (10.0M views, 9.5 s, 93× its channel's median
Short), "The history of displaying pregnancy" (9.6M, 18 s, 89×), art decoded "This Painting Shows a Different America"
(6.4M, 37 s, 136×) and "The Art Experiment That Revealed Humanity's Dark Side" (2.6M, 25 s, 55×); Nyxie's Charnley
self-portraits Short (11.9M, 20 s, 120×) also carries its whole story in captions. Ours run 61–68 s.

- `"format": "caption"`, `"silent": true` — the narration is muted in the mix; the voice still reads the text (so write
  it as spoken sentences) and its timing paces the cards.
- 35–75 words, 15–32 s including the tail. 5–8 **caption cards**, each ONE sentence of ≤ 12 words (punctuation ends a
  card), and a new shot on every card (a cut every 2–4 s).
- **Card 1, at 0 s, states the whole premise as a plain claim** over the most striking detail of the main painting, so a
  viewer knows instantly what they are watching (the breakouts: "She let strangers do anything to her for six hours.",
  "A schizophrenic painter stopped his medication…", "Today, women show their pregnant bellies but Victorians hid them!"). It is the
  hook: ≤ 12 words, no question, no date.
- Cards 2–5 escalate: each image and fact stronger than the last (the eye follows a progression). Then the payoff card
  (the twist, the cost, the dark fact). Optionally one reflective question to the viewer before the ending card ("If
  nobody was watching, would you still care?" — art decoded's ending). Last card: the loop question.
- Style in story.json: `"style": {"captionWords": 14, "captionChars": 72, "captionTop": 1170, "captionMode": "card"}` —
  the channel's own caption font and size (Newsreader 86: never another font, Gigi 15 Nov 2026), one full sentence per card (only . ! ? … end a
  card, so commas may stay inside it), shown whole and held until the next card, centred in the lower middle. Keep faces
  ABOVE the caption zone: centre close-ups on a point a little below the face (the reference uses `faceup`).
- Write one line per card in `lines` (ids like `hook`, `parasol`, `death`…); numbers as digits with their `say` form.
- **Reference: `stories/monet-camille-deathbed/story.json`** (Gigi's first F3, 18 Nov 2026): 8 cards, 61 words, 29.7 s, channel font,
  Satie's Gymnopédie No. 1 as the only sound (`music.tracks`, `"pad": false`, `music_db` -4), whose credit goes into the
  caption automatically. A recognisable piece of public-domain music suits the format: the breakouts all ran on music (`pipeline/music_pick.py`, never a piece another Short used within 10 days). A `heartbeat` before the reveal
  if it helps; no `cold` section needed.
- Best stories: universal human themes that reach people who are not art fans (madness, cruelty, beauty standards, love,
  shame, death, a child). The cover question still follows PLAYBOOK §1 "Cover".

## F4 — The Series (first safari, 15 Nov 2026)

Evidence: Nyxie's 11.9M-view Short (120× its channel) is a sequence: one painter's self-portraits in time order, each more
distorted as he lowers his medication, then the cost ("A few months later…"). The eye follows the change; the story is
the change.

- `"format": "series"`. Narrated by Enceladus, 70–110 words, 28–45 s. 5–8 works by ONE painter (or the versions of one
  subject) in chronological order, each shot with a `label` overlay carrying its year ("1886", "1889"…); the change
  between them IS the story (illness, grief, blindness, ageing, love, war).
- Open in the middle of it: the main image = the most striking work of the series (the end of the change), close-up at
  0 s; the hook names the change ("Watch his self-portraits as the drugs wear off.", ≤ 12 words); then back to the first
  work and forward through the years; the payoff is the human cause or cost; the loop question.
- **Reference: `stories/rembrandt-self-portraits/story.json`** (first F4, 19 Nov 2026): 5 works (c. 1628, 1640, 1652,
  1658, 1669), 85 words, 44.9 s; each year spoken as its own short phrase and shown in a `label` ("1658 · FRICK, NEW
  YORK"); a `tick` on every year; the change carries the reel, a museum fact (the painted-out brush) is the payoff. Kokoro
  runs slow on lists of years: keep pauses at 0.15–0.5 s and speeds 0.95–0.98, or the reel passes 45 s.
- Ideas to verify (FACTS FIRST — the famous versions of some of these are myths): Monet's Japanese footbridge before and
  after his cataracts (1899 → 1918–24); Rembrandt's self-portraits, 1629 → 1669; Van Gogh's self-portraits, 1886 → 1889;
  Munch's six versions of The Sick Child (1885–1925); Goya, from tapestry cartoons to the Black Paintings. Louis Wain's
  "cats that fall apart" sequence is popular but its order is a later invention: only as a myth-busting story, hedged.

## Candidates (seen in the safari, not in the rotation yet)

- **Then vs now** (Past Cover: 9.6M, 3.0M, 2.6M…): frame 1 quotes a modern belief ("Pink is for girls"), then paintings as
  the evidence that it used to be the opposite, then the why. Caption-only, 12–20 s. Could be F3's angle for some stories.
- **Meme dialogue** (Past Cover's Elizabeth: "Elizabeth, what is the cause of your death?" + rapid answers): very fast,
  9–10 s. It leans on AI reconstructions of faces, which we don't do; a version built only from paintings is untested.

## Results by formula

The lab writes the latest numbers here in its brief (VVSA, AVD in s and %, subs per 1,000, views at 72 h, n per formula).

## Approved changes (Gigi's ✅ on a safari proposal)

(Where these say "the plain ending card/line": since 31 Dec 2026 read "the loop question", see "The loop".)

- (2026-11-19, safari · brief 2026-11-19 P2) **F3 'Look closer': one painting, detail by detail** — **F3 · Look closer (19 Nov 2026).** For stories whose payoff is inside the painting (`hidden`, `sacred-strange`), an F3 may stay on the main image for the whole reel; record `"variant": "look-closer"` in story.json. Card 1: a dare or claim about the figure on screen (≤ 12 words, e.g. "This woman at the dinner party isn't a woman."). Then 3–5 "Look at …" cards, each a tighter close-up than the last (a hand → the background → an object), with a `ring` or `hotspot` on the detail. Then a reveal card of one or two words, then the plain ending card. F3's length limits stay (35–75 words, 15–32 s). The video answers its own question: never "meaning in the comments". The next 2 F3 stories that fit use it; the lab compares them with Monet–Camille (F3 with archive images) on VVSA and AVD %.
- (2026-11-26, safari · brief 2026-11-26 P1) **F2 opens on the myth, closes on the detail** — **F2 · The icon + the turn (26 Nov 2026).** F2 picks a painting most viewers already know (Mona Lisa, The Scream, Girl with a Pearl Earring, Night Watch-level fame, inside our rights rules). Line 1 states the belief everyone holds and turns it, ≤ 12 words ("Everyone thinks he's screaming. Look at his hands."); the "Look at …" beats are the proof; the line before the plain ending asks whether the viewer had noticed that one detail ("Had you seen the words in the sky?"), answered by the reel itself, never "the meaning is in the comments". The next 2 F2 stories use it; the lab compares them with Bruegel's Blue Cloak and La Tour's Cheat (F2) on VVSA and AVD %.
- (2026-12-02, safari 2026-12-02 · approved by Gigi in the session) **F3 'The brushstroke': the craft cut of Look closer** — **F3 · The brushstroke (2 Dec 2026).** For a `craft` story whose payoff is how one detail was painted (glasses that are three strokes, lace scratched into wet paint, a pearl of two dabs), an F3 may be a short look-closer; record `"variant": "brushstroke"` in story.json. 4–5 cards, 30–40 words, 13–18 s including the tail. Card 1 "Look closely at <the detail>…" (≤ 12 words) over a medium close-up of the main painting in colour (zoom 1.5, the figure and the detail both in frame, so the jump lands); then 2–3 macro shots at zoom ≥ 5 on the brushwork, one sentence each, a hard cut between them; then the payoff card naming the trick; then the plain ending card over the whole figure again, so the reel loops. The main image needs a museum high-res file (`long` ≥ 6000 px, ≥ 6000 px source on Commons): never upscale a macro. Facts and hedges as usual ("reportedly in about an hour"). Evidence: History we know · Sargent's glasses · 3.6M · 181× · 14 s; Monet's teapot · 230k · 11.6× · 15 s; Fragonard's lace · 153k · 7.7× · 15 s. The next 2 F3 stories with a `craft` hook use it; the lab compares them with Parmigianino "look closer" (F3) on VVSA and AVD %.
- (2026-12-10, safari · brief 2026-12-10 P1) **F3 'The scene': one story painting, figure by figure** — (10 Dec 2026, safari) **F3 · The scene.** For a story painting that shows one frozen moment of a plot (Victorian, Pre-Raphaelite or academic history paintings; the painter died before 1956; the moment is a real event or a famous legend), an F3 may stay on the main image for the whole reel and read it as a scene happening now; record "variant": "scene" in story.json. Card 1 at 0 s: a close-up of the central figure + the situation as a plain present-tense claim (≤ 12 words, e.g. "A boy is being questioned by soldiers."). Then 4–6 cards, ONE figure each (a new point and a cut on every card), in the present tense, each raising the stakes ("His sister is next."). Then the turn or the outcome on the central face, tight ("hit": "big"). Then the plain ending card over the whole painting (like the first wide shot, so it loops). Legends are hedged as legends ("The legend says she rode…"). The outcome is told in the reel, never "read what happened next in the comments"; when the painting's point is that the outcome is unknown, the reel says so in one line. F3's limits stay (35–75 words, 15–32 s); music only from our cleared list. The next 2 F3 stories that fit use it; the lab compares them with the look-closer F3s (Holbein Anne of Cleves, Rossetti) on VVSA and AVD %.
<!-- approved formula changes go here -->
