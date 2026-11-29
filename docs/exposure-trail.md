# From an evidence trail to an exposure trail

Which audit records can support a digital forensics occupational exposure metric? In this project, *exposure trail* means a reconstruction of documented review contacts, with an explicit account of how much of the observation window is interpretable. *Human Exposure Intelligence* is the authors' proposed term for the research area. The Occupational Exposure Index (OEI) estimates occupational exposure intensity. Response-side operational telemetry and repeated self-report are separate series.

## Questions for an integration engineer

| Workflow | First question about the data | Reproducible test |
| --- | --- | --- |
| Magnet Griffeye shared media review | Can an authorized export distinguish assigned media, a suppressed duplicate, a masked preview and a manually displayed item? Which distinctions survive workload sharing? | Run a neutral replay containing one display and one background event for the same interval. Check the event count and documented duration. |
| Cellebrite Inseyets to Guardian | Which event establishes that material was displayed? What does the end timestamp mean? An audit of who accessed evidence is useful even when display duration is unavailable. | Feed a background-only window, then a window whose coverage is explicitly unknown. Check that neither receives a score. |
| IPED or an M1 read-only watcher | Which review action generates the event, can the source replay records, and what breaks the observation clock? | Reverse the input row order, replay an exact duplicate, change one endpoint of a replay and introduce overlapping displays. |

These are proposed mapping questions. Field names in the synthetic contract are specific to this repository. The public source descriptions document [Magnet's review safeguards](https://www.magnetforensics.com/products/magnet-griffeye/) and [Guardian's evidence access audit](https://media.cellebrite.com/wp-content/uploads/2022/06/Tips-for-using-Cellebrite-Reader-Guardian-Viewer-in-your-investigations-_LTR_2022-2.pdf). Field meanings in a specific installation require confirmation from the source owner. Whether a display record corresponds to an examiner's attention remains an empirical question.

## What a lab can reproduce

Use the [CLI and seven contract tests](../exposure_trail/README.md). In the [eight archived numerical cases](https://doi.org/10.5281/zenodo.24642616), two 14-day windows containing 120 events each have different rankings as the provisional density coefficient changes. The new CLI carries the smoothed state forward across consecutive windows and reports gaps separately. Its fixed reference is a computational control.

Under [SUPREME v3, §3.3.3](https://doi.org/10.5281/zenodo.24638259), an eight-week field pilot yields at most four complete 14-day windows per enrolled examiner. A candidate reference can be initialized if the data qualify. Freezing requires at least six valid windows and two successive stable updates. For the formula and its ablations see the [OEI v4](https://doi.org/10.5281/zenodo.24637332). A numerical pass is evidence about implementation. Estimating the effect of real work on a person requires independent observations.

The research team plans to follow the initial examiners into the second, longitudinal phase. Their valid windows accumulate in the same individual series across phases until the stability criteria are met. See the [dated research update](research-update-2026-11-29.md).

To report a disagreement, identify the release, the invented rows, the observed and expected output, and the event definition that explains the discrepancy. This can be reproduced without site records. This guide is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
