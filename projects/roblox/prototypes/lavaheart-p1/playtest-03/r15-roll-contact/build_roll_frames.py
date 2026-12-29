"""Retarget the four approved 60 Hz Motion 03 clips to the fitted R15 geometry."""
import base64
import csv
import json
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from build_r15 import LAYOUT, SCALE, accessor, read_glb, pivots, qmul, rotate, dot
NAMES=tuple(LAYOUT)
CLIPS=("Roll_Forward","Roll_Backward","Roll_Left","Roll_Right")
IDENTITY=(0,0,0,1)
TWIST=(0,1,0,0)
Q=4096
QQ=32760
GROUPS=("foot","hip","back","shoulder","hand","head","other")

def neg(q):
    return (-q[0],-q[1],-q[2],q[3])

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def mul(v,k):
    return tuple(x*k for x in v)

def lerp(a,b,t):
    return tuple((1-t)*x+t*y for x,y in zip(a,b))

def unit_q(q):
    size=math.sqrt(dot(q,q))
    return mul(q,1/size)

def fix_axes(v):
    return -v[0],v[1],-v[2]

def angle_for(part,pos):
    end=LAYOUT[part][1]
    side="Left" if part.startswith("Left") else "Right"
    nxt=side+{"Elbow":"LowerArm","Wrist":"Hand","Knee":"LowerLeg","Ankle":"Foot"}.get(end,"")
    if nxt not in pos: return 0
    return math.atan2(-(pos[nxt][0]-pos[part][0]),-(pos[nxt][1]-pos[part][1]))

def get_shapes(place):
    map_by_key={}
    for item in ET.parse(place).iter("Item"):
        name=item.findtext('Properties/string[@name="Name"]') or ""
        if name[:3]!="R15" or name[3:4] not in ("A","B"): continue
        part=item.findtext('Properties/ProtectedString[@name="Source"]')
        lines=re.findall(r'^\{"([^"]+)","[^"]+",(?:true|false),([\d.,-]+)\},$',part,re.M)
        assert lines,name
        map_by_key[name[3:]]=[(shape,[float(n) for n in values.split(",")]) for shape,values in lines]
    assert len(map_by_key)==30
    return map_by_key

def joint_world(g,tracks,frame):
    result={}
    def walk(k,p=(0,0,0),q=IDENTITY):
        n=g["nodes"][k]
        attrs=tracks.get(k,{})
        t=attrs["translation"][frame] if "translation" in attrs else n.get("translation",(0,0,0))
        r=attrs["rotation"][frame] if "rotation" in attrs else n.get("rotation",IDENTITY)
        if "scale" in attrs:
            assert max(abs(v-1) for v in attrs["scale"][frame])<.001,"nonrigid source"
        pp=add(p,rotate(q,t))
        qq=unit_q(qmul(q,r))
        result[n["name"]]=(pp,qq)
        for child in n.get("children",[]):walk(child,pp,qq)
    for k in g["scenes"][g.get("scene",0)]["nodes"]:walk(k)
    return result

def region(name,values):
    if name.endswith("Foot"): return "foot"
    if name.endswith("Hand"): return "hand"
    if name=="LowerTorso": return "hip"
    if name=="Head": return "head"
    if name.endswith("UpperArm"): return "shoulder"
    if name=="UpperTorso": return "back" if values[2]>=-.18 else "other"
    return "other"

def clearance(shape,values,p,q):
    # Vertical support of each actual fitted primitive, including its rotated extent.
    up=rotate(neg(q),(0,1,0))
    center=p[1]+dot(up,values[:3])
    d=[dot(up,values[6+j:15:3])*values[3+j]*.5 for j in range(3)]
    if shape=="Ball": radius=math.sqrt(dot(d,d))
    elif shape=="Cylinder": radius=abs(d[0])+math.hypot(*d[1:])
    else: radius=sum(abs(x) for x in d)
    return center-radius

def clearances(bones,shapes):
    minima={g:math.inf for g in GROUPS}
    for name,(p,q) in zip(NAMES,bones):
        for shape,values in shapes[name]:
            g=region(name,values)
            minima[g]=min(minima[g],clearance(shape,values,p,q))
    return minima

def sample_role(folder,name,shapes):
    g,b=read_glb(folder/(name+"-Roll03.glb"))
    neutral=joint_world(g,{},0)
    angles={name:angle_for(name,pivots(g)) for name in NAMES}
    for anim in g["animations"]:
        assert anim["name"] in CLIPS
        channels={}
        for ch in anim["channels"]:
            a=anim["samplers"][ch["sampler"]]
            t=ch["target"]; k=t.get("node")
            seconds=accessor(g,b,a["input"])
            assert len(seconds)==144 and all(abs(v[0]-i/60)<1e-5 for i,v in enumerate(seconds))
            channels.setdefault(k,{})[t["path"]]=accessor(g,b,a["output"])
        frames=[]
        for i in range(144):
            pose=joint_world(g,channels,i)
            root=fix_axes(pose["LowerTorso"][0])
            axis=[]
            for body in NAMES:
                p,q=pose[body]
                # Cancel displacement on the horizontal plane. The HumanoidRootPart is fixed.
                p=mul(fix_axes(p),SCALE)
                p=(p[0]-root[0]*SCALE,p[1],p[2]-root[2]*SCALE)
                inv=neg(neutral[body][1])
                relative=qmul(q,inv)
                flipped=qmul(qmul(TWIST,relative),neg(TWIST))
                angle=-angles[body]
                fitted=qmul(flipped,(0,0,math.sin(angle/2),math.cos(angle/2)))
                axis.append((p,unit_q(fitted)))
            frames.append(axis)
        yield anim["name"],frames

def chunks(s):
    return ",\n".join('"'+s[i:i+100]+'"' for i in range(0,len(s),100))

def main():
    place,folder,out=map(Path,sys.argv[1:4])
    shapes=get_shapes(place)
    out.mkdir(exist_ok=True,parents=True)
    records=[]
    for role,key in (("Phase","A"),("Anchor","B")):
        look={name:shapes[key+name] for name in NAMES}
        for clip,frames in sample_role(folder,role,look):
            original=[clearances(pose,look) for pose in frames]
            contact=[min(m.values()) for m in original]
            print(role,clip,"raw ground range",round(min(contact),3),round(max(contact),3),"phases",sorted({min(m,key=m.get) for m in original}))
            # Follow visible ground contact with a smoothed support-height envelope.
            # The max retains non-penetration at each 60 Hz sample.
            needed=[-n for n in contact]
            shifts=[]
            for i,current in enumerate(needed):
                window=[needed[min(143,max(0,i+d))] for d in (-2,-1,0,1,2)]
                s=max(current,sum(x*w for x,w in zip(window,(1,4,6,4,1)))/16)
                shifts.append(s+.008)
            raw=bytearray()
            for i,axis in enumerate(frames):
                adjusted=[]
                for p,q in axis:
                    moved=add(p,(0,shifts[i],0))
                    words=tuple(round(x*Q) for x in moved)+tuple(round(x*QQ) for x in q)
                    raw.extend(struct.pack("<7h",*words))
                    adjusted.append((tuple(x/Q for x in words[:3]),unit_q(tuple(x/QQ for x in words[3:]))))
                m=clearances(adjusted,look)
                first=min(m,key=m.get)
                records.append((role,clip,i,i/60,first,min(m.values()), *(m[g] for g in GROUPS)))
            packed=base64.b64encode(raw).decode("ascii")
            output='return table.concat({\n'+chunks(packed)+'\n})\n'
            (out/f"Roll03{key}{CLIPS.index(clip)+1}.lua").write_text(output,encoding="utf-8",newline="\n")
    with (out/"contacts-all-frames.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("rig","direction","frame","seconds","support","floor_clearance",*GROUPS))
        for row in records:writer.writerow([format(x,".5f") if isinstance(x,float) else x for x in row])
    assert len(records)==1152
    print("1152 exact 60 Hz frames")
if __name__=="__main__": main()
