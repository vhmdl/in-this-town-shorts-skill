# Cast and places: building the 1-3 characters and the town

Our measured cast and place rules are the authority here (`formula.md`). What this file adds is how to actually build them: the character construction path and the face set from `github.com/laSenu/roblox-in-this-town` (`references/characters_and_faces.md`, `references/world_and_light.md`), and the character-swap tooling from `github.com/CocajolaOffical/town-story-engine` (`CHARACTERS.md`).

## 1. What the cast has to be

- **1 to 3 recurring characters per story.** Not more. The sample's accounts carry one hero plus one or two partners, and side characters return rather than new faces appearing.
- **One signature clothing item each.** A blue police cap with a gold star, a white tank top, a red headband, a school uniform. That single item is what makes the character findable in a wide shot, from the back, on a phone.
- **Faces are discrete state swaps**, never rigging: two black dot eyes and a line mouth, switching between neutral, sad and smiling. The measured videos swap a prepared state; nothing moves in between.
- **Crowds of 10+ only in street and field shots.** Interiors hold two or three people.
- **The same character keeps the same clothes and colours** across every shot and every video on that account. Between accounts the characters differ completely while the vocabulary stays the same.
- Body: blocky, head large against the body (about 1:2.5), cylindrical or cubic limbs, no visible joints, hands often undefined.

## 2. Building a character

**R6 body (6 blocks).** It is the classic look of the genre, it is simple to pose, and Roblox's own R6 animations fit it. R15 bends at elbows and knees but needs its own rest-pose table and animation ids; pose code written for R6 assumes R6.

Dress it by code, like the avatar editor:

1. Build a `HumanoidDescription`: skin colours, classic `Shirt` and `Pants` ids, accessory id strings for `HairAccessory`, `HatAccessory`, `FaceAccessory`, `NeckAccessory`, `BackAccessory`.
2. `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`.
3. Remove the generated `Animate` script, keep the `Animator`.
4. **Count the accessories against what you asked for.** R6 silently drops layered clothing, "3.0" items and many newer hair items. Rigid accessories work. Replace what went missing with a rigid item or a classic shirt.

Find items with the public catalog search (`catalog.roblox.com/v1/search/items/details?Category=...&Keyword=...`), then a thumbnail sheet, and pick by eye: check every shirt thumbnail for text and for wrong cuts. Space the requests out; the API answers HTTP 429 when pushed. Prefer items made by Roblox itself where they fit. Never load other players' avatars, and never use Toolbox characters: they carry hidden scripts and someone else's look.

**Only hair, face and colours tell gender on R6.** Short hair or a cap reads male; long hair or a ponytail plus the female face variant (small lashes, finer brows) reads female. Check it on a cast sheet before committing: a test hero with soft features and no cap was read as a woman.

**Colour discipline.** Every main character owns one strong saturated colour, different from the other mains and from the place's colour world, so each is found at a glance. Side characters and the people of a place wear calmer tones. Vary skin tones. No neon, no mixed patterns, no shirts with text: all three read as shrill or unreadable on a phone. Judge the colours on the cast sheet in the place's real light, because a colour that pops by day can turn muddy at night.

**The swap tool.** `town-story-engine` builds characters by mixing parts of existing ones, which is the fastest route to a new side character: `new_character.py coach --like dad --shirt-from principal --hair-from gary --skin brown --height 1.15`. Height 1.0 is a kid, 1.1-1.2 a grown-up. It ships 33 ready characters and can also take a clothing template image or a catalog id. Its own warning is worth repeating to any user: it never needs their password or their `.ROBLOSECURITY` cookie, and anything that asks for those is stealing the account.

**A ready cast of real catalog ids.** The same repo ships 33 recipes whose shirt, pants and accessory ids are real catalog items, already checked to stand together on one cast sheet. Take the ids, not their files: nothing in that repo is a `.rbxm`, and its renderer is Blender EEVEE, not the engine. Each row is a `HumanoidDescription` in disguise (skin colour, classic shirt and pants ids, accessory ids, height), so you assemble it in Studio with `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` and the engine returns a real Roblox avatar. Its other look (35 more recipes) is not on this list, because those clothes are painted onto the texture atlas by code instead of bought. Rows share pieces on purpose (four characters wear pants `4158128641`), which is part of why the cast reads as one town. The ids were checked live against `thumbnails.roblox.com` on 2026-12-09 and still resolve as Shirt, Pants and HairAccessory; re-check an id before you rely on it.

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

All six body parts take the one skin hex in each row. Height is the R6 scale: 1.0 a kid, 1.1-1.25 a grown-up, 0.85 a small child. The accessories are hair and hats that survived on R6; count them after the model is built (above) instead of trusting the row.

## 3. The face set

Roblox moved its classic faces to 3D heads in March 2026 and the classic face ids are no longer reliable, so draw your own set. Python plus Pillow is enough.

The 12-expression map in `town-story-engine` is not a set to take: `tools/classic_faces.py` builds it by downloading Roblox's own catalog face images (neutral is asset `144075659`). That is Roblox's art and our rule is to draw our own, so the expressions below are the spec instead.

- 1024 x 1024 PNG, transparent, features inside the middle ~70% (that is roughly what the head shows). Eyes at 40-45% height, mouth at 62-68%.
- Simple and readable wins: solid dot or oval eyes with a tiny highlight, strong brows, simple mouth lines. The expression comes from the brows and the mouth, because a blocky head has nothing else.
- About 25-30 expressions: neutral, three talk shapes (only the mouth changes, for lip sync), blink, smile, grin, laugh, happy, smug, side-eye, bored, worried, sad, cry, angry, furious, shocked, scared, surprised, suspicious, determined, nervous, sleepy, evil, confused, embarrassed, love, dead. A male and a female variant.
- Draw thick strokes as filled polygons, not wide lines: wide lines come out jagged. Check every face at phone size (about 96 px) before using it.
- Make expressions bigger than life: tiny pupils for shock, huge eyes for love, a sweat drop, blush, a tear streak, sharp brows for a villain, heavy lids for tired.
- Give each main character one face of its own that carries its attitude (a smug half smile, a permanent bored stare), not only the shared set.
- Draw your own version of a kind of expression. Never a known meme image and never another creator's face.

**Face dosing.** A calm talking face most of the time, with blinks, and mouth shapes switching every ~0.12 s on spoken lines. Shock at most about twice per video. Big expressions only at turning points. Characters near an event react 6-8 frames after it, head first, then body.

**Showing them sharp in Studio:** see `render-bridge.md` section 6. The short version is a `SurfaceGui` on an invisible card 0.62 studs in front of the head, joined with a classic `Weld`, `PixelsPerStud` about 400, textures preloaded, one warm-up frame before the real render.

## 4. The places

**2 to 5 places, revisited from new angles.** Big stories return to the same place rather than opening a new one at every cut. Our measured vocabulary, in the order worth building:

1. **Main road**: grey asphalt, double lane markings in white and yellow, sidewalks, a lamp post. The camera moves through it at ground level.
2. **Detached house**: short lawn, fence, gate, two-storey house. This is the hero's place.
3. **Brick store**: glass front, a sign, a door that closes. Built for the sale that gets cut in half.
4. **Chain-link fence**: walks through the foreground as depth. The strongest single signal that a shot is framed rather than an overview.
5. **Sports field with a scoreboard**: grass, lines, a board that reads a number. Built for the countdown.
6. **Forest and waterfall**: water, trees, broken light. For quiet or for a disappearance.
7. **Interiors**: kitchen with a microwave, bedroom, living room. Not needed in every episode, and not a winner trait: an interior appears in 4 of 10 winners against 12 of 19 low-view videos, so build one when the story needs the room, not because it looks like the format.

**Build places as code**, one builder function per kind (`build_street`, `build_room(kind)`), everything under one folder, runnable again. Put walls and solid buildings in a `Buildings` sub-folder, because the camera collision check only needs those; furniture and props go elsewhere.

**Interiors are film sets with one open side**, no fourth wall, and the cameras stand on the open side. Real materials (wood planks, fabric, plaster), windows with light coming in by day or dark blue at night, one warm practical lamp, and a floor apron in front of the open side so wides do not show the void. Put invisible blockers in window openings or the camera check slips through them.

**Export named anchors** for every spot a story uses (`cafe_front`, `bed`, `desk`, `door`, `seat1`), so the plan says "hero at bed_side" instead of coordinates.

**Ground height comes from a downward raycast at the spot**, never one constant per place: roads sit lower than sidewalks, and characters placed with the sidewalk height float over the road.

**Store models carry scripts.** Load them with `game:GetObjects("rbxassetid://...")`, then strip every `LuaSourceContainer`, `ClickDetector`, `ProximityPrompt`, `Sound`, `Remote*`, `Bindable*` and `Tool`, and anchor every part. One cafe model carried 50 scripts. Keep loaded models in `ServerStorage` and clone the pieces you need into the scene.

Their own converter shows what an imported model is worth as a description of a place: one Creator Store playground arrived as 204 parts, 91 wedges and 30 unions, and the conversion skipped 65 parts and failed on 23 meshes, with every union collapsed to a bounding box (`assets/models/*/model.json`). A model file is not a reliable map of what the camera will see. Build the place in code.

**Before placing cameras**, walk the camera path: trees, lamp posts, awnings, newspaper stands. Archive the pieces near the action into a folder (do not delete them) and put them back later, the way a film set hides what the lens would hit.

## 5. Life in the place

Every place has its people, doing what the place is for: customers in a queue and at tables, coworkers behind the counter, kids in the cafeteria, people at the bus stop. Stage them in depth (foreground, middle, background) so the base camera always sees some of them. A shop with nobody in it for 15 seconds reads as a dead set.

Our measured floor is two or more people visible in at least 25% of shots (`formula.md`). The imported production target is 40-60% of the time. Different metrics: ours is the floor, theirs is the aim.

Each of them loops the place's activity (eats, waits and looks around, carries, works); one or two come and go. They never cheer, dance or run into the lens. They react to the event together, head first, about 0.25 s after it and slightly staggered, then calm down during the punchline. Streets get walkers and one or two cars on top of the people who belong there.

Crowds ("a thousand people") are clones of extras you already built, placed in rows or groups, switched between a few states on the beats: face, pose and a prop per state, all as a function of time. Around a hundred clones render fine.

Story props are code too: build them in a dressing step per story, and attach hand props to the joints every frame after posing, because a joint change moves the limb at once.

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

**Faces must stay readable in every mood.** Real night light leaves faces almost black. The fix that worked: blue hour plus a `PointLight` (`Shadows = false`, Range ~16, Brightness ~1, slightly cool white) on an invisible part placed a few studs in front of each frame's camera, pointing at the subject. It lights what the camera sees and nothing else.

A night room inside a place file whose outside is day shows the global daytime sky in its windows: cover them with dark panes, switch off the daylight spots, and keep shiny dark objects at `Reflectance` about 0.04, because a black ball at 0.22 mirrors the sky and reads as blue.

Within the look, one colour world per place (warm red-orange, cold blue, green-gold), saturation 0.45-0.75 inside it. Neon is a look of its own; neon mixed with pastels reads shrill.

## 7. Imported numbers we do not adopt

- `town-story-engine` sets narration at about 4.3 words per second and plans "a new picture about every second". We measured 3.3-3.6 words per second and a median shot of 2.5 s. Ours are measured from 50 videos; theirs are engine defaults. Use ours.
- It also caps shots at 3 s. Our cap is 4 s except the final hold, and our median is 2.5 s. Same direction, different number; `qa.md` holds the one we check.
- Its script skill wants the first sentence at 12 words or fewer. Our hook is six words inside 1.9 s. Their number is a ceiling, ours is the target.
- Its default video length is about 90 s, with 45-60 s for a first video. Ours is a 60 s floor and no ceiling: the story sets the length.
- It ships "one-word captions". Our measured spec is 1-2 words at 0.30 s per word. Neither repo fixes a caption position; `captions.md` does.
