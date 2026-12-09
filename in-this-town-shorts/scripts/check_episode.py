#!/usr/bin/env python3
"""Measure a finished "in this town" short against the numbers in the teardown.

It measures the file, not the plan: duration, frame size, cut count and shot
lengths, mean brightness, loudness, and (when you pass the caption files) the
caption cadence, the words on screen, the hook timing, and whether the cuts
land on word boundaries.

Cut detection is a frame-difference heuristic, not a scene analyser: it
compares consecutive RGB frames at 10 fps on a 32x18 copy. A cut between two
shots from the same place can slip under the threshold, so treat the count as
a floor and raise --min-diff if you get false cuts.

Requires ffmpeg and ffprobe on PATH.

Usage
  python3 scripts/check_episode.py --video out/episode.mp4 \
      --ass out/captions.ass --timings out/word-timings.json

Exit code 0 when nothing FAILs, 1 when something does.
"""
import argparse
import json
import re
import shutil
import statistics
import subprocess
import sys

PASS, WARN, FAIL = "PASS", "WARN", "FAIL"


def run(cmd):
    """Run a command, return the completed process (stdout and stderr as bytes)."""
    return subprocess.run(cmd, capture_output=True)


def need(tool):
    if not shutil.which(tool):
        sys.exit("missing %s on PATH" % tool)


def probe(path):
    raw = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,width,height,r_frame_rate",
               "-of", "json", path]).stdout
    data = json.loads(raw.decode())
    info = {"duration": float(data["format"]["duration"])}
    for s in data["streams"]:
        if s["codec_type"] == "video" and "width" not in info:
            info["width"], info["height"] = s["width"], s["height"]
            num, _, den = s["r_frame_rate"].partition("/")
            info["fps"] = float(num) / float(den or 1)
        if s["codec_type"] == "audio":
            info["audio"] = True
    return info


def frame_diffs(path, fps=10, w=32, h=18):
    """Mean absolute frame-to-frame difference over RGB, 0-1, sampled at `fps`."""
    data = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-an",
                "-vf", "scale=%d:%d,format=rgb24,fps=%d" % (w, h, fps),
                "-f", "rawvideo", "-"]).stdout
    n = w * h * 3
    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
    out, prev = [], None
    for idx, fr in enumerate(frames):
        if prev is not None:
            d = sum(abs(a - b) for a, b in zip(fr, prev)) / (n * 255.0)
            out.append((idx / float(fps), d))
        prev = fr
    return out


def find_cuts(diffs, min_diff, k, min_gap):
    vals = [d for _, d in diffs]
    med = statistics.median(vals) if vals else 0.0
    thr = max(min_diff, k * med)
    cuts = []
    for t, d in diffs:
        if d < thr:
            continue
        if cuts and t - cuts[-1][0] < min_gap:
            if d > cuts[-1][1]:
                cuts[-1] = (t, d)
        else:
            cuts.append((t, d))
    return [t for t, _ in cuts], thr, med


def brightness(path):
    raw = run(["ffmpeg", "-hide_banner", "-i", path, "-vf",
               "scale=160:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
               "-f", "null", "-"]).stderr.decode(errors="replace")
    vals = [float(v) for v in re.findall(r"YAVG=([0-9.]+)", raw)]
    return sum(vals) / len(vals) if vals else None


def loudness(path):
    raw = run(["ffmpeg", "-hide_banner", "-i", path, "-af",
               "loudnorm=print_format=summary", "-f", "null", "-"]).stderr.decode(errors="replace")
    m = re.search(r"Input Integrated:\s*(-?[0-9.]+)\s*LUFS", raw)
    return float(m.group(1)) if m else None


def clock(s):
    h, m, sec = s.strip().split(":")
    return int(h) * 3600 + int(m) * 60 + float(sec)


def read_ass(path):
    events = []
    with open(path, errors="replace") as fh:
        for line in fh:
            if not line.startswith("Dialogue:"):
                continue
            parts = line.split(",", 9)
            if len(parts) < 10:
                continue
            events.append({"start": clock(parts[1]), "end": clock(parts[2]),
                           "text": parts[9].strip()})
    return events


def verdict(value, lo, hi):
    if value is None:
        return WARN
    if value < lo or value > hi:
        return FAIL
    return PASS


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", required=True)
    ap.add_argument("--ass", default=None, help="the burned caption file")
    ap.add_argument("--timings", default=None, help="word-timings JSON from captions_ass.py")
    ap.add_argument("--min-diff", type=float, default=0.06,
                    help="frame-difference floor for a cut (0-1, default 0.06)")
    ap.add_argument("--gap", type=float, default=0.5,
                    help="minimum seconds between two cuts (default 0.5)")
    ap.add_argument("--json", dest="json_out", default=None)
    args = ap.parse_args()

    need("ffmpeg")
    need("ffprobe")

    info = probe(args.video)
    diffs = frame_diffs(args.video)
    cut_times, thr, med = find_cuts(diffs, args.min_diff, 3.0, args.gap)
    shot_len = [b - a for a, b in zip([0.0] + cut_times,
                                      cut_times + [info["duration"]])]
    rows = []

    def add(name, measured, status, target):
        rows.append((name, measured, status, target))

    dur = info["duration"]
    add("duration", "%.1fs" % dur, PASS if dur >= 60.0 else FAIL,
        "60s floor (the only duration rule); the story sets the length")
    add("resolution", "%dx%d" % (info["width"], info["height"]),
        PASS if (info["width"], info["height"]) == (1080, 1920) else FAIL,
        "1080x1920")
    add("frame rate", "%.2f" % info.get("fps", 0),
        PASS if abs(info.get("fps", 0) - 30) < 0.5 else WARN, "30")
    add("shots detected", "%d" % len(shot_len), PASS,
        "info only: whatever the beats need (26 in the worked example)")
    med_shot = statistics.median(shot_len)
    add("median shot length", "%.2fs" % med_shot, PASS,
        "info only: the winners' median is 2.5s, not a target")
    add("shortest shot", "%.2fs" % min(shot_len),
        PASS if min(shot_len) >= 0.65 else WARN, ">=0.7s (measured floor)")
    rate = len(cut_times) / (dur / 60.0)
    add("cuts per minute", "%.1f" % rate, PASS,
        "info only: the winners sit at 22.2")
    first = cut_times[0] if cut_times else None
    add("first cut", "%.2fs" % first if first else "none", PASS,
        "info only: the winners' median is 2.5s")
    add("longest shot", "%.2fs" % max(shot_len),
        PASS if max(shot_len) <= 4.0 else WARN, "<=4s except the final hold")
    add("cut detector", "floor %.2f, used %.2f (median frame diff %.3f)"
        % (args.min_diff, thr, med), PASS, "raise --min-diff if false cuts appear")

    bright = brightness(args.video)
    add("mean brightness", "%.0f/255" % bright if bright else "n/a",
        verdict(bright, 110, 150), "110-150 of 255")
    if info.get("audio"):
        loud = loudness(args.video)
        add("loudness", "%.1f LUFS" % loud if loud is not None else "n/a",
            verdict(loud, -16.5, -13.5), "-14 to -16 LUFS")
    else:
        add("loudness", "no audio stream", WARN, "-14 to -16 LUFS")

    boundaries = []
    last_caption_end = None
    if args.timings:
        with open(args.timings) as fh:
            timings = json.load(fh)
        boundaries = [t for w in timings for t in (w["s"], w["e"])]
        last_caption_end = timings[-1]["e"]
        if len(timings) >= 6:
            hook = timings[5]["e"]
            add("hook", "6 words end %.2fs" % hook,
                PASS if hook <= 1.95 else FAIL, "first 6 words inside 1.9s")
        gaps = [b["s"] - a["s"] for a, b in zip(timings, timings[1:])
                if 0 < b["s"] - a["s"] <= 0.6]
        if gaps:
            cad = statistics.median(gaps)
            add("caption cadence", "%.2fs per word (%.2f words/s)" % (cad, 1 / cad),
                verdict(cad, 0.25, 0.40), "0.30s per word, 3.0-4.0 words/s")
        span = timings[-1]["e"] - timings[0]["s"]
        add("caption coverage", "%d words in %.1fs = %.2f words/s on average"
            % (len(timings), span, len(timings) / span if span else 0),
            PASS, "info only: silent beats lower this, the cadence is the target")
    if args.ass:
        events = read_ass(args.ass)
        if events:
            last_caption_end = events[-1]["end"]
            if not boundaries:
                boundaries = [t for e in events for t in (e["start"], e["end"])]
            mx = max(len(e["text"].split()) for e in events)
            add("words on screen", "max %d" % mx, PASS if mx <= 2 else FAIL, "1-2")
            add("first caption", "%.2fs" % events[0]["start"],
                PASS if events[0]["start"] <= 0.1 else WARN, "starts at 0.0s")
            overlap = sum(1 for a, b in zip(events, events[1:])
                          if a["end"] > b["start"] + 0.001)
            add("overlapping captions", "%d" % overlap,
                PASS if overlap == 0 else FAIL, "0")
    if boundaries and cut_times:
        tol = 0.12
        on = [c for c in cut_times if min(abs(c - b) for b in boundaries) <= tol]
        pct = 100.0 * len(on) / len(cut_times)
        add("cuts on a word boundary", "%.0f%% (%.2fs tolerance)" % (pct, tol),
            PASS if pct >= 90 else (WARN if pct >= 70 else FAIL), ">=90%")

    if last_caption_end is not None:
        tail = dur - last_caption_end
        add("final hold", "%.2fs after the last word" % tail,
            PASS if tail <= 1.0 else (WARN if tail <= 2.5 else FAIL),
            "<=1.0s (no freeze over 1s in the 50); a longer tail is a dead hold")
        add("captions inside the video",
            "last caption ends at %.2fs of %.2fs" % (last_caption_end, dur),
            PASS if last_caption_end <= dur + 0.05 else FAIL, "in sync with the file")

    width = max(len(r[0]) for r in rows)
    print("%-*s  %-46s  %-4s  %s" % (width, "check", "measured", "", "target"))
    print("-" * (width + 80))
    for name, measured, status, target in rows:
        print("%-*s  %-46s  %-4s  %s" % (width, name, measured, status, target))
    fails = [r for r in rows if r[2] == FAIL]
    warns = [r for r in rows if r[2] == WARN]
    print("\n%d checks: %d pass, %d warn, %d fail"
          % (len(rows), len(rows) - len(fails) - len(warns), len(warns), len(fails)))
    if args.json_out:
        with open(args.json_out, "w") as fh:
            json.dump({"video": args.video,
                       "rows": [{"check": n, "measured": m, "status": s,
                                 "target": t} for n, m, s, t in rows],
                       "cut_times": cut_times}, fh, indent=1)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
