# The beat sheet: 26 beats, and the length they add up to

The kit ships one worked example, with its caption times computed by `scripts/captions_ass.py` rather than typed by hand. `assets/beat-sheet-65s.json` is the machine-readable version and the input to the caption generator. Its total is 65.0 s because of what these 26 beats happen to say. That is the example's arithmetic, not a target.

## How the length falls out

There is no fixed length. The length is what the beats need, and you can work it out before you render:

1. **Count the words.** Each word takes 0.30 s (the measured caption cadence, `captions.md`), plus 0.15 s on the last word of a sentence.
2. **Add the silent beats.** The sound motif after the hook and the pauses between cases are part of the length. In the example the sentence-end holds and the silent beats come to about 7 s on top of the words.
3. **Bound each shot.** No shot under 0.7 s and none over 4.0 s except the last one (measured floors and ceilings, `formula.md`). If a line does not fit its slot, trim a word or split the beat; do not push a shot under 0.7 s.
4. **Check the total against the one rule: 60 s.** Under that, the episode is outside the only duration fact with evidence behind it (the 4.6x step across 60 s, `formula.md`). Over it, anything the story needs is fine.

The example: 191 words, 104 caption groups, the last word ending at 64.30 s, total 65.0 s. A story with 240 words at the same pacing lands near 78 s, and that is just as much inside the format.

## Shape of the example

- 26 shots in 65.0 s: 25 cuts, 23.1 cuts per minute, median shot 2.4 s, longest 2.7 s. The measured winners sit at a 2.5 s median and 22.2 cuts per minute, so this example falls inside that description. A description, not a target.
- 15 daylight shots (1-9 and 21-26) and 11 dusk shots (10-20). If you want to stay in daylight, keep 10-20 as late daylight with a high sun.
- The hook finishes at 1.90 s and the first cut lands at 2.50 s. Both measured: six words inside 1.9 s, and 44% of the sample cuts inside its first 2 s.
- Three recurring places carry the episode: the main street, his house, the brick store, plus the sports field for the crowd shots. Big stories revisit the same place from a new angle instead of opening a new place at every cut.
- 191 spoken words, 104 caption groups, 0.30 s per word.

## The sheet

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

## What the beats are doing

- **1-2, the hook and the rule.** Establish the town running and the narrator stuck. The first cut at 2.5 s goes from a wide of the street to a close-up of his legs, which is the smallest possible move and still a hard cut.
- **3-9, the escalation.** Four specific cases in four places: the fence, the gate, the mother with the dog, the baker. The field turns the list into a countdown (scoreboard to zero) and then plants the detail that pays off: one kid who also cannot run.
- **10-14, the turn.** The street empties, something walks in, and the rule of the thing is stated in one line: it only follows the people who run.
- **15-20, the choice.** He opens the gate and walks out, which is the only action he takes in the episode. The thing follows him home, sits with him, and the mother freezes. The dog licks its hand.
- **21-26, the flip and the close.** The town stops running, then runs at seven with the thing. He is the only one still walking, and the last line repeats the first: "Except me."

## How to use it

1. Start from `assets/beat-sheet-65s.json`, or write the beat list the story needs.
2. Write the `text` of each beat first. Then set each shot's `start` and `end` from its words: 0.30 s each, plus the silent beat where one belongs, inside the 0.7-4.0 s bounds. The words set the time, not the other way round.
3. Run `python3 scripts/captions_ass.py --plan my-episode.json --ass out/captions.ass --timings out/word-timings.json`. It prints the total length and warns when it is under 60 s.
4. Read the NOTE lines. Each one is a shot whose words do not fit its slot; trim a word or give the shot 0.3 s.
5. Render to the durations in your plan, then run `scripts/check_episode.py` on the finished file. It measures whatever length came out; it does not expect 65 s.

## Where the transitions land

Every cut in this example is a hard cut, which is what nine cuts in ten are in the measured videos. The other four moves each earn a specific place, with the frame counts in `formula.md` ("Cuts and transitions"). By beat:

- **1-2, hook to rule:** hard cut only. The first cut is the smallest move that still counts: a wide of the street to a close-up of the legs.
- **3-9, escalation:** hard cuts. One whip if the next place is far (fence to store), one insert on the detail that pays off (the kid on the grass).
- **10-14, turn:** hard cuts, plus a punch-in on the line that states the rule ("It only follows the people who run").
- **15-20, choice:** hard cuts. A reaction cut on the mother's freeze is the one place an insert is the point.
- **21-26, flip and close:** hard cuts, then one fade on the last beat if the episode should close rather than stop.

## One honest caveat

Five of the 26 shots in this template carry one word more than a 0.30 s grid allows inside their slot: shots 2, 3, 5, 8 and 12, by 0.15 to 0.45 s. The generator squeezes those blocks to end exactly on the cut, which puts them at 0.25-0.28 s per word, still inside the measured 3-4 words per second band. The template's own table had the same overrun: its caption times run a few tenths past the cut on those shots. Trim a word if you want a clean 0.30 s everywhere.
