from pathlib import Path
import sys, tempfile, subprocess as sp,xml.etree.ElementTree as E
base=Path(__file__).resolve().parent
old=E.parse(Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'Lavaheart-P1-03.rbxlx')
new=E.parse(base/'Lavaheart-P1-03-QA-R2.rbxlx')
def get(r):
 return {e.attrib['referent']:e for e in r.iter('Item')}
orig,after=get(old),get(new)
assert len(after)==len(orig)+2==len(list(new.iter('Item')))
assert all(r.text in after for r in new.iter('Ref'))
def name(x):return x.findtext('Properties/string[@name="Name"]')
def source(x):return x.findtext('Properties/ProtectedString')
changed=[name(after[k]) for k in orig if E.tostring(orig[k].find('Properties'))!=E.tostring(after[k].find('Properties'))]
assert sorted(changed)==['Lavaheart','Playtest']
assert all(source(orig[k])==source(after[k]) for k in orig if name(orig[k]) in ('Rules','LavaheartServer','CheckRules','AudioIds','Showcase','FrameWindow'))
for k in set(after)-set(orig):
 x=after[k];assert name(x)=='P1Diagnostics03'
 assert source(x)==(base/('Diagnostics.'+('client' if x.attrib['class']=='LocalScript' else 'server')+'.lua')).read_text(encoding='utf8')
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 names=[]
 for k,v in after.items():
  if not source(v):continue
  (d/(k+'.lua')).write_text(source(v),encoding='utf8');names.append(k+'.lua')
 assert len(names)==16
 (d/'Plugin.lua').write_bytes((base/'LavaheartQA.plugin.lua').read_bytes())
 (d/'parse.lua').write_text('for i=1,#arg do assert(loadfile(arg[i])) end')
 sp.run(['texlua','parse.lua',*names,'Plugin.lua'],check=True,cwd=d)
print('PASS QA XML and 16 scripts + plugin parse. 2 added, only Playtest and HUD wrapped. Original server unchanged.')
