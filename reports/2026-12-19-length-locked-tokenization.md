# Fixed-length retokenization: too few useful edits to advance

**December 19, 2026.** This is a training-data-only preprocessing screen, not a language-model result. The proposal changes where a byte-pair encoding splits a span, while holding the vocabulary, raw bytes, window length, and token count fixed. The paired control draws alternatives at the same locations and rate without the byte-entropy weighting.

We froze a 1,024-entry vocabulary protocol, fixed edit rate and advancement thresholds before running it on the three public-domain Wells training books. Only 1,832 of 83,415 non-overlapping neighborhoods (2.196%) had at least two legal alternatives.

| Preregistered test | Observed | Threshold |
|---|---:|---:|
| Target slots edited in each arm, overall | 0.2580% | At least 1% |
| Target slots edited in each book | 0.246%–0.267% | At least 0.5% per book |
| Paired edits choosing a different alternative | 7.13% | At least 10% |

The two arms differed in just 0.0251% of all target slots. Preprocessing was inexpensive (4.57 seconds total wall time and 0.34 CPU seconds added by the entropy calculation), so the blocker was coverage and actual choice separation, not compute cost.

An independent implementation checked all 24 book/seed receipts, exactly rebuilt the vocabulary and deterministic preprocessing outputs, and confirmed that every edited stream decoded to the same bytes with the same window shapes. It opened only the three training books. We did not train or evaluate a model, change the frozen gate, or inspect held-out material.

**Decision: do not advance these settings to model training.** This does not rule out other tokenization augmentation strategies.
