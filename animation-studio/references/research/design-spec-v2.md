> **Archived research and design proposal (pre-implementation).** This is not the active rule file; use the studio AGENTS.md and SKILL.md. Implementation status in this proposal is historical; see tests/RESULTS.md for the actual subsequent tests. Candidate sources and hypotheses are not confirmed creator settings.

# Cinematic Block-Character Animation — Production Rules v2
Proposed agent handoff for the existing in-this-town-shorts-skill repository.
Status: specification, not a tested renderer or an installed skill.

## 1. Scope and precedence
Create original cinematic block-character stories, with original or appropriately licensed characters, sets, effects, audio, and designs. Do not reconstruct the reference creators' characters, scenes, scripts, music, or exact shot sequences. Treat references as visual analysis, not source assets. Use this document as the project-level AGENTS.md policy; keep skill workflows and detailed look-development recipes in separate files. These policies override incompatible legacy visual defaults (flat materials, categorical DOF bans, mandatory daytime, universal exposure targets, fixed three-state faces). A recipe is a starting point, not proof of the creators' actual production settings.

### Mandatory rules
1. The workflow MUST choose a renderer, project framerate, resolution, vertical camera fit, asset provenance policy, and look profile before generating shots. Never silently switch frame rates.
2. Every shot MUST name its narrative purpose, subjects, emotional change, gaze targets, actions, camera motivation, light sources, focus subject, and transition. No generic adjectives in place of actionable staging.
3. Every speaking line MUST use timestamps obtained from the recorded/generated final narration. Estimate timing only for draft animatics; never claim estimates are alignment.
4. Every primary character MUST have an approved versioned character sheet, consistent proportions, rig, material palette, and expression sheet. No shot-by-shot regeneration of the cast.
5. All shaders, animation controls, environment assets, and rendering stages referenced in instructions MUST exist and be executable. Preflight missing modules, dependencies, and assets. Fail rather than invent results.
6. Use original, properly licensed, or user-provided assets. Record source, license, and redistribution restrictions. Don't distribute proprietary Roblox catalog assets or third-party rig packs without permission.
7. A preview MUST be approved before full rendering. Provide a contact sheet of key moments plus an actual motion preview with audio at representative resolution and the chosen frame rate.
8. Every shot MUST pass technical checks for camera presence, duration, file naming, missing textures, invalid transforms, frame range, severe clipping, character intersections, and lighting continuity. Visual review is still required, especially for expressions, intersections, and shot readability.
9. No arbitrary global cut-length, brightness, saturation, expression amplitude, or camera-motion mandate. A slow or dark shot may be intentional if it remains readable.
10. Render per shot, save intermediate scenes and logs, assemble using the approved EDL, and verify the final output against audio, captions, frame count, resolution and duration.
11. Keep material and lighting decisions editable in source scene files. Pin renderer/dependency versions. Use deterministic random seeds for incidental motion.
12. Never infer creator-specific implementation from appearances alone. Distinguish observed evidence, hypotheses, experiments, and confirmed results.

## 2. Recommended repository structure
```text
AGENTS.md
skills/
  cinematic-blender/SKILL.md
  cinematic-code/SKILL.md
references/
  visual-profiles.md
  lighting-and-materials.md
  character-design-and-acting.md
  camera-and-staging.md
  caption-and-audio.md
  research-evidence.md
  asset-licenses.md
profiles/
  fantasy-cinematic.json
  miniature-drama.json
schemas/
  character.schema.json
  shot.schema.json
  episode.schema.json
runtime/
  blender/          # actual bpy scene compiler, rig, animation, lighting, rendering
  code/             # standalone Three.js alternative, if implemented
  common/           # validation, timing, captions, assembly
assets/
  originals/
  licensed/
  rigs/
  materials/
  sets/
  actions/
tests/
  lookdev/
  acting/
  collisions/
  integration/
examples/
  original-10s-scene/
```

Skills should be routing/workflow documents, not dumping grounds for all research. Only load the references needed for the current operation. Fix frontmatter in the existing skills with a quoted description or a YAML block scalar. Verify required files exist before describing them as implemented.

## 3. Two independent look profiles
Fantasy cinematic: angular characters, deliberately modeled collars/capes/metal accessories, stylized illustrated eyes, rich architectural environments, warm/cool contrast, glowing magic, volumetric shafts where useful. Avoid copying any specific creator designs.

Miniature drama: chunky but slightly beveled toy-like geometry, simple graphic eyes with readable eyebrows, clumped hair, fabric details, warm interiors, controlled practical lights, relational composition, restrained emotional acting. Use expressive posture over extreme face changes.

### Lighting recipes (hypotheses to test, not measured values)
Use relative lighting levels and verify with test renders; wattage depends on scene scale, emitter size and geometry. Color temperature is a starting cue; use intentional stylized tints when called for.

| Preset | Key / fill / practical | Initial target |
|---|---|---|
| Day exterior | Off-axis sun, sky fill, environment bounce | Sun elevation 30–55°, 1–4° angular softness; linear key-side to shadow-side ratio roughly 2:1–4:1 |
| Moonlight | Cool key or rim; subtle blue ambient; warm windows where motivated | Directional contrast roughly 3:1–6:1; retain readable face |
| Warm interior | Warm area source motivated by lamp or window; cooler fill | Practical warmth around 2700–3500 K, cool fill; 2:1–5:1 contrast |
| Magical danger | Emitting artwork/material + actual colored lights to cast spill | Red/orange local illumination, cool counterlight if motivated; localized glow, not whole-frame red |
| Hero reveal | Rim/backlight motivated by bright opening; modest fill | Separate silhouette from environment; keep expression legible |

Ratios are intended linear illumination/image comparisons on controlled swatches, not arbitrary sRGB pixel division. Adjust for palette and artistic intent. Calibrate a neutral gray swatch, skin/toy material, hair and cloth under each preset. Store presets as editable Blender collections or equivalent code objects.

Shadow policy: ground contacts, under hair and chin, inside collars, below props, seated characters. Softness follows emitter size; avoid floating characters and black crushed shadows. Use Cycles indirect lighting or validated Eevee probes/ray tracing for bounce where practical. Watch shadow leaks, thin geometry, unstable jitter and excessive ambient-occlusion halos. Treat computationally cheap AO as supplementary, not a replacement for shadowing.

Color management: compare AgX medium-high contrast and Standard on the actual material swatches, then lock one view transform per profile. Do not impose saturation on every shot; protect highlights and preserve dark colors. Test final vertical encoded video as well as source render.

## 4. Modeling, materials and character sheets
Use block proportions intentionally; bevel about 0.5–2% of relevant edge width as a starting test, not a mandatory geometry ratio. Keep silhouettes crisp; weighted normals where appropriate. Model visually important lapels, hood, drawstrings, cuffs, hair clumps, shoe layers and props. Use textures for fine surface details, geometry for significant silhouettes. Avoid photoreal pores, noise or oversized bevels.
- Toy skin/plastic: try roughness 0.4–0.6, nonmetal; customize per character.
- Hair: modeled clumps with selected highlight bands, roughness around 0.25–0.45.
- Fabric: 0.55–0.85; restrained weave/bump.
- Metal: use metallic response only on actual metallic sections, initial roughness 0.2–0.4.
- Base color textures sRGB; roughness/metalness/normal textures non-color, correct normal-map settings.
All values are lookdev seeds, not claims about the TikToks.

Required character sheet:
- Front, 3/4, side, rear, matched scale and neutral lighting.
- Face close-ups, neutral expression, multiple angles.
- Swatches, proportions, silhouette and accessories.
- Approved rig definition, joint names, root, head, torso, arm/leg controls, wrist/foot IK and grip/hand shapes where needed.
- Individual brows, eyelids, pupil/gaze, mouth controls; choose face textures, curves, geometry, shape keys or a hybrid that looks correct under the chosen camera.
- Expressive states at low / medium / high intensity: neutral, amusement, concern, sadness, suspicion, surprise, determination. Specify when each is appropriate.
- Check face at close-up, mid-shot and final encoded phone resolution, plus in day and night lighting. No floating facial decals, clipping or stretched profiles.

For background characters a cheaper rigid rig is acceptable. Hero rigs require enough articulation for poses, gripping, sitting, contact and directional gaze. Do not force realistic human facial motion onto an intentionally graphic face.

## 5. Acting and motion
Define emotional trajectory for each character. Each moment has a primary actor or visual focus; listeners respond independently. Animate intentional changes rather than continuously shaking every body part. Avoid synchronized blinks, identical shock reactions and automatic full-intensity expressions. Make gaze target explicit; establish eye line before rendering.

Example concern beat at 30 fps (illustrative, not universal):
- f0–17: neutral, listening, breath/held pose.
- f18–20: gaze shifts toward the object/person when the information arrives.
- f20–24: one eyebrow lifts or pinches modestly, small head tilt.
- f23–28: slight posture change with delayed torso response, tiny mouth change.
- f28–44: hold the changed expression, allow the audience to read it.
- after f44: resolve, look away, or transition according to story.
Test low intensity first (e.g. 0.15–0.35 on normalized rig controls), modest head turns and asymmetry. Increase only if unreadable. Do not prescribe the exact sample timing to all shots. Characters may remain still; add blinking and breathing only when they serve the performance.

Keep feet planted when required and pose against seats/props. Check intersections over full motion, not just keyframes. For action: anticipation, readable silhouette, acceleration, follow-through, and recovery. Add separately controlled secondary motion to cape, hair, or floating items where appropriate. Use hand-to-prop constraints, camera-facing quality checks, and non-destructive Actions/NLA or equivalent clips.

## 6. Camera and composition
Choose camera angle by what the audience should feel or learn. Use world establishing shot -> relational medium -> reaction close-up only when that sequence tells the story; do not make every shot identical.
- Wide environment: try 24–35 mm equivalent or explicitly declared FOV.
- Dialogue: try 40–55 mm equivalent.
- Character portrait: try 60–85 mm equivalent, focus eyes.
- Hero/villain: consider low angle; vulnerability may use higher / separated framing.
- DOF: optional; test f/4–8 when physical scale makes that reasonable. Never blur important story elements.
- Use consistent vertical sensor fit or explicit horizontal/vertical FOV, and protect caption safe areas.
- Track eye-line continuity and screen direction. Dolly/push-in only when motivated. Static camera can be stronger.
- Foreground, midground, background separation via geometry, scale, light, hue, fog, focus and relative motion; avoid uniform lighting.

## 7. Shot specification example
```json
{
  "id": "S03",
  "profile": "miniature-drama",
  "fps": 30,
  "duration_frames": 90,
  "story_purpose": "A young messenger realizes a delivery is important",
  "set": "original_academy_library",
  "actors": [
    {
      "id": "messenger_v1",
      "gaze_target": "compass_on_desk",
      "beats": [
        {"frame": 0, "emotion": "neutral", "intensity": 0.1},
        {"frame": 18, "emotion": "concern", "intensity": 0.28},
        {"frame": 44, "emotion": "determination", "intensity": 0.30}
      ],
      "action": "look down, small head tilt, grip envelope, hold"
    }
  ],
  "camera": {
    "framing": "medium_close_up",
    "vertical_fov_deg": 37,
    "focus_target": "messenger_v1.eyes",
    "movement": "subtle_push_when_compass_glows"
  },
  "lighting": {
    "preset": "warm_interior",
    "key_source": "left_window",
    "practicals": ["desk_lamp", "compass_glow"],
    "notes": "warm cheek light, cool background fill, grounded contact shadows"
  },
  "audio": {"narration_track": "final_voice.wav", "alignment": "final_words.json"},
  "validation": ["eye_line", "hands", "desk_contact", "caption_safe_area"]
}
```
Schema should constrain valid IDs, frame ranges, available assets, light presets, and rig channels. Example data must be validated by implementation, not hard-coded as a universal template.

## 8. Renderer design
Preferred: Blender Python CLI (bpy), a pinned tested Blender version, FFmpeg. Use MCP for live inspection, preview renders and contextual editing if helpful, not as a requirement for every render. MCP must run in a bounded project, avoid injecting credentials, and not blindly execute downloads. Save scene files, logs and render manifests.

Optional direct-code engine: Three.js/WebGL, headless browser rendering, a Remotion/FFmpeg assembly pipeline, glTF rigs and animations, environment maps/physically based materials, shadow bias/contact shadow tests, bloom, DOF and fog selectively. Fix exposure/color handling, transparency order, projection and deterministic time. This is a real alternate renderer; Roblox Studio is a separate third option with different material/render constraints. Share episode schema and design assets where licensing and formats permit, not every shader setting.

Hardware starting tests: 540x960 proxy motion, then 1080x1920 selected keyframes, then a finished short. Benchmark one worker before parallelism; choose samples/shadows based on actual GPU memory and visual results. Use denoising carefully when appropriate. Do not promise render time without a benchmark.

## 9. Required validation exercise before a full production
Create a completely original 8–15-second short about a messenger receiving a tiny glowing compass in a library. Include a day or warm-interior medium shot, a subtle reaction close-up, a magical colored practical shot and a small body/hand action. Test two candidate looks on the same original scene with the same cast.
1. Confirm all asset and script paths.
2. Render character sheet and six lookdev stills across day/night/interior.
3. Compare a neutral and low/medium concern close-up.
4. Render motion at the chosen fps; inspect eye, hand, foot, prop, caption and camera timing.
5. Render a lighting test with emitter spill, contact shadows, and a controlled rim.
6. Review after vertical H.264 encoding on a phone.
7. Record failures, fixes, measured render time and memory, then approve or iterate.

Prioritize look quality and correctness above story length, publishing cadence or automated generation volume.

## 10. Evidence and resources
Repository under audit:
- https://github.com/vhmdl/in-this-town-shorts-skill
- https://github.com/vhmdl/in-this-town-shorts-skill/blob/main/MANIFEST.md

Candidate independent public implementations to inspect, version pin and test — not verified original creator pipelines:
- https://github.com/aaksa/robloxanimax — layered face controls and pipeline candidate.
- https://github.com/aaksa/cinematicanimation — stylized cinematography and miniature lookdev candidate.
- https://github.com/Stupi9/snx-style-skills — style/camera/3D validation candidates.
- https://github.com/playlikemen/roblox-reels-skill — true direct-code alternative candidate.
- https://github.com/ahujasid/blender-mcp — inspect current project details before installing; community MCP route.
- https://docs.blender.org/manual/en/latest/ — renderer, shadows, color management, Python workflow.
- https://polyhaven.com/ and https://ambientcg.com/ — CC0 assets and materials.
- https://quaternius.com/ — inspect license for each animation/model pack; retarget to custom rigs.
- SoftGB Roblox starter rig: inspect current license; personal/commercial use is not permission to redistribute the rig or faces.

Research limits: sampled video observations and browser-based document/manifest audit; no local repository build or render was executed. No confirmed original creator scene files or exact technical settings. Reference images and time-based readings are not a complete motion analysis. All proposed numerical settings require look-development testing.
