"""Offline audit for the 20869b5 QA package. No Studio connection or place writes.
Use Python 3, texlua, path to qa-two-client and unpacked Lavaheart-P1 folder.
"""
from pathlib import Path
import sys, subprocess,tempfile,hashlib,struct,json,xml.etree.ElementTree as ET
import wave,array,math,re,collections
qa=Path(sys.argv[1]).resolve()
project=Path(sys.argv[2]).resolve()
place=(qa/'Lavaheart-P1-03-QA.rbxlx').read_bytes()
digest=hashlib.sha256(place).hexdigest()
assert digest=='55645e4b3f078a679c222dd97587e320d7575cd0a14b05b88c75c4f015338fa8'
print('QA SHA256',digest)
root=ET.fromstring(place)
items=list(root.iter('Item'))
classes=collections.Counter(x.attrib['class'] for x in items)
print('Place instances:',{key:classes[key] for key in ['MeshPart','Motor6D','Bone','Humanoid','Script','LocalScript','ModuleScript']})
sources={x.findtext('Properties/string[@name="Name"]'):x.findtext('Properties/ProtectedString') for x in items if x.find('Properties/ProtectedString') is not None}
for n in ['Rules','FrameWindow','CheckRules','LavaheartServer','AudioIds']:
 path={'LavaheartServer':'server/LavaheartServer.server.lua','Rules':'server/Rules.lua','CheckRules':'server/CheckRules.lua'}.get(n,'shared/'+n+'.lua')
 assert (project/'src'/path).read_text(encoding='utf8')==sources[n]
ids=dict(re.findall(r'\b(\w+)\s*=\s*(\d+)',sources['AudioIds']))
assert len(ids)==16 and set(ids.values())=={'0'}
print('AudioIds:',len(ids),'zero, no custom asset playback')
peaks=[]
for key in sorted(ids):
 with wave.open(str(project/'Audio'/(key+'.wav')),'rb') as f:
  assert f.getnchannels()==2 and f.getsampwidth()==2 and f.getframerate()==48000
  data=array.array('h',f.readframes(f.getnframes()))
  if sys.byteorder=='big':data.byteswap()
  for side in (0,1):
   amp=max(map(abs,data[side::2]))/32768
   assert 0<amp<32767/32768
   peaks.append(amp)
  if key=='Lava':print('Lava loop seconds', f.getnframes()/48000)
print('WAVs checked:',len(peaks)//2,'stereo, 48 kHz PCM16, max peak dBFS',round(20*math.log10(max(peaks)),3))
for k in ['Phase','Anchor']:
 data=(project/'Motion'/(k+'-Jump.glb')).read_bytes()
 assert data[:4]==b'glTF'
 g=json.loads(data[20:20+struct.unpack_from('<I',data,12)[0]])
 bones=[g['nodes'][i]['name'] for i in g['skins'][0]['joints']]
 times={g['accessors'][s['input']]['count'] for s in g['animations'][0]['samplers']}
 print('GLB',k,'joints',len(bones),'animations',len(g['animations']),'time samples',sorted(times))
# Keep diagnostics and game unmodified. Vary only the fake inputs in ephemeral copies.
pre=(project/'tests/session.lua').read_text(encoding='utf8').split('local function act(p,')[0]
mock=(qa/'harness.lua').read_text(encoding='utf8').split('local key=({reversed=')[0]
cases=[
 ('baseline','--','--','COMPLETE'),
 ('C2_serial_drift','state=function()return snapshots[p] end','state=function() local s=snapshots[p];if index~=2 or not s then return s end;return setmetatable({serial=s.serial+1},{__index=s}) end','clients disagree'),
 ('C2_early_route','state=function()return snapshots[p] end','state=function() local s=snapshots[p];if index~=2 or not s then return s end;return setmetatable({path=1},{__index=s}) end','early clue'),
 ('C2_frozen_head','head.CFrame={}', 'if index~=2 then head.CFrame={} end','no motion 1'),
 ('C2_missing_preview_land','if i==5 then cue("Land") end','if i==5 and index~=2 then cue("Land") end','cue count Lift'),
 ('fall_no_land','if to.Z==-6 then root.Position','if to.Z==-6 then root.Position','C1 fall Lift=0 Land=0'),
 ('fall_double_land','if to.Z==-6 then root.Position','if to.Z==-6 then cue("Land");cue("Land");root.Position','C1 fall Lift=0 Land=2'),
 ('fall_with_lift','if to.Z==-6 then root.Position','if to.Z==-6 then cue("Lift");cue("Land");root.Position','C1 fall Lift=1 Land=1'),
 ('C2_missing_preview_effort','if i==5 then cue("Land") end','if i==5 then cue("Land"); if index==1 then cue("Effort") end end','COMPLETE'),
]
with tempfile.TemporaryDirectory() as tmp:
 for key,old,new,expected in cases:
  harness=mock
  if key!='baseline':
   assert mock.count(old)==1,(key,mock.count(old))
   harness=mock.replace(old,new)
  runner=Path(tmp)/'run.lua'
  runner.write_text(pre+harness+'\nprint("AUDIT_BEGIN")\nprint(report)\n',encoding='utf8')
  out=subprocess.run(['texlua',str(runner),'ok',str(qa)],cwd=project,capture_output=True,text=True,timeout=20,check=True)
  result=out.stdout.split('AUDIT_BEGIN\n')[1]
  verdict='COMPLETE' if '\nCOMPLETE |' in result else 'STOP'
  assert expected in result and (verdict=='COMPLETE')==(expected.startswith('C1 fall') or expected=='COMPLETE'),(key,result)
  print((key+' '+verdict+' '+(expected if expected!=verdict else '')).strip())
