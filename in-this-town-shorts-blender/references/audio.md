# Audio: word times, the mix, and the silence

Two things matter here and they are different. **Word timings** are mechanical: get them exactly right and every cut, caption and prop lands on a word. **The mix** is taste plus one hard rule, loudness.

Our measurements are the authority for pacing and silence (`formula.md`, section "Speech"). The timing pipeline comes from `github.com/laSenu/roblox-in-this-town` (`references/pipeline.md` section 7); the mix defaults are shared by both repos.

## 1. The voice is the clock

Order, always: script, then voice, then word times, then the plan. Every event in the plan is anchored to a spoken word (`"vanishes#1"` is the first time that word is spoken, plus an optional offset) and resolved to seconds. Then `frame(t)` is posed at time t. Never anchor to a second you guessed, and never let the video length drive the voice: the audio sets the length.

A consequence worth saying out loud: if the voice comes out at 3.1 words per second instead of 3.3, the episode gets longer and the shot count has to give. Report the measured rate rather than silently stretching the edit.

## 2. Getting word timings from real audio

**Voices.** Free and local: Kokoro (`kokoro-onnx`), or a Microsoft voice through `edge-tts`, which is what `town-story-engine` defaults to. If the user records their own voice, their recording wins, always.

**Transcription with word timings.** `faster-whisper` with `word_timestamps=True`, small model, int8, on CPU. Decode the audio to samples with ffmpeg first and pass the samples in: faster-whisper's own decoder breaks against some PyAV versions. A 60-75 s clip takes a few seconds on CPU.

**If the user recorded their own voice**, transcribe it and then align the recognised words to the script with a sequence matcher. Keep the recognised timing, keep the script's spelling, and spread unmatched words across their section. A match under about 90% means the speaker changed words: edit the script to what was actually said, then align again.

**The output shape**, and nothing else:

```json
[{"w": "everybody", "s": 0.00, "e": 0.31}, {"w": "runs", "s": 0.31, "e": 0.60}]
```

Report two numbers from it every time: **words per second**, and **the longest pause**. Those two decide whether the edit fits `formula.md` before anything is rendered.

**Assert the caption contract in code** before rendering: every spoken word appears exactly once, in order, and each caption event sits inside its shot. A drift of 0.2 s between `words.json` and the voice file is invisible until you watch the finished video, so make assembly refuse a mismatched pair.

## 3. What our measurements say about the speech

- **3.3 to 3.6 words per second.** The top ten range 2.67-4.49, median 3.38. The slowest two are the story-tellers, the fastest is a fast gag.
- **Speech is nearly continuous.** Only 6-16% of word boundaries have a silence longer than 0.25 s, and the median pause is 0.32-0.44 s.
- **Pauses do not sit on cuts.** The median distance from a pause to the nearest cut is 0.58-0.68 s: the edit cuts mid-speech. This is why the voice cannot be cut to fit the pictures; the pictures are cut to fit the voice.
- **The caption rate equals the speech rate**, which is the proof that the caption is the narration and not a summary.

## 4. The mix

One hard rule, and both repos agree on it: normalise the voice.

```bash
ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k out.mp4
```

-15 LUFS integrated, -1.5 dBTP true peak, 48 kHz. `qa.md` fails anything outside -14 to -16 LUFS.

**Music.** Instrumental only, never with singing over a narration, and never a track the user does not have the right to put in the file. Ask; many creators add music in the app afterwards, and delivering the voice alone is a legitimate answer. If the user has no track, a soft instrumental bed is the default in `town-story-engine`.

**Foley.** Our measurement is that volume changes sharply at cuts (the ratio after/before runs 0.10 to 3.11, median 0.77 and 0.65) and that 9-10% of the time is near silent. Each shot carries its own sound element. So: **one sound element per cut, landing on the cut, not on a word beat.** Do not stack hits on the caption rhythm; it is already 3.3 words per second and there is nothing left to hit.

**Ducking.** Neither repo publishes a number for this, so treat what follows as our working values, not a measurement. Because only 6-16% of word boundaries give you a real gap, a static bed at speech level will mask consonants. Duck the bed by 8-12 dB whenever the voice is present, with a sidechain keyed to the voice (about 80 ms attack, 250-400 ms release), and let it come back up only in the deliberate silences below. Check the result by listening: the voice must stay intelligible at phone volume, which is the only test that counts.

## 5. Silence and pacing

Silence in this format is structural, not leftover. Our measurements found two kinds:

- **The beat after the hook.** In the top video the longest pause in the whole episode (1.08 s) sits right after the hook line, exactly where the "Hush" sound lands. Six of the top ten use that motif. Build it: hook, then about 1.5 s of sound effect, then the story starts.
- **The music stretch.** The 62.5M video has one 8.86 s stretch with no narration at all, left for music. It is the only long gap in the file.

Everything else is continuous. A pause over about 0.8 s anywhere else reads as a stall, and the measured videos do not have one.

## 6. What is not covered

- The audio pass measured the voice, not the music or the effects: the loudness envelope cannot separate narration, music and sound effects. So there is no measured rule for music level, only the loudness rule and the ducking procedure above.
- Neither repo gives a foley library recipe beyond licensing: `town-story-engine` ships sound effects from Kenney (CC0) and BigSoundBank (free, do not resell the raw files) and keeps the licences in `assets/sfx/LICENSES.md`. Check a licence before shipping anything.

## 7. Imported numbers we do not adopt

- `town-story-engine` targets about **4.3 words per second**, which is roughly 30% faster than anything measured in the corpus (3.28-3.61 in the transcribed videos, median 3.38). We keep 3.3-3.6. Their number would compress a 65 s episode to about 50 s of speech.
- It asks for "no pauses over 0.8 s". That is compatible with our data and worth keeping as a floor; our structural exceptions are the hook beat and the music stretch in section 5.
- Its first-video guidance is 45-60 s. Ours is a 60 s floor and no ceiling: the four-beat structure in `hooks.md` needs room, and 60 s is the only duration line the data supports.
