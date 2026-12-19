# Source-sized optimizer calibration: a known Muon gain was detectable

**December 19, 2026.** We tested whether a published optimizer comparison could serve as a positive control for our measurement setup. We reproduced its direction, not a novel algorithm or a general optimizer ranking.

## Setup

One 812K-parameter character model (four 128-wide blocks; context 64; batch 32) trained on the public Tiny Shakespeare 90/10 split. This single-seed, single-thread NumPy adaptation of [Mehmet Emin Yayla’s CPU study](https://yayla.dev/blog/muon-optimizer/) used fixed recipes, not fresh tuning: Muon on hidden weight matrices and AdamW on the remaining parameters versus AdamW throughout. Each arm used its own frozen cosine schedule. The NumPy seed and sampled evaluation windows are not identical to the original study's, and the public validation split is not an independent confirmation set.

## Observed results

The target was at most **1.693 nats per character**, measured at predeclared checkpoints. Lower loss is better.

| First recorded checkpoint at or below target | Steps | Validation loss | Training matrix FLOPs | Matrix FLOPs including checkpoint scoring | Arm wall time including checkpoint scoring |
|---|---:|---:|---:|---:|---:|
| Muon + AdamW | 750 | 1.63634 | 9.815851T | 9.900421T | 324.49 s |
| AdamW | 1,500 | 1.69228 | 15.856828T | 16.054158T | 657.51 s |

Muon reached the target at a checkpoint with **38.10% fewer counted training matrix FLOPs** (38.33% fewer when counting all scheduled scoring as well). At the nearest measured training-compute match, Muon at step 750 scored 1.63634 versus AdamW at step 929 at 1.78113. All figures come from actual checkpoints; first crossing between checkpoints was not interpolated. The wall times include different scoring schedules and apply only to this run. The matrix ledger includes Muon's Newton–Schulz matrix operations, not every pointwise operation.

## Verification and limits

An independent implementation checked ten training steps per optimizer and independently traced the optimizer matrix work. The reviewer also checked all ten measured checkpoint records and six reported comparisons. This shows the source-sized setup detected a known difference for these two fixed recipes. It does not prove an advantage over a fully retuned AdamW baseline, an exact compute multiplier, a novel contribution, or a result at larger scale. No fresh confirmation corpus was opened.
