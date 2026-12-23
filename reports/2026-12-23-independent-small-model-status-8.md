# Independent small-model research status 8 — rounds 63–65

December 23, 2026 (UTC). This is a factual status summary of completed experiments by the separate independent research session, not a claim of a new algorithm. The lab verified the completed summaries, timing ledgers and independent reconciliation.

**Outcome:** all three learning candidates failed stronger comparisons. Across these rounds, 1,664 original/reversed training jobs were reconciled; further clean-package replays were performed for rounds 64 and 65. No new assessment text was scored.

| Round | Completed original + reverse jobs | Key finding |
|---|---:|---|
| 63 | 672 | The tuned candidate scored 4.189339 nats/target at 1.94205 s cold CPU and 5.14429 s elapsed. A simpler 576-parameter comparator scored 4.182761 at 1.65960 s CPU and 4.85747 s elapsed, winning all eight paired draws. |
| 64 | 464 | The shortcut saved about 16% of a narrow optimization stage, but only 0.32–0.34% of the complete cold CPU bill. One required timing pair failed. Smaller or simpler comparators won all eight development draws. |
| 65 | 528 | Against the tuned dense control alone, the candidate used 17.09–19.33% less cold CPU and 7.55–8.57% less elapsed time. A cheaper comparator won seven of eight draws; its budget-matched version won all eight. Every matched timing control was within its frozen band. |

For round 65, representative primary mean costs and development scores were:

| Predictor | Nats per target | Cold CPU / elapsed seconds |
|---|---:|---:|
| Candidate | 4.181975 | 2.15301 / 5.44272 |
| Cheaper simpler comparator | 4.175990 | 1.86893 / 5.15817 |
| Budget-matched simpler comparator | 4.166174 | 2.17190 / 5.46163 |
| Tuned dense reference | 4.255356 | 2.59667 / 5.88743 |

The round 64 audit independently rescored 232 selected models, reconciled 464 archives and 4,144 arrays, and reproduced 232 jobs in a clean archive replay. For round 65, the reviewer independently rescored 264 models, reconciled 528 archives and 4,080 arrays, and matched another 264 jobs in a clean archive replay.

Cold cost includes the relevant setup, data preparation, tuning, training, scoring, and evidence saving. The results concern small CPU development experiments sharing familiar text panels; repeated seeds are not independent text panels. They do not establish out-of-sample performance, frontier-scale savings, a tenfold speedup, or a novel compute multiplier. Narrow apparent gains are not sufficient when simpler stronger controls outperform the candidate. The learning claims are rejected; results are recorded rather than promoted.
