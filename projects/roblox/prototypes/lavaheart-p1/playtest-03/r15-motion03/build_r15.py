"""Build the standalone local R15 playtest from approved Motion 03 GLBs."""
from pathlib import Path
from hashlib import sha256
import json
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
LAYOUT = {
    "LowerTorso": ("Root", "Waist"), "UpperTorso": ("Waist", "Neck"), "Head": ("Neck", ""),
    **{side+part: (a, b) for side in ("Left", "Right") for part, a, b in (
        ("UpperArm", "Shoulder", "Elbow"), ("LowerArm", "Elbow", "Wrist"), ("Hand", "Wrist", ""),
        ("UpperLeg", "Hip", "Knee"), ("LowerLeg", "Knee", "Ankle"), ("Foot", "Ankle", ""))},
}
FORMATS = {5121:"B", 5123:"H", 5125:"I", 5126:"f"}
WIDTHS = {"SCALAR":1, "VEC3":3, "VEC4":4}
# Units inherited from the P1 representation of Motion 03.
SCALE = .86
Q = 4096

def read_glb(path):
    raw = path.read_bytes()
    assert raw[:4] == b"glTF"
    size = struct.unpack_from("<I", raw, 12)[0]
    return json.loads(raw[20:20+size]), raw[28+size:]

def accessor(g, data, i):
    a = g["accessors"][i]
    v = g["bufferViews"][a["bufferView"]]
    fmt = "<" + FORMATS[a["componentType"]]*WIDTHS[a["type"]]
    stride = v.get("byteStride", struct.calcsize(fmt))
    off = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    return [struct.unpack_from(fmt, data, off+j*stride) for j in range(a["count"])]

def qmul(a, b):
    x,y,z,w=a
    xx,yy,zz,ww=b
    return (w*xx+x*ww+y*zz-z*yy,w*yy-x*zz+y*ww+z*xx,w*zz+x*yy-y*xx+z*ww,w*ww-x*xx-y*yy-z*zz)

def rotate(q, v):
    x,y,z,w=q
    return qmul(qmul(q,(*v,0)),(-x,-y,-z,w))[:3]

def pivots(g):
    out={}
    def walk(k, at=(0,0,0), q=(0,0,0,1)):
        n=g["nodes"][k]
        pt=tuple(a+b for a,b in zip(at,rotate(q,n.get("translation",(0,0,0)))))
        rot=qmul(q,n.get("rotation",(0,0,0,1)))
        out[n["name"]]=(-pt[0],pt[1],-pt[2])
        for child in n.get("children",[]): walk(child,pt,rot)
    for k in g["scenes"][g.get("scene",0)]["nodes"]: walk(k)
    return out


def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def unit(a):
    length=math.sqrt(dot(a,a))
    return tuple(x/length for x in a) if length>1e-8 else None

def fit(vertices,triangles):
    standard=((1,0,0),(0,1,0),(0,0,1))
    candidates=[standard]
    picks=[]
    volume=0
    for a,b,c in triangles:
        p,q,r=(vertices[k] for k in (a,b,c))
        edge=sub(q,p)
        normal=cross(edge,sub(r,p))
        area=dot(normal,normal)
        volume+=dot(p,cross(q,r))/6
        if area>1e-12: picks.append((area,normal,[edge,sub(r,q),sub(p,r)]))
    signatures=set()
    for _,normal,edges in sorted(picks,key=lambda p:-p[0]):
        axis_z=unit(normal)
        for edge in edges:
            axis_x=unit(edge)
            if axis_x is None: continue
            axis_y=cross(axis_z,axis_x)
            sig=tuple(sorted(tuple(round(a,2) for a in axis) for axis in (axis_x,axis_y,axis_z)))
            if sig not in signatures:
                candidates.append((axis_x,axis_y,axis_z))
                signatures.add(sig)
        if len(candidates)>=16: break
    def bounds(frame):
        vals=[[dot(v,axis) for v in vertices] for axis in frame]
        lo=[min(a) for a in vals]
        hi=[max(a) for a in vals]
        return lo,hi
    best=float("inf")
    for frame in candidates:
        lo,hi=bounds(frame)
        dims=[max(.018,b-a) for a,b in zip(lo,hi)]
        score=math.prod(dims)
        if score<best:
            chosen,mins,maxes=frame,lo,hi
            best=score
    ext=[max(.018,b-a) for a,b in zip(mins,maxes)]
    center=tuple(sum(((mins[k]+maxes[k])/2)*chosen[k][col] for k in range(3)) for col in range(3))
    fill=abs(volume)/best
    kind="Block"
    if len(vertices)>=10 and .38<=fill<=.67 and min(ext)>.045:
        kind="Ball"
    elif len(vertices)>=12 and .67<fill<.88:
        axis=min(range(3),key=lambda j: abs(math.log(ext[(j+1)%3]/ext[(j+2)%3])))
        if max(ext[(axis+1)%3],ext[(axis+2)%3])/min(ext[(axis+1)%3],ext[(axis+2)%3])<1.38:
            kind="Cylinder"
            chosen=chosen[axis:]+chosen[:axis]
            ext=ext[axis:]+ext[:axis]
    matrix=[chosen[col][row] for row in range(3) for col in range(3)]
    return kind,center,ext,matrix

def component_parts(v,f):
    parents={}
    positions={}
    for i,vertex in enumerate(v):
        parents[i]=i
    def root(a):
        if parents[a]!=a: parents[a]=root(parents[a])
        return parents[a]
    def merge(a,b):
        x,y=root(a),root(b)
        if x!=y: parents[max(x,y)]=min(x,y)
    # Share vertices with the same color and location, including split hard normals.
    for a,b,c,red,green,blue,glow in f:
        tri=(a,b,c)
        for i in tri:
            key=tuple(v[i][:3])+(red,green,blue,glow)
            if key in positions: merge(i,positions[key])
            else: positions[key]=i
        merge(a,b);merge(a,c)
    groups={}
    for a,b,c,red,green,blue,glow in f:
        group=(root(a),red,green,blue,glow)
        groups.setdefault(group,[]).append((a,b,c))
    output=[]
    for (_,red,green,blue,glow),tri in groups.items():
        ids=sorted({i for t in tri for i in t})
        refs={i:n for n,i in enumerate(ids)}
        pts=[tuple(x/Q for x in v[i][:3]) for i in ids]
        model=fit(pts,[tuple(refs[i] for i in t) for t in tri])
        output.append((*model,f"{red:02X}{green:02X}{blue:02X}",glow))
    return output

def capture(path):
    g,raw=read_glb(path)
    pos=pivots(g)
    joint={i:g["nodes"][n]["name"] for i,n in enumerate(g["skins"][0]["joints"])}
    bins={part:{"v":[], "index":{}, "f":[]} for part in LAYOUT}
    axes={}
    for part in bins:
        end=LAYOUT[part][1]
        child=("Left" if part.startswith("Left") else "Right")+{"Elbow":"LowerArm","Wrist":"Hand","Knee":"LowerLeg","Ankle":"Foot"}.get(end,"")
        if child in pos:
            dx=pos[child][0]-pos[part][0]
            dy=pos[child][1]-pos[part][1]
            axes[part]=(math.atan2(-dx,-dy),math.hypot(dx,dy)*SCALE)
    def remap(v,part,is_normal=False):
        x,y,z=-v[0],v[1],-v[2]
        if not is_normal:
            a,b,c=pos[part]
            x,y,z=x-a,y-b,z-c
        angle=axes.get(part,(0,0))[0]
        u,w=math.cos(angle),math.sin(angle)
        return x*u-y*w,x*w+y*u,z
    for p in g["meshes"][0]["primitives"]:
        a=p["attributes"]
        xyz,norm,joints,weights=[accessor(g,raw,a[k]) for k in ("POSITION","NORMAL","JOINTS_0","WEIGHTS_0")]
        assert all(max(v)>.999 and sum(i>.001 for i in v)==1 for v in weights)
        names=[joint[j[w.index(max(w))]] for j,w in zip(joints,weights)]
        material=g["materials"][p["material"]]["name"]
        color=tuple(bytes.fromhex(material.split()[-1]))+(material.startswith("Ion"),)
        ids=[t[0] for t in accessor(g,raw,p["indices"])]
        for k in range(0,len(ids),3):
            triangle=ids[k:k+3]
            vnames={names[j] for j in triangle}
            assert len(vnames)==1,vnames
            part=vnames.pop()
            if part=="Scarf": part="UpperTorso"
            obj=bins[part]
            f=[]
            for j in triangle:
                pt=tuple(round(x*SCALE*Q) for x in remap(xyz[j],part))
                no=tuple(round(x*127) for x in remap(norm[j],part,True))
                key=pt+no
                if key not in obj["index"]:
                    obj["index"][key]=len(obj["v"])
                    obj["v"].append(key)
                f.append(obj["index"][key])
            if len(set(f))==3: obj["f"].append((*f,*color))
    modules={}
    for name,obj in bins.items():
        v,f=obj["v"],obj["f"]
        assert v and f and len(v)<65536 and len(f)<20000
        lo=[min(p[i] for p in v) for i in range(3)]
        hi=[max(p[i] for p in v) for i in range(3)]
        mid=tuple((a+b)//2 for a,b in zip(lo,hi))
        shapes=component_parts(v,f)
        prefix="Left" if name.startswith("Left") else "Right" if name.startswith("Right") else ""
        anchor,child=LAYOUT[name]
        extra="" if name not in axes else f', second="{prefix}{child}RigAttachment", length={axes[name][1]:.6f}'
        dims=",".join(f"{(c-a)/Q:.6f}" for a,c in zip(lo,hi))
        depth=lo[1]/Q
        source=f'return {{anchor="{prefix}{anchor}RigAttachment", size={{{dims}}}, low={depth:.6f}, foot={str(name.endswith("Foot")).lower()}{extra}, triangles={len(f)}, cubes={{\n'
        for shape,center,ext,orient,color,glow in shapes:
            values=",".join(f"{x:.5f}" for x in (*center,*ext,*orient))
            source+='{'+f'"{shape}","{color}",{str(glow).lower()},{values}'+'},\n'
        source+='}}\n'
        modules[name]=(source,len(shapes))
    return modules

def find_item(root,name):
    return next(x for x in root.iter("Item") if x.findtext('Properties/string[@name="Name"]')==name)

def prop(item,name,klass):
    return ET.SubElement(item.find("Properties"),klass,{"name":name})

def module_xml(name,code,i):
    item=ET.Element("Item",{"class":"ModuleScript","referent":"RBX"+f"{9500000+i:032X}"})
    ET.SubElement(item,"Properties")
    prop(item,"Name","string").text=name
    prop(item,"Source","ProtectedString").text=code
    return ET.tostring(item,encoding="utf-8")

def source_pattern(name,klass):
    return re.compile(rb'(<Item class="'+klass.encode()+rb'" referent="[^"]+"><Properties>\s*<string name="Name">'+name.encode()+rb'</string>\s*(?:<bool name="Disabled">false</bool>\s*)?<ProtectedString name="Source">)(.*?)(</ProtectedString>)',re.S)

def build(base, glb_folder, out):
    original=base.read_bytes()
    assert sha256(original).hexdigest()=="cf85dfb2cea0fbceecf669ba97c32d03cef0cdf9471207956fa0a62f5d40d84f"
    data=original
    tree=ET.fromstring(original)
    # Use referent IDs to scope source replacement exactly within the selected Instance.
    edits=[("Showcase","ModuleScript","ShowcaseR15.lua"),("P1Diagnostics03","Script","RigDiagnostics.server.lua"),
           ("P1Diagnostics03","LocalScript","RigDiagnostics.client.lua"),("Playtest","ModuleScript","RigPlaytest.lua")]
    patterns=[]
    for name,klass,filename in edits:
        instance=next(x for x in tree.iter("Item") if x.get("class")==klass and x.findtext('Properties/string[@name="Name"]')==name)
        ref=instance.get("referent").encode()
        regex=re.compile(rb'(<Item class="'+klass.encode()+rb'" referent="'+ref+rb'"[^>]*>\s*<Properties>.*?<ProtectedString name="Source">)(.*?)(</ProtectedString>)',re.S)
        source=(HERE/filename).read_text(encoding="utf-8")
        data,n=regex.subn(lambda m:m[1]+escape(source).encode()+m[3],data)
        assert n==1,filename
        patterns.append(regex)
    content=[]
    for k,role in enumerate(("Phase","Anchor")):
        m=capture(glb_folder/(role+"-Roll03.glb"))
        print(role,len(m),"segments,",sum(n for _,n in m.values()),"fitted pieces")
        for i,(name,(code,_)) in enumerate(m.items()):
            content.append(module_xml("R15"+("A","B")[k]+name,code,k*len(m)+i))
    name=find_item(tree,"ReplicatedStorage").get("referent").encode()
    point=re.compile(rb'(<Item class="ReplicatedStorage" referent="'+name+rb'">\s*<Properties>.*?</Properties>)',re.S)
    splice=b"\n"+b"\n".join(content)+b"\n"
    data,n=point.subn(lambda m:m[1]+splice,data)
    assert n==1
    def mask(value):
        for r in patterns:
            value=r.sub(lambda m:m[1]+m[3],value)
        return value.replace(splice,b"",1)
    assert mask(original)==mask(data),"non-appearance content changed"
    after=ET.fromstring(data)
    assert len(list(after.iter("Item")))==len(list(tree.iter("Item")))+30
    with out.open("xb") as f: f.write(data)
    print(out,sha256(data).hexdigest(),len(data))

if __name__=="__main__":
    build(*(Path(x) for x in sys.argv[1:]))
