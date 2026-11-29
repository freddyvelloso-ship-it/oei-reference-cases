"""Independent decimal oracle and cross-case checks for a finite set of fixed windows."""
import csv
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 55
here = Path(__file__).resolve().parent
d = Decimal
columns = ("events", "volume", "density", "z_density_truncated", "linear", "saturated",
           "instant", "smoothed", "instant_no_density", "smoothed_no_density")
rows = {}
with (here / "cases.csv").open(newline="") as inputs:
    for case in csv.DictReader(inputs):
        seconds = d(case["minutes"]) * 60
        prior = d(case["previous_oei"])
        counts = [d(case[field]) for field in ("alpha_image", "alpha_video", "alpha_preview",
                  "beta_image", "beta_video", "beta_preview")]
        weighted = sum(n * w for n, w in zip(counts, map(d, ("1", "1.5", ".5", "5", "7.5", "2.5"))))
        events = sum(counts)
        density = 60 * events / seconds
        density_z = max(d(-3), min(d(3), 2 * density - 4))
        linear = (seconds - 3600) / 3600 + (events - 120) / 100 + d(".4") * ((1 + weighted) / 241).ln()
        # Alternative algebraic forms of both sigmoid and exponential smoothing.
        odds = (linear - 1).exp()
        saturated = odds / (1 + odds)
        instant = min(d(1), max(d(0), saturated + density_z / 10))
        rows[case["case_id"]] = dict(zip(columns, (events, weighted, density, density_z, linear,
                              saturated, instant, prior + (instant - prior) / 10,
                              saturated, prior + (saturated - prior) / 10)))

base = rows["base_60"]
longer = rows["duration_90"]
assert longer["instant"] < base["instant"] and longer["smoothed"] < base["smoothed"]
assert longer["instant_no_density"] > base["instant"] and longer["smoothed_no_density"] > base["smoothed"]
assert rows["response_only"] == base
assert rows["history_only"]["instant"] == base["instant"]
assert rows["history_only"]["smoothed"] - base["smoothed"] == d(".45")
assert rows["severity_mix"]["instant"] > base["instant"] and rows["media_mix"]["instant"] > base["instant"]
assert (rows["lower_bound"]["instant"], rows["upper_bound"]["instant"]) == (0, 1)
assert (rows["lower_bound"]["z_density_truncated"], rows["upper_bound"]["z_density_truncated"]) == (-3, 3)
with (here / "expected.csv").open("w", encoding="utf-8", newline="") as stream:
    output_names = [c if c != "z_density_truncated" else "density_z_clipped" for c in columns]
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(("case_id", *output_names))
    for case_id, values in rows.items():
        writer.writerow([case_id, *(format(v, ".12f") for v in values.values())])
