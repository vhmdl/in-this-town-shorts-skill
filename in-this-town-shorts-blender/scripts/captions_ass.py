#!/usr/bin/env python3
"""Word-timed ASS captions for "in this town" shorts.

Input : a shot plan (JSON) with the spoken text of each shot.
Output: a burn-ready .ass file (1-2 words per event, 0.30 s per word) and a
        word-timing JSON in the same shape the research used:
        [{"w": "word", "s": 0.00, "e": 0.30}, ...]

Timing model, from the measured teardown:
  - 0.30 s per word (3.33 words/s, inside the measured 3-4 words/s band)
  - the last word of a sentence is held 0.15 s longer
  - one or two words on screen at a time
  - a group never crosses a sentence end
  - every word appears exactly once, in order
  - the first six words are the hook and land inside 1.9 s (measured), so the
    hook is laid out separately and the 0.30 s grid starts after it

Anchors
  shot  (default) each shot's words start at that shot's in-point, so the
        caption clock restarts at every cut. This is how the worked example in
        assets/beat-sheet-65s.json is built.
  flow  one continuous clock across the episode, ignoring shot starts. Use
        this when you have the voice track and want captions to follow it.

Overflow
  A shot whose words do not fit its duration at 0.30 s/word is reported, and
  by default its block is squeezed to end exactly on the cut so that no two
  captions ever overlap and every cut still lands on a word boundary. The
  real fix is the writing: trim a word or give the shot more time.
  Use --no-fit-shots to leave the spill in place and see it.

Usage
  python3 scripts/captions_ass.py --plan assets/beat-sheet-65s.json \
      --ass out/captions.ass --timings out/word-timings.json
"""
import argparse
import json
import re
import sys

SENT_END = re.compile(r"""[.!?]["')\]]*$""")

STYLE = (
    "Style: Cap,Arial Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,"
    "-1,0,0,0,100,100,0,0,1,9,0,2,80,80,340,1"
)
HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{style}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def is_sentence_end(word):
    return bool(SENT_END.search(word))


def layout_block(words, t0, wps, hold, hook_n=0, hook_sec=0.0):
    """Lay one shot's words on the clock starting at t0."""
    out, t = [], t0
    if hook_n and len(words) >= hook_n and hook_sec > 0:
        step = hook_sec / float(hook_n)
        for w in words[:hook_n]:
            out.append({"w": w, "s": t, "e": t + step})
            t += step
        rest = words[hook_n:]
    else:
        rest = words
    for w in rest:
        dur = wps + (hold if is_sentence_end(w) else 0.0)
        out.append({"w": w, "s": t, "e": t + dur})
        t += dur
    return out


def squeeze(block, t0, dur, hook_n):
    """Scale the part after the hook so the block ends exactly on the cut."""
    head, tail = block[:hook_n], block[hook_n:]
    if not tail:
        return 1.0
    base = head[-1]["e"] if head else t0
    need = tail[-1]["e"] - base
    avail = (t0 + dur) - base
    if need <= 0 or avail <= 0:
        return 1.0
    k = avail / need
    for w in tail:
        w["s"] = base + (w["s"] - base) * k
        w["e"] = base + (w["e"] - base) * k
    return k


def group(words):
    """Split into on-screen groups: max two words, never across a sentence end."""
    out, cur = [], []
    for word in words:
        cur.append(word)
        if is_sentence_end(word["w"]) or len(cur) == 2:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def ass_time(t):
    t = max(t, 0.0)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t - h * 3600 - m * 60
    return "%d:%02d:%05.2f" % (h, m, s)


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True, help="shot plan JSON")
    ap.add_argument("--ass", default="captions.ass", help="output .ass path")
    ap.add_argument("--timings", default=None, help="output word-timing JSON path")
    ap.add_argument("--anchor", choices=["shot", "flow"], default="shot")
    ap.add_argument("--font", default="Arial Black",
                    help="caption font (Arial Black ships on Windows; use Noto Sans "
                         "or Impact where it is missing)")
    ap.add_argument("--wps", type=float, default=0.30, help="seconds per word")
    ap.add_argument("--hold", type=float, default=0.15,
                    help="extra hold on the last word of a sentence")
    ap.add_argument("--hook-sec", type=float, default=1.9,
                    help="the first six words land inside this many seconds (0 disables)")
    ap.add_argument("--fit-shots", dest="fit", action="store_true", default=True)
    ap.add_argument("--no-fit-shots", dest="fit", action="store_false")
    ap.add_argument("--fit-to", type=float, default=None,
                    help="scale everything so the last word ends at this second")
    args = ap.parse_args()

    with open(args.plan) as fh:
        plan = json.load(fh)
    shots = plan["shots"]
    width = plan.get("width", 1080)
    height = plan.get("height", 1920)

    hook_n = 6 if args.hook_sec and len(shots[0]["text"].split()) >= 6 else 0
    warnings, notes = [], []

    words = []
    cursor = 0.0
    for idx, shot in enumerate(shots):
        text = shot["text"].split()
        if not text:
            continue
        t0 = shot["start"] if args.anchor == "shot" else cursor
        dur = shot["end"] - shot["start"]
        block = layout_block(text, t0, args.wps, args.hold,
                             hook_n if idx == 0 else 0, args.hook_sec)
        if args.anchor == "shot" and args.fit:
            over = block[-1]["e"] - shot["end"]
            if over > 1e-6:
                k = squeeze(block, t0, dur, hook_n if idx == 0 else 0)
                notes.append(
                    "shot %s: %d words in %.1fs overran by %.2fs -> squeezed to "
                    "%.3fs per word (trim a word or lengthen the shot)"
                    % (shot.get("n"), len(text), dur, over, args.wps * k))
            elif block[-1]["e"] > shot["end"] + 0.001:
                pass
        words.extend(block)
        cursor = block[-1]["e"]

    if args.fit_to:
        if args.anchor == "shot":
            warnings.append("--fit-to with --anchor shot pulls words off their "
                            "shot starts; use --anchor flow when the voice sets the clock")
        span = max(w["e"] for w in words)
        k = args.fit_to / span
        for w in words:
            w["s"] = w["s"] * k
            w["e"] = w["e"] * k
        notes.append("all times scaled by %.4f to end at %.2fs (%.3f s per word)"
                     % (k, args.fit_to, args.wps * k))

    for w in words:
        w["s"], w["e"] = round(w["s"], 3), round(w["e"], 3)
    words.sort(key=lambda w: w["s"])

    groups = group(words)
    for g in groups:
        if len(g) > 2:
            warnings.append("group longer than two words: %r" % [w["w"] for w in g])

    # overlapping captions mean two events fight for the same frame
    for a, b in zip(groups, groups[1:]):
        if a[-1]["e"] > b[0]["s"] + 0.001:
            warnings.append("caption overlap at %.2fs (%r / %r)"
                            % (b[0]["s"], " ".join(w["w"] for w in a),
                               " ".join(w["w"] for w in b)))

    style = STYLE.replace("Arial Black", args.font, 1)
    lines = [HEADER.format(w=width, h=height, style=style)]
    for g in groups:
        start, end = g[0]["s"], g[-1]["e"]
        if end - start < 0.1:
            end = start + 0.1
        lines.append("Dialogue: 0,%s,%s,Cap,,0,0,0,,%s"
                     % (ass_time(start), ass_time(end),
                        " ".join(w["w"] for w in g)))
    with open(args.ass, "w") as fh:
        fh.write("\n".join(lines) + "\n")

    if args.timings:
        with open(args.timings, "w") as fh:
            json.dump([{k: w[k] for k in ("w", "s", "e")} for w in words],
                      fh, indent=1)

    span = words[-1]["e"] - words[0]["s"]
    print("words %d   groups %d   first %.2fs   last %.2fs"
          % (len(words), len(groups), words[0]["s"], words[-1]["e"]))
    print("grid %.2fs per word = %.2f words/s   (measured band 3.0-4.0 words/s)"
          % (args.wps, 1.0 / args.wps))
    print("on screen %.2f words/s counting the gaps between shots"
          % (len(words) / span if span else 0))
    print("length %.2fs   (floor 60.0s; the story sets the rest)" % words[-1]["e"])
    if words[-1]["e"] < 60.0:
        print("WARN: %.2fs is under the 60 s floor" % words[-1]["e"])
    if hook_n:
        print("hook: first six words end at %.2fs (target <= 1.90s)"
              % words[5]["e"])
    for n in notes:
        print("NOTE: " + n)
    for w in warnings:
        print("WARN: " + w)
    print("wrote %s%s" % (args.ass, " and " + args.timings if args.timings else ""))


if __name__ == "__main__":
    main()
