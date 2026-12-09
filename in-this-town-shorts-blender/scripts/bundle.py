#!/usr/bin/env python3
"""Bundle the Blender edition into one markdown file.

The bundle keeps the frontmatter of SKILL.md so the result is also a valid flat
skill: drop it at the root of a skills source as in-this-town-shorts-blender.md
and opencode reads it as the skill in-this-town-shorts-blender.

The cast (33 baked characters, ~64 MB of geometry and textures) is not inlined:
a single markdown file cannot carry it, and the import path needs real files on
disk. The bundle names what is missing so a reader knows to ask for the folder.

Usage
  python3 scripts/bundle.py --out ../in-this-town-shorts-blender.md
"""
import argparse
import os

ORDER = [
    ("references/formula.md", "Reference: the formula"),
    ("references/hooks.md", "Reference: hooks"),
    ("references/beat-sheet.md", "Reference: the 26-shot beat sheet"),
    ("references/audio.md", "Reference: audio"),
    ("references/captions.md", "Reference: captions"),
    ("references/cast-and-places.md", "Reference: cast and places"),
    ("references/render-bridge.md", "Reference: the Blender render bridge"),
    ("references/qa.md", "Reference: QA"),
    ("references/episode-prompt.md", "Reference: the episode prompt"),
    ("references/research.md", "Reference: the research"),
    ("references/previz.md", "Reference: pre-production stills"),
]

TEXT_ASSETS = ["beat-sheet-65s.json"]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="in-this-town-shorts-blender.md")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    args = ap.parse_args()

    root = args.root
    with open(os.path.join(root, "SKILL.md")) as fh:
        skill = fh.read().strip()

    parts = [skill]
    parts.append("""
---

Everything below is the bundled copy of this skill's references, scripts and data
assets, so this single file carries the text of the whole thing. The cast is not
here: 33 baked characters live in `assets/avatars_classic/<name>/` in the folder
(about 64 MB) and the character build path lives in `vendor/`. Ask for the folder
before you plan a render, and read paths in the text as relative to `SKILL.md`.
""".strip())

    for rel, title in ORDER:
        with open(os.path.join(root, rel)) as fh:
            body = fh.read().strip()
        # demote every heading one level so the bundle keeps one outline
        body = "\n".join(("#" + line) if line.startswith("#") else line
                         for line in body.splitlines())
        parts.append("---\n\n## %s\n\n`%s`\n\n%s" % (title, rel, body))

    scripts = sorted(f for f in os.listdir(os.path.join(root, "scripts")) if f.endswith(".py"))
    for name in scripts:
        if name == "bundle.py":
            continue
        with open(os.path.join(root, "scripts", name)) as fh:
            code = fh.read().rstrip()
        parts.append("---\n\n## Script: `scripts/%s`\n\n```python\n%s\n```" % (name, code))

    for name in TEXT_ASSETS:
        with open(os.path.join(root, "assets", name)) as fh:
            body = fh.read().strip()
        parts.append("---\n\n## Asset: `assets/%s`\n\n```json\n%s\n```" % (name, body))

    parts.append("""
---

## Not bundled: the research files

These live in `research/` in the folder, not in this file:

- `research/partD_full_sample_analysis.pdf` the final study
- `research/full_sample.csv` the 29 rows behind it
- `research/partB_low_view_group.pdf` and `research/partC_shots_and_frames.pdf` earlier passes, superseded
- `research/montage_winners_30s.jpg` and `research/montage_low_view_30s.jpg` frame montages, 2 frames per second

`references/research.md` summarises them and cites them by path.
""".strip())

    cast = sorted(os.listdir(os.path.join(root, "assets", "avatars_classic")))
    listing = "\n".join(
        "- `assets/avatars_classic/%s/` (avatar.json, body.png, face.png, accessories)"
        " and `assets/recipes/%s.json`" % (n, n) for n in cast)
    parts.append("---\n\n## Not bundled: the cast\n\n"
                 "These are in the folder, not in this file. Import one with "
                 "`rbx_import.import_avatar(\"assets/avatars_classic/<name>\")`.\n\n" + listing)

    out = "\n\n".join(parts) + "\n"
    with open(args.out, "w") as fh:
        fh.write(out)
    print("wrote %s (%d bytes, %d sections)"
          % (args.out, len(out.encode()), out.count("\n## ")))


if __name__ == "__main__":
    main()
