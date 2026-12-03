---
name: model-monitoring
description: Watches live quality, data/concept drift, and the retraining trigger. Use this whenever the user mentions Evidently, PSI/KS, prediction quality drop, or "accuracy in training looks fine but prod is garbage". For the retrain job use `model-training`.
license: MIT
---

# Model monitoring

Training metrics are a hypothesis. Production is the test. Monitoring
watches the live metric, the input distribution, and the point at
which the team retrains — on a schedule, or because a threshold
moved.

**Watch the live metric. Retrain on a named trigger.**

## When to use

- Evidently, PSI/KS, WhyLogs, prediction quality drop.
- "Val looks fine, prod is garbage."
- Choosing a retraining trigger or an alert.

## 1. Log predictions so you can join labels

From [model-serving](../model-serving/SKILL.md): request id, model
version, timestamp, features (or a pointer), prediction. When the
label arrives — the delay named in
[ml-solution-design](../ml-solution-design/SKILL.md) — join it.
Without that join you can watch drift, not quality.

A monitoring job (batch is enough for most teams) reads a window of
that log and writes a report artifact.

## 2. Live quality vs the design metric

Compute the **same** primary metric and protected slice the eval
gate used. If production MAE (or precision, or calibration) crosses
the threshold that would have blocked promotion, alert. That is a
model incident, not a dashboard curiosity.

"Accuracy in training looks fine but prod is garbage" is usually
one of: training-serving skew, a silent bad batch, a label delay
you ignored, or a slice that the average hid. Check skew and the
latest validation report before you retrain.

## 3. Data drift and concept drift

- **Data drift** — the input distribution moved (PSI, KS, chi-squared
  on categories). Often a broken upstream, not a "stale model".
- **Concept drift** — the mapping from input to label moved. You
  only see this once labels join.

Treat a data-drift spike as a data incident first
([data-validation](../data-validation/SKILL.md) on the live sample).
Retrain when concept drift, or a sustained quality drop, is real.

Evidently (or the platform monitor) is one way to compute these
reports. The numbers matter; the library does not.

## 4. The retraining trigger is a named threshold

Write it down:

- quality metric worse than X for N windows, or
- calendar (weekly, after each month's snapshot), or
- a data-volume trigger (N new labeled rows)

The trigger **opens a pipeline run**
([ml-pipelines](../ml-pipelines/SKILL.md) →
[model-training](../model-training/SKILL.md)). It does not swap
production on its own. The new candidate still passes the registry
gate.

## 5. Alert, then a person (or a gated agent)

Page on quality below the gate, on a missing prediction log, on a
serving error budget. Do not page on every PSI tick. The runbook
is: read the report, classify (data vs model vs serving), then
either fix upstream or start a retrain.

## Related skills

Upstream: [model-serving](../model-serving/SKILL.md).
Downstream: [model-training](../model-training/SKILL.md) via the
retrain trigger.
See also: [data-validation](../data-validation/SKILL.md) for live
schema/drift at the table,
[ml-solution-design](../ml-solution-design/SKILL.md) for the metric
you are watching.
