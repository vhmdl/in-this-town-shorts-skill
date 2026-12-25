#!/usr/bin/env python3
"""Portable CLI for original cinematic block-character projects.
Examples: python scripts/studio.py init demo; python scripts/studio.py prepare demo; 
python scripts/studio.py render demo --mode stills --width 360 --samples 8"""
import argparse,hashlib,json,math,re,shutil,subprocess,sys
from pathlib import Path
HOME=Path(__file__).resolve().parents[1]
IDs=re.compile(r"^[a-zA-Z0-9_-]+$")
EMOTIONS={"neutral","smile","hope","soft","grin","happy","wide","ask","sad","stern","worry","strain","call","relief","sleep"}
def load(root,name):return json.loads((root/name).read_text(encoding="utf-8"))
def bounded(root,p):
    p=(root/p).resolve()
    if not p.is_relative_to(root):raise ValueError("Path outside project")
    return p
def finite(v):return type(v) in (int,float) and math.isfinite(v)
def vector(v,n):return isinstance(v,list) and len(v)==n and all(finite(x) for x in v)
def require(q,msg):
    if not q:raise ValueError(msg)
def validate(root):
    p=load(root,"project.json");ss=load(root,"shots.json")["shots"]
    require(p["fps"] in (24,25,30,60),"Choose a single supported fps")
    require(type(p["width"]) is int and 128<=p["width"]<=2160 and p["width"]%2==0,"Invalid even width")
    require(p.get("engine","CYCLES") in ("CYCLES","EEVEE"),"Invalid engine")
    require(p["profile"] in ("miniature-drama","fantasy-cinematic"),"Choose a look profile")
    require(isinstance(p["cast"],dict) and p["cast"],"Cast cannot be empty")
    for n,c in p["cast"].items():
        require(IDs.fullmatch(n),"Invalid cast ID")
        require(c.get("source","procedural") in ("procedural","glb"),"Unknown cast source")
        if c.get("source")=="glb":
            a=c["asset"];require(bounded(root,a["path"]).is_file(),"Missing GLB")
            require(a.get("source_provider") and a.get("license") and a.get("blank_face_approved"),"Generated asset approval/provenance required")
    require(isinstance(ss,list) and ss,"No shots")
    seen=set()
    for s in ss:
        id=s["id"];frames=s["frames"]
        require(isinstance(id,str) and IDs.fullmatch(id) and id not in seen,"Invalid or duplicate shot ID");seen.add(id)
        require(type(frames) is int and frames>5,"Invalid shot duration")
        require(s.get("purpose"),"Each shot needs a narrative purpose")
        require(s["set"] in ("archive","courtyard"),"Set not implemented; add an editable template")
        require(s["lighting"] in ("day","moonlight","warm_interior","magic"),"Unknown lighting preset")
        require(s.get("actors"),"Shot needs actors")
        actors=set()
        for a in s["actors"]:
            require(IDs.fullmatch(a["id"]) and a["id"] not in actors,"Invalid or duplicate actor ID");actors.add(a["id"])
            require(a["cast"] in p["cast"],"Actor does not reference cast")
            require(vector(a["at"],3),"Invalid actor position")
            require(finite(a.get("size",1)) and .4<=a.get("size",1)<=2,"Invalid actor size")
            require(a.get("beats") and a["beats"][0]["frame"]==1,"First acting beat must be frame 1")
            prev=0
            for b in a["beats"]:
                f=b["frame"];require(type(f) is int and prev<f<=frames,"Acting beats must increase within shot");prev=f
                if "emotion" in b:require(b["emotion"] in EMOTIONS and 0<=b.get("intensity",1)<=1,"Emotion or intensity invalid")
                if "gaze" in b:require(vector(b["gaze"],2) and all(-1<=x<=1 for x in b["gaze"]),"Invalid gaze")
                if b.get("blink"):require(f+5<=frames,"Blink extends beyond shot")
                for k,v in b.get("face",{}).items():
                    require(k in ("curve","brow_l","brow_r","open","gaze_x","gaze_z") and finite(v) and (0 if k=="open" else -1)<=v<=(1.2 if k=="open" else 1), "Invalid facial channel")
                for k,v in b.get("body",{}).items():
                    if k in ("arm_l","arm_r","head","torso","at"):require(vector(v,3),"Invalid body vector")
                    elif k=="tip":require(vector(v,2),"Invalid torso tip")
                    else:require(k in ("leg_l","leg_r","yaw") and finite(v),"Unknown or invalid body channel")
            for m in a.get("walk",[]):
                require(type(m["start"]) is int and 1<=m["start"]<m["end"]<=frames and vector(m["from"],3) and vector(m["to"],3),"Invalid walk")
            for d in a.get("dialogue",[]):
                require(p.get("audio",{}).get("file") and d.get("words"),"Dialogue requires aligned sound")
                require(all(type(w["f"]) is int and 1<=w["f"]<w["e"]<=frames and isinstance(w["word"],str) for w in d["words"]),"Dialogue frames outside shot")
        c=s["camera"];require(finite(c["lens"]) and 18<=c["lens"]<=100 and finite(c["fstop"]) and c["fstop"]>0,"Camera parameters invalid")
        require(c["keys"] and c["keys"][0]["frame"]==1,"Camera needs initial frame")
        frames_seen=0
        for k in c["keys"]:
            require(type(k["frame"]) is int and frames_seen<k["frame"]<=frames,"Invalid camera key frame");frames_seen=k["frame"]
            require(vector(k["location"],3) and vector(k["target"],3) and k["location"]!=k["target"],"Invalid camera target")
    if p.get("audio"):
        a=p["audio"];require(bounded(root,a["file"]).is_file(),"Audio missing")
        require(a.get("timing_source") in ("forced_alignment","manual_verified"),"Final audio needs measured word alignment")
        old=0;total=sum(s["frames"] for s in ss)/p["fps"]
        require(isinstance(a.get("words"),list),"Aligned words required")
        for w in a["words"]:
            require(isinstance(w["text"],str) and finite(w["start"]) and finite(w["end"]) and old<=w["start"]<w["end"]<=total,"Invalid word timing");old=w["end"]
    return p,ss

def digest(root,p):
    h=hashlib.sha256()
    for name in ("project.json","shots.json"): h.update((root/name).read_bytes())
    for f in sorted(HOME.rglob("*.py")):
        h.update(str(f.relative_to(HOME)).encode());h.update(f.read_bytes())
    for n,c in sorted(p["cast"].items()):
        f=root/"cast"/(n+".blend")
        require(f.is_file(),"Missing cast: "+n+"; run prepare")
        h.update(f.read_bytes())
    for v in (p.get("hdri"),p.get("audio")):
        if v:h.update(bounded(root,v.get("path",v.get("file"))).read_bytes())
    return h.hexdigest()
def run(args):subprocess.run([str(x) for x in args],check=True)
def blender(args,script,*argv):
    exe=args.blender or shutil.which("blender")
    require(exe,"Blender not found; supply --blender /path/to/blender.exe")
    run([exe,"-b","--factory-startup","--python-exit-code","1","-P",HOME/"blender"/script,"--",*argv])
def init(root):
    root.mkdir(parents=True,exist_ok=False)
    for name in ("project.json","shots.json"):shutil.copy2(HOME/"examples"/name,root/name)
    (root/"assets/raw").mkdir(parents=True);print("Created original example at",root)
def prepare(root,args):
    p,_=validate(root)
    if any(c.get("source","procedural")=="procedural" for c in p["cast"].values()):
        blender(args,"cast_builder.py",root)
    if any(c.get("source")=="glb" for c in p["cast"].values()):
        blender(args,"import_asset.py",root)
    print("Cast SHA",digest(root,p))
def ass_time(t):
    cs=round(t*100);return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"
def captions(root,p,out):
    a=p.get("audio")
    if not a:return None
    ass=out/"captions.ass";width=p["width"];height=round(width*16/9/2)*2
    text=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,DejaVu Sans,{round(width*.052)},&H00FFFFFF,&H00FFFFFF,&H00101010,&H00000000,-1,0,0,0,100,100,0,0,1,{max(2,round(width*.004))},0,2,35,35,{round(height*.24)},1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    for w in a["words"]:
        t=w["text"].replace("\\","").replace("{","").replace("}","").replace("\n"," ")
        text+=f'Dialogue: 0,{ass_time(w["start"])},{ass_time(w["end"])},Default,,0,0,0,,{t}\n'
    ass.write_text(text,encoding="utf-8");return ass
def assemble(root,p,ss,out,args):
    ff=shutil.which("ffmpeg");require(ff,"ffmpeg missing")
    frames=[];fps=p["fps"];report=load(out,"report.json")
    for s in report["shots"]:
        n=len(s["rendered_frames"]);shotdir=out/s["shot"]
        require(s["rendered_frames"]==list(range(1,n+1)),"Noncontiguous frames")
        require(all((shotdir/f"{f:05d}.png").is_file() for f in range(1,n+1)),"Missing rendered frames")
        dest=out/(s["shot"]+".mp4")
        run([ff,"-v","error","-y","-framerate",fps,"-start_number",1,"-i",shotdir/"%05d.png","-frames:v",n,"-c:v","libx264","-pix_fmt","yuv420p",dest])
        frames.append(dest)
    require(frames,"No shots to assemble")
    listing=out/"concat.txt";listing.write_text("".join(f"file '{x.name}'\n" for x in frames))
    raw=out/"silent.mp4";run([ff,"-v","error","-y","-f","concat","-safe","1","-i",listing,"-c","copy",raw])
    result=out/"studio.mp4"
    if p.get("audio") and not args.ids and not args.max_frames:
        # Force exact timeline: audio may not run beyond the cut. No stretching.
        ass=captions(root,p,out); audio=bounded(root,p["audio"]["file"])
        subprocess.run([ff,"-v","error","-y","-i","silent.mp4","-i",str(audio),"-vf","ass=captions.ass","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-af","apad","-shortest","studio.mp4"],cwd=out,check=True)
    else:shutil.copy2(raw,result)
    probe=shutil.which("ffprobe");require(probe,"ffprobe missing")
    d=json.loads(subprocess.check_output([probe,"-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate,nb_frames","-of","json",str(result)]))
    v=d["streams"][0];require(int(v["nb_frames"])==sum(len(s["rendered_frames"]) for s in report["shots"]),"Frame count mismatch")
    require(v["r_frame_rate"]==f"{fps}/1","Frame rate mismatch")
    print("VERIFIED",result,v)
def render(root,args):
    p,ss=validate(root);sha=digest(root,p)
    require(args.width is None or args.width%2==0 and 128<=args.width<=2160,"Width must be even, 128..2160")
    require(args.samples is None or 1<=args.samples<=1024,"Invalid samples")
    require(not args.ids or set(args.ids.split(",")).issubset({s["id"] for s in ss}),"Unknown selected shot")
    if args.mode=="final":
        require(not args.max_frames and not args.ids and args.width in (None,p["width"]),"Final must render the entire approved plan")
        receipt=load(root/"out"/"motion","report.json")
        require(receipt["plan_hash"]==sha and all(x["rendered_frames"]==list(range(1,x["expected_frames"]+1)) and not x["qa"]["intersections"] for x in receipt["shots"]) and [s["shot"] for s in receipt["shots"]]==[s["id"] for s in ss],"Complete clean matching motion preview required")
        require(args.approve==sha,"Pass approval SHA only after user approves motion preview")
    opts={"mode":args.mode,"width":args.width or (p["width"] if args.mode=="final" else 360),
          "samples":args.samples,"ids":args.ids.split(",") if args.ids else [],"max_frames":args.max_frames,
          "scan_step":1 if args.mode=="final" else 4,"plan_hash":sha}
    stale=root/"out"/args.mode/"report.json"
    stale.unlink(missing_ok=True)
    blender(args,"render_project.py",root,json.dumps(opts))
    out=root/"out"/args.mode
    if args.mode!="stills":assemble(root,p,ss,out,args)
    print("PLAN APPROVAL SHA",sha)
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--blender")
    sub=parser.add_subparsers(dest="cmd",required=True)
    for command in ("init","validate","prepare","inspect","render"):
        a=sub.add_parser(command);a.add_argument("project",type=Path)
        if command=="inspect":a.add_argument("path")
        if command=="render":
            a.add_argument("--mode",choices=["stills","motion","final"],default="stills")
            a.add_argument("--width",type=int);a.add_argument("--samples",type=int);a.add_argument("--ids");a.add_argument("--max-frames",type=int);a.add_argument("--approve")
    args=parser.parse_args();root=args.project.resolve()
    try:
        if args.cmd=="init":init(root)
        elif args.cmd=="validate":validate(root);print("Plan valid")
        elif args.cmd=="prepare":prepare(root,args)
        elif args.cmd=="inspect":blender(args,"import_asset.py",root,"--inspect",args.path)
        else:render(root,args)
    except (ValueError,KeyError,TypeError,FileNotFoundError,subprocess.CalledProcessError) as e:parser.exit(1,f"Studio error: {e}\n")
if __name__=="__main__":main()
