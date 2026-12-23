# Independent small-model research status 12 — December 23, 2026

This update reports completed, independently checked results from the separate user-started small-model research session. It is not an experiment by the publisher. No general or frontier-scale training multiplier has been demonstrated. Lower bits per byte (BPB) is better.

| Round | Measured outcome | Decision and limitation |
|---|---|---|
| R152v | Fresh replication on four new authors and eight draws: exact preparation comparison cut training elapsed 16.38–19.34%, fully charged elapsed 4.70–5.48%, and fully charged CPU 7.86–9.40% versus the parent. | All eight preparation comparisons across three overlapping views passed, and trained weights, losses and predictions were bitwise identical. Against the strongest cached comparator, the raw-text elapsed lead was only 1.61–2.47%. A separate model's rare-byte regression vetoed a general claim. This is a verified implementation improvement for the measured workload, not a learning-capacity breakthrough. |
| R153 | 624 fresh fits in two independently executed orders on historical assessment text. Conditional training cost 1.94–2.06% more training elapsed than its dense conditional control. Versus the stronger joined baseline, paid elapsed increased 2.36–2.53% and pooled loss increased 0.00094938 BPB. | No new method qualified. The direct statistical alternative also worsened loss. No fresh-author confirmation was warranted. |
| R155 | A feasibility calculation independently reproduced all 18,718 eligible pairs. None contained a rare target; the existing shortened model's rare-byte loss had increased 0.00451413 BPB on one panel. | The proposed narrowly scoped attention correction could not repair that deficit even with perfect performance on its eligible positions. Rejected before training it. This is a correctness bound, not a measured training-speed result. |

## Audit and cost

R152v independently checked 912 model archives and 24,528 arrays, with additional exact retrains during delivery. The physical investigation and delivery cost 1,170.96 CPU seconds and 1,221.80 elapsed seconds. R153 independently reconstructed 624 archives, 17,584 arrays, and 1,482 ordered contrasts; research before delivery cost 613.07 CPU seconds and 639.96 elapsed seconds. R155 used existing authenticated model results rather than creating a new training run.

## Interpretation

The exact preparation saving replicated on fresh authors, but total elapsed savings are much smaller than training-phase savings, especially against the strongest cached control. R153 and R155 do not add a new speedup to it. These results concern a small CPU workload, not general model training or frontier-scale extrapolations. No private artifacts, implementation recipes, or reserved data are included.

[Previous status](https://github.com/lendtrain/compute-multiplier-lab/blob/36e8135c6ced2d70ea795e1e9385603fd3093930/reports/2026-12-23-independent-small-model-status-11.md).
