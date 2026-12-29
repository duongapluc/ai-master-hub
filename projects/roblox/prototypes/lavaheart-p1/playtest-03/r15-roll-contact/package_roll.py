from pathlib import Path
from hashlib import sha256
import re,sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
from build_r15 import module_xml

here=Path(__file__).parent
before=Path(sys.argv[1]).read_bytes()
assert sha256(before).hexdigest()=="12ca5b55c6f9daab9681a06510438679c774ae61c32e4551eaaf76d64d920249"
edits=[("Showcase","ModuleScript","ShowcaseR15.lua"),("Playtest","ModuleScript","RigPlaytest.lua"),
    ("P1Diagnostics03","LocalScript","RigDiagnostics.client.lua"),("P1Diagnostics03","Script","RigDiagnostics.server.lua")]
parsed=ET.fromstring(before)
patterns=[]
after=before
for name,klass,file in edits:
    item=next(i for i in parsed.iter("Item") if i.get("class")==klass and i.findtext('Properties/string[@name="Name"]')==name)
    ref=item.get("referent").encode()
    rx=re.compile(rb'(<Item class="'+klass.encode()+rb'" referent="'+ref+rb'"[^>]*>\s*<Properties>.*?<ProtectedString name="Source">)(.*?)(</ProtectedString>)',re.S)
    code=escape((here/file).read_text(encoding="utf-8")).encode()
    after,n=rx.subn(lambda m:m[1]+code+m[3],after)
    assert n==1,name
    patterns.append(rx)
entries=["RollContact"]+[f"Roll03{k}{i}" for k in "AB" for i in range(1,5)]
splice=b"\n"+b"\n".join(module_xml(name,(here/(name+".lua")).read_text(encoding="utf-8"),600+i)
    for i,name in enumerate(entries))+b"\n"
rx=re.compile(rb'(<Item class="ReplicatedStorage" referent="[^"]+">\s*<Properties>.*?</Properties>)',re.S)
after,n=rx.subn(lambda m:m[1]+splice,after)
assert n==1
def mask(data):
    for rx in patterns:data=rx.sub(lambda m:m[1]+m[3],data)
    return data.replace(splice,b"",1)
assert mask(before)==mask(after),"gameplay or geometry changed"
assert len(list(ET.fromstring(after).iter("Item")))==len(list(parsed.iter("Item")))+9
out=Path(sys.argv[2])
with out.open("xb") as f:f.write(after)
print(str(out));print(sha256(after).hexdigest())
