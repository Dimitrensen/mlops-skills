---
name: data-validation
description: Catches schema, leakage, nulls, and contract breaks before they become a model. Use this whenever the user mentions data quality, Great Expectations/Pandera, training-serving skew at the table, or a silent bad batch. For feature transforms use `feature-engineering`.
license: MIT
---

# Data validation

A silent schema change is a model incident. Validation is a gate on
the snapshot: the contract passes, or the pipeline stops before
features and training spend the rest of the day on garbage.

**Fail the batch at the contract. Do not hope the model will notice.**

## When to use

- Data quality, Great Expectations, Pandera, or a data contract.
- A silent bad batch, a new null column, a type change.
- Training-serving skew that starts at the table, not the transform.
- Leakage: target in features, future timestamps, overlapping IDs.

## 1. Write the contract

The contract is the schema plus the rules the model assumes:

- columns present, types, and order if the serializer is positional
- ranges, allowed categories, uniqueness of the grain
- null budget per column
- row-count bounds vs yesterday (order-of-magnitude, not exact)

Store it next to the pipeline, versioned with the code. Pandera
models and Great Expectations suites are two encodings of the same
thing. Pick the one the team already runs in CI.

## 2. Run it on every snapshot

Validation is a pipeline component between
[data-ingestion](../data-ingestion/SKILL.md) and
[feature-engineering](../feature-engineering/SKILL.md). It reads the
snapshot URI, writes a report artifact, and exits non-zero on a
contract break.

Treat distribution drift (PSI/KS on a numeric column) as a **warning**
the first time, a **failure** once a threshold is agreed. Schema,
type, and missing-column failures are always failures.

## 3. Check leakage before you check style

Leakage is a quality bug that looks like a great model:

- the label column, or a proxy, in the feature table
- timestamps after the prediction time on a row
- user/account IDs that join the future
- random splits on a time-ordered problem

A holdout that is not in time (or by the unit named in the design)
is a leakage setup. Fix the split here, not in the trainer.

## 4. Training-serving skew starts at the table

If production requests see a different column set, different units,
or a different null policy than the snapshot, the model will fail
closed or silently. Validate a **sample of serving inputs** against
the same contract the training snapshot uses. Feature-level skew
belongs in [feature-engineering](../feature-engineering/SKILL.md);
table-level skew belongs here.

## 5. The report is an artifact

Log the validation report with the pipeline run and, later, with the
training run. Promotion in [model-registry](../model-registry/SKILL.md)
should be able to point at a passing report. A model with no data
report did not pass a gate.

## Related skills

Upstream: [data-ingestion](../data-ingestion/SKILL.md).
Downstream: [feature-engineering](../feature-engineering/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) for the fail-the-DAG
behavior, [model-monitoring](../model-monitoring/SKILL.md) for live
drift after deploy.
