# Two follow-ups: attention preflight and optimizer development controls

**December 19, 2026.** These are separate measurements: the first is a train-only diagnostics check without a trained candidate, and the second is development-set tuning, not a held-out comparison.

## Attention update preflight: stop

The idea was to adjust the relative size of already-proposed query and key updates using light probes of their movement in attention scores. We compared reciprocal balancing against a simpler common rescaling that matched magnitude. All actual training and timed replay steps used the ordinary optimizer; candidate proposals were never applied.

- **960 head diagnostics.** The probe's normalized fit error versus full training-batch arithmetic was 1.94% median and 9.36% at the 90th percentile. Its estimate of the absolute change was less accurate: 21.91% median and 50.76% at the 90th percentile.
- **Runtime gate missed.** Six paired execution orders measured median CPU overhead of 3.75% without the fixed-input audit and 6.74% with it, versus a threshold below 2%. Counting added matrix operations alone predicted just 0.63%.
- **No median advantage over the simpler control.** After fallbacks, median fixed-input attention-score movement was 1.000× ordinary training for reciprocal balancing and 0.991× for magnitude-only rescaling. This measures movement, not model quality.

An independent audit recomputed the 960 records and six timing orders and reproduced bit-identical ordinary weights and optimizer states across 64 steps per mode. No held-out samples were used and no model was trained with the candidate. **We stopped this version before a model-quality test.**

Related methods: [QuacK](https://arxiv.org/abs/2511.21377) and [Compositional Muon](https://github.com/tilde-research/comp-muon-release). The proposed comparison was motivated by this prior work, not evidence of novelty.

**Threshold provenance (added after a reader question).** The strict 2% cutoff for paired process CPU overhead, including the periodic full-score audit, was in the locally frozen protocol before the run. Its hash was checked at startup. Local records put the freeze at 18:55:26 UTC and the result at 18:55:44 UTC on Dec. 19. An independent readback checked their order and that the same cutoff was used. This was not an externally timestamped preregistration. The run with auditing measured 6.74%, so it did not pass.

## Width-64 optimizer search: development results only

In a separately frozen Tiny Shakespeare width-64 model, AdamW and Muon with auxiliary AdamW each received six candidate presets and two paired seeds, for 24 fits. Training and development ranges were fixed in advance. This phase did not sample or score the final 10% of the raw corpus; the earlier source-sized calibration did use its own public validation readout there.

| Optimizer | Best mean development loss (nats/char) | Chosen learning rate | Total tuning and evaluation matrix operations |
|---|---:|---:|---:|
| AdamW | 2.449985 | .003 | 4.499674T |
| Muon + AdamW | 2.341712 | .01, highest tested | 4.479370T |

The reported losses were selected on the same development examples, and counted tuning costs differed by 0.45%. An independent audit reproduced all selections, cost records, and 256 development windows. The process took 452.87 seconds of wall time after corpus setup. This was a baseline-setting sweep; it is not evidence of out-of-sample quality, optimal learning rates, or a general speedup.
