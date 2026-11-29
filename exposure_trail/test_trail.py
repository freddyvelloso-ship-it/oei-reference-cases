"""Regression tests for the synthetic event contract. Run from the repository root."""

import csv
import io
import json
import unittest

from exposure_trail.__main__ import HEADER, demo_text, series
from verify import ROOT, read_rows


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = json.loads((ROOT / "reference.json").read_text())
        cls.expected = read_rows(ROOT / "expected.csv")

    def run_rows(self, *rows, windows=1):
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(HEADER)
        writer.writerows(rows)
        buf.seek(0)
        return list(series(buf, windows, self.ref))

    def test_canonical_outputs_and_continuity(self):
        base, longer, _, _ = series(io.StringIO(demo_text()), 4, self.ref)
        for observed, case in ((base, "base_60"), (longer, "duration_90")):
            self.assertEqual(observed["events"], 120)
            self.assertEqual(observed["background"], 1)
            self.assertEqual(observed["replays"], 1)
            self.assertAlmostEqual(float(observed["instant"]), float(self.expected[case]["instant"]), places=10)
        self.assertEqual((base["contact_minutes"], longer["contact_minutes"]), (60, 90))
        self.assertAlmostEqual(float(base["smoothed"]), float(self.expected["base_60"]["smoothed"]), places=10)
        self.assertAlmostEqual(float(longer["smoothed"]),
                               0.1 * float(longer["instant"]) + 0.9 * float(base["smoothed"]), places=10)

    def test_unknown_breaks_history(self):
        _, _, gap, after = series(io.StringIO(demo_text()), 4, self.ref)
        self.assertEqual((gap["status"], gap["instant"], gap["smoothed"]), ("unobserved_or_unknown", "", ""))
        self.assertEqual((after["status"], after["smoothed"]), ("history_unavailable", ""))
        self.assertTrue(after["instant"])

    def test_replay_is_idempotent_but_conflict_fails(self):
        row = (0, "a", "display", 0, 30, "beta", "image")
        original, = self.run_rows(row)
        replay, = self.run_rows(row, row)
        self.assertEqual((original["instant"], original["contact_minutes"]), (replay["instant"], replay["contact_minutes"]))
        self.assertEqual(replay["replays"], 1)
        with self.assertRaisesRegex(ValueError, "Conflicting replay"):
            self.run_rows(row, (0, "a", "display", 0, 35, "beta", "image"))

    def test_batch_only_and_empty_do_not_mean_zero(self):
        batch, empty = self.run_rows((0, "job", "background", 0, 60, "", ""), windows=2)
        for row in (batch, empty):
            self.assertEqual((row["status"], row["contact_minutes"], row["instant"]),
                             ("no_observed_contact", "", ""))

    def test_overlapping_displays_are_unscored(self):
        row, = self.run_rows((0, "a", "display", 0, 30, "alpha", "image"),
                             (0, "b", "display", 15, 45, "alpha", "video"))
        self.assertEqual((row["status"], row["instant"]), ("ambiguous_overlap", ""))

    def test_input_order(self):
        records = list(csv.reader(io.StringIO(demo_text())))[1:]
        self.assertEqual(self.run_rows(*records, windows=4), self.run_rows(*reversed(records), windows=4))

    def test_unknown_fields_and_malformed_records(self):
        invalid = ((0, "a", "display", 1, 0, "alpha", "video"),
                   (0, "b", "display", 0, 1, "missing", "video"),
                   (0, "c", "background", 0, 1, "", "image"),
                   (1, "d", "unknown", 0, 1, "", ""),
                   (0, "e", "unknown", 0, 1209601, "", ""))
        for row in invalid:
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.run_rows(row)
        with self.assertRaisesRegex(ValueError, "header"):
            list(series(io.StringIO("window,personal_identifier\n"), 1, self.ref))


if __name__ == "__main__":
    unittest.main()
