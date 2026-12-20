# Technical-text replication stopped before final assessment

The run stopped at its prespecified reachability check. Three of four support fits were already below the fixed loss target at their first score. The target was reachable, but there was no usable measurement of when those three fits crossed it. No final comparison ran.

## What ran

- The public technical-document corpus was separate from the earlier development domain and excluded previously scored windows. No reserve data was used. The compared heads had the same number of active parameters.
- The run completed 12 tuning fits, three dense calibration anchors, and four separate support fits. The anchors locked the target at **1.95271519 nats per normalized byte** before the support check.
- Launch was 00:17:25.139 UTC on December 20 and stop was 00:20:57.710 UTC. Wrapper wall time was approximately 212.570 seconds. An independent audit recomputed the phases and verified the stop.

## Why it stopped

All four support fits scored at least 0.005 nats per normalized byte below the target by 20 seconds. However, three had already crossed at the first measurement, so their crossing times are left-censored: the run has no above-target score before the first below-target score. The remaining matched-dense fit had a crossing bracket of **(3.33166, 7.29637] seconds**.

The preregistered rule required usable crossing brackets. The run therefore exited before final assessment, including the six-pair diagnostic. No repeat run or threshold edit was made.

## What this does not show

This is a methodological stop, not a result for or against the published two-tail method. Support-run clocks alone do not establish comparative speed, development quality, or transfer across domains.

Earlier development pilot: [published two-tail learning pilot](https://github.com/lendtrain/compute-multiplier-lab/blob/5276b6de4ce163a9043da0993c96863cc52449b7/reports/2026-12-20-published-two-tail-learning-pilot.md).
