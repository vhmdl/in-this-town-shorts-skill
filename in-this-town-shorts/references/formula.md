# The formula, with its numbers

Everything here is measured from 50 videos in the "in this town" format (22 accounts, 10,783 frames at 2 frames per second, roughly 90 minutes of video), plus word-level audio from the top 10 (1,043 s of speech, about 2,700 words). Figures marked [M] are measured. Figures marked [I] are inference and are named as such.

The 50 videos were sampled from the most-viewed end of the format. Views are read off the profile grid, so they are rounded (105.6M, not an exact count). Nothing here is a claim about what makes a video go viral.

## Duration is the one number that separates the top from the rest

| Measure | Top 10 | The other 40 |
| --- | --- | --- |
| Median duration | 76 s | 112 s |
| Median cuts per minute | 21.8 | 22.5 |
| Median first cut | 2.8 s | 2.5 s |
| Median brightness | 130/255 | 129/255 |
| Median saturation | 39% | 43% |

[M] Across all 50: median duration 108 s, range 62-314 s. Videos under 70 s have a median of 12.2M views; videos between 100 and 140 s have 7.6M. The correlation between duration and views is negative, -0.24.

The rhythm and the lighting are the same in both halves. The length is not. [I] A shorter video collects the same number of taps over a shorter distance, so completion rate rises. The data supports that reading from three angles (median, duration bands, negative correlation) without proving it.

**Rule:** target 62-68 s, and 65 s is the template. Anything over 90 s is outside the band where the short videos in the sample sit. Do not go under 62 s to chase the number: below that there is no room for the structure in `hooks.md`.

## Cuts

- [M] 22.2 cuts per minute (p10 17.8, p90 26.0). That is one shot every ~2.7 s.
- [M] Shot length: median 2.5 s, p10 1.5 s, p90 4.0 s. No shot longer than about 8 s in any video of the sample.
- [M] High-resolution measurement (0.1 s) on the top video: shots between 0.7 s and 2.8 s.
- [M] First cut: median 2.5 s. 22 of 50 videos (44%) cut inside the first 2 s, 41 of 50 (82%) inside the first 4 s.
- [M] Hard cuts dominate by a wide margin. Every cut checked by eye was a straight cut, no dissolve.
- [M] Whip pan with motion blur exists, at most as a transition. Punch-in exists as a sudden zoom inside the same scene. No evidence of made effect transitions (glitch, zoom blur).
- [M] No freeze longer than 1 s in any of the 50.

**Rhythm:** [M] 3.74 cuts per 10 s across the 50. Counting in-shot motion (zoom, shake, an element entering) the total rises to 12.2 events per 10 s. The top 10 sit at 12.7, so there is no real difference.

[M] Per-10-second cut map for the top 10 is flat: 3 to 5 cuts in every window from start to finish, no build-up and no slow-down. The last window is the calmest in almost every video (0 to 2 cuts), so the ending is left on a longer shot to close the sentence.

## The hook

- [M] The first six words land inside the first 1.9 s.
- [M] The formula is a general rule about everybody plus an exception that is the narrator.
- [M] After the hook, the top video holds a single stretched sound-effect word ("HUSS") for 1.6 s as a beat before the story starts.
- [M] The longest pause in that video (1.08 s) sits exactly there, right after the hook line.

See `hooks.md` for the ten transcribed opening lines.

## Speech

- [M] Speech rate 3.3 to 3.6 words per second (top 10 range 2.67 to 4.49, median 3.38).
- [M] Speech is nearly continuous: only 6% to 16% of word boundaries have a silence longer than 0.25 s. Median pause 0.32 to 0.44 s.
- [M] Pauses do not sit on cuts. The median distance from a pause to the nearest cut is 0.58 to 0.68 s, so the edit cuts in the middle of speech. Cuts follow the caption and the visual rhythm, not the voice.
- [M] The caption rate matches the speech rate, which means the caption is not a summary of the narration. It is the narration, word for word.
- [M] Volume changes sharply at cuts (the ratio after/before runs 0.10 to 3.11, median 0.77 and 0.65), and 9-10% of the time is near silent. Each shot carries its own sound element.

## Captions

- [M] Word by word, 3 to 4 words per second (180 to 240 words per minute). A word stays about 0.30 s.
- [M] One or two words on screen at a time. Never three.
- [M] White bold with a black outline, bottom third, centred in the frame.
- [M] Cuts land on word boundaries, not in the middle of a word: the last word of a sentence completes, then the cut, then a new line. [I] The cuts are edited on the caption track.
- [M] The whole story is in the caption. The image carries the place, the caption carries the story, and a deaf viewer misses nothing.

Full spec and the ASS style: `captions.md`.

## Picture

**Light.** [M] Median brightness 129/255. Only 9 of 50 videos sit below 95 (dark). Daylight is the rule, night is the exception. Saturation around 42%.

- Daylight palette: high-saturation blue sky, plain green grass, orange and red brick, grey asphalt with white and yellow lane markings. Flat colours, no complex gradients.
- Evening palette, for the turn only: low warm orange on the horizon, long shadows, visible light shafts indoors while detail stays readable.

**Why it reads as Roblox and not as generic 3D.** [M] Blocky shapes with sharp edges and no bevel, flat materials with no normal maps, lighting with no realistic reflections, flat single-colour sky, big-headed character with cylindrical limbs. No real depth of field; blur appears only as motion blur on fast movement.

**Characters.** [M] Head large against the body (about 1:2.5), cylindrical or cubic limbs, no visible joints, hands often undefined. Face: two black dot eyes, a line or simple shape for a mouth. Three states only: neutral, sad (slanted eyebrows), smiling. Transitions between states are instant swaps, not rigging. One distinguishing clothing item per character (a blue police cap with a gold star, a white tank top, a red headband, a school uniform), which is what makes the character readable in a wide shot. 1 to 3 recurring characters per story. Crowds of 10+ only in street and field shots. The same character keeps the same clothes and colours across shots and across videos on the same account; between accounts the characters differ completely while the visual vocabulary stays the same. Some accounts burn the @handle in the middle of the frame.

**Camera.** [M] Close-ups at eye level or slightly below, background still readable, no bokeh. Wides very low, at ground or water level. Overhead or top-down at 60 to 90 degrees for crowds. A foreground obstacle in most shots (chain-link fence, a head at the frame edge, a lamp post); this is the strongest signal that the shot is framed rather than an overview. Slow drift inside a shot, never random handheld. Fast movement only as a transition.

**Town vocabulary.** [M] Every account builds the same town from the same parts: main road with double lane markings and sidewalks, detached houses with a lawn and a fence, a brick store with a glass front, a chain-link fence, a forest with a waterfall, a sports field with a scoreboard, and interiors (kitchen with a microwave, bedroom, living room). Accounts differ in their assets, not in their layout: straight streets, low angles. [I] That is why the place is familiar from the first second.

## Structure

[M] From the four videos with full transcripts: a general rule, then three specific cases, then an exception or a turn, then a close that repeats the opening sentence. There is no plot in the usual sense: a list that escalates and then breaks.

- Sentences are 3 to 7 words, then a cut.
- The ending closes the opening: the character who was excluded at the start either gets what the group got, or is left alone.
- [M] Numbered parts (part 1, part 2) and accounts that bring the same character back in consecutive episodes, which is why single accounts carry several videos above 13M in the sample.
- [I] Plant one detail in the first 15 s that pays off in the last 10 s.

## What the numbers do not claim

- Views are rounded and the sample came from the most-viewed end, so no causal claim about length and reach.
- Cut detection at 2 frames per second cannot see a shot shorter than about 1 s, and cannot tell a hard cut from a fast camera move. Effect names (punch-in, sticker pop, shake, freeze) need at least 10 frames per second, which was run on one video only.
- Locations were not counted, only cuts. "How long it stays in one place" would need a manual scene definition per video.
- The audio pass measured the voice, not the music or the effects: the loudness envelope cannot separate narration, music and sound effects.
- The frames prove the style, not the tool. One YouTube lesson in the niche builds episodes with a mix of Claude and Blender rather than Roblox itself, so nothing here says which engine a given video used.
