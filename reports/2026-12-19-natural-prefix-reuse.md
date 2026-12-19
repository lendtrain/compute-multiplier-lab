# Exact prefix reuse in raw-text pretraining: a coverage screen

**Result:** No microbatch in either schedule contained a reusable prefix of at least eight tokens. A separate implementation confirmed the result across 51,959 windows, 212 optimizer update rosters and 1,632 microbatches (eight phases each at 64 and 256 tokens). This is zero reuse at the prespecified eligibility threshold, not zero overlap at shorter lengths.

## Design

Three public-domain H. G. Wells training books, a fixed 1,024-token byte BPE, and eight prespecified block offsets. Each phase used nonoverlapping next-token windows without synthetic prefix tokens, padding or templates. There were 5,211–5,220 windows per phase at 64 tokens and 1,273–1,284 at 256. The matched and random schedules had the same 256-example update rosters and the same count of windows per book in every microbatch of up to 32. The matcher looked for different-book pairs across an entire optimizer update and could move examples by swaps within a book. Both schedules could reuse eligible prefixes within a microbatch; neither found any, even when same-book prefix reuse was counted.

## Ceiling and cost

The modeled arithmetic denominator counts all original token positions and causal query–key pairs, weighted by the projection, feedforward, output-head and attention multiply-adds of a four-layer, width-128 decoder with width-512 feedforward layers and a 1,024-token vocabulary. Only repeated prefix work is credited. This is not a measurement of full training-step speed. An intentionally infeasible oracle grouped all windows in each phase, ignoring book and batch boundaries. At the eight-token cutoff, its best single-phase savings were **0.01163%** at 64 tokens and **0.00270%** at 256 tokens. The oracle had 11 and 2 attachments respectively when summed across phases, all within books; those are not counts of distinct passages. It had no overlaps of at least 16 tokens. Zero of eight phases passed at each context length (frozen gates: 5% absolute savings and 2 percentage points better than random).

Matching and plan preparation took a median 11.9 ms and 4.0 ms of CPU time per phase, respectively, and saved no modeled work in the actual batches. The full screen consumed 1.14 CPU seconds and 36.65 MiB of peak memory. No model training, quality evaluation or held-out scoring took place. The independent check rebuilt the token streams and rosters and used prefix-depth histograms rather than the original adjacent-prefix calculation.

## Interpretation

[Tree Training](https://arxiv.org/html/2511.00413v5) and [PrefixFlow](https://arxiv.org/abs/2606.01143v4) already describe differentiable prefix reuse. The question here was whether ordinary raw-text batches yield enough eligible repeats under this tokenizer and sampling scheme. They didn't. This says nothing about fine-tuning and reinforcement learning workloads that deliberately reuse long prompts.
