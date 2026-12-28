"""Run the P1 kit's tests against actual scripts extracted from the R2 place."""
from pathlib import Path
import subprocess,sys,tempfile,xml.etree.ElementTree as ET,shutil
base=Path(__file__).resolve().parent
kit=Path(sys.argv[1])
new=ET.parse(base/'Lavaheart-P1-03-QA-R2.rbxlx')
if len(sys.argv)>2:
 old=ET.parse(sys.argv[2])
 items=lambda tree:{x.attrib['referent']:x for x in tree.iter('Item')}
 a,b=items(old),items(new)
 assert set(a)==set(b)
 changed=[]
 for k in a:
  if ET.tostring(a[k].find('Properties'))!=ET.tostring(b[k].find('Properties')):
   assert b[k].findtext('Properties/string[@name="Name"]')=='P1Diagnostics03'
   changed.append(b[k].attrib['class'])
 assert sorted(changed)==['LocalScript','Script']
 print('PASS only the two QA scripts changed vs previous QA')
with tempfile.TemporaryDirectory() as temp:
 root=Path(temp)
 shutil.copytree(kit/'tests',root/'tests')
 for sub in ['shared','client','server']:(root/'src'/sub).mkdir(parents=True)
 files=[]
 for o in new.iter('Item'):
  key=o.findtext('Properties/string[@name="Name"]')
  code=o.findtext('Properties/ProtectedString')
  if not code or key=='P1Diagnostics03':continue
  path={'LavaheartServer':'server/LavaheartServer.server.lua','Lavaheart':'client/Lavaheart.client.lua',
        'CheckRules':'server/CheckRules.lua','Rules':'server/Rules.lua'}.get(key,'shared/'+key+'.lua')
  dest=root/'src'/path
  dest.write_text(code,encoding='utf8')
  files.append(path)
 assert len(set(files))==14
 # Verify counts from the actual QA Playtest module, independently of the fault simulator.
 prefix=(root/'tests/looks.lua').read_text(encoding='utf8').split('for j=1,11 do')[0]
 (root/'tests/real_cues.lua').write_text(prefix+"""
local qa=env.require('Playtest').qa
local function sample()
    local c=qa.count
    return c.Lift or 0,c.Effort or 0,c.Land or 0
end
local function check(x,y,z)
    local l,e,d=sample()
    assert(l==x and e==y and d==z,'actual Playtest counters')
end
local h=a.Character.Humanoid
check(0,0,0)
qa.preview(5)
for i=1,74 do frame() end
check(1,1,1)
h.StateChanged:fire(nil,'Jumping')
h.StateChanged:fire(nil,'Freefall')
h.StateChanged:fire(nil,'Landed')
h.StateChanged:fire(nil,'Landed')
check(2,2,2)
h.StateChanged:fire(nil,'Freefall')
check(2,2,2)
state.cue='reset'
observe(state)
h.StateChanged:fire(nil,'Landed')
h.StateChanged:fire(nil,'Landed')
check(2,2,3)
assert(audio.Lift==2 and audio.Land==3 and audio.Effort==2)
print('PASS embedded Playtest preview 1/1/1, jump 1/1/1, freefall + reset 0/0/1, repeated Landed ignored')
""",encoding='utf8')
 for case in ['rules.lua','session.lua','session.lua audio','looks.lua','window.lua','real_cues.lua']:
  proc=subprocess.run(['texlua',*('tests/'+case).split()],cwd=root,capture_output=True,text=True,timeout=30)
  if proc.returncode or 'PASS' not in proc.stdout:sys.exit(proc.stderr+proc.stdout)
  for line in proc.stdout.splitlines():
   if line.startswith('PASS'):print(line)
