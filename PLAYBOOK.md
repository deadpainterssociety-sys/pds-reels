# Dead Painters Society — Reel Playbook

The channel's rules. Claude follows them for every reel (see `CLAUDE.md` for the step-by-step method); Gigi can add
rules from Telegram with `/rule <text>`, which appends them to the last section. Handle everywhere:
**@thedeadpainterssociety** (Instagram, TikTok, YouTube Shorts). English only for now.

Phase 1 (manual posting, 26–30 Oct 2026): Artemisia, Goya *Saturn*, Rokeby Venus, Mona Lisa theft, Night Watch.
Phase 2 (from 31 Oct 2026): this repo does everything; Gigi only reviews on Telegram.
Week-1 review (1 Nov 2026): ~10,650 views across the three platforms. On YouTube the three reels that opened on the
painting with a one-line hook got ~1,250 views each; the two that opened on an archive photo got 1 and 34. The rules
marked "(1 Nov)" below come from that review and from the Inspiraggio competitor study.

---

## 1. The format (non-negotiable rules)

**Story**
- One true, sourced story with a single throughline and a punchline. No tangents. If a fact needs a second story to explain it, cut it.
- Shape: **hook (one line) → early reveal of the painting (≤3 s) → backstory in 4–7 short beats → return to the painting → payoff.** The payoff answers the cover question.
- **The hook (1 Nov): one punchy line, at most 12 words, that makes a claim about the painting on screen.** "Nobody was ever supposed to see this." / "Someone wrote on The Scream itself. In pencil." Never open with a date or a scene-setting ("One morning in 1911…", "A woman walks into the National Gallery…"): viewers swiped those away in under 2 seconds.
- **No ending (30 Dec 2026, test E7; before: "It hangs in the Louvre, in Paris."): the last line is an open question that line 1 answers, and the Short loops** (FORMULAS.md, "The loop"). No jokes, puns or wink lines (no "maybe not after lunch" / "don't gape").
- Gossip and scandal are welcome, but every claim must be checked against at least one solid source: museum page, Wikipedia with its references, a foundation catalogue or a scholar. Use two sources when they differ.
- Hedge in the narration whenever scholars hedge ("historians think…", "the legend says…"). Never state a legend as fact.
- **Painter dead more than 70 years** (EU public domain). Images from Wikimedia Commons, preferring files tagged *Public domain*. A scan of a public-domain original tagged CC BY-SA is acceptable only with a credit line in the caption.
- Prefer paintings in live, visitable museums (Prado, Uffizi, Thyssen, Louvre, National Gallery, and so on), so the "go see it" ending works.

**Script and voice**
- Length: 130–145 spoken words, about 55–66 s (no end card while Shorts loop, E7).
- Short phrases. Every phrase is written as `[text, pause_after_seconds, speed]`:
  - 0.25–0.4 s pause between clauses.
  - 0.8–1.0 s after a beat lands.
  - Speed 0.9–0.97 for normal lines; 0.78–0.88 for the words that must hit ("this.", "him.").
- Kokoro voice **af_heart**, phrase-by-phrase synthesis (`pipeline/tts.py`). Captions mark emphasis with `*word*`.
  Once Gigi picks a cloned voice on Telegram (`config.json` → `voice_clone`), every reel and long video is voiced in it
  (Chatterbox, `pipeline/tts_clone.py`); names then also need a `respell` entry (CLAUDE.md step 5).
- Pronunciation:
  - Every proper name and year goes through `say` (spoken form) or `ipa`, in the story file or in the global `pipeline/pronounce.json` (under `en-us`).
  - The recogniser check must read every line back correctly. Fix anything it mishears: it is usually a name, or a lone word before "…".
- Label the content as AI on every platform while the voice is synthetic.

**Visuals** (`studio/src/reel/Reel.tsx`, driven by the story file)
- **Open on the painting itself (1 Nov).** The first shot (0 s) is a close-up (zoom ≥ 1.5) of the main painting, in colour, on its most striking detail: eyes, a face, the wound, the damage. Until the hook line ends, nothing but the main painting is on screen. Archive photos, newspapers and portraits come after the hook.
- Main painting in 2.5D (depth-map parallax), with a camera cut on almost every phrase. Cuts are timed to spoken words (anchors like `"myth.8-0.05"`).
- Reveal the whole painting with a flash and impact on the hook's key word (not for nudes, see below).
- Backstory in archival images (other works, period photos, maps), greyed when it is "the past". Return to colour for the payoff.
- **Nudes (1 Nov).** YouTube can age-restrict nudity, which hides a Short from under-18s and signed-out viewers (the Rokeby Venus got 1 view on YouTube). While `nude_safe_framing` is `true` in `config.json`: set `meta.nude: true`; the cover and every shot of the painting stay close-up (zoom ≥ 1.5) on a face, hands, an object or the damage, never on breasts, buttocks or genitals; no full-painting reveal. Prefer stories whose hook isn't the nudity itself.
- Overlays:
  - Mono labels top-left for place, date or source.
  - Pin pill for the museum.
  - A title card for a name worth reading.
  - Stamps sparingly: at most one per reel.
  - Credits for archival photos.
  - `cut` (added 29 Oct): a dashed red line around the part that was kept, with the removed strips tinted red (`box` = kept area in image fractions, `shade` = when the tint comes in). Pair it with the `snip` sound.
- **Silent NEXT card (1 Nov; switched off since 31 Dec 2026, E7: Shorts loop).** The last ~1.6 s show a small "NEXT" over the next scheduled story's `teaser`, added automatically at build time (`pipeline/build_story.py`). It is a quiet promise of tomorrow, so viewers have a reason to follow. No voice, no slogan, no branding; the spoken ending stays plain. Each story writes its own `teaser` (≤ 48 characters, e.g. "The nude the Inquisition investigated") for the reel before it to show.
- Captions: EB Garamond 600, 90 px (since 29 Nov 2026; Newsreader before), 3-word chunks, emphasis in italics.
- Dark copies or low-light paintings: brighten with a negative `dim` (e.g. `-0.3`) on that shot.
- No Vincent branding or watermark for now.

**Sound**
- A famous classical recording under every reel, ducked under the voice, a different piece each time (25 Dec 2026; the synthesized pad is retired).
- A heartbeat before the big return if it helps; 0.6 s of silence (`drops`) before the line that must land.
- Whoosh on every cut, reverse sting + impact on reveals, ticks on map pins.
- Final mix normalised to −14 LUFS mono (≈ −11 LUFS measured as stereo), the same as the Artemisia reel.

**Cover (Classic style, chosen 25 Oct; layout v3 from 2 Nov)**
- **A close-up, never the whole painting (2 Nov).** The main character's face or bust (or the key scene, when the story is about another detail) fills the whole 9:16 frame, edge to edge. `cover.focus` = that face or detail, `cover.span` = how much of the painting's height shows (0.3 tight face · 0.45 bust · 0.6 half figure).
- **The top is the painting itself, darkened (2 Nov):** a smooth, long, translucent veil behind the text instead of a black band. The finish is the one Gigi chose on 2 Nov: **D, long veil with a tight close-up** (`config.json` → `cover_style`).
- **Text a little lower (2 Nov):** TikTok's and Instagram's 3:4 profile grid cuts about 240 px off the top, so the painter's name starts around 370 px.
- **The image decides as much as the words (1 Nov).** The close-up must be readable at thumbnail size on a phone. (Inspiraggio: "This Painting Is Beyond Insane" got 2.25M views, "This Painting Is Absolutely Insane" got 32.8k. Same words; the picture made the difference.)
- Painter in spaced caps (Jost); painting and year in italic (EB Garamond); an intriguing question in EB Garamond 110 px with the loaded words in italics (since 29 Nov 2026).
- **The video must answer the question.**
- (Not in looping Shorts since 31 Dec 2026: it flashed at every replay. Instagram still gets `cover.jpg`.) The cover is also the first frame of the video (0.1 s), so TikTok and YouTube can use it as the thumbnail. On Instagram, upload `cover.jpg` as the cover as well.

---

## 2. Hooks, titles and covers (1 Nov, from the Inspiraggio study and our week 1)

Inspiraggio (647k subscribers) is the art-history channel we want to compete with by the end of 2028. His hits and flops
sort cleanly by the promise the title makes. Every story declares one `hook_type`:

| `hook_type` | The promise | Proof |
|---|---|---|
| `dark` | dread: death, the devil, madness, cruelty | our Goya *Saturn* (best all-round reel of week 1); his "Most Disturbing Painting of Satan" 989k |
| `time-gap` | a mystery hidden or unsolved for centuries, with the number in the title | his "How did we miss this for 350 years?" 1.32M |
| `craft` | "how could a human paint this?" | his "How was this painted 600 years ago?" 822k |
| `sacred-strange` | a sacred or famous figure shown in an unexpected way | his "The Strangest Painting of Jesus" 1.17M |
| `dark-legend` | the painter's own dark life | his Caravaggio video 684k vs the same title for Raphael 29.6k |
| `damage` | something done TO the painting: cut, attacked, stolen, painted over | our *Night Watch* (1,266 on YouTube, best retention) |
| `hidden` | a hidden detail, or a lie everybody believes | our *Scream* note (1,284 on its first day) |

- The cover question and the YouTube title sell a feeling or an open question, never information.
- Specific beats general: a number ("350 years"), a crime, a body part. **Never vague superlatives** ("the most insane painting", "changed history forever", "the most beautiful painting ever"): they flop for him and they break our rule that the video answers the cover.
- Dread beats sadness: never build the hook on melancholy ("The Saddest Painting Ever" got 48.6k).
- A small detail needs stakes: danger, a crime or a mystery attached to it.
- YouTube title: the hook first, then the painting or the painter's name. People search for them: 64% of our TikTok search traffic in week 1 was "goya wall painting".
- About one story in four: a lesser-known painting with a dark or uncanny story. The hook must work without the name.
- Accuracy is the brand. Every YouTube description lists the sources (added automatically from `facts`); legends are called legends.
- Don't use the same `hook_type` three reels in a row. The weekly review compares views by `hook_type`, so the label must be honest.

## 3. Picking stories

- Alternate museums and moods (horror / romance / crime / comedy / mystery); avoid two dark ones in a row and two from the
  same museum in a row. Look at the last 5 posted (`python automation/plan.py posted`, `STORY_QUEUE.md`).
- Never repeat a painting that is already in `stories/`.
- Painter dead more than 70 years (died before 1956 for 2026). Picasso (†1973), Dalí (†1989), Hopper and Magritte (†1967)
  are out; Matisse and Frida Kahlo (†1954) entered the EU public domain on 1 Jan 2025. For late works also check the US
  rule: in 2026, works published before 1931 are free there.
- The painting must hang in a museum people can visit, and there must be a public-domain image of it on Wikimedia Commons
  at 2000 px or more.
- Best hooks: the seven `hook_type`s in §2. A crime, a scandal, a hidden detail, a lie everybody believes, something done TO the painting.

## 3b. Long-form videos (YouTube, from 6 Nov 2026)

**Made by themselves since 21 Nov 2026** (workflow `longform.yml`, Saturday and Sunday 20:47 Madrid, right after Gigi's
weekly Claude limit renews): Claude follows `LONG.md` (reference: `stories/repin-cossacks-long`, Gigi's "10/10"), the
workflow voices, renders, uploads as private scheduled for the slot (Mon/Thu/Sat 19:00) and sends Gigi the preview.

From the YouTube market study (6 Nov 2026): the winners tell one dark or astonishing painting story in 8–12 minutes,
every week, with a text-free close-up thumbnail and a short statement title; the decliners got longer and rarer.
YouTube numbers are the only ones that count (Gigi, 6 Nov 2026).

- **Cadence and length.** Two long videos a week, Monday and Thursday at 19:00 Madrid (Gigi, 9 Nov 2026; 19:00 since 17 Nov, between the 17:00 and 21:00 Shorts), 10–12 minutes,
  never under 8:00 (mid-roll ads). 16:9. Each one is the long version of a Short we posted, so the Short can link to it.
- **Same show as the Shorts.** Same narrator voice and speed family, same procedural music, living 2.5D paintings,
  grain, serif type, red accent. `story.json` → `"format": "long"`; build with `plan → tts → align → build_story →
  score → thumb → studio/render_long.mjs → long_finalize → long_qa` (see `stories/goya-black-paintings/plan.py`).
- **Render and check.** `render_long.mjs` renders six resumable chunks (≈ 1 h 45 min for 10 minutes on a 2-core
  machine; re-run the same command after a crash) and trims the sound to -14 LUFS / -1 dBTP, the level YouTube plays
  at (the mix itself is untouched). `pipeline/long_qa.py` checks the streams, every still against the finished video,
  the sound's offset and loudness, and draws a contact sheet of the chapter starts and chunk seams: look at it.
  A small fix after the render (a card's text, one shot) needs no new chunk: `PATCH=a-b,c-d node render_long.mjs …`
  re-renders only those frames and lays them over the old ones. Re-run `preview_stills.py` before `long_qa.py`.
- **Shape.** A 30–50 s cold open on the most arresting image and one question → title card → 5–7 chapters with
  chapter cards, each ending on an open question → a twist near the middle → the payoff → the plain line
  "It hangs in the <Museum>, in <City>." → a 20 s end screen.
- **Pace.** ≈ 135 wpm (story `speed` 0.94, phrase pauses ×1.3), a new shot every 4–8 s, crossfades between related
  shots, hard cuts with a hit only on reveals. Dates only in the narration (and in the small top-left labels), never as big
  date cards (Gigi, 21 Nov 2026); names as lower thirds, quotes as quote cards.
- **Title.** A statement of ≤ 9 words and ≤ 60 characters, no numbers; legend or praise first, horror second. Two
  titles and two thumbnails tested per video (Test & Compare).
- **Thumbnail.** Style D close-up at 1280×720 (`pipeline/thumb.py`): A = no text, B = at most three words.
- **Topics.** A famous painting or painter with a true, sourced legend; first choice: stories whose Short did well
  on YouTube, or topics where an existing video already passed ~400K views.
- **Facts and credits.** Every narrated claim in `facts`; hedges where sources hedge; CC images credited on screen
  and in the description (`long_finalize.py` writes chapters, sources, credits and subtitles). A quote card shows the
  exact words of a cited source; for a translation, the words of a translation a source prints (the narration may
  paraphrase). Check the cards against the sources before the long render.
- **Funnel.** Cut two Shorts from each long video and link them to it with YouTube's related-video field.
- **Measure.** Click-through rate, average % viewed, views at 7 days, subscribers per 1,000 views — long videos are
  compared only with long videos.

## 4. Learned from feedback

Rules Gigi added after watching reels or reading the analytics. They override anything above.

- (29 Oct 2026) The ending says plainly where the painting hangs. No jokes, puns or wink lines.
- (27 Oct 2026) Cover: the painting fills the whole lower part edge to edge — never side margins.
- (26 Oct 2026) One linear story, never "all over the place"; human pacing with real pauses, never rushed (≈130–140 wpm).
- (1 Nov 2026) Open every reel on the painting itself, close-up and in colour; nothing else on screen until the hook line ends.
- (1 Nov 2026) The hook is one punchy line (≤ 12 words) that makes a claim about the painting on screen: no dates, no "One morning in…", no "A woman walks into…".
- (1 Nov 2026) Nudes get safe framing (close-ups on faces, hands, objects) until we know YouTube didn't restrict the Rokeby Venus.
- (1 Nov 2026) Every reel ends with the silent NEXT card showing the next story's teaser. The spoken ending stays plain.
- (1 Nov 2026) Titles and covers follow the seven hook types in §2; never vague superlatives.
- (2 Nov 2026) Instagram and TikTok accept 5 hashtags at most: each platform gets its own best five (`hashtags_instagram`, `hashtags_tiktok`).
- (2 Nov 2026) Cover: a close-up of the main character's face or bust (or the key scene), never the whole painting; the text a little lower for TikTok's grid; the top a smooth translucent darkening of the painting, not black.
- (4 Nov 2026) Two reels a day, at 14:00 and 21:00 (Madrid). The two reels of a day differ in mood and museum. Timely stories (a film, an anniversary, a trend) go in STORY_QUEUE's Pinned list.
- (4 Nov 2026) Keep the reels' own audio style as it is; Gigi adds trending sounds herself in the TikTok/Instagram apps.
- (6 Nov 2026) Names are pronounced as in their original language (French especially): an English accent is fine, English pronunciation is not — Jean-Paul Marat = "zhahn-pol mah-RAH", Jacques-Louis David = "zhahk lwee dah-VEED", Charlotte = "shar-LOT". Give every foreign name an `ipa` entry (story-level when the spelling is also an English name, like David or Louis; `pipeline/pronounce.json` when it is unambiguous, like Jean or Jacques) and check the phonemes before building.
- (11 Nov 2026) Big names sell: when a famous person (a writer, a dictator, a scientist, a star) is a real part of the story, put that name in the cover question and at the start of the YouTube title (and caption_short) instead of a generic phrase. Successio's "This painting drove Hitler, Freud and Dali to obsession" got 1.1M views on a channel averaging 3k.
- (15 Nov 2026) Long videos: YouTube's "altered or synthetic content" (AI usage) box stays OFF, as on the Shorts — real paintings with a narrator are not what that label is for (`config.json` → `youtube_synthetic_label_long: false`). The AI voice is still named in the description.
- (15 Nov 2026) One identity whatever the formula: every video keeps the channel's caption font (EB Garamond since 29 Nov 2026, standard size; F3 cards included) — another font looks like another channel. The voice is always Enceladus (a preview in the quick Kokoro check voice is not the reel).
- (15 Nov 2026) Cut and reveal sounds stay soft and elegant: a faint dark breath on a cut, a cushioned low thud on a reveal (score.py's soft set); never bright whooshes or booms, at most a few soft `tick`s in a reel.
- (15 Nov 2026) The 2.5D depth effect is only a hint of relief, never a face that bulges or "jumps out": Reel.tsx caps the dolly (0.07, reached within 2.6 s, then held) and the drift, however long the shot. Don't fight the caps.
- (17 Nov 2026) Never only extreme close-ups: every reel shows the whole painting (or most of it) at least once, where it fits naturally in the story (e.g. the line that describes the scene). For nudes a single small framed view of the whole painting (`z < 1`, `"frame": true`) is fine; the close-up rules still hold for every other shot and the cover.
- (17 Nov 2026) Posting times: Shorts at 17:00 and 21:00 Madrid, long videos at 19:00 (2 h apart). The audience peak is 18:00-24:00 Madrid (US 40 %, UK 6 %); mornings are dead.
- (2026-11-19, from data · brief 2026-11-19 P1) F1 length (19 Nov 2026): aim for 59–62 s including the 2.2 s tail (about 130–138 spoken words). If the voice check runs past 62 s, cut a beat or a clause; never speed the voice up to fit.
- (21 Nov 2026) Long videos: no big date banners ("JANUARY 1938", "1907"…). Viewers care about the story, not the
  timeline: say the date normally in the narration and move on. The small mono label top-left (place · date) may stay;
  `build_story.py` leaves out any `year` overlay in a long video.
- (21 Nov 2026) French names in the final Chirp voice must sound French (Georges de La Tour was still wrong after the 6 Nov rule). Chirp reads made-up respellings literally: `chirp_say` "Zhorzh duh La Toor" came out as "Zorz". For a famous French name, give Chirp the real French spelling (no `chirp_say`): it knows painters' names. Use `chirp_say` only for a name Chirp is known to get wrong, and only with syllables English can read ("Zhee-vair-nee", "Koor-bay"), never clusters like "rzh". Keep `ipa`/`respell` for the Kokoro check and Chatterbox.
- (22 Nov 2026) The ending texts never overlap: the last caption ("It hangs in the …") and the museum `pin` must be gone
  before the NEXT / FULL FILM card appears (it fades in at the last line's end + 0.6 s). End the pin at `ending$+0.5`
  (not `+1`). In F3 caption reels the last card is held 1.6 s after its words, so also add `"nocap": [["ending$+0.5",
  "ending$+4"]]`. Check with `python pipeline/preview_stills.py <slug> <ending end + 0.2>,<ending end + 0.8>`.
- (22 Nov 2026) Borrowed fame: when a famous person is truly tied to the painting (Dalí obsessed over Millet's *Angelus* and Böcklin's *Isle of the Dead*; Hitler owned a version of the Isle; Rachmaninoff wrote music after it), name them in the title (Shorts `youtube_title`, long videos `titles`) and give them a real beat in the script, e.g. "Dalí Obsessed Over This Single Painting for Decades". Only links you have verified; a famous person's works still in copyright are narrated, never shown.
- (23 Nov 2026) Our signature emoji is 👁️, never a heart: captions, pinned comments, posts, everything (the old 🖤 is retired; no ❤️/🖤/🤍 either).
- (2026-11-26, from data · brief 2026-11-26 P2) F4 hook (26 Nov 2026): line 1 of a series is a claim about the works on screen, not an instruction. Write "These self-portraits show his mind coming apart." or "These bridges were painted as his eyes failed.", never "Watch his…" or "Watch Monet's…". Everywhere else hooks stay as they are; "Look at …" beats later in a reel are fine.
- (28 Nov 2026) Music starts with the video: a recorded track (`music.tracks`) often opens with seconds of silence. Measure it (`ffmpeg -i <track> -t 10 -af silencedetect=n=-50dB:d=0.2 -f null -`) and set the track's `"start"` to just before the first note (silence_end − 0.05 s), with a short `fade_in` (≤ 0.1 s), so the music is audible from 0 s.
- (28 Nov 2026) Taboo is king, for Shorts and long videos: pick paintings whose thumbnail you simply HAVE to click (religious, sexual, political taboo, death, madness, the occult), framed safely. Proven demand beats novelty: a painting that already took another channel past 300k is a good pick with our own angle and research (LONG.md step 1). Long videos are 6–8 minutes and three a week (Mon/Thu/Sat 19:00) until we monetize.
- (28 Nov 2026) Tell a secret, not a documentary (Shorts and long videos): talk to the viewer in the present tense in front of the painting, hand over the uncomfortable idea the painting holds in one plain line early, keep the painter's biography short and after the idea, make guided looking ("Look at… Now look down.") the spine, land each beat on a short hard line, close the circle on the opening image. The taboo tone comes from the telling, never from invented claims. Full list: LONG.md step 3; study: SAFARI.md 28 Nov (the Satan video).
- (28 Nov 2026) Music timing (long videos): ~3 s of music alone on the painting before the first word; a new piece at each turn of the story; 0.6–1.0 s of silence right before the 2–4 lines that matter most (`drops`); 2.8–3.5 s breaths at the end of each movement where the music comes up; a steady bed under the voice that never pumps between clauses (score.py `duck_hold`); the ending plays out under the end screen. LONG.md step 5.
- (28 Nov 2026) Bare-minimum text on screen: too much info text "loses class and elegance". Shorts: at most 3 labels (≤ 28 characters), one stamp at most. Long videos: at most 8 labels (6 in a 4–6-min film), 4 lower thirds (first appearance only), 2 quote cards, no stamps, chapter cards ≤ 4 words. The narration carries names and dates.
- (28 Nov 2026) Reliable sources first: museum pages and publications, scholarly books and articles, archives and letters, serious newspapers. Wikipedia is a map, not a source (cite what it cites); content farms, listicles, wikis, YouTube and social media never carry a claim. Every fact needs at least one source outside `WEAK_SOURCES` (automation/common.py); the validators check. The long videos' public source list shows at most 2 Wikipedia links.
- (28 Nov 2026) E4: one film a week (the Saturday one) is 4–6 minutes until 2 Jan 2027 (EXPERIMENTS.md). If it wins, two of the three weekly films become 4–5 minutes until we are in the Partner Programme; then 8-minute films (mid-roll ads).
- (29 Nov 2026) Long videos (Gigi on the Caravaggio film): no detail circles (`ring`/`hotspot`) and no museum pin, they "look very unelegant" (Shorts keep them); no "It hangs in the …" line (Shorts only); the film's title card never shares the screen with a chapter card; smoother, longer shots (5–8 s, slow single-direction moves, the outgoing shot keeps moving through the crossfade); the film ends on ~5 s of the clean painting (whole, or most of it filling the screen) with the closing music and no voice, then the end screen. LONG.md step 5.
- (29 Nov 2026) The channel's type and colour (Gigi chose them from rendered options): **EB Garamond** for titles, names, quotes, captions and covers; **Jost** (spaced caps) for all small text (kickers, labels, the line under a name, credits); no monospace, no Inter. Every decorative line (rules beside kickers, the bar over a name, the NEXT card's rules, rings, the cut line, map routes) is the same white as the text: no red/orange accent anywhere. Set in Reel.tsx, Long.tsx, cover.py and thumb.py; don't override them per story.
- (3 Dec 2026) Long-video titles must be punchy and taboo, not polite descriptions ("The Church Refused This Painting of the Virgin Mary" was too bland; "This Virgin Mary Was Too Dead for Heaven" is the level). 30–50 characters, the forbidden thing said plainly, true to the sources (rumours as questions). The writer lists 10 candidates in notes.txt for Gigi and uses the best two as A/B. LONG.md step 6.
- (5 Dec 2026) BE VERY CAREFUL WITH PRONUNCIATION (Shorts and long videos): "Stasiak" came out "S-T-A-shak" from the respelling "Stah-shak", after the same kind of failure with French names (21 Nov). Every non-English name gets `chirp_ipa` (its pronunciation in its own language, stress marked; see 7 Dec), which the final voice reads as SSML <phoneme>; hyphenated respellings in `chirp_say` are banned. The validators reject a story with a foreign name and no `chirp_ipa`.
- (5 Dec 2026) Thumbnails (long videos): ONE thumbnail, no text, "zoom 2" (Gigi picked it for Caravaggio and the devil; the no-text close-ups were "clear winners", so the thumbnail text test is over): a medium-high zoom on the main scene, see 7 Dec. thumb.py makes it from the full-resolution original.
- (5 Dec 2026) Music copyright: the Flavitsky Short was blocked in some regions by a claim on "Sergei Rachmaninoff performs…", a public-domain recording whose label registers remasters in Content ID. Never use recordings by famous performers, conductors or orchestras, or transfers of commercial records (European Archive LPs, "(Conductor, 1953)" titles), even when public domain. Use Musopen, U.S. military band and uploader-made CC0/CC BY recordings, or our own score. `pipeline/music_blocklist.json` lists claimed recordings and risky patterns; the validators reject them.
- (2026-12-07, from data · brief 2026-12-07 P1) (7 Dec 2026, E3 result) Every day has exactly one F3 Short (FORMULAS.md F3). The day's other Short follows the rotation F1 → F4 → F2 without F3: the formula after the last F1/F4/F2 row in STORY_QUEUE.md Done. Put the F3 at 17:00 on odd dates and at 21:00 on even dates. This replaces the rotation F1 → F3 → F4 → F2. Trailer Shorts stay outside it, as before.
- (7 Dec 2026) Names in their OWN language, never English (said again after the Angelus: "Jean-François Millet" came out "Jean Millais"). `chirp_ipa` is the native pronunciation (Wiktionary IPA for that language: Millet miˈlɛ, not mɪˈleɪ, which is "Millais"); the checked list in `pipeline/pronounce.json` wins over any story and the validators reject a contradiction. The 5 Dec "English sounds only" wording was wrong.
- (7 Dec 2026) Thumbnail framing correction: "zoom 2" means a MEDIUM-HIGH zoom on the main scene of interest, not a super-zoomed face. One figure in a crowded picture, head to chest (Caravaggio 0.15, the devil 0.16); one figure, head to waist (Madame X 0.30); two figures, both head to waist (the Angelus 0.42). `youtube.thumbnail.span` per film.
- (14 Dec 2026) One Short a day, at 21:00, and it is the bold Short (F5, E6, 15–28 Dec): silent, the one-glance taboo detail in the first second, 13–24 s, looping back to its first frame. After 100 videos and a flat ~1,000-view median, fewer and bolder beats more. The four ready Shorts in the old formats are parked (STORY_QUEUE.md).
- (14 Dec 2026) Long videos keep ONE big question open from the cold open to the last chapter (the Angelus: "is there a coffin under the basket?", answered by the X-ray at the end; 47 % still watching at 2:00 vs 23–38 % for the others). Never hand over the film's secret in the first minute. LONG.md step 3.
- (14 Dec 2026) Titles: simple and big beats clever. ONE confident claim about the painting itself ("This Is the Most Beautiful Death in Art", Gigi's model), honest superlatives welcome; no ellipses, CAPS tricks, three-fact lists or crammed backstory. Gigi writes the final titles herself for now; the writer's candidates must aim at this level. LONG.md step 6.
- (18 Dec 2026) Every Short makes its point plainly, however short (Gigi on the Mantegna feet F5: "0 storytelling skills… what is the point? why did he paint it this way?"). A strange detail is only the hook: the cards must then say WHY it is so (the artist's reason, as the sources give it) and what it does to the viewer, in a chain a stranger can follow with no art knowledge (what is odd → what the "correct" version would look like → why he chose otherwise → what that means for you). No cryptic fragments, no loose facts beside the point (e.g. who owned it), nothing the viewer must already know.
- (19 Dec 2026) The main image is the CLEANEST scan, not just the biggest file: compare the 2–3 best Commons files at a close crop of the face (natural colour, visible brushwork, no glare, no heavy JPEG) before choosing. Repin's Ivan: Gigi's pick "Iván el Terrible y su hijo, por Iliá Repin.jpg" (2023 px) looks far better than the 2992-px "Répine Ivan le Terrible…" file we used. Thumbnails come from that scan too.
- (19 Dec 2026) Short storytelling, again (Gigi on the Cossa Saint Lucy F5: "Again, I'm not quite getting the story"): each card is one plain step that follows from the one before, and the chain ends on the point (odd detail → the usual explanation → why it's wrong → the real reason → what it means for the picture in front of you). Name the subject the first time it matters ("Saint Lucy", not "she"); never reuse a word in two senses in one reel (the "legend" of the eyes vs. the Golden "Legend"); no bare puns or terms ("a pun", "attribute") a stranger must decode; the twist card points back at the painting.
- (25 Dec 2026) Two Shorts a day again from 1 Jan 2027, 17:00 and 21:00: one reach Short (F5 or F3) and one subscriber Short (F2 two days in three, else F1 or F4). F3 at most one Short in three. `python automation/plan.py next` says which formula each free slot needs. This replaces "one Short a day" (14 Dec) and "one F3 every day" (7 Dec).
- (25 Dec 2026) Music: famous, high-quality classical recordings, and variety. "I feel you are using the same three tracks in every short, and that DOES look copy paste." Every Short (narrated ones too) runs on a real recording of a piece people know, never the synthesized pad; no piece twice within 10 days in Shorts or 14 days in films; the piece fits the story and starts where it is famous. Long films: at least two pieces people recognise, three different kinds of ensemble, one unexpected choice. `pipeline/music_pick.py` + `pipeline/music_library.json`; the validators check. This replaces "keep the reels' own audio style" (4 Nov).
- (25 Dec 2026) Night on Bald Mountain stays allowed (Gigi: "Don't" retire it); the no-repeat rule applies to it like to any piece.
- (25 Dec 2026) Long-video titles name the famous person when the film has one: the Dead Christ film tells how it tormented Dostoevsky and neither title said so; Gigi had to change it on YouTube. Said on 11 and 22 Nov already; now `validate_long.py` checks it (a famous name spoken 3+ times must be in a title). LONG.md step 6.
- (26 Dec 2026) Say what is wrong in words anyone can check with their own eyes, before any number (Gigi on the Ingres odalisque F5: "Bad storytelling again. 5 bones what? I don't understand what is wrong with her?"). Card 1 names the visible oddity ("Her back is far too long."), never a count or a term the picture can't show ("five bones too many"). A number comes only with its comparison to the viewer or to normal ("Your lower back has five bones, but hers would need ten."). Then why the artist did it. Test: a stranger who sees only the cards can say what is odd, compared with what, and why.
- (26 Dec 2026) Long videos: never two overlapping pictures ("it looks very badly edited and cheap, and it's a heavily recurring error in our videos"). A whole painting fading in over a close-up left the close-up showing on both sides; found in all 19 films, because the stills were always taken after the change. Now the old picture goes to black first (Long.tsx), the changes are looked at (`preview_stills.py <slug> changes`) and `long_qa.py` stops a film that has it.
- (30 Dec 2026) **No more endings: every Short loops** (Gigi: "remove the 'it hangs in ...' ending, and force that all the shorts endings loop onto the beginning … with an image and maybe with an open question … a sudden ending (no ending vibe)"). Our curves agree: viewers left 3.5 times faster once the ending started, in 76 of 78 Shorts. How: FORMULAS.md "The loop"; test E7 in EXPERIMENTS.md. It replaces the rules of 29 Oct (plain ending), 1 Nov (NEXT card) and 22 Nov (ending texts) for Shorts. Long videos keep their own ending.
<!-- new rules go here -->
