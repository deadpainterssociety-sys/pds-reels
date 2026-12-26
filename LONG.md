# LONG.md — producer brief for the long videos (4–8 minutes, 16:9, YouTube)

You run unattended in GitHub Actions (workflow `longform.yml`). Nobody can answer questions: make the best call, keep
quality at the level of the reference, and leave clear notes. **This file replaces steps 1–10 of CLAUDE.md for this
task**; CLAUDE.md's rules on what you may touch, sources and honesty still apply. Read PLAYBOOK.md (§3b "Long-form videos"
and the whole last section, *Learned from feedback*: Gigi's corrections override everything).

**The reference is `stories/repin-cossacks-long/`** (Gigi, 21 Nov 2026: "10/10 video. THIS IS THE QUALITY I EXPECT").
Open its `script.py`, `plan.py`, `visuals.py`, `facts.json` first and copy their structure, density and care. It runs 9:20; ours are now 6–8 minutes, so keep its density and cut a chapter or two, never the care. Your story
lives in `stories/<painter-keyword>-long/` with the same four files; `plan.py` writes `story.json`. Keep its care, NOT
its voice: since 28 Nov 2026 our films tell a secret, not a documentary (step 3). Don't copy its pre-29 Nov habits
either: no detail circles, no museum pin, no "It hangs in…" line, fewer and longer shots, the closing frame (step 5).

Your task names the slot: the date it goes public (Monday, Thursday or Saturday, 19:00 Madrid; three a week since 28 Nov 2026). The workflow, not you, voices the
final narration (Chirp 3 HD "Enceladus"), renders, uploads it as private scheduled, and sends Gigi the preview on
Telegram. You never publish, never call YouTube/Telegram, never read secrets. Budget: about 2–2.5 hours of work.

## 1. Pick the story
- **E4 is running (EXPERIMENTS.md, 5 Dec 2026 – 2 Jan 2027).** A Saturday slot is arm B: a **4–6 minute** film
  (560–800 words, 3–4 chapters); a Monday or Thursday slot is arm A (6–8 minutes, as below). Put
  `"experiment": {"id": "E4", "arm": "B"}` (or `"A"`) in the story; `validate_long.py` checks words and chapters by arm.
  Pick the Saturday story so it is complete in 5 minutes: one painting, one idea, mostly looking.
- **Taboo is king (Gigi, 28 Nov 2026).** Every long video is a painting whose thumbnail you simply HAVE to click:
  religious taboo (Satan, a banned image of God, a scandalous Madonna), sexual taboo (who really posed, an affair, a
  painting censored for desire; framed safely, faces not bodies), political taboo (banned, burned, a ruler insulted),
  death, madness, the occult. A pleasant masterpiece with a nice backstory is not a long video any more.
- **Proven demand beats novelty.** Etternitum's two hits (190k, 123k in their first week of long videos) were remakes of
  topics Inspiraggio had taken past 800k (SAFARI.md, 28 Nov). Before you commit, search YouTube for the painting
  (WebSearch `site:youtube.com <painting> <painter>`): a big video on it (≥ 300k) proves people want it, so make it with
  a better title, thumbnail and our own research, never their script or angle. About two in three long videos should be
  proven topics; one in three a taboo discovery nobody has covered yet. Name what you found in notes.txt.
- `STORY_QUEUE.md` → "Long videos (to plan)": take the row whose date is your slot; else the first row without a date
  or "MADE". Hard filters as for Shorts (painter died before 1956, visitable museum, a public-domain image ≥ 3000 px).
  If it fails, or it is not taboo, take the next row. Mark the row `<date> — MADE (<slug>)`, and keep at least 3 unmade rows in that table
  (add new taboo ones from the best-performing Shorts, SAFARI.md and Inspiraggio's most popular videos; one line each with the angle).
- One throughline with a turn in the middle and a payoff that answers the title. The long version of a Short we posted
  is good (the Short then funnels to it); a fresh story is fine too.

## 2. Research (this protects the channel)
- **Reliable sources first (Gigi, 28 Nov 2026: pedants caught shaky claims in our sources).** In this order: the
  museum's own page, collection entry and publications; scholarly books and articles (Google Books, JSTOR, Persée,
  university presses, exhibition catalogues, catalogues raisonnés); archives and letters (national libraries, the
  painter's correspondence, period newspapers in digitised archives); then serious journalism (The Guardian, NYT, BBC,
  Smithsonian, The Art Newspaper, El País…). Russian/Polish/Spanish/… sources are fine (translate yourself).
- **Wikipedia is a map, not a source.** Read it (via wikiwand.com if wikipedia.org refuses) to find leads, then open
  what it cites and cite THAT. Never cite content farms or listicles (TheCollector, Artincontext, Daily Art Magazine,
  My Modern Met, Medium, Ranker…), YouTube videos or social media. Every fact needs at least one source outside
  `WEAK_SOURCES` (automation/common.py); `validate_long.py` lists the ones that don't. If only weak sources say it, cut it.
- `facts.json`: 20–30 entries (15–22 for an E4 arm-B film) `{"claim", "source": "url ; url"}`, one per narrated claim;
  two sources wherever they differ. Numbers, dates, names, quotes exactly as the source has them. Legends and anecdotes are narrated as such
  ("the story goes", "he supposedly said"). Where sources conflict on a date, narrate the season or the year only.
- Quotes on screen: the words of a cited source (for a translation, a translation a source prints), under ~20 words.
- Current events (wars, lawsuits, thefts): state facts plainly, name who did what as the sources do, no opinions.
- Another channel's video on the same painting is never a source, and its script, order of details and lines are never
  ours: watch it for what people respond to, then build our own film from our own sources.

## 3. Script (`script.py`: `L = [(id, [[text, pause_s, speed], …]), …]`)
- **850–1,100 words** (≈ 6–8 min with Enceladus; Gigi, 28 Nov 2026: shorter until we monetize; E4 arm B 560–800), plain spoken English, short phrases, no clichés, no jokes at the end.
- **Tell a secret, not a documentary (Gigi, 28 Nov 2026: "our videos sound like a boring documentary"; the Satan
  video she liked "felt like a taboo controversial secret"; study in SAFARI.md, 28 Nov).** Write it like this:
  0. *One big question, answered only in the last chapter (Gigi, 14 Dec 2026; the Angelus held 47 % at 2:00, the
     films that gave their secret away in minute 1 held 23–27 %).* The cold open asks it ("Is there a coffin under
     that basket?"), every chapter brings us closer without answering it, the last chapter answers it. The idea in 3.
     below deepens the question; it must not answer it.
  1. *Talk to one viewer.* In front of the painting use "you" and the present tense ("He is smiling at you."); the
     past tense is for the backstory only.
  2. *Name the forbidden thing bluntly, then break the expectation.* Line 1 is still one claim ≤ 10 words; the next
     2–4 short lines say what is wrong with it, what it is NOT, what nobody expects.
  3. *Hand over the uncomfortable idea by ~60 s.* One plain sentence that is the film's secret: what this painting
     says about power, money, desire, faith or death, and about us. Every chapter then proves or deepens it. The idea
     is the throughline, not the painter's life.
  4. *The painter comes second, and briefly*: after the idea, about 40 s in a 5-minute film (60 s in 7), only the facts
     that serve the idea. Never open a chapter documentary-style ("Florence, the spring of 1880. Böcklin is fifty-two,
     a Swiss painter…"): open on the painting, a question, or a person doing something.
  5. *Guided looking is the spine.* At least a third of the film is ON the painting, moving the eye detail by detail
     with plain imperatives ("Look at what he is sitting on." "Now look down."), each detail decoded as a small
     revelation, from the harmless to the most disturbing.
  6. *Short hard landings.* A beat ends on a line of 3–8 words that lands its meaning, then 0.8–1.2 s of silence.
  7. *History only as a reveal*: 2–4 sentences, only when it changes how we read the painting, ending back on it.
  8. *One human crack*: a small, sourced anecdote that shows the painter (or the model, the owner) fragile or strange.
  9. *Close the circle*: the last chapter says the idea once more in one sentence and comes back to the cold open's
     first image for the reflective line, which is the film's LAST spoken line.
  10. *Few names, plain words*: at most 6 named people in a 4–6-minute film, 8 in 6–8 minutes; everyone else is "a
      critic", "his patron", "a priest". Plain words over academic ones ("paid for", not "commissioned").
  11. *The secret is in the telling, never invented*: no "banned", "hidden", "they don't want you to know" unless a
      source says exactly that. Hedges stay where sources hedge.
- **Cold open ≤ 25 s**: line 1 is ONE claim about the painting on screen, ≤ 10 words, no date ("These men are laughing at
  an emperor."). Then the stakes, the human angle, the promise. (Bosch lost 57 % of viewers in its first 25 s.)
- 4–6 chapters, each a step of the story with its own small turn; time order; a "Look closely" moment on the painting;
  the twist about two thirds in; the last chapter answers the title and the cold open, then ends with a reflective
  line. **No "It hangs in the …" line and no museum pin in long videos (Gigi, 29 Nov 2026: Shorts only)**: the museum
  is named in the story where it matters and in the description. After the last line, the painting alone (step 5).
- Hedges where the facts are legends. Dates said normally; years in `say` ("1891": "eighteen ninety-one").
- Pauses: 0.15–0.3 between clauses, 0.8–1.2 after a beat lands, 2.8–3.5 at the end of a chapter (the chapter card
  and the music's breath, step 4).
- `"lead": 3.0` in the story (plan.py): 3 s of music alone on the painting before line 1 (step 4).
- **BE VERY CAREFUL WITH PRONUNCIATION (Gigi, 5 Dec 2026: "Stasiak" came out "S-T-A-shak" in the film).** Every
  non-English name (every `ipa` key, every word with an accent or a foreign cluster) gets `chirp_ipa` in the story:
  its pronunciation **in its own language** (Wiktionary's IPA for that language; an English accent is fine, English
  pronunciation never: Gigi, 7 Dec 2026, "Jean-François Millet" came out "Jean Millais" from the English-dictionary
  IPA mɪˈleɪ). French names are French (`"Millet": "miˈlɛ"`), Spanish Spanish (`"Velázquez": "beˈlaθkeθ"`).
  `pipeline/pronounce.json` → `en-us` → `chirp_ipa` holds checked ones: use them, never contradict them (the validator
  rejects it); add new ones there. tts_chirp.py sends them as SSML `<phoneme>`. No hyphenated `chirp_say` respellings.
  `ipa` stays for the Kokoro check.

## 4. Images and music (CI downloads directly: be patient, give these Bash calls a 1800000 ms timeout)
- `python pipeline/commons.py search "<query>" 10` and `info "File:…"` (licence, author, size). 20–30 images: the
  painting (≥ 3000 px, `depth: True`, `long: 3840`), its versions and studies, the people (portraits/photos), places,
  documents, other works mentioned. Public domain preferred; CC BY/BY-SA only with the author's name: image `credit`,
  an on-screen `credit` overlay, and a line in `youtube.credits`.
- **No recordings that get claimed (Gigi, 5 Dec 2026: the Flavitsky Short was blocked in some regions by a claim on
  "Sergei Rachmaninoff performs…").** Never a famous performer, conductor or orchestra, or a transfer of a commercial
  record (European Archive LPs, "(Conductor, 1953)"), even when public domain: labels register remasters in Content ID.
  Prefer Musopen, U.S. military bands and recordings their performer released under CC0/CC BY. `pipeline/music_blocklist.json`
  lists claimed recordings and risky patterns; `validate_long.py` rejects them.
- **Music: be creative, never the same shelf (Gigi, 25 Dec 2026: "try to use higher quality maybe more popular / viral
  classical music … also, in long videos, could be more creative with music too").** 4–8 public-domain or CC recordings
  from Commons (composer died before 1956, check the recording's licence and performers; 3–5 for an E4 arm-B film),
  declared in `MUSIC["tracks"]` with `commons` titles. `python pipeline/music_pick.py --long --date <slot> <moods>` lists
  famous pieces the films within 14 days don't use; `validate_long.py` rejects repeats. Every film has: at least two
  pieces people recognise (★), at the cold open or the twist; at least three different forces (orchestra, choir, organ,
  strings, solo piano, guitar…), never piano after piano; one unexpected choice that comments on the story (a farce
  overture under a disaster, the music written the year of the painting, the piece the painting inspired); and a real
  climax under the reveal. Say in notes.txt why each piece is there, in five words. Our old shelf (Schumann's Scenes from
  Childhood, Mussorgsky's Pictures on the piano, Palestrina's Agnus Dei, Allegri, Satie's Gnossienne) rests until February.
- Declare all of them in `visuals.py` (`IM`), run `python stories/<slug>/plan.py`, then
  `python pipeline/fetch_images.py <slug> --minutes 40` (it downloads images and music; it falls back to big
  thumbnails when Wikimedia rate-limits). Check every file exists and is large enough; replace what failed.

## 5. Visual plan (`visuals.py`) — find every point by LOOKING
- `python pipeline/grid.py stories/<slug>/src/<img>.jpg` → Read the jpg; `--crop x0,y0,x1,y1 --step 0.02` to zoom.
  Name the points (faces, hands, the signature, the detail the script talks about). Tall portraits that are shown
  framed (`frame=True`, `z ≈ 0.62`) need a point near the head (`[x, 0.25]`), or the head is cut.
- **Smooth and unhurried (Gigi, 29 Nov 2026: the Caravaggio's "zooms and movements don't feel smooth, I would slightly
  extend some frames").** One shot per thought, 5–8 s as the norm, never under 3 s after the cold open (≤ 4
  exceptions); slow moves (zoom change ≤ 0.12 per shot, ≤ 3.5 %/s, zoom ≤ 3.0 on the painting: higher only shows
  the canvas texture); crossfades `fade=0.8–1.2`; consecutive close-ups of the same painting move in ONE direction
  (don't zoom in, then out, then in again); hard cuts with `hit="big"` only on the reveal (after line 1) and on the
  finished painting; `gray=` for the past/backstory, colour for the painting. `validate_long.py` checks lengths and speeds.
- **Two pictures never share the screen (Gigi, 26 Dec 2026: "two overlapping frames … looks very badly edited and
  cheap, and it's a heavily recurring error").** A crossfade is only for two pictures that both FILL the frame. When either
  one leaves bare sides (`"whole"`, z < 1, `frame`, a pair, a grid), Long.tsx takes the old one to black before the new
  one appears: write `fade=` as usual, the renderer picks. Never build a second picture over the first one yourself.
- **The title has its own moment (Gigi, 29 Nov 2026: "The Death of the Virgin" collided with chapter I).** The `title`
  card shows in the pause after the cold open and is gone ≥ 0.8 s before the chapter I card appears: give the cold
  open's last phrase a 4–4.5 s pause (title from its last word to +2.2 s, chapter I from +3.0 s). build_story.py moves
  a colliding card and warns; fix the timing instead.
- **The closing frame (Gigi, 29 Nov 2026).** After the last spoken line: ~5 s of the painting alone, clean, in colour,
  the whole picture (`"whole"`, or `"whole@1.04"` for a slow push) or most of it filling the screen (`"full@1.0"`), with
  the closing music and no voice and no text; THEN the end screen (`end` overlay from `last$+5.5` to `last$+25.5`;
  `tail` 26). The music swells there and plays out under the end screen.
- **Bare-minimum text on screen (Gigi, 28 Nov 2026: too much info text "loses class and elegance").** The narration
  carries names and dates; text appears only where the eye needs it. `title` after the cold open; a `chapter` card
  per chapter (≤ 4 words); `lower` thirds for at most 4 people, on their first appearance only, over THAT person's
  picture (check); `label` at most 8 (6 in an arm-B film), ≤ 28 characters (place · year), only on a picture the
  narration doesn't name at that moment, never on the main painting, never twice; `quote` cards ≤ 2; no `stamp`;
  **no detail circles (`ring`, `hotspot`) and no museum `pin` in long videos (Gigi, 29 Nov 2026: circles "look very
  unelegant"; Shorts keep them)**: the camera and the words point at the detail; `credit` for CC photos (prefer
  public-domain images, fewer credits); `end` for the end screen. `validate_long.py` counts them.
  **Never a big `year` date card** (Gigi, 21 Nov 2026; build_story.py drops them anyway).
- Light backgrounds (maps, sketches on paper, skies) get `dim=0.2–0.35` so labels stay readable.
- Anchors: `A(line, "word", nth)` matches lowercase words: "And"/"The"/"In" often need `nth` > 1 — check each one.
- **Music timing (Gigi, 28 Nov 2026: the Satan video "nailed classical music timing"; measured in SAFARI.md).**
  - *Music first*: the film opens on the painting with ~3 s of music alone (`"lead": 3.0`), its first note at 0 s.
  - *A new piece at each turn of the story* (the idea, the painter, the looking, the history, the ending), crossfaded at
    the chapter card; never a change in the middle of a thought. Measure each recording's loudness (5-s windows, as
    in the reference notes) and set `start` so a climax lands on the reveal or the payoff.
  - *Silence before the line that matters*: 2–4 times per film (the title reveal, the twist, the payoff), cut the
    music for the last 0.6–1.0 s before that line: `MUSIC["drops"] = [[A("c3a", off=-0.9), A("c3a")], …]`.
  - *Let it breathe*: the pause after the last line of each movement (2.8–3.5 s) is where the music comes up; hold the
    picture there. Under the voice the music is a steady bed: score.py holds the dip through short pauses in long
    videos (`duck_hold` 0.7 s, `duck_release` 1.0 s), so it never pumps between clauses.
  - *The ending plays out*: the last recording carries on under the end screen and fades over its last 8 s.

## 6. Timing pass, stills, thumbnails (your timeline is Kokoro; the final Chirp voice is ~5 % faster, anchors follow words)
- `VOICE=kokoro python pipeline/tts.py <slug> && python pipeline/align.py <slug>` (≈ 10 min), then
  `python pipeline/build_story.py <slug> && python pipeline/score.py <slug>`.
- One still per shot: `python pipeline/preview_stills.py <slug> t1,t2,…` (shot start + ~1.5 s, from
  `build/resolved.json`), assemble contact sheets of 20 and **Read every sheet**. Check: faces not cut, the right person
  under each lower third, labels readable, nothing blurry/black/empty, CC credits present, no awkward crops. Fix and
  re-check the fixed shots. Expect two or three rounds.
- **Look at the changes, not only at the shots (Gigi, 26 Dec 2026):** `python pipeline/preview_stills.py <slug> changes` →
  Read `out/changes.jpg`: five moments around every change where a picture doesn't fill the screen. One picture → black →
  the next picture. Two at once = broken: fix it before anything else. (Stills at shot start + 1.5 s can't show this.)
  `long_qa.py` checks the finished video too and stops the upload.
- `python pipeline/thumb.py <slug>`: ONE thumbnail, no text (Gigi, 5 Dec 2026: the no-text close-ups were "clear
  winners"), a **medium-high zoom on the main scene of interest**, never a face fragment (Gigi, 7 Dec 2026: "I don't mean
  super zoomed face"): the main figure(s) and what they do fill the frame. `youtube.thumbnail.focus` = the centre of
  that scene, `span` = the share of the painting's height shown: one figure in a big crowded picture, head to chest
  (Caravaggio's Virgin 0.15, the devil 0.16); one figure, head to waist (Madame X 0.30); two figures, both head to waist
  (the Angelus 0.42: man, woman, the steeple). Look at it at phone size: the scene reads, nothing important cut.
- **Packaging sells a question, not a mood (Gigi, 25 Nov 2026: Repin's "These Men Are Laughing at an Emperor" +
  "INSULTING an Empire" got 147 impressions and 0 clicks).** The thumbnail shows ONE action or oddity a stranger can
  read at phone size (the scribe writing the letter, not a crowd), and its words pose the question or claim the video
  answers ("RUDEST Letter in History", "Why Are They LAUGHING?"), never a vague label. The title makes a concrete claim
  about what is on screen BEFORE naming the painting (Inspiraggio's pattern: "This Painting Terrified an Entire
  Government"); title and thumbnail words complement each other, never repeat each other.
- **The famous name goes in the title (Gigi, 25 Dec 2026, who had to fix it herself: the Dead Christ film "talks about how
  it tormented Dostoevsky, and you didn't mention it in the title, like we said earlier on").** Before you write titles, list
  every world-famous person in your script (writer, dictator, scientist, star, royal) and what this painting did to them.
  If one is a real beat of the film, title A says so in one claim ("This Painting Tormented Dostoevsky"), and so do at
  least 4 of the 10 candidates. "Simple and big" below is about the wording, never a reason to leave the name out.
  `validate_long.py` rejects a film that says a famous name 3+ times with no title naming it.
- **Simple and big beats clever (Gigi, 14 Dec 2026, after rejecting Claude's lists again: "Think of something like
  'This is the Most Beautiful Death in Art'").** The best title is ONE confident claim about the painting itself, the
  feeling it gives, not the plot behind it: "This Is the Most Beautiful Death in Art". An honest superlative is welcome.
  No ellipses, no CAPS gimmicks, no lists of three facts, no backstory crammed in ("They Dug Her Up… for a Book of
  Poems" was rejected): the film tells the backstory; the title sells the picture. Write the title a stranger would say
  out loud standing in front of the painting.
- **Cook the title (Gigi, 3 Dec 2026: "the titles are just not punchy enough"; "The Church Refused This Painting of the
  Virgin Mary" was far too bland for what the film says; her own line: "This Virgin Was Too Dead for Heaven").** The
  title is the film's taboo said out loud, in the fewest, hardest words: the forbidden thing, the body, the sin, the
  money, the corpse, the devil, said plainly, as a claim or a question a stranger can't leave alone. 30–50 characters
  (mobile cuts around 50). Gigi's own (3 Dec 2026, the level to reach; she found Claude's first lists "terrible"):
  "Prostitute, Drowned Corpse… or the Virgin Mary?", "This Virgin Mary Was Too DEAD for Heaven", "The Church Didn't Want
  You to See Mary Like THIS". What they do: taboo nouns up front (prostitute, corpse, dead), a three-way or forbidden
  framing that opens a question, one word in caps for the voice. Also: "The Image of God the Pope Banned" (Etternitum).
  Weak (never again): "The Church Refused This Painting of …", "The Story Behind …", "The Secret of …", any title
  that only names the painting or describes the event politely. Write **10 candidates** in notes.txt under "Title
  ideas" (Gigi picks from them on Telegram), each true to the film and its sources (a rumour stays a question:
  "Was Caravaggio's Virgin Mary a Prostitute?"; no "banned" unless a source says banned), and put your two best in
  `titles` (A: the boldest claim, B: the strongest question).

## 7. YouTube fields (`plan.py` → `story["youtube"]`) and checks
- `titles`: A and B, 30–50 characters (≤ 60 at most), the film's taboo as a claim or question (step 6, "Cook the
  title"; 10 candidates in notes.txt), no numbers, no "you won't believe"; the famous name in title A when the film has one (step 6). `description_lead` (facts, names), `hashtags` (3), `credits` (all images: PD lines + every CC author/licence),
  `sources` (12–18 best public URLs: museums, scholars, archives, newspapers first; at most 2 Wikipedia links, no blogs), `thumbnail`, `intro_chapter`, `outro_chapter` (not a chapter name),
  `pinned_comment` (one line of extra fact + a question, ending with our signature 👁️, never a heart). `"next": False`. Add `"slot": "<YYYY-MM-DD>"` at the top level.
- `python automation/validate_long.py <slug>` must print no problems. Fix everything it lists and run it again.
- Do NOT render (the workflow renders on a bigger machine), do not commit or push, do not schedule anything.
## 8. The trailer Short (sends Shorts viewers to this film; Gigi, 21 Nov 2026)
- `python automation/long_plan.py shorts <slug>` lists our Shorts of the same painting. If it lists any, do nothing
  more: the bot reminds Gigi to link them to the film in Studio when it goes public.
- If it prints `none`: add a row at the TOP of `STORY_QUEUE.md` **Pinned** dated the day after your slot (`YYYY-MM-DD`),
  so the night shift makes the trailer: Painting (museum) | the angle: ONE anecdote from your film, complete in itself
  and NOT its throughline or payoff (a side story with a face or a detail on screen: a model, a prank, an object), 1–2
  sentences with its facts | its `hook_type` | notes: "Trailer Short for `<slug>`" (exactly these words, CLAUDE.md step 1
  has the rules), a slug `<painter>-<keyword>`, the leads (your facts.json entry numbers, the main image's Commons file,
  the points from visuals.py it needs). The reference row is the one for `repin-cossacks-long` (in Done once made).

- Write `stories/<slug>/notes.txt` (3 short lines, sent to Gigi with the preview): the story in one line, anything
  you were unsure about, anything she should check, and the trailer's angle (or which Short will link to the film). Then stop.
