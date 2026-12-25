---
name: in-this-town-shorts-blender
description: >-
  Make a vertical (9:16) narrated Roblox story short in the measured "in this town" format, rendered in Blender instead of Studio: the story sets the length with a 60 s floor, about 26 beats at a measured 2.5 s median shot, a six-word hook inside 1.9 s, word-timed captions at 0.30 s per word, daylight Roblox town sets, the 33-character cast with real Roblox geometry. Use when writing, storyboarding, voicing, captioning, rendering or QA-checking one of these videos without Roblox Studio, or when someone asks for an offline or Blender version of an "in this town" episode, a beat sheet, or a caption file for one.
license: MIT
compatibility: any agent that reads SKILL.md (opencode, Claude Code, Codex); the scripts need python3, ffmpeg and ffprobe; the render route needs Blender 4.2 or newer
metadata:
  audience: short-form video creators
  workflow: blender-eevee
---

# In-this-town story shorts, Blender edition

**Routing:** For original cinematic block-character shorts and live facial acting, use the full animation-studio folder instead. This flat bundle remains the legacy genre-specific skill.

One vertical (9:16) narrated Roblox story short, built to numbers measured from 50 videos in this format (22 accounts, 10,783 frames at 2 per second, word-level audio from the top 10). Every number in the references is measured unless it says otherwise. If the hook is not "In this town", these numbers are the wrong ruler.

This edition renders in Blender with the cast from `town-story-engine` (real Roblox body meshes, real catalogue clothing, 33 characters baked and included). The numbers are the same as the Studio edition: only the render route changes. `in-this-town-shorts` is the Studio edition; use that one when a Roblox Studio session is available, because the engine is the only thing that renders the real in-engine look.

## What differs from the Roblox edition, and why

Everything about the story is identical in both editions: the hook, the pacing, the captions, the beat sheet, the QA numbers. Only these differ, and each row says why.

| | Roblox edition | This edition | why |
| --- | --- | --- | --- |
| Depth of field | none: the measured videos are sharp behind the subject | background blur by shot size, from their look table: 0 px on a wide, ~3 px on a medium, ~6 px on a close-up at 540 wide by day (night 1.5 / 6.5 / 10), applied per shot with an auto f-stop | the owner asked this edition to diverge here; their table is tuned per shot size so a wide stays sharp. Their numbers, not measured by us [unverified] |
| Camera | place the camera and aim it | a stage-and-orbit rig: target, distance, azimuth, elevation, roll, vertical FOV, lens shift, with their defaults (target 3 studs up, 14 studs away, 8 deg up, 50 deg FOV) | a story stages the action at the origin; orbiting one rig keeps hero and extras framed by changing one number, and lens shift reframes without moving |
| Light | inherited from the engine sky, sun and materials | sun, ambient, haze and a compositing grade, numbers from their 8 look presets (`day`, `night`, `interior`, `hall`, `hall_night`, `room`, `dusk`, `aerial`) | there is no engine to inherit the look from, so the preset numbers are the whole look. Theirs, tuned against the engine [unverified] |
| Post grade | none, the engine output is the look | their `vivid` grade on every frame: clarity 0.35, contrast 0.30, gamma 0.93, vibrance 0.55, sat 1.05, warm 0.04 | Blender's Standard view transform is flat next to an engine frame without it. Their numbers [unverified] |
| Frame checks | the engine keeps the camera inside the set | a pixel check for empty frames (their `frame_qc`) plus contact sheets, before you deliver | a Blender camera can end up inside a wall and render one flat colour that no plan check can see |
| The cast | built in Studio from catalogue ids in Luau | 33 characters baked and included, imported with `vendor/blender/rbx_import.py` | there is no Studio to build them in, so the geometry ships with the skill |
| Character stills | screenshot the place | their `thumb.py` renders posed R6 stills on a transparent background for a cast sheet | a cast sheet is how you judge a character before committing to a story, and it is cheaper than a place |
| Captions, hook, pacing, beat sheet, QA | measured from the 50 videos | identical, untouched | these are not render decisions, so they do not move with the renderer |

## The ten non-negotiables

1. **The story sets the length, with one floor: 60 s.** Build the beats the story needs (26 in the worked example, which lands at 65 s); nothing else about length is fixed. No shot under **0.7 s**, none over **4 s** except the final hold. The floor is the only duration rule because it is the only duration fact with evidence behind it: in a 382-video pool, 8 videos sit at 50-60 s against 37 at 60-70 s, a **4.6x step across the minute** (`formula.md`).
2. **Hard cuts carry the episode.** Whip, punch-in, fade and insert are the only other moves, each with a place and a frame count in the transition table in `formula.md`. No dissolve, no glitch, no zoom-blur.
3. **Depth of field follows the shot size** (this edition, see the table above): 0 px on a wide, ~3 px on a medium, ~6 px on a close-up at 540 wide by day, more at night, applied per shot with the auto f-stop in `render-bridge.md`. No other blur except motion blur on a fast move.
4. The **first six words** land inside **1.9 s**, opening on "In this town".
5. The **last line closes the opening sentence**.
6. **Captions are the narration**: 1-2 words, **0.30 s per word**, white bold with a black outline, bottom third, centred.
7. **Cuts land on word boundaries**; a caption never runs past a cut.
8. **Daylight default** (9 of 50 are dark), one colour world per place.
9. **1-3 recurring characters**, one signature item each, faces as discrete state swaps.
10. **Fixed town vocabulary**: main road with double markings, detached houses with fences, brick store, chain-link fence, forest with a waterfall, sports field with a scoreboard, three interiors.

Then measure, do not assume: run `scripts/check_episode.py` on the finished file, and report a miss as measured rather than changing the plan quietly.

## The render route, in seven steps

1. Plan the episode: `formula.md` for the script, `hooks.md` for the first two seconds, `beat-sheet.md` for the beats and the length they add up to.
2. Voice and word times: `audio.md`, then `scripts/captions_ass.py` for the caption file and the word timings.
3. Build the scene in Blender: characters from `assets/avatars_classic/<name>/` through `vendor/blender/rbx_import.py`, places and light from `references/cast-and-places.md`.
4. See it as stills first (`references/previz.md`): the character sheet, the look and set test, the frame strip at low samples, the count sheet. No full render starts until the strip is approved and `scripts/check_episode.py --plan <plan> --previz out/previz` reports no fail.
5. Render: `references/render-bridge.md` has the setup, the EEVEE settings, the camera rig and the per-shot depth of field, the lighting presets and grade, the loop and the frame naming.
6. Assemble and burn the captions with ffmpeg, as `captions.md` says.
7. Measure with `scripts/check_episode.py` and fix what it reports (`qa.md`).

## What Blender costs, in one line each

- **The characters stay real.** The included geometry is Roblox's own R6 body and head meshes with the catalogue clothing composited into the engine's 2048x1024 atlas, so the avatar is not a lookalike.
- **The light is not the engine.** Blender reproduces the Roblox "Future" look by hand (sun, ambient, bloom, haze, grade). At phone size the difference is small; on a face close-up, on neon and on reflective surfaces it shows.
- **No Roblox account, no Studio, no upload.** Everything renders locally. The cost is that a new character needs the build path in `cast-and-places.md` (a Windows Roblox install for the body meshes) instead of three lines of Luau.

## References, read on demand

All paths are under `references/`.

| Need | Read |
| --- | --- |
| script, hook, turn, ending | `formula.md`, `hooks.md` |
| the beat sheet, the length it adds up to, where the transitions land | `beat-sheet.md`, `formula.md` |
| the stills stage before the render, and the gate | `previz.md` |
| voice, word times, mix, silence | `audio.md` |
| captions and the ASS style | `captions.md` |
| the cast, the build path, places, light | `cast-and-places.md` |
| Blender: setup, import, camera, EEVEE, loop | `render-bridge.md` |
| the check before posting | `qa.md` |
| a fresh chat for a new episode | `episode-prompt.md` |
| what the study measured, what it withdrew, and what it cannot tell us | `research.md` |

The study itself sits in `research/` at the root of this repository: the final PDF, the 29-row CSV and two frame montages. `references/research.md` summarises them, names the claims they withdrew, and cites each file by path.

Scripts: `captions_ass.py` (plan in, word-timed `.ass` out), `check_episode.py` (measure a finished MP4), `bundle.py` (rebuild the single-file version).
Assets: `assets/avatars_classic/<name>/` is one rigged-ready character each (33), `assets/recipes/<name>.json` is its recipe, `assets/cast_lineup.jpg` is the whole cast on one sheet, `assets/beat-sheet-65s.json` is the shot layout as data.
Vendored: `vendor/` holds the character build path from `CocajolaOffical/town-story-engine` (MIT); read `vendor/NOTICE.md` before you redistribute anything.

## Provenance

December 2026 teardown of 50 videos plus word-level audio from the top 10. Render, cast and audio procedure imported from `laSenu/roblox-in-this-town` and `CocajolaOffical/town-story-engine`; our measurements stay authoritative, and every imported number that conflicts is listed at the end of the reference it came from. Inferences are marked [I].

---

Everything below is the bundled copy of this skill's references, scripts and data
assets, so this single file carries the text of the whole thing. The cast is not
here: 33 baked characters live in `assets/avatars_classic/<name>/` in the folder
(about 64 MB) and the character build path lives in `vendor/`. Ask for the folder
before you plan a render, and read paths in the text as relative to `SKILL.md`.

---

## Reference: the formula

`references/formula.md`

## The formula, with its numbers

Everything here is measured from 50 videos in the "in this town" format (22 accounts, 10,783 frames at 2 frames per second, roughly 90 minutes of video), plus word-level audio from the top 10 (1,043 s of speech, about 2,700 words). Figures marked [M] are measured. Figures marked [I] are inference and are named as such.

The 50 videos were sampled from the most-viewed end of the format. Views are read off the profile grid, so they are rounded (105.6M, not an exact count). Nothing here is a claim about what makes a video go viral.

### Duration: the story sets the length, and 60 s is the floor

**The story sets the length.** Build the beats the story needs, let the words set the time at 0.30 s per word, and the total falls out (`beat-sheet.md`, "How the length falls out"). There is no target length and no ceiling.

**One duration rule, and it is a floor: 60 s.** [M] In a pool of 382 videos from the trend's hashtags, binned by duration in 5-second steps: 3 sit at 50-55 s and 5 at 55-60 s (8 below the minute), against 19 at 60-65 s and 18 at 65-70 s (37 above it). That is a 4.6x step across the minute mark. Something at 60 s changes what creators do. [I] The usual reading is the monetisation threshold, but the histogram shows a threshold exists, not why. It is the only duration fact that survived a test, which is why it is the only duration number left in this skill.

**What is description, not a rule.**

| Measure | Top 10 | The other 40 |
| --- | --- | --- |
| Median duration | 76 s | 112 s |
| Median cuts per minute | 21.8 | 22.5 |
| Median first cut | 2.8 s | 2.5 s |
| Median brightness | 130/255 | 129/255 |
| Median saturation | 39% | 43% |

[M] Across all 50: median duration 108 s, range 62-314 s. Read the table as a description of two hand-picked groups. When the whole pool was tested instead of two chosen halves the difference went away: **Spearman 0.01 between duration and plays across 382 videos**, and 0.008 across the 155 in this format. The earlier "shorter wins" reading, and the -0.24 correlation computed on the 50-video set, are **withdrawn**: they describe how the sample was chosen, not what the audience rewards. `research.md` has the numbers.

So a story that needs 26 beats lands where its lines land: the worked example in `beat-sheet.md` happens to run 65 s, and a story with more cases and longer lines runs 80 s. Both are inside the format. Only the 60 s floor is not negotiable.

### Cuts and transitions

**The baseline, stated honestly first.** Cadence and the transition mix did not separate winners from low-view videos: 10.5 cuts against 10.0 in the first 30 s (p = 0.46), and the shares run hard cut 44.8% against 53.3%, whip 26.0% against 22.8%, zoom 24.0% against 21.0%, fade 5.2% against 3.0%, with the largest gap pointing the wrong way. So the table further down is **craft**, built from what the winners' footage looks like shot by shot, not a rule the numbers prove. What the corpus does support is the vocabulary, the floors and the ceilings:

- [M] 22.2 cuts per minute (p10 17.8, p90 26.0). That is one shot every ~2.7 s.
- [M] Shot length: median 2.5 s, p10 1.5 s, p90 4.0 s. No shot longer than about 8 s in any video of the sample.
- [M] High-resolution measurement (0.1 s) on the top video: shots between 0.7 s and 2.8 s. **Nothing under 0.7 s**, and that is the floor for any shot here.
- [M] First cut: median 2.5 s. 22 of 50 videos (44%) cut inside the first 2 s, 41 of 50 (82%) inside the first 4 s.
- [M] Cuts land on word boundaries and in the middle of speech: the last word of a sentence completes, then the cut. The median distance from a pause to the nearest cut is 0.58-0.68 s.
- [M] Hard cuts dominate by a wide margin. Every cut checked by eye was a straight cut, no dissolve.
- [M] Whip pan with motion blur exists, at most as a transition. Punch-in exists as a sudden zoom inside the same scene. No evidence of made effect transitions (glitch, zoom blur). Hard cut, whip, punch-in and a rare fade are the whole vocabulary.
- [M] No freeze longer than 1 s in any of the 50.

**Rhythm:** [M] 3.74 cuts per 10 s across the 50. Counting in-shot motion (zoom, shake, an element entering) the total rises to 12.2 events per 10 s. The top 10 sit at 12.7, so there is no real difference.

[M] Per-10-second cut map for the top 10 is flat: 3 to 5 cuts in every window from start to finish, no build-up and no slow-down. The last window is the calmest in almost every video (0 to 2 cuts), so the ending is left on a longer shot to close the sentence.

#### The transition table

Frame counts are at 30 fps, so 1 frame = 33 ms. [M] is measured in the corpus, [C] is craft convention the corpus cannot confirm at 2 frames per second, [I] is inference.

| Transition | When it is right | How long it takes | Where in the beat | Source |
| --- | --- | --- | --- | --- |
| **Hard cut** | the default: every cut, unless one of the four below earns its place | instant, one frame. Place it **1 frame (33 ms) before the stressed syllable starts**, so the new frame is already up when the syllable lands | everywhere; the escalation (beats 3-9) and the turn (10-14) are carried by hard cuts alone | [M] every cut by eye is straight, and cuts land on word boundaries in the middle of speech; [C] the one-frame lead |
| **Whip pan or blur** | the next place is far, or the energy has to jump: the outgoing shot needs a fast directional move, and the incoming shot continues in the same direction | the blurred stretch covers **4-6 frames (0.13-0.20 s)**; the fully smeared frames stay under 0.2 s or it reads as a mistake | out of the hook into the first case (2-3), or on a place change inside the escalation (3-9) | [M] whips exist, 26.0% of winner transitions against 22.8% low-view; [C] the frame count, because 2 fps cannot resolve a 0.2 s blur |
| **Zoom or speed ramp** (punch-in) | the line is the point and the frame must tighten on the same subject without cutting away | the size change completes in **2-3 frames (0.07-0.10 s)**: the measured punch-in is sudden, not a slow push. If you ramp, keep the acceleration under 0.2 s so it still reads as a punch | on the reveal word in the turn (10-14), or on the last word of a case in the escalation | [M] punch-ins exist as sudden zooms, 24.0% against 21.0%; [C] the ramp curve |
| **Fade** | the close, and only the close: the episode ends on a held beat instead of a cut | a dip to black over **6-9 frames (0.2-0.3 s)**, so it reads as a dip; the final fade can run 0.4-0.6 s because nothing follows it | into or on the last beat (26) | [M] fade share 5.2% against 3.0%, the last window is the calmest (0-2 cuts), no freeze over 1 s; [C] the durations |
| **Reaction or insert cut** | a line needs a listener's face or a detail to land: cut to it for one or two words, then back | never under **0.7 s** (the measured floor for any shot), so 0.7-1.0 s; leave on the next word boundary | after a case in the escalation, or on the mother's freeze in the choice (15-20) | [M] the 0.7 s floor from the 0.1 s-resolution pass; [C] the one-to-two-word placement |

**Playing with half-seconds.** The units you actually control are the word (0.30 s), the sentence (3-7 words, 1-2 s) and the shot (0.7-4.0 s). Half a second is between one and two words, so it is the smallest change that still reads as a decision: 0.5 s more on a shot buys one word of narration and the pause after it. Tune in half-seconds, then look at the caption file, because `captions_ass.py` reports every shot whose words no longer fit their slot.

### The hook

- [M] The first six words land inside the first 1.9 s.
- [M] The formula is a general rule about everybody plus an exception that is the narrator.
- [M] After the hook, the top video holds a single stretched sound-effect word ("HUSS") for 1.6 s as a beat before the story starts.
- [M] The longest pause in that video (1.08 s) sits exactly there, right after the hook line.

See `hooks.md` for the ten transcribed opening lines.

### Speech

- [M] Speech rate 3.3 to 3.6 words per second (top 10 range 2.67 to 4.49, median 3.38).
- [M] Speech is nearly continuous: only 6% to 16% of word boundaries have a silence longer than 0.25 s. Median pause 0.32 to 0.44 s.
- [M] Pauses do not sit on cuts. The median distance from a pause to the nearest cut is 0.58 to 0.68 s, so the edit cuts in the middle of speech. Cuts follow the caption and the visual rhythm, not the voice.
- [M] The caption rate matches the speech rate, which means the caption is not a summary of the narration. It is the narration, word for word.
- [M] Volume changes sharply at cuts (the ratio after/before runs 0.10 to 3.11, median 0.77 and 0.65), and 9-10% of the time is near silent. Each shot carries its own sound element.

### Captions

- [M] Word by word, 3 to 4 words per second (180 to 240 words per minute). A word stays about 0.30 s.
- [M] One or two words on screen at a time. Never three.
- [M] White bold with a black outline, bottom third, centred in the frame.
- [M] Cuts land on word boundaries, not in the middle of a word: the last word of a sentence completes, then the cut, then a new line. [I] The cuts are edited on the caption track.
- [M] The whole story is in the caption. The image carries the place, the caption carries the story, and a deaf viewer misses nothing.

Full spec and the ASS style: `captions.md`.

### Picture

**Light.** [M] Median brightness 129/255. Only 9 of 50 videos sit below 95 (dark). Daylight is the rule, night is the exception. Saturation around 42%.

- Daylight palette: high-saturation blue sky, plain green grass, orange and red brick, grey asphalt with white and yellow lane markings. Flat colours, no complex gradients.
- Evening palette, for the turn only: low warm orange on the horizon, long shadows, visible light shafts indoors while detail stays readable.

**Why it reads as Roblox and not as generic 3D.** [M] Blocky shapes with sharp edges and no bevel, flat materials with no normal maps, lighting with no realistic reflections, flat single-colour sky, big-headed character with cylindrical limbs. No real depth of field; blur appears only as motion blur on fast movement.

**Characters.** [M] Head large against the body (about 1:2.5), cylindrical or cubic limbs, no visible joints, hands often undefined. Face: two black dot eyes, a line or simple shape for a mouth. Three states only: neutral, sad (slanted eyebrows), smiling. Transitions between states are instant swaps, not rigging. One distinguishing clothing item per character (a blue police cap with a gold star, a white tank top, a red headband, a school uniform), which is what makes the character readable in a wide shot. 1 to 3 recurring characters per story. Crowds of 10+ only in street and field shots. The same character keeps the same clothes and colours across shots and across videos on the same account; between accounts the characters differ completely while the visual vocabulary stays the same. Some accounts burn the @handle in the middle of the frame.

**Camera.** [M] Close-ups at eye level or slightly below, background still readable, no bokeh. Wides very low, at ground or water level. Overhead or top-down at 60 to 90 degrees for crowds. A foreground obstacle in most shots (chain-link fence, a head at the frame edge, a lamp post); this is the strongest signal that the shot is framed rather than an overview. Slow drift inside a shot, never random handheld. Fast movement only as a transition.

**Two things that look like winner traits and are not.** The one-word face close-up and the interior set both belong to the **low-view** column: a close-up on a face with a single word under it appears in 2 of 10 winners against 6 of 19 low-view videos, and an interior appears in 4 of 10 winners against 12 of 19 low-view. Neither is a thing to copy. Use a close-up when the line needs a face and an interior when the story needs a room, and do not reach for either because it feels like the format.

**Town vocabulary.** [M] Every account builds the same town from the same parts: main road with double lane markings and sidewalks, detached houses with a lawn and a fence, a brick store with a glass front, a chain-link fence, a forest with a waterfall, a sports field with a scoreboard, and interiors (kitchen with a microwave, bedroom, living room). Accounts differ in their assets, not in their layout: straight streets, low angles. [I] That is why the place is familiar from the first second.

### Structure

[M] From the four videos with full transcripts: a general rule, then three specific cases, then an exception or a turn, then a close that repeats the opening sentence. There is no plot in the usual sense: a list that escalates and then breaks.

- Sentences are 3 to 7 words, then a cut.
- The ending closes the opening: the character who was excluded at the start either gets what the group got, or is left alone.
- [M] Numbered parts (part 1, part 2) and accounts that bring the same character back in consecutive episodes, which is why single accounts carry several videos above 13M in the sample.
- [I] Plant one detail in the first 15 s that pays off in the last 10 s.

### What the numbers do not claim

- Views are rounded and the sample came from the most-viewed end, so no causal claim about length and reach.
- Cut detection at 2 frames per second cannot see a shot shorter than about 1 s, and cannot tell a hard cut from a fast camera move. Effect names (punch-in, sticker pop, shake, freeze) need at least 10 frames per second, which was run on one video only.
- Locations were not counted, only cuts. "How long it stays in one place" would need a manual scene definition per video.
- The audio pass measured the voice, not the music or the effects: the loudness envelope cannot separate narration, music and sound effects.
- The frames prove the style, not the tool. One YouTube lesson in the niche builds episodes with a mix of Claude and Blender rather than Roblox itself, so nothing here says which engine a given video used.

---

## Reference: hooks

`references/hooks.md`

## Hooks

Every hook number in this file comes from the 50-video winners corpus, not from a reading of the ten biggest.

**Both groups are classified now.** The 45 below are the winners. A 19-video low-view set from the same trend was classified the same way (17 usable, two silent), and its split sits under the winners' table. Hook type does not separate the two groups. `research.md` carries the study and its limits.

**What was captured.** 48 hook captures came back from the corpus, cut as the first 6.3 s of each video. 45 are usable and classified below. Three of the 48 are not usable: two captured only the words "In this town" inside the window because the voice starts late, and one came back garbled, most likely music or a different mix. A fourth video never loaded, so it has no file at all. Those four are excluded from every share below, and the shares are out of 45.

**How the lines were read.** The ten opening lines quoted further down are transcribed from the audio with a local speech-to-text pass (faster-whisper, small model, word-level timings). They are not read from the caption overlay: OCR on white captions over bright daylight produced unusable text, which is why the audio route was used.

### The classification of all 45

| Hook type | Count | Share of 45 | What it does |
| --- | --- | --- | --- |
| Rule plus exception | 8 | 18% | states the town's rule, then the narrator as the exception, inside the same sentence |
| Premise, the rule of the world, no exception | 34 | 76% | states the town's rule and lets it stand |
| Meta: the episode is about the trend itself | 3 | 7% | the hook is about the format, not a story inside it |
| Question | 0 | 0 of 45 | none |
| Countdown | 0 | 0 of 45 | none |
| Direct call to action | 0 | 0 of 45 | none |

Inside the premise group, 5 of the 34 open on a "see that guy?" cutaway, and 2 state a twist in the hook itself ("here's the catch", "three rules").

### The same classification on the low-view group

Nineteen videos, 5,510 to 39,700 plays, same trend, same window, same reader.

| Hook type | Winners, of 45 | Low-view, of 17 |
| --- | --- | --- |
| Premise, the rule of the world | 34 (76%) | 12 (71%) |
| Rule plus exception | 8 (18%) | 0 |
| Meta: the episode is about the trend | 3 (7%) | 0 |
| In-scene dialogue: opens inside a scene, no intro line | 0 | 4 (24%) |
| List or countdown ("3 ...") | 0 | 1 (6%) |
| Question / direct call to action | 0 | 0 |

Two of the 19 are silent inside the window, so they have no hook class and the shares are out of 17.

**The hook is not what separates them.** The premise family is the majority in both groups, 76% against 71%. A low-view video in this trend opens the way a winner does about three times in four. Do not treat the hook as the lever: whatever separates the groups lives after it.

**Two types exist in the trend that no winner used: in-scene dialogue and the list or countdown.** Four of the 17 low-view videos open inside a scene with no intro line, and one opens on a list. They are the other vocabulary: instead of stating a rule of the world, they drop the viewer into a scene. None of the 45 winners did either. That is a stronger statement than "rare": the winners' vocabulary does not contain them.

**"In this town" or "In my town" spoken inside the first 6 s: 45 of 45 winners against 0 of 17 low-view.** It is the widest gap in the study and it is **confounded**: the low-view videos were collected by searching video descriptions, not by listening to narration, so the selection can produce that zero on its own. Keep the caveat attached to the number and do not read it as a cause.

### The rule the data supports

**The winning hook states the town's rule in one sentence.** Not a question, not a promise, not an address to the viewer: a rule of this world, spoken as fact, with the story left to prove it. 42 of the 45 are exactly that (the 8 rule-plus-exception and the 34 premise hooks); the other 3 are episodes about the trend itself, which is a different thing and not a shape to copy for a story.

Question, countdown and direct-address hooks are not merely weak in this sample. They are **absent: zero of 45**. Do not reach for one because it feels like a stronger opener. Nothing in the winners' corpus supports it, and the two shapes that do appear are already an overwhelming majority.

The low-view set shows what those types look like in practice: one list or countdown, four in-scene dialogue openings, no questions. So they are not unthinkable in this trend, they are simply not what a winner does with it.

### The ten transcribed lines

| # | Account | Views | First sentence |
| --- | --- | --- | --- |
| 1 | larpniverse | 105.6M | In this town everybody goes out partying except me. |
| 2 | larpniverse | 62.5M | In this town everybody says [Hush, hush, hush, hush, hush]. |
| 3 | synelite1 | 25.9M | In this town everybody [husses] except me. |
| 4 | elii.rbl | 20.4M | In this town, everyone's name is Adrian. My mom is Adrian. My dad is Adrian. |
| 5 | goopie.yt | 16.6M | In this town, you don't buy animals, you throw food, and whatever comes running is yours. |
| 6 | neyroblox23 | 16.4M | In this town, every kid looks exactly like their dad. |
| 7 | synelite1 | 16.1M | In this town, everyone's playing GTA VI except me. |
| 8 | neyroblox23 | 15.2M | In this town, every time someone says your name, you get $1. Here's the catch. |
| 9 | zaylento.yt | 14.7M | In this town, there's a monster that can only move in the dark. |
| 10 | synelite1 | 14.3M | In this town, parents send their kids outside every single night. |

10 of 10 open with the literal words "In this town". That is not a hashtag or a caption style: it is the first spoken line of the episode. The phrase is the format.

Six of the ten also carry a "Hush, hush, hush" motif immediately after the hook line, either as a spoken line or as a sound effect.

### The two shapes, and how they map to the 45

**Shape A, the exclusion: "everybody / everyone ... except me."** This is the 8 in the rule-plus-exception row, 18% of the sample. Three of the ten transcribed lines carry the literal "except me" inside the first sentence (#1, #3, #7); a fourth (#4) belongs to the same family with the exception held back, the everyone-rule first and the narrator's exception in the second sentence ("my name is Eli"). Read against the exact lines it is three literal plus one moved.

The promise: everybody is doing the thing, I am the only one who is not. The whole episode is the answer to "why me".

**Shape B, the premise and the rule: "in this town [premise], and here is the rule or the twist."** This is the 34, 76% of the sample, and it is the default. The first sentence states an absurd town law and either hangs a "here's the catch" on it (#8, one of the 2 twist statements) or leaves the rule to do the work (#5, #6, #9, #10). The 5 "see that guy?" cutaways live here too: the rule is stated, then the camera points at the person it produces.

The promise: a rule that cannot exist, and a story that has to obey it.

The 3 meta episodes are outside both shapes. They are worth knowing as a category and not as a model: an account that has already built the format can make an episode about the format, and a new story cannot.

### The structure under both shapes

Measured on the four videos with full transcripts, and the same in all four:

1. A general rule about everybody.
2. Three specific cases, in order, each one a different person or thing.
3. An exception, or a turn that breaks the rule.
4. A close that repeats the opening sentence.

There is no plot in the usual sense. It is a list that escalates and then breaks. The last line lands on the same words as the first, which is what makes the loop feel closed.

Two consequences for writing:

- The three specifics are not decoration. They are the escalation. Give them different places: the street, the store, the field, the house.
- The turn has to flip the hook, not just resolve it. If the hook says "everybody runs at six, except me", the turn is not "and then I ran". It is the rule itself changing.

### What the hook promises and what the video delivers

From the four transcribed videos:

| The promise in the first 2 s | What the video delivers |
| --- | --- |
| Everyone is at the party and I am outside it | An escalating list (pool parties, pizza parties, birthday) and a return to the narrator, with three "Hush" hits as rhythm between the sentences |
| Everyone repeats one word, where did it come from | A story inside the story: the narrator says their video is the one that spread (12M views, 2M likes, 40k comments), then four people steal the idea (Kevin, Linda, the mayor, the grandmother), then a turn: a new sound is released and Kevin steals it the next day. The ending opens the next episode |
| Everyone does the thing and I don't | Three consecutive cases (the baker, the teacher, the priest), then the dogs, then the whole street. Escalation with no resolution |
| Everyone in town is called Adrian | A run of examples (mother, father, the school, the dog) and then the exception: my name is Eli, and I have been marked absent every day for three years |

### Rules for writing the hook

The craft rules below are craft, not findings. The frame-element inventory in `research.md` found no element that separates winners from low-view videos, so nothing here is a measured winner trait. Keep them because they serve the format, and do not claim the study proved them.

- Exactly six words inside the first 1.9 s, opening on "In this town".
- The second half of the sentence carries the town's rule, and in about one hook in five the narrator's exception rides along with it. Write the rule first; add the exception only if the story needs a narrator inside it.
- Say the whole premise out loud in one breath. If it needs a comma to survive, cut a word.
- The hook must be readable on screen at 1.5 s: the hero big, sharp, medium distance, head 10-15% of the frame height. Never open on an empty place, a dark frame, a tiny figure, an object, or two close-ups in a row.
- If a sound motif is used after the hook (the "Hush" pattern), it is one word, stretched, and it holds for about 1.5 s. That is the beat where the story starts.

### What the corpus cannot tell us

- **The winners' corpus has no losers in it.** 50 videos from accounts that worked. So "zero of 45" says no winning video opened with a question, a countdown or a direct call to action. The low-view group answers part of that: it shows the types that do appear when a video does not work, and it is why in-scene dialogue and the list or countdown are named above. It does not turn "zero of 45" into a rule, because a low-view video is not a controlled failure: the group was assembled after the outcome and is 19 videos deep.
- **The "In this town" gap is confounded by how the low-view group was collected** (by description text, not by listening to the audio), so the 45-against-0 line is a description of two sets, not an experiment.
- **Three hook types have no examples.** With zero occurrences there is nothing to imitate, no length, no phrasing, no timing. That is a reason not to invent one, not a reason to guess at how it would go.
- **Four videos contributed nothing to the split**, for the reasons at the top. Their hooks are unknown, not empty.

---

## Reference: the 26-shot beat sheet

`references/beat-sheet.md`

## The beat sheet: 26 beats, and the length they add up to

The kit ships one worked example, with its caption times computed by `scripts/captions_ass.py` rather than typed by hand. `assets/beat-sheet-65s.json` is the machine-readable version and the input to the caption generator. Its total is 65.0 s because of what these 26 beats happen to say. That is the example's arithmetic, not a target.

### How the length falls out

There is no fixed length. The length is what the beats need, and you can work it out before you render:

1. **Count the words.** Each word takes 0.30 s (the measured caption cadence, `captions.md`), plus 0.15 s on the last word of a sentence.
2. **Add the silent beats.** The sound motif after the hook and the pauses between cases are part of the length. In the example the sentence-end holds and the silent beats come to about 7 s on top of the words.
3. **Bound each shot.** No shot under 0.7 s and none over 4.0 s except the last one (measured floors and ceilings, `formula.md`). If a line does not fit its slot, trim a word or split the beat; do not push a shot under 0.7 s.
4. **Check the total against the one rule: 60 s.** Under that, the episode is outside the only duration fact with evidence behind it (the 4.6x step across 60 s, `formula.md`). Over it, anything the story needs is fine.

The example: 191 words, 104 caption groups, the last word ending at 64.30 s, total 65.0 s. A story with 240 words at the same pacing lands near 78 s, and that is just as much inside the format.

### Shape of the example

- 26 shots in 65.0 s: 25 cuts, 23.1 cuts per minute, median shot 2.4 s, longest 2.7 s. The measured winners sit at a 2.5 s median and 22.2 cuts per minute, so this example falls inside that description. A description, not a target.
- 15 daylight shots (1-9 and 21-26) and 11 dusk shots (10-20). If you want to stay in daylight, keep 10-20 as late daylight with a high sun.
- The hook finishes at 1.90 s and the first cut lands at 2.50 s. Both measured: six words inside 1.9 s, and 44% of the sample cuts inside its first 2 s.
- Three recurring places carry the episode: the main street, his house, the brick store, plus the sports field for the crowd shots. Big stories revisit the same place from a new angle instead of opening a new place at every cut.
- 191 spoken words, 104 caption groups, 0.30 s per word.

### The sheet

| # | in | out | place | camera and what happens | caption words (start) |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0 | 2.5 | Main street | wide, ground level, low angle; the whole town runs past him while he stands still | Everybody runs 0.00 · at six. 0.63 · Except me. 1.27 |
| 2 | 2.5 | 4.9 | Main street | close-up on his legs, ground level; he tries to move his leg, it does not move | I tried 2.50 · to run. 3.03 · My legs 3.70 · said no. 4.23 |
| 3 | 4.9 | 7.3 | His house | medium, sitting on the chain-link fence, house behind; he watches the town from on top of the fence | So every 4.90 · evening I 5.46 · sit on 6.03 · the fence. 6.59 |
| 4 | 7.3 | 9.7 | His house | wide, low, gate in the foreground; the whole town runs past his gate | The whole 7.30 · town runs 7.90 · past my 8.50 · gate. 9.10 |
| 5 | 9.7 | 12.1 | His house | medium, mother and dog running past, she does not look; his mother runs by with the dog and does not look at him | Mom runs 9.70 · by with 10.27 · our dog, 10.83 · not looking. 11.39 |
| 6 | 12.1 | 14.5 | Brick store | medium, lamp post in the foreground; the baker shuts the shop in the middle of a sale | The baker 12.10 · slams his 12.70 · shop shut 13.30 · mid-sale. 13.90 |
| 7 | 14.5 | 16.9 | Sports field | wide, the scoreboard drops to zero; the field empties in a second | The scoreboard 14.50 · hits zero. 15.10 · The field 15.85 · empties. 16.45 |
| 8 | 16.9 | 19.3 | Sports field | wide, low, grass level; one kid stays standing on the grass | Every night 16.90 · one kid 17.46 · stays on 18.03 · the grass. 18.59 |
| 9 | 19.3 | 21.7 | Sports field | medium close, through the chain-link fence; the kid looks at him and waves | He can't 19.30 · run either. 19.90 · He just 20.65 · waves. 21.25 |
| 10 | 21.7 | 24.1 | Main street | wide, empty street, low sun; 6:01 and there is nobody in the street | At six-oh-one 21.70 · the street 22.30 · goes quiet. 22.90 |
| 11 | 24.1 | 26.5 | Main street | wide, something appears at the end of the street, long shadow; a shape walks down the middle of the road | Then something 24.10 · walks down 24.70 · the main 25.30 · road. 25.90 |
| 12 | 26.5 | 28.9 | Main street | close-up, no face; tall, slow, no face at all | Tall. 26.50 · Slow. 26.88 · It has 27.26 · no face 27.76 · at all. 28.27 |
| 13 | 28.9 | 31.6 | Brick store | medium, it walks along the closed doors and stops at each; it stops at every locked door | It stops 28.90 · at every 29.50 · door that 30.10 · is locked. 30.70 |
| 14 | 31.6 | 34.0 | Main street | medium, behind someone running; it follows only the people who run | It only 31.60 · follows the 32.20 · people who 32.80 · run. 33.40 |
| 15 | 34.0 | 36.7 | His house | wide, low, the gate opens; the hero opens the gate and walks out | So I 34.00 · opened my 34.60 · gate and 35.20 · walked out. 35.80 |
| 16 | 36.7 | 39.1 | Main street | close-up, it turns toward him; it stops and looks right at him | It stopped. 36.70 · It looked 37.45 · right at 38.05 · me. 38.65 |
| 17 | 39.1 | 41.5 | Main street | medium, walking behind him, slow drift; it turns and follows him home | Then it 39.10 · turned and 39.70 · followed me 40.30 · home. 40.90 |
| 18 | 41.5 | 44.2 | His house | medium, both on the porch, warm light; it sits down next to him | I sat 41.50 · on the 42.10 · porch. 42.70 · It sat 43.15 · too. 43.75 |
| 19 | 44.2 | 46.6 | His house | medium close, mother standing at the gate; she sees it and freezes | Mom came 44.20 · back at 44.80 · seven. 45.40 · She froze. 45.85 |
| 20 | 46.6 | 49.3 | His house | close-up, the dog licks its hand; the dog licks its hand and it does not move | The dog 46.60 · licked its 47.20 · hand. 47.80 · It didn't 48.25 · move. 48.85 |
| 21 | 49.3 | 52.0 | Main street | overhead at 75 degrees, the street full of people standing; the whole town stands still and waits | Next evening 49.30 · nobody in 49.90 · town ran 50.50 · at six. 51.10 |
| 22 | 52.0 | 54.7 | Brick store | medium, the crowd standing in the middle of the street; they stand in the street and wait | They stood 52.00 · on the 52.60 · street and 53.20 · just waited. 53.80 |
| 23 | 54.7 | 57.1 | Main street | wide, the two of them walking out together at 6:01; it walks out with him | At six-oh-one 54.70 · it walked 55.30 · out with 55.90 · me. 56.50 |
| 24 | 57.1 | 59.8 | Sports field | overhead, everyone running at seven; the rule has changed, the town runs at seven | Now the 57.10 · town runs 57.70 · at seven. 58.30 · With it. 59.05 |
| 25 | 59.8 | 62.5 | Main street | medium, he walks alone while people pass him; he is the only one still walking | And I'm 59.80 · the only 60.40 · one who 61.00 · still walks. 61.60 |
| 26 | 62.5 | 65.0 | Main street | close-up on his face, neutral to smiling (state swap); his face swaps from neutral to smiling | Except me. 62.50 · Still except 63.25 · me. 63.85 |

### What the beats are doing

- **1-2, the hook and the rule.** Establish the town running and the narrator stuck. The first cut at 2.5 s goes from a wide of the street to a close-up of his legs, which is the smallest possible move and still a hard cut.
- **3-9, the escalation.** Four specific cases in four places: the fence, the gate, the mother with the dog, the baker. The field turns the list into a countdown (scoreboard to zero) and then plants the detail that pays off: one kid who also cannot run.
- **10-14, the turn.** The street empties, something walks in, and the rule of the thing is stated in one line: it only follows the people who run.
- **15-20, the choice.** He opens the gate and walks out, which is the only action he takes in the episode. The thing follows him home, sits with him, and the mother freezes. The dog licks its hand.
- **21-26, the flip and the close.** The town stops running, then runs at seven with the thing. He is the only one still walking, and the last line repeats the first: "Except me."

### How to use it

1. Start from `assets/beat-sheet-65s.json`, or write the beat list the story needs.
2. Write the `text` of each beat first. Then set each shot's `start` and `end` from its words: 0.30 s each, plus the silent beat where one belongs, inside the 0.7-4.0 s bounds. The words set the time, not the other way round.
3. Run `python3 scripts/captions_ass.py --plan my-episode.json --ass out/captions.ass --timings out/word-timings.json`. It prints the total length and warns when it is under 60 s.
4. Read the NOTE lines. Each one is a shot whose words do not fit its slot; trim a word or give the shot 0.3 s.
5. Render to the durations in your plan, then run `scripts/check_episode.py` on the finished file. It measures whatever length came out; it does not expect 65 s.

### Where the transitions land

Every cut in this example is a hard cut, which is what nine cuts in ten are in the measured videos. The other four moves each earn a specific place, with the frame counts in `formula.md` ("Cuts and transitions"). By beat:

- **1-2, hook to rule:** hard cut only. The first cut is the smallest move that still counts: a wide of the street to a close-up of the legs.
- **3-9, escalation:** hard cuts. One whip if the next place is far (fence to store), one insert on the detail that pays off (the kid on the grass).
- **10-14, turn:** hard cuts, plus a punch-in on the line that states the rule ("It only follows the people who run").
- **15-20, choice:** hard cuts. A reaction cut on the mother's freeze is the one place an insert is the point.
- **21-26, flip and close:** hard cuts, then one fade on the last beat if the episode should close rather than stop.

### One honest caveat

Five of the 26 shots in this template carry one word more than a 0.30 s grid allows inside their slot: shots 2, 3, 5, 8 and 12, by 0.15 to 0.45 s. The generator squeezes those blocks to end exactly on the cut, which puts them at 0.25-0.28 s per word, still inside the measured 3-4 words per second band. The template's own table had the same overrun: its caption times run a few tenths past the cut on those shots. Trim a word if you want a clean 0.30 s everywhere.

---

## Reference: audio

`references/audio.md`

## Audio: word times, the mix, and the silence

Two things matter here and they are different. **Word timings** are mechanical: get them exactly right and every cut, caption and prop lands on a word. **The mix** is taste plus one hard rule, loudness.

Our measurements are the authority for pacing and silence (`formula.md`, section "Speech"). The timing pipeline comes from `github.com/laSenu/roblox-in-this-town` (`references/pipeline.md` section 7); the mix defaults are shared by both repos.

### 1. The voice is the clock

Order, always: script, then voice, then word times, then the plan. Every event in the plan is anchored to a spoken word (`"vanishes#1"` is the first time that word is spoken, plus an optional offset) and resolved to seconds. Then `frame(t)` is posed at time t. Never anchor to a second you guessed, and never let the video length drive the voice: the audio sets the length.

A consequence worth saying out loud: if the voice comes out at 3.1 words per second instead of 3.3, the episode gets longer and the shot count has to give. Report the measured rate rather than silently stretching the edit.

### 2. Getting word timings from real audio

**Voices.** Free and local: Kokoro (`kokoro-onnx`), or a Microsoft voice through `edge-tts`, which is what `town-story-engine` defaults to. If the user records their own voice, their recording wins, always.

**Transcription with word timings.** `faster-whisper` with `word_timestamps=True`, small model, int8, on CPU. Decode the audio to samples with ffmpeg first and pass the samples in: faster-whisper's own decoder breaks against some PyAV versions. A 60-75 s clip takes a few seconds on CPU.

**If the user recorded their own voice**, transcribe it and then align the recognised words to the script with a sequence matcher. Keep the recognised timing, keep the script's spelling, and spread unmatched words across their section. A match under about 90% means the speaker changed words: edit the script to what was actually said, then align again.

**The output shape**, and nothing else:

```json
[{"w": "everybody", "s": 0.00, "e": 0.31}, {"w": "runs", "s": 0.31, "e": 0.60}]
```

Report two numbers from it every time: **words per second**, and **the longest pause**. Those two decide whether the edit fits `formula.md` before anything is rendered.

**Assert the caption contract in code** before rendering: every spoken word appears exactly once, in order, and each caption event sits inside its shot. A drift of 0.2 s between `words.json` and the voice file is invisible until you watch the finished video, so make assembly refuse a mismatched pair.

### 3. What our measurements say about the speech

- **3.3 to 3.6 words per second.** The top ten range 2.67-4.49, median 3.38. The slowest two are the story-tellers, the fastest is a fast gag.
- **Speech is nearly continuous.** Only 6-16% of word boundaries have a silence longer than 0.25 s, and the median pause is 0.32-0.44 s.
- **Pauses do not sit on cuts.** The median distance from a pause to the nearest cut is 0.58-0.68 s: the edit cuts mid-speech. This is why the voice cannot be cut to fit the pictures; the pictures are cut to fit the voice.
- **The caption rate equals the speech rate**, which is the proof that the caption is the narration and not a summary.

### 4. The mix

One hard rule, and both repos agree on it: normalise the voice.

```bash
ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k out.mp4
```

-15 LUFS integrated, -1.5 dBTP true peak, 48 kHz. `qa.md` fails anything outside -14 to -16 LUFS.

**Music.** Instrumental only, never with singing over a narration, and never a track the user does not have the right to put in the file. Ask; many creators add music in the app afterwards, and delivering the voice alone is a legitimate answer. If the user has no track, a soft instrumental bed is the default in `town-story-engine`.

**Foley.** Our measurement is that volume changes sharply at cuts (the ratio after/before runs 0.10 to 3.11, median 0.77 and 0.65) and that 9-10% of the time is near silent. Each shot carries its own sound element. So: **one sound element per cut, landing on the cut, not on a word beat.** Do not stack hits on the caption rhythm; it is already 3.3 words per second and there is nothing left to hit.

**Ducking.** Neither repo publishes a number for this, so treat what follows as our working values, not a measurement. Because only 6-16% of word boundaries give you a real gap, a static bed at speech level will mask consonants. Duck the bed by 8-12 dB whenever the voice is present, with a sidechain keyed to the voice (about 80 ms attack, 250-400 ms release), and let it come back up only in the deliberate silences below. Check the result by listening: the voice must stay intelligible at phone volume, which is the only test that counts.

### 5. Silence and pacing

Silence in this format is structural, not leftover. Our measurements found two kinds:

- **The beat after the hook.** In the top video the longest pause in the whole episode (1.08 s) sits right after the hook line, exactly where the "Hush" sound lands. Six of the top ten use that motif. Build it: hook, then about 1.5 s of sound effect, then the story starts.
- **The music stretch.** The 62.5M video has one 8.86 s stretch with no narration at all, left for music. It is the only long gap in the file.

Everything else is continuous. A pause over about 0.8 s anywhere else reads as a stall, and the measured videos do not have one.

### 6. What is not covered

- The audio pass measured the voice, not the music or the effects: the loudness envelope cannot separate narration, music and sound effects. So there is no measured rule for music level, only the loudness rule and the ducking procedure above.
- Neither repo gives a foley library recipe beyond licensing: `town-story-engine` ships sound effects from Kenney (CC0) and BigSoundBank (free, do not resell the raw files) and keeps the licences in `assets/sfx/LICENSES.md`. Check a licence before shipping anything.

### 7. Imported numbers we do not adopt

- `town-story-engine` targets about **4.3 words per second**, which is roughly 30% faster than anything measured in the corpus (3.28-3.61 in the transcribed videos, median 3.38). We keep 3.3-3.6. Their number would compress a 65 s episode to about 50 s of speech.
- It asks for "no pauses over 0.8 s". That is compatible with our data and worth keeping as a floor; our structural exceptions are the hook beat and the music stretch in section 5.
- Its first-video guidance is 45-60 s. Ours is a 60 s floor and no ceiling: the four-beat structure in `hooks.md` needs room, and 60 s is the only duration line the data supports.

---

## Reference: captions

`references/captions.md`

## Captions

The captions are the narration, not a summary of it. The measured speech rate (3.3 to 3.6 words per second) and the measured caption rate (3 to 4 words per second) are the same number, so the caption carries every spoken word, word for word.

### The spec

| Rule | Value | Why |
| --- | --- | --- |
| Words on screen | 1 or 2 | measured; three words never appear |
| Time per word | 0.30 s | 3.33 words/s, inside the measured 3-4 words/s band |
| Last word of a sentence | held 0.15 s longer | matches the measured word gaps at sentence ends |
| Colour | white, bold | measured |
| Outline | black, 9 px at 1080 wide | 7-10 px is the range that survives on a phone |
| Position | bottom third, centred | measured; the frame centre is the reference, not the safe area |
| Vertical margin | 340 px from the bottom at 1080x1920 | leaves the text at about y=1580, inside the bottom third and clear of the app buttons |
| Alignment | bottom centre | measured |
| Cuts | on word boundaries | measured: the last word completes, then the cut, then a new line |

Every spoken word appears exactly once, in order. A group never crosses a sentence end, so the last word of a sentence always closes its own group.

### The ASS style line

```text
Style: Cap,Arial Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,9,0,2,80,80,340,1
```

| Field | Value | Meaning |
| --- | --- | --- |
| Fontname | Arial Black | ships on Windows. Where it is missing, libass takes the nearest font: use `--font "Noto Sans"` or `--font Impact` |
| Fontsize | 88 | at 1920 height; raise to 96 if it reads small on a phone |
| PrimaryColour | &H00FFFFFF | white fill |
| SecondaryColour | &H00FFFFFF | white (unused without karaoke) |
| OutlineColour | &H00000000 | black outline |
| BackColour | &H80000000 | half-transparent black (shadow only) |
| Bold | -1 | on |
| BorderStyle | 1 | outline and shadow |
| Outline | 9 | outline thickness in pixels |
| Shadow | 0 | none: a drop shadow muddies a daylight frame |
| Alignment | 2 | bottom centre |
| MarginL / MarginR | 80 / 80 | keeps two long words off the edges |
| MarginV | 340 | bottom margin, in script pixels |
| Encoding | 1 | default |

The script also writes `PlayResX: 1080` and `PlayResY: 1920`, which is what makes MarginV 340 land in the bottom third of a vertical frame.

For Arabic captions: swap Arial Black for Arial or Tahoma. libass shapes and reverses the Arabic itself, so the timing stays exactly the same and only the text changes.

### Generate the file

```bash
python3 scripts/captions_ass.py --plan assets/beat-sheet-65s.json \
    --ass out/captions.ass --timings out/word-timings.json
```

It prints what it did:

```text
words 191   groups 104   first 0.00s   last 64.30s
grid 0.30s per word = 3.33 words/s   (measured band 3.0-4.0 words/s)
on screen 2.97 words/s counting the gaps between shots
hook: first six words end at 1.90s (target <= 1.90s)
NOTE: shot 12: 8 words in 2.4s overran by 0.45s -> squeezed to 0.253s per word
```

What the numbers mean:

- **grid** is the cadence inside a caption block. This is the number that must sit at 0.30 s.
- **on screen** is the average including the silent beats between shots. It is always lower than the grid. Do not chase it up: the silent beat after the hook is a measured feature, not a defect.
- **length** is the last word's end, and it is whatever the beats need. There is no target: the only duration rule is the 60 s floor, and the script warns under it.
- **hook** is where the sixth word ends. It must be at or under 1.90 s.
- **NOTE** lines are shots whose words do not fit their slot at 0.30 s per word. By default the block is squeezed to end exactly on the cut, so no two captions overlap and every cut still lands on a word boundary. The real fix is the writing: trim a word, or give the shot 0.3 s more.

### The two anchors

- `--anchor shot` (default) starts each shot's caption block at that shot's in-point, so the caption clock restarts at every cut. This is how the worked example in `assets/beat-sheet-65s.json` was built, and it is what keeps the cuts on word boundaries.
- `--anchor flow` runs one continuous clock across the episode. Use it when a voice track already exists and sets the length; add `--fit-to 64.2` to land the last word on the end of the audio.

The measured pipeline runs the other way round: the voice is recorded first and the edit is cut on the caption track. When you have the audio, generate in `flow` mode and place the cuts on the word boundaries the generator reports.

### First lines of a generated file

```text
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,9,0,2,80,80,340,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:00.60,Cap,,0,0,0,,Everybody runs
Dialogue: 0,0:00:00.60,0:00:01.35,Cap,,0,0,0,,at six.
Dialogue: 0,0:00:01.35,0:00:02.10,Cap,,0,0,0,,Except me.
```

### Burn it

```bash
ffmpeg -i concat.mp4 -vf "ass=captions.ass" -c:v libx264 -crf 18 \
    -c:a aac -b:a 192k -shortest out/episode.mp4
```

`ass=` uses libass, which reads the style above. `subtitles=` works too and is the same filter under another name. If the font is missing the burn still succeeds and silently substitutes, so look at one frame before you render 26 shots.

---

## Reference: cast and places

`references/cast-and-places.md`

## Cast and places: building the 1-3 characters and the town in Blender

Our measured cast and place rules are the authority here (`formula.md`). What this file adds is how to build them in Blender: the 33-character cast that ships with this edition (baked from real Roblox geometry), the path from a recipe to a rigged character, and the place and light vocabulary. The character rules and the face spec come from `github.com/laSenu/roblox-in-this-town` (`references/characters_and_faces.md`, `references/world_and_light.md`); the cast, the build path, the set builders and the looks come from `github.com/CocajolaOffical/town-story-engine` (MIT, see `vendor/NOTICE.md`).

### 1. What the cast has to be

- **1 to 3 recurring characters per story.** Not more. The sample's accounts carry one hero plus one or two partners, and side characters return rather than new faces appearing.
- **One signature clothing item each.** A blue police cap with a gold star, a white tank top, a red headband, a school uniform. That single item is what makes the character findable in a wide shot, from the back, on a phone.
- **Faces are discrete state swaps**, never rigging: two black dot eyes and a line mouth, switching between neutral, sad and smiling. The measured videos swap a prepared state; nothing moves in between.
- **Crowds of 10+ only in street and field shots.** Interiors hold two or three people.
- **The same character keeps the same clothes and colours** across every shot and every video on that account. Between accounts the characters differ completely while the vocabulary stays the same.
- Body: blocky, head large against the body (about 1:2.5), cylindrical or cubic limbs, no visible joints, hands often undefined.

### 2. The cast: 33 characters, already rigged

`assets/avatars_classic/<name>/` holds one character each: `avatar.json` (the geometry of the six R6 parts plus the accessories, in Roblox stud space, with the joint pivots), `body.png` (the 2048x1024 clothing atlas), `face.png` (the neutral face) and one `acc_<id>.png` per accessory. `assets/recipes/<name>.json` is the recipe each was built from: skin hex, height, face, and the catalogue ids for shirt, pants and accessories. `assets/cast_lineup.jpg` is all 33 on one sheet.

**Import one into a scene:**

```python
import sys; sys.path.insert(0, "vendor/blender")
import rbx_import
rig = rbx_import.import_avatar("assets/avatars_classic/red")
rig["joints"]["Left Arm"].rotation_euler.z = -0.4     # R6 parts are rigid: rotate the joint empty, exactly like the engine
```

`import_avatar` returns `root` (an empty at the feet, torso 3 studs above it), `joints` (one empty per part: `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`), `parts` (the meshes), `height` and `collection`. One stud is one Blender unit and the character faces +Y. Rigid parts, no skinning, no IK: that is what R6 is, and it is why pose code stays short.

**The 33, and what each one is.** Height is the R6 scale (1.0 a kid, 1.1-1.25 a grown-up, 0.85 a small child); skin is the hex all six body parts take; the ids are the real catalogue items the recipe was built from, kept for a rebuild.

| character | shirt | pants | accessories | skin | height |
| --- | --- | --- | --- | --- | --- |
| `ben` | 6456894334 | 6460587931 | 119537025570923 | `#E0AC86` | 1.0 |
| `dad` | 5163409072 | 7718540287 | 63690008 | `#F5CDB0` | 1.2 |
| `dad_rain` | 14919932951 | 200181263 | 10934249985 | `#F5CDB0` | 1.2 |
| `dex` | 5861582728 | 3890514537 | 71242032892085 | `#E0AC86` | 1.0 |
| `doctor` | 157847584 | 10270598376 | 11111488248 | `#C68A5E` | 1.2 |
| `doctor_suit` | 78137308455871 | 1705678739 | 1081366 | `#C68A5E` | 1.2 |
| `fogg` | 109463444481140 | 105787465238285 | 120285082486114, 129917196677493 | `#F5CDB0` | 1.2 |
| `gary` | 6279185229 | 5346881935 | 74671705389941, 17844708555 | `#F2C6A8` | 1.15 |
| `grandma` | 7420745613 | 17629378418 | 101712749746998, 114139072462798 | `#F2C6A8` | 1.1 |
| `holly` | 109940303119243 | 13923623581 | 5919566275, 16768366082 | `#EDBE98` | 0.85 |
| `ivy` | 10837896774 | 4158128641 | 12596049503 | `#F5CDB0` | 1.0 |
| `jax` | 18454240818 | 6432414011 | 14603381296 | `#F5CDB0` | 1.0 |
| `kai` | 2072082108 | 4158128641 | 78195816190825 | `#8D5A3B` | 1.0 |
| `lily` | 8128877497 | 6114277502 | 76933646020995 | `#F5CDB0` | 1.0 |
| `lunchlady` | 102680784263533 | 5916135431 | 96968594526885 | `#EDBE98` | 1.15 |
| `mayor` | 12445683782 | 11413256770 | 90827338006970 | `#F5CDB0` | 1.2 |
| `mia` | 5048723987 | 6148824386 | 6794704014 | `#C68A5E` | 1.0 |
| `milo` | 9388073549 | 5503593929 | 15069727041 | `#8D5A3B` | 1.0 |
| `mom` | 7602647632 | 6432414011 | 14770789212 | `#F5CDB0` | 1.16 |
| `mrsclaus` | 78465131082528 | 17889158879 | 91787485086383, 84479358119746 | `#F2C6A8` | 1.15 |
| `nora` | 11730984257 | 9328549614 | 10154313766 | `#EDBE98` | 1.0 |
| `pip` | 82452837507677 | 232999862 | 89711929575333 | `#F5CDB0` | 0.85 |
| `pizza_guy` | 4094289630 | 12701289276 | 95848089772705, 18612807700 | `#E0AC69` | 1.2 |
| `principal` | 11871465972 | 5330985959 | 15280099803, 86095903432829 | `#A9714B` | 1.25 |
| `red` | 18276582793 | 4158128641 | 6413944746, 10376960504 | `#F5CDB0` | 1.0 |
| `remy` | 111535754004816 | 7718540287 | 139952763739095 | `#C68A5E` | 1.0 |
| `rosa` | 6384205519 | 3890514537 | 112754742554681 | `#C68A5E` | 1.16 |
| `santa` | 11468133809 | 116184411151787 | 115390884320053, 9343077757 | `#F2C6A8` | 1.2 |
| `skye` | 119730475199863 | 8248059522 | 5645317235, 13395037201 | `#EDBE98` | 1.0 |
| `teacher` | 126462784559736 | 6432414011 | 14921100234, 82104552249669 | `#E0AC86` | 1.2 |
| `tess` | 15229554015 | 14206300236 | 74692916709346, 114139072462798 | `#F5CDB0` | 1.0 |
| `theo` | 5526663942 | 9343030936 | 106533599599015, 106851539565182 | `#8D5A3B` | 1.0 |
| `zoe` | 5758521776 | 7183105222 | 82563746282309 | `#F5CDB0` | 1.0 |

Rows share pieces on purpose (four characters wear pants `4158128641`), which is part of why the cast reads as one town. The ids were checked live against `thumbnails.roblox.com` on 2026-12-09 and still resolve as Shirt, Pants and HairAccessory; re-check an id before you rely on it for a rebuild.

**Rebuilding or changing a character.** The geometry is baked, so editing a recipe only takes effect after a rebuild, and a rebuild needs Roblox's own body meshes on disk:

1. Edit `assets/recipes/<name>.json` (skin hex, height, `shirt`/`pants`/`accessories` ids, or `face`). New catalogue items need a free Roblox Open Cloud API key with `legacy-asset:manage` in `vendor/keys.env`.
2. `cd vendor && python build_avatar.py ../assets/recipes/<name>.json` writes `assets/avatars/<name>/`. Move it to `assets/avatars_classic/<name>/`. This step reads `%LOCALAPPDATA%\Roblox\Versions\*\content\avatar\{meshes,heads,compositing}` (`rbx/composite.py`), so it needs a Roblox install on Windows. Without one you cannot make a new body, only restyle a face.
3. Import with `rbx_import.import_avatar` as above.

Two things the recipe cannot do: layered clothing and "3.0" hair, which R6 drops silently. Count the accessories after an import (`len(rig["data"]["accessories"])` against the meshes in the collection) and replace what went missing with a rigid item or a classic shirt. The repo's own build prints `! accessory <id>: unsupported attachment ... skipped` when it drops one.

**Painted outfits, not included.** The upstream project's other look (35 recipes) paints clothes straight onto the atlas in code instead of buying them. Its recipes are not in this edition because baking them also needs the Roblox install, and the look reads flatter than catalogue clothing. If you want it, it is `rbx/outfit.py` upstream: `sweater, hoodie, tee, stripes, jacket, shirt_tie, suit, dress, santa` over `jeans, slacks, shorts, skirt`.

**Only hair, face and colours tell gender on R6.** Short hair or a cap reads male; long hair or a ponytail plus the female face variant (small lashes, finer brows) reads female. Check it on a cast sheet before committing: a test hero with soft features and no cap was read as a woman. The imported `tools/thumb.py` is how you make one in Blender: it renders posed R6 stills on a transparent background, settled for 1.2 s, at whatever resolution you ask (`--res 4000 --samples 256`), and `lineup` renders the whole cast in one go.

**Colour discipline.** Every main character owns one strong saturated colour, different from the other mains and from the place's colour world, so each is found at a glance. Side characters and the people of a place wear calmer tones. Vary skin tones. No neon, no mixed patterns, no shirts with text: all three read as shrill or unreadable on a phone. Judge the colours on the cast sheet in the place's real light, because a colour that pops by day can turn muddy at night.

### 3. The face set

Roblox moved its classic faces to 3D heads in March 2026 and the classic face ids are no longer reliable, so draw your own set. Python plus Pillow is enough.

- 1024 x 1024 PNG, transparent, features inside the middle ~70% (that is roughly what the head shows). Eyes at 40-45% height, mouth at 62-68%.
- Simple and readable wins: solid dot or oval eyes with a tiny highlight, strong brows, simple mouth lines. The expression comes from the brows and the mouth, because a blocky head has nothing else.
- About 25-30 expressions: neutral, three talk shapes (only the mouth changes, for lip sync), blink, smile, grin, laugh, happy, smug, side-eye, bored, worried, sad, cry, angry, furious, shocked, scared, surprised, suspicious, determined, nervous, sleepy, evil, confused, embarrassed, love, dead. A male and a female variant.
- Draw thick strokes as filled polygons, not wide lines: wide lines come out jagged. Check every face at phone size (about 96 px) before using it.
- Make expressions bigger than life: tiny pupils for shock, huge eyes for love, a sweat drop, blush, a tear streak, sharp brows for a villain, heavy lids for tired.
- Give each main character one face of its own that carries its attitude (a smug half smile, a permanent bored stare), not only the shared set.
- Draw your own version of a kind of expression. Never a known meme image and never another creator's face.

**The 12-expression map in `town-story-engine` is not a set to take:** its `tools/classic_faces.py` builds it by downloading Roblox's own catalogue face images (neutral is asset `144075659`). That is Roblox's art and our rule is to draw our own, so the expressions above are the spec instead.

**In Blender the face is a material, not a decal part.** `rbx_import.head_material` mixes the skin colour with the face PNG through its alpha channel, which is how the engine draws a face. An expression swap is therefore: load the next PNG into the same image datablock between frames, or hold one image per expression and keyframe the mix factor. Hold the PNG at `extension = "CLIP"` so nothing bleeds past the face rectangle. Bake one face per shot where you can: an image swap inside a frame range is invisible at 24 fps, but a half-swapped frame is not.

**Face dosing.** A calm talking face most of the time, with blinks, and mouth shapes switching every ~0.12 s on spoken lines. Shock at most about twice per video. Big expressions only at turning points. Characters near an event react 6-8 frames after it, head first, then body.

### 4. The places

**2 to 5 places, revisited from new angles.** Big stories return to the same place rather than opening a new one at every cut. Our measured vocabulary, in the order worth building:

1. **Main road**: grey asphalt, double lane markings in white and yellow, sidewalks, a lamp post. The camera moves through it at ground level.
2. **Detached house**: short lawn, fence, gate, two-storey house. This is the hero's place.
3. **Brick store**: glass front, a sign, a door that closes. Built for the sale that gets cut in half.
4. **Chain-link fence**: walks through the foreground as depth. The strongest single signal that a shot is framed rather than an overview.
5. **Sports field with a scoreboard**: grass, lines, a board that reads a number. Built for the countdown.
6. **Forest and waterfall**: water, trees, broken light. For quiet or for a disappearance.
7. **Interiors**: kitchen with a microwave, bedroom, living room. Not needed in every episode, and not a winner trait: an interior appears in 4 of 10 winners against 12 of 19 low-view videos, so build one when the story needs the room, not because it looks like the format.

**Build places as code, in Blender.** The imported engine already does this and it is the pattern to copy: one builder function per set in `render/sets.py` (baseplate, driveway) and `render/sets_school.py` (hall, cafeteria, bedroom), plus saved sets in `render/setlib/` (dining room, doctor's office, map room, the maze sets, north pole, playground), all registered in `core/setinfo.py`. Each set declares what staging needs and nothing else:

- `stage` the clear acting rectangle around the origin, `lanes` where extras may walk, `spots` where idle people stand.
- `surface` per region (grass, concrete, tile, wood, carpet) so footsteps and foley match the floor under the foot, not a global guess.
- `ambience` the looping bed and its level, `look` the light preset.

Reuse one builder per place and take new angles inside it. Give every set an inventory of primitives (`box`, `plane`, `tex_mat`, `voxel_pine`) and let the builder place them; that keeps a town consistent and re-runnable, and a fix to one builder fixes every shot of that place.

**Ground height comes from a raycast at the spot**, never one constant per place: roads sit lower than sidewalks, and characters placed with the sidewalk height float over the road. In Blender that is `scene.ray_cast` against the set collection before you place the feet.

**Indoor sets are film sets with one open side.** Cut away any wall between the camera and the action (the imported engine's `cutaway(objs, p, n)` does this per shot), keep a floor apron in front of the open side so wides do not show the void, and put a window in every interior so there is a light source you can justify.

**Before placing cameras, walk the camera path**: trees, lamp posts, awnings, newspaper stands. Hide the pieces near the action (do not delete them) and put them back later, the way a film set hides what the lens would hit.

### 5. Life in the place

Every place has its people, doing what the place is for: customers in a queue and at tables, coworkers behind the counter, kids in the cafeteria, people at the bus stop. Stage them in depth (foreground, middle, background) so the base camera always sees some of them. A shop with nobody in it for 15 seconds reads as a dead set.

Our measured floor is two or more people visible in at least 25% of shots (`formula.md`). The imported production target is 40-60% of the time. Different metrics: ours is the floor, theirs is the aim.

Each of them loops the place's activity (eats, waits and looks around, carries, works); one or two come and go. They never cheer, dance or run into the lens. They react to the event together, head first, about 0.25 s after it and slightly staggered, then calm down during the punchline. Streets get walkers and one or two cars on top of the people who belong there.

Crowds ("a thousand people") are clones of extras you already built, placed in rows or groups, switched between a few states on the beats: face, pose and a prop per state, all as a function of time. In Blender the cost is memory and viewport, not engine limits: instance the mesh with linked duplicates and keep the count per beat at 40 or fewer (the imported pipeline's own cap, for render time), then sell the crowd with a high wide shot. Around a hundred clones render fine in the upstream engine.

Story props are code too: build them in a dressing step per story, and attach hand props to the joint empties every frame after posing, because a joint rotation moves the limb at once.

### 6. Light per mood, one preset per place

| Mood | When | Starting values |
| --- | --- | --- |
| Day (the default) | normal life, comedy | ClockTime 13-15, Brightness ~3.5, sun high enough that streets are lit, ShadowSoftness ~0.3, light haze |
| Golden hour | cosy, nostalgic, happy end | ClockTime ~17.5, warm ambient, sun from the side, more haze, warm tint |
| Blue hour | calm, melancholy, before it happened | ClockTime ~18.8, cool ambient, warm windows and lamps |
| Night | mystery, horror | ClockTime 0-2, low ambient, light only from lamps and windows, plus a soft fill near the camera |
| Cold room | freezer, hospital | interior ambient, a cold lamp, and the same fill |
| Warm interior | home, secrets | interior ambient, practical lamps as the key light |
| Danger | the turn, the climax | red-orange practicals pulsing 1-2 Hz, higher contrast, or a full-frame red tint for 1-3 s |

Our measured rule overrides the menu: daylight is the default (only 9 of 50 videos are dark), and dusk is for the turn only. Break that only if the user asks.

**The engine values are in `LOOKS` (`render/sets.py`), and they are what you copy into a Blender scene.** Each preset is a sun, an ambient, a haze, a grade and a DOF table:

| preset | sun | ambient | haze | grade | background blur (px at 540 wide: 18 / 16 / 10 / 5.5 studs framed) |
| --- | --- | --- | --- | --- | --- |
| `day` | energy 2.75, elev 52, az -38, `#fff1dc`, 2 deg penumbra | `#a7aef0` at 0.62 | `#cfe6f4` from 60 studs, max 0.72 | bloom 0.3 at threshold 0.9, sat 1.1, contrast 0.04 | 0 / - / 3 / 6 |
| `night` | energy 4.5, elev 50, az 35, `#eef0ff`, 2 deg | `#565cb0` at 0.36 | `#0f2029` from 30 studs, max 0.85 | bloom 0.6, sat 1.12, contrast 0.1 | 1.5 / - / 6.5 / 10 |
| `dusk` | energy 3.2, elev 14, az -70, `#ffb070`, 2.5 deg | `#b48ad8` at 0.55 | `#f2a37a` from 50 studs, max 0.7 | bloom 0.45, sat 1.15, contrast 0.06 | 0 / - / 3 / 6 |
| `interior` | energy 1.8, elev 60, az -20, `#fff4ec`, 6 deg | `#f2e4ec` at 0.9 | none | +0.7 EV, sat 0.85, contrast -0.06, bloom 0.4 | - / 0 / 2 / 4 |
| `room` | no sun; `#fff1dc` at elev 40, az -30, 4 deg, `shadow=False` | `#f6ecf0` at 0.6, `lights=1.0` | none | +0.3 EV, sat 1.05, contrast 0.04, bloom 0.4 | - / 0 / 3 / 5.5 |
| `hall` | no sun, `shadow=False` | `#eef0ff` at 0.55, `lights=1.0` | none | sat 1.05, contrast 0.04, bloom 0.35 | - / 0 / 2.5 / 5 |
| `hall_night` | no sun; `#9fb4ff` at elev 40, az 40, 4 deg | `#5a6cc0` at 0.9, `lights=0.4` | none | sat 1.1, contrast 0.08, bloom 0.6 | - / 1.5 / 5 / 8 |
| `aerial` | as `day` | as `day` | none | as `day` | 0 / 0 / 0 (no blur at any size) |

Sets pick a default preset (`SET_LOOK`): baseplate, driveway, park and school_front use `day`; baseplate_night uses `night`; school_hall uses `hall`, school_hall_night `hall_night`, cafeteria `hall`, bedroom `room`. A saved set in `render/setlib/` declares its own.

The ambient is blue-violet by day on purpose: Roblox's own daylight fills shadows with sky colour, and a neutral ambient makes the frame look like a render rather than a game. The night preset's numbers were measured off a reference frame (floor `(88,196,72)` lit, sky `(3,12,22)`, pillars `(92,87,140)`), so its "saturation" is saturated albedo against near-black, not a heavy grade: keep the grade mild.

**Faces must stay readable in every mood.** Real night light leaves faces almost black. The fix that worked: blue hour plus a lamp in front of the camera pointed at the subject (`PointLight`, shadows off, range ~16 studs, brightness ~1, slightly cool white) so it lights what the camera sees and nothing else. In Blender that is a sun or area light parented to the camera, with `shadow` off.

A night room inside a place whose outside is day shows the global daytime sky in its windows: cover them with dark panes, switch off the daylight sun, and keep shiny dark objects at roughness ~0.9, because a glossy black ball mirrors the sky and reads as blue.

Within the look, one colour world per place (warm red-orange, cold blue, green-gold), saturation 0.45-0.75 inside it. Neon is a look of its own; neon mixed with pastels reads shrill.

### 7. Imported numbers we do not adopt

- `town-story-engine` sets narration at about 4.3 words per second and plans "a new picture about every second". We measured 3.3-3.6 words per second and a median shot of 2.5 s. Ours are measured from 50 videos; theirs are engine defaults. Use ours.
- It also caps shots at 3 s. Our cap is 4 s except the final hold, and our median is 2.5 s. Same direction, different number; `qa.md` holds the one we check.
- Its script skill wants the first sentence at 12 words or fewer. Our hook is six words inside 1.9 s. Their number is a ceiling, ours is the target.
- Its default video length is about 90 s, with 45-60 s for a first video. Ours is a 60 s floor and no ceiling: the story sets the length.
- It ships "one-word captions". Our measured spec is 1-2 words at 0.30 s per word. Neither repo fixes a caption position; `captions.md` does.
- **Depth of field: adopted in this edition, rejected in the Roblox edition.** The measured videos are sharp behind the subject, so the Roblox edition keeps no depth of field. This edition takes their table instead, on the owner's call: background blur by framed height, from 0 px on a wide to 6 px on a close-up by day and 10 px at night, applied per shot with their auto f-stop (`render-bridge.md` §3). Their numbers, not measured by us: [unverified]. It is the one place the two editions disagree on a picture rule, and the difference table at the top of `SKILL.md` says so.

---

## Reference: the Blender render bridge

`references/render-bridge.md`

## The Blender render bridge

How to get from a shot plan to frames and a finished MP4 in Blender, in the same order the Studio edition uses. Everything here was read out of `CocajolaOffical/town-story-engine` (MIT) and, where marked, checked by running something. Numbers I could not check myself are marked **[unverified]**, with what they rest on.

Our measured rules own the picture: hard cuts, daylight default, captions as the narration (`formula.md`, `captions.md`). Depth of field is the one place this edition deliberately leaves the measured rule: it takes their look table instead, per the owner's call, and applies it per shot (§3). Where any other imported default disagrees with a measured number, the measured number wins and this file says so.

### 1. Setup

- **Blender 4.2 or newer** (`setup_check.py`: "Blender %s is too old (need 4.2 or newer)"). Blender is free from blender.org; on Windows `winget install -e --id BlenderFoundation.Blender`.
- Blender runs **headless** for renders: `blender -b --python <script.py> -- <args>`. Everything after `--` is yours.
- The caption and check scripts need `python3`, `ffmpeg` and `ffprobe` on PATH. Rebuilding a character also needs `numpy` and `pillow`.
- Nothing here needs a Roblox account, a Studio session, or the network.

### 2. Import a character

```python
import sys; sys.path.insert(0, "vendor/blender")
import rbx_import
rig = rbx_import.import_avatar("assets/avatars_classic/red")
```

The conventions, all from `vendor/blender/rbx_import.py`:

- Roblox space is x right, y up, -z forward, in studs. Blender gets `(x, -z, y)`, **1 stud = 1 unit**, and the character **faces +Y**.
- `rig["root"]` is an empty at the feet; the torso joint sits **3 studs above it**.
- `rig["joints"]` has one empty per part (`Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`). Each part mesh is parented to its joint and offset so the joint sits at the pivot: **rotate the joint empty to pose**, exactly like the engine. R6 parts are rigid, so there is no skinning and no IK.
- Accessories are parented to the part they hang from, so they follow the head or the torso for free.
- Materials: `body_material` (one image into base colour, roughness 0.62), `head_material` (skin colour mixed with the face PNG through its alpha, image extension `CLIP`), `accessory_material` (texture × tint).
- Stored normals are applied as custom split normals and every polygon is smooth. If the import prints `custom normals skipped`, the character falls back to auto normals and will look slightly faceted: that print is the reason.

Import once per character and **link-duplicate** for extras and crowds; each import builds its own collection, materials and image datablocks.

### 3. Camera

A camera is a **stage-and-orbit rig**, not an absolute position. Their plan language (`core/anim.py`, the camera channels) is:

| channel | meaning | default |
| --- | --- | --- |
| `tx`, `ty`, `tz` | the point the camera looks at, in studs | 0, 0, 3 (head height on a 5-stud character) |
| `dist` | distance from the target | 14 |
| `az` | azimuth around the target, degrees | 0 (from +y, the front) |
| `el` | elevation above the target, degrees | 8 |
| `roll` | camera roll, degrees | 0 |
| `fov` | vertical field of view, degrees | 50 |
| `sx`, `sy` | lens shift, fraction of the frame | 0, 0 |

That is the whole camera language, and it is better than a raw position for this work: the action stages at the origin, so moving one number orbits the shot instead of re-deriving coordinates, and `sx`/`sy` reframe a subject high or low in frame without tilting the horizon. Stage the shot by choosing the three sizes below, then adjust `el`, `az` and `roll` for the angle.

- **Sensor**: vertical fit, 24 mm sensor height, clip 0.1 to 5000 (their values; the far clip matters because a stud is a unit and the baseplate is 1600 units across).
- **Aim**: `d.to_track_quat("-Z", "Y")` from position to target, then roll about local Z. Position, quaternion, lens and shift are keyed per frame.
- **Framed height** is the number that defines a shot: `h = 2 * D * tan(fov / 2)`, D being the distance to the target. At their defaults (14 studs, 50 deg) a shot frames 13.1 studs of height, a medium on a 5-stud character. The look tables key on three sizes: **18 studs (wide), 10 (medium), 5.5 (close-up)**. Use those three as your stations, then check against `qa.md`: the hero's head at 10-15% of the frame height, readable by 1.5 s.

#### Depth of field, per shot

This edition takes their table. It is applied **per frame from the framed height**, not as one global aperture:

1. Look up the blur target for the shot's framed height in the set's look table (interpolating between the three keys), in pixels at 540 wide:
   - `day`: 0 px at 18 studs, 3 px at 10, 6 px at 5.5.
   - `night`: 1.5 / 6.5 / 10. `dusk`: 0 / 3 / 6. `interior`: 0 / 2 / 4. `room`: 0 / 3 / 5.5. `hall`: 0 / 2.5 / 5. `hall_night`: 1.5 / 5 / 8.
   - `aerial`: 0 at every size. Even they turn it off for a high wide.
2. Turn the pixel target into an f-stop for that frame: `f = 12 / tan(fov/2)` mm on the 24 mm sensor, `Db = D + 12` studs (the background they measure against sits 12 studs behind the subject), `coc = px * (width/540) / height * 24` mm, then `N = f² * (Db - Dm) / (coc * Db * (Dm - f))`, clamped to 0.02-64.
3. Key `focus_distance = D` and `aperture_fstop = N` per frame, and keep `bokeh_max_size` at 60.

Their numbers, not measured by us: **[unverified]**. Two consequences worth knowing: a wide at 18 studs gets 0 px, so wides stay as sharp as the measured videos; and focus rides the camera target, so on a shot where the subject is not at the target, key `focus_distance` to the subject's actual depth or the face goes soft.

- **Motion blur is off** unless a shot is a fast move: `--blur 0` is their default and matches ours. When you do want it, shutter 0.5 and 2 motion-blur steps.

### 4. Light

The presets are in `cast-and-places.md` §6 (`LOOKS` in `render/sets.py`). In Blender terms:

- **Sun** with `angle` = the penumbra in degrees (2 deg by day, 6 deg for interiors, 8 deg for the hall). A 2 deg sun is what makes Roblox's daylight shadows soft-edged rather than razor sharp.
- **Ambient** is a world colour, blue-violet by day (`#a7aef0` at 0.62), dark navy at night (`#565cb0` at 0.36). This is the single most important number for reading as the engine: neutral grey ambient reads as a 3D render.
- **Haze** is a distance fade from a start distance (60 studs day, 30 night) to a maximum (0.72 day, 0.85 night), coloured `#cfe6f4` by day and `#0f2029` at night. In Blender, a mist/compositor depth fade at those distances does the same job.
- **Presets**: eight of them (`day`, `night`, `interior`, `hall`, `hall_night`, `room`, `dusk`, `aerial`), each a full sun/ambient/haze/grade/DoF bundle, and a set names its default. `cast-and-places.md` §6 has the numbers in one table. Theirs, tuned against the engine: **[unverified]**.
- **In-scene grade** is a compositor pass: bloom (0.3 day, 0.6 night, threshold 0.9), saturation (1.1 day, 1.12 night, 0.85 interior) and contrast (0.04 day, 0.1 night, -0.06 interior).
- **Post grade on the frames** is a separate step and the one that makes a Blender render look like the genre (`tools/grade.py`, preset `vivid`): local contrast ("clarity") 0.35 against a wide blur at sigma 0.022, an S-curve at contrast 0.30 with the black point at 0.012, gamma 0.93, vibrance 0.55, saturation 1.05, warmth 0.04 applied to everything that is not sky-blue, green damping 0.3. Their numbers, in sRGB display space, and it runs on the PNGs so it costs no re-render: **[unverified]**. Without it a Standard-view-transform frame reads flat next to an engine frame.
- **View transform is Standard, look None, exposure 0.** Do not leave AgX or Filmic on: with a filmic curve the lime baseplate goes grey and the daylight preset loses its colour, which is the one thing that makes a frame read as Roblox.
- **Anisotropic filtering 16** keeps the stud grid crisp to the horizon (their setting).
- Practicals (lamps, exit signs, neon) are emissive materials plus point lights; the night presets assume them, and the faces still need the camera-mounted fill light from `cast-and-places.md` §6.

### 5. EEVEE settings

From `bounce/render/blender_render.py`, in the order it sets them:

| setting | preview | final |
| --- | --- | --- |
| engine | EEVEE (see fault 1) | same |
| resolution | 540x960 | 1080x1920 |
| `taa_render_samples` | 8-16 | 32 |
| shadows | on | on, `shadow_ray_count` 3, `shadow_step_count` 12, resolution scale 1.0 |
| raytraced GI / reflections | off | `use_raytracing` on, `ray_tracing_options.resolution_scale` 2 |
| fast GI | on, distance 6.0 | same |
| diffuse GI bounces | 2 | 2 |
| motion blur | off | off |
| output | PNG, film not transparent | same |
| fps | the plan's (they use 24) | same |

`bokeh_max_size 60` caps the blur disc, and it matters now that depth of field is on: with a wide aperture the disc would otherwise grow past 60 px and the background smears instead of separating.

**Quality is automatic**: `auto` picks `final` when the width is 1080 or more, or when samples are 32 or more; otherwise `preview`. Use `--frames a-b` for a partial render and `--only-post` to re-grade or re-caption without rendering again.

### 6. The render loop

**Before the loop: the previz gate.** The character sheet, the look and set test, the frame strip at preview settings and the count sheet come first (`previz.md`), and `scripts/check_episode.py --plan <plan> --previz out/previz` has to report no fail before a full render is started. The empty-frame scan and the segment sheets below are checks on a render that has already been paid for; the strip is the check that stops you paying for the wrong one.

The imported engine's loop, which is the shape to copy (`bounce/tools/story_render.py`, `bounce/run.py`):

1. **Bake** the scene to JSON (actors, joints, camera, props, effects per frame). Pure Python, no Blender, so it is fast and re-runnable.
2. **Render segments in parallel**: `blender -b --python render.py -- <bake.json> <outdir> --res 1080x1920 --samples 32 --quality final`, three segments at a time (`--jobs 3`).
3. **Join** the segments into one absolute frame numbering.
4. **Grade** (compositor or the vivid preset).
5. **Captions** (ours, not theirs: see §7).
6. **Mix** voice, music bed, effects, ambience to -14 LUFS.
7. **Write** `out.mp4` and a contact sheet.

**Frame naming:** `frames/0001.png` upward, zero-padded to four digits, one PNG per frame, no alpha. Segments render to `segs/<i>/frames`, and the join renumbers them into `frames/` on the absolute timeline. Keep the raw ungraded, uncaptioned frames: that is what lets you change the grade or the captions without re-rendering (`--only-post`).

**Before you call a render done**, two checks that only exist because Blender can aim a camera at nothing:

- **Empty-frame scan** (`tools/frame_qc.py`): steps through the frames and flags any that are almost one flat colour, which is what a camera inside a wall, a counter or a body renders as. The plan checks cannot see set geometry, so this looks at pixels. Their tool, run on the rendered frames before assembly.
- **Contact sheets** (`sheet_NN.jpg`, one per segment and one joined): the cheap way to see framing, blocking and whether the place the line names is on screen. Look at them before you burn captions.

**Disk:** 65 s at 24 fps is 1,560 frames (a 65 s example; budget from your own length); at 1080x1920 a flat Roblox frame is roughly 0.5-1.5 MB, so budget a few GB per episode. [estimate, from the frame count and typical PNG size; not measured here]

**Render times:**

- **~0.2 s per frame at 540x960 preview** on their reference machine, their own docstring (`bounce/render/blender_render.py`, `--quality` note). **[unverified]** I did not run Blender; there is none on the machine that built this skill. Taken at face value, 1,560 frames is about 5 minutes for a preview pass.
- **No published number for a 1080x1920 final** (32 samples, raytraced GI, three segments in parallel). The repo gives the settings, not the timing. **[unverified]** Measure it on the machine that will render: `--frames 1-24`, time the run, multiply by 1,560, divide by the segment parallelism you use. Do that before promising a delivery time.

### 7. Handoff into the caption and assembly pipeline

The imported engine burns **one-word captions** of its own (Fredoka Bold, cap height 34/540 of the width, baseline 61% down, pop-in). Ours are 1-2 words at 0.30 s per word in the bottom third, so **their caption step is replaced, not tuned**:

1. Shot plan → `scripts/captions_ass.py` → `captions.ass` + word timings. This is the same script and the same numbers as the Studio edition.
2. Frames → MP4, then burn the captions in one pass:

```
ffmpeg -framerate 24 -i frames/%04d.png -vf "ass=captions.ass" \
       -c:v libx264 -crf 18 -pix_fmt yuv420p -r 24 video.mp4
```

3. Mix the audio separately (`audio.md`) and mux it, or add `-i mix.wav -c:a aac -b:a 192k -shortest` to the same command.
4. Measure the finished file with `scripts/check_episode.py`, which is the check `qa.md` describes: duration, 1080x1920, cut count and shot lengths, caption cadence, hook timing, cuts against word boundaries.

If you use their `--only-post`, skip their caption stage or you get two caption layers: theirs sits just below the middle at a different size, and it will show through.

### 8. Known faults

1. **The engine id.** `blender_render.py` sets `scene.render.engine = "BLENDER_EEVEE"`, while the project requires Blender 4.2+. Their own `tools/model_preview.py` guards for this (`"BLENDER_EEVEE_NEXT" if ... in enum_items else "BLENDER_EEVEE"`); the main renderer does not. If the render script dies on that line, use the guard. [verified by reading both files; I could not run Blender to see which id 4.2 accepts]
2. **Custom normals can be skipped** (`custom normals skipped for <part>`): the character then uses auto normals and looks faceted on the head.
3. **Accessories drop silently.** The build prints `! accessory <id>: unsupported attachment ... skipped`. Count the meshes against `len(rig["data"]["accessories"])` after import.
4. **Do not downscale `body.png`.** It is 2048x1024 for the classic cast; at 1024x512 the clothing edges blur on a 1080-wide frame.
5. **Face bleed.** The face image must stay `CLIP`; with `EXTEND` the face smears around the head.
6. **Wrong view transform** (AgX/Filmic) is the most common reason a Blender render stops reading as Roblox: the baseplate goes grey and the daylight goes flat. Standard, look None, exposure 0.
7. **Motion blur creeping back in.** A blurry frame that is not a fast move breaks rule 3. Keep `--blur 0` unless the shot is a whip. Depth of field is now wanted; motion blur is still not.
8. **Caption times on the joined timeline.** Segments are rendered separately; if you compute caption timings per segment and burn before the join, every segment after the first drifts by its own length. Compute on the absolute timeline.
9. **One stud is one unit.** A five-stud character is five Blender units tall, and a default scene's units, gravity and clip planes all assume otherwise. Set the clip range and keep your mental scale in studs.
10. **Soft faces from the new depth of field.** Focus is keyed to the camera target, so a shot whose subject stands nearer or further than the target puts the face outside the plane of focus, and at 6 px of background blur the falloff shows on a head. Key `focus_distance` to the subject's depth on those shots, and check the stills before rendering the whole shot.

---

## Reference: QA

`references/qa.md`

## QA before you post

Measure the finished file, not the plan. The script below runs every check in this table and prints the measured value next to the target.

```bash
python3 scripts/check_episode.py --video out/episode.mp4 \
    --ass out/captions.ass --timings out/word-timings.json
```

It exits 0 when nothing fails and 1 when something does, so it can gate a render.

### Before the render: the previz gate

The checker also runs before anything is rendered, on the stills strip:

```bash
python3 scripts/check_episode.py --plan my-episode.json --previz out/previz
```

It fails when a still the interval rule calls for is missing, when the contact sheet is absent or unreadable, or when a still does not open as an image, and it names the first missing file. `previz.md` is the stage that produces the strip and says what approval means.

### The checks

| Check | Pass | How it is measured |
| --- | --- | --- |
| Previz strip | one still per shot on the interval rule, plus a contact sheet | `check_episode.py --plan --previz`; the stage is in `previz.md` |
| Duration | 60 s or more, no ceiling: the story sets the length | `ffprobe` format duration |
| Resolution | 1080x1920 | `ffprobe` stream size |
| Frame rate | 30 | `ffprobe` |
| Shots | info only: whatever the beats need | frame differences at 10 fps, RGB 32x18, cuts above a floor of 0.06 |
| Median shot length | info only: the winners' median is 2.5 s | median of the gaps between cuts |
| Cuts per minute | info only: the winners sit at 22.2 | cut count over duration |
| First cut | info only: the winners' median is 2.5 s | first detected cut |
| Shortest shot | 0.7 s or more | min shot length; 0.7 s is the floor in the 0.1 s-resolution pass |
| Longest shot | 4 s or less, except the final hold | max shot length |
| Final hold | at most 1 s after the last caption ends | video duration minus the last caption end; a longer tail is a dead hold |
| Captions inside the video | the last caption ends at or before the video end | last `.ass` event end against the duration |
| Mean brightness | 110-150 of 255 | mean `YAVG` over the whole file, sampled at 160 px wide |
| Loudness | -14 to -16 LUFS | `loudnorm` summary, integrated |
| Hook | the first six words end at 1.9 s or earlier | word-timing JSON |
| Caption cadence | 0.25-0.40 s per word (3.0-4.0 words/s) | median gap between consecutive word starts |
| Words on screen | 1-2 | longest `Dialogue` event in the .ass |
| First caption | at 0.0 s | first event start |
| Overlapping captions | 0 | any event starting before the previous one ends |
| Cuts on a word boundary | 90% or more within 0.12 s | every cut compared to the nearest word start or end |

Several rows are informational and always pass: the cut detector's threshold, the shot count, the pacing medians, the first cut and the caption coverage. They describe what the winners did. They are not targets.

### What the script cannot check, and you have to look at

- **The words themselves.** OCR on white captions over bright daylight does not read reliably, which is why the research used audio. Compare the caption text against the script by eye on a few frames.
- **Framing.** The hero must be big, sharp and readable by 1.5 s, head at 10-15% of the frame height. Take a stills sheet of every camera station, look at it, fix the framing, then render.
- **The face and the camera.** No frame with the hero's face away from camera, no frame inside a tree, a wall or a person.
- **Depth of field.** This edition wants it: background blur by shot size, 0 px on a wide and up to ~6 px on a close-up by day (`SKILL.md` difference table, `render-bridge.md` §3). Check that the blur matches the shot size, that the hero's face is in focus, and that no frame carries blur beyond that or motion blur that is not a fast move. The measured videos are sharp behind the subject, so a frame sharper than the table is a miss in the other direction.
- **Character consistency.** Compare three wide shots of the same character: same clothes, same colours.
- **Life in the place.** Two or more people visible in at least 25% of the shots. A street with nobody in it is a dead town.
- **Technical defects.** Step through the first 3 s frame by frame, and any shot with fast movement: no transparent bodies, no hair that disappears.
- **Structure.** The last line has to close the opening sentence. No script check will catch a story that ends on a different sentence than it started.

### Cut detection is a heuristic

The checker compares consecutive frames at 10 fps on a 32x18 RGB copy and calls a cut when the difference clears a floor of 0.06 (or three times the median difference, whichever is higher), with at least 0.5 s between two cuts. Two shots from the same place, framed similarly, can slip under the floor, so treat the count as a floor rather than a census. Raise `--min-diff` if a fast camera move is being counted as a cut.

For the same reason, the number of shots can read one or two low on a real episode. The teardown itself measured at 2 frames per second and noted the same limit: anything shorter than a second is invisible at that rate.

### The numbers that matter most

If you only check four things: the episode is at or over 60 s, no shot runs past 4 s, six words land inside 1.9 s, and the words sit at 0.30 s each. Those four are the difference between an episode in this format and a video that looks like it.

---

## Reference: the episode prompt

`references/episode-prompt.md`

## The episode prompt

Paste this into a fresh chat with the agent, replacing THE RULE. It is a contract, not inspiration: the numbers are constraints, the outputs are fixed, and the first build stops for approval before the full render.

The three things that keep a model on the formula instead of inventing its own rhythm:

1. The numbers are written as hard constraints, not suggestions.
2. The outputs are fixed (shot table, word timings, plan.json), so a vague plan cannot pass.
3. There is a forced stop after the first place, which is what prevents a 30-minute render on a wrong plan.

---

```text
You are producing ONE episode of a vertical (9:16) narrated Roblox story short in the
"in this town" format, for TikTok / Shorts / Reels. Work with the toolkit that already
exists in this project (read TOOLS.md first). Do not invent a new pipeline: use the
existing place builders, cast, face set, camera, render loop, voice and assembly.

Read references/formula.md, references/hooks.md, references/beat-sheet.md,
references/captions.md and references/qa.md before writing anything.

MEASURED BASELINE
A frame-by-frame teardown of 50 real videos in this niche (22 accounts, 10,783 frames at
2 per second) plus word-level audio from the top 10. Treat the floors and the caption
rules below as hard. The pacing numbers describe what the winners did, so aim at their
shape rather than treating them as a test to pass.

- Length: the story decides, with one hard floor of 60 s. The full-corpus test found no
  duration-plays correlation (Spearman 0.01 over 382 videos); the only real feature is a
  4.6x step across 60 s. Do not pad to a target and do not cut the story to hit one.
- About 26 beats, each shot 0.7-4.0 s (winners' median 2.5 s, p10 1.5, p90 4.0; no shot
  under 0.7 s, none over 4 s except the final hold). More beats if the story needs them.
- Hard cuts carry the episode. Whip, punch-in, fade and insert are the only other moves,
  each with a place and a frame count in the transition table in `formula.md`. No dissolve,
  no glitch, no zoom-blur. The measured cut rate is 22.2 per minute, a description of the
  winners rather than a target.
- First cut around 2.5 s in the measured videos, and 82% of them cut inside their first 4 s.
- Hook: exactly 6 words inside the first 1.9 s, opening on "In this town", in the shape
  "<universal rule about everybody> ... except me" or "<premise>, and here is the rule".
  The hero must be big, sharp and readable by 1.5 s: medium distance, head 10-15% of the
  frame height. Never open on an empty place, a dark frame, a tiny figure, an object, or
  two close-ups in a row.
- Captions: 1-2 words on screen, 0.30 s per word (3.3 words/s), white bold with a black
  outline, bottom third, centred. Every spoken word appears exactly once. Cuts land on
  caption word boundaries, never inside a word.
- Daylight is the default (9 of 50 videos are dark). Bright saturated palette: blue sky,
  green grass, orange brick, grey asphalt with white and yellow lane markings. Warm
  low-sun dusk is allowed for the dramatic turn only.
- 1-3 recurring characters per story, each with ONE distinguishing clothing item. Faces
  are discrete state swaps (neutral / sad / smiling), not rigging: dot eyes, line mouth.
  Crowds of 10+ only in street and field shots.
- Town vocabulary, reused and never reinvented: main road with double lane markings and
  sidewalks, detached houses with lawns and fences, brick storefront with a glass front,
  chain-link fence, forest with a waterfall, sports field with a scoreboard, interiors
  (kitchen with a microwave, bedroom, living room).
- Camera: close-ups at eye level or slightly below, background still readable (no bokeh);
  wides very low, at ground or water level; overhead / top-down at 60-90 degrees for
  crowds; a foreground obstacle (chain-link fence, lamp post, a head at the frame edge)
  in most shots; slow drift inside a shot, fast movement only as a transition.
- Two or more people visible in at least 25% of the shots. Every place has its own people
  doing what the place is for.

STORY SHAPE
Rule -> hero -> planted detail -> escalation -> a twist that flips the hook. Plant one
detail in the first 15 s that pays off in the last 10 s. The last line must close the
opening sentence.

THE RULE (my idea, keep it, do not replace it):
"In this town, everybody runs at six. Except me."

WHAT TO OUTPUT - all of it, in one message, no questions back:
1. The narration script, one line per shot: exactly the words spoken, no stage directions
   inside the spoken text.
2. A shot table: shot number, in and out in seconds, place, shot size, camera height and
   angle, what happens, which character states change, and the caption words with their
   start time at 0.30 s per word.
3. Word timings as JSON for the whole episode:
   [{"w": "word", "s": 0.00, "e": 0.30}, ...] at 0.30 s per word, with the last word of
   each sentence held 0.15 s longer.
4. plan.json for place 1 only, in the format the toolkit's plan resolver expects (word
   anchors, beats per character, camera route).
5. A one-line list of every asset this episode needs that does not exist yet.

RULES OF WORK
- Build and render place 1 only (the first 5-15 s). Take a stills sheet of every camera
  station, look at it, fix the framing, then stop and show me.
- One visible change per sentence. No random extras, no effects that serve nothing, no
  character posing to the camera, no default animation loops where the character is meant
  to act.
- No depth of field and no blur effect anywhere. No flicker-prone effects. No copyrighted
  music inside the file.
- If a number above cannot be met (for example the voice lands at 3.0 words/s), report the
  measured number instead of silently changing the plan.
- One episode per fresh chat.
```

---

After the first place is approved, the rest of the episode is the same loop: build the place, frame the camera, render, assemble, then run `scripts/check_episode.py` on the finished file and fix what fails.

---

## Reference: the research

`references/research.md`

## The research: what held, what fell, and what it cannot say

This is the full-sample study behind every number in this skill. It compares **10 winners** (105.6M to 14.3M plays) with **19 low-view videos** (39,700 to 5,510 plays) from the same Roblox "In this town" trend: 29 videos, one analysis window (the first 30 s of each), one code path for both groups, 2 frames per second.

It replaces the earlier passes. Those are kept in `research/` so a reader can see what changed, but **their numbers do not count** where they disagree with this file. Where this file withdraws a claim, the skill stops making it.

All numbers are in `research/partD_full_sample_analysis.pdf` unless marked otherwise. I recomputed the per-video figures from `research/full_sample.csv` while writing this file; they match the PDF except for one duration figure, noted in §6.

### 1. What held

**The 60-second cliff is real.** In a pool of 382 videos pulled from #inthistown, #robloxstories and #huss, binned by duration in 5-second steps: 3 videos at 50-55 s and 5 at 55-60 s (8 below the minute) against 19 at 60-65 s and 18 at 65-70 s (37 above it), a **4.6x step across the minute mark**. Read it as evidence that a threshold exists and creators try to cross it, not as proof of why the threshold exists. [inference]

**Duration does not predict plays.** Spearman correlation between duration and plays: **0.01 across 382 videos**, and 0.008 across the 155 in this format. There is no duration rule to follow.

**Hook type is not what separates the groups.** The premise family is the majority in both: **76% of winners (34 of 45)** against **71% of low-view (12 of 17)**. The hook is not the difference between a winner and a low-view video.

**No single frame element reaches significance.** Eleven elements inventoried on 10 winners and 19 low-view videos, Fisher exact: the smallest p is **0.06**, and the rest run from 0.24 to 1.0. Nothing here is a rule.

### 2. What fell, and must not be repeated

- **"Winners cut more."** Withdrawn. Cuts in the first 30 s: **10.5** (range 2-14) for winners against **10.0** (range 0-15) for low-view, **p = 0.46**. Shots 11.5 against 11.0, first cut at 2.8 s against 3.2 s. There is no cut-density difference to copy.
- **"The transition mix is different."** Withdrawn. Share of transitions, pooled over 96 winner transitions and 167 low-view ones: hard cut **44.8% against 53.3%**, whip/blur **26.0% against 22.8%**, zoom/ramp **24.0% against 21.0%**, fade **5.2% against 3.0%**. Every gap is 8.5 points or less, and the largest one points the wrong way: the low-view videos use **more** hard cuts, not fewer.
- **"Winners are brighter by 16 degrees."** Changed and demoted. The gap is **18.6 points** (136.8 against 118.2), **p = 0.099**: the right direction, not a finding on 29 videos. Winners' brightness also runs 70.9 to 169.6, so one winner is darker than most of the low-view group. Treat brightness as a lead to test, never as a rule.
- **"Close-up on a face with one word."** Reversed. 20% of winners against **32%** of low-view.
- **"An interior is a winning trait."** Reversed. 40% of winners against **63%** of low-view.
- **"Shorter wins."** Withdrawn at the corpus level, and this one touches our own template. See §6.

### 3. The hook, both groups for the first time

| Hook type (first 6 s) | Winners, n=45 | Low-view, n=17 |
| --- | --- | --- |
| Premise: a rule of the world, with an example | 34 (76%) | 12 (71%) |
| Rule plus exception | 8 (18%) | 0 |
| Meta: the video is about the trend itself | 3 (7%) | 0 |
| In-scene dialogue: opens inside a scene with no intro | 0 | 4 (24%) |
| List or countdown ("3 ...") | 0 | 1 (6%) |
| Direct question, countdown, talking to camera | 0 | 0 |

Two low-view videos were silent, so they have no hook class; that is why the low-view column is out of 17 and not 19.

**The two types the winners never used are in-scene dialogue and the list or countdown.** They exist in this trend, they are what the low-view group does instead of stating a rule, and no winner in 45 did either. That is a stronger statement than "rare": the winners' vocabulary does not contain them.

**"In this town" / "In my town" inside the first 6 s: 45 of 45 winners against 0 of 17 low-view.** This is the biggest gap in the whole study and it is **confounded**: the low-view videos were collected by searching video descriptions, not by listening to narration, so the selection itself could produce that zero. Carry the caveat with the number and do not treat it as causal. [inference]

### 4. Frame content, all eleven elements

Counted as videos containing the element, read visually over the first 5-6 shots of each video.

| Element | Winners (n=10) | Low-view (n=19) | Fisher p |
| --- | --- | --- | --- |
| A sign or prop with readable text (board, chalkboard, shirt, ad) | 6 (60%) | 6 (32%) | 0.24 |
| A crowd: 5 or more characters in frame | 6 (60%) | 7 (37%) | 0.27 |
| Interior (classroom, bakery, hall, bedroom, shop) | 4 (40%) | 12 (63%) | 0.27 |
| Close-up on a face with one word | 2 (20%) | 6 (32%) | 0.67 |
| A recurring motif linking the shots (a name, a number, a rule) | 3 (30%) | 4 (21%) | 0.66 |
| Cut to an interface or screen (comments, chat, an ad) | 2 (20%) | 1 (5%) | 0.27 |
| A wide shot with no character at all | 1 (10%) | 2 (11%) | 1.0 |
| A landscape as the subject of the shot | 0 | 2 (11%) | 0.53 |
| Arrow or emoji stickers over the frame | 0 | 1 (5%) | 1.0 |
| Caption on a black bar | 0 | 2 (11%) | 0.53 |
| A fixed thumbnail or small watermark inside the frame | 0 | 7 (37%) | **0.06** |

**The closest thing to a signal is the last row.** A fixed thumbnail or watermark burned inside the frame appears in 0 of 10 winners and 7 of 19 low-view videos, p = 0.06. It is not significant, so it is not a rule, but it is the one item worth keeping in mind: a frame that carries a permanent label looks like a repost, not an episode. The readable sign (60% against 32%) and the crowd (60% against 37%) point the same way and are equally unproven.

### 5. Same account, opposite outcome

Two accounts appear in both groups, so the gap is not an account effect:

- **elii.rbl**: 20.4M plays (premise with a "you" address, 114 s) against 31,800 plays (premise, 81 s).
- **neyroblox23**: 16.4M and 15.2M plays against 37,900 plays.

Same creator, same visual style, three orders of magnitude apart. Whatever separates the groups is not the account, the renderer or the format.

### 6. The one number of ours this study corrects

**The 62-68 s band is gone.** The winners' own median duration is **75.8 s** (`research/full_sample.csv`), the same-format corpus above 50k plays sits at 108.4 s median, and the low-view group at 121.0 s. With a Spearman of 0.01, none of that is a rule, and the earlier "shorter wins" reading does not survive the full corpus.

What replaced it: the story sets the length, and **60 s is the only duration number left in the skill**, as a floor, because it is the only duration fact with evidence behind it (the 4.6x step in section 1). The beat sheet derives the length from the beats and their words at 0.30 s each, the caption generator follows the plan, and the checker measures whatever length came out and fails only below 60 s. The rule lives in `formula.md` ("Duration") and `beat-sheet.md` ("How the length falls out").

A note on the PDF: its full-sample table lists the duration row as 108.4 against 121.0. 108.4 is the same-format above-50k corpus median, not the ten winners' median; `partC` states it that way and the CSV gives 75.8 for the ten. The CSV figure is the one to use for the winners.

### 7. Earlier passes, and what changed in them

- **`research/partC_shots_and_frames.pdf`** is the earlier shot analysis. Its per-group metrics are **superseded**: it computed the winners over 60 s and the low-view over 30 s (frame 120 against frame 60 in its code). Every number in this file comes from the uniform 30-second pass.
- **`research/partB_low_view_group.pdf`** is the earlier low-view comparison on 18 videos, with 12 of them from accounts already in the winners set. It is **superseded** by the 19-video pass, and its cut-density and brightness differences do not survive it.
- **The earlier hook pass** classified only the winners' 45 and left the split at ten transcribed lines. Both groups are now in §3.

### 8. What this cannot tell us

- **No viewer behaviour data.** Nothing in this study has impressions, watch time, retention or completion. Every number is about the shape of a video, not about what a viewer did.
- **The detector is not ground truth.** Frames are sampled twice a second, so a fast whip can read as a cut and a slow fade can be missed. These are the detector's readings.
- **Both groups were assembled after the outcome.** No experiment, no control group, and duration, editing skill and audience size are entangled. Any causal reading is inference. [inference]
- **Small samples.** n = 10 against 19 (17 with usable audio). A difference that looks real here needs a much bigger sample to confirm or kill.
- **One trend only.** Every video is the same format, so none of this transfers to a different one.
- **One video's frames start at 1.3 s** instead of zero (v12). It is less than half a shot and does not move the comparison.

### 9. The files

Everything is in `research/` at the root of this repository.

| File | What it is |
| --- | --- |
| `research/partD_full_sample_analysis.pdf` | the final study: method, full-sample table, both hook groups, the element inventory, the limits. Every number in this file is from here unless marked |
| `research/full_sample.csv` | the raw data, 29 rows, one per video: `video_id, group, handle, url, plays, dur_s, window_s, shots, cuts, first_cut_s, hard_pct, whip_pct, zoom_pct, fade_pct, bright, sat, caption_cov, hook_class, says_in_this_town`, then the `inv_*` element flags as 1 or 0 |
| `research/partB_low_view_group.pdf` | the earlier 18-video low-view comparison, superseded |
| `research/partC_shots_and_frames.pdf` | the earlier shot analysis, superseded |
| `research/montage_winners_30s.jpg` | frame montage of the winners' first 30 s, 2 frames per second |
| `research/montage_low_view_30s.jpg` | the same montage for the low-view group |

To check any claim: find the row in the CSV by `video_id`, recompute the group figure, and compare it against the PDF's table. That is how the numbers above were verified.

---

## Reference: pre-production stills

`references/previz.md`

## Pre-production: see the episode as stills before you pay for the render

A full render is expensive. In Blender a final pass is 32 samples at 1080x1920 with three segments in parallel, and nobody has published a number for it; a preview still at 540x960 and 8 samples is about 0.2 s per frame (their docstring, unverified). So the whole episode is looked at as stills first, and the full render starts only after the strip is approved.

This stage produces five things and one gate:

1. a **character sheet** of the characters this episode uses,
2. a **look and set test**, one still per set and per look preset,
3. a **frame strip**, one still per shot plus a mid-shot still for the long ones, on one contact sheet,
4. a **count sheet**, the scale of the job in numbers,
5. a **gate**: no full render until the strip is approved.

Everything lands in `out/previz/`.

### Where it sits in the flow

After the plan resolves (`plan.json` with shots, places, cast, beats) and before the first full render. In this edition it runs before the render loop in `render-bridge.md` §6, and the loop's own empty-frame scan and segment sheets come after it, not instead of it. Nothing about the plan changes here: previz measures the plan, it does not rewrite it.

### 1. The character sheet

**Only the characters this episode uses.** Not the cast of the edition, not the 33: the two or three the story puts on screen, plus any named side character.

Pose each one the way the episode uses them most: the hero at the shot where they carry the frame, a side character at the shot where they are introduced. Light them with the look of that place, not with a neutral studio light, because the point is to see them as they will appear.

Route: Blender. Import each of this episode's characters from the baked cast (`assets/avatars_classic/<name>/`, `cast-and-places.md`) with `rbx_import.import_avatar`, and render a posed still per character with the imported `thumb.py`: transparent background, settled for 1.2 s, `--res 4000 --samples 256`, then downscale for the sheet. Count the accessories while you are there (`len(rig["data"]["accessories"])` against the meshes in the collection): R6 drops layered clothing and some "3.0" hair silently, and this is the cheapest moment to notice.

What you are looking for, at phone size:

- the signature item reads at a glance (the cap, the tank top, the headband),
- the face is not mush at the distance the shot uses,
- the clothes are the ones the line names,
- no missing accessory and no accessory floating off the body,
- the colours separate the hero from the place.

Output: `out/previz/cast.png`, one row, each character at the size they appear.

### 2. The look and set test

One still per set the episode uses, at the time of day the plan gives it, and one per look preset if the edition has presets. This is where the grade is settled, and it is the only part of previz that should run at final quality: a grade judged on a preview render is judged on the wrong pixels.

- **Sets.** Pose the widest shot in each place. Look for the place the line names being on screen: the main street with its double markings, the brick store front, the field with the scoreboard. If the widest shot does not read as that place, no closer shot will.
- **Grade.** Check the mean brightness against the QA band (110-150 of 255, `qa.md`), and check that the sky, the grass and the brick are the flat saturated colours the format uses. One still per look, at final settings, is 3 to 5 frames of cost and settles the whole episode.
- **Depth of field.** This edition blurs by shot size (0 px on a wide, ~3 px on a medium, ~6 px on a close-up at 540 wide by day). The set still and one close-up still are where you check that the blur matches the shot size and that the hero's face is in focus.
- **Dusk.** If the turn is at dusk, one still at dusk and one at daylight from the same place: the pair is what tells you whether the turn will read as a change of light or as a mistake.

Output: `out/previz/set-<place>.png` and `out/previz/look-<preset>.png`.

### 3. The frame strip

The strip is the episode sampled on a rule, assembled into one contact sheet.

**The interval rule.** One still **0.1 s into every shot**, so the frame the cut lands on is in the strip. A shot **longer than 2.5 s** gets a second still **at its midpoint**, so the action inside the shot is seen too. A shot **longer than 5 s** gets stills **every 2.5 s** instead, so no stretch of the episode goes more than 2.5 s without one. The worked example is 26 shots and 34 stills.

**File names.** `shot<nn>_<kk>.png`, zero-padded, so a glob lists them in the order they play: `shot01_01.png`, `shot13_02.png`.

**Get the list from the plan, do not type it:**

```bash
python3 scripts/previz.py --plan my-episode.json
```

It prints every still with its time and its shot, and the total. The same rule lives in `check_episode.py`, so the strip and the checker can never disagree.

**Route: Blender.** The loop renders frames from the baked scene at preview quality and low samples:

```bash
## one still: a single-frame range, preview settings, 8 samples
blender -b --python render.py -- bake.json out/previz/frames \
    --res 540x960 --samples 8 --quality preview --frames 601-601

## or sweep the whole episode cheaply and copy the sample frames out of frames/
blender -b --python render.py -- bake.json out/previz/frames \
    --res 540x960 --samples 8 --quality preview --frames 1-1950
```

`auto` picks preview by itself below 32 samples or below 1080 wide, and `--frames a-b` is the partial render the loop already supports; one frame is a valid range. If your wrapper rejects a single-frame range, sweep the episode at preview quality and copy the sample frames out of `frames/` by number (`frames/0601.png` for 20.03 s at 30 fps).

**The contact sheet.** One command, and it is the artefact the gate looks at:

```bash
python3 scripts/previz.py --plan my-episode.json --sheet out/previz
```

It tiles the stills into `out/previz/contact-sheet.jpg`, six across, as many rows as needed, 270 px thumbs, in play order. The Blender loop's own `sheet_NN.jpg` files are segment sheets for the finished render; this one exists before anything is rendered.

### 4. The count sheet

```bash
python3 scripts/previz.py --plan my-episode.json --counts --per-frame 0.5
```

It reports, from the plan: the length in seconds and frames, the shots and cuts, the sets (every distinct `place`), the characters, the props, the transition mix, the caption words and their spoken length at 0.30 s per word, the stills the strip needs, and the render estimate as frames times your per-frame time.

Three things it can only count if the plan declares them. Add them to each shot, and the sheet stops guessing:

| Field | What it is | Why it matters here |
| --- | --- | --- |
| `"cast": ["hero", "mom"]` | the characters in frame in that shot | the real character count, and whether a one-line character costs a build |
| `"props": ["chalkboard", "dog"]` | the objects the shot needs | props are where a cheap plan turns into a long one |
| `"transition": "hard"` | the join into that shot: `hard`, `whip`, `punch`, `fade`, `insert` | the transition mix, and how many of them are not free |

Without `--per-frame` the sheet prints the formula and the two reference rates instead of inventing a number: Studio 0.3-0.9 s per frame (measured, `render-bridge.md`), Blender at 540x960 preview about 0.2 s per frame (their docstring, unverified). Time one real frame on the machine that will render, then pass it.

### 5. The gate

**No full render starts until the strip is approved.** Not a partial render of place 1, not "just the first shot to check the light": the look test and the strip are how the light gets checked.

Run the checker on the strip before the render:

```bash
python3 scripts/check_episode.py --plan my-episode.json --previz out/previz
```

It fails when a still the rule calls for is missing, when the contact sheet is absent or unreadable, or when a still does not open as an image. It names the first missing file. It does not judge framing, which is why the approval is a person's.

**What approval means.** Look at the contact sheet once, in order, and answer five questions:

1. Does every shot show the place and the action the line describes?
2. Does the hero read at the size they are framed, and is the signature item visible?
3. Are the cast, the clothes and the colours the ones the story names?
4. Is the light and the grade the one the episode wants, on the look stills at final quality?
5. Is the count sheet's scale acceptable, given the render estimate?

A "no" to any of them is a fix and another still, not a render.

### What the strip cannot catch

- **Motion.** Whether a move reads, whether a whip lands, whether a punch-in is too fast. A still is one frame of a move.
- **Timing.** The cut rhythm and the caption cadence only exist in time. That is what `check_episode.py` measures on the finished file.
- **Sound.** Sync, loudness, the beat after the hook. `audio.md`.
- **A pose that only works in motion**, and any effect that is a function of time.
- **The grade at preview settings in Blender.** Preview skips part of the light path; that is why the look test runs at final settings on a handful of frames.

---

## Script: `scripts/captions_ass.py`

```python
#!/usr/bin/env python3
"""Word-timed ASS captions for "in this town" shorts.

Input : a shot plan (JSON) with the spoken text of each shot.
Output: a burn-ready .ass file (1-2 words per event, 0.30 s per word) and a
        word-timing JSON in the same shape the research used:
        [{"w": "word", "s": 0.00, "e": 0.30}, ...]

Timing model, from the measured teardown:
  - 0.30 s per word (3.33 words/s, inside the measured 3-4 words/s band)
  - the last word of a sentence is held 0.15 s longer
  - one or two words on screen at a time
  - a group never crosses a sentence end
  - every word appears exactly once, in order
  - the first six words are the hook and land inside 1.9 s (measured), so the
    hook is laid out separately and the 0.30 s grid starts after it

Anchors
  shot  (default) each shot's words start at that shot's in-point, so the
        caption clock restarts at every cut. This is how the worked example in
        assets/beat-sheet-65s.json is built.
  flow  one continuous clock across the episode, ignoring shot starts. Use
        this when you have the voice track and want captions to follow it.

Overflow
  A shot whose words do not fit its duration at 0.30 s/word is reported, and
  by default its block is squeezed to end exactly on the cut so that no two
  captions ever overlap and every cut still lands on a word boundary. The
  real fix is the writing: trim a word or give the shot more time.
  Use --no-fit-shots to leave the spill in place and see it.

Usage
  python3 scripts/captions_ass.py --plan assets/beat-sheet-65s.json \
      --ass out/captions.ass --timings out/word-timings.json
"""
import argparse
import json
import re
import sys

SENT_END = re.compile(r"""[.!?]["')\]]*$""")

STYLE = (
    "Style: Cap,Arial Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,"
    "-1,0,0,0,100,100,0,0,1,9,0,2,80,80,340,1"
)
HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{style}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def is_sentence_end(word):
    return bool(SENT_END.search(word))


def layout_block(words, t0, wps, hold, hook_n=0, hook_sec=0.0):
    """Lay one shot's words on the clock starting at t0."""
    out, t = [], t0
    if hook_n and len(words) >= hook_n and hook_sec > 0:
        step = hook_sec / float(hook_n)
        for w in words[:hook_n]:
            out.append({"w": w, "s": t, "e": t + step})
            t += step
        rest = words[hook_n:]
    else:
        rest = words
    for w in rest:
        dur = wps + (hold if is_sentence_end(w) else 0.0)
        out.append({"w": w, "s": t, "e": t + dur})
        t += dur
    return out


def squeeze(block, t0, dur, hook_n):
    """Scale the part after the hook so the block ends exactly on the cut."""
    head, tail = block[:hook_n], block[hook_n:]
    if not tail:
        return 1.0
    base = head[-1]["e"] if head else t0
    need = tail[-1]["e"] - base
    avail = (t0 + dur) - base
    if need <= 0 or avail <= 0:
        return 1.0
    k = avail / need
    for w in tail:
        w["s"] = base + (w["s"] - base) * k
        w["e"] = base + (w["e"] - base) * k
    return k


def group(words):
    """Split into on-screen groups: max two words, never across a sentence end."""
    out, cur = [], []
    for word in words:
        cur.append(word)
        if is_sentence_end(word["w"]) or len(cur) == 2:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def ass_time(t):
    t = max(t, 0.0)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t - h * 3600 - m * 60
    return "%d:%02d:%05.2f" % (h, m, s)


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True, help="shot plan JSON")
    ap.add_argument("--ass", default="captions.ass", help="output .ass path")
    ap.add_argument("--timings", default=None, help="output word-timing JSON path")
    ap.add_argument("--anchor", choices=["shot", "flow"], default="shot")
    ap.add_argument("--font", default="Arial Black",
                    help="caption font (Arial Black ships on Windows; use Noto Sans "
                         "or Impact where it is missing)")
    ap.add_argument("--wps", type=float, default=0.30, help="seconds per word")
    ap.add_argument("--hold", type=float, default=0.15,
                    help="extra hold on the last word of a sentence")
    ap.add_argument("--hook-sec", type=float, default=1.9,
                    help="the first six words land inside this many seconds (0 disables)")
    ap.add_argument("--fit-shots", dest="fit", action="store_true", default=True)
    ap.add_argument("--no-fit-shots", dest="fit", action="store_false")
    ap.add_argument("--fit-to", type=float, default=None,
                    help="scale everything so the last word ends at this second")
    args = ap.parse_args()

    with open(args.plan) as fh:
        plan = json.load(fh)
    shots = plan["shots"]
    width = plan.get("width", 1080)
    height = plan.get("height", 1920)

    hook_n = 6 if args.hook_sec and len(shots[0]["text"].split()) >= 6 else 0
    warnings, notes = [], []

    words = []
    cursor = 0.0
    for idx, shot in enumerate(shots):
        text = shot["text"].split()
        if not text:
            continue
        t0 = shot["start"] if args.anchor == "shot" else cursor
        dur = shot["end"] - shot["start"]
        block = layout_block(text, t0, args.wps, args.hold,
                             hook_n if idx == 0 else 0, args.hook_sec)
        if args.anchor == "shot" and args.fit:
            over = block[-1]["e"] - shot["end"]
            if over > 1e-6:
                k = squeeze(block, t0, dur, hook_n if idx == 0 else 0)
                notes.append(
                    "shot %s: %d words in %.1fs overran by %.2fs -> squeezed to "
                    "%.3fs per word (trim a word or lengthen the shot)"
                    % (shot.get("n"), len(text), dur, over, args.wps * k))
            elif block[-1]["e"] > shot["end"] + 0.001:
                pass
        words.extend(block)
        cursor = block[-1]["e"]

    if args.fit_to:
        if args.anchor == "shot":
            warnings.append("--fit-to with --anchor shot pulls words off their "
                            "shot starts; use --anchor flow when the voice sets the clock")
        span = max(w["e"] for w in words)
        k = args.fit_to / span
        for w in words:
            w["s"] = w["s"] * k
            w["e"] = w["e"] * k
        notes.append("all times scaled by %.4f to end at %.2fs (%.3f s per word)"
                     % (k, args.fit_to, args.wps * k))

    for w in words:
        w["s"], w["e"] = round(w["s"], 3), round(w["e"], 3)
    words.sort(key=lambda w: w["s"])

    groups = group(words)
    for g in groups:
        if len(g) > 2:
            warnings.append("group longer than two words: %r" % [w["w"] for w in g])

    # overlapping captions mean two events fight for the same frame
    for a, b in zip(groups, groups[1:]):
        if a[-1]["e"] > b[0]["s"] + 0.001:
            warnings.append("caption overlap at %.2fs (%r / %r)"
                            % (b[0]["s"], " ".join(w["w"] for w in a),
                               " ".join(w["w"] for w in b)))

    style = STYLE.replace("Arial Black", args.font, 1)
    lines = [HEADER.format(w=width, h=height, style=style)]
    for g in groups:
        start, end = g[0]["s"], g[-1]["e"]
        if end - start < 0.1:
            end = start + 0.1
        lines.append("Dialogue: 0,%s,%s,Cap,,0,0,0,,%s"
                     % (ass_time(start), ass_time(end),
                        " ".join(w["w"] for w in g)))
    with open(args.ass, "w") as fh:
        fh.write("\n".join(lines) + "\n")

    if args.timings:
        with open(args.timings, "w") as fh:
            json.dump([{k: w[k] for k in ("w", "s", "e")} for w in words],
                      fh, indent=1)

    span = words[-1]["e"] - words[0]["s"]
    print("words %d   groups %d   first %.2fs   last %.2fs"
          % (len(words), len(groups), words[0]["s"], words[-1]["e"]))
    print("grid %.2fs per word = %.2f words/s   (measured band 3.0-4.0 words/s)"
          % (args.wps, 1.0 / args.wps))
    print("on screen %.2f words/s counting the gaps between shots"
          % (len(words) / span if span else 0))
    print("length %.2fs   (floor 60.0s; the story sets the rest)" % words[-1]["e"])
    if words[-1]["e"] < 60.0:
        print("WARN: %.2fs is under the 60 s floor" % words[-1]["e"])
    if hook_n:
        print("hook: first six words end at %.2fs (target <= 1.90s)"
              % words[5]["e"])
    for n in notes:
        print("NOTE: " + n)
    for w in warnings:
        print("WARN: " + w)
    print("wrote %s%s" % (args.ass, " and " + args.timings if args.timings else ""))


if __name__ == "__main__":
    main()
```

---

## Script: `scripts/check_episode.py`

```python
#!/usr/bin/env python3
"""Measure a finished "in this town" short against the numbers in the teardown.

It measures the file, not the plan: duration, frame size, cut count and shot
lengths, mean brightness, loudness, and (when you pass the caption files) the
caption cadence, the words on screen, the hook timing, and whether the cuts
land on word boundaries.

Cut detection is a frame-difference heuristic, not a scene analyser: it
compares consecutive RGB frames at 10 fps on a 32x18 copy. A cut between two
shots from the same place can slip under the threshold, so treat the count as
a floor and raise --min-diff if you get false cuts.

Requires ffmpeg and ffprobe on PATH.

It also runs the pre-render gate: pass --plan and --previz and it checks that
the stills strip exists and covers every shot, before any full render is paid
for (references/previz.md).

Usage
  python3 scripts/check_episode.py --video out/episode.mp4 \
      --ass out/captions.ass --timings out/word-timings.json

  # the previz gate, before the render
  python3 scripts/check_episode.py --plan my-episode.json --previz out/previz

Exit code 0 when nothing FAILs, 1 when something does.
"""
import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys

PASS, WARN, FAIL = "PASS", "WARN", "FAIL"


def run(cmd):
    """Run a command, return the completed process (stdout and stderr as bytes)."""
    return subprocess.run(cmd, capture_output=True)


def need(tool):
    if not shutil.which(tool):
        sys.exit("missing %s on PATH" % tool)


def probe(path):
    raw = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,width,height,r_frame_rate",
               "-of", "json", path]).stdout
    data = json.loads(raw.decode())
    info = {"duration": float(data["format"]["duration"])}
    for s in data["streams"]:
        if s["codec_type"] == "video" and "width" not in info:
            info["width"], info["height"] = s["width"], s["height"]
            num, _, den = s["r_frame_rate"].partition("/")
            info["fps"] = float(num) / float(den or 1)
        if s["codec_type"] == "audio":
            info["audio"] = True
    return info


def frame_diffs(path, fps=10, w=32, h=18):
    """Mean absolute frame-to-frame difference over RGB, 0-1, sampled at `fps`."""
    data = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-an",
                "-vf", "scale=%d:%d,format=rgb24,fps=%d" % (w, h, fps),
                "-f", "rawvideo", "-"]).stdout
    n = w * h * 3
    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
    out, prev = [], None
    for idx, fr in enumerate(frames):
        if prev is not None:
            d = sum(abs(a - b) for a, b in zip(fr, prev)) / (n * 255.0)
            out.append((idx / float(fps), d))
        prev = fr
    return out


def find_cuts(diffs, min_diff, k, min_gap):
    vals = [d for _, d in diffs]
    med = statistics.median(vals) if vals else 0.0
    thr = max(min_diff, k * med)
    cuts = []
    for t, d in diffs:
        if d < thr:
            continue
        if cuts and t - cuts[-1][0] < min_gap:
            if d > cuts[-1][1]:
                cuts[-1] = (t, d)
        else:
            cuts.append((t, d))
    return [t for t, _ in cuts], thr, med


def brightness(path):
    raw = run(["ffmpeg", "-hide_banner", "-i", path, "-vf",
               "scale=160:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
               "-f", "null", "-"]).stderr.decode(errors="replace")
    vals = [float(v) for v in re.findall(r"YAVG=([0-9.]+)", raw)]
    return sum(vals) / len(vals) if vals else None


def loudness(path):
    raw = run(["ffmpeg", "-hide_banner", "-i", path, "-af",
               "loudnorm=print_format=summary", "-f", "null", "-"]).stderr.decode(errors="replace")
    m = re.search(r"Input Integrated:\s*(-?[0-9.]+)\s*LUFS", raw)
    return float(m.group(1)) if m else None


def clock(s):
    h, m, sec = s.strip().split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)


def read_ass(path):
    events = []
    with open(path, errors="replace") as fh:
        for line in fh:
            if not line.startswith("Dialogue:"):
                continue
            parts = line.split(",", 9)
            if len(parts) < 10:
                continue
            events.append({"start": clock(parts[1]), "end": clock(parts[2]),
                           "text": parts[9].strip()})
    return events


def verdict(value, lo, hi):
    if value is None:
        return WARN
    if value < lo or value > hi:
        return FAIL
    return PASS


def still_times(shot):
    """The previz interval rule, the same one scripts/previz.py uses.

    One still 0.1 s into the shot; a second at the midpoint when the shot runs
    longer than 2.5 s; and stills every 2.5 s instead when it runs past 5 s.
    """
    start, end = shot["start"], shot["end"]
    dur = end - start
    if dur > 5.0:
        t, out = start + 0.1, []
        while t <= end - 0.05:
            out.append(round(t, 3))
            t += 2.5
        return out
    if dur > 2.5:
        return [round(start + 0.1, 3), round(start + dur / 2.0, 3)]
    return [round(start + 0.1, 3)]


def image_size(path):
    """Width and height of an image, or None when ffprobe cannot read it."""
    res = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
               "-show_entries", "stream=width,height", "-of", "csv=p=0", path])
    if res.returncode != 0:
        return None
    lines = res.stdout.decode(errors="replace").strip().splitlines()
    if not lines:
        return None
    try:
        w, h = lines[0].split(",")[:2]
        return int(w), int(h)
    except ValueError:
        return None


def check_previz(add, args):
    """The pre-render gate: the strip exists and covers every shot."""
    directory = args.previz or "out/previz"
    sheet_path = None
    for name in ("contact-sheet.jpg", "contact-sheet.png"):
        candidate = os.path.join(directory, name)
        if os.path.exists(candidate):
            sheet_path = candidate
            break
    stills = []
    if os.path.isdir(directory):
        stills = sorted(f for f in os.listdir(directory) if f.startswith("shot"))

    if not args.plan:
        if sheet_path:
            add("previz strip", "%s, %d stills (coverage not checked: pass "
                "--plan)" % (sheet_path, len(stills)), PASS,
                "one still per shot, every 2.5s, plus a contact sheet")
        else:
            add("previz strip", "none at %s" % directory, WARN,
                "the previz stage runs before the full render (references/previz.md)")
        return

    with open(args.plan) as fh:
        plan = json.load(fh)
    shots = sorted(plan.get("shots") or [], key=lambda s: s["start"])
    if not shots:
        add("previz strip", "the plan has no shots", FAIL, "a plan with shots")
        return

    missing, expected = [], 0
    for shot in shots:
        times = still_times(shot)
        expected += len(times)
        for k in range(1, len(times) + 1):
            name = "shot%02d_%02d.png" % (shot["n"], k)
            if name not in stills:
                missing.append(name)
    if missing:
        add("previz stills", "%d of %d present, %d missing (first: %s)"
            % (expected - len(missing), expected, len(missing), missing[0]), FAIL,
            "0.1s into each shot, plus the midpoint for shots over 2.5s")
    else:
        add("previz stills", "%d of %d present for %d shots"
            % (expected, expected, len(shots)), PASS,
            "0.1s into each shot, plus the midpoint for shots over 2.5s")

    if sheet_path:
        size = image_size(sheet_path)
        add("previz contact sheet", "%s %s" % (sheet_path,
            "%dx%d" % size if size else "unreadable"),
            PASS if size else FAIL, "one image the whole strip can be scanned in")
    else:
        add("previz contact sheet", "none in %s" % directory, FAIL,
            "build it with scripts/previz.py --sheet %s" % directory)

    bad = [f for f in stills if image_size(os.path.join(directory, f)) is None]
    add("previz stills readable", "%d of %d" % (len(stills) - len(bad), len(stills)),
        PASS if not bad else FAIL,
        "every still opens as an image (first bad: %s)"
        % (bad[0] if bad else "none"))


def report(rows, extra=None):
    """Print the check table and return the exit code."""
    width = max(len(r[0]) for r in rows) if rows else 4
    print("%-*s  %-46s  %-4s  %s" % (width, "check", "measured", "", "target"))
    print("-" * (width + 80))
    for name, measured, status, target in rows:
        print("%-*s  %-46s  %-4s  %s" % (width, name, measured, status, target))
    fails = [r for r in rows if r[2] == FAIL]
    warns = [r for r in rows if r[2] == WARN]
    print("\n%d checks: %d pass, %d warn, %d fail"
          % (len(rows), len(rows) - len(fails) - len(warns), len(warns), len(fails)))
    if extra:
        for k, v in extra.items():
            print("%s: %s" % (k, v))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", default=None,
                    help="the finished episode; omit to run the previz gate only")
    ap.add_argument("--plan", default=None,
                    help="the episode plan JSON, for the previz coverage check")
    ap.add_argument("--previz", default=None,
                    help="the folder of previz stills and contact-sheet.jpg "
                         "(default: out/previz)")
    ap.add_argument("--ass", default=None, help="the burned caption file")
    ap.add_argument("--timings", default=None, help="word-timings JSON from captions_ass.py")
    ap.add_argument("--min-diff", type=float, default=0.06,
                    help="frame-difference floor for a cut (0-1, default 0.06)")
    ap.add_argument("--gap", type=float, default=0.5,
                    help="minimum seconds between two cuts (default 0.5)")
    ap.add_argument("--json", dest="json_out", default=None)
    args = ap.parse_args()

    need("ffmpeg")
    need("ffprobe")

    rows = []

    def add(name, measured, status, target):
        rows.append((name, measured, status, target))

    if not args.video:
        if not args.plan:
            sys.exit("give --video to measure an episode, or --plan (with "
                     "--previz) to run the previz gate")
        check_previz(add, args)
        return report(rows)

    info = probe(args.video)
    diffs = frame_diffs(args.video)
    cut_times, thr, med = find_cuts(diffs, args.min_diff, 3.0, args.gap)
    shot_len = [b - a for a, b in zip([0.0] + cut_times,
                                      cut_times + [info["duration"]])]
    dur = info["duration"]
    add("duration", "%.1fs" % dur, PASS if dur >= 60.0 else FAIL,
        "60s floor (the only duration rule); the story sets the length")
    add("resolution", "%dx%d" % (info["width"], info["height"]),
        PASS if (info["width"], info["height"]) == (1080, 1920) else FAIL,
        "1080x1920")
    add("frame rate", "%.2f" % info.get("fps", 0),
        PASS if abs(info.get("fps", 0) - 30) < 0.5 else WARN, "30")
    add("shots detected", "%d" % len(shot_len), PASS,
        "info only: whatever the beats need (26 in the worked example)")
    med_shot = statistics.median(shot_len)
    add("median shot length", "%.2fs" % med_shot, PASS,
        "info only: the winners' median is 2.5s, not a target")
    add("shortest shot", "%.2fs" % min(shot_len),
        PASS if min(shot_len) >= 0.65 else WARN, ">=0.7s (measured floor)")
    rate = len(cut_times) / (dur / 60.0)
    add("cuts per minute", "%.1f" % rate, PASS,
        "info only: the winners sit at 22.2")
    first = cut_times[0] if cut_times else None
    add("first cut", "%.2fs" % first if first else "none", PASS,
        "info only: the winners' median is 2.5s")
    add("longest shot", "%.2fs" % max(shot_len),
        PASS if max(shot_len) <= 4.0 else WARN, "<=4s except the final hold")
    add("cut detector", "floor %.2f, used %.2f (median frame diff %.3f)"
        % (args.min_diff, thr, med), PASS, "raise --min-diff if false cuts appear")

    bright = brightness(args.video)
    add("mean brightness", "%.0f/255" % bright if bright else "n/a",
        verdict(bright, 110, 150), "110-150 of 255")
    if info.get("audio"):
        loud = loudness(args.video)
        add("loudness", "%.1f LUFS" % loud if loud is not None else "n/a",
            verdict(loud, -16.5, -13.5), "-14 to -16 LUFS")
    else:
        add("loudness", "no audio stream", WARN, "-14 to -16 LUFS")

    boundaries = []
    last_caption_end = None
    if args.timings:
        with open(args.timings) as fh:
            timings = json.load(fh)
        boundaries = [t for w in timings for t in (w["s"], w["e"])]
        last_caption_end = timings[-1]["e"]
        if len(timings) >= 6:
            hook = timings[5]["e"]
            add("hook", "6 words end %.2fs" % hook,
                PASS if hook <= 1.95 else FAIL, "first 6 words inside 1.9s")
        gaps = [b["s"] - a["s"] for a, b in zip(timings, timings[1:])
                if 0 < b["s"] - a["s"] <= 0.6]
        if gaps:
            cad = statistics.median(gaps)
            add("caption cadence", "%.2fs per word (%.2f words/s)" % (cad, 1 / cad),
                verdict(cad, 0.25, 0.40), "0.30s per word, 3.0-4.0 words/s")
        span = timings[-1]["e"] - timings[0]["s"]
        add("caption coverage", "%d words in %.1fs = %.2f words/s on average"
            % (len(timings), span, len(timings) / span if span else 0),
            PASS, "info only: silent beats lower this, the cadence is the target")
    if args.ass:
        events = read_ass(args.ass)
        if events:
            last_caption_end = events[-1]["end"]
            if not boundaries:
                boundaries = [t for e in events for t in (e["start"], e["end"])]
            mx = max(len(e["text"].split()) for e in events)
            add("words on screen", "max %d" % mx, PASS if mx <= 2 else FAIL, "1-2")
            add("first caption", "%.2fs" % events[0]["start"],
                PASS if events[0]["start"] <= 0.1 else WARN, "starts at 0.0s")
            overlap = sum(1 for a, b in zip(events, events[1:])
                          if a["end"] > b["start"] + 0.001)
            add("overlapping captions", "%d" % overlap,
                PASS if overlap == 0 else FAIL, "0")
    if boundaries and cut_times:
        tol = 0.12
        on = [c for c in cut_times if min(abs(c - b) for b in boundaries) <= tol]
        pct = 100.0 * len(on) / len(cut_times)
        add("cuts on a word boundary", "%.0f%% (%.2fs tolerance)" % (pct, tol),
            PASS if pct >= 90 else (WARN if pct >= 70 else FAIL), ">=90%")

    if last_caption_end is not None:
        tail = dur - last_caption_end
        add("final hold", "%.2fs after the last word" % tail,
            PASS if tail <= 1.0 else (WARN if tail <= 2.5 else FAIL),
            "<=1.0s (no freeze over 1s in the 50); a longer tail is a dead hold")
        add("captions inside the video",
            "last caption ends at %.2fs of %.2fs" % (last_caption_end, dur),
            PASS if last_caption_end <= dur + 0.05 else FAIL, "in sync with the file")

    check_previz(add, args)

    if args.json_out:
        with open(args.json_out, "w") as fh:
            json.dump({"video": args.video,
                       "rows": [{"check": n, "measured": m, "status": s,
                                 "target": t} for n, m, s, t in rows],
                       "cut_times": cut_times}, fh, indent=1)
    return report(rows)


if __name__ == "__main__":
    sys.exit(main())
```

---

## Script: `scripts/previz.py`

```python
#!/usr/bin/env python3
"""Pre-production for an "in this town" episode: the stills list, the count
sheet, and the contact sheet.

The stage this serves is in `references/previz.md`. The point is to see the
episode as stills before paying for a full render, so every still here is one
frame of the plan, at a time the plan already fixed.

The interval rule (one rule, used by this script and by `check_episode.py`)
  One still 0.1 s into every shot, so the frame the cut lands on is in the
  strip. A shot longer than 2.5 s gets a second still at its midpoint, so the
  action inside the shot is seen too. A shot longer than 5 s gets stills every
  2.5 s instead, so no stretch of the episode goes more than 2.5 s without one.
  Files are named shot<nn>_<kk>.png, zero-padded, in shot order, so a glob
  lists them in the order they play.

Usage
  python3 scripts/previz.py --plan my-episode.json
  python3 scripts/previz.py --plan my-episode.json --counts
  python3 scripts/previz.py --plan my-episode.json --sheet out/previz
  python3 scripts/previz.py --plan my-episode.json --counts --per-frame 0.5

  --counts        the count sheet: shots, characters, sets, props, transitions,
                  caption words, stills needed, and the render estimate
  --sheet DIR     build DIR/contact-sheet.jpg from the stills already in DIR
                  (needs ffmpeg; the stills must exist first)
  --per-frame S   seconds per frame on the machine that will render, for the
                  estimate. Without it the sheet prints the formula and the two
                  reference rates instead of a made-up number.

Exit code 0 when the plan resolves, 1 when it does not.
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys

FIRST = 0.1     # seconds into a shot before its first still
STEP = 2.5      # seconds between stills inside a shot
COLS = 6        # contact sheet columns
THUMB = 270     # contact sheet thumbnail width in pixels


def still_times(shot):
    """The sample times for one shot, by the interval rule."""
    start, end = shot["start"], shot["end"]
    dur = end - start
    if dur > 2 * STEP:
        t, out = start + FIRST, []
        while t <= end - 0.05:
            out.append(round(t, 3))
            t += STEP
        return out
    if dur > STEP:
        return [round(start + FIRST, 3), round(start + dur / 2.0, 3)]
    return [round(start + FIRST, 3)]


def still_name(n, k):
    return "shot%02d_%02d.png" % (n, k)


def load(path):
    with open(path) as fh:
        plan = json.load(fh)
    shots = plan.get("shots") or []
    if not shots:
        sys.exit("plan has no shots")
    for s in shots:
        if "start" not in s or "end" not in s or "n" not in s:
            sys.exit("shot %r needs n, start and end" % s)
        if s["end"] <= s["start"]:
            sys.exit("shot %s ends before it starts" % s["n"])
    return plan, sorted(shots, key=lambda s: s["start"])


def samples(plan, shots):
    total = 0
    print("still   time     shot  shot length")
    for s in shots:
        times = still_times(s)
        total += len(times)
        for k, t in enumerate(times, 1):
            print("%-8s %6.2fs  %4d  %.2fs" % (still_name(s["n"], k), t, s["n"],
                                               s["end"] - s["start"]))
    print("\n%d stills for %d shots (interval rule: 0.1s into each shot, then "
          "every %.1fs)" % (total, len(shots), STEP))
    return total


def counts(plan, shots, per_frame):
    places = []
    for s in shots:
        if s.get("place") and s["place"] not in places:
            places.append(s["place"])
    words = sum(len(s.get("text", "").split()) for s in shots)

    cast, cast_declared = [], False
    props, props_declared = [], False
    trans, trans_declared = {}, False
    for s in shots:
        if "cast" in s:
            cast_declared = True
            for c in s["cast"]:
                if c not in cast:
                    cast.append(c)
        if "props" in s:
            props_declared = True
            for p in s["props"]:
                if p not in props:
                    props.append(p)
        if "transition" in s:
            trans_declared = True
            t = s["transition"]
            trans[t] = trans.get(t, 0) + 1

    stills = sum(len(still_times(s)) for s in shots)
    fps = plan.get("fps", 30)
    end = max(s["end"] for s in shots)
    frames = int(math.ceil(end * fps))
    cuts = len(shots) - 1

    print("COUNT SHEET: %s" % plan.get("title", "(untitled)"))
    print("  length            %.2fs  (%d frames at %s fps)" % (end, frames, fps))
    print("  shots             %d  (%d cuts)" % (len(shots), cuts))
    print("  sets              %d  %s" % (len(places), ", ".join(places)))
    if cast_declared:
        print("  characters        %d  %s" % (len(cast), ", ".join(cast)))
    else:
        print("  characters        not declared: add a `cast` list to each shot "
              "(names only, one per character in frame)")
    if props_declared:
        print("  props             %d  %s" % (len(props), ", ".join(props)))
    else:
        print("  props             not declared: add a `props` list to each shot")
    if trans_declared:
        print("  transitions       %d  %s" % (cuts, ", ".join(
            "%s %d" % (k, v) for k, v in sorted(trans.items()))))
    else:
        print("  transitions       %d cuts, all hard (no `transition` keys "
              "declared: add one per shot to count the mix)" % cuts)
    print("  caption words     %d  (%.1fs at 0.30s per word)" % (words, words * 0.30))
    print("  stills to capture %d  by the interval rule" % stills)

    if per_frame:
        secs = frames * per_frame
        print("  render estimate   %d frames x %.2fs = %s  (at --per-frame %.2f)"
              % (frames, per_frame, hms(secs), per_frame))
    else:
        print("  render estimate   %d frames x your per-frame time. Pass "
              "--per-frame S to get a number." % frames)
        print("                    reference rates: Studio 0.3-0.9s per frame "
              "(measured, `render-bridge.md`); Blender 540x960 preview about "
              "0.2s per frame [unverified, their docstring]")
    print("  previz cost       %d stills, and in Studio a still is one capture "
          "(0.3-0.9s), so the whole strip is under a minute of capture"
          % stills)
    return {"shots": len(shots), "sets": len(places), "words": words,
            "stills": stills, "frames": frames}


def hms(secs):
    m, s = divmod(int(round(secs)), 60)
    h, m = divmod(m, 60)
    if h:
        return "%dh %dm" % (h, m)
    return "%dm %ds" % (m, s)


def sheet(directory, n_stills):
    """Tile the stills in `directory` into one contact sheet."""
    if not shutil.which("ffmpeg"):
        sys.exit("missing ffmpeg on PATH")
    stills = sorted(f for f in os.listdir(directory) if f.startswith("shot"))
    if not stills:
        sys.exit("no shot*.png stills in %s: capture them first" % directory)
    rows = int(math.ceil(len(stills) / float(COLS)))
    out = os.path.join(directory, "contact-sheet.jpg")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
           "-pattern_type", "glob", "-i", os.path.join(directory, "shot*.png"),
           "-vf", "scale=%d:-1,tile=%dx%d:padding=4:margin=4:color=white"
           % (THUMB, COLS, rows),
           "-frames:v", "1", out]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        sys.exit("ffmpeg failed: %s" % res.stderr.decode(errors="replace").strip())
    print("%d stills -> %s (%d x %d grid of %dpx thumbs)"
          % (len(stills), out, COLS, rows, THUMB))
    if n_stills and len(stills) != n_stills:
        print("NOTE: %d stills on disk against %d the plan calls for; the "
              "checker will say which are missing" % (len(stills), n_stills))


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True, help="the episode plan JSON")
    ap.add_argument("--counts", action="store_true", help="print the count sheet")
    ap.add_argument("--sheet", default=None,
                    help="build <DIR>/contact-sheet.jpg from the stills in DIR")
    ap.add_argument("--per-frame", type=float, default=None,
                    help="seconds per frame on the render machine, for the estimate")
    args = ap.parse_args()

    plan, shots = load(args.plan)
    total = samples(plan, shots)
    print()
    if args.counts or not args.sheet:
        counts(plan, shots, args.per_frame)
    if args.sheet:
        print()
        sheet(args.sheet, total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## Asset: `assets/beat-sheet-65s.json`

```json
{
  "title": "In this town, everybody runs at six. Except me.",
  "fps": 30,
  "width": 1080,
  "height": 1920,
  "duration": 65.0,
  "shots": [
    {"n": 1, "start": 0.0, "end": 2.5, "place": "Main street", "camera": "wide, ground level, low angle", "action": "the whole town runs past him while he stands still", "text": "Everybody runs at six. Except me."},
    {"n": 2, "start": 2.5, "end": 4.9, "place": "Main street", "camera": "close-up on his legs, ground level", "action": "he tries to move his leg, it does not move", "text": "I tried to run. My legs said no."},
    {"n": 3, "start": 4.9, "end": 7.3, "place": "His house", "camera": "medium, sitting on the chain-link fence, house behind", "action": "he watches the town from on top of the fence", "text": "So every evening I sit on the fence."},
    {"n": 4, "start": 7.3, "end": 9.7, "place": "His house", "camera": "wide, low, gate in the foreground", "action": "the whole town runs past his gate", "text": "The whole town runs past my gate."},
    {"n": 5, "start": 9.7, "end": 12.1, "place": "His house", "camera": "medium, mother and dog running past, she does not look", "action": "his mother runs by with the dog and does not look at him", "text": "Mom runs by with our dog, not looking."},
    {"n": 6, "start": 12.1, "end": 14.5, "place": "Brick store", "camera": "medium, lamp post in the foreground", "action": "the baker shuts the shop in the middle of a sale", "text": "The baker slams his shop shut mid-sale."},
    {"n": 7, "start": 14.5, "end": 16.9, "place": "Sports field", "camera": "wide, the scoreboard drops to zero", "action": "the field empties in a second", "text": "The scoreboard hits zero. The field empties."},
    {"n": 8, "start": 16.9, "end": 19.3, "place": "Sports field", "camera": "wide, low, grass level", "action": "one kid stays standing on the grass", "text": "Every night one kid stays on the grass."},
    {"n": 9, "start": 19.3, "end": 21.7, "place": "Sports field", "camera": "medium close, through the chain-link fence", "action": "the kid looks at him and waves", "text": "He can't run either. He just waves."},
    {"n": 10, "start": 21.7, "end": 24.1, "place": "Main street", "camera": "wide, empty street, low sun", "action": "6:01 and there is nobody in the street", "text": "At six-oh-one the street goes quiet."},
    {"n": 11, "start": 24.1, "end": 26.5, "place": "Main street", "camera": "wide, something appears at the end of the street, long shadow", "action": "a shape walks down the middle of the road", "text": "Then something walks down the main road."},
    {"n": 12, "start": 26.5, "end": 28.9, "place": "Main street", "camera": "close-up, no face", "action": "tall, slow, no face at all", "text": "Tall. Slow. It has no face at all."},
    {"n": 13, "start": 28.9, "end": 31.6, "place": "Brick store", "camera": "medium, it walks along the closed doors and stops at each", "action": "it stops at every locked door", "text": "It stops at every door that is locked."},
    {"n": 14, "start": 31.6, "end": 34.0, "place": "Main street", "camera": "medium, behind someone running", "action": "it follows only the people who run", "text": "It only follows the people who run."},
    {"n": 15, "start": 34.0, "end": 36.7, "place": "His house", "camera": "wide, low, the gate opens", "action": "the hero opens the gate and walks out", "text": "So I opened my gate and walked out."},
    {"n": 16, "start": 36.7, "end": 39.1, "place": "Main street", "camera": "close-up, it turns toward him", "action": "it stops and looks right at him", "text": "It stopped. It looked right at me."},
    {"n": 17, "start": 39.1, "end": 41.5, "place": "Main street", "camera": "medium, walking behind him, slow drift", "action": "it turns and follows him home", "text": "Then it turned and followed me home."},
    {"n": 18, "start": 41.5, "end": 44.2, "place": "His house", "camera": "medium, both on the porch, warm light", "action": "it sits down next to him", "text": "I sat on the porch. It sat too."},
    {"n": 19, "start": 44.2, "end": 46.6, "place": "His house", "camera": "medium close, mother standing at the gate", "action": "she sees it and freezes", "text": "Mom came back at seven. She froze."},
    {"n": 20, "start": 46.6, "end": 49.3, "place": "His house", "camera": "close-up, the dog licks its hand", "action": "the dog licks its hand and it does not move", "text": "The dog licked its hand. It didn't move."},
    {"n": 21, "start": 49.3, "end": 52.0, "place": "Main street", "camera": "overhead at 75 degrees, the street full of people standing", "action": "the whole town stands still and waits", "text": "Next evening nobody in town ran at six."},
    {"n": 22, "start": 52.0, "end": 54.7, "place": "Brick store", "camera": "medium, the crowd standing in the middle of the street", "action": "they stand in the street and wait", "text": "They stood on the street and just waited."},
    {"n": 23, "start": 54.7, "end": 57.1, "place": "Main street", "camera": "wide, the two of them walking out together at 6:01", "action": "it walks out with him", "text": "At six-oh-one it walked out with me."},
    {"n": 24, "start": 57.1, "end": 59.8, "place": "Sports field", "camera": "overhead, everyone running at seven", "action": "the rule has changed, the town runs at seven", "text": "Now the town runs at seven. With it."},
    {"n": 25, "start": 59.8, "end": 62.5, "place": "Main street", "camera": "medium, he walks alone while people pass him", "action": "he is the only one still walking", "text": "And I'm the only one who still walks."},
    {"n": 26, "start": 62.5, "end": 65.0, "place": "Main street", "camera": "close-up on his face, neutral to smiling (state swap)", "action": "his face swaps from neutral to smiling", "text": "Except me. Still except me."}
  ]
}
```

---

## Not bundled: the research files

These live in `research/` in the folder, not in this file:

- `research/partD_full_sample_analysis.pdf` the final study
- `research/full_sample.csv` the 29 rows behind it
- `research/partB_low_view_group.pdf` and `research/partC_shots_and_frames.pdf` earlier passes, superseded
- `research/montage_winners_30s.jpg` and `research/montage_low_view_30s.jpg` frame montages, 2 frames per second

`references/research.md` summarises them and cites them by path.

---

## Not bundled: the cast

These are in the folder, not in this file. Import one with `rbx_import.import_avatar("assets/avatars_classic/<name>")`.

- `assets/avatars_classic/ben/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/ben.json`
- `assets/avatars_classic/dad/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/dad.json`
- `assets/avatars_classic/dad_rain/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/dad_rain.json`
- `assets/avatars_classic/dex/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/dex.json`
- `assets/avatars_classic/doctor/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/doctor.json`
- `assets/avatars_classic/doctor_suit/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/doctor_suit.json`
- `assets/avatars_classic/fogg/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/fogg.json`
- `assets/avatars_classic/gary/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/gary.json`
- `assets/avatars_classic/grandma/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/grandma.json`
- `assets/avatars_classic/holly/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/holly.json`
- `assets/avatars_classic/ivy/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/ivy.json`
- `assets/avatars_classic/jax/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/jax.json`
- `assets/avatars_classic/kai/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/kai.json`
- `assets/avatars_classic/lily/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/lily.json`
- `assets/avatars_classic/lunchlady/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/lunchlady.json`
- `assets/avatars_classic/mayor/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/mayor.json`
- `assets/avatars_classic/mia/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/mia.json`
- `assets/avatars_classic/milo/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/milo.json`
- `assets/avatars_classic/mom/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/mom.json`
- `assets/avatars_classic/mrsclaus/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/mrsclaus.json`
- `assets/avatars_classic/nora/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/nora.json`
- `assets/avatars_classic/pip/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/pip.json`
- `assets/avatars_classic/pizza_guy/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/pizza_guy.json`
- `assets/avatars_classic/principal/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/principal.json`
- `assets/avatars_classic/red/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/red.json`
- `assets/avatars_classic/remy/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/remy.json`
- `assets/avatars_classic/rosa/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/rosa.json`
- `assets/avatars_classic/santa/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/santa.json`
- `assets/avatars_classic/skye/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/skye.json`
- `assets/avatars_classic/teacher/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/teacher.json`
- `assets/avatars_classic/tess/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/tess.json`
- `assets/avatars_classic/theo/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/theo.json`
- `assets/avatars_classic/zoe/` (avatar.json, body.png, face.png, accessories) and `assets/recipes/zoe.json`
