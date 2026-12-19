# Exact zero-tile reuse in a trained ReLU² decoder

**No-go.** The trained model had **84.55% inactive individual feed-forward preactivations**, but only enough fully inactive channel tiles for **10.96% ideal matrix-arithmetic savings** at a 16-token tile width. That missed the frozen **15%** entry threshold before any implementation work. No speedup was measured.

## Setup

We used the author's [trained width-128 dense checkpoint](https://huggingface.co/euclidstellar/tinystories-1bit-llm/blob/8e5bbae738e49d019bdd8da9c187e7d4b9e4df4e/fp16_d128.pt), eight layers, eight attention heads, a 512-wide ReLU² feed-forward block and a 4,096-token vocabulary. Despite the repository name, this is the [dense comparison arm](https://github.com/EuclidStellar/1-bit-LLM/blob/7ba1af7154c2aed780da445b241ef56a244173a6/notebooks/02_train_kaggle.py#L171-L175). The [pinned architecture](https://github.com/EuclidStellar/1-bit-LLM/blob/7ba1af7154c2aed780da445b241ef56a244173a6/bitllm/model.py#L100-L143) used the full channel normalization divisor. We ran 256 disjoint 64-token windows (16,384 inputs) from the author's [training token stream](https://huggingface.co/datasets/euclidstellar/tinystories-bpe4096/blob/d1314f10fc067be859bda5c792a1faeb7aafa8ec/train-20m.bin). There was no retraining or quality evaluation.

Channel tile eligibility required nonpositive input to ReLU² at *every* token in that tile. We excluded twelve layer/channel pairs inactive over the entire sampled dataset from the conditional savings numerator, not the dense denominator. Randomly shuffling token positions separately per window and channel retained all activity marginals and tested how much natural ordering contributed.

| Tile width | Eligible conditional-zero tiles | Ideal savings, square attention ledger | Ideal savings, triangular attention ledger | Shuffled square-ledger expectation |
|---|---:|---:|---:|---:|
| 16 tokens | 1,172,117 / 4,194,304 | 10.959% | 11.286% | 9.806% |
| 32 tokens | 303,893 / 2,097,152 | 5.683% | 5.852% | 5.084% |

The ledger weights five of the six feed-forward projection products across forward and backward: the first projection must still run to reveal the mask. It includes attention and output projection in the dense denominator, excludes the costs of finding and applying masks, and is not an end-to-end runtime bound. Keeping the sample-globally inactive channels would lift the 16-token square-ledger estimate only to 11.074%. Natural ordering added 1.15 percentage points at width 16 over the shuffled expectation. Independent replay matched all 24 non-timing result fields, including the four fixed shuffle draws per width; the replay took about eight CPU seconds, for the diagnostic only.

Exact skipping for ReLU-family sparsity is established prior work ([SparseTrain](https://arxiv.org/abs/1911.10175)); [sparse ReLU² language-model training](https://arxiv.org/html/2503.16672v1) uses a different GPU sparsity pattern. This result concerns the tested checkpoint and tile sizes, not all sparse methods.
