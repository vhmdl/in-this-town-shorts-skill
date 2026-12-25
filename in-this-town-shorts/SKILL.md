---
name: in-this-town-shorts
description: >-
  Make a vertical (9:16) narrated Roblox story short in the measured "in this town" format: the story sets the length with a 60 s floor, about 26 beats at a measured 2.5 s median shot, a six-word hook inside 1.9 s, word-timed captions at 0.30 s per word, daylight Roblox town sets. Use when writing, storyboarding, voicing, captioning, rendering or QA-checking one of these videos, or when someone asks for a Roblox story short, an "in this town" episode, a part 1 / part 2 TikTok story, a beat sheet, or a caption file for one.
license: MIT
compatibility: any agent that reads SKILL.md (opencode, Claude Code, Codex); the scripts need python3, ffmpeg and ffprobe
metadata:
  audience: short-form video creators
  workflow: roblox-studio
---

# In-this-town story shorts

**Routing:** For original cinematic block-character drama, live facial acting, fantasy environments, or provider-neutral GLB intake, use the sibling `animation-studio/SKILL.md` instead. This legacy edition remains specific to its measured genre.

One vertical (9:16) narrated Roblox story short, built to numbers measured from 50 videos in this format (22 accounts, 10,783 frames at 2 per second, word-level audio from the top 10). Every number in the references is measured unless it says otherwise. If the hook is not "In this town", these numbers are the wrong ruler.

## The ten non-negotiables

1. **The story sets the length, with one floor: 60 s.** Build the beats the story needs (26 in the worked example, which lands at 65 s); nothing else about length is fixed. No shot under **0.7 s**, none over **4 s** except the final hold. The floor is the only duration rule because it is the only duration fact with evidence behind it: in a 382-video pool, 8 videos sit at 50-60 s against 37 at 60-70 s, a **4.6x step across the minute** (`formula.md`).
2. **Hard cuts carry the episode.** Whip, punch-in, fade and insert are the only other moves, each with a place and a frame count in the transition table in `formula.md`. No dissolve, no glitch, no zoom-blur.
3. **No depth of field**, and no blur except motion blur on a fast move.
4. The **first six words** land inside **1.9 s**, opening on "In this town".
5. The **last line closes the opening sentence**.
6. **Captions are the narration**: 1-2 words, **0.30 s per word**, white bold with a black outline, bottom third, centred.
7. **Cuts land on word boundaries**; a caption never runs past a cut.
8. **Daylight default** (9 of 50 are dark), one colour world per place.
9. **1-3 recurring characters**, one signature item each, faces as discrete state swaps.
10. **Fixed town vocabulary**: main road with double markings, detached houses with fences, brick store, chain-link fence, forest with a waterfall, sports field with a scoreboard, three interiors.

Before the full render, see the episode as stills: `references/previz.md` has the character sheet, the look and set test, the frame strip, the count sheet and the gate. No full render starts until the strip is approved, and `scripts/check_episode.py --plan <plan> --previz out/previz` proves it covers every shot.

Then measure, do not assume: run `scripts/check_episode.py` on the finished file, and report a miss as measured rather than changing the plan quietly.

## References, read on demand

All paths are under `references/`.

| Need | Read |
| --- | --- |
| script, hook, turn, ending | `formula.md`, `hooks.md` |
| the beat sheet, the length it adds up to, where the transitions land | `beat-sheet.md`, `formula.md` |
| the stills stage before the render, and the gate | `previz.md` |
| voice, word times, mix, silence | `audio.md` |
| captions and the ASS style | `captions.md` |
| characters, faces, places, light | `cast-and-places.md` |
| Studio: MCP, render loop, known faults | `render-bridge.md` |
| the check before posting | `qa.md` |
| a fresh chat for a new episode | `episode-prompt.md` |
| what the study measured, what it withdrew, and what it cannot tell us | `research.md` |

The study itself sits in `research/` at the root of this repository: the final PDF, the 29-row CSV and two frame montages. `references/research.md` summarises them, names the claims they withdrew, and cites each file by path.

Scripts: `captions_ass.py` (plan in, word-timed `.ass` out), `check_episode.py` (measure a finished MP4), `bundle.py` (rebuild the single-file version).

## Provenance

December 2026 teardown of 50 videos plus word-level audio from the top 10. Render, cast and audio procedure imported from `laSenu/roblox-in-this-town` and `CocajolaOffical/town-story-engine`; our measurements stay authoritative, and every imported number that conflicts is listed at the end of the reference it came from. Inferences are marked [I].
