"""Read one normalized Lavaheart QA R2 run. No Studio, network or Git access.

Pass a UTF-8 text file with one copy of the server report plus the optional
n/dt lines from each client in their original order. Keep [P1QA] if present.
Remove Studio decorations and prefixes first. Never merge different runs.
The exit status describes extraction only, never gameplay or visual quality.
"""
import argparse
import csv
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import median

MARKER = re.compile(r"Lavaheart P1 / 03 QA R2\s+\|\s+two Studio clients connected")
COMPLETE = "COMPLETE | scripted checks only"
INCOMPLETE = "INCOMPLETE | see the last checkpoint"
NUMBER = r"\d+\.\d"
TRIPLE = rf"{NUMBER}/{NUMBER}/\d+"
DETAIL = re.compile(rf"n=(\d+) dt=(\d+\.\d{{3}}) ({TRIPLE})")
SUMMARY = re.compile(rf"(\d+x\d+) +({TRIPLE}) +({TRIPLE}) +({TRIPLE})( resized)?( focus changed)?")
GROUPS = [(c, m) for m in ("MODEL", "AVATAR") for c in ("C1", "C2")]
FIELDS = "client mode window resolution n dt_s fps p95_ms frames_gt_50ms flags source".split()


def parse(text):
    raw = defaultdict(list)
    summaries = {}
    starts = 0
    endings = []
    stopped = False
    for pos, line in enumerate(text.splitlines(), 1):
        line = re.sub(r"^\[P1QA\]\s*", "", line.strip())
        if MARKER.fullmatch(line):
            starts += 1
        if line in (COMPLETE, INCOMPLETE):
            endings.append(line)
        if line.startswith("STOP |"):
            stopped = True
        match = re.fullmatch(r"(C\d+) +(MODEL|AVATAR) +(.+)", line)
        if not match:
            continue
        client, mode, value = match.groups()
        key = (client, mode)
        if key not in GROUPS:
            raise ValueError(f"line {pos}: unexpected client")
        detail = DETAIL.fullmatch(value)
        summary = SUMMARY.fullmatch(value)
        if detail:
            n, dt, triple = detail.groups()
            frames, seconds = int(n), float(dt)
            fps, _, slow = triple.split("/")
            # Lua prints elapsed time with 3 decimals and FPS with 1 decimal.
            if (frames < 1 or seconds < 5 or not math.isfinite(seconds)
                    or int(slow) > frames
                    or abs(frames / seconds - float(fps)) > .05001 + frames * .0005 / (seconds * (seconds - .0005))):
                raise ValueError(f"line {pos}: inconsistent n/dt or frame count")
            raw[key].append((n, dt, triple))
            if len(raw[key]) > 3:
                raise ValueError(f"line {pos}: extra detail for {key}")
        elif summary:
            if key in summaries:
                raise ValueError(f"line {pos}: duplicate summary for {key}")
            summaries[key] = summary.groups()
        else:
            raise ValueError(f"line {pos}: malformed measurement")
    if starts != 1 or len(endings) > 1 or (stopped and COMPLETE in endings):
        raise ValueError("expected a single R2 report, check for missing or mirrored logs")
    status = "INCOMPLETE" if stopped or INCOMPLETE in endings else ("COMPLETE" if COMPLETE in endings else "UNKNOWN")
    rows, notes = [], []
    for key in GROUPS:
        detail = raw[key]
        summary = summaries.get(key)
        resolution, flags = "", "no_summary"
        if summary:
            resolution, *values = summary[:4]
            flags = " ".join(x.strip() for x in summary[4:] if x)
            if len(detail) == 3 and [x[2] for x in detail] != values:
                raise ValueError(f"{key}: client and server disagree")
            if len(detail) < 3:
                # Do not align partial data by value. Equal triplets can be genuine.
                if detail:
                    notes.append(f"{key}: partial n/dt, using server triplets only")
                detail = [("", "", triple) for triple in values]
        if not detail:
            notes.append(f"{key}: missing")
            continue
        for i, (n, dt, triple) in enumerate(detail, 1):
            index = i if len(detail) == 3 else ""
            rows.append([*key, index, resolution, n, dt, *triple.split("/"), flags,
                         "both" if n and summary else ("client" if n else "server")])
        if len(detail) != 3:
            notes.append(f"{key}: {len(detail)}/3, no aggregate")
            continue
        values = [x[2].split("/") for x in detail]
        if detail[0][0]:
            rate = sum(int(x[0]) for x in detail) / sum(float(x[1]) for x in detail)
            label = "approx_weighted_fps"
        else:
            rate = median(float(x[0]) for x in values)
            label = "median_window_fps"
        worst = max(float(x[1]) for x in values)
        slow = sum(int(x[2]) for x in values)
        notes.append(f"{' '.join(key)} {label}={rate:.2f} max_window_p95_ms={worst:.1f} frames_gt_50ms={slow} {flags}".strip())
    return status, rows, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        status, rows, notes = parse(args.input.read_text(encoding="utf-8-sig"))
        with args.output.open("x", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(FIELDS)
            writer.writerows(rows)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"R2 marker={status}, measurements={len(rows)}/12", *notes, sep="\n")
    return 0 if len(rows) == 12 else 1


if __name__ == "__main__":
    raise SystemExit(main())
