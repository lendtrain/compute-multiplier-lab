# Dense CPU training-step profile · December 19, 2026

This is a component profile of one small dense language model, not a new algorithm or a speedup result. The goal was to establish where this implementation spends its time before proposing changes.

## What ran

- Public Wells text, training split only. No holdout was accessed or scored.
- Dense model: width 128, four layers, FFN width 512, tied 8,192-token vocabulary. NumPy on one CPU thread.
- Two batch shapes: B6 × T128 and B3 × T256, both with 768 prediction targets per step. Each shape had four warmup calls, 28 paired measured steps (ordinary and instrumented), and four train-only score calls.
- The worker checked that states with and without instrumentation were bit-identical. An independent recomputation checked all timings and the disjoint accounting regions. The measured program took 15.043 seconds wall time, around 23:35:46–23:36:00 UTC.

## Results

| Measurement | B6 × T128 | B3 × T256 |
|---|---:|---:|
| Ordinary step, median | 100.350 ms | 112.649 ms |
| Full output head, share of step | 47.399% | 42.903% |
| Full output head, share of illustrative charged episode | 39.291% | 36.373% |
| Output head regions containing GEMMs, share of step | 38.179% | 34.453% |
| Output head regions containing GEMMs, share of illustrative charged episode | 31.649% | 29.209% |

The illustrative episodes (3.922 s and 4.363 s) were computed from measured components, not timed as isolated end-to-end runs. Each charges common startup, one model initialization estimated as half of the measured pair, four warmups, 28 timed updates, and four train-only score calls. The regions containing GEMMs include surrounding work and are not exclusive kernel timings. Subtracting those measured region shares from the full output-head share, the separately timed head regions without a GEMM accounted for 7.642% and 7.164% of the charged episode, respectively, both below 8%.

## Limits

These shares describe one CPU implementation, model size, vocabulary, and workload. They do not establish how much time a change could save, how a change would affect learning or quality, whether the result generalizes to GPUs or larger models, or whether one batch shape is preferable for training. No optimization was tested and no out-of-sample result is claimed.
