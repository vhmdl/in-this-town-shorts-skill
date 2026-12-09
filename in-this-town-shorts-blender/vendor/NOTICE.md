# What is vendored here, and what its licence allows

The code in `vendor/` and the characters in `assets/` come from **Town Story Engine**:

- `https://github.com/CocajolaOffical/town-story-engine`
- commit `709befbdfc002d8065014fffa1e86fe174f5b930`, 2026-11-27, cloned 2026-12-09
- MIT licence, Copyright (c) 2026 Town Story Engine contributors. The full text is `vendor/LICENSE` and it travels with every copy of this code.

Vendored, unmodified:

| file | why it is here |
| --- | --- |
| `build_avatar.py` | recipe → `avatar.json` + atlas + face + accessory textures |
| `rbx/composite.py` | composites shirt and pants into the engine's 2048x1024 atlas |
| `rbx/mesh.py` | Roblox `.mesh` parser |
| `rbx/rbxm.py` | Roblox `.rbxm` reader (accessories arrive as models) |
| `rbx/fetch.py` | catalogue download with an on-disk cache, keyed by a Roblox Open Cloud API key |
| `rbx/outfit.py` | the painted-outfit alternative (not used by the included cast) |
| `settings.py` | finds Blender and reads `keys.env` |
| `blender/rbx_import.py` | `avatar.json` → a posable R6 rig in Blender |

`assets/avatars_classic/` (33 baked characters) and `assets/recipes/` (their recipes) are the project's own bundled cast, taken from the same commit.

**MIT covers the code and the docs.** It permits use, change, redistribution and commercial use, on one condition: the copyright notice and permission notice ship with any copy or substantial portion. That is why `LICENSE` sits here.

**MIT does not cover the characters.** Their README is explicit: *"Included third-party assets keep their own terms: Roblox avatar items and models belong to Roblox and their creators (bundled so the tool works out of the box; use them under Roblox's terms)."* The baked geometry is Roblox's R6 body and head meshes, and the clothing and hair are real Roblox catalogue items, so those parts are not the project's to license and they are not ours to license either. Practical consequences:

- Use them to make videos, including commercial ones. That is what they are bundled for.
- Do not relicense them, sell them as an asset pack, or present them as your own art.
- Do not assume they are cleared for anything Roblox's terms forbid. If a use matters legally, check Roblox's terms, not this file.
- The project states it is not affiliated with Roblox.

Not included from upstream: sound effects (Kenney CC0, BigSoundBank), ground textures (ambientCG CC0), and the fonts Fredoka and Montserrat (SIL OFL). If you take those too, their licences come with them, and BigSoundBank's terms forbid reselling the raw sounds.
