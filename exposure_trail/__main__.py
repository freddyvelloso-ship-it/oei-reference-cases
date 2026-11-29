"""Reconstruct a vendor-neutral exposure trail using invented events only."""

import argparse
import csv
import io
import json
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from verify import ROOT, score


HEADER = ("window", "id", "kind", "start_s", "end_s", "severity", "media")
KINDS = {"display", "background", "unknown"}
GROUPS = ("alpha", "beta")
MEDIA = ("image", "video", "preview")
SPAN = 14 * 24 * 60 * 60
ORIGIN = date(2000, 1, 1)
COLUMNS = ("window", "synthetic_start", "contact_minutes", "events", "background",
           "replays", "status", "instant", "smoothed")


def demo():
    """Two comparable windows, a replay, a machine event and an unobserved window."""
    for window, seconds in ((0, 30), (1, 45)):
        for i in range(120):
            yield (window, f"e{i}", "display", i * seconds, (i + 1) * seconds,
                   "alpha" if i < 90 else "beta", "image")
        yield (window, "e0", "display", 0, seconds, "alpha", "image")
        yield (window, "machine", "background", 0, 3600, "", "")
    yield (2, "gap", "unknown", 0, 20, "", "")
    yield (3, "e0", "display", 0, 30, "alpha", "image")


def demo_text():
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(demo())
    return stream.getvalue()


def parse(stream, windows):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != list(HEADER):
        raise ValueError("Unexpected CSV header. Use the synthetic schema in README.md.")
    buckets = [dict() for _ in range(windows)]
    replays = [0] * windows
    for row in reader:
        if len(row) != len(HEADER):
            raise ValueError(f"Invalid column count on line {reader.line_num}")
        window, key, kind, start, end, group, medium = row
        window, start, end = int(window), int(start), int(end)
        if not 0 <= window < windows or not 0 <= start < end <= SPAN:
            raise ValueError(f"Invalid window or interval on line {reader.line_num}")
        if not key.isascii() or not key.isalnum() or len(key) > 20 or kind not in KINDS:
            raise ValueError(f"Invalid fixture ID or event kind on line {reader.line_num}")
        if kind == "display" and (group not in GROUPS or medium not in MEDIA):
            raise ValueError(f"Undefined severity or media on line {reader.line_num}")
        if kind != "display" and (group or medium):
            raise ValueError(f"Unexpected classification on line {reader.line_num}")
        item = (kind, start, end, group, medium)
        if key in buckets[window]:
            if buckets[window][key] != item:
                raise ValueError(f"Conflicting replay on line {reader.line_num}")
            replays[window] += 1
        else:
            buckets[window][key] = item
    return buckets, replays


def series(stream, windows, reference):
    if not 1 <= windows <= 260:
        raise ValueError("Choose 1 to 260 consecutive synthetic windows.")
    buckets, replays = parse(stream, windows)
    prior = 0.30
    for w, records in enumerate(buckets):
        classes = Counter(record[0] for record in records.values())
        displayed = sorted((a, b, g, m) for k, a, b, g, m in records.values() if k == "display")
        status = "ok"
        if classes["unknown"]:
            status = "unobserved_or_unknown"
        elif not displayed:
            status = "no_observed_contact"
        elif any(current[0] < previous[1] for previous, current in zip(displayed, displayed[1:])):
            status = "ambiguous_overlap"
        minutes = instant = smoothed = ""
        if status == "ok":
            minutes = sum(end - start for start, end, _, _ in displayed) / 60.0
            counts = Counter(f"{g}_{m}" for _, _, g, m in displayed)
            inputs = {f"{g}_{m}": counts[f"{g}_{m}"] for g in GROUPS for m in MEDIA}
            result = score(dict(inputs, minutes=minutes, previous_oei=prior if prior is not None else 0), reference)
            instant = f"{result['instant']:.12f}"
            if prior is None:
                status = "history_unavailable"
            else:
                prior = result["smoothed"]
                smoothed = f"{prior:.12f}"
        else:
            prior = None
        yield dict(zip(COLUMNS, (w, (ORIGIN + timedelta(days=14*w)).isoformat(), minutes,
                                 classes["display"], classes["background"], replays[w],
                                 status, instant, smoothed)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="invented CSV in the documented schema")
    parser.add_argument("--windows", type=int, default=4, help="number of consecutive 14-day windows")
    parser.add_argument("--emit-demo", action="store_true", help="write the synthetic input CSV")
    args = parser.parse_args()
    if args.emit_demo:
        if args.file:
            parser.error("--emit-demo cannot be combined with an input file")
        sys.stdout.write(demo_text())
        return 0
    try:
        reference = json.loads((ROOT / "reference.json").read_text(encoding="utf-8"))
        with (args.file.open(encoding="utf-8-sig", newline="") if args.file else io.StringIO(demo_text())) as stream:
            rows = list(series(stream, args.windows, reference))
        writer = csv.DictWriter(sys.stdout, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        print(f"Invalid fixture: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
