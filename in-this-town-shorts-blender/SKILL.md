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

**Routing:** For original cinematic block-character drama, live facial acting, fantasy environments, or provider-neutral GLB intake, use the sibling `animation-studio/SKILL.md` instead. This legacy edition remains specific to its measured genre.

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
