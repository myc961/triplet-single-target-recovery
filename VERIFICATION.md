# Release verification

This release contains archived results plus the code and frozen inputs needed to inspect them.

## Eleven-method result tables

The result archive includes 48 PerturbedVAE target evaluations across the same frozen folds. Their measured effects match the original archived truth vectors element for element. The score verifier checks 792 target rows, including 528 model rows and 264 baseline rows, and 66 four-triplet summaries. The table builder checks 264 triplet means.

## Original ten-method release checks

| Reproduction check | Scope | Result |
|---|---|---|
| Rebuild the published folds from the GEO inputs | Two datasets × four triplets × three targets | All 24 folds matched the archived inputs, including cell labels, split membership and gene order. |
| Recompute baseline effects from training cells | All 264 applicable baseline cases | Prediction and reference vectors matched component by component. |
| Rescore model and baseline effect vectors | 480 model rows + 264 baseline rows | All four metrics and 62 macro-average rows matched the recorded tables, including undefined correlations. |
| Inspect training/validation history | 48 runs per method, ten methods | The archive contains 107,170 trace entries and 480 selected-checkpoint positions. |
| Report the three targets and their equally weighted mean in each triplet | Two datasets × four triplets × two budgets | 744 target-level records yield 248 three-target summaries. Undefined correlations are preserved. The 62 dataset-level rows weight the four triplets equally. |
| Regenerate the three method result figures | LatentAdditive, scLAMBDA and Set Transformer | The PNGs rendered from their packaged CSVs matched the published images pixel for pixel in the recorded plotting environment. |
| Load each public training entry point with an actual fold | GSE211862, panel 1, Myod1, zero budget | All ten loaded the fold and adapter. The check performs additional initialization for selected methods. |
| Replay the original selected weights on newly prepared cells | All ten models on GSE211862, panel 1, Myod1, zero budget | For each of the ten 2,000-gene predicted effect vectors, the maximum absolute difference from the archive was below 4.3 × 10⁻⁸. |
| Replay selection and stopping from validation history | All 480 runs | Recorded selections agree with the method-specific rules. For five historical runs the original training ended at a budget cap and the archived trace subsequently met the present stopping rule. |

The published experimental outputs were produced by the original completed runs. Validation for this release compared their inputs, vectors, scores and histories. An independent full retraining of all 480 runs on a clean machine is a separate experiment.

### Which experiments supplied the original ten-method scores?

We compared every published target row against the completed four-triplet experiment archives, matching dataset, triplet, budget, target and method. All 744 prediction vectors and their matched reference vectors agreed element by element across 2,000 genes. All 2,976 metric entries agreed, including 96 undefined Pearson entries. Recalculating the 248 triplet means from unrounded values agreed with the original group tables within 4.5 × 10⁻¹⁶. The 62 four-triplet means agreed within 1.2 × 10⁻¹⁶.

| Triplet number in each dataset | Newly trained | Continued | Matching runs reused | Completed model scores |
|---|---:|---:|---:|---:|
| 1 | 100 | 3 | 17 | 120 |
| 2 | 120 | 0 | 0 | 120 |
| 3 | 118 | 2 | 0 | 120 |
| 4 | 120 | 0 | 0 | 120 |

Each row covers both datasets. The 17 reused fits all correspond to the GSE90063 first-triplet Stat3 rotation. Every fit is identified in the [target-level data](results/per_target.csv) by its origin. The [16 detailed tables](results/triplets/README.md) preserve the three individual target scores and their equally weighted mean for every method and applicable baseline.

[Scores and baseline definitions](results/README.md) · [Fold reconstruction](protocol/README.md) · [Training and model-specific checks](training/README.md) · [Training histories](learning-curves/README.md)
