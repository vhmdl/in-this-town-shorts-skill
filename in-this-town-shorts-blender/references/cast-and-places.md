# Cast and places: building the 1-3 characters and the town in Blender

Our measured cast and place rules are the authority here (`formula.md`). What this file adds is how to build them in Blender: the 33-character cast that ships with this edition (baked from real Roblox geometry), the path from a recipe to a rigged character, and the place and light vocabulary. The character rules and the face spec come from `github.com/laSenu/roblox-in-this-town` (`references/characters_and_faces.md`, `references/world_and_light.md`); the cast, the build path, the set builders and the looks come from `github.com/CocajolaOffical/town-story-engine` (MIT, see `vendor/NOTICE.md`).

## 1. What the cast has to be

- **1 to 3 recurring characters per story.** Not more. The sample's accounts carry one hero plus one or two partners, and side characters return rather than new faces appearing.
- **One signature clothing item each.** A blue police cap with a gold star, a white tank top, a red headband, a school uniform. That single item is what makes the character findable in a wide shot, from the back, on a phone.
- **Faces are discrete state swaps**, never rigging: two black dot eyes and a line mouth, switching between neutral, sad and smiling. The measured videos swap a prepared state; nothing moves in between.
- **Crowds of 10+ only in street and field shots.** Interiors hold two or three people.
- **The same character keeps the same clothes and colours** across every shot and every video on that account. Between accounts the characters differ completely while the vocabulary stays the same.
- Body: blocky, head large against the body (about 1:2.5), cylindrical or cubic limbs, no visible joints, hands often undefined.

## 2. The cast: 33 characters, already rigged

`assets/avatars_classic/<name>/` holds one character each: `avatar.json` (the geometry of the six R6 parts plus the accessories, in Roblox stud space, with the joint pivots), `body.png` (the 2048x1024 clothing atlas), `face.png` (the neutral face) and one `acc_<id>.png` per accessory. `assets/recipes/<name>.json` is the recipe each was built from: skin hex, height, face, and the catalogue ids for shirt, pants and accessories. `assets/cast_lineup.jpg` is all 33 on one sheet.

**Import one into a scene:**

```python
import sys; sys.path.insert(0, "vendor/blender")
import rbx_import
rig = rbx_import.import_avatar("assets/avatars_classic/red")
rig["joints"]["Left Arm"].rotation_euler.z = -0.4     # R6 parts are rigid: rotate the joint empty, exactly like the engine
```

`import_avatar` returns `root` (an empty at the feet, torso 3 studs above it), `joints` (one empty per part: `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`), `parts` (the meshes), `height` and `collection`. One stud is one Blender unit and the character faces +Y. Rigid parts, no skinning, no IK: that is what R6 is, and it is why pose code stays short.

**The 33, and what each one is.** Height is the R6 scale (1.0 a kid, 1.1-1.25 a grown-up, 0.85 a small child); skin is the hex all six body parts take; the ids are the real catalogue items the recipe was built from, kept for a rebuild.

| character | shirt | pants | accessories | skin | height |
| --- | --- | --- | --- | --- | --- |
| `ben` | 6456894334 | 6460587931 | 119537025570923 | `#E0AC86` | 1.0 |
| `dad` | 5163409072 | 7718540287 | 63690008 | `#F5CDB0` | 1.2 |
| `dad_rain` | 14919932951 | 200181263 | 10934249985 | `#F5CDB0` | 1.2 |
| `dex` | 5861582728 | 3890514537 | 71242032892085 | `#E0AC86` | 1.0 |
| `doctor` | 157847584 | 10270598376 | 11111488248 | `#C68A5E` | 1.2 |
| `doctor_suit` | 78137308455871 | 1705678739 | 1081366 | `#C68A5E` | 1.2 |
| `fogg` | 109463444481140 | 105787465238285 | 120285082486114, 129917196677493 | `#F5CDB0` | 1.2 |
| `gary` | 6279185229 | 5346881935 | 74671705389941, 17844708555 | `#F2C6A8` | 1.15 |
| `grandma` | 7420745613 | 17629378418 | 101712749746998, 114139072462798 | `#F2C6A8` | 1.1 |
| `holly` | 109940303119243 | 13923623581 | 5919566275, 16768366082 | `#EDBE98` | 0.85 |
| `ivy` | 10837896774 | 4158128641 | 12596049503 | `#F5CDB0` | 1.0 |
| `jax` | 18454240818 | 6432414011 | 14603381296 | `#F5CDB0` | 1.0 |
| `kai` | 2072082108 | 4158128641 | 78195816190825 | `#8D5A3B` | 1.0 |
| `lily` | 8128877497 | 6114277502 | 76933646020995 | `#F5CDB0` | 1.0 |
| `lunchlady` | 102680784263533 | 5916135431 | 96968594526885 | `#EDBE98` | 1.15 |
| `mayor` | 12445683782 | 11413256770 | 90827338006970 | `#F5CDB0` | 1.2 |
| `mia` | 5048723987 | 6148824386 | 6794704014 | `#C68A5E` | 1.0 |
| `milo` | 9388073549 | 5503593929 | 15069727041 | `#8D5A3B` | 1.0 |
| `mom` | 7602647632 | 6432414011 | 14770789212 | `#F5CDB0` | 1.16 |
| `mrsclaus` | 78465131082528 | 17889158879 | 91787485086383, 84479358119746 | `#F2C6A8` | 1.15 |
| `nora` | 11730984257 | 9328549614 | 10154313766 | `#EDBE98` | 1.0 |
| `pip` | 82452837507677 | 232999862 | 89711929575333 | `#F5CDB0` | 0.85 |
| `pizza_guy` | 4094289630 | 12701289276 | 95848089772705, 18612807700 | `#E0AC69` | 1.2 |
| `principal` | 11871465972 | 5330985959 | 15280099803, 86095903432829 | `#A9714B` | 1.25 |
| `red` | 18276582793 | 4158128641 | 6413944746, 10376960504 | `#F5CDB0` | 1.0 |
| `remy` | 111535754004816 | 7718540287 | 139952763739095 | `#C68A5E` | 1.0 |
| `rosa` | 6384205519 | 3890514537 | 112754742554681 | `#C68A5E` | 1.16 |
| `santa` | 11468133809 | 116184411151787 | 115390884320053, 9343077757 | `#F2C6A8` | 1.2 |
| `skye` | 119730475199863 | 8248059522 | 5645317235, 13395037201 | `#EDBE98` | 1.0 |
| `teacher` | 126462784559736 | 6432414011 | 14921100234, 82104552249669 | `#E0AC86` | 1.2 |
| `tess` | 15229554015 | 14206300236 | 74692916709346, 114139072462798 | `#F5CDB0` | 1.0 |
| `theo` | 5526663942 | 9343030936 | 106533599599015, 106851539565182 | `#8D5A3B` | 1.0 |
| `zoe` | 5758521776 | 7183105222 | 82563746282309 | `#F5CDB0` | 1.0 |

Rows share pieces on purpose (four characters wear pants `4158128641`), which is part of why the cast reads as one town. The ids were checked live against `thumbnails.roblox.com` on 2026-12-09 and still resolve as Shirt, Pants and HairAccessory; re-check an id before you rely on it for a rebuild.

**Rebuilding or changing a character.** The geometry is baked, so editing a recipe only takes effect after a rebuild, and a rebuild needs Roblox's own body meshes on disk:

1. Edit `assets/recipes/<name>.json` (skin hex, height, `shirt`/`pants`/`accessories` ids, or `face`). New catalogue items need a free Roblox Open Cloud API key with `legacy-asset:manage` in `vendor/keys.env`.
2. `cd vendor && python build_avatar.py ../assets/recipes/<name>.json` writes `assets/avatars/<name>/`. Move it to `assets/avatars_classic/<name>/`. This step reads `%LOCALAPPDATA%\Roblox\Versions\*\content\avatar\{meshes,heads,compositing}` (`rbx/composite.py`), so it needs a Roblox install on Windows. Without one you cannot make a new body, only restyle a face.
3. Import with `rbx_import.import_avatar` as above.

Two things the recipe cannot do: layered clothing and "3.0" hair, which R6 drops silently. Count the accessories after an import (`len(rig["data"]["accessories"])` against the meshes in the collection) and replace what went missing with a rigid item or a classic shirt. The repo's own build prints `! accessory <id>: unsupported attachment ... skipped` when it drops one.

**Painted outfits, not included.** The upstream project's other look (35 recipes) paints clothes straight onto the atlas in code instead of buying them. Its recipes are not in this edition because baking them also needs the Roblox install, and the look reads flatter than catalogue clothing. If you want it, it is `rbx/outfit.py` upstream: `sweater, hoodie, tee, stripes, jacket, shirt_tie, suit, dress, santa` over `jeans, slacks, shorts, skirt`.

**Only hair, face and colours tell gender on R6.** Short hair or a cap reads male; long hair or a ponytail plus the female face variant (small lashes, finer brows) reads female. Check it on a cast sheet before committing: a test hero with soft features and no cap was read as a woman. The imported `tools/thumb.py` is how you make one in Blender: it renders posed R6 stills on a transparent background, settled for 1.2 s, at whatever resolution you ask (`--res 4000 --samples 256`), and `lineup` renders the whole cast in one go.

**Colour discipline.** Every main character owns one strong saturated colour, different from the other mains and from the place's colour world, so each is found at a glance. Side characters and the people of a place wear calmer tones. Vary skin tones. No neon, no mixed patterns, no shirts with text: all three read as shrill or unreadable on a phone. Judge the colours on the cast sheet in the place's real light, because a colour that pops by day can turn muddy at night.

## 3. The face set

Roblox moved its classic faces to 3D heads in March 2026 and the classic face ids are no longer reliable, so draw your own set. Python plus Pillow is enough.

- 1024 x 1024 PNG, transparent, features inside the middle ~70% (that is roughly what the head shows). Eyes at 40-45% height, mouth at 62-68%.
- Simple and readable wins: solid dot or oval eyes with a tiny highlight, strong brows, simple mouth lines. The expression comes from the brows and the mouth, because a blocky head has nothing else.
- About 25-30 expressions: neutral, three talk shapes (only the mouth changes, for lip sync), blink, smile, grin, laugh, happy, smug, side-eye, bored, worried, sad, cry, angry, furious, shocked, scared, surprised, suspicious, determined, nervous, sleepy, evil, confused, embarrassed, love, dead. A male and a female variant.
- Draw thick strokes as filled polygons, not wide lines: wide lines come out jagged. Check every face at phone size (about 96 px) before using it.
- Make expressions bigger than life: tiny pupils for shock, huge eyes for love, a sweat drop, blush, a tear streak, sharp brows for a villain, heavy lids for tired.
- Give each main character one face of its own that carries its attitude (a smug half smile, a permanent bored stare), not only the shared set.
- Draw your own version of a kind of expression. Never a known meme image and never another creator's face.

**The 12-expression map in `town-story-engine` is not a set to take:** its `tools/classic_faces.py` builds it by downloading Roblox's own catalogue face images (neutral is asset `144075659`). That is Roblox's art and our rule is to draw our own, so the expressions above are the spec instead.

**In Blender the face is a material, not a decal part.** `rbx_import.head_material` mixes the skin colour with the face PNG through its alpha channel, which is how the engine draws a face. An expression swap is therefore: load the next PNG into the same image datablock between frames, or hold one image per expression and keyframe the mix factor. Hold the PNG at `extension = "CLIP"` so nothing bleeds past the face rectangle. Bake one face per shot where you can: an image swap inside a frame range is invisible at 24 fps, but a half-swapped frame is not.

**Face dosing.** A calm talking face most of the time, with blinks, and mouth shapes switching every ~0.12 s on spoken lines. Shock at most about twice per video. Big expressions only at turning points. Characters near an event react 6-8 frames after it, head first, then body.

## 4. The places

**2 to 5 places, revisited from new angles.** Big stories return to the same place rather than opening a new one at every cut. Our measured vocabulary, in the order worth building:

1. **Main road**: grey asphalt, double lane markings in white and yellow, sidewalks, a lamp post. The camera moves through it at ground level.
2. **Detached house**: short lawn, fence, gate, two-storey house. This is the hero's place.
3. **Brick store**: glass front, a sign, a door that closes. Built for the sale that gets cut in half.
4. **Chain-link fence**: walks through the foreground as depth. The strongest single signal that a shot is framed rather than an overview.
5. **Sports field with a scoreboard**: grass, lines, a board that reads a number. Built for the countdown.
6. **Forest and waterfall**: water, trees, broken light. For quiet or for a disappearance.
7. **Interiors**: kitchen with a microwave, bedroom, living room. Not needed in every episode, and not a winner trait: an interior appears in 4 of 10 winners against 12 of 19 low-view videos, so build one when the story needs the room, not because it looks like the format.

**Build places as code, in Blender.** The imported engine already does this and it is the pattern to copy: one builder function per set in `render/sets.py` (baseplate, driveway) and `render/sets_school.py` (hall, cafeteria, bedroom), plus saved sets in `render/setlib/` (dining room, doctor's office, map room, the maze sets, north pole, playground), all registered in `core/setinfo.py`. Each set declares what staging needs and nothing else:

- `stage` the clear acting rectangle around the origin, `lanes` where extras may walk, `spots` where idle people stand.
- `surface` per region (grass, concrete, tile, wood, carpet) so footsteps and foley match the floor under the foot, not a global guess.
- `ambience` the looping bed and its level, `look` the light preset.

Reuse one builder per place and take new angles inside it. Give every set an inventory of primitives (`box`, `plane`, `tex_mat`, `voxel_pine`) and let the builder place them; that keeps a town consistent and re-runnable, and a fix to one builder fixes every shot of that place.

**Ground height comes from a raycast at the spot**, never one constant per place: roads sit lower than sidewalks, and characters placed with the sidewalk height float over the road. In Blender that is `scene.ray_cast` against the set collection before you place the feet.

**Indoor sets are film sets with one open side.** Cut away any wall between the camera and the action (the imported engine's `cutaway(objs, p, n)` does this per shot), keep a floor apron in front of the open side so wides do not show the void, and put a window in every interior so there is a light source you can justify.

**Before placing cameras, walk the camera path**: trees, lamp posts, awnings, newspaper stands. Hide the pieces near the action (do not delete them) and put them back later, the way a film set hides what the lens would hit.

## 5. Life in the place

Every place has its people, doing what the place is for: customers in a queue and at tables, coworkers behind the counter, kids in the cafeteria, people at the bus stop. Stage them in depth (foreground, middle, background) so the base camera always sees some of them. A shop with nobody in it for 15 seconds reads as a dead set.

Our measured floor is two or more people visible in at least 25% of shots (`formula.md`). The imported production target is 40-60% of the time. Different metrics: ours is the floor, theirs is the aim.

Each of them loops the place's activity (eats, waits and looks around, carries, works); one or two come and go. They never cheer, dance or run into the lens. They react to the event together, head first, about 0.25 s after it and slightly staggered, then calm down during the punchline. Streets get walkers and one or two cars on top of the people who belong there.

Crowds ("a thousand people") are clones of extras you already built, placed in rows or groups, switched between a few states on the beats: face, pose and a prop per state, all as a function of time. In Blender the cost is memory and viewport, not engine limits: instance the mesh with linked duplicates and keep the count per beat at 40 or fewer (the imported pipeline's own cap, for render time), then sell the crowd with a high wide shot. Around a hundred clones render fine in the upstream engine.

Story props are code too: build them in a dressing step per story, and attach hand props to the joint empties every frame after posing, because a joint rotation moves the limb at once.

## 6. Light per mood, one preset per place

| Mood | When | Starting values |
| --- | --- | --- |
| Day (the default) | normal life, comedy | ClockTime 13-15, Brightness ~3.5, sun high enough that streets are lit, ShadowSoftness ~0.3, light haze |
| Golden hour | cosy, nostalgic, happy end | ClockTime ~17.5, warm ambient, sun from the side, more haze, warm tint |
| Blue hour | calm, melancholy, before it happened | ClockTime ~18.8, cool ambient, warm windows and lamps |
| Night | mystery, horror | ClockTime 0-2, low ambient, light only from lamps and windows, plus a soft fill near the camera |
| Cold room | freezer, hospital | interior ambient, a cold lamp, and the same fill |
| Warm interior | home, secrets | interior ambient, practical lamps as the key light |
| Danger | the turn, the climax | red-orange practicals pulsing 1-2 Hz, higher contrast, or a full-frame red tint for 1-3 s |

Our measured rule overrides the menu: daylight is the default (only 9 of 50 videos are dark), and dusk is for the turn only. Break that only if the user asks.

**The engine values are in `LOOKS` (`render/sets.py`), and they are what you copy into a Blender scene.** Each preset is a sun, an ambient, a haze, a grade and a DOF table:

| preset | sun | ambient | haze | grade | background blur (px at 540 wide: 18 / 16 / 10 / 5.5 studs framed) |
| --- | --- | --- | --- | --- | --- |
| `day` | energy 2.75, elev 52, az -38, `#fff1dc`, 2 deg penumbra | `#a7aef0` at 0.62 | `#cfe6f4` from 60 studs, max 0.72 | bloom 0.3 at threshold 0.9, sat 1.1, contrast 0.04 | 0 / - / 3 / 6 |
| `night` | energy 4.5, elev 50, az 35, `#eef0ff`, 2 deg | `#565cb0` at 0.36 | `#0f2029` from 30 studs, max 0.85 | bloom 0.6, sat 1.12, contrast 0.1 | 1.5 / - / 6.5 / 10 |
| `dusk` | energy 3.2, elev 14, az -70, `#ffb070`, 2.5 deg | `#b48ad8` at 0.55 | `#f2a37a` from 50 studs, max 0.7 | bloom 0.45, sat 1.15, contrast 0.06 | 0 / - / 3 / 6 |
| `interior` | energy 1.8, elev 60, az -20, `#fff4ec`, 6 deg | `#f2e4ec` at 0.9 | none | +0.7 EV, sat 0.85, contrast -0.06, bloom 0.4 | - / 0 / 2 / 4 |
| `room` | no sun; `#fff1dc` at elev 40, az -30, 4 deg, `shadow=False` | `#f6ecf0` at 0.6, `lights=1.0` | none | +0.3 EV, sat 1.05, contrast 0.04, bloom 0.4 | - / 0 / 3 / 5.5 |
| `hall` | no sun, `shadow=False` | `#eef0ff` at 0.55, `lights=1.0` | none | sat 1.05, contrast 0.04, bloom 0.35 | - / 0 / 2.5 / 5 |
| `hall_night` | no sun; `#9fb4ff` at elev 40, az 40, 4 deg | `#5a6cc0` at 0.9, `lights=0.4` | none | sat 1.1, contrast 0.08, bloom 0.6 | - / 1.5 / 5 / 8 |
| `aerial` | as `day` | as `day` | none | as `day` | 0 / 0 / 0 (no blur at any size) |

Sets pick a default preset (`SET_LOOK`): baseplate, driveway, park and school_front use `day`; baseplate_night uses `night`; school_hall uses `hall`, school_hall_night `hall_night`, cafeteria `hall`, bedroom `room`. A saved set in `render/setlib/` declares its own.

The ambient is blue-violet by day on purpose: Roblox's own daylight fills shadows with sky colour, and a neutral ambient makes the frame look like a render rather than a game. The night preset's numbers were measured off a reference frame (floor `(88,196,72)` lit, sky `(3,12,22)`, pillars `(92,87,140)`), so its "saturation" is saturated albedo against near-black, not a heavy grade: keep the grade mild.

**Faces must stay readable in every mood.** Real night light leaves faces almost black. The fix that worked: blue hour plus a lamp in front of the camera pointed at the subject (`PointLight`, shadows off, range ~16 studs, brightness ~1, slightly cool white) so it lights what the camera sees and nothing else. In Blender that is a sun or area light parented to the camera, with `shadow` off.

A night room inside a place whose outside is day shows the global daytime sky in its windows: cover them with dark panes, switch off the daylight sun, and keep shiny dark objects at roughness ~0.9, because a glossy black ball mirrors the sky and reads as blue.

Within the look, one colour world per place (warm red-orange, cold blue, green-gold), saturation 0.45-0.75 inside it. Neon is a look of its own; neon mixed with pastels reads shrill.

## 7. Imported numbers we do not adopt

- `town-story-engine` sets narration at about 4.3 words per second and plans "a new picture about every second". We measured 3.3-3.6 words per second and a median shot of 2.5 s. Ours are measured from 50 videos; theirs are engine defaults. Use ours.
- It also caps shots at 3 s. Our cap is 4 s except the final hold, and our median is 2.5 s. Same direction, different number; `qa.md` holds the one we check.
- Its script skill wants the first sentence at 12 words or fewer. Our hook is six words inside 1.9 s. Their number is a ceiling, ours is the target.
- Its default video length is about 90 s, with 45-60 s for a first video. Ours is a 60 s floor and no ceiling: the story sets the length.
- It ships "one-word captions". Our measured spec is 1-2 words at 0.30 s per word. Neither repo fixes a caption position; `captions.md` does.
- **Depth of field: adopted in this edition, rejected in the Roblox edition.** The measured videos are sharp behind the subject, so the Roblox edition keeps no depth of field. This edition takes their table instead, on the owner's call: background blur by framed height, from 0 px on a wide to 6 px on a close-up by day and 10 px at night, applied per shot with their auto f-stop (`render-bridge.md` §3). Their numbers, not measured by us: [unverified]. It is the one place the two editions disagree on a picture rule, and the difference table at the top of `SKILL.md` says so.
