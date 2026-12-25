"""Build an original interchangeable block-character cast, no Roblox or paid model service."""
import bpy, sys, math, json
from pathlib import Path
from mathutils import Vector, Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compat import K
from math import pi, sin, cos
ROOT=None
def smooth_mat(name, color, rough):
    m,nt,b=K._mat(name); K._set(b,Base_Color=K.col(color),Roughness=rough)
    return m

def lock(name, points, widths, depths, material):
    vs=[]; fs=[]; N=12
    for i,p in enumerate(points):
        p=Vector(p); t=(Vector(points[min(i+1,len(points)-1)])-Vector(points[max(0,i-1)])).normalized()
        u=Vector((0,-1,0)).cross(t)
        if u.length<.01: u=Vector((1,0,0))
        u.normalize(); v=t.cross(u).normalized()
        for j in range(N):
            a=2*pi*j/N; vs.append(p+u*(widths[i]*cos(a))+v*(depths[i]*sin(a)))
    for i in range(len(points)-1):
        for j in range(N): fs.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    fs.extend([tuple(reversed(range(N))),tuple((len(points)-1)*N+j for j in range(N))])
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update()
    ob=K._link(bpy.data.objects.new(name,me)); me.materials.append(material)
    for p in me.polygons:p.use_smooth=True
    su=ob.modifiers.new("Swept lock smoothing","SUBSURF"); su.levels=2; su.render_levels=2
    return ob

def finish_part(who, part, pivot, objects):
    # Bake editable accessory geometry into a rigid group; retain independent slots.
    dg=bpy.context.evaluated_depsgraph_get()
    for o in objects:
        if o.modifiers:
            ev=o.evaluated_get(dg)
            mesh=bpy.data.meshes.new_from_object(ev, depsgraph=dg, preserve_all_data_layers=True)
            o.data=mesh; o.modifiers.clear()
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects:o.select_set(True)
    bpy.context.view_layer.objects.active=objects[0]
    bpy.ops.object.join()
    o=bpy.context.object
    bpy.context.view_layer.update()
    o.data.transform(o.matrix_world)
    o.matrix_world=Matrix.Identity(4)
    for v in o.data.vertices:v.co-=Vector(pivot)
    o.name=f"{who}.{part}"; o["part"]=part;o["pivot"]=list(pivot)
    return o

def build(who,c):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    p=c.get("appearance",{})
    skin=smooth_mat("Toy skin",p.get("skin","#C89165"),.52)
    top=K.cloth(p.get("top","#365C79"),"weave","Woven jacket")
    trim=K.cloth(p.get("trim","#162E40"),"weave","Cuffs and collar")
    inner=K.cloth(p.get("accent","#C98B36"),"weave","Inner shirt")
    trousers=K.cloth(p.get("trousers","#343C4E"),"weave","Trousers")
    shoe=K.flat(p.get("shoes","#2B2528"),.58)
    sole=K.flat("#C4BFB4",.7); brass=K.flat("#B88642",.32,.7)
    hair=smooth_mat("Hair",p.get("hair","#4A2415"),.43)
    B=K.box; parts=[]
    # Keep the six parts close to the vendor's 5.2-stud coordinate contract.
    body=[B("Jacket",[1.94,1.02,1.82],(0,0,2.92),top,.075),
          B("Waist band",[1.94,1.035,.16],(0,0,2.04),trim,.035),
          B("Inner shirt",[.55,.07,1.30],(0,-.527,3.04),inner,.035)]
    for s in (-1,1):
        body.append(B("Lapel",[.29,.10,.70],(s*.34,-.565,3.43),trim,.035,rot=(0,s*16,0)))
        body.append(B("Pocket",[.43,.09,.28],(s*.54,-.557,2.47),trim,.045))
    for z in (2.60,2.96,3.32):body.append(K.cyl("Fastener",.059,.04,(0,-.59,z),brass,.01,rot=(90,0,0)))
    parts.append(finish_part(who,"body",(0,0,2.02),body))
    for s,part in ((1,"arm_l"),(-1,"arm_r")):
        x=s*1.49; pivot=(x,0,3.69)
        a=[B("Sleeve",[.89,1.00,1.50],(x,0,2.97),top,.085),
           B("Cuff",[.91,1.03,.13],(x,0,2.20),trim,.035),
           B("Hand",[.81,.85,.43],(x,-.015,1.94),skin,.075)]
        parts.append(finish_part(who,part,pivot,a))
    for s,part in ((1,"leg_l"),(-1,"leg_r")):
        x=s*.50; leg=[B("Trouser leg",[.93,.97,1.80],(x,0,1.10),trousers,.06),
            B("Shoe",[.97,1.18,.32],(x,-.09,.21),shoe,.065),
            B("Sole",[.99,1.19,.095],(x,-.09,.05),sole,.025)]
        parts.append(finish_part(who,part,(x,0,2.02),leg))
    # Squared head with a small radius, not a cylindrical catalog head.
    head=[B("Squared head",[1.64,1.38,1.36],(0,0,4.51),skin,.13)]
    style=p.get("hair_style","swept")
    if style!="bald":
        head.append(B("Hair crown",[1.67,1.48,.39],(0,-.005,5.115),hair,.17))
        head.append(B("Hair rear",[1.68,.44,.94],(0,.53,4.85),hair,.17))
        for s in (-1,1):
            head.append(lock("Temple lock",[(s*.50,.1,5.25),(s*.78,-.25,5.05),(s*.80,-.44,4.75),(s*.75,-.50,4.60)],[.10,.16,.10,.012],[.10,.11,.07,.008],hair))
        for i in range(7):
            x=-.68+i*.22; end=x+(.16 if style=="swept" else .025*(-1)**i)
            z=4.81+(.13 if i in (0,6) else .065*(i%3))
            head.append(lock("Sculpted fringe",[(x*.72,-.05,5.34),(x,-.38,5.34),(x+.045,-.72,5.12),(end,-.75,z)],[.075,.22,.18,.012],[.085,.15,.125,.009],hair))
        if style=="long":
            for s in (-1,1): head.append(B("Long back hair",[.40,.43,1.17],(s*.64,.48,4.50),hair,.17))
    h=finish_part(who,"head",(0,0,3.83),head)
    h["scale"]=1.;h["legs"]=True
    for label in ("eye","mouth","brow"):h["y_"+label]=-.69
    parts.append(h)
    if set(o["part"] for o in parts)!={"body","head","arm_l","arm_r","leg_l","leg_r"}:raise RuntimeError("Missing part")
    out=ROOT/"cast"/(who+".blend");out.parent.mkdir(exist_ok=True)
    bpy.ops.file.pack_all();bpy.data.libraries.write(str(out),set(parts),fake_user=True,compress=True)
    print("CAST",who,out,flush=True)
if __name__=="__main__":
    ARGS=sys.argv[sys.argv.index("--")+1:]
    ROOT=Path(ARGS[0]).resolve()
    project=json.loads((ROOT/"project.json").read_text())
    for who,c in project["cast"].items():
        if c.get("source","procedural")=="procedural":build(who,c)
