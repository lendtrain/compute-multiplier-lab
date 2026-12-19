# Residual initialization: conditioning signal did not clear the controls

**December 19, 2026.** This is a forward-only feasibility test using training text, not a training or held-out evaluation. The candidate rotated the existing output matrix of each MLP once at initialization. The rotation paired high-variance directions from one residual branch with low-variance directions in the other, using calibration examples. It preserved the weight singular values and fixed-input branch output norms up to floating-point rounding and did not change the deployed architecture or its kernels.

We measured normalized effective rank of the actual combined residual update on separate fresh training probes. Eight paired seeds used disjoint fit, selection, and probe spans within each seed. We froze the controls, stability checks, and cost caps before running: scale-tuned Gaussian, semi-orthogonal, and same-basis random pairing, plus a fixed-scale comparison with the same-basis random control. The gate required a practical positive difference with simultaneous confidence support across the controls.

| Reverse minus comparison | Rank-fraction gain | Simultaneous 95% interval |
|---|---:|---:|
| Fixed-scale same-basis random pairing | +0.03329 | +0.02092 to +0.04565 |
| Tuned Gaussian | +0.09911 | +0.04607 to +0.15217 |
| Tuned semi-orthogonal | +0.03343 | −0.00741 to +0.07426 |
| Tuned same-basis random pairing | +0.02393 | −0.01573 to +0.06359 |

Stability and setup-cost checks passed. The candidate used 6.88 reference update-equivalents of charged setup, with 0.196 seconds median setup in the specified timing scope. The actual residual covariance also contains cross-branch terms, so minimizing the marginal covariance surrogate is not proof of a useful trained-model effect.

An independently coded forward replay reproduced all 160 compared settings within floating-point tolerance. We did not train any model or use held-out data. **Decision: do not advance this variant to training.** It cleared a restricted mechanism comparison but not the stronger prespecified controls.

Related work: [Layer-sequential unit-variance initialization](https://arxiv.org/abs/1511.06422) and [signal propagation in Transformers](https://arxiv.org/abs/2206.03126). We make no novelty claim for data-conditioned or orthogonal initialization.
