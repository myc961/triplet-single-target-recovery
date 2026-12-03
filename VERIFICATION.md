# Release verification

This release contains archived results plus the code and frozen inputs needed to inspect them.

| Reproduction check | Scope | Result |
|---|---|---|
| Rebuild the published folds from the GEO inputs | Two datasets × four triplets × three targets | All 24 folds matched the archived inputs, including cell labels, split membership and gene order. |
| Recompute baseline effects from training cells | All 264 applicable baseline cases | Prediction and reference vectors matched component by component. |
| Rescore model and baseline effect vectors | 480 model rows + 264 baseline rows | All four metrics and 62 macro-average rows matched the recorded tables, including undefined correlations. |
| Inspect training/validation history | 48 runs per method, ten methods | The archive contains 107,170 trace entries and 480 selected-checkpoint positions. |
| Regenerate the three method result figures | LatentAdditive, scLAMBDA and Set Transformer | The PNGs rendered from their packaged CSVs matched the published images pixel for pixel in the recorded plotting environment. |
| Load each public training entry point with an actual fold | GSE211862, panel 1, Myod1, zero budget | All ten loaded the fold and adapter. The check performs additional initialization for selected methods. |
| Replay the original selected weights on newly prepared cells | All ten models on GSE211862, panel 1, Myod1, zero budget | For each of the ten 2,000-gene predicted effect vectors, the maximum absolute difference from the archive was below 4.3 × 10⁻⁸. |

The published experimental outputs were produced by the original completed runs. Validation for this release compared their inputs, vectors, scores and histories. An independent full retraining of all 480 runs on a clean machine is a separate experiment.

[Scores and baseline definitions](results/README.md) · [Fold reconstruction](protocol/README.md) · [Training and model-specific checks](training/README.md) · [Training histories](learning-curves/README.md)
