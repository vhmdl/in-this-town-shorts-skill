# The formula, with its numbers

Everything here is measured from 50 videos in the "in this town" format (22 accounts, 10,783 frames at 2 frames per second, roughly 90 minutes of video), plus word-level audio from the top 10 (1,043 s of speech, about 2,700 words). Figures marked [M] are measured. Figures marked [I] are inference and are named as such.

The 50 videos were sampled from the most-viewed end of the format. Views are read off the profile grid, so they are rounded (105.6M, not an exact count). Nothing here is a claim about what makes a video go viral.

## Duration: the story sets the length, and 60 s is the floor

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

## Cuts and transitions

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

### The transition table

Frame counts are at 30 fps, so 1 frame = 33 ms. [M] is measured in the corpus, [C] is craft convention the corpus cannot confirm at 2 frames per second, [I] is inference.

| Transition | When it is right | How long it takes | Where in the beat | Source |
| --- | --- | --- | --- | --- |
| **Hard cut** | the default: every cut, unless one of the four below earns its place | instant, one frame. Place it **1 frame (33 ms) before the stressed syllable starts**, so the new frame is already up when the syllable lands | everywhere; the escalation (beats 3-9) and the turn (10-14) are carried by hard cuts alone | [M] every cut by eye is straight, and cuts land on word boundaries in the middle of speech; [C] the one-frame lead |
| **Whip pan or blur** | the next place is far, or the energy has to jump: the outgoing shot needs a fast directional move, and the incoming shot continues in the same direction | the blurred stretch covers **4-6 frames (0.13-0.20 s)**; the fully smeared frames stay under 0.2 s or it reads as a mistake | out of the hook into the first case (2-3), or on a place change inside the escalation (3-9) | [M] whips exist, 26.0% of winner transitions against 22.8% low-view; [C] the frame count, because 2 fps cannot resolve a 0.2 s blur |
| **Zoom or speed ramp** (punch-in) | the line is the point and the frame must tighten on the same subject without cutting away | the size change completes in **2-3 frames (0.07-0.10 s)**: the measured punch-in is sudden, not a slow push. If you ramp, keep the acceleration under 0.2 s so it still reads as a punch | on the reveal word in the turn (10-14), or on the last word of a case in the escalation | [M] punch-ins exist as sudden zooms, 24.0% against 21.0%; [C] the ramp curve |
| **Fade** | the close, and only the close: the episode ends on a held beat instead of a cut | a dip to black over **6-9 frames (0.2-0.3 s)**, so it reads as a dip; the final fade can run 0.4-0.6 s because nothing follows it | into or on the last beat (26) | [M] fade share 5.2% against 3.0%, the last window is the calmest (0-2 cuts), no freeze over 1 s; [C] the durations |
| **Reaction or insert cut** | a line needs a listener's face or a detail to land: cut to it for one or two words, then back | never under **0.7 s** (the measured floor for any shot), so 0.7-1.0 s; leave on the next word boundary | after a case in the escalation, or on the mother's freeze in the choice (15-20) | [M] the 0.7 s floor from the 0.1 s-resolution pass; [C] the one-to-two-word placement |

**Playing with half-seconds.** The units you actually control are the word (0.30 s), the sentence (3-7 words, 1-2 s) and the shot (0.7-4.0 s). Half a second is between one and two words, so it is the smallest change that still reads as a decision: 0.5 s more on a shot buys one word of narration and the pause after it. Tune in half-seconds, then look at the caption file, because `captions_ass.py` reports every shot whose words no longer fit their slot.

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

**Two things that look like winner traits and are not.** The one-word face close-up and the interior set both belong to the **low-view** column: a close-up on a face with a single word under it appears in 2 of 10 winners against 6 of 19 low-view videos, and an interior appears in 4 of 10 winners against 12 of 19 low-view. Neither is a thing to copy. Use a close-up when the line needs a face and an interior when the story needs a room, and do not reach for either because it feels like the format.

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
