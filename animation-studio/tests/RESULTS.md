# Validation record

Tested on Linux with Blender 4.3.2, Python 3 and FFmpeg/FFprobe, CPU rendering. This validates the first implementation, not production-quality equivalence to any reference video.

- Five plan-validation unit tests passed.
- Prepared two original procedural casts and saved reusable Blender files.
- Rendered the first, middle and last frames of all three original Lantern Seed shots. The first pass found arm/desk and actor/actor intersections; the restaged pass reported zero sampled intersections on all three shots. Sampling cannot guarantee every frame or all internal mesh defects.
- Encoded a 12-frame 180×320 motion test; FFprobe confirmed 30 fps and 12 frames. Then rendered and encoded all 192 frames (6.4 seconds), 128×228, 30 fps, with zero sampled intersections in the three shots. This low-resolution, two-sample preview is a mechanics test, not a final-quality render.
- On the saved shot 02 blend, evaluated the facial control at frames 1, 18, 36, 58: mouth curvature changed from -0.223 to -0.22 to -0.017 to 0.357; independent brow and gaze channels changed as well.
- Generated an original six-part local GLB fixture; inspected names, mapped parts, imported and rendered three frames of shot 02.
- Confirmed the final render gate rejects approval of an incomplete motion preview.
- No live Higgsfield generation, paid credits, Windows GPU render, full-resolution final delivery, or real narration alignment was tested.

Run `python -m unittest discover -s tests -v` from the studio directory. Use the workflow in SKILL.md to reproduce the Blender integration checks.
