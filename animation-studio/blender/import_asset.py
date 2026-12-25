"""Inspect provider GLB or prepare explicitly mapped rigid body parts.
No guessing on fused meshes; users/agent must approve geometry and blank face first."""
import sys, json, hashlib
from pathlib import Path
from mathutils import Matrix,Vector
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compat import K
from cast_builder import finish_part
ARGS=sys.argv[sys.argv.index("--")+1:]
root=Path(ARGS[0]).resolve()
manifest=json.loads((root/"project.json").read_text())
def bounded(p):
    p=(root/p).resolve()
    if not p.is_relative_to(root):raise ValueError("Asset outside project")
    return p
def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path));bpy.context.view_layer.update()
    return {o.name:o for o in bpy.context.scene.objects if o.type=="MESH"}
if len(ARGS)>2 and ARGS[1]=="--inspect":
    path=bounded(ARGS[2]);obs=load(path)
    print(json.dumps([{"name":n,"dimensions":[round(x,3) for x in o.dimensions],"polygons":len(o.data.polygons),"material_slots":len(o.material_slots)} for n,o in obs.items()],indent=2));sys.exit(0)
parts={"head","body","arm_l","arm_r","leg_l","leg_r"}
for who,config in manifest["cast"].items():
    if config.get("source")!="glb":continue
    info=config["asset"];path=bounded(info["path"])
    if not path.is_file() or path.suffix.lower()!=".glb":raise ValueError("Missing local GLB")
    if not info.get("license") or not info.get("source_provider") or not info.get("blank_face_approved"):raise ValueError("Asset needs provenance, license and blank-face review")
    if hashlib.sha256(path.read_bytes()).hexdigest()!=info.get("sha256"):raise ValueError("Asset hash mismatch")
    mapping=info["parts"]
    if set(mapping)!=parts:raise ValueError("Map all six rigid parts")
    obs=load(path)
    mapped=[n for v in mapping.values() for n in v]
    if set(mapped)!=set(obs) or len(set(mapped))!=len(mapped):
        raise ValueError("Map each imported mesh exactly once; use --inspect. Split fused meshes in Blender before import.")
    scale=float(info.get("unit_scale",1))
    if not 0<scale<=100:raise ValueError("Invalid scale")
    offset=Vector(info.get("origin_offset",[0,0,0]))
    for o in obs.values():
        o.data.transform(o.matrix_world);o.parent=None;o.matrix_world=Matrix.Identity(4)
        for v in o.data.vertices:v.co=(v.co-offset)*scale
    out=[]
    for part,names in sorted(mapping.items()):
        if not names:raise ValueError("Empty mesh group "+part)
        o=finish_part(who,part,info["pivots"][part],[obs[n] for n in names])
        if len(o.data.polygons)==0:raise ValueError("Empty part "+part)
        if part=="head":
            o["scale"]=float(info.get("reference_scale",1));o["legs"]=True
            for k in ("eye","mouth","brow"):o["y_"+k]=float(info["face_planes"][k])
        out.append(o)
    target=root/"cast"/(who+".blend");target.parent.mkdir(exist_ok=True)
    bpy.ops.file.pack_all()
    bpy.data.libraries.write(str(target),set(out),fake_user=True,compress=True)
    print("IMPORTED",who,target)
