# Experiments — one controlled test at a time (per format: Shorts and long videos can each run one)

The analysis brief (LAB.md) proposes tests; Gigi starts one with ✅ on Telegram, and the row appears here. While a test
is running, the story writer (CLAUDE.md step 1) alternates its two versions so the two arms stay balanced, and records
`"experiment": {"id": "E1", "arm": "A"}` in story.json. Everything else follows the playbook as usual. The brief
compares the arms once both have enough reels with 3 days of data, and proposes the winner as a playbook rule.

## Running

| id | Question | Arm A | Arm B | Main metric | Started | Length |
|---|---|---|---|---|---|---|
| E4 | Do 4–6-minute long videos get more views and subscribers than 6–8-minute ones while we are not monetized? (Gigi, 28 Nov 2026: "1 out of the 3 weekly long videos will be between 4-6 minutes") | 6–8-minute film (LONG.md: 850–1,100 words, 4–6 chapters): the Monday and Thursday slots | 4–6-minute film (560–800 words, 3–4 chapters, one painting, one idea, mostly looking): the Saturday slot. `"experiment": {"id": "E4", "arm": …}` in story.json; validate_long.py checks | Views at 7 days; then subscribers per 1,000 views, CTR, average view duration and % viewed (long.csv; long videos compared only with long videos) | 5 Dec 2026 | 4 weeks: films 5 Dec – 2 Jan (4 B, 8 A); verdict in the first week of January, an early read in the 25 Dec brief. If B wins: 2 of 3 weekly films at 4–5 min until the Partner Programme, then 8-min films. Caveat: B is always a Saturday (weekday effect is small over a 7-day window). |
| E5 | Does reading F3's caption cards aloud (Enceladus) bring more subscribers per 1,000 views than the silent F3? | F3 as in FORMULAS.md: "silent": true, captions over music, no audible voice. | The same F3, with the same cards, length limits, music and shots, but the narration is audible: "silent": false (Enceladus reads every card; the music sits under the voice as in F1). | YouTube subscribers per 1,000 views at 72 h (pooled per arm); guard: engaged views at 72 h | 2026-12-07 | Stopped 14 Dec 2026 (7 reels, all arm A; superseded by E6: every Short is silent now) |
| E6 | Does the bold Short (F5: silent, a one-glance taboo detail in the first second, 13–24 s, looping) get past YouTube's first test audience? (Gigi, 14 Dec 2026: "proceed with all changes. One bolder short / day. Not two. And post at 21:00") | The last 75 Shorts with 72-h data (F1–F4, two a day): median 1,012 views at 72 h, 65 % average viewed, top 3.8k | Every Short 15–28 Dec is F5, one a day at 21:00. `"experiment": {"id": "E6", "arm": "B"}` | Median YouTube views at 72 h and the share of Shorts above 2,000 (2× the median); guards: average % viewed (aim > 90 %, i.e. loops), viewed-vs-swiped, subscribers per 1,000 views | 2026-12-16 (15 Dec lost: a validator bug rejected the first F5 Shorts) | 14 Shorts (16–29 Dec); verdict 1 Jan. If B wins: F5 becomes the main format |
<!-- running -->

## Next

| id | Question | Arm A | Arm B | Main metric | Length |
|---|---|---|---|---|---|
<!-- next -->

## Finished

| id | Question | Arm A | Arm B | Main metric | Started | Length | Result |
|---|---|---|---|---|---|---|---|
| E1 | Does a 'Who + verb…?' cover question about a person get more YouTube views than other question forms? | Write the cover question as 'Who' + verb, about a person the video reveals (e.g. 'Who erased her name?'), ≤ 28 characters, loaded words in <i>…</i>; start youtube_title with that exact question. | Write the cover question in any form other than 'Who…' (Why/Where/What/Was/Did/Whose), about an object, act or event (e.g. 'Why was this strap repainted?'), ≤ 28 characters, loaded words in <i>…</i>; start youtube_title with that exact question. | YouTube views at 72 h | 2026-11-09 | 14 reels | **Stopped by Gigi on 15 Nov 2026** to start the formula season (FORMULAS.md). No verdict: only 2 of its reels had 72-h data (A Repin 1,594 views; B Whistler 1,079). The 7 E1 reels already written keep their covers. |
| E2 | Does a 2-minute single-painting Short get more YouTube views than our 60-s format? (case study: Brushstroke Secrets' Innocent X Short, 385k, project doc competitor-brushstroke-secrets) | Our current format (PLAYBOOK §1: 130-145 words, 61-67 s, backstory images allowed). | `"format": "two-minute"` in story.json: 260-340 spoken words (≈ 110-150 s); the MAIN painting only for the whole reel (no archive images or maps; the past = the same painting with `gray`); 3+ "Look at …" beats that move the eye to a detail; the hook (still ≤ 12 words) promises one concrete payoff (two words, one sentence, a name) that the reel delivers at ~70 %; after the payoff a short coda (a later echo, then one reflective line); then the plain ending "It hangs in the …, in …". | YouTube views at 72 h (and engaged views) | — | 14 reels | **Never run as an A/B test**: on 15 Nov 2026 Gigi folded it into the formula rotation as F2 (FORMULAS.md); the lab compares F2 with F1 directly. |
| E3 | Do silent caption Shorts (F3) beat our other formats when they get half the slots? (Gigi, 25 Nov: "proceed with the F3 2-week test, 1/day") | F3 silent caption Short (FORMULAS.md F3) | Not F3: the rotation F1 → F4 → F2 without F3 (the formula after the last F1/F4/F2 row in STORY_QUEUE.md Done) | YouTube engaged views at 72 h; then subscribers per 1,000 views | 27 Nov 2026 | 2 weeks, to 10 Dec (one F3 a day; the day's other reel is arm B) | 2026-12-07: (7 Dec 2026, E3 result) Every day has exactly one F3 Short (FORMULAS.md F3). The day's other Short follows the rotation F1 → F4 → F2 without F3: the formula after the last F1/F4/F2 row in STORY_QUEUE.md Done. Put the F3 at 17:00 on odd dates and at 21:00 on even dates. This replaces the rotation F1 → F3 → F4 → F2. Trailer Shorts stay outside it, as before. (brief 2026-12-07) |
<!-- finished -->
