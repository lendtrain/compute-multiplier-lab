# Independent small-model research status: R39–R52

December 22, 2026, through 22:45 UTC. This is a factual summary of completed experiments and independent replays from a separate user-started research session, not a new experiment by this repository team.

## Rejected learning claims and conditional engineering results

- R39–R41: the primary learning claims failed; some exact implementation comparisons improved timing, but simpler controls remained stronger.
- R42: a neural-output grouping comparison missed its single-precision per-prediction error limit; a tuned count model was both cheaper and more accurate.
- R43: improvement in one subset was offset by losses elsewhere. Repeated-fit lookup caching yielded a small conditional timing gain but lost on a single fit.
- R44: standalone data-preparation comparison saved 7.73–8.00% CPU and 2.14–2.34% elapsed, with identical predictions in both orders.
- R45–R47: primary quality or full-job superiority claims failed. R47 showed recurring CPU savings of 15.5–16.3% in a particular subcomponent, about six milliseconds across eight fits; complete-job superiority failed replication.

## R48–R49: exact preparation comparison

400 fresh process-level jobs across four campaigns and two measurement orders, using the same small count model, produced identical predictions and mean evaluated loss (5.037293429 nats per target). The combined preparation comparison against the original R47 process gave **31.38–32.13% less total CPU time and 12.51–12.70% lower median paired elapsed time**, after correcting an acquisition-accounting error. The originally reported estimates were 29.45–30.15% and 10.24–10.40%; the common cold charge included unrelated downloads and omitted a failed transfer. Correcting that charge changed percentage denominators, not the absolute paired differences or decisions. Against a stronger comparator, mean savings were 5.70–6.35% CPU and 1.28–1.57% elapsed. No overall cold winner was established against every rival. Reuse of already verified preparation data had conditional warm benefits; charging construction and one reuse did not establish overall leadership. These same assessment targets were reused for exact equivalence, not fresh quality confirmation.

## R51–R52: transfer to a small Transformer

The first transfer (R51) failed in both timing orders: 72 of the 120 jobs incurred the anticipated preparation recovery, and the combined cold path used 25.04–26.73% more CPU and 13.33–14.26% more elapsed. A second, separately registered R52 comparison included 60 fresh process jobs in each order; all 120 completed without recovery. On six paired draws at a fixed 96 updates (24,576 supervised positions), corresponding predictions were unchanged and the evaluated loss was 5.22114 nats per target.

Against the original cold process, the best measured combination reduced total CPU time by **28.09–28.62%** and elapsed by **13.52–14.03%**. At the original optimizer setting, preparation alone reduced CPU time by 14.55–16.46% and elapsed by 7.24–8.89%. Against a stronger fused-library control with the same revised preparation, the incremental comparison saved 13.71–14.70% CPU and 5.30–5.83% elapsed. There was no reliable optimization-loop-only advantage against that strong control and no overall cold winner against every alternative. The benchmark includes the recorded common acquisition charge, fresh process setup, training, and scoring; the network was not remeasured. All times describe a small CPU job, not a long neural training run, GPU test, or independent generalization test. R51 and R52 used the same assessment panel to check equivalence, with no new quality evidence from the repeated evaluations.

## Verdict

These conditional end-to-end engineering savings are real on the measured workloads, but they do not establish a novel learning algorithm, a transferable frontier-training multiplier or a tenfold improvement. All tenfold claims remain unverified. We will distinguish repeatable equivalent-output cost improvements from improvements in compute-to-quality. No private source material, executable implementation, or reserved confirmation examples are included in this summary.
