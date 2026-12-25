---
name: cinematic-animation-studio
description: "Direct and produce original vertical cinematic block-character 3D shorts in Blender. Use for character creation, live graphic facial acting, storyboarding, environments, lighting, Higgsfield or local GLB intake, shot previews, collision checks, rendering, captions and final assembly. Prefer this over the legacy In This Town editions for cinematic fantasy or miniature drama."
---

# Cinematic Animation Studio

Read [AGENTS.md](AGENTS.md). This independent Blender path is not a Roblox replica or a provider-dependent video generator. Use original characters and sets. Keep legacy editions available for their narrower measured genre.

## Entrypoint and workflow
Require Python 3, Blender (tested locally 4.3.2; upstream targets 5.x), FFmpeg and FFprobe. From this directory:

    python scripts/studio.py init my_project
    python scripts/studio.py validate my_project
    python scripts/studio.py prepare my_project
    python scripts/studio.py render my_project --mode stills --width 360 --samples 8
    python scripts/studio.py render my_project --mode motion --width 360 --samples 8
    # Only with user approval of the matching full motion preview:
    python scripts/studio.py render my_project --mode final --approve APPROVED_SHA

Pass --blender "C:/path/to/blender.exe" before subcommand if necessary. Use an episode workspace outside this skill folder.

1. Brief: approve original story, audience, look profile and cast. Read original visual references; use the legacy research only where its specific genre assumptions fit.
2. Cast: build/review one versioned facial and body identity per recurring character. Make full body turnaround, close-ups and expressions under different lighting. See [character and acting](references/character-acting.md). Use procedural local character creator first; import original assets for detailed hair and outfits rather than regenerate per shot.
3. Asset intake: follow [provider guide](providers/higgsfield.md) to discover Higgsfield tools, verify costs, generate only approved batches, keep local GLB and rights record. A paid provider is not required. Validate topology; do not silently swap stand-ins.
4. Stage: read [lighting and camera](references/look.md). Design environment, lighting and camera according to narrative. Use built-in sets and actual material/light functions; add custom original set code when needed.
5. Timeline: write project.json and shots.json as in [plan contract](references/plan.md). Use actual narration alignment if supplied. Define gaze, reaction trigger/intensity and meaningful holds. No fabricated audio data.
6. Review: validate, prepare, render stills; inspect faces, material, shadows, alignment and report.json. Fix intersections and other defects; render complete motion preview at the intended fps. Inspect audio and visual continuity. Obtain user approval before final.
7. Render and deliver: use complete matching hash; verify frame count and fps. Inspect the finished video. Keep editable cast, shot .blend, source data and assets. Do not pass off unfinished preview as final.

## On-demand reference library
- [Production rules](AGENTS.md)
- [Workflow and supported runtime](references/workflow.md)
- [Characters, face, poses](references/character-acting.md)
- [Lighting/materials, camera and HDRI](references/look.md)
- [Plan fields and audio](references/plan.md)
- [Higgsfield and local GLB](providers/higgsfield.md)
- [Upstream integration and licenses](vendor/NOTICE.md)
- [Original example project](examples/)

If an absent feature is needed, implement and test it instead of claiming a reference supplies it. Preserve the user's existing creative workflow. A true direct-code renderer and Roblox Studio are separate routes, not alternate shader names for Blender.
