from pathlib import Path
import sys,subprocess,tempfile
qa=Path(__file__).resolve().parent
project=Path(sys.argv[1]).resolve()
setup=(project/'tests/session.lua').read_text(encoding='utf8').split('local function act(p,')[0]
assert 'local function person(id)' in setup
with tempfile.TemporaryDirectory() as t:
 runner=Path(t)/'runner.lua'
 runner.write_text(setup+(qa/'harness.lua').read_text(encoding='utf8'),encoding='utf8')
 for case in ['missing','extra','dupe','ok','reversed']:
  p=subprocess.run(['texlua',str(runner),case,str(qa)],capture_output=True,text=True,cwd=project)
  if p.returncode:print((p.stdout+p.stderr)[-1300:]);raise SystemExit(p.returncode)
  print(p.stdout.splitlines()[-1])
