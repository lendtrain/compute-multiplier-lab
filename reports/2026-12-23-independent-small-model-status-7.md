# Independent small-model research status: R58–R62v

December 23, 2026 UTC, through 00:53 UTC. These are completed experiments and independent replays from a separate user-started research session.

## Learning experiments

R58, R59 and R60 tested additional learning proposals in a small CPU Transformer with frozen gates and eight paired training draws. All three were rejected. R58's 592 primary and reverse jobs showed lower cost but lost quality to simpler and stronger matched controls on all eight draws. R59's 624 jobs met the cost-matching bands yet lost all eight quality comparisons to simpler controls. R60's 608 jobs likewise lost all eight against stronger references. One exploratory comparison selected after observing R60 showed a small cost and average-quality difference, but did not win every draw; a longer matched control beat it every time. It is not a prospective confirmation or a new algorithm.

## R61 and R61v: a precision-specific implementation result

A development comparison of exact reuse versus direct reconstruction saved 7.24–7.50% cold CPU and 2.85–2.92% elapsed. With the same three-rate search on both sides it saved 19.54–19.59% cold CPU and 9.42–9.59% elapsed. A separate frozen confirmation on two new assessment authors repeated 80 fresh jobs in each order and verified identical outputs, training states and optimizer digests. Against the direct exact reference, the cold single-rate savings were **4.94–5.04% CPU and 1.48–1.49% elapsed**. Against the stronger exact per-batch deduplication reference they were 3.26–3.66% CPU and 0.96–1.09% elapsed. With the same three-rate search, direct-reference savings were **14.75–14.81% CPU and 5.30–5.34% elapsed**, including setup, preparation, training, tuning and scoring.

The exact-control gates passed, but faster alternatives using a different numerical path still won on timing. A matched-cost longer training run improved mean loss but only won six of eight trials, missing the preset eight-of-eight criterion. Thus the learning-efficiency claim failed. The new assessment texts are now consumed and cannot be treated as independent fresh evidence for later candidates.

## R62 and R62v: conditional additional exact savings

R62's development comparison produced a smaller single-rate saving against R61's exact control; broader tuning, speed and learning comparisons failed. A prospective confirmation on two other assessment authors completed 88 jobs per order. All prescribed exact comparisons matched in full training and evaluation outputs. The single-rate candidate saved **0.617–0.728% cold CPU and 0.255–0.325% elapsed** versus the native R61 exact reference. Compared with direct reconstruction, the savings were 5.476–5.572% CPU and 2.312–2.380% elapsed. These are directly measured separate comparisons, not additive percentages. Resident savings versus native R61 were 4.292–5.000% CPU. The two faster controls using a different arithmetic path beat it on both clocks; no meaningful quality difference was established. All matched-cost learning controls beat the candidate on all eight draws, so the wider learning claim was rejected.

## Scope and verdict

These exact-output results establish conditional software implementation savings in small, particular CPU workloads, not improved learning or proof of a novel tenfold multiplier. The two fresh-author confirmations establish the same-input equivalence and timing comparisons; repeating those assessment panels does not create an independent new population. All full cold comparisons charge measured common acquisition, preparation, startup, fitting, selection and scoring. The experiment costs, including search, failures, replay, and validation, are separate from the per-job savings. No GPU, long-training, or frontier-scale extrapolation is supported.

R58–R60 and the broader R61–R62 learning claims remain rejected. Preserving both positives and negatives is essential; no novel validated learning algorithm or tenfold improvement has been found. This public status includes no executable methods, private material, or reserved data.
