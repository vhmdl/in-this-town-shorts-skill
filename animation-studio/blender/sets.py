"""Original editable environment templates; local registered HDRIs optional."""
import bpy, math
from pathlib import Path
from compat import K, A

def marked(o):o["solid"]=True;return o
def palette():
    return dict(wood=K.wood("#42291D","#906738",planks=.85),dark=K.wood("#272B33","#494B49"),
                stone=K.flat("#80919D",.86),brass=K.flat("#C89C50",.36,.72))
def archive():
    p=palette();B=K.box
    B("floor",(20,22,.24),(0,0,-.12),p["wood"],.03)
    B("rear wall",(20,.25,9),(0,8,4.5),K.brick("#52636A","#6B7B80","#35454C"),.02)
    for x in (-5,0,5):
        B("bookcase back",(4.38,.25,6.7),(x,7.35,3.35),p["dark"],.045)
        for sx in (-1,1): B("upright",(.20,1.1,6.6),(x+sx*2.12,6.88,3.3),p["wood"],.035)
        for j in range(5):
            z=.32+j*1.34;B("shelf",(4.3,1.14,.16),(x,6.86,z),p["wood"],.035)
            for i in range(10):
                h=.62+.12*((i*7+j*3)%5); c=["#914D3F","#35596A","#917544","#45574D","#73566A"][(i+j)%5]
                B("book spine",(.30,.55,h),(x-1.79+i*.39,6.66,z+.09+h/2),K.flat(c,.79),.035)
    B("window recess",(3.25,.20,4.6),(-6.2,5.6,5.1),K.emit("#93BEE1",1.1),.03)
    for z in (3.0,7.20):B("window frame",(3.48,.28,.18),(-6.2,5.45,z),p["dark"],.025)
    for x in (-7.8,-6.2,-4.6):B("window frame",(.16,.28,4.4),(x,5.45,5.1),p["dark"],.025)
    # Side furniture is kept off the actor's swept footprint.
    marked(B("desk top",(2.7,1.55,.20),(3.4,.8,2.42),p["wood"],.08))
    for x in (2.3,4.5):
        for y in (.20,1.40):marked(B("desk leg",(.21,.22,2.31),(x,y,1.155),p["wood"],.035))
    K.cyl("brass dish",.55,.12,(3.4,.8,2.58),p["brass"],.035)
    K.cyl("seed glass",.31,.52,(3.4,.8,2.91),K.emit("#8BEBBD",1.6),.10,verts=24)
    K.cyl("lamp base",.34,.14,(-3.2,3.6,3.1),p["brass"],.04)
    B("side cabinet",(2.15,1.25,3),(-3.3,3.6,1.5),p["wood"],.09)
    K.cyl("lamp stem",.055,.72,(-3.2,3.6,3.55),p["brass"],.01)
    K.cyl("lamp shade",.60,.52,(-3.2,3.6,4.1),K.flat("#D8A86E",.58),.03,radius2=.35)
    return {"seed":(3.4,.8,2.91),"lamp":(-3.2,3.6,4.0)}
def courtyard():
    p=palette();B=K.box
    B("ground",(70,70,.22),(0,0,-.12),K.flat("#9A8F77",.87),.02)
    stone=K.brick("#8A9796","#B0ABA3","#636B69")
    B("courtyard wall",(22,.5,6.0),(0,8,3),stone,.06)
    for x in (-8,-4,0,4,8):
        B("pillar",(.7,.86,6.8),(x,7.65,3.4),p["stone"],.09)
        B("capital",(1.08,1.08,.28),(x,7.65,6.7),p["stone"],.07)
    for x in (-6,6):
        for y in (2.5,5):
            K.cyl("planter",.70,1.1,(x,y,.55),K.flat("#775842",.75),.05,radius2=.58)
            for j in range(6):
                B("leaf",(.30,.09,1.8),(x,y,1.8),K.flat("#45684C",.64),.04,rot=(15,27,j*60))
    return {}
SETS={"archive":archive,"courtyard":courtyard}

def light_profile(name,targets,project,root):
    # Ratios must be checked on the subject; wattage is only a starting point
    # for this 5.2-stud scene. No universal brightness target.
    if name=="day":
        A.mood("day",az=-40,sun_mult=.52,exposure=-.1)
    elif name=="moonlight":
        A.mood("night",az=130)
        A.light("cool face fill","AREA",(-3,-5,6),270,"#8AADE0",target=(0,0,4),size=4,shadow=True)
    elif name in ("warm_interior","magic"):
        K.world((.14,.18,.25),.32)
        A.light("warm window key","AREA",(-4,-4,7.2),1050,"#FFE0AE",target=(0,0,3.3),size=4,shadow=True)
        A.light("cool frontal fill","AREA",(4,-5,5),390,"#90B7E9",target=(0,0,3.8),size=4,shadow=True)
        A.light("cool shoulder rim","AREA",(2.5,4.5,7),850,"#9CCFFF",target=(0,0,3.8),size=3,shadow=True)
        if "lamp" in targets:A.light("visible lamp practical","POINT",targets["lamp"],90,2900,size=.35)
        if name=="magic" and "seed" in targets:
            A.light("seed spill","POINT",targets["seed"],500,"#70F8AE",size=.24,shadow=True)
            # Glow belongs to bright emitters only.
            sc=bpy.context.scene;sc.use_nodes=True;nt=sc.node_tree;nt.nodes.clear()
            r=nt.nodes.new("CompositorNodeRLayers");g=nt.nodes.new("CompositorNodeGlare");g.glare_type="FOG_GLOW"
            try:g.threshold=1.5;g.quality="MEDIUM";g.size=7
            except AttributeError:pass
            o=nt.nodes.new("CompositorNodeComposite");nt.links.new(r.outputs["Image"],g.inputs["Image"]);nt.links.new(g.outputs["Image"],o.inputs["Image"])
    else:raise ValueError("Unknown light profile "+name)
    hdri=project.get("hdri")
    if hdri:
        path=(root/hdri["path"]).resolve()
        if not path.is_relative_to(root) or not path.is_file() or not hdri.get("license"):raise ValueError("HDRI must be a local licensed file")
        w=bpy.context.scene.world;w.use_nodes=True;nt=w.node_tree
        bg=next(n for n in nt.nodes if n.type=="BACKGROUND")
        tex=nt.nodes.new("ShaderNodeTexEnvironment");tex.image=bpy.data.images.load(str(path));nt.links.new(tex.outputs["Color"],bg.inputs["Color"])
        bg.inputs["Strength"].default_value=float(hdri.get("strength",.35))
