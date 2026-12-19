# Causal half-window supervision: a faster step lost to a better-sized dense batch

**December 19, 2026.** This was a training-data-only diagnostic. The proposal assigns half-window labels in complementary pairs. The prefix path skips later computations that cannot affect its scored targets. The suffix path keeps all preceding context. With the frozen label weights, the two complementary assignments average to the full dense gradient on the same examples; individual assignments are noisy. This equality is for gradients, not optimizer trajectories.

## Results

On selected public technical-document training windows, the 86,016-parameter model used a 64-byte context and a 12-window full-batch baseline. We compared measured complete step time and conditional gradient noise against smaller full-context dense batches and other label masks.

- Versus the full dense batch, paired supervision saved **22.86% wall time**, **23.57% process CPU time**, and **29.55% counted matrix FLOPs**.
- Against the strongest dense mixture at the same measured cost, the paired estimator had **2.70× as much conditional gradient variance** (2.80× on trunk parameters and 2.63× at the readout). The matched dense comparator mixes nine- and eleven-window full-context batches. The candidate failed the frozen variance gates.
- At the same number of scored targets, pairing had 0.770× the variance of a six-window dense batch, but its median wall time was 23.34 ms versus 15.20 ms. This is why label count alone is not a fair cost match.

An independent reviewer traced exact matrix shapes and checked analytic conditional variances, 81 timing measurements, full masked-gradient parity, and the dense cost frontier. The 96 ordinary training updates only generated snapshots; no model learned using the candidate and no held-out data was opened.

**Decision: do not advance.** Faster than an oversized baseline is not evidence of better progress per unit of time. This diagnostic measured gradient variance, not convergence or final model quality.
