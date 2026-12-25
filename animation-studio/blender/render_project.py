"""Compile validated shot plans into saved editable Blender scenes, stills, or frame sequences."""
import sys,json,math
from pathlib import Path
from mathutils import Vector
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compat import K,A,setup_scene,STUDIO
from live_face import LiveFace
from sets import SETS,light_profile
sys.path.insert(0,str(STUDIO/"vendor/snx-style-skills/snx-style-3d-bugs-check/scripts"))
from mod_intersect import _world_mesh,_aabb,_touch,_depth_into

argv=sys.argv[sys.argv.index("--")+1:]
root=Path(argv[0]).resolve();opts=json.loads(argv[1])
project=json.loads((root/"project.json").read_text());shots=json.loads((root/"shots.json").read_text())["shots"]
A.ROOT=str(root);A.P.clear();A.P.update(project)
def setup_shot(s):
    n=s["frames"];sc=setup_scene(project,n,opts["mode"]!="final",opts["width"],opts["samples"])
    targets=SETS[s["set"]]()
    light_profile(s["lighting"],targets,project,root)
    for c in s["actors"]:
        actor=A.Toy(c["cast"],c["at"],c.get("yaw",0),c.get("size",1),"neutral")
        actor.root.name=c["id"]
        for beat in c["beats"]:
            f=beat["frame"];motion=beat.get("body",{})
            if motion:actor.pose(f,**motion)
            if "emotion" in beat:actor.f.set(f,beat["emotion"],beat.get("intensity",1))
            if "face" in beat:actor.f.pose(f,**beat["face"])
            if "gaze" in beat:actor.f.look(f,*beat["gaze"])
            if "blink" in beat and beat["blink"]:actor.blink(f)
        for move in c.get("walk",[]):actor.walk(move["start"],move["end"],move["from"],move["to"],yaw=move.get("yaw"))
        for word in c.get("dialogue",[]):
            if not project.get("audio",{}).get("file"):raise ValueError("Dialogue requires actual recorded narration")
            actor.talk(word["words"],word.get("rest","neutral"))
    cam=s["camera"]; keys=[(f["frame"],f["location"],f["target"],f.get("lens",cam["lens"]),f.get("fstop",cam["fstop"]),f.get("focus",f["target"])) for f in cam["keys"]]
    c=A.Cam(*keys,hand=cam.get("handheld",0))
    c.c.ob.data.dof.use_dof=bool(cam.get("dof",False))
    sc.frame_set(1);bpy.context.view_layer.update()
    # EEVEE shadow budget chosen via motivated lights, not blanket "only three".
    if sc.render.engine.startswith("BLENDER_EEVEE"):K.eevee_lights(keep=tuple(A.KEEP),min_power=1e9)
    return sc

def scan(sc,step,expected):
    """Use MIT SNX BVH/depth utilities on rigid actors as well as manually marked solids.
    Sampled scan, not a proof that every surface is collision-free."""
    frame_set=sorted(set(range(1,sc.frame_end+1,step))|{sc.frame_end})
    findings=[]
    import re
    allow=[(re.compile(a),re.compile(b)) for a,b in expected]
    def allowed(a,b):return any((x.search(a) and y.search(b)) or (x.search(b) and y.search(a)) for x,y in allow)
    for f in frame_set:
        sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();groups=[]
        for ai,act in enumerate(A.ACTORS):
            for o in act.parts:groups.append((act.root.name+":"+o.name,ai,o))
        for o in sc.objects:
            if o.type=="MESH" and o.get("solid"):groups.append((o.name,-1,o))
        boxes={o.name:_aabb(o) for _,_,o in groups};meshes={}
        for i,(label,g,o) in enumerate(groups):
            for label2,g2,p in groups[i+1:]:
                if g==g2 or (g==g2==-1) or allowed(label,label2) or not _touch(boxes[o.name],boxes[p.name]):continue
                if o.name not in meshes:meshes[o.name]=_world_mesh(o,dg)
                if p.name not in meshes:meshes[p.name]=_world_mesh(p,dg)
                a,b=meshes[o.name],meshes[p.name]
                if not a or not b:continue
                overlap=a["bvh"].overlap(b["bvh"])
                if overlap:
                    depth=max(_depth_into(a,b,boxes[p.name]),_depth_into(b,a,boxes[o.name]))
                    if depth>.05:findings.append({"frame":f,"a":label,"b":label2,"depth_studs":round(depth,4)})
    return {"sampled_frames":frame_set,"intersections":findings}

out=root/"out"/opts["mode"];out.mkdir(parents=True,exist_ok=True)
report=[]
for s in shots:
    sid=s["id"]
    if opts.get("ids") and sid not in opts["ids"]:continue
    print("BUILD",sid,flush=True)
    sc=setup_shot(s);n=sc.frame_end
    qa=scan(sc,opts.get("scan_step",4),s.get("intentional_contacts",[]))
    print("QA",sid,json.dumps(qa),flush=True)
    if qa["intersections"] and opts["mode"]=="final":raise RuntimeError("Unresolved collision in "+sid)
    sc.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=str(out/(sid+".blend")))
    shot_dir=out/sid;shot_dir.mkdir(exist_ok=True)
    if opts["mode"]=="stills":want=sorted({1,max(1,n//2),n})
    elif opts.get("max_frames"):want=range(1,min(n,opts["max_frames"])+1)
    else:want=range(1,n+1)
    produced=[]
    for f in want:
        sc.frame_set(f);sc.render.filepath=str(shot_dir/f"{f:05d}.png")
        bpy.ops.render.render(write_still=True);produced.append(f)
    report.append({"shot":sid,"expected_frames":n,"rendered_frames":produced,"qa":qa})
(root/"out"/opts["mode"]/"report.json").write_text(json.dumps({"fps":project["fps"],"shots":report,"plan_hash":opts["plan_hash"]},indent=2))
