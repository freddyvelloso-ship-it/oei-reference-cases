# Exposure trail for digital forensic examiners

An evidence audit log can record a machine job and a review action within the same minute. Only a subset of those entries may support an estimate of occupational exposure. This offline exercise makes that distinction testable using invented event intervals. It is relevant to CSAM investigator exposure measurement and contains only synthetic counts, categories and timestamps.

## Run the four-window example

Run these commands from the repository root with Python 3.8 or later. All dependencies are in the standard library. Output goes to standard output. Files supplied to the program are opened for reading.

```sh
python3 -m exposure_trail
python3 -m exposure_trail --emit-demo > synthetic-events.csv
python3 -m exposure_trail synthetic-events.csv
python3 -m unittest -v exposure_trail.test_trail
python3 verify.py
```

| Synthetic window | Expected observation |
| --- | --- |
| 0 | 120 review events, 60 minutes, one background record and one exact replay. Instantaneous OEI 0.268941421370. |
| 1 | Same event and media mix, 90 minutes. Instantaneous OEI 0.244207335465. The smoothed score uses the previous window's output. |
| 2 | The log explicitly records an interval of unknown coverage. Contact time and both scores are empty. |
| 3 | Recorded contact resumes. The instantaneous score can be computed using the supplied fixed reference. The smoothed value is empty because the preceding state is unknown. |

The demo starts from an invented previous state of 0.30 and the archived dataset's fixed illustrative reference. Each window is 14 days from an arbitrary origin in 2000. These dates and values have no connection with a field site. An implementation can reproduce the numbers without estimating an individual's baseline. In the field protocol calibration begins on a different schedule.

The four output rows are available as [a CSV for comparison](expected-demo.csv). The [machine-readable software description](codemeta.json) identifies the CLI version separately from the archived dataset DOI.

## Neutral CSV contract

| Field | Meaning |
| --- | --- |
| `window` | Zero-based integer identifying a fixed 14-day window. `--windows` declares the number expected, including empty windows. |
| `id` | Invented alphanumeric record key, local to its window. An exact replay contributes once. A conflicting replay fails the run. |
| `kind` | `display` designates a scripted, observed display interval; `background` a machine operation; `unknown` an interval whose observation status is uncertain. |
| `start_s`, `end_s` | Integer seconds since the start of the window, including the left boundary and excluding the right. Intervals must fit inside one window. |
| `severity`, `media` | For display rows only, one of `alpha` or `beta` and one of `image`, `video` or `preview`. These are synthetic labels; the exercise does not classify content. |

Display intervals are supplied as already qualified contacts. Any overlap between displays makes attribution ambiguous under this exercise's conservative policy. Empty windows, machine-only windows and explicit unknown coverage all leave the score empty. The `events` column counts unique observed display records, including those in an unscored window; coverage must be read alongside it. New adapters should declare their own assumptions about missed observations before using these examples. No production reader, claim of vendor compatibility or preserved chain of custody follows from these tests.

The CLI opens a neutral, synthetic CSV. Please share fixture identifiers and numerical discrepancies only. The schema has no fields for paths, content hashes, case numbers, names, individual reports or media.

## Licensing and citation

The three Python source files in this directory are released under the [MIT License](LICENSE-MIT.txt). This README, the example CSV, the software description and the new written guide use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original reference cases, their checker, and other files of dataset v1.0.0 retain the [original CC BY 4.0 grant](../LICENSE.txt). Product integrations, field logs and the SUPREME research engine are outside these grants. The original authors retain credit for their respective works.

For the equation, cite the [OEI method v4](https://doi.org/10.5281/zenodo.24637332). For study design and calibration, cite the [SUPREME protocol v3](https://doi.org/10.5281/zenodo.24638259). For the reference values, cite the [archived dataset v1.0.0](https://doi.org/10.5281/zenodo.24642616). To identify the adapter exercise itself, use its distinct GitHub release or commit.
