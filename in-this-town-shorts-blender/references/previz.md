# Pre-production: see the episode as stills before you pay for the render

A full render is expensive. In Blender a final pass is 32 samples at 1080x1920 with three segments in parallel, and nobody has published a number for it; a preview still at 540x960 and 8 samples is about 0.2 s per frame (their docstring, unverified). So the whole episode is looked at as stills first, and the full render starts only after the strip is approved.

This stage produces five things and one gate:

1. a **character sheet** of the characters this episode uses,
2. a **look and set test**, one still per set and per look preset,
3. a **frame strip**, one still per shot plus a mid-shot still for the long ones, on one contact sheet,
4. a **count sheet**, the scale of the job in numbers,
5. a **gate**: no full render until the strip is approved.

Everything lands in `out/previz/`.

## Where it sits in the flow

After the plan resolves (`plan.json` with shots, places, cast, beats) and before the first full render. In this edition it runs before the render loop in `render-bridge.md` §6, and the loop's own empty-frame scan and segment sheets come after it, not instead of it. Nothing about the plan changes here: previz measures the plan, it does not rewrite it.

## 1. The character sheet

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

## 2. The look and set test

One still per set the episode uses, at the time of day the plan gives it, and one per look preset if the edition has presets. This is where the grade is settled, and it is the only part of previz that should run at final quality: a grade judged on a preview render is judged on the wrong pixels.

- **Sets.** Pose the widest shot in each place. Look for the place the line names being on screen: the main street with its double markings, the brick store front, the field with the scoreboard. If the widest shot does not read as that place, no closer shot will.
- **Grade.** Check the mean brightness against the QA band (110-150 of 255, `qa.md`), and check that the sky, the grass and the brick are the flat saturated colours the format uses. One still per look, at final settings, is 3 to 5 frames of cost and settles the whole episode.
- **Depth of field.** This edition blurs by shot size (0 px on a wide, ~3 px on a medium, ~6 px on a close-up at 540 wide by day). The set still and one close-up still are where you check that the blur matches the shot size and that the hero's face is in focus.
- **Dusk.** If the turn is at dusk, one still at dusk and one at daylight from the same place: the pair is what tells you whether the turn will read as a change of light or as a mistake.

Output: `out/previz/set-<place>.png` and `out/previz/look-<preset>.png`.

## 3. The frame strip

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
# one still: a single-frame range, preview settings, 8 samples
blender -b --python render.py -- bake.json out/previz/frames \
    --res 540x960 --samples 8 --quality preview --frames 601-601

# or sweep the whole episode cheaply and copy the sample frames out of frames/
blender -b --python render.py -- bake.json out/previz/frames \
    --res 540x960 --samples 8 --quality preview --frames 1-1950
```

`auto` picks preview by itself below 32 samples or below 1080 wide, and `--frames a-b` is the partial render the loop already supports; one frame is a valid range. If your wrapper rejects a single-frame range, sweep the episode at preview quality and copy the sample frames out of `frames/` by number (`frames/0601.png` for 20.03 s at 30 fps).

**The contact sheet.** One command, and it is the artefact the gate looks at:

```bash
python3 scripts/previz.py --plan my-episode.json --sheet out/previz
```

It tiles the stills into `out/previz/contact-sheet.jpg`, six across, as many rows as needed, 270 px thumbs, in play order. The Blender loop's own `sheet_NN.jpg` files are segment sheets for the finished render; this one exists before anything is rendered.

## 4. The count sheet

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

## 5. The gate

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

## What the strip cannot catch

- **Motion.** Whether a move reads, whether a whip lands, whether a punch-in is too fast. A still is one frame of a move.
- **Timing.** The cut rhythm and the caption cadence only exist in time. That is what `check_episode.py` measures on the finished file.
- **Sound.** Sync, loudness, the beat after the hook. `audio.md`.
- **A pose that only works in motion**, and any effect that is a function of time.
- **The grade at preview settings in Blender.** Preview skips part of the light path; that is why the look test runs at final settings on a handful of frames.
