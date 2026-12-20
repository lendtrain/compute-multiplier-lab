# Within-window backreference coverage on public training text

An optimistic exact-match screen found too few repeated spans to justify a codec fit or timing run on these windows. Charging two tokens per eight-token backreference, the maximum net token removal was about 0.10% at T128 and 0.39% at T256.

## Screen

- Used the frozen tokenizer and 216 existing disjoint public Wells training windows: 144 of length T128 and 72 of length T256, giving 18,432 target tokens per shape.
- A candidate reference replaces an exact eight-token match with two charged tokens. Its entire source span has to be visible earlier in the same window; position zero is visible. Target starts are eligible through T−7. No source–target overlap or cross-window reference is allowed.
- The independent audit rebuilt token hashes and window rosters and recomputed literal matching and maximum disjoint target coverage by dynamic programming.

| Count or fraction | T128 | T256 |
|---|---:|---:|
| Eligible target starts | 6 | 35 |
| Target-token union before disjoint selection | 27 | 119 |
| Maximum disjoint target spans | 3 | 12 |
| Eligible disjoint target tokens | 24 (0.130208%) | 96 (0.520833%) |
| Optimistic net token removal | 18 (0.097656%) | 72 (0.390625%) |
| Prospective eligible coverage gate | 20.59% | 19.72% |

Both shapes missed the prospective coverage gate under a 1%-of-episode setup charge and static equal-byte assumptions. The token-removal bound does not charge additional pointer or escape overhead, vocabulary effects, or the loss of reference sources after earlier replacements. It is specific to this rule, tokenizer, and window sample.

[Lossless Token Sequence Compression via Meta-Tokens](https://arxiv.org/abs/2506.00307) establishes related prior work. Its prompt-compression figures do not establish a training speedup here. This diagnostic did not fit a codec or measure runtime or learning quality. It makes no novelty claim or general claim about other corpora and encodings.
