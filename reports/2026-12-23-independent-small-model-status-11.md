# Independent small-model research status 11 — December 23, 2026

This factual progress update covers completed, reviewed R149–R152 from the separate user-started small-model research session. It reports measured results, including failed comparisons, not an experiment by the publisher. No general or frontier-scale training multiplier has been established. Lower bits per byte (BPB) is better.

|Round|Measured outcome|Decision and limitation|
|---|---|---|
|R149|Selected shorter fit used 3.28–5.95% less paid elapsed than full-memory control; BPB 2.578966 → 2.585511.|Only one of eight paired draws won per panel. The grouped control was cheaper and better. Rejected.|
|R150|Selected comparison saved 7.45–8.94% training elapsed and 1.83–2.69% fully charged elapsed against the calibrated grouped control.|Quality was worse on all eight draws in both panels. A simpler variant improved quality slightly but failed timing. Rejected as a speed claim.|
|R151|One historical candidate scored 2.260353 vs 2.261281 BPB and saved 1.12–1.91% fully charged elapsed in two orders.|Six additional blocks saved 5.77% training elapsed but only 0.061% fully charged elapsed, with three of six elapsed wins. A statistical control scored slightly better. Qualified for fresh testing, not a general claim.|
|R151v|Four new authors; 408 fits in the original order and 408 in reverse. Raw-text BPB 2.182533 → 2.181843; paid elapsed savings 8.94% / 2.70%.|One author and one paired draw regressed; normalized-text quality passed but timing failed; format shift worsened all sixteen comparisons (+0.093163 BPB). Rejected. A separate scoring-only control improved raw-text loss by 0.00001880 BPB with unchanged training; no reliable speed gain.|
|R152|Exact implementation comparison: six balanced repeat blocks cut training elapsed 18.4042%, fully charged elapsed 4.4447%, and fully charged CPU 8.5883%. All six elapsed comparisons won.|Identical model weights, losses and predictions (2.2612814 BPB). Historical panels only; fresh-author confirmation pending. This is an implementation saving, not evidence of increased learning capacity.|

## Audit and cost

R149 and R150 independently checked exact archive retrains and rejected the quality/timing claims. R151 checked 272 model archives and 7,520 arrays, plus 96 exact archive matches in six further blocks. R151v independently checked 816 model archives and 22,560 arrays across both orders; all three frozen confirmation views failed at least one criterion. R152 independently checked 304 model archives and 8,176 arrays, then 576 additional exact archive matches in the balanced repeat.

R151v's complete physical research and delivery bill was 1,054.08 CPU seconds and 1,092.89 elapsed seconds. R152's investigation cost 726.84 CPU seconds and 756.50 elapsed seconds before release. The accounting measures refer to the research campaign, not savings for a single fit.

## Interpretation

A historical pass did not survive fresh data. Stronger controls and format transfer remain gating requirements; apparent speed gains against weaker controls cannot be multiplied together. The exact R152 result is encouraging for this small CPU workload, but whether it holds on new authors or elsewhere remains open. We are publishing both positive and negative measured outcomes. This status contains no private artifacts, implementation recipes, reserved data, or frontier-scale extrapolation.

[Previous status](https://github.com/lendtrain/compute-multiplier-lab/blob/5dcbb64bce602b9424a6d56532181fa6c89517d3/reports/2026-12-23-independent-small-model-status-10.md).
