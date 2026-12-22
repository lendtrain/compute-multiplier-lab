# Small-model research status — December 22, 2026

This is an aggregate status summary of completed, small-scale CPU experiments from a separate research session, checked against its measured reports and replay reports. It is not a release of experiment artifacts or a claim of independent replication across research groups. No new training algorithm or frontier-scale compute multiplier is established.

## Completed screens

| Round | Result |
|---|---|
| 09 | 1.56% elapsed saving with tuning costs, below the original 5% gate. |
| 10–11 | Numerical and quality checks passed; timing gates failed. |
| 12 | 54.57% elapsed saving versus dense, but 4.46% versus a stronger optimized control when charging all trials (replay 4.31%). Rejected on timing. |
| 13 | Rejected on quality and timing. |
| 14 | Two cohorts: 11.17% and 12.73% elapsed savings against the optimized exact baseline including all tuning, and 0.80% and 0.98% for a single cold fit on the same comparison. Numerical and exact-control timing gates passed, but broader quality challenges failed in both cohorts. Rejected as a broad result. |
| 15 | Narrow and broad criteria failed. |
| 16 | Development screen failed; no independent held-out evaluation was run in that round. |

The most important distinction is that baseline choice and the treatment of one-time setup can change the interpretation of the measured savings. These results remain narrow and do not establish transferable quality improvements. The source runs are not included in this status report; the aggregate results should not be treated as a fully reproducible public benchmark.

## Independent synthetic measurement-policy check

A separate simulation generated 10,000 fabricated runs per case (70,000 total), comparing an intentionally permissive measurement setup to one charging cold setup, using a stronger comparator, and balancing run order. All cases required both a timing and a quality gate. An independent replay reproduced every count.

| Fabricated case | Permissive accepted | Balanced accepted |
|---|---:|---:|
| True positive | 9,981 | 9,981 |
| Null | 0 | 0 |
| Exactly at timing threshold | 492 | 492 |
| Setup amortization trap | 9,986 | 0 |
| Fixed-order drift | 9,885 | 0 |
| Weak comparator trap | 9,972 | 0 |
| Quality degradation despite speed | 0 | 0 |

This is a synthetic test of measurement behavior under explicitly fabricated noise and bias, not a model-training experiment or a claim that the completed source rounds had those biases. It supports separately reporting cold and amortized costs, balancing measurement order, maintaining a strong comparator, and requiring the quality gate.

No new breakthrough claim.