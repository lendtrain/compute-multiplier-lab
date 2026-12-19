# Can a small natural-text benchmark detect published Transformer depth stacking?

This is a negative **calibration result**, not a new training algorithm. We applied the published [Transformer depth-stacking operator (Du et al., NeurIPS 2024)](https://arxiv.org/html/2405.15319v1) to an 89,088-parameter causal byte model. The two trained blocks A and B become four independent blocks initialized A,B,A,B. We restarted AdamW and the target learning-rate schedule. The final stacked and dense networks have the same four blocks, 64-byte context and inference cost. See [protocol.md](protocol.md) for registered settings and deviations from the paper.

We trained on three whole public-domain H. G. Wells novels, used a fourth for learning-rate selection, and scored next-byte loss on the fifth, *The Time Machine*. Exact editions, public source links, raw SHA-256 checksums and roles are in [public_sources.json](public_sources.json). No book text, model weights, private training data or result transcripts are distributed.

## Result

Held-out cross-entropy is in nats per byte; lower is better. Eight paired seeds per row.

| All-in allowance | No-search dense | No-search stack | Tuned dense | Tuned stack |
|---:|---:|---:|---:|---:|
| 888 full-update equivalents | 2.28425 | 2.26641 | 2.36547 | 2.35988 |
| 1,000 full-update equivalents | 2.23079 | 2.23008 | 2.33827 | 2.34330 |

At the larger matched allowance the no-search gain was **0.00071** nats per byte, with a simultaneous 95% interval of **−0.05850 to +0.05991** (dense minus stack). The tuned gain was **−0.00503** (interval **−0.02768 to +0.01762**). Stacking at roughly 11.1% lower charged compute did not establish equal quality. Both predeclared checks failed. The experiment does not establish that this setup detects the published advantage and does not refute the paper's larger-scale results.

The recorded means, four confidence intervals, all 64 final-fit rows, and six calibration rows are in [verified_results.json](verified_results.json). Exact dense operation counts are separate from fixed pointwise, score, and copy/reset allowances. Each final deployment pays for early training and its own final evaluation; tuned deployments are charged all three calibration fits. The physical study ledger charges each shared calibration once. An independent numerical implementation replayed eight fits (worst domain loss difference 7.18 × 10⁻⁹) and checked all 70 ledgers and four paired comparisons. The confidence intervals reflect seed variation for one screened book, not uncertainty across multiple authors.

## Reproduce

Use a disposable copy of the directory, not a working tree where generated data could be accidentally committed. Tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Obtain the five exact public UTF-8 editions, not a current unpinned download. These commands fetch the pinned URLs, check byte counts/SHA-256, and stop on an unexpected version:

~~~sh
python -m pip install -r requirements.txt
python books.py stage --output data
python books.py check --output data

export WELLS_CORPUS="$PWD/data"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python stack_run.py freeze
python stack_run.py run
python verify_run.py
~~~

If HTTPS is unavailable but the five exact public editions are local, replace the staging command with python books.py stage --output data --from-dir /path/to/public-editions. The verifier checks all source/score window fingerprints, exact charged compute, calibrated rates, per-seed losses, and both decisions. Floating-point results on other builds may differ; the verifier reports a mismatch rather than silently accepting numerical drift. For a shorter check, after freezing and obtaining calibration.json from a completed local run, use python stack_run.py one --mode stack_fixed --budget 1000 --seed 532301 and pass its JSON output file to python verify_run.py --one FILE.

## Attribution and distribution

The NumPy implementation in this snapshot was written for this study; it does not vendor the paper authors' [Apache-licensed implementation](https://github.com/tongxuluo/prts) or NumPy/SciPy source. Those dependencies are installed separately under their own licenses. The book editions are identified by Project Gutenberg as public domain in the United States. This repository links to public source editions and records fingerprints only; it does not copy their text, trademark notices or headers. See [Project Gutenberg's copyright and license guidance](https://www.gutenberg.org/policy/license.html) for other jurisdictions and redistribution. This snapshot does not add a software license grant.

