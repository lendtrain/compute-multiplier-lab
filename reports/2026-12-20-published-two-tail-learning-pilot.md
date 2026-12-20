# Published two-tail adaptive head: development loss and billed time

In four paired runs of one tiny CPU language model, a published two-tail adaptive output head ended with lower overall and rare-target development loss than both dense controls while using about 14% less billed time. No arm reached the fixed loss target, so this does not establish a speedup to a fixed quality level.

## What ran

- A tiny decoder, batch shape B6 × T128 (768 prediction targets per update). Training used public Wells texts. A separate, previously used public development book supplied disjoint panels for tuning, target calibration, and assessment. That is development evidence, not independent confirmation.
- Three heads: published two-tail adaptive, ordinary dense, and an exact global dense control matched to the two-tail router. Each of four paired seeds used fresh initializations. The two-tail scored training cap was 19 seconds per fit; both dense controls had a 24-second cap.
- The pilot completed 18 tuning fits, two calibration anchors, and 12 assessment fits. Actual billed time includes setup, evaluations, and charged calibration. Launch and completion were 23:54:08.475 UTC on December 19 and 00:01:01.274 UTC on December 20, about 412.8 seconds elapsed. An independent audit reconstructed the accounting and comparisons.

## What the audit found

| Head | Mean overall development loss (nats per normalized byte) | Two-tail billed time / control | Equal-cap sensitivity ratio |
|---|---:|---:|---:|
| Published two-tail adaptive | 1.776465 | — | — |
| Same-router exact global dense | 1.797581 | 0.854805 | 0.863046 |
| Ordinary dense | 1.810165 | 0.856601 | 0.863158 |

Two-tail ranked better on both overall and rare-target loss in all four pairs against both controls. Compared with matched dense, the audited mean paired deltas were −0.021116 overall and −0.034996 on rare targets; the simultaneous upper bounds were −0.009936 and −0.018008, respectively. The fully charged time differences correspond to 14.52% less time against same-router dense and 14.34% against ordinary dense.

## Limits

At the fixed overall loss target of 1.773, all arms were right-censored: none hit it within the observation window. The data establish no empirical time-to-target comparison. Four paired seeds on one known development book are preliminary evidence about loss only; the run does not establish generation quality, larger-scale gains, or a new algorithm.

Earlier experiment: [adaptive output head CPU timing](https://github.com/lendtrain/compute-multiplier-lab/blob/39092523cf630108c52078d463620cb85624f941/reports/2026-12-19-published-adaptive-head-cpu-timing.md).
