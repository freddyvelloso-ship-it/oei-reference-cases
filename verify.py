"""Check a single fortnightly OEI update against eight independent numeric fixtures."""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOLERANCE = 1e-9
OUTPUTS = ("events", "volume", "density", "density_z_clipped", "linear", "saturated",
           "instant", "smoothed", "instant_no_density", "smoothed_no_density")
SCORES = ("instant", "smoothed", "instant_no_density", "smoothed_no_density")


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or "case_id" not in reader.fieldnames:
            raise ValueError(f"{path.name} requires a case_id column")
        if len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError(f"{path.name} contains duplicate column names")
        rows = {}
        for row in reader:
            case_id = row["case_id"]
            if not case_id or case_id in rows:
                raise ValueError(f"{path.name} contains a missing or duplicate case_id")
            rows[case_id] = row
        return rows


def score(row, ref):
    minutes = float(row["minutes"])
    prior = float(row["previous_oei"])
    events, volume = 0, 0.0
    for group, severity in (("alpha", 1), ("beta", 5)):
        for kind, media_weight in (("image", 1), ("video", 1.5), ("preview", 0.5)):
            count = int(row[f"{group}_{kind}"])
            if count < 0:
                raise ValueError("Counts must be nonnegative")
            events += count
            volume += count * severity * media_weight
    if not math.isfinite(minutes) or minutes <= 0 or not 0 <= prior <= 1:
        raise ValueError("Expected positive finite minutes and prior within [0, 1]")
    density = events / minutes

    def standardize(value, field):
        return (value - ref[f"mean_{field}"]) / ref[f"sd_{field}"]

    z_density = max(-3, min(3, standardize(density, "events_per_minute")))
    linear = (0.5 * standardize(minutes, "minutes") + 0.3 * standardize(events, "events")
              + 0.2 * standardize(math.log1p(volume), "log_volume"))
    saturated = 1 / (1 + math.exp(1 - linear))
    instant = max(0.0, min(1.0, saturated + 0.1 * z_density))
    return dict(zip(OUTPUTS, (events, volume, density, z_density, linear, saturated,
                              instant, 0.1 * instant + 0.9 * prior, saturated,
                              0.1 * saturated + 0.9 * prior)))


def compare(expected, observed, columns):
    if set(expected) != set(observed):
        raise ValueError(f"Different case IDs. Missing {sorted(expected.keys() - observed.keys())}, "
                         f"unexpected {sorted(observed.keys() - expected.keys())}")
    differences = []
    for case_id, target in expected.items():
        for column in columns:
            value = float(observed[case_id][column])
            if not math.isclose(value, float(target[column]), abs_tol=TOLERANCE, rel_tol=0):
                differences.append(f"{case_id}/{column}: observed {value}, expected {target[column]}")
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", type=Path, help="optional independent implementation output CSV")
    parser.add_argument("--emit", action="store_true", help="write the reference implementation output to stdout")
    args = parser.parse_args()
    if args.emit and args.candidate:
        parser.error("Choose either --emit or a candidate file")
    try:
        ref = json.loads((ROOT / "reference.json").read_text(encoding="utf-8"))
        inputs = read_rows(ROOT / "cases.csv")
        expected = read_rows(ROOT / "expected.csv")
        actual = {key: score(row, ref) for key, row in inputs.items()}
        differences = compare(expected, actual, OUTPUTS)
        if args.candidate:
            candidate = read_rows(args.candidate)
            differences.extend(compare(expected, candidate, SCORES))
        if differences:
            print("\n".join(differences), file=sys.stderr)
            return 1
        if args.emit:
            writer = csv.DictWriter(sys.stdout, fieldnames=("case_id", *OUTPUTS), lineterminator="\n")
            writer.writeheader()
            for key, row in actual.items():
                writer.writerow({"case_id": key, **{k: f"{v:.12f}" for k, v in row.items()}})
        else:
            print(f"PASS: {len(actual)} synthetic cases, {len(OUTPUTS)} reference values per case.")
            if args.candidate:
                print(f"PASS: all {len(SCORES)} candidate scores per case within {TOLERANCE:g} absolute error.")
    except (OSError, KeyError, TypeError, ValueError, ArithmeticError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
