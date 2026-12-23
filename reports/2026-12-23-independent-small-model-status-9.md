# Independent small-model research status 9 — rounds 66–73v

December 23, 2026 UTC. This summarizes completed experiments from the separate independent research session and verified by the lab against completed reports and independent reconciliation. It reports narrow exact implementation savings, not a novel training algorithm. These nine rounds reconciled 4,080 jobs across original and reversed runs, excluding further clean-package replays.

## Results

| Round | Original + reverse jobs | Verified outcome |
|---|---:|---|
| 66 | 512 | A shorter calibrated run saved 8.71–9.06% cold CPU vs its uncalibrated comparator, but one draw and known-word quality regressed. Simpler lower-cost or price-matched alternatives won all eight. Rejected. |
| 67 | 480 | Saved 2.11–2.22% cold CPU vs a longer baseline, lost six of eight draws, and a simpler same-price comparison won all eight. Rejected. |
| 68 | 528 | A candidate reduced the cold CPU cost 2.23–2.37% vs a longer simple control, but lost every draw. A fixed scoring adjustment with unchanged optimizer trajectories is not faster learning. Rejected. |
| 69 | 320 | Exactly replicated model states and scores; 0.47–0.52% mean cold CPU and 0.18–0.28% elapsed savings failed frozen timing requirements. Rejected. |
| 70 | 416 | Uniform comparator won seven of eight at lower cost; known/rare loss worsened. Rejected. |
| 71 | 464 | A simpler comparator won seven of eight at lower cost; known-word quality regressed. Rejected. |
| 72 | 464 | Extra neural updates added about 38 ms of resident CPU and worsened pooled loss by 0.00000289 nats. All joint decisions failed. |
| 73 | 448 | Exact preparation speedup vs the original implementation passed development, with unchanged trained models and scores. Cold CPU 1.26–1.34% lower; resident CPU 12.53–12.86% lower. |
| 73v | 448 | Fresh confirmation with two previously unused public text sources passed the narrow exact comparison. Cold CPU 0.73–0.85% lower, resident CPU 11.64–13.70% lower. Stronger partial implementations and matched learning controls defeated the broader claim. |

## Confirmed exact preparation result

Round 73v compared the optimized pipeline against the specified original single-rate pipeline on eight paired training draws, in both original and reverse run orders. Every timing pair favored the candidate against that particular original. Its model states and held-out loss were unchanged: **4.163896503 nats per target** in both methods.

| Mean measured seconds | Original primary | Candidate primary | Original reverse | Candidate reverse |
|---|---:|---:|---:|---:|
| Cold CPU | 2.992717 | 2.967415 | 2.900422 | 2.879353 |
| Cold elapsed | 7.183520 | 7.154124 | 6.852898 | 6.831924 |
| Resident CPU | .184755 | .159453 | .181033 | .159963 |

The 0.31–0.41% cold elapsed saving includes acquisition and setup. The neural update timing had no consistent improvement. Both orders reconciled 448 archives and 4,048 arrays. The matched longer original and matched simpler regression achieved better pooled scores; the broader learning and tenfold objectives remain unproven.

These are small CPU experiments, not a generalization result or evidence of frontier-scale speedup. Eight seeds sharing the same assessment text are not eight independent text panels. No novel algorithm, stronger model or GPU speedup has been established. The exact result is specific to the tested original comparator.
