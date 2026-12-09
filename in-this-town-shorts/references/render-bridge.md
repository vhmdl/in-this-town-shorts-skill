# The render bridge: from an open place to a finished MP4

Imported from `github.com/laSenu/roblox-in-this-town` (`references/pipeline.md`, `troubleshooting.md`, `characters_and_faces.md`, `world_and_light.md`) and condensed for use here. That repo is the production foundation: it knows how Studio breaks. Our numbers stay authoritative for anything editorial (shot length, caption rate, duration); this file is the technical path.

Nothing here renders for you. The render runs on the user's own machine, in Roblox Studio, with the Studio window visible.

## 1. What has to exist before the first frame

- Roblox Studio, current version, with its built-in MCP server switched on: Assistant, the `...` menu, **Manage MCP Servers**, **Enable Studio as MCP server**. Roblox's guide: `create.roblox.com/docs/studio/mcp`. A green dot with a client count means it is live.
- A place file saved under a clear name.
- `StarterPlayer.AvatarJointUpgrade = Disabled`, set by hand once. Without it code poses do nothing at all, because the place uses AnimationConstraints.
- Python 3.10+ and ffmpeg on PATH.

## 2. Two ways in

**Studio's own MCP server** exposes three tools: `list_roblox_studios`, `execute_luau` (with `datamodel_type: "Edit"`), and `screen_capture` (a JPEG of the viewport, optional `camera_position` and `look_at_position`). A chat client connected to it is fine for setup and one-off checks. Loops must not go through a chat: one tool call per frame costs a fortune.

**A script client** is what renders. On Windows the server is `%LOCALAPPDATA%\Roblox\Versions\<version>\StudioMCP.exe`, JSON-RPC 2.0 over stdio, one JSON object per line:

```python
p = subprocess.Popen([mcp_path], stdin=PIPE, stdout=PIPE)
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                   "clientInfo": {"name": "client", "version": "1"}})
send({"jsonrpc": "2.0", "method": "notifications/initialized"})
studios = rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})
rpc("tools/call", {"name": "execute_luau",
                   "arguments": {"code": "return 1+1", "datamodel_type": "Edit",
                                 "studio_id": sid}})
```

- Pick the Studio window by the **place file name**, never "the first one": several windows may be open, and commands then go to the wrong one.
- One process should own the connection. If several scripts need it, put a tiny local HTTP bridge in front.
- A Luau error comes back as text with `isError`, not as an exception.

## 3. The ordered sequence

Run it once end to end on a two-sentence story before the first real video. It finds broken joints in minutes instead of mid-episode.

| # | Step | Done when |
| --- | --- | --- |
| 1 | Connect, list studios, pick the one whose file name matches | `execute_luau("return 1+1")` returns 2 |
| 2 | Load the Luau modules into `_G` with one command | every module returns a table |
| 3 | Build or load the places for this story; strip scripts from any store model | stills of each place look like the place |
| 4 | Build the cast and the face set; count accessories against what you asked for | cast sheet at phone size reads correctly |
| 5 | Write the script, then the voice, then `words.json` (see `audio.md`) | words per second and longest pause reported |
| 6 | Write `plan.json` for **place 1 only**: places, cast, shots, beats, post | plan resolver reports no unknown characters and no shot without a reason |
| 7 | Run the previz stage: character sheet, look and set test, frame strip, count sheet (`previz.md`) | `check_episode.py --plan --previz` reports no fail, and the strip is approved |
| 8 | Render place 1 as a background process, frames named by global index (never before step 7's gate) | frames on disk, no gaps |
| 9 | Assemble place 1, look at it, get the user's yes | approved |
| 10 | Plan, check and render the remaining places the same way | all frames on disk |
| 11 | Assemble the full episode, burn captions, normalise loudness | `out/episode.mp4`, 1080x1920, 30 fps |
| 12 | Run `scripts/check_episode.py` on the finished file | nothing fails |
| 13 | Make the small phone copy and hand over the path | the user can watch it on their phone |

**Everything is code and files.** Studio can crash (a "Device removed" graphics reset happens), and `_G` state is gone after a restart, so keep one command that reloads every module and rebuilds the places, cast and plan from files.

**One frame function.** In Studio, `frame(t)` positions every character, sets animations, faces, poses, effects and light, and returns the camera. It must be a pure function of time: no state carried between frames.

**The voice is the clock.** Script, then voice, then word times, then a plan whose events are anchored to words (`"vanishes#1"` is the first time the word is spoken, plus an offset), resolved to seconds. Every frame is then posed at time t. Never anchor an event to a fixed second you guessed.

## 4. Rendering

Nothing in this section runs before the previz gate has passed: the strip covers every shot and a person has approved it (`previz.md`). A render started to "check the light" is the failure this gate exists to stop, because the look is settled on stills at final settings, not on a partial render.

```python
luau("settings().Rendering.EditQualityLevel = Enum.QualityLevel.Level21")   # "Automatic" drops detail on its own
cam = luau(f"return frame({first_t})"); capture(cam)                       # warm-up: a swapped texture shows one capture late
for i in range(i0, i1):
    if exists(i): continue                                                 # resume and partial re-renders
    cam = luau(f"return frame({i / fps:.4f})")                             # returns "cx,cy,cz,lx,ly,lz"
    img = capture(cam)                                                     # retry up to 5 times; single captures fail
finally:
    luau("workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed; "
         "settings().Rendering.EditQualityLevel = Enum.QualityLevel.Automatic")
```

- **0.3 to 0.9 s per frame.** A 60-75 s video at 30 fps is 15 to 35 minutes. Run it in the background and wait; do not poll.
- Many characters, neon parts and shadow-casting lamps slow it down. Give story lights `Shadows = false` unless the shadow matters.
- The capture is the **viewport**, around 1067x949, so a 9:16 crop is only about 534 px wide before scaling to 1080. Frames come out slightly soft. A bigger Studio window, or a high-resolution device in Studio's device simulator, gives sharper frames.
- Always set the camera back to `Fixed`. A camera left `Scriptable` is saved into the place and breaks the user's mouse look.

## 5. Camera code that survives a turn

```lua
local function angles(d) return math.atan2(-d.X, -d.Z), math.asin(math.clamp(d.Y / d.Magnitude, -1, 1)) end
local y1, p1 = angles(look1 - pos1); local y2, p2 = angles(look2 - pos2)
local dy = ((y2 - y1 + math.pi) % (2 * math.pi)) - math.pi      -- shortest way round
local yaw, pitch = y1 + dy * u, p1 + (p2 - p1) * u
local dir = Vector3.new(-math.sin(yaw) * math.cos(pitch), math.sin(pitch), -math.cos(yaw) * math.cos(pitch))
```

Blend look directions as yaw and pitch angles, never as vectors: opposite vectors cancel and the view tips into the sky or the floor.

Frame size from the vertical field of view: `distance = H / (2 tan(FOV / 2))`, with H the frame height in studs at the subject. Level camera height is eye height (about 4.65 for R6) minus 0.167 H, never below about 2.2. The 9:16 frame is 0.5625 of its height in width, which is why two-shots need the pair 2.5-3 studs apart to fit.

## 6. Faces sharp in Studio

Face decals render coarsely in close-ups. Show the face as an image on a `SurfaceGui` in front of the head:

```lua
local card = Instance.new("Part"); card.Size = Vector3.new(1.25, 1.25, 0.05)
card.Transparency = 1; card.CanCollide = false; card.Massless = true
local w = Instance.new("Weld"); w.Part0 = head; w.Part1 = card
w.C0 = CFrame.new(0, 0, -0.62); w.Parent = card          -- a WeldConstraint shows as a green square
card.Parent = head
local g = Instance.new("SurfaceGui"); g.Face = Enum.NormalId.Front
g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud; g.PixelsPerStud = 400; g.Parent = card
local im = Instance.new("ImageLabel"); im.BackgroundTransparency = 1
im.Size = UDim2.fromScale(1, 1); im.Parent = g            -- im.Image = the face texture
```

Preload every face texture and render one warm-up frame, or the old face shows for a frame.

## 7. Post effects: exactly one owner

```lua
local OURS = { MyCC = true, MyBloom = true, MySun = true }        -- the effects your light preset owns
for _, root in ipairs({ game.Lighting, workspace.CurrentCamera }) do
  for _, e in ipairs(root:GetDescendants()) do
    if e:IsA("PostEffect") and (not OURS[e.Name] or e:IsA("DepthOfFieldEffect") or e:IsA("BlurEffect")) then
      e.Enabled = false
    end
  end
end
```

Keep exactly one Atmosphere. A leftover depth-of-field effect from an earlier tool made every character soft in one project, and depth of field also switches anti-aliasing off, which is why edges crawl.

## 8. Assembly

- Crop and scale each frame, draw captions per frame, pipe raw frames into ffmpeg: `x264`, `crf 16`, `yuv420p`, 30 fps. Mux the voice.
- Captions: every spoken word exactly once and in sync. Assert it in code before rendering; break chunks at punctuation. Size, position and colour come from `captions.md`, not from the repo.
- Loudness: `ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k out.mp4`.
- Make a small phone copy (`crf 23-26`, under about 30 MB) so the user can watch it immediately.

## 9. Quality report before showing anyone

Measure on the finished file, not the plan: resolution and fps, first cut or strong motion by 1.5 s, median shot length, mean brightness, median saturation, single-frame flashes and unplanned jumps, loudness, true peak, silence. `scripts/check_episode.py` covers the list that matters here.

Composition is worth measuring separately, every 0.5 s from the plan: pose the frame, project every visible head into the 9:16 crop, skip heads behind walls, and report people in frame, the biggest head as a share of frame height (close 30%+, medium close 18-30%, medium 10-18%, full 5-10%, wide under 5%), field of view and camera height. In the repo's own runs this was the measurement that explained why a technically clean video felt lifeless.

## 10. Symptom to fix

Condensed from the repo's troubleshooting reference. Everything here is a real failure that has already cost someone a render.

### Picture

| You see | Fix |
| --- | --- |
| Characters near the camera soft, background sharp | a depth-of-field effect is on. Switch off every post effect your preset does not own, before every render |
| Edges crawl or shimmer between frames | no depth of field (it disables anti-aliasing), and capture at edit quality level 21 |
| Faces blocky, eyes like little steps | show the face on a SurfaceGui card, section 6 |
| A glowing green square on every nose | the face card used a WeldConstraint. Use a classic Weld |
| The whole picture slightly soft | the 9:16 crop is about 534 px wide. Bigger Studio window or a high-resolution device simulator |
| Colours shrill | competing hues, not the saturation number. One colour world per place |
| Colours doubled or odd | two colour corrections or two Atmospheres. Keep one of each |

### Camera

| You see | Fix |
| --- | --- |
| Camera inside a tree, a wall or a person | station too close or on the wrong side. Check stills at every station; 12-14 studs for full shots |
| Camera pulled close in front of leaves | tree crowns and lamp posts must not count as obstacles |
| During a big turn the view swings into the sky or the floor | blend directions as angles, section 5 |
| Long turns show parked cars and empty pavement | stay on the old framing and whip over in about 0.27 s, or turn in about 0.6 s |
| Camera at foot height | a ground point was used as the camera position. Lift it to eye height |
| Pans judder | mid-speed pure rotation. Travel with the subject, turn slowly (under about 4 degrees/s), or whip |
| A room is filmed from outside through the window | the wanted side was behind a wall and the opening let the ray through. Invisible blockers in the openings |
| A pillow or a chair fills half the frame | the camera stood inside furniture. Keep 1.2+ studs from props |
| A two-shot shows an empty floor | the pair stands wider than the 9:16 frame. 2.5-3 studs apart |
| A wide shot looks up from below the floor | the level-camera formula went negative. Never below about 2.2 studs |
| The subject slides out of frame during a move | two stations on one subject at very different angles. Blend the look-at point, or cut |
| The camera flies to the other side after a character turns | "front" and "three-quarter" are relative to where the character faces. Use a fixed position after a turn |
| Two backs of heads, or the camera inside a crowd | stage the meeting for the camera: photo pose, over the shoulder, fixed position |
| A seated character's head is cut off | framing heights assume standing people. Lower the camera |
| A face turns away and the character looks faceless | keep look targets within about 35 degrees of the body direction |
| A prop covers the face in three-quarter shots | put props on the side away from the cameras |
| High wide shots show only tree crowns | archive street trees near the action for that shot, like a film set |
| A giant thing does not look giant | bring it closer and film it from low, looking up |
| The video feels lifeless and always one person | eye-level long-lens framing everywhere, and places without their people. Base camera is the player camera, every place gets its people |

### Characters

| You see | Fix |
| --- | --- |
| A hat, hair or dress is missing | R6 silently drops layered clothing, "3.0" items and many newer hair items. Count accessories after building |
| Hair hides the eyes, a moustache hides the mouth | check head portraits; draw glasses or a moustache into the face texture instead |
| The hero reads as the wrong gender | on R6 only hair, face and colour tell. Short hair or a cap; the female face variant |
| Poses do nothing | `StarterPlayer.AvatarJointUpgrade` is on. Disable it by hand |
| Poses stick out sideways during walks | no arm poses during a walk; attach carried props to the torso; start the walk 0.2 s after a pose ends |
| Old animations keep playing | stop foreign tracks every frame; reload tracks after rebuilding characters |
| A character sinks into or floats over the floor | position by the feet and add hip height (about 3 studs). Ground height from a downward raycast at that spot, not one constant per place |
| A character pops from sitting to standing | a state change inside a running shot. Cut on that moment |
| A walker passes through the hero | check fixed lanes against the story marks |
| Heads turn away after someone vanished | others still look at the vanished character. After a vanish, look at fixed points |
| A character arrives in a new place still looking at the old one | reset look, pose and talking state when a character reappears or changes place |
| A character smiles while screaming | one strong face for shouts, no talking mouth |

### Effects and text

| You see | Fix |
| --- | --- |
| Bodies flicker during a vanish | never partial transparency on bodies. Blinks, a white Highlight, neon cubes |
| Hair loses its front layer for a frame | same: no transparency on bodies |
| The pixel burst is invisible | reset reused effect parts to opaque every frame; keep the body until the burst starts |
| Stickers or floating text are missing | BillboardGuis do not appear in `screen_capture`. Use camera-facing parts with a SurfaceGui, or draw the overlay in assembly |
| A sign's text is blank | the SurfaceGui faces the wall. Check the front face in a still |
| Faces almost black at night | blue hour plus a fill light that follows the camera |
| A night room shows a blue daytime sky in its windows | cover them with dark panes; keep dark objects at `Reflectance` about 0.04 |
| Long words on a sign are cut off | `TextScaled` stops at 100 px. Lower `PixelsPerStud` |
| Text or a prop appears far too early | the word anchor hit an earlier occurrence of a common word. Use `word#2`, `word#3` |

### Studio, MCP, Luau

| You see | Fix |
| --- | --- |
| "Failed to parse command code" for a whole file | a `--` comment before `end` on the same line. Put comments at line ends |
| "attempt to index function with ..." after an update | an older module stored a function where a table is expected. Overwrite non-table leftovers on load |
| Commands go to the wrong Studio | several windows open. Select by place file name |
| Everything is gone after a Studio restart | `_G` lives in memory. One command reloads all modules and rebuilds from files |
| Studio crashed, "Device removed" | a graphics driver reset. Let the user press OK, never force-close, save often |
| White or empty captures | the Studio window was covered or minimised. Keep it visible |
| Every call times out while Studio looks fine | Studio has been covered for a while. Bring it to the front |
| Mouse look stops working after a render | the camera stayed Scriptable. Set it back to Fixed |
| A store model brought scripts | Creator Store models carry scripts (one cafe had 50). Strip every script, ClickDetector, ProximityPrompt, Sound and Remote |
| Faces missing after a Studio update | Studio installs into a new version folder. Copy the face textures into the new one |
| Catalog search returns HTTP 429 | rate limit. Wait, retry, search less at once |
| Terrain pokes through roads | terrain snaps to 4-stud cells. Carve it under roads, or use parts only |
| Lights blow out a room | fewer lamps, lower brightness. Check one still |
| Rendering slows to 0.8+ s per frame | many characters, neon, shadow-casting lamps. `Shadows = false`, archive unused characters |

### Voice and captions

| You see | Fix |
| --- | --- |
| Numbers take forever and captions show digits | digits in the script. Write numbers as words |
| Captions drift from the voice | `words.json` does not belong to the voice file. Regenerate both together, and make assembly refuse mismatched pairs |
| Video too quiet | normalise to about -15 LUFS in assembly |
| The recording does not match the script | the speaker changed words. Edit the script to what was said and align again |

## 11. Scope and licences

This skill does not render anything and says so: the frames come from a Roblox Studio pipeline on the user's machine, with the Studio window visible. What is here is the sequence, the traps and the numbers.

The imported material needs its licences checked before anything is redistributed. The production kit describes `laSenu/roblox-in-this-town` as MIT, but the repository page showed licence **"Other"** when this was written; the repo does carry a `LICENSE` file, so read it rather than trusting either summary. `town-story-engine` ships its own licence plus third-party assets with their own terms (sound effects from Kenney under CC0 and from BigSoundBank, textures and animations under Roblox's terms), listed in its `assets/sfx/LICENSES.md`. Copy procedure, not files, unless a licence clearly allows it.

## 12. Imported numbers we do not adopt

The repo's own editorial defaults are not ours, and ours are measured. Where they differ:

- It plans a 74 s episode with 46 shots (median shot about 1.6 s) against our ~26 beats at a 2.5 s median shot. Use its machinery, not its cadence.
- It measures "share of time in shots of 3 s or longer" as a quality signal; our sample has a median shot of 2.5 s and no shot over about 8 s, so that metric does not transfer. `qa.md` holds the numbers we check.
- It treats caption size, position and colour as pure style. We have a measured spec: 1-2 words, 0.30 s per word, bottom third, 340 px up. Ours wins by default; break it only if the user asks.
- It suggests two or more people in frame "40-60% of the time" as a production target. Our measured floor is two or more people in at least 25% of shots. Different metrics, both useful: ours is the floor, theirs is the aim.
