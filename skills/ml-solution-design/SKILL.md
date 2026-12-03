---
name: ml-solution-design
description: Turns an ML request into a scoped problem, data needs, success metrics, and a deploy path. Use this whenever the user is choosing an architecture, writing an ML design doc, or asking "should we even train a model". For pipeline DAGs use `ml-pipelines`.
license: MIT
---

# ML solution design

An ML request is a decision to automate: who acts, on what input, with what
cost of being wrong. A stack (framework, orchestrator, serving layer) is a
later choice. Design the problem first so training has a metric, a data
contract, and a place the artifact will live.

**Name the metric, the data, and the serving path before you name a model.**

## When to use

- The user is writing an ML design doc or choosing an architecture.
- The question is whether a model is warranted at all.
- Online vs batch, latency, or freshness is undecided.
- Two teams disagree on "done" because no metric was named.

## 1. Restate the decision

Write one sentence: *the system will [action] for each [unit] so that
[outcome].* The unit of prediction (user, claim, image, minute of a
sensor) is the grain of the dataset. If that sentence needs two models,
split the design.

## 2. Decide whether ML is warranted

A heuristic, a rule, or a lookup often beats a first model. Train when
the mapping from input to action is unstable, high-dimensional, or
expensive to maintain as rules. If a threshold on one column solves it,
stop here and say so.

## 3. Name data, label, and delay

- **Label** — the thing the model is supposed to predict, and who
  produces it today.
- **Delay** — how long after the prediction the label arrives. That
  delay is the monitoring lag.
- **Sources** — systems of record, volume, PII, and whether a
  point-in-time snapshot exists. Hand the sources to
  [data-ingestion](../data-ingestion/SKILL.md).

If the label does not exist, the project is a data project first.

## 4. Name the serving constraint

| Constraint | Implication |
| ---------- | ----------- |
| Latency under ~100ms | Online endpoint, features ready at request time |
| Minutes to hours | Batch score, write a table, downstream jobs consume it |
| Freshness of features | Feature pipeline cadence; maybe a store |

The serving path is part of the design. A model that cannot be served
under the constraint is a failed design, not a serving ticket later.

## 5. Name success, and the slice that must not fail

Pick one primary metric that matches the decision (precision at a
recall target, calibration, dollars saved). Add one slice the average
must not hide (a region, a rare class, a high-cost error). That pair
is the eval gate in [model-registry](../model-registry/SKILL.md) and
the alert in [model-monitoring](../model-monitoring/SKILL.md).

## 6. Write a one-page design

Ship a short doc, not a slide:

1. Decision and unit of prediction
2. Data sources, label, delay
3. Metric and protected slice
4. Serving path (online or batch) and rollback
5. What "not ML" looks like, so the team can still stop

Hand the DAG shape to [ml-pipelines](../ml-pipelines/SKILL.md). Hand
supply-chain and PII notes to [ml-secops](../ml-secops/SKILL.md).

## Related skills

Upstream of the whole chain. Downstream:
[data-ingestion](../data-ingestion/SKILL.md),
[ml-pipelines](../ml-pipelines/SKILL.md).
See also: [model-serving](../model-serving/SKILL.md) for the deploy
path you just named.
