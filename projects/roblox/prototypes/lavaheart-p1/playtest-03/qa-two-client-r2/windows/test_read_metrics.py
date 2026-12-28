"""Synthetic log fixtures only. Never use these numbers as Studio evidence."""
import unittest
from read_metrics import COMPLETE, INCOMPLETE, GROUPS, parse


def example(raw=True, end=COMPLETE):
    lines = ["[P1QA] Lavaheart P1 / 03 QA R2  |  two Studio clients connected"]
    for client, mode in GROUPS:
        key = f"[P1QA] {client} {mode}"
        if raw:
            lines.extend([key + " n=300 dt=5.000 60.0/17.0/0"] * 2)
            lines.append(key + " n=120 dt=6.000 20.0/73.0/8")
        lines.append(key + "  900x600 60.0/17.0/0  60.0/17.0/0  20.0/73.0/8 resized focus changed")
    return "\n".join(lines + [end])


class ReadMetrics(unittest.TestCase):
    def test_same_windows_count_twice_but_summary_once(self):
        status, rows, notes = parse(example())
        self.assertEqual((status, len(rows)), ("COMPLETE", 12))
        self.assertEqual(rows[1][2:6], [2, "900x600", "300", "5.000"])
        self.assertIn("approx_weighted_fps=45.00 max_window_p95_ms=73.0 frames_gt_50ms=8 resized focus changed", notes[0])

    def test_summary_only_and_incomplete(self):
        status, rows, notes = parse(example(False, "STOP | example\n" + INCOMPLETE))
        self.assertEqual((status, len(rows)), ("INCOMPLETE", 12))
        self.assertIn("median_window_fps=60.00", notes[0])
        self.assertEqual(rows[0][4:6], ["", ""])

    def test_aborted(self):
        status, rows, notes = parse("\n".join(example().splitlines()[:3]))
        self.assertEqual((status, len(rows), rows[0][2]), ("UNKNOWN", 2, ""))
        self.assertIn("no aggregate", notes[0])

    def test_partial(self):
        _, rows, notes = parse(example().replace("[P1QA] C1 MODEL n=300 dt=5.000 60.0/17.0/0\n", "", 1))
        self.assertIn("partial", notes[0])
        self.assertEqual(rows[2][-1], "server")

    def test_invalid(self):
        for text in (example() + "\n" + example(), example().replace("R2", "R1"),
                     example().replace("C2", "C3"), example().replace("dt=5.000", "dt=0.000"),
                     example().replace("73.0", "99.0", 1), example() + "\nSTOP | contradiction",
                     example() + "\n" + example().splitlines()[1], example().replace("n=120", "n=oops")):
            with self.subTest(text=text[:45]), self.assertRaises(ValueError):
                parse(text)


if __name__ == "__main__":
    unittest.main()
