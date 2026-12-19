# Train-only check: centered gradient sketch failed its speed gate

**December 19, 2026.** Can inexpensive estimates of MLP weight gradients preserve the useful part of a full gradient and reduce real computation? We checked this before training a model with the approximation.

Across 288 gradient contractions from 12 ordinary dense-training snapshots, we compared a sequence-centered estimate against equal-budget controls. Its expected squared error was **31.92% lower** than the strongest norm-based control, but only **2.75% lower** than grouping rows at random. The grouping-specific gate was 10%. The centered kernel took **8.27× as long** as the exact dense contraction in this single-thread NumPy test when setup, centering, sampling, and gathering were counted. The contraction used half the matrix-multiply rows; the resulting **5.33% whole-step arithmetic estimate** was not a measured training speedup.

An independent replay reproduced all 288 error records exactly without opening development or test files. Two freshly timed fixtures also favored dense multiplication. These are correlated contractions, not 288 independent experiments. The protocol was frozen locally before the run. No model was trained with the sketch, and no claims are made about language-model quality, novelty, or fused GPU kernels.

**Decision: do not advance this variant.** The expected-error improvement over norm-based sampling does not compensate for the weaker random-group comparison and the measured slowdown.

Related work: [Training Transformers with sampled matrix products](https://proceedings.neurips.cc/paper/2021/hash/eaa1da31f7991743d18dadcf5fd1336f-Abstract.html) and [discounted-compute control variates](https://arxiv.org/abs/2511.05187).
