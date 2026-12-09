# QA before you post

Measure the finished file, not the plan. The script below runs every check in this table and prints the measured value next to the target.

```bash
python3 scripts/check_episode.py --video out/episode.mp4 \
    --ass out/captions.ass --timings out/word-timings.json
```

It exits 0 when nothing fails and 1 when something does, so it can gate a render.

## Before the render: the previz gate

The checker also runs before anything is rendered, on the stills strip:

```bash
python3 scripts/check_episode.py --plan my-episode.json --previz out/previz
```

It fails when a still the interval rule calls for is missing, when the contact sheet is absent or unreadable, or when a still does not open as an image, and it names the first missing file. `previz.md` is the stage that produces the strip and says what approval means.

## The checks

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

## What the script cannot check, and you have to look at

- **The words themselves.** OCR on white captions over bright daylight does not read reliably, which is why the research used audio. Compare the caption text against the script by eye on a few frames.
- **Framing.** The hero must be big, sharp and readable by 1.5 s, head at 10-15% of the frame height. Take a stills sheet of every camera station, look at it, fix the framing, then render.
- **The face and the camera.** No frame with the hero's face away from camera, no frame inside a tree, a wall or a person.
- **Depth of field.** This edition wants it: background blur by shot size, 0 px on a wide and up to ~6 px on a close-up by day (`SKILL.md` difference table, `render-bridge.md` §3). Check that the blur matches the shot size, that the hero's face is in focus, and that no frame carries blur beyond that or motion blur that is not a fast move. The measured videos are sharp behind the subject, so a frame sharper than the table is a miss in the other direction.
- **Character consistency.** Compare three wide shots of the same character: same clothes, same colours.
- **Life in the place.** Two or more people visible in at least 25% of the shots. A street with nobody in it is a dead town.
- **Technical defects.** Step through the first 3 s frame by frame, and any shot with fast movement: no transparent bodies, no hair that disappears.
- **Structure.** The last line has to close the opening sentence. No script check will catch a story that ends on a different sentence than it started.

## Cut detection is a heuristic

The checker compares consecutive frames at 10 fps on a 32x18 RGB copy and calls a cut when the difference clears a floor of 0.06 (or three times the median difference, whichever is higher), with at least 0.5 s between two cuts. Two shots from the same place, framed similarly, can slip under the floor, so treat the count as a floor rather than a census. Raise `--min-diff` if a fast camera move is being counted as a cut.

For the same reason, the number of shots can read one or two low on a real episode. The teardown itself measured at 2 frames per second and noted the same limit: anything shorter than a second is invisible at that rate.

## The numbers that matter most

If you only check four things: the episode is at or over 60 s, no shot runs past 4 s, six words land inside 1.9 s, and the words sit at 0.30 s each. Those four are the difference between an episode in this format and a video that looks like it.
