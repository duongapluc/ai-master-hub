
from pathlib import Path
import csv
import re
import sys

log = Path(sys.argv[1])
output = Path(sys.argv[2])
lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
events = []
measurements = []
for line in lines:
    if "[COOLQA] " not in line:
        continue
    event = line.split("[COOLQA] ", 1)[1]
    if event.startswith("FPS,"):
        samples = event.split(",")
        if len(samples) != 9:
            raise ValueError(f"Unexpected FPS sample {event!r}")
        measurements.append(samples[1:])
    elif event.startswith(("PASS ", "FAIL ", "CONNECTED ", "RULES ", "ART,", "METRICS ", "COMPLETE ")):
        events.append(event)

output.mkdir(exist_ok=True)
(output/"evidence.log").write_text("\n".join(events)+"\n", encoding="utf-8")
if measurements:
    with (output/"metrics.csv").open("w", encoding="utf-8", newline="") as result:
        writer=csv.writer(result)
        writer.writerow(["scene", "role", "samples", "seconds", "fps", "p95_frame_ms", "viewport_width", "viewport_height"])
        writer.writerows(measurements)
assert any(event.startswith("CONNECTED exactly=2") for event in events)
if any(event.startswith("COMPLETE ") for event in events):
    assert len(measurements) == len({(row[0], row[1]) for row in measurements})
    assert not any(event.startswith("FAIL ") for event in events)
    print(f"LIVE QA COMPLETE, {len(measurements)} FPS rows")
else:
    print("LIVE QA NOT COMPLETE", events[-1] if events else "no events")
