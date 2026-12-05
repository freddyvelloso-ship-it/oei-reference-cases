# Measuring occupational exposure in digital forensics

How can time, event count and material severity be combined when a digital forensic examiner reviews disturbing material? The Occupational Exposure Index (OEI) specifies the calculation. This repository provides eight fully synthetic test cases, the expected numerical outputs, and a Python checker for independent implementations.

Read the [worked guide to measuring occupational exposure in digital forensics](https://freddyvelloso-ship-it.github.io/oei-reference-cases/) for the current method paper, field protocol and a numerical comparison.

For a lab journal club or methods class, [move the density coefficient in the live exercise](https://freddyvelloso-ship-it.github.io/oei-reference-cases/workshop/) and compare the proposed [tests of validity across workflows](../docs/testing-the-exposure-measure.md). For a 15-minute class, open the [instructor guides and answer keys in English and Brazilian Portuguese](https://freddyvelloso-ship-it.github.io/oei-reference-cases/workshop/teaching/).

**Start with the two-window test.** Hold 120 events and their severity and media mix constant, then increase review time from 60 to 90 minutes. The provisional density term reverses the direction of the instantaneous score. The [worked example and version guide](../docs/measuring-exposure.md) gives the inputs and the weight at which the direction changes.

```sh
python3 verify.py
```

To compare another implementation, run `python3 verify.py your-results.csv`. Each discrepancy identifies a case, quantity and expected value. Include those values when opening a reproducibility issue. To try the comparison offline in a browser, open `compare.html` from the dataset.

**From an evidence trail to an exposure trail.** An audit entry for a background job or an access grant can resemble a review event. A four-window [synthetic adapter exercise](../exposure_trail/README.md) shows which observations support contact-time estimates, when a window must remain unscored, and how a gap affects the next smoothed value. Run `python3 -m exposure_trail` from the repository root. See the [questions for platform maintainers](../docs/exposure-trail.md) for the event semantics a lab would have to verify.

The original eight-case dataset is archived as v1.0.0. Its fixed reference and expected values are reproduced independently of the event exercise.

The [research team's November 2026 update](../docs/research-update-2026-11-29.md) records the start of technical operation and identifies the field questions, review registration and conference work.

Read or contribute a synthetic counterexample in the [shared-review event discussion](https://github.com/freddyvelloso-ship-it/oei-reference-cases/issues/1). The open question is whether an assignment can be distinguished from an actual display using an authorised export.

**Citable sources**

- [Mathematical definition · Formalizing the Occupational Exposure Index, v4](https://doi.org/10.5281/zenodo.24637332)
- [Study design · The SUPREME V4 Protocol, v3](https://doi.org/10.5281/zenodo.24638259)
- [Reference cases, software, file hashes and license · Zenodo release 1.0.0](https://doi.org/10.5281/zenodo.24642616)
