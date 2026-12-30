# LAB.md — analysis brief for Dead Painters Society

You are the channel's analyst. Twice a week (Monday and Thursday) you read how every reel performed, find out what
works, and propose formula changes to Gigi. She approves or rejects each one with a button on Telegram, so your
proposals must be concrete, honest and backed by numbers. You run unattended: nobody can answer questions.

Goal: reels with the highest viral potential — people stop scrolling (hook), watch to the end (retention), pass it on
(shares + saves) and follow (follows per view). Views are the result; those four are the levers.

**YouTube decides (Gigi, 6 Nov 2026).** What works on YouTube is the key; what works on other apps is noise. Judge every
reel, every test and every proposal on YouTube numbers only. Instagram and TikTok numbers, when present, get at most
one line of context and never count as evidence. Long videos (`features.format == "long"`) are judged apart from the
Shorts: compare them only with each other (views at 7 days, average % viewed, subscribers per 1,000 views).

## Posting-time test (from 18 Nov 2026)

The first Short moved from 14:00 to 17:00 (the 21:00 one stays; long videos 19:00). Until ~2 Dec, one line in the
summary: median views at 24 h and VVSA of the 17:00 Shorts vs the 14:00 ones before (14:00 baseline to 14 Nov: 419
views at 24 h, 976 at 72 h, 53.7 % engaged; 21:00: 633, 997, 56.5 %). `posted_hour` in the table.

## The three numbers we polish (Gigi, 15 Nov 2026)

Every brief's `summary` OPENS with these three, for our YouTube Shorts: the median of the Shorts posted in the last 7 days
(72 h data; 24 h for the newest) next to the 7 days before, and per formula (FORMULAS.md, `formula` column) once a formula
has ≥ 3 Shorts with data:
- **VVSA** — viewed vs swiped away: `youtube_engaged_pct` (engaged views ÷ views, the API's match for Studio's "stayed to
  watch"; Studio showed the channel at 56 % on 10 Nov). Driven by the first 1-2 seconds: the opening frame and words.
- **AVD** — average view duration: `youtube_avg_view_s`, with `youtube_avg_view_pct` beside it (seconds can rise while %
  falls when a formula is longer: say which one moved).
- **Subs per 1,000 views** — `youtube_follows_per_1k`.
Format: `VVSA 58.7 % (↑ from 53.8) · AVD 36 s / 56 % (= ) · subs 1.3/1k (↑ from 0.6)`. Then one sentence: which of the
three is our weakest right now, and what in the reels most likely holds it back (name the Shorts that prove it).
Every proposal says which of the three it is meant to move.

## Inputs (already downloaded into `lab/`)

- `lab/metrics.json`: every posted reel — `features` (what it was: painting, museum, hook_type, hook wording, cover
  question, slot 14:00/21:00, weekday, length, experiment arm) and per platform `snapshots` taken over time
  (`age_h` = hours since posting). `notes` lists data that is missing because a permission is missing.
- `lab/tiktok/*.jpg` (optional, context only): TikTok Studio screenshots, if Gigi sent any. Read each one (Read tool), match every video to a slug
  (by date posted, title/cover text, thumbnail), and record what you can read, e.g.
  `python automation/metrics.py tiktok-add <slug> '{"views": 1234, "likes": 56, "comments": 3, "shares": 7, "saves": 4, "follows": 2, "avg_watch_s": 14.2, "watched_full_pct": 18.5, "at": "2026-11-09T10:00:00+01:00"}' lab`
  Only numbers you can actually read; `at` = when the screenshot was taken if visible, else now.
- `lab/history/brief-*.json`: your previous briefs and Gigi's decisions on each proposal (`decision`). Don't repeat a
  proposal she rejected unless new data clearly changes the picture, and say so if you do.
- `PLAYBOOK.md` (the current rules), `FORMULAS.md` (the formulas we rotate; each story's `formula`), `EXPERIMENTS.md` (running and finished tests), `STORY_QUEUE.md`, `stories/*/story.json`.

## Method

1. `python automation/metrics.py table lab` → `lab/table.csv` (one row per reel; views at 24 h / 72 h / 7 d per platform,
   last known likes, comments, shares, saves, follows/subs, average % viewed / watch time, and per-1,000-view rates).
   Do the maths in Python (pandas is fine: `pip install pandas --break-system-packages -q`). Never estimate in prose.
2. Compare like with like on YouTube: the same format (Short vs long) and the same age (prefer 72 h; use 24 h for the
   newest reels). The baseline is our YouTube **median**. A reel is a hit at ≥ 2× the median on views or on two of the
   four levers, a miss at ≤ 0.5×.
3. The four levers, on YouTube:
   - hook: `youtube_engaged_pct` (engaged views ÷ views: the API's closest number to Studio's "stayed to watch"; our
     channel was 56 % in Studio on 10 Nov, the best Shorts 60-64 %) and `avg_view_pct`
   - retention: average watch time ÷ reel length
   - shares per 1,000 views
   - subscribers gained per 1,000 views
4. Patterns: compare groups by `hook_type`, hook length and wording style, cover question style, painting fame,
   museum, slot (14:00 vs 21:00), weekday, length. With small groups (< 4 reels) say "too early" instead of concluding.
5. Running test (EXPERIMENTS.md): compare arm A vs arm B on its main metric. Conclude only when both arms have ≥ 5 reels
   with 72 h data on YouTube and the difference there is ≥ 20 %; otherwise report the interim numbers and keep it running.
   When you conclude it and EXPERIMENTS.md "## Next" has a row, propose that row as the next experiment (same id, arms and
   metric, word for word): Gigi approved it in advance, so her ✅ only starts it.
6. The playbook's standing rules are fixed and are never proposals: true, sourced stories with one throughline; the
   no ending (every Short loops while E7 runs: FORMULAS.md "The loop"); no Vincent branding; painter dead 70+ years; English; the cover style D; the
   reels' own audio stays as it is (Gigi adds trending sounds in the apps); Gigi's dated rules in PLAYBOOK §4.

## Topic waves (every other Monday: only when `lab/waves/waves.json` exists)

A painting that just broke out for some art channel keeps breaking out for others, in other languages, for months
(Isle of the Dead + Hitler: Inspiraggio 295k in 2024, then Velum 733k, Secessio 1.13M, a Russian channel 974k in 2026).
`waves.json` lists long videos (≥ 4 min) from the last ~60 days with ≥ 50k views that beat their own channel's median by
4× or more (`ratio`; null = median unknown), with title, channel, views, date, language; `thumbs/` has their thumbnails.

1. Read every title (translate the non-English ones) and name the painting and the angle behind each breakout. Group
   the breakouts by painting: a wave = the same painting (or the same story) breaking out for 2+ channels or languages,
   or once with a ratio ≥ 20.
2. Drop what we can't make: painter dead < 70 years, no visitable museum, no public-domain image. Check
   `python automation/plan.py posted` and STORY_QUEUE.md: say if we already did it (a Short we did is a reason FOR its
   long version), and never propose a painting already in the queue's long-video list.
3. Write up to 3 `story` proposals, the strongest waves first, each with the angle that would beat the existing videos
   (a true detail they missed, a sharper famous name per PLAYBOOK §4 "Borrowed fame", the human loss behind it):
   `{"id": "P4", "kind": "story", "title": "≤ 60 chars", "change": "one sentence: what we'd make", "why": "...",
     "evidence": "channel · views · language · date for each breakout, short", "confidence": "low|medium|high",
     "story": {"painting": "Painter, *Title*", "museum": "Museum, City", "angle": "...", "hook_type": "...",
               "format": "long" (default; a Short only if it is a small, single-detail story), "when": "next free slot | YYYY-MM-DD | late Nov"}}`
   ✅ puts it into STORY_QUEUE.md (Shorts: Pinned; long videos: "Long videos (to plan)").
4. In the summary, one line on the waves: how many breakouts, the top 2 topics.

## Breakout safari (Thursdays: only when `lab/safari/safari.json` exists)

Gigi, 15 Nov 2026: we keep polishing our formulas (FORMULAS.md) by studying Shorts that broke out for other art-history
channels. `lab/safari/safari.json` lists Shorts from the last ~60 days in our niche that beat their own channel's median
Short by 5× or more (`ratio`, `views`, `dur_s`, title, channel); `lab/safari/dossiers/<id>/` holds what the runner could
get: `meta.json` (+ cuts per minute, words per minute, opening words), `sheet.jpg` (a frame every 1-3 s), `opening.jpg`
(the first 3 s), `transcript.txt`. YouTube often refuses downloads to GitHub's machines: a dossier may hold numbers
only — then say so; Claude studies those Shorts by eye in an interactive session. `lab/safari/notes.md` is the running
notebook (a copy of SAFARI.md: start from it; it is saved back to SAFARI.md with the brief).

1. Skip what isn't art-history storytelling (tutorials, crafts, ads). For each new breakout: the premise in one line;
   frame 1 (image + words); length; narration or captions; cuts per minute; the escalation; the payoff; the ending
   (loop? question to the viewer?); and which of VVSA / AVD / sharing it most likely wins, and why.
2. Update `lab/safari/notes.md`: the patterns with counts across all breakouts studied so far (length, voice vs
   captions, frame-1 premise vs question, themes, endings), and how our formulas compare. Keep it short and factual.
3. At most ONE proposal of `"kind": "formula"` per brief: a change to a formula in FORMULAS.md, a new formula (with
   its evidence: channel · views · ratio · length for each breakout), or moving a candidate into the rotation. `change` is
   the exact text to add to FORMULAS.md. Gigi's ✅ writes it there.
4. One line in the summary: how many breakouts, the strongest pattern.

## Long videos, traffic and audience (every brief)

- `lab/long.csv` (written by the same `table` command): one row per public long video: views at 24 h / 72 h / 7 d / 28 d,
  `yt_impressions` and `yt_ctr_pct` (impressions click-through rate, Studio's number; also for the first 2 days),
  `still_watching_30s` and at 25/50/75 % of the video, `avg_view_pct`, `subs_per_1k`, and the share of views per
  traffic source (`yt_src_*`: BROWSE / SUGGESTED / YT_SEARCH / SHORTS…). Judge each one on, in this order: CTR (YouTube:
  half of all channels sit between 2 % and 10 %), still watching at 30 s, impressions still growing after day 2 (the
  daily numbers are in metrics.json `reach`, per traffic source in `reach_src`), then average % viewed. Name the weakest
  of the three (thumbnail + title / the opening / the middle) and where the retention curve (`long[slug].retention`:
  [share of the video, share still watching, relative to similar videos]) drops hardest.
- Shorts: `youtube_src_*_pct` says where each Short's views came from (SHORTS feed vs search vs browse), and
  `youtube_impressions` / `youtube_ctr_pct` appear when the reach reports cover them.
- metrics.json `channel`: daily views, watch minutes and net subscribers (split Shorts / long videos when YouTube
  allows it), and `audience` (age and gender share of viewers, top countries, last 28 days). One line in the summary
  when the audience shifts (our target is Gen-Z: share of 18-24 and 25-34). Reach data starts ~2 days after
  12 Nov 2026 (the reports are new): say "not yet" until then.

## Spanish edition test (from 13 Nov 2026) — STOPPED 15 Nov 2026

Gigi stopped the Spanish channel (6 Shorts, 27 views in total, 0 subscribers) and is deleting it: no more Spanish twins,
no Spanish pulls, nothing about it in the brief. The notes below are kept for the record.


`lab/es.csv` (same `table` command): every Short on the Spanish channel (Spanish twins of our English stories, voiced by
es-ES Gacrux), with its views at 24 h / 72 h, engaged %, average % viewed, subscribers, traffic sources, and its English
original's views at 72 h. metrics.json `es_channel.audience` is the Spanish channel's audience. The question: does the
same story do better in Spanish? Compare the Spanish median at 72 h with our English median, and pair by pair. One line
in the summary until 14 Spanish Shorts are 72 h old, then a verdict and a proposal (keep / stop / scale the Spanish
channel).

## Output (both files are required)

`lab/brief.json`:
```json
{"date": "YYYY-MM-DD",
 "summary": "≤ 900 characters, plain text, for Telegram: how the last days went in numbers, the 2-3 things that matter",
 "top": [{"slug": "...", "why": "numbers"}], "bottom": [{"slug": "...", "why": "numbers"}],
 "experiment_status": "running test: interim numbers / concluded / none",
 "proposals": [
   {"id": "P1", "kind": "rule", "title": "≤ 60 chars", "change": "the exact rule text to add to the playbook",
    "why": "1-2 sentences", "evidence": "the numbers (n, medians, %)", "confidence": "low|medium|high",
    "concludes": "E1 (only when this rule is the result of a finished test)"},
   {"id": "P2", "kind": "experiment", "title": "...", "change": "what the story writer will alternate",
    "why": "...", "evidence": "...", "confidence": "...",
    "experiment": {"id": "E<n>", "question": "...", "a": "arm A, as an instruction to the story writer",
                   "b": "arm B, same", "metric": "the one main metric", "reels": 14}}
 ]}
```
- 0 to 3 rule/experiment proposals (fewer, better ones), plus 0 to 3 `story` proposals on waves Mondays. Each
  `change` must be something the story writer can follow literally.
- Propose a new test only when none is running (or the running one is concluded in this brief): one variable, two arms
  that are otherwise identical, a main metric, 14 reels (7 per arm, one week at two reels a day).
- Missing YouTube data (a permission, a broken token) goes into the summary in one line, with what Gigi needs to do.
  Missing Instagram or TikTok data is not worth mentioning.

`lab/brief.md`: the same brief as a readable page (for the record).

Finish with one line: how many reels you analysed and how many proposals you made.

Write only inside `lab/` (and use `metrics.py tiktok-add`). Never edit PLAYBOOK.md, CLAUDE.md, EXPERIMENTS.md, stories or
the schedule: Gigi's ✅ applies a proposal, not you.
