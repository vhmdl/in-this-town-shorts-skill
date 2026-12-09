#!/usr/bin/env python3
"""Pre-production for an "in this town" episode: the stills list, the count
sheet, and the contact sheet.

The stage this serves is in `references/previz.md`. The point is to see the
episode as stills before paying for a full render, so every still here is one
frame of the plan, at a time the plan already fixed.

The interval rule (one rule, used by this script and by `check_episode.py`)
  One still 0.1 s into every shot, so the frame the cut lands on is in the
  strip. A shot longer than 2.5 s gets a second still at its midpoint, so the
  action inside the shot is seen too. A shot longer than 5 s gets stills every
  2.5 s instead, so no stretch of the episode goes more than 2.5 s without one.
  Files are named shot<nn>_<kk>.png, zero-padded, in shot order, so a glob
  lists them in the order they play.

Usage
  python3 scripts/previz.py --plan my-episode.json
  python3 scripts/previz.py --plan my-episode.json --counts
  python3 scripts/previz.py --plan my-episode.json --sheet out/previz
  python3 scripts/previz.py --plan my-episode.json --counts --per-frame 0.5

  --counts        the count sheet: shots, characters, sets, props, transitions,
                  caption words, stills needed, and the render estimate
  --sheet DIR     build DIR/contact-sheet.jpg from the stills already in DIR
                  (needs ffmpeg; the stills must exist first)
  --per-frame S   seconds per frame on the machine that will render, for the
                  estimate. Without it the sheet prints the formula and the two
                  reference rates instead of a made-up number.

Exit code 0 when the plan resolves, 1 when it does not.
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys

FIRST = 0.1     # seconds into a shot before its first still
STEP = 2.5      # seconds between stills inside a shot
COLS = 6        # contact sheet columns
THUMB = 270     # contact sheet thumbnail width in pixels


def still_times(shot):
    """The sample times for one shot, by the interval rule."""
    start, end = shot["start"], shot["end"]
    dur = end - start
    if dur > 2 * STEP:
        t, out = start + FIRST, []
        while t <= end - 0.05:
            out.append(round(t, 3))
            t += STEP
        return out
    if dur > STEP:
        return [round(start + FIRST, 3), round(start + dur / 2.0, 3)]
    return [round(start + FIRST, 3)]


def still_name(n, k):
    return "shot%02d_%02d.png" % (n, k)


def load(path):
    with open(path) as fh:
        plan = json.load(fh)
    shots = plan.get("shots") or []
    if not shots:
        sys.exit("plan has no shots")
    for s in shots:
        if "start" not in s or "end" not in s or "n" not in s:
            sys.exit("shot %r needs n, start and end" % s)
        if s["end"] <= s["start"]:
            sys.exit("shot %s ends before it starts" % s["n"])
    return plan, sorted(shots, key=lambda s: s["start"])


def samples(plan, shots):
    total = 0
    print("still   time     shot  shot length")
    for s in shots:
        times = still_times(s)
        total += len(times)
        for k, t in enumerate(times, 1):
            print("%-8s %6.2fs  %4d  %.2fs" % (still_name(s["n"], k), t, s["n"],
                                               s["end"] - s["start"]))
    print("\n%d stills for %d shots (interval rule: 0.1s into each shot, then "
          "every %.1fs)" % (total, len(shots), STEP))
    return total


def counts(plan, shots, per_frame):
    places = []
    for s in shots:
        if s.get("place") and s["place"] not in places:
            places.append(s["place"])
    words = sum(len(s.get("text", "").split()) for s in shots)

    cast, cast_declared = [], False
    props, props_declared = [], False
    trans, trans_declared = {}, False
    for s in shots:
        if "cast" in s:
            cast_declared = True
            for c in s["cast"]:
                if c not in cast:
                    cast.append(c)
        if "props" in s:
            props_declared = True
            for p in s["props"]:
                if p not in props:
                    props.append(p)
        if "transition" in s:
            trans_declared = True
            t = s["transition"]
            trans[t] = trans.get(t, 0) + 1

    stills = sum(len(still_times(s)) for s in shots)
    fps = plan.get("fps", 30)
    end = max(s["end"] for s in shots)
    frames = int(math.ceil(end * fps))
    cuts = len(shots) - 1

    print("COUNT SHEET: %s" % plan.get("title", "(untitled)"))
    print("  length            %.2fs  (%d frames at %s fps)" % (end, frames, fps))
    print("  shots             %d  (%d cuts)" % (len(shots), cuts))
    print("  sets              %d  %s" % (len(places), ", ".join(places)))
    if cast_declared:
        print("  characters        %d  %s" % (len(cast), ", ".join(cast)))
    else:
        print("  characters        not declared: add a `cast` list to each shot "
              "(names only, one per character in frame)")
    if props_declared:
        print("  props             %d  %s" % (len(props), ", ".join(props)))
    else:
        print("  props             not declared: add a `props` list to each shot")
    if trans_declared:
        print("  transitions       %d  %s" % (cuts, ", ".join(
            "%s %d" % (k, v) for k, v in sorted(trans.items()))))
    else:
        print("  transitions       %d cuts, all hard (no `transition` keys "
              "declared: add one per shot to count the mix)" % cuts)
    print("  caption words     %d  (%.1fs at 0.30s per word)" % (words, words * 0.30))
    print("  stills to capture %d  by the interval rule" % stills)

    if per_frame:
        secs = frames * per_frame
        print("  render estimate   %d frames x %.2fs = %s  (at --per-frame %.2f)"
              % (frames, per_frame, hms(secs), per_frame))
    else:
        print("  render estimate   %d frames x your per-frame time. Pass "
              "--per-frame S to get a number." % frames)
        print("                    reference rates: Studio 0.3-0.9s per frame "
              "(measured, `render-bridge.md`); Blender 540x960 preview about "
              "0.2s per frame [unverified, their docstring]")
    print("  previz cost       %d stills, and in Studio a still is one capture "
          "(0.3-0.9s), so the whole strip is under a minute of capture"
          % stills)
    return {"shots": len(shots), "sets": len(places), "words": words,
            "stills": stills, "frames": frames}


def hms(secs):
    m, s = divmod(int(round(secs)), 60)
    h, m = divmod(m, 60)
    if h:
        return "%dh %dm" % (h, m)
    return "%dm %ds" % (m, s)


def sheet(directory, n_stills):
    """Tile the stills in `directory` into one contact sheet."""
    if not shutil.which("ffmpeg"):
        sys.exit("missing ffmpeg on PATH")
    stills = sorted(f for f in os.listdir(directory) if f.startswith("shot"))
    if not stills:
        sys.exit("no shot*.png stills in %s: capture them first" % directory)
    rows = int(math.ceil(len(stills) / float(COLS)))
    out = os.path.join(directory, "contact-sheet.jpg")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
           "-pattern_type", "glob", "-i", os.path.join(directory, "shot*.png"),
           "-vf", "scale=%d:-1,tile=%dx%d:padding=4:margin=4:color=white"
           % (THUMB, COLS, rows),
           "-frames:v", "1", out]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        sys.exit("ffmpeg failed: %s" % res.stderr.decode(errors="replace").strip())
    print("%d stills -> %s (%d x %d grid of %dpx thumbs)"
          % (len(stills), out, COLS, rows, THUMB))
    if n_stills and len(stills) != n_stills:
        print("NOTE: %d stills on disk against %d the plan calls for; the "
              "checker will say which are missing" % (len(stills), n_stills))


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True, help="the episode plan JSON")
    ap.add_argument("--counts", action="store_true", help="print the count sheet")
    ap.add_argument("--sheet", default=None,
                    help="build <DIR>/contact-sheet.jpg from the stills in DIR")
    ap.add_argument("--per-frame", type=float, default=None,
                    help="seconds per frame on the render machine, for the estimate")
    args = ap.parse_args()

    plan, shots = load(args.plan)
    total = samples(plan, shots)
    print()
    if args.counts or not args.sheet:
        counts(plan, shots, args.per_frame)
    if args.sheet:
        print()
        sheet(args.sheet, total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
