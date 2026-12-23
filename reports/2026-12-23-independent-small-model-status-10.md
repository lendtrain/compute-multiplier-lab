# Independent small-model research status 10 — December 23, 2026

This is a factual progress summary of the separate, user-started research session, not a new experiment by the publisher. It covers completed and reviewed rounds R74–R148, with the most consequential fresh-data tests identified below. No frontier-scale result or new general training algorithm has been established. Times are charged end to end unless explicitly labeled otherwise; lower bits per byte (BPB) is better.

## Fresh-data evidence

|Round|Comparison|Measured outcome|Limit|
|---|---|---|---|
|R132|Small hybrid vs prior packed hybrid, four fresh authors, eight paired draws|22.95–23.44% lower elapsed time; 38.09–38.45% lower CPU time; BPB 2.306681 → 2.300440|Larger model with the same preprocessing scored 2.297692; not a win against strongest-quality control.|
|R141|Fresh four-author replication of historical R138 comparison, eight paired draws|31–32% lower fully charged elapsed time (1.45–1.47×); BPB 2.272425 → 2.266939–2.266951; training-only 2.93–2.96×|Against already-grouped control, elapsed savings only 4.28–5.66%; equally revised packed control scored 2.261895.|
|R142|Exact implementation comparison, same parameters, losses, targets and traces|1.51–1.76% lower elapsed in main orders; six balanced blocks: 12.159 → 11.554 seconds per eight fits (4.97%); training-only 16.14%|Implementation speedup, not better model quality or a new learning algorithm.|

R132 used 34,816 distinct held-out windows, with no exact overlaps against 3,430,642 training offsets; 288 fits were evaluated in two orders. R141 independently scored 400 archives and 8,288 arrays, and checked 65,536 raw target bytes per model with no exact or case/whitespace-normalized 32-byte matches to the training text. Its full research campaign including acquisition and review cost 371.95 CPU seconds / 388.10 elapsed seconds.

## Other completed checks

- R74–R88: several exact or repeat-use timings improved; full cold cost was much smaller, and shorter training or stronger quality controls failed. The R86–R87 preparation changes reduced cold elapsed roughly 3–4% under the tested conditions. R88's neural-only timing did not preserve quality.
- R89–R116: stronger count-only and exact controls substantially reduced apparent gains. R93 improved repeat-use elapsed by about 6.3% but not cold cost; R98 and R100 showed substantial fit/reuse effects that collapsed under full costs or stronger model comparisons. R106–R109 and R113 showed limited comparison-specific speed effects, not robust compute-to-quality wins. Remaining screens rejected or inconclusive.
- R117–R131: small hybrid and exact implementation comparisons improved selected baselines; stronger non-neural or revised packed controls frequently won. R122, R126 tested fresh authors. R125 and R128 showed exact implementation improvements without establishing superior architecture quality. The earlier R130 historical saving did not beat the larger same-preparation control.
- R133–R140: historical panels only. Multiple quality/timing gates failed. R137's initial timing claim was withdrawn after width-matched controls in R139. R138's original-baseline historical result was tested independently on fresh text in R141. R140 found limited identical-output implementation savings, not a new training result.
- R143: training 6.56% faster, resident 5.63% faster, CPU 3.17% lower, but total elapsed 2.61% higher; the costly setup observation was retained. R144 lost to a simpler comparison. R145's 27.41–32.30% cold saving versus weaker plain softmax did not beat the older grouped model on any paired draw.
- R146: screening latency improved substantially (176–212 ms to 11–12 ms), unchanged decoder and losses, but full elapsed did not pass both orders. R147 saved 1.79–2.65% versus plain while stronger same-memory and simpler alternatives had lower held-out loss. R148 removed 29.005% of training queries; paid elapsed fell just 0.30–1.14% and quality worsened on all eight paired draws in both panels (2.578966 → 2.583973). These are rejected as general efficiency claims.

## Interpretation

The strongest replicated result is the narrow R141 original-baseline comparison, not a general 1.45× multiplier. Better quality from an equally revised stronger model, reduced gains against optimized comparators, and full cost accounting remain important. The external session independently replayed archived results and continued testing. As of R145 the reported cumulative incremental research charge since R89 was 13,699.90 CPU seconds and 14,240.30 elapsed seconds. This is experiment and review cost, not a model training speedup.

We are reporting measured limitations as well as positive comparisons. No raw private artifacts, implementation recipes, reserved validation data, or frontier-scale extrapolations are included in this status.
