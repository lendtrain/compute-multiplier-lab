# Paired output-row sampling: timed training pilot

**No-go.** Paired output-row sampling processed **22.7% more training text** in the same wall-time budget, but the strongest exact dense comparator still scored slightly better. The dry variance result did not translate to a training advantage in this test.

## Design and budget

Single-thread CPU, four paired initialization seeds, the same tied-output causal decoder and full context for all arms. We compared paired output-row sampling and simpler lexical pairing at batch eight against exact dense losses at batches six, seven and eight. The smaller exact six-window batch was balanced two per training book; losses at sizes seven and eight were source-weighted to the same objective with the fixed original denominator. Thirty development fits tuned candidate and comparators separately. All selected the same learning rate (.0045). Two separate dense development anchors set a target of 1.942 nats per normalized byte before test scoring. Twenty final fits had an 18-second cap for updates and scoring. This is a known public Wells benchmark, with training, development and test texts disjoint for this experiment, not fresh confirmation. The sealed reserve was not accessed.

| Mean test loss at the common 18-second cap | Nats per normalized byte |
| --- | ---: |
| Paired output-row sampling | 1.748423 |
| Strongest exact dense control, batch six | **1.746701** |
| Exact dense, batch eight | 1.754139 |
| Simpler lexical pairing, batch eight | 1.752895 |

Paired output-row sampling won one of four comparisons against exact batch six and was **0.001722 nats per byte worse** on average. It scored lower than exact batch eight in all four pairs, but this was not a win against the best exact control. Terminal scores were completed between 17.309 and 17.572 seconds. Both the candidate and exact batch six reached the registered target by the first six-second check in every seed, so the trial could not distinguish their time to that target.

At an identical training prefix of 504 input windows, the candidate arrived sooner (11.56 vs 14.40 seconds on average), but exact batch six scored better in all four pairs (1.768793 vs 1.782922 nats per byte). At the shared time cap, the candidate processed an average of 220,484 normalized bytes versus 179,733, and evaluated the exact output loss on about 25% fewer rows in total, even with greater exposure to input text. More processed data was real; better learning at fixed time was not demonstrated.

Preparation, calibration, target anchors, final training and readbacks consumed **581.70 wall seconds** (513.53 process-CPU seconds). Independent audit rebuilt the five-source tokenizer and held-out window rosters, checked the freeze/target ordering and all 52 fit clocks, and reconciled 2,844 update records and outcome aggregation. It did not rerun model training or conduct a new confirmation. We did not retune after the failed gates. The preceding [dry screen](2026-12-19-paired-output-row-sampling.md) measured raw-gradient noise under a different, untuned frozen-weight setup, not learning to a target.
