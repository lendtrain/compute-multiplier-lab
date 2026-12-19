# A one-time attention basis change for AdamW

**No-go.** The learned basis gave a **0.000370 nats/byte** advantage over the strongest matched control, below the frozen **0.001** threshold. This was a dry single-update test on public training text, not evidence of faster convergence or better model quality.

## What we tested

At an ordinary AdamW checkpoint, rotate each attention head's value projection and apply its inverse to the paired output projection. The whole model's predictions are unchanged at installation. The shared basis came from gradient covariance during the common training history. Rather than treating Adam's diagonal second-moment statistics as a rotatable tensor, replay all actual logged gradients in each candidate coordinate system, at the same optimizer age. No candidate optimization trajectory was run.

Controls included the original basis, random orthogonal bases, a scoped scalar balancing control, a basis from checkpoint weight Gram matrices and value/output-only learning-rate variations. The main comparison mapped updates back to a common coordinate system and matched each head's value/output data-update norm so a larger update could not win on size alone. Decay and unrelated updates were kept fixed. Three seeds ran 48 ordinary warm-up steps each. Subsequent donor and witness windows came from the training source rather than an evaluation set, with verified within-seed rejection of sampled overlaps with preceding roles.

## Result and accounting

Across 36 paired witnesses, the candidate won 31 and averaged 2.8184209 nats/byte versus 2.8187906 for the checkpoint weight-Gram control; its mean gain was positive for all three seeds but did not clear the absolute margin. Its fresh donor off-diagonal fraction fell to 0.251 from 0.698 in the original basis and 0.691 for random rotations. Reducing that statistic did not justify a training trial.

The one-time capture, fit, replay and installation cost was approximately 0.46% of a projected 192-step continuation budget. Dry steady-step timing was approximately 1.002 times ordinary AdamW. At the measured costs, an 8% total reduction would require about 20 fewer continuation steps at equal quality. That requirement is a projection, not a measured improvement. Independent reconstruction matched all 216 batch hashes and reproduced all 144 dry losses in one seed within 4e-8 nats/byte. Double-precision equivalence checks had a maximum logit difference below 9e-15. No held-out data was accessed.

This is a limited test of installing a joint, once-learned attention value/output basis and replaying optimizer moments. [Gradient-basis optimization](https://arxiv.org/abs/2409.11321), [function-preserving attention balancing](https://arxiv.org/html/2508.16676v1#S4), and [Adam's dependence on basis](https://arxiv.org/html/2608.05136v1) are established prior work.
