"""Compare the P1 diagnostic scripts extracted from a place. All movement, audio and time are simulated.
Usage: python test_flow.py PATH_TO_P1 [PATH_TO_RBXLX] [--four]
"""
from pathlib import Path
import argparse,sys,subprocess,tempfile,xml.etree.ElementTree as ET
qa=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("project",type=Path)
ap.add_argument("place",type=Path,nargs="?",default=qa/"Lavaheart-P1-03-QA-R2.rbxlx")
ap.add_argument("--four",action="store_true")
args=ap.parse_args()
project=args.project.resolve()
place=ET.parse(args.place)
setup=(project/'tests/session.lua').read_text(encoding='utf8').split('local function act(p,')[0]
assert 'local function person(id)' in setup
cases={}
def bad(case,stage,client,cue,expected,actual):
    cases[case]=[stage+" C"+str(client),f"{cue} expected={expected} actual={actual}"]
bad("fall_missing","fall",1,"Land",1,0)
bad("fall_duplicate","fall",1,"Land",1,2)
bad("fall_lift","fall",1,"Lift",0,1)
bad("preview_missing_Effort_2","preview",2,"Effort",1,0)
if not args.four:
    bad("fall_late_duplicate","fall",1,"Land",1,2)
    bad("fall_effort","fall",1,"Effort",0,1)
    for i in [1,2]:
        for k in ["Lift","Effort","Land"]:
            bad(f"preview_missing_{k}_{i}","preview",i,k,1,0)
            bad(f"preview_duplicate_{k}_{i}","preview",i,k,1,2)
            bad(f"jump_missing_{k}_{i}","jump",i,k,1,0)
        bad(f"jump_duplicate_Land_{i}","jump",i,"Land",1,2)
    cases["fall_no_ground"]=["fall C1","return to ground not observed"]
    cases["missing_report"]=["jump C2","invalid cue report"]
    cases["fall_combined"]=["fall C1","Lift expected=0 actual=1","Land expected=1 actual=2"]
    cases.update(missing=["start Server & Clients"],extra=["more than two clients"],
        drift_2=["clients disagree"],early_2=["early clue"],frozen_2=["no motion 1"],
        model_delay_2=[],model_missing_2=["start C2", "Phase=ready Anchor=missing"],
        bad_lane_out_of_range=["badLane", "QA 05 expected wrong-lane received out-of-range"],
        bad_lane_other=["badLane", "QA 05 expected wrong-lane received unexpected-message"],
        bad_lane_silent=["badLane", "QA 05 no rejection"],ok=[],reversed=[])
failures=0
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    for x in place.iter("Item"):
        if x.findtext('Properties/string[@name="Name"]')!="P1Diagnostics03": continue
        side={"LocalScript":"client","Script":"server"}[x.attrib['class']]
        (d/f'Diagnostics.{side}.lua').write_text(x.findtext('Properties/ProtectedString'),encoding='utf8')
    runner=d/'runner.lua'
    runner.write_text(setup+(qa/'harness.lua').read_text(encoding='utf8'),encoding='utf8')
    for case,parts in cases.items():
        out=subprocess.run(['texlua',str(runner),case,str(d)],cwd=project,capture_output=True,text=True,timeout=20)
        if out.returncode or 'BEGIN_MOCK_REPORT\n' not in out.stdout:raise RuntimeError(out.stdout+out.stderr)
        report=out.stdout.split('BEGIN_MOCK_REPORT\n')[1]
        verdict='COMPLETE' if '\nCOMPLETE |' in report else 'STOP'
        if parts:
            success=verdict=='STOP' and 'INCOMPLETE |' in report and 'STOP |' in report and all(x in report for x in parts)
        else:
            tokens=["C1 MODEL","C2 MODEL","C1 AVATAR","C2 AVATAR","QA 05 | out-of-range", "QA 05 | wrong-lane",
                "reset, roles retained","two votes required","Lift=0 Effort=0 Land=1",
                "C1 Anchor" if case=="reversed" else "C1 Phase"]
            success=verdict=='COMPLETE' and 'STOP |' not in report and all(x in report for x in tokens)
        stop=next((x for x in report.splitlines() if x.startswith('STOP | ')),verdict)
        print(('PASS' if success else 'FAIL'),case,stop.replace(str(d)+'/',''))
        failures+=int(not success)
print(f'{len(cases)-failures}/{len(cases)} expectations met (synthetic only, no Studio)')
sys.exit(bool(failures))
