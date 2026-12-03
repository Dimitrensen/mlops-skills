---
name: feature-engineering
description: Builds train/serve-consistent features; a feature store only when reuse requires it. Use this whenever the user mentions encodings, sklearn Pipelines, point-in-time joins, or training-serving feature mismatch. For model fitting use `model-training`.
license: MIT
---

# Feature engineering

Features are a transform with a clock. If serving cannot run the same
transform at the same point in time, the model in production is a
different model from the one you evaluated.

**The serving transform is the training transform.**

## When to use

- Encodings, scalers, aggregations, sklearn Pipelines.
- Point-in-time joins and time-travel feature tables.
- Training-serving feature mismatch.
- A question about whether you need a feature store.

## 1. Fit on train, persist the transform

Encoders, imputers, and scalers fit on the training split only. Persist
the fitted object **with the model**, as one artifact:

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

features = ColumnTransformer(
    [
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ("num", "passthrough", numeric),
    ]
)
pipe = Pipeline([("features", features), ("model", estimator)])
pipe.fit(X_train, y_train)
```

Serving loads `pipe`, not a re-implemented `encode()` in the API
process. Re-implementing is how unknown categories and column order
drift.

## 2. Point-in-time joins

For each training row, features are values knowable at prediction
time. Aggregates ("spend in the last 7 days") cut off at that
timestamp. Label-derived columns stay out.

A leaky join looks like a 0.98 AUC and a dead production model. If
the team cannot explain the cutoff, stop and draw the timeline
before adding columns.

## 3. A feature store is a reuse tool

Add a feature store (Feast or the platform equivalent) when **two or
more** training jobs or services need the same online features with
the same point-in-time contract. One model with a sklearn Pipeline
does not need a store. The store earns its ops cost when reuse and
online freshness are real.

When you do add one:

- offline store produces training snapshots
- online store serves the same entities at request time
- materialization is a pipeline, with its own validation

## 4. Catch training-serving skew on features

After table-level checks in
[data-validation](../data-validation/SKILL.md), compare a batch of
production feature vectors to the training feature vectors: column
set, dtypes, category coverage, numeric ranges. A new category that
`handle_unknown="ignore"` swallows is a silent quality drop; log it.

Ship the transform version (git SHA or artifact URI) as a tag on the
tracking run so [model-registry](../model-registry/SKILL.md) lineage
can name it.

## Related skills

Upstream: [data-validation](../data-validation/SKILL.md).
Downstream: [model-training](../model-training/SKILL.md).
See also: [model-serving](../model-serving/SKILL.md) loads this
transform, [experiment-tracking](../experiment-tracking/SKILL.md)
records its version.
