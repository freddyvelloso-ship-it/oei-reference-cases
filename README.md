# Occupational Exposure Index | Synthetic reference cases

Frederico Santos Veloso · Release 1.0.0 · CC BY 4.0 · https://doi.org/10.5281/zenodo.24642616

Eight cases for independent implementations of the Occupational Exposure Index (OEI) in digital forensics. Each row is a separate 14-day window with an explicitly supplied previous index and fixed illustrative reference. All inputs are invented aggregate counts.

**Can more exposure time lower the score?** For the same 120 events and weighted volume of 240, moving from 60 to 90 minutes reduces temporal density from 2 to 1.333333 events/minute. The instantaneous index falls from 0.268941 to 0.244207 under the published provisional coefficients. Removing the density term changes the direction, from 0.268941 to 0.377541. The method paper already describes this property. These new inputs let readers reproduce the mechanism independently.

## Reproduce or challenge

Open `compare.html` in a browser for the paired result and an offline comparison against your implementation. With Python 3.8 or later, run:

```shell
python3 verify.py
python3 verify.py --emit > local-results.csv
python3 verify.py local-results.csv
```

To check a different implementation, replace the last filename with its CSV. Include all eight unique case IDs and the columns **case_id, instant, smoothed, instant_no_density, smoothed_no_density**. All four scores must agree within an absolute tolerance of 1e-9. Export at least 10 decimal places. The command returns 0 for a match and 1 for a discrepancy. A discrepancy can be reported with case ID, version, quantity, observed value, expected value and tolerance. The HTML comparison exports this information as plain text for a review or an issue.

## Files and conventions

| File | Contents |
| --- | --- |
| cases.csv | Minutes of contact per window, six event counts, previous OEI, two auxiliary controls. |
| reference.json | Fixed synthetic means and positive standard deviations. Log-volume uses the natural logarithm. |
| expected.csv | Ten expected values per case, computed with 55-digit decimal arithmetic and rounded to twelve places. |
| verify.py | Separate Python implementation and comparison tool using double precision. |
| generate_expected.py | Independent decimal calculation used to regenerate the expected values and check the cross-case relationships. Requires Python 3.11 or later. |
| compare.html | Offline, bilingual case explorer with fixed expected values and exportable comparison results. |
| references.bib | Both preprints, with their original author lists and version-specific DOIs. |
| metadata.json | Machine-readable dataset description and links to both source editions. |
| CITATION.cff | Dataset DOI, version, creator and ORCID in Citation File Format. |
| LICENSE.txt | CC BY 4.0 and attribution for the original files in this release. |

`alpha_*` and `beta_*` are event counts in the two severity classes. The three media categories are image, video and preview. `interruptions` and `illustrative_self_report` are synthetic controls outside the environmental score. The illustrative response unit is an arbitrary ordinal code from 1 to 4. All rows are alternatives to the base case, so changing their order has no effect.

The reference assumes valid, aggregated sessions and an available historical state. It supplies chosen numeric moments for a calculation, without estimating baseline eligibility, session boundaries or model validity. Its values are independent of the original simulator and archived simulation files.

## Quantities

1. Count the six categories to obtain E. Sum their counts with severity weights (1, 5) and media weights (1, 1.5, 0.5) to obtain V. Density equals E/minutes.
2. Standardize duration, E, ln(1+V) and density with the corresponding reference mean and SD. Apply the range [−3, 3] only to standardized density.
3. Combine the first three standardized inputs with weights 0.5, 0.3 and 0.2 respectively. Apply the logistic function to the combination minus 1. This gives `saturated`.
4. Add 0.10 times truncated standardized density and bound to [0, 1] for `instant`. Update `smoothed` as 0.1 × instant + 0.9 × previous_oei. The ablation sets the density coefficient to zero and holds the previous state fixed.

| Paired with base_60 | Property being checked |
| --- | --- |
| duration_90 | The density adjustment reverses the direction of the duration contrast. |
| severity_mix, media_mix | Composition changes V at the same duration and event count. |
| response_only | Altering auxiliary response variables leaves all expected outputs unchanged. |
| history_only | The previous state changes the smoothed score while leaving the instantaneous score intact. |
| upper_bound, lower_bound | Both density truncation and the final [0, 1] limit become active. |

## Cite what you used

For the OEI definition and ablation rationale, see Veloso, Machado, Cury and Melchiades, *Formalizing the Occupational Exposure Index*, v4, §§2.1–2.7. https://doi.org/10.5281/zenodo.24637332

For the SUPREME V4 protocol and its separation of exposure, telemetry and self-report, see Veloso and Melchiades, v3, §3.3. https://doi.org/10.5281/zenodo.24638259

## Em português

O conjunto permite verificar, com dados inteiramente sintéticos, se duas implementações do OEI chegam aos mesmos valores em uma janela quinzenal. Abra `compare.html` para inspecionar os oito casos. A comparação entre 60 e 90 minutos isola o ajuste pela densidade. A mudança de direção caracteriza a equação sob esses parâmetros. Seu significado para a exposição vivida por peritos depende de investigação empírica.
