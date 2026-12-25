# Upstream sources and licenses

Source code and reference excerpts in this directory are vendored from the following MIT-licensed upstream repositories. Their corresponding LICENSE files are retained. These revisions were inspected and selected; no third-party character models, HDRIs, sounds or proprietary game assets were added to the new studio.

| Source | Pinned revision | Integration |
| --- | --- | --- |
| [aaksa/robloxanimax](https://github.com/aaksa/robloxanimax/tree/ed72f12d114a4b1d0ac1a44b71803323dd7879c2) | ed72f12d114a4b1d0ac1a44b71803323dd7879c2 | `blender/anima.py` for Toy body pose/locomotion, Cam and mood; optional acting, caption, voice, edit and asset preparation references |
| [aaksa/cinematicanimation](https://github.com/aaksa/cinematicanimation/tree/3327fcfc6a4ee938177205ab9a5abe9484bcd6d6) | 3327fcfc6a4ee938177205ab9a5abe9484bcd6d6 | `blender/cine_kit.py` for geometry, materials and lighting utilities; optional look-development and finishing references |
| [Stupi9/snx-style-skills](https://github.com/Stupi9/snx-style-skills/tree/affe29e42654095e8f1b78f024f06ea5725be860) | affe29e42654095e8f1b78f024f06ea5725be860 | Sampled overlap checks using Blender BVH helpers; optional camera reference |

The new studio owns its orchestration, original character geometry, live face, set construction, GLB adapter, QA and examples. `blender/compat.py` bridges selected upstream behavior to Blender 4.3.2. Vendored optional scripts and reference files are not automatically executed, may require additional tools, and were not individually verified. In particular the original Meshy intake and cloud voice flows are not required by the studio renderer. Do not interpret a software license as a license for third-party assets, provider outputs, or trademarked artwork.

Higgsfield, local assets and HDRIs require their own verified rights records. Use approved original assets only. Preserve notices in downstream distributions.
