"""Build standalone Studio-only QA copy, leaving all original files untouched."""
from pathlib import Path
import hashlib,sys,xml.etree.ElementTree as E
base=Path(__file__).resolve().parent
original=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'Lavaheart-P1-03.rbxlx'
assert hashlib.sha256(original.read_bytes()).hexdigest()=='f3207d409ec8ccd39b765d7b0959581191b9227c998ccd622e134b2dd0d74439'
r=E.parse(original).getroot()
def get(parent,name):
 return next(x for x in parent.findall('Item') if x.findtext('Properties/string[@name="Name"]')==name)
def src(obj):return obj.find('Properties/ProtectedString[@name="Source"]')
def patch(obj,before,after):
 s=src(obj);assert s.text.count(before)==1,before
 s.text=s.text.replace(before,after)
def insert(obj,kind,filename,num):
 x=E.SubElement(obj,'Item',{'class':kind,'referent':'RBX'+format(100000+num,'032X')})
 p=E.SubElement(x,'Properties')
 E.SubElement(p,'string',name='Name').text='P1Diagnostics03'
 E.SubElement(p,'bool',name='Disabled').text='false'
 E.SubElement(p,'ProtectedString',name='Source').text=(base/filename).read_text(encoding='utf-8')
ss=get(r,'ServerScriptService')
sp=get(get(r,'StarterPlayer'),'StarterPlayerScripts')
client=get(sp,'Lavaheart')
play=get(get(r,'ReplicatedStorage'),'Playtest')
patch(client,'    soft.Activated:Connect(function()','    local function flipEffects()')
patch(client,'    end)\n    fit()','    end\n    soft.Activated:Connect(flipEffects)\n    fit()')
patch(client,'observe=Playtest.start({gui=gui,','''observe=Playtest.start({command=command,fx=flipEffects,gui=gui,''')
patch(play,'function Playtest.start(o)','''function Playtest.start(o)
    local count={}
    local sound=o.sound
    o.sound=function(k,...)
        count[k]=(count[k] or 0)+1
        return sound(k,...)
    end''')
patch(play,'    toggle.Activated:Connect(function()','    local function flipModel()')
patch(play,'    end)\n    cycle.Activated:Connect(function()','    end\n    toggle.Activated:Connect(flipModel)\n    cycle.Activated:Connect(function()')
patch(play,'    demo.Activated:Connect(function()','    local function runPreview()')
patch(play,'    end)\n    local bound,hook','''    end
    demo.Activated:Connect(runPreview)
    Playtest.qa={
        state=o.state,command=o.command,count=count,ids=o.configured,
        model=function(on)
            assert(not broken and mover, "visual layer unavailable")
            if enabled~=on then flipModel() end
        end,
        reduced=function(on) if o.reduced()~=on then o.fx() end end,
        preview=function(index)
            assert(not playing and names[index],"preview busy or invalid")
            selected=index
            cycle.Text="›  "..names[index]
            runPreview()
            assert(playing==index,"preview not started")
        end,
    }
    local bound,hook''')
insert(ss,'Script','Diagnostics.server.lua',1)
insert(sp,'LocalScript','Diagnostics.client.lua',2)
r.set('xmlns:xmime','http://www.w3.org/2005/05/xmlmime')
r.set('xmlns:xsi','http://www.w3.org/2001/XMLSchema-instance')
out=base/'Lavaheart-P1-03-QA-R2.rbxlx'
# Keep the repository artifact byte-identical across platforms.
xml=E.tostring(r,encoding='utf-8',xml_declaration=False,short_empty_elements=True)
out.write_bytes(xml.replace(b'\r\n',b'\n'))
print('QA sha256',hashlib.sha256(out.read_bytes()).hexdigest())
