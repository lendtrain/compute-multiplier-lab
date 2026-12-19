# Published adaptive output head: small CPU timing · December 19, 2026

The simpler two-tail adaptive layout took about 29% less charged wall time than the fastest of three measured dense controls at both shapes. This is a timing result for a published method on one small CPU workload, not an algorithm discovery or evidence of faster training to equal quality.

## What ran

- Public Wells text, training data only, one CPU thread. Shapes were B6 × T128 and B3 × T256, each with 768 prediction targets per step.
- Five arms: two exact, weighted, normalized adaptive heads (two-tail and many-tail); two exact global dense controls matched to the hierarchical routers; and the unmodified dense control. The heads use different normalization structures and need not make the same predictions.
- For each arm and shape: four warmups, 20 paired timed updates, and four timed train-only label negative-log-likelihood calls for finiteness checks, not a learning-quality evaluation.
- Independent recomputation checked all 280 timed calls. The program launched at 23:43:44 UTC and completed at 23:44:10 UTC, measuring 25.455 seconds of wall time. Measured components accounted for 25.202 seconds; the remainder was audit and scheduling overhead.

## Charged wall time

The charged comparisons include setup and scoring. Negative values mean lower cost.

| Comparison | B6 × T128 | B3 × T256 |
|---|---:|---:|
| Fastest measured exact global dense control | Unmodified dense | Many-tail-matched dense |
| Two-tail vs. fastest dense | −28.7367% | −29.2059% |
| Many-tail vs. fastest dense | −30.3307% | −29.8510% |
| Many-tail vs. two-tail | −2.2368% | −0.9113% |

The many-tail layout did not clear the predeclared 5% extra-savings threshold over two-tail at either shape. Its nominal paired median whole-step improvements were 0.4938% and 1.4156%; both intervals included zero.

## Limits

This times implementations with different normalization structures. It does not show equivalent learning or output quality, sooner arrival at a target loss, or a benefit at longer contexts, larger scale or on a GPU. The train-only score calls were not a held-out test, and this run did not assess generation or novelty.

Earlier baseline: [dense CPU component profile](2026-12-19-dense-cpu-component-profile.md).
