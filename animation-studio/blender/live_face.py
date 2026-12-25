"""Original graphic face layer; replaces the default vendor iris/white style for new actors.
All poses share one design, with independent interpolated controls. A face is deliberately
not generated or baked into a purchased mesh."""
import bpy, math, bmesh
from mathutils import Vector
from compat import K, A

STATES = {
    "neutral": (0,0,0,1,0), "smile": (.52,.04,.04,.91,.02),
    "hope": (.24,.16,.20,1,.03), "soft": (.30,.07,.10,.88,0),
    "grin": (.85,.10,.12,.72,0), "happy": (.78,.16,.13,.72,.03),
    "wide": (-.10,.60,.63,1.12,.06), "ask": (0,.38,.15,1.03,.01),
    "sad": (-.65,.36,.42,.81,-.02), "stern": (0,-.48,-.55,.82,-.02),
    "worry": (-.62,.55,.69,.98,0), "strain": (-.32,-.44,-.5,.66,0),
    "call": (.15,.35,.40,1.05,0), "relief": (.65,.14,.06,.78,.03),
    "sleep": (0,0,0,.08,0),
}
def mat(name,col,rough=.4):
    m,nt,b=K._mat(name); K._set(b,Base_Color=K.col(col),Roughness=rough);return m
def ell(name,loc,scale,material,parent):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=1)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free()
    me.materials.append(material)
    for p in me.polygons:p.use_smooth=True
    ob=K._link(bpy.data.objects.new(name,me),parent);ob.location=loc;ob.scale=scale;ob.visible_shadow=False
    return ob
def driver(idb,path,root,key,expr="v",index=None):
    fc=idb.driver_add(path,index) if index is not None else idb.driver_add(path)
    d=fc.driver;v=d.variables.new();v.name="v";v.type="SINGLE_PROP";v.targets[0].id=root;v.targets[0].data_path=f'["{key}"]'
    d.expression=expr
def stroke(name,parent,loc,material,width=.17,r=.017,curve=.0):
    def points(c):
        vs=[]
        for i in range(25):
            u=-1+2*i/24;z=c*(1-u*u)
            for j in range(12):
                a=math.tau*j/12;rad=r*(.54+.46*math.sin(math.pi*i/24))
                vs.append((width*u,rad*math.cos(a),z+rad*math.sin(a)))
        return vs
    fs=[(i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j) for i in range(24) for j in range(12)]
    fs.extend([tuple(reversed(range(12))),tuple(288+j for j in range(12))])
    me=bpy.data.meshes.new(name);me.from_pydata(points(curve),[],fs);me.update();me.materials.append(material)
    ob=K._link(bpy.data.objects.new(name,me),parent);ob.location=loc;ob.visible_shadow=False
    for p in me.polygons:p.use_smooth=True
    return ob,points
def key_prop(o,k,f,v,interp="BEZIER"):
    o[k]=float(v);path=f'["{k}"]';o.keyframe_insert(data_path=path,frame=f)
    for fc in K.fcurves(o):
        if fc.data_path==path:
            for p in fc.keyframe_points:
                if abs(p.co.x-f)<.01:p.interpolation=interp
    return o

class LiveFace:
    def __init__(self,who,joint,data,pivot):
        conf=A.P["cast"].get(who,{}).get("face",{})
        S=data["scale"];self.S=S;self.c=conf;self.eye_open=[(1,1.)]
        # The known face plane or the importer ray-probed surface anchors each feature.
        y=data["y_eye"]-.025;root=self.root=K.empty(who+"_FACE_CTRL",(0,y,0),joint)
        props={"curve":0.,"brow_l":0.,"brow_r":0.,"open":1.,"gaze_x":0.,"gaze_z":0.,"with_viseme":0.}
        for k,v in props.items():
            root[k]=v; root.id_properties_ui(k).update(min=0 if k in ("open","with_viseme") else -1,max=1.2 if k=="open" else 1)
        ink=mat("Eye ink",conf.get("ink","#100F13"),.37);white=mat("Catchlights","#F4F8FF",.32)
        lip=mat("Drawn mouth",conf.get("lips","#40271E"),.52)
        brow=mat("Brows",conf.get("brow","#36251D"),.52)
        eye_z=conf.get("eye",4.44)*S-pivot[2];mouth_z=conf.get("mouth",4.09)*S-pivot[2]
        dx=conf.get("dx",.267)*S;rx=conf.get("eye_rx",.115)*S;rz=conf.get("eye_rz",.162)*S
        for s,k in ((-1,"l"),(1,"r")):
            e=K.empty("eye_"+k,(s*dx,-.007,eye_z),root)
            driver(e,"location",root,"gaze_x",f"{s*dx}+{.033*S}*v",0)
            driver(e,"location",root,"gaze_z",f"{eye_z}+{.025*S}*v",2)
            driver(e,"scale",root,"open","max(.04,v)",2)
            ell("oval eye",(0,0,0),(rx,.026*S,rz),ink,e)
            ell("main glint",(-rx*.28,-.023*S,rz*.35),(rx*.30,.010*S,rz*.26),white,e)
            ell("small glint",(rx*.27,-.023*S,-rz*.35),(rx*.13,.007*S,rz*.10),white,e)
            b=K.empty("brow_"+k,(s*dx,-.006,eye_z+rz+.09*S),root)
            driver(b,"rotation_euler",root,"brow_"+k,f"{-s*.48}*v",1)
            driver(b,"location",root,"brow_"+k,f"{eye_z+rz+.09*S}+{.075*S}*v",2)
            stroke("curved brow",b,(0,0,0),brow,rx*.91,.018*S,.021*S)
        # Closed-mouth curvature is an actual morph, not visibility swapping.
        mouth,coords=stroke("live mouth",root,(0,data["y_mouth"]-y-.026,mouth_z),lip,.143*S,.015*S,0)
        mouth.shape_key_add(name="Basis")
        for label,c,expr in (("Smile",-.097*S,"max(0,v)"),("Concern",.065*S,"max(0,-v)")):
            key=mouth.shape_key_add(name=label)
            for ve,co in zip(key.data,coords(c)):ve.co=co
            driver(key,"value",root,"curve",expr)
        driver(mouth,"scale",root,"with_viseme","1-v",0)
        self.visemes={}
        for name,sx,sz in (("o",.078,.100),("a",.137,.088),("e",.144,.042),("teeth",.13,.032),("grin",.15,.080)):
            ob=ell("viseme_"+name,(0,data["y_mouth"]-y-.024,mouth_z),(sx*S,.019*S,sz*S),lip,root)
            self.visemes[name]=(ob,tuple(ob.scale))
        self.set(1,"neutral")
    def pose(self,f,**channels):
        for k,v in channels.items():
            if k not in ("curve","brow_l","brow_r","open","gaze_x","gaze_z"):raise ValueError("Unknown facial control "+k)
            lo=0 if k=="open" else -1;hi=1.2 if k=="open" else 1
            if not lo<=v<=hi:raise ValueError("Out of range "+k)
            key_prop(self.root,k,f,v)
        return self
    def mouth(self,f,k):
        use=k in self.visemes
        key_prop(self.root,"with_viseme",f,int(use),"CONSTANT")
        for n,(o,s) in self.visemes.items(): K.key(o,"scale",f,s if n==k else (0,0,0),"CONSTANT")
        if not use:
            key_prop(self.root,"curve",f,{"smile":.65,"small":.25,"frown":-.65}.get(k,0))
    def set(self,f,ex,intensity=1.):
        if ex not in STATES:raise ValueError("Unknown expression "+ex)
        if not 0<=intensity<=1:raise ValueError("Intensity must be 0..1")
        c,l,r,o,g=STATES[ex]
        self.mouth(f,"line");self.pose(f,curve=c*intensity,brow_l=l*intensity,brow_r=r*intensity,open=1+(o-1)*intensity,gaze_z=g*intensity)
        self.eye_open.append((f,1+(o-1)*intensity))
        return self
    def blink(self,f):
        o=next(v for a,v in reversed(sorted(self.eye_open)) if a<=f)
        for ff,v in ((f,o),(f+2,.05),(f+3,.05),(f+5,o)):key_prop(self.root,"open",ff,v)
    def look(self,f,x=0,z=0,dur=2):
        self.pose(f,gaze_x=max(-1,min(1,x)),gaze_z=max(-1,min(1,z)))
# The body/pose/camera implementation remains from the pinned upstream dependency.
A.Face=LiveFace
