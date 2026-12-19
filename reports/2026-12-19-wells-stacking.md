# Natural-text check: depth stacking did not clear either benchmark gate

**December 19, 2026.** This tests whether a small natural-text benchmark can detect a published training-efficiency effect. It does not claim a new algorithm or refute the larger published result.

## What we ran

- Single-CPU, 89,088-parameter causal byte Transformer at 64-byte context, with identical final four-layer inference architecture.
- Whole-book train, development, and test splits from U.S. public-domain H. G. Wells editions. Three books were used to train, one to tune, and one to test. The publication confirmation set was not used.
- Adaptation of [Du et al.'s depth stacking](https://arxiv.org/abs/2405.15319): copy the complete two-layer sequence to obtain four layers and restart the optimizer at the transition. Compare with full-depth training from scratch. Evaluate tuned and fixed-rate variants under the same counted total compute allowances, including the modeled tuning and scoring costs.
- Six tuning fits and 64 final fits, paired over eight seeds. Lower test loss is better. The matched upper allowance was about 175.2 billion counted operation-equivalents. Counted operation-equivalents are not GPU wall-clock performance.

| Comparison | Stacking | Dense baseline |
|---|---:|---:|
| Fixed rate, matched highest budget | 2.230084 | 2.230790 |
| Tuned, matched highest budget | 2.343298 | 2.338267 |
| Fixed rate, stack at 11.1% less counted compute | 2.26641 | 2.23079 |
| Tuned, stack at 11.1% less counted compute | 2.35988 | 2.33827 |

Losses are nats per byte. At the largest matched budget, the fixed-rate difference was 0.000706 nats per byte in stacking's favor, with a simultaneous 95% interval from −0.05850 to +0.05991. Neither stacking setup demonstrated quality parity with its full-budget dense baseline at the lower budget. Both preregistered gates failed.

## Verification and scope

An independent implementation retrained eight fits, checked all 70 compute records and all four paired comparisons, and checked all 216 evaluation windows against the public source texts. Replayed domain losses agreed within 7.18 × 10⁻⁹ nats per byte. This is implementation reproducibility on one held-out book, not independent generalization. It does not establish that the benchmark can reliably detect the published stacking effect. The [standalone reproduction package](../benchmarks/wells-stacking/) includes code, a public source manifest, and the numerical results. A full clean replay of the published package reproduced all 70 loss measurements exactly and matched both compute totals. The datasets are downloaded separately.
