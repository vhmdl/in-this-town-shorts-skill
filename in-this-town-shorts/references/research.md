# The research: what held, what fell, and what it cannot say

This is the full-sample study behind every number in this skill. It compares **10 winners** (105.6M to 14.3M plays) with **19 low-view videos** (39,700 to 5,510 plays) from the same Roblox "In this town" trend: 29 videos, one analysis window (the first 30 s of each), one code path for both groups, 2 frames per second.

It replaces the earlier passes. Those are kept in `research/` so a reader can see what changed, but **their numbers do not count** where they disagree with this file. Where this file withdraws a claim, the skill stops making it.

All numbers are in `research/partD_full_sample_analysis.pdf` unless marked otherwise. I recomputed the per-video figures from `research/full_sample.csv` while writing this file; they match the PDF except for one duration figure, noted in §6.

## 1. What held

**The 60-second cliff is real.** In a pool of 382 videos pulled from #inthistown, #robloxstories and #huss, binned by duration in 5-second steps: 3 videos at 50-55 s and 5 at 55-60 s (8 below the minute) against 19 at 60-65 s and 18 at 65-70 s (37 above it), a **4.6x step across the minute mark**. Read it as evidence that a threshold exists and creators try to cross it, not as proof of why the threshold exists. [inference]

**Duration does not predict plays.** Spearman correlation between duration and plays: **0.01 across 382 videos**, and 0.008 across the 155 in this format. There is no duration rule to follow.

**Hook type is not what separates the groups.** The premise family is the majority in both: **76% of winners (34 of 45)** against **71% of low-view (12 of 17)**. The hook is not the difference between a winner and a low-view video.

**No single frame element reaches significance.** Eleven elements inventoried on 10 winners and 19 low-view videos, Fisher exact: the smallest p is **0.06**, and the rest run from 0.24 to 1.0. Nothing here is a rule.

## 2. What fell, and must not be repeated

- **"Winners cut more."** Withdrawn. Cuts in the first 30 s: **10.5** (range 2-14) for winners against **10.0** (range 0-15) for low-view, **p = 0.46**. Shots 11.5 against 11.0, first cut at 2.8 s against 3.2 s. There is no cut-density difference to copy.
- **"The transition mix is different."** Withdrawn. Share of transitions, pooled over 96 winner transitions and 167 low-view ones: hard cut **44.8% against 53.3%**, whip/blur **26.0% against 22.8%**, zoom/ramp **24.0% against 21.0%**, fade **5.2% against 3.0%**. Every gap is 8.5 points or less, and the largest one points the wrong way: the low-view videos use **more** hard cuts, not fewer.
- **"Winners are brighter by 16 degrees."** Changed and demoted. The gap is **18.6 points** (136.8 against 118.2), **p = 0.099**: the right direction, not a finding on 29 videos. Winners' brightness also runs 70.9 to 169.6, so one winner is darker than most of the low-view group. Treat brightness as a lead to test, never as a rule.
- **"Close-up on a face with one word."** Reversed. 20% of winners against **32%** of low-view.
- **"An interior is a winning trait."** Reversed. 40% of winners against **63%** of low-view.
- **"Shorter wins."** Withdrawn at the corpus level, and this one touches our own template. See §6.

## 3. The hook, both groups for the first time

| Hook type (first 6 s) | Winners, n=45 | Low-view, n=17 |
| --- | --- | --- |
| Premise: a rule of the world, with an example | 34 (76%) | 12 (71%) |
| Rule plus exception | 8 (18%) | 0 |
| Meta: the video is about the trend itself | 3 (7%) | 0 |
| In-scene dialogue: opens inside a scene with no intro | 0 | 4 (24%) |
| List or countdown ("3 ...") | 0 | 1 (6%) |
| Direct question, countdown, talking to camera | 0 | 0 |

Two low-view videos were silent, so they have no hook class; that is why the low-view column is out of 17 and not 19.

**The two types the winners never used are in-scene dialogue and the list or countdown.** They exist in this trend, they are what the low-view group does instead of stating a rule, and no winner in 45 did either. That is a stronger statement than "rare": the winners' vocabulary does not contain them.

**"In this town" / "In my town" inside the first 6 s: 45 of 45 winners against 0 of 17 low-view.** This is the biggest gap in the whole study and it is **confounded**: the low-view videos were collected by searching video descriptions, not by listening to narration, so the selection itself could produce that zero. Carry the caveat with the number and do not treat it as causal. [inference]

## 4. Frame content, all eleven elements

Counted as videos containing the element, read visually over the first 5-6 shots of each video.

| Element | Winners (n=10) | Low-view (n=19) | Fisher p |
| --- | --- | --- | --- |
| A sign or prop with readable text (board, chalkboard, shirt, ad) | 6 (60%) | 6 (32%) | 0.24 |
| A crowd: 5 or more characters in frame | 6 (60%) | 7 (37%) | 0.27 |
| Interior (classroom, bakery, hall, bedroom, shop) | 4 (40%) | 12 (63%) | 0.27 |
| Close-up on a face with one word | 2 (20%) | 6 (32%) | 0.67 |
| A recurring motif linking the shots (a name, a number, a rule) | 3 (30%) | 4 (21%) | 0.66 |
| Cut to an interface or screen (comments, chat, an ad) | 2 (20%) | 1 (5%) | 0.27 |
| A wide shot with no character at all | 1 (10%) | 2 (11%) | 1.0 |
| A landscape as the subject of the shot | 0 | 2 (11%) | 0.53 |
| Arrow or emoji stickers over the frame | 0 | 1 (5%) | 1.0 |
| Caption on a black bar | 0 | 2 (11%) | 0.53 |
| A fixed thumbnail or small watermark inside the frame | 0 | 7 (37%) | **0.06** |

**The closest thing to a signal is the last row.** A fixed thumbnail or watermark burned inside the frame appears in 0 of 10 winners and 7 of 19 low-view videos, p = 0.06. It is not significant, so it is not a rule, but it is the one item worth keeping in mind: a frame that carries a permanent label looks like a repost, not an episode. The readable sign (60% against 32%) and the crowd (60% against 37%) point the same way and are equally unproven.

## 5. Same account, opposite outcome

Two accounts appear in both groups, so the gap is not an account effect:

- **elii.rbl**: 20.4M plays (premise with a "you" address, 114 s) against 31,800 plays (premise, 81 s).
- **neyroblox23**: 16.4M and 15.2M plays against 37,900 plays.

Same creator, same visual style, three orders of magnitude apart. Whatever separates the groups is not the account, the renderer or the format.

## 6. The one number of ours this study corrects

**The 62-68 s band is gone.** The winners' own median duration is **75.8 s** (`research/full_sample.csv`), the same-format corpus above 50k plays sits at 108.4 s median, and the low-view group at 121.0 s. With a Spearman of 0.01, none of that is a rule, and the earlier "shorter wins" reading does not survive the full corpus.

What replaced it: the story sets the length, and **60 s is the only duration number left in the skill**, as a floor, because it is the only duration fact with evidence behind it (the 4.6x step in section 1). The beat sheet derives the length from the beats and their words at 0.30 s each, the caption generator follows the plan, and the checker measures whatever length came out and fails only below 60 s. The rule lives in `formula.md` ("Duration") and `beat-sheet.md` ("How the length falls out").

A note on the PDF: its full-sample table lists the duration row as 108.4 against 121.0. 108.4 is the same-format above-50k corpus median, not the ten winners' median; `partC` states it that way and the CSV gives 75.8 for the ten. The CSV figure is the one to use for the winners.

## 7. Earlier passes, and what changed in them

- **`research/partC_shots_and_frames.pdf`** is the earlier shot analysis. Its per-group metrics are **superseded**: it computed the winners over 60 s and the low-view over 30 s (frame 120 against frame 60 in its code). Every number in this file comes from the uniform 30-second pass.
- **`research/partB_low_view_group.pdf`** is the earlier low-view comparison on 18 videos, with 12 of them from accounts already in the winners set. It is **superseded** by the 19-video pass, and its cut-density and brightness differences do not survive it.
- **The earlier hook pass** classified only the winners' 45 and left the split at ten transcribed lines. Both groups are now in §3.

## 8. What this cannot tell us

- **No viewer behaviour data.** Nothing in this study has impressions, watch time, retention or completion. Every number is about the shape of a video, not about what a viewer did.
- **The detector is not ground truth.** Frames are sampled twice a second, so a fast whip can read as a cut and a slow fade can be missed. These are the detector's readings.
- **Both groups were assembled after the outcome.** No experiment, no control group, and duration, editing skill and audience size are entangled. Any causal reading is inference. [inference]
- **Small samples.** n = 10 against 19 (17 with usable audio). A difference that looks real here needs a much bigger sample to confirm or kill.
- **One trend only.** Every video is the same format, so none of this transfers to a different one.
- **One video's frames start at 1.3 s** instead of zero (v12). It is less than half a shot and does not move the comparison.

## 9. The files

Everything is in `research/` at the root of this repository.

| File | What it is |
| --- | --- |
| `research/partD_full_sample_analysis.pdf` | the final study: method, full-sample table, both hook groups, the element inventory, the limits. Every number in this file is from here unless marked |
| `research/full_sample.csv` | the raw data, 29 rows, one per video: `video_id, group, handle, url, plays, dur_s, window_s, shots, cuts, first_cut_s, hard_pct, whip_pct, zoom_pct, fade_pct, bright, sat, caption_cov, hook_class, says_in_this_town`, then the `inv_*` element flags as 1 or 0 |
| `research/partB_low_view_group.pdf` | the earlier 18-video low-view comparison, superseded |
| `research/partC_shots_and_frames.pdf` | the earlier shot analysis, superseded |
| `research/montage_winners_30s.jpg` | frame montage of the winners' first 30 s, 2 frames per second |
| `research/montage_low_view_30s.jpg` | the same montage for the low-view group |

To check any claim: find the row in the CSV by `video_id`, recompute the group figure, and compare it against the PDF's table. That is how the numbers above were verified.
