# How can a digital forensics lab measure occupational exposure to disturbing material?

The Occupational Exposure Index (OEI) describes contact with reviewed material within a 14-day window. Its inputs include time in contact with material, the number of valid review events, severity- and media-weighted volume, and the rate of events per unit of contact time. The method standardizes these inputs against an individual reference and retains recent exposure history.

| If you need to… | Use this source |
| --- | --- |
| Implement and cite the current equations | [Veloso, Machado, Cury and Melchiades, *Formalizing the Occupational Exposure Index*, v4, §§2.1–2.7](https://doi.org/10.5281/zenodo.24637332) |
| Understand the study design and the distinction between environmental exposure, operational telemetry and self-report | [Veloso and Melchiades, *The SUPREME V4 Protocol*, v3, §3.3](https://doi.org/10.5281/zenodo.24638259) |
| Check a numerical result on invented data | [Veloso, *Synthetic Reference Cases*, 1.0.0](https://doi.org/10.5281/zenodo.24642616) |
| Refer to the simulation in the May 2026 preprint | [Veloso and Melchiades, *Measuring What the Environment Imposes*, v1](https://doi.org/10.21203/rs.3.rs-9774403/v1) |

## A duration test with a counterintuitive result

Compare the CSV rows `base_60` and `duration_90`. Each contains 90 alpha-class image events and 30 beta-class image events. The event count is 120, weighted volume is 240, and previous OEI is 0.30. Only minutes of contact change. All numbers below refer to the instantaneous score before temporal smoothing.

| Weight on standardized event density | 60 minutes | 90 minutes |
| --- | ---: | ---: |
| 0.00 | 0.268941 | 0.377541 |
| 0.08 | 0.268941 | 0.270874 |
| 0.10 | 0.268941 | 0.244207 |

Increasing duration changes two inputs in opposite directions. The logistic component rises while events per minute fall from 2 to 1.333333. The difference in truncated standardized density is −4/3 here. Before clipping, the difference between the two instantaneous scores equals 0.108599247428 − (4/3)δ. The ordering reverses at δ ≈ 0.08144944 for this pair and this reference. That value concerns the equation under the stated conditions. The example supplies no field estimate of examiner distress or of the best weight.

Run `python3 verify.py` from the release root. Compare independent output with `python3 verify.py your-results.csv`. For an exchange about a difference, give the case ID, release, output column, observed and expected values. Counts and model settings are sufficient.
