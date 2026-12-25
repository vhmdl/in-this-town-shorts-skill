"""Local test only: create a six-part original GLB fixture, no remote generation."""
import bpy, json, sys, hashlib
from pathlib import Path
from mathutils import Vector
root=Path(sys.argv[sys.argv.index("--")+1]).resolve()
p=json.loads((root/"project.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
groups={"head":([0,0,4.51],[1.64,1.38,1.36]),"body":([0,0,2.92],[1.94,1.02,1.82]),
        "arm_l":([1.49,0,2.72],[.89,1,1.9]),"arm_r":([-1.49,0,2.72],[.89,1,1.9]),
        "leg_l":([.5,0,1.0],[.93,.97,2]),"leg_r":([-.5,0,1],[.93,.97,2])}
for name,(loc,dim) in groups.items():
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    m=bpy.data.materials.new(name);m.diffuse_color=(.65,.4,.28,1) if name=="head" else (.15,.25,.4,1);o.data.materials.append(m)
path=root/"assets/raw/local_fixture.glb"
bpy.ops.export_scene.gltf(filepath=str(path),export_format="GLB")
p["cast"]["nia"]={"source":"glb","asset":{"path":"assets/raw/local_fixture.glb","source_provider":"local-test","license":"original generated test fixture","sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"blank_face_approved":True,"unit_scale":1,"origin_offset":[0,0,0],"reference_scale":1,"parts":{k:[k] for k in groups},"pivots":{"head":[0,0,3.83],"body":[0,0,2.02],"arm_l":[1.49,0,3.69],"arm_r":[-1.49,0,3.69],"leg_l":[.5,0,2.02],"leg_r":[-.5,0,2.02]},"face_planes":{"eye":-.69,"mouth":-.69,"brow":-.69}}}
(root/"project.json").write_text(json.dumps(p))
