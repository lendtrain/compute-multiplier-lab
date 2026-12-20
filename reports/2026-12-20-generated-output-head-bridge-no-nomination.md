# Generated-data output-head bridge: no nomination

The gradual output-head bridge missed the predeclared gates in this generated-token diagnostic. The hard switch did not produce the required immediate loss increase, and the bridge did not beat either hard-switch comparison on the common strict scores. No retuning or retry followed.

## What ran

One single-CPU run used a synthetic Markov token process with planted group/rank structure, not natural text. The frozen v2 diagnostic (seal prefix `17b66948`) launched at 06:42:51.173052130 UTC and completed at 06:44:19.217080384 UTC on December 20. The independent audit verified four paired seeds, 16 completed paths, 480 optimizer updates, 352 raw and 32 native score batches, and 1,101 events. Timestamps identify the run; this was not a speed test.

| Arm | Transition |
|---|---|
| **A: always adaptive** | Published two-tail output head, unchanged through update 54. |
| **B: gradual bridge** | Adaptive to strict dense via a geometric bridge over updates 33–38; the dense weight increases from 1/6 to 1. |
| **H: hard switch** | Adaptive to plain dense at update 33, retaining shared AdamW state. |
| **T: temperature control** | Same hard switch, with temperatures 1.25, 1.20, 1.15, 1.10, 1.05, and 1 through update 38 and objective `τ × CE(z/τ)`. |

Unless explicitly marked native, comparisons use strict raw untempered scoring.

## What the audit found

- The raw prefix mismatch was **+0.2082854 nats/token**. That was not observed switch shock. The predeclared immediate shock contrast, H at update 33 minus the worse of the pre-switch raw score and A at update 33, was **−0.0587457 nats/token**. Zero of four pairs met the **+0.005** shock gate. H at update 33 improved over both references, including **−0.004526 nats/token** versus A.
- The context check compared group loss from the position-only data-generating oracle with the model's native adaptive group loss at update 32. The improvement was **+0.0174964 nats**, positive in all four pairs but below **+0.020**. This is a group-level check, not full-token quality.

| Bridge minus comparison, strict nats/token (positive is worse) | vs. H: hard switch | vs. T: temperature control |
|---|---:|---:|
| Mean across updates 38 and 46 | +0.0232007 | +0.0219229 |
| Terminal excess | +0.0080762 | +0.0046020 |

The bridge won zero of four pairs against either control at the mean checkpoint comparison. Both terminal excesses exceeded the **+0.003** guard.

The native always-adaptive endpoint and the strict raw adaptive projection use different normalizations. Raw comparisons to A do not establish superiority over the model with its native adaptive output head. These results concern one generated process only. They establish no novelty, real-text quality, runtime improvement, or time-to-quality gain.
