# Component profile after switching to a published adaptive head

On these two small CPU workloads, attention and the feed-forward network each accounted for at least 20% of charged time with the two-tail adaptive head. The output head accounted for about 13%. This nominates attention and the feed-forward network for further profiling; it does not show that either component can be accelerated.

## What ran

- One CPU thread, a small decoder, and public Wells training text only. The two shapes were B6 × T128 and B3 × T256, with 768 prediction targets each.
- Compared the published two-tail adaptive head with its matched dense control. The parameter count matched within each shape: 1,851,648 at T128 and 1,868,032 at T256.
- The independent audit checked 192 calls and 216 nonoverlapping selected windows. It accounted for 99.89% of wall time. Launch and completion were 01:53:36.852883 UTC and 01:54:00.882256 UTC on December 20. Measured runner time was 23.967 seconds wall and 23.957 seconds CPU.

## Measured timing for this workload

| Measurement | B6 × T128 | B3 × T256 |
|---|---:|---:|
| Matched dense, charged ordinary calls | 3.998 s | 4.114 s |
| Two-tail adaptive, charged ordinary calls | 2.713 s | 2.684 s |
| Two-tail reduction in charged time | 32.14% | 34.76% |
| Matched dense, hot-step median | 159.99 ms | 161.92 ms |
| Two-tail adaptive, hot-step median | 96.19 ms | 101.13 ms |

## Estimated shares of charged time after the switch

| Component | B6 × T128 | B3 × T256 |
|---|---:|---:|
| Output head | 13.15% | 12.90% |
| Output-head GEMM regions (subset) | 8.45% | 8.22% |
| Attention | 24.39% | 30.68% |
| Feed-forward network | 30.26% | 28.24% |

Component shares were estimated by projecting instrumented attribution onto matching ordinary calls. The largest absolute paired median instrumentation difference was 3.05%; all reported intervals included zero, and the largest absolute endpoint was 11.03%. The unattributed residual was at most 0.716%. Only attention and the feed-forward network met the frozen nomination rule of at least 20% in both shapes.

## Limits

The timing differences apply to this profile workload only. No changes to attention or the feed-forward network were tested. This run did not test learning quality, speed at fixed quality, novelty, or scaling to larger models or other hardware.
