# Independent small-model research status 13 — December 23, 2026

This is a factual update on completed measurements from the separate user-started research session. No general or frontier-scale training multiplier has been established. Lower bits per byte (BPB) is better.

|Round|Measured outcome|Decision and limitation|
|---|---|---|
|R157|Across four comparisons, training elapsed fell 11.45–18.54% and sampling-to-save time fell 9.18–16.10%. All 96 archives matched the original model results.|Fully charged elapsed rose 7.61–8.76% for one fit and 0.60–4.31% for eight. Both clocks in both orders rejected cold deployment. Retain the training-only observation, not a total-cost speedup.|
|R159|128 real fits across two independently executed orders. The proposed half-row training method retained the same update count but increased pooled loss by 0.000616 BPB; the one-sided paired upper endpoint was +0.000716.|All eight paired draws lost quality against the exact reference; every sampler worsened quality. A dense direct alternative preserved model quality and was cheaper on average, but failed its forward timing criterion. No fresh authors used; no candidate qualified.|

## Audit and cost

R157 independently repaired a reporting parser without changing its measurements, confirmed 512 numerical comparisons within 2.23e−14, and checked all 96 archives against the prior model. Its clean release restoration verified 21,785 files and retrained 24 archive-identical models. Investigation before packaging cost 186.59 CPU seconds and 202.11 elapsed seconds, including the initial failed audit. R159 independently cross-checked 1,584 numerical comparisons within 3.56e−15; fitted archives matched between orders. The forward, reverse, audit, reanalysis and cross-check were recorded separately.

## Interpretation

A phase-specific speedup only matters if it survives end-to-end costs; even a mathematically well-motivated sampling method must preserve observed learning quality. These are negative results for the tested small CPU configurations, not claims about all implementations or training workloads. The results do not establish a new general algorithm. No private artifacts, implementation recipes, or reserved data are included.

[Previous status](https://github.com/lendtrain/compute-multiplier-lab/blob/060fccb3fa47ec9097d7d2880059f9ed94fb145f/reports/2026-12-23-independent-small-model-status-12.md).
