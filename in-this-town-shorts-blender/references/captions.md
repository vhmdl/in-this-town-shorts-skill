# Captions

The captions are the narration, not a summary of it. The measured speech rate (3.3 to 3.6 words per second) and the measured caption rate (3 to 4 words per second) are the same number, so the caption carries every spoken word, word for word.

## The spec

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

## The ASS style line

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

## Generate the file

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

## The two anchors

- `--anchor shot` (default) starts each shot's caption block at that shot's in-point, so the caption clock restarts at every cut. This is how the worked example in `assets/beat-sheet-65s.json` was built, and it is what keeps the cuts on word boundaries.
- `--anchor flow` runs one continuous clock across the episode. Use it when a voice track already exists and sets the length; add `--fit-to 64.2` to land the last word on the end of the audio.

The measured pipeline runs the other way round: the voice is recorded first and the edit is cut on the caption track. When you have the audio, generate in `flow` mode and place the cuts on the word boundaries the generator reports.

## First lines of a generated file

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

## Burn it

```bash
ffmpeg -i concat.mp4 -vf "ass=captions.ass" -c:v libx264 -crf 18 \
    -c:a aac -b:a 192k -shortest out/episode.mp4
```

`ass=` uses libass, which reads the style above. `subtitles=` works too and is the same filter under another name. If the font is missing the burn still succeeds and silently substitutes, so look at one frame before you render 26 shots.
