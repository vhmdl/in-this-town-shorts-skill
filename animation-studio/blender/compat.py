"""Load pinned MIT dependencies without installing other skills or running their installers."""
import os, sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parents[1]
CINE = STUDIO / "vendor/cinematicanimation/blender"
ANIMA = STUDIO / "vendor/robloxanimax/blender"
os.environ["CINE_KIT"] = str(CINE)
for p in (CINE, ANIMA):
    sys.path.insert(0, str(p))
import bpy
import cine_kit as K
import anima as A

# Blender 4.3 uses legacy action curves; Blender 5 uses layered actions.
upstream_fcurves = K.fcurves
def fcurves(idb):
    ad = getattr(idb, "animation_data", None)
    if not ad or not ad.action: return []
    action = ad.action
    if hasattr(action, "fcurves") and not getattr(action, "is_action_layered", False):
        return action.fcurves
    # Do not accidentally edit a different actor's action slot.
    slot = getattr(ad, "action_slot", None)
    for layer in getattr(action, "layers", ()):
        for strip in layer.strips:
            for bag in getattr(strip, "channelbags", ()):
                if slot is None or getattr(bag, "slot_handle", None) == getattr(slot, "handle", None):
                    yield_from = list(bag.fcurves)
                    if yield_from: return yield_from
    return upstream_fcurves(idb)
K.fcurves = fcurves

def setup_scene(project, frames, preview=False, width=None, samples=None):
    """Portable, explicit render configuration. Prevent upstream Mac-only GPU selection."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    w = width or project.get("width", 1080)
    h = round(w*16/9/2)*2
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.fps = project["fps"]
    sc.frame_start, sc.frame_end = 1, frames
    mode = project.get("engine", "CYCLES").upper()
    K.ENGINE = mode
    if mode == "EEVEE":
        try: sc.render.engine = "BLENDER_EEVEE_NEXT"
        except TypeError: sc.render.engine = "BLENDER_EEVEE"
        e=sc.eevee
        if hasattr(e,"taa_render_samples"): e.taa_render_samples = samples or (16 if preview else 64)
        if hasattr(e,"use_raytracing"): e.use_raytracing = not preview
    elif mode == "CYCLES":
        sc.render.engine = "CYCLES"; c=sc.cycles
        c.samples = samples or (8 if preview else project.get("samples", 64))
        c.use_adaptive_sampling=True
        c.use_denoising = bool(project.get("denoise", False))
        c.max_bounces=5 if preview else 8
        c.diffuse_bounces=2 if preview else 4
        c.glossy_bounces=2 if preview else 4
        # Default CPU is portable. Explicit user-chosen device, not automatic METAL.
        if project.get("device") in ("CUDA","OPTIX","HIP","METAL","ONEAPI"):
            p=bpy.context.preferences.addons["cycles"].preferences
            p.compute_device_type=project["device"]; p.get_devices()
            for d in p.devices: d.use=(d.type==project["device"])
            if not any(d.use for d in p.devices): raise RuntimeError("Requested GPU is unavailable")
            c.device="GPU"
    else: raise ValueError("Engine must be CYCLES or EEVEE")
    sc.render.threads_mode="FIXED"; sc.render.threads=min(8,os.cpu_count() or 4)
    sc.render.image_settings.file_format="PNG"
    sc.render.image_settings.color_mode="RGB"
    sc.view_settings.view_transform="AgX"
    try: sc.view_settings.look="AgX - Medium High Contrast"
    except TypeError: pass
    sc.render.film_transparent=False
    K.world((.1,.15,.23), .35)
    A.ACTORS.clear(); A._T.clear(); A._P.clear(); A.KEEP.clear(); A.R.seed(11)
    return sc
