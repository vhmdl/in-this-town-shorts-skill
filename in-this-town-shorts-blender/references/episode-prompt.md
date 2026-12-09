# The episode prompt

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
