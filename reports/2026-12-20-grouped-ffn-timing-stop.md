# Grouped feed-forward timing screen stopped at the fixed gate

The grouped layout ran faster than the width-512 dense reference at both shapes, but slower than the smaller dense reference with equal active capacity. It missed the predeclared joint gate, so the comparison did not advance. This is a timing screen for an established grouped/shuffle feed-forward method, not an algorithm or learning-quality result.

## What ran

- Small two-tail model on one CPU thread, using public training text only. The batch shapes were B6 × T128 and B3 × T256, each with 768 prediction targets.
- Three feed-forward arms: wide dense D512, grouped/shuffle G512, and equal-active dense D256. These are timing comparisons, not a claim that the grouped and wide dense layouts implement the same function.
- The independent audit checked 288 calls: 216 updates and 72 train-label timing calls, with 216 disjoint paired windows. The runner took 22.355 seconds wall and 22.345 seconds CPU; the wrapper took 22.426 seconds. Wall-time accounting covered 99.845%.

## Measured charged time

| Ordinary charged calls | B6 × T128 | B3 × T256 |
|---|---:|---:|
| Wide dense D512 | 2.513920 s | 2.643899 s |
| Grouped G512 | 2.177054 s | 2.358419 s |
| Equal-active dense D256 | 2.118099 s | 2.267256 s |
| Grouped vs. wide dense | 13.400% lower | 10.798% lower |
| Grouped vs. equal-active dense | 2.783% higher | 4.021% higher |

## Why it stopped

The predeclared coupled lower bounds on improvement were 9.94170% and 9.45174%, below the required 10% at both shapes. The short-shape charged-ratio upper bound of 0.90058298 missed the 0.90 cutoff; the long-shape bound of 0.89964793 passed that part. The rate/layout and profiler checks passed, but the fixed combined gate vetoed advancement. There was no retuning or retry.

No held-out data, learning-quality test, or new method is claimed. The comparison does not show a speed improvement at equal quality.
