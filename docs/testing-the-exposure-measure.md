# What would count as evidence that the Occupational Exposure Index measures examiner exposure?

Frederico Santos Veloso · Discussion note · 29 November 2026

Two 14-day windows contain 120 recorded reviews each, with the same severity and media mix. In the [archived test cases](https://doi.org/10.5281/zenodo.24642616), extending the recorded contact from 60 to 90 minutes changes the instantaneous Occupational Exposure Index (OEI) from 0.268941 to 0.244207. Removing the density term changes the second value to 0.377541. Anyone can reproduce the reversal. Deciding which ordering is meaningful requires a definition of the working condition the index should represent and observations that can challenge that definition.

## Can two sources recognise the same review?

Consider an authorised walkthrough with invented training items. A verifier records when an item is displayed, replayed, masked, assigned to a colleague or processed unattended. A second analyst sees the event export and the written mapping but does not see the walkthrough labels. Compare classifications, interval endpoints and covered minutes. Record ambiguous cases as unknown. Report disagreements separately for images, video, masked views and shared review. Summing unmatched records into a total can conceal a systematic difference between platforms.

This checks comparability of event meanings. A common output scale cannot establish that two interfaces represent the same contact. A lab can run the exercise before exposing an examiner or a case to the research system.

## Does the density term earn its place?

Apply the full index and its density ablation to the same evaluable windows. Compare both with duration, event count and session frequency using the same held-out time periods. Predefine an independent criterion and a loss function. For example, a blinded observer's reconstructed contact intervals from an authorised synthetic walkthrough can test reconstruction accuracy. A subsequent questionnaire asks a different question concerning how exposure relates to a later response.

In the prospective analysis, estimate the individual reference from information available before the prediction date. Preserve the chronological boundary when deriving smoothed state. Report the change in error for each examiner alongside the pooled summary, the number of evaluable people and windows, and uncertainty at the level of the person. Keep the same eligible observations across comparators. A change that disappears after controlling for duration and count leaves the incremental-value claim open.

## What carries across the two phases?

The study plan follows the initial examiners into the longitudinal phase. Valid observation windows accumulate in a single individual history. Record when each reference meets the protocol's stability criteria. A software-version change or a change in the meaning of a source event needs its own dated entry. Replay the same invented cases on both software versions. This makes it possible to investigate a discontinuity before interpreting it as a change in work.

For the environmental composite, test the stability of inputs, mapping and coefficients across workflows. A latent-variable invariance model would instead address a psychometric scale if its design, sample and responses support one. Neither a pause nor a high OEI score establishes distress in an individual.

## Where the scientific claims come from

- [OEI method, v4](https://doi.org/10.5281/zenodo.24637332) and [SUPREME protocol, v3](https://doi.org/10.5281/zenodo.24638259) define the environmental estimator and the separate observation channels. The comparisons above are proposed tests, with no new participant results or registration attached to this note.
- Seigfried-Spellar compared examiner and investigator roles in child-exploitation investigations. The distinction matters when deciding whose work a given record represents. [Occupational study](https://doi.org/10.1007/s11896-017-9248-7).
- Borsboom, Mellenbergh and van Heerden described a causal account of validity. It motivates asking what event-generating process connects exposure to a measured input. [Validity](https://doi.org/10.1037/0033-295X.111.4.1061).
- Poldrack analysed inference from a signal back to a psychological process in neuroimaging. The analogy here is the ambiguity of inferring distress from an operational pause. [Reverse inference](https://doi.org/10.1016/j.neuron.2011.11.001).
- McNeish and Hamaker describe how to distinguish within-person dynamics from between-person differences in intensive longitudinal data. [Longitudinal modelling](https://doi.org/10.1037/met0000250).

The author co-developed SUPREME and co-founded MINDS, which has a potential commercial interest in future implementations. The numerical exercise uses invented data. [Try the density exercise](https://freddyvelloso-ship-it.github.io/oei-reference-cases/workshop/).
