# The Blender render bridge

How to get from a shot plan to frames and a finished MP4 in Blender, in the same order the Studio edition uses. Everything here was read out of `CocajolaOffical/town-story-engine` (MIT) and, where marked, checked by running something. Numbers I could not check myself are marked **[unverified]**, with what they rest on.

Our measured rules own the picture: hard cuts, daylight default, captions as the narration (`formula.md`, `captions.md`). Depth of field is the one place this edition deliberately leaves the measured rule: it takes their look table instead, per the owner's call, and applies it per shot (§3). Where any other imported default disagrees with a measured number, the measured number wins and this file says so.

## 1. Setup

- **Blender 4.2 or newer** (`setup_check.py`: "Blender %s is too old (need 4.2 or newer)"). Blender is free from blender.org; on Windows `winget install -e --id BlenderFoundation.Blender`.
- Blender runs **headless** for renders: `blender -b --python <script.py> -- <args>`. Everything after `--` is yours.
- The caption and check scripts need `python3`, `ffmpeg` and `ffprobe` on PATH. Rebuilding a character also needs `numpy` and `pillow`.
- Nothing here needs a Roblox account, a Studio session, or the network.

## 2. Import a character

```python
import sys; sys.path.insert(0, "vendor/blender")
import rbx_import
rig = rbx_import.import_avatar("assets/avatars_classic/red")
```

The conventions, all from `vendor/blender/rbx_import.py`:

- Roblox space is x right, y up, -z forward, in studs. Blender gets `(x, -z, y)`, **1 stud = 1 unit**, and the character **faces +Y**.
- `rig["root"]` is an empty at the feet; the torso joint sits **3 studs above it**.
- `rig["joints"]` has one empty per part (`Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`). Each part mesh is parented to its joint and offset so the joint sits at the pivot: **rotate the joint empty to pose**, exactly like the engine. R6 parts are rigid, so there is no skinning and no IK.
- Accessories are parented to the part they hang from, so they follow the head or the torso for free.
- Materials: `body_material` (one image into base colour, roughness 0.62), `head_material` (skin colour mixed with the face PNG through its alpha, image extension `CLIP`), `accessory_material` (texture × tint).
- Stored normals are applied as custom split normals and every polygon is smooth. If the import prints `custom normals skipped`, the character falls back to auto normals and will look slightly faceted: that print is the reason.

Import once per character and **link-duplicate** for extras and crowds; each import builds its own collection, materials and image datablocks.

## 3. Camera

A camera is a **stage-and-orbit rig**, not an absolute position. Their plan language (`core/anim.py`, the camera channels) is:

| channel | meaning | default |
| --- | --- | --- |
| `tx`, `ty`, `tz` | the point the camera looks at, in studs | 0, 0, 3 (head height on a 5-stud character) |
| `dist` | distance from the target | 14 |
| `az` | azimuth around the target, degrees | 0 (from +y, the front) |
| `el` | elevation above the target, degrees | 8 |
| `roll` | camera roll, degrees | 0 |
| `fov` | vertical field of view, degrees | 50 |
| `sx`, `sy` | lens shift, fraction of the frame | 0, 0 |

That is the whole camera language, and it is better than a raw position for this work: the action stages at the origin, so moving one number orbits the shot instead of re-deriving coordinates, and `sx`/`sy` reframe a subject high or low in frame without tilting the horizon. Stage the shot by choosing the three sizes below, then adjust `el`, `az` and `roll` for the angle.

- **Sensor**: vertical fit, 24 mm sensor height, clip 0.1 to 5000 (their values; the far clip matters because a stud is a unit and the baseplate is 1600 units across).
- **Aim**: `d.to_track_quat("-Z", "Y")` from position to target, then roll about local Z. Position, quaternion, lens and shift are keyed per frame.
- **Framed height** is the number that defines a shot: `h = 2 * D * tan(fov / 2)`, D being the distance to the target. At their defaults (14 studs, 50 deg) a shot frames 13.1 studs of height, a medium on a 5-stud character. The look tables key on three sizes: **18 studs (wide), 10 (medium), 5.5 (close-up)**. Use those three as your stations, then check against `qa.md`: the hero's head at 10-15% of the frame height, readable by 1.5 s.

### Depth of field, per shot

This edition takes their table. It is applied **per frame from the framed height**, not as one global aperture:

1. Look up the blur target for the shot's framed height in the set's look table (interpolating between the three keys), in pixels at 540 wide:
   - `day`: 0 px at 18 studs, 3 px at 10, 6 px at 5.5.
   - `night`: 1.5 / 6.5 / 10. `dusk`: 0 / 3 / 6. `interior`: 0 / 2 / 4. `room`: 0 / 3 / 5.5. `hall`: 0 / 2.5 / 5. `hall_night`: 1.5 / 5 / 8.
   - `aerial`: 0 at every size. Even they turn it off for a high wide.
2. Turn the pixel target into an f-stop for that frame: `f = 12 / tan(fov/2)` mm on the 24 mm sensor, `Db = D + 12` studs (the background they measure against sits 12 studs behind the subject), `coc = px * (width/540) / height * 24` mm, then `N = f² * (Db - Dm) / (coc * Db * (Dm - f))`, clamped to 0.02-64.
3. Key `focus_distance = D` and `aperture_fstop = N` per frame, and keep `bokeh_max_size` at 60.

Their numbers, not measured by us: **[unverified]**. Two consequences worth knowing: a wide at 18 studs gets 0 px, so wides stay as sharp as the measured videos; and focus rides the camera target, so on a shot where the subject is not at the target, key `focus_distance` to the subject's actual depth or the face goes soft.

- **Motion blur is off** unless a shot is a fast move: `--blur 0` is their default and matches ours. When you do want it, shutter 0.5 and 2 motion-blur steps.

## 4. Light

The presets are in `cast-and-places.md` §6 (`LOOKS` in `render/sets.py`). In Blender terms:

- **Sun** with `angle` = the penumbra in degrees (2 deg by day, 6 deg for interiors, 8 deg for the hall). A 2 deg sun is what makes Roblox's daylight shadows soft-edged rather than razor sharp.
- **Ambient** is a world colour, blue-violet by day (`#a7aef0` at 0.62), dark navy at night (`#565cb0` at 0.36). This is the single most important number for reading as the engine: neutral grey ambient reads as a 3D render.
- **Haze** is a distance fade from a start distance (60 studs day, 30 night) to a maximum (0.72 day, 0.85 night), coloured `#cfe6f4` by day and `#0f2029` at night. In Blender, a mist/compositor depth fade at those distances does the same job.
- **Presets**: eight of them (`day`, `night`, `interior`, `hall`, `hall_night`, `room`, `dusk`, `aerial`), each a full sun/ambient/haze/grade/DoF bundle, and a set names its default. `cast-and-places.md` §6 has the numbers in one table. Theirs, tuned against the engine: **[unverified]**.
- **In-scene grade** is a compositor pass: bloom (0.3 day, 0.6 night, threshold 0.9), saturation (1.1 day, 1.12 night, 0.85 interior) and contrast (0.04 day, 0.1 night, -0.06 interior).
- **Post grade on the frames** is a separate step and the one that makes a Blender render look like the genre (`tools/grade.py`, preset `vivid`): local contrast ("clarity") 0.35 against a wide blur at sigma 0.022, an S-curve at contrast 0.30 with the black point at 0.012, gamma 0.93, vibrance 0.55, saturation 1.05, warmth 0.04 applied to everything that is not sky-blue, green damping 0.3. Their numbers, in sRGB display space, and it runs on the PNGs so it costs no re-render: **[unverified]**. Without it a Standard-view-transform frame reads flat next to an engine frame.
- **View transform is Standard, look None, exposure 0.** Do not leave AgX or Filmic on: with a filmic curve the lime baseplate goes grey and the daylight preset loses its colour, which is the one thing that makes a frame read as Roblox.
- **Anisotropic filtering 16** keeps the stud grid crisp to the horizon (their setting).
- Practicals (lamps, exit signs, neon) are emissive materials plus point lights; the night presets assume them, and the faces still need the camera-mounted fill light from `cast-and-places.md` §6.

## 5. EEVEE settings

From `bounce/render/blender_render.py`, in the order it sets them:

| setting | preview | final |
| --- | --- | --- |
| engine | EEVEE (see fault 1) | same |
| resolution | 540x960 | 1080x1920 |
| `taa_render_samples` | 8-16 | 32 |
| shadows | on | on, `shadow_ray_count` 3, `shadow_step_count` 12, resolution scale 1.0 |
| raytraced GI / reflections | off | `use_raytracing` on, `ray_tracing_options.resolution_scale` 2 |
| fast GI | on, distance 6.0 | same |
| diffuse GI bounces | 2 | 2 |
| motion blur | off | off |
| output | PNG, film not transparent | same |
| fps | the plan's (they use 24) | same |

`bokeh_max_size 60` caps the blur disc, and it matters now that depth of field is on: with a wide aperture the disc would otherwise grow past 60 px and the background smears instead of separating.

**Quality is automatic**: `auto` picks `final` when the width is 1080 or more, or when samples are 32 or more; otherwise `preview`. Use `--frames a-b` for a partial render and `--only-post` to re-grade or re-caption without rendering again.

## 6. The render loop

**Before the loop: the previz gate.** The character sheet, the look and set test, the frame strip at preview settings and the count sheet come first (`previz.md`), and `scripts/check_episode.py --plan <plan> --previz out/previz` has to report no fail before a full render is started. The empty-frame scan and the segment sheets below are checks on a render that has already been paid for; the strip is the check that stops you paying for the wrong one.

The imported engine's loop, which is the shape to copy (`bounce/tools/story_render.py`, `bounce/run.py`):

1. **Bake** the scene to JSON (actors, joints, camera, props, effects per frame). Pure Python, no Blender, so it is fast and re-runnable.
2. **Render segments in parallel**: `blender -b --python render.py -- <bake.json> <outdir> --res 1080x1920 --samples 32 --quality final`, three segments at a time (`--jobs 3`).
3. **Join** the segments into one absolute frame numbering.
4. **Grade** (compositor or the vivid preset).
5. **Captions** (ours, not theirs: see §7).
6. **Mix** voice, music bed, effects, ambience to -14 LUFS.
7. **Write** `out.mp4` and a contact sheet.

**Frame naming:** `frames/0001.png` upward, zero-padded to four digits, one PNG per frame, no alpha. Segments render to `segs/<i>/frames`, and the join renumbers them into `frames/` on the absolute timeline. Keep the raw ungraded, uncaptioned frames: that is what lets you change the grade or the captions without re-rendering (`--only-post`).

**Before you call a render done**, two checks that only exist because Blender can aim a camera at nothing:

- **Empty-frame scan** (`tools/frame_qc.py`): steps through the frames and flags any that are almost one flat colour, which is what a camera inside a wall, a counter or a body renders as. The plan checks cannot see set geometry, so this looks at pixels. Their tool, run on the rendered frames before assembly.
- **Contact sheets** (`sheet_NN.jpg`, one per segment and one joined): the cheap way to see framing, blocking and whether the place the line names is on screen. Look at them before you burn captions.

**Disk:** 65 s at 24 fps is 1,560 frames (a 65 s example; budget from your own length); at 1080x1920 a flat Roblox frame is roughly 0.5-1.5 MB, so budget a few GB per episode. [estimate, from the frame count and typical PNG size; not measured here]

**Render times:**

- **~0.2 s per frame at 540x960 preview** on their reference machine, their own docstring (`bounce/render/blender_render.py`, `--quality` note). **[unverified]** I did not run Blender; there is none on the machine that built this skill. Taken at face value, 1,560 frames is about 5 minutes for a preview pass.
- **No published number for a 1080x1920 final** (32 samples, raytraced GI, three segments in parallel). The repo gives the settings, not the timing. **[unverified]** Measure it on the machine that will render: `--frames 1-24`, time the run, multiply by 1,560, divide by the segment parallelism you use. Do that before promising a delivery time.

## 7. Handoff into the caption and assembly pipeline

The imported engine burns **one-word captions** of its own (Fredoka Bold, cap height 34/540 of the width, baseline 61% down, pop-in). Ours are 1-2 words at 0.30 s per word in the bottom third, so **their caption step is replaced, not tuned**:

1. Shot plan → `scripts/captions_ass.py` → `captions.ass` + word timings. This is the same script and the same numbers as the Studio edition.
2. Frames → MP4, then burn the captions in one pass:

```
ffmpeg -framerate 24 -i frames/%04d.png -vf "ass=captions.ass" \
       -c:v libx264 -crf 18 -pix_fmt yuv420p -r 24 video.mp4
```

3. Mix the audio separately (`audio.md`) and mux it, or add `-i mix.wav -c:a aac -b:a 192k -shortest` to the same command.
4. Measure the finished file with `scripts/check_episode.py`, which is the check `qa.md` describes: duration, 1080x1920, cut count and shot lengths, caption cadence, hook timing, cuts against word boundaries.

If you use their `--only-post`, skip their caption stage or you get two caption layers: theirs sits just below the middle at a different size, and it will show through.

## 8. Known faults

1. **The engine id.** `blender_render.py` sets `scene.render.engine = "BLENDER_EEVEE"`, while the project requires Blender 4.2+. Their own `tools/model_preview.py` guards for this (`"BLENDER_EEVEE_NEXT" if ... in enum_items else "BLENDER_EEVEE"`); the main renderer does not. If the render script dies on that line, use the guard. [verified by reading both files; I could not run Blender to see which id 4.2 accepts]
2. **Custom normals can be skipped** (`custom normals skipped for <part>`): the character then uses auto normals and looks faceted on the head.
3. **Accessories drop silently.** The build prints `! accessory <id>: unsupported attachment ... skipped`. Count the meshes against `len(rig["data"]["accessories"])` after import.
4. **Do not downscale `body.png`.** It is 2048x1024 for the classic cast; at 1024x512 the clothing edges blur on a 1080-wide frame.
5. **Face bleed.** The face image must stay `CLIP`; with `EXTEND` the face smears around the head.
6. **Wrong view transform** (AgX/Filmic) is the most common reason a Blender render stops reading as Roblox: the baseplate goes grey and the daylight goes flat. Standard, look None, exposure 0.
7. **Motion blur creeping back in.** A blurry frame that is not a fast move breaks rule 3. Keep `--blur 0` unless the shot is a whip. Depth of field is now wanted; motion blur is still not.
8. **Caption times on the joined timeline.** Segments are rendered separately; if you compute caption timings per segment and burn before the join, every segment after the first drifts by its own length. Compute on the absolute timeline.
9. **One stud is one unit.** A five-stud character is five Blender units tall, and a default scene's units, gravity and clip planes all assume otherwise. Set the clip range and keep your mental scale in studs.
10. **Soft faces from the new depth of field.** Focus is keyed to the camera target, so a shot whose subject stands nearer or further than the target puts the face outside the plane of focus, and at 6 px of background blur the falloff shows on a head. Key `focus_distance` to the subject's depth on those shots, and check the stills before rendering the whole shot.
