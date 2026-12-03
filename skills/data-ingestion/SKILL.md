---
name: data-ingestion
description: Lands batch or streaming data in a versioned store an ML job can read. Use this whenever the user mentions ETL/ELT into a lake or warehouse, dataset versioning, or "where does training data come from". For quality checks use `data-validation`.
license: MIT
---

# Data ingestion

Training that reads "whatever is in the lake today" cannot be replayed
and cannot be blamed when quality drops. Ingestion lands a snapshot a
job can address by URI and version, with lineage back to the source
system.

**Training reads a versioned snapshot.**

## When to use

- ETL/ELT into a lake, warehouse, or object store for ML.
- "Where does training data come from?"
- Dataset versioning (DVC, lakeFS, Delta/Iceberg snapshots).
- Batch vs stream for a new feature or label source.

## 1. Choose batch or stream from freshness

The serving constraint in
[ml-solution-design](../ml-solution-design/SKILL.md) decides this.
Batch is the default: cheaper, easier to version, enough when labels
and features move daily. Stream when the model needs events within
minutes of occurring. Do not stream because the source system emits
Kafka; land a table if training is nightly.

## 2. Land in a store the job can address

The training job takes a URI plus a version, not a dashboard export.

| Pattern | Address |
| ------- | ------- |
| Object store | `s3://bucket/datasets/claims/ds=2026-12-01/` |
| Table format | Delta/Iceberg snapshot id or `FOR SYSTEM_TIME AS OF` |
| Dataset VCS | DVC `claims.dvc` at a git SHA; lakeFS branch/commit |

Partition by arrival date or business date, whichever the label uses.
Write once, immutable. A mutate-in-place folder is not a version.

## 3. Record lineage on the snapshot

Every landed batch carries:

- source system and extract window
- row count and a checksum (or table snapshot id)
- schema hash
- the job or pipeline run that wrote it

Those fields become tags on the tracking run in
[experiment-tracking](../experiment-tracking/SKILL.md). Without them
the registry has nothing to put on a model card.

## 4. Make the path a pipeline input

Ingestion is a scheduled component, not a notebook cell. The next
component is validation. Pass the URI, not a DataFrame in memory.

```text
extract -> land snapshot -> data-validation -> feature-engineering
```

Retries re-land the same extract window. They do not append a second
copy. Idempotent writes (overwrite the partition, or write to a
staging prefix then commit) keep the snapshot countable.

## 5. PII and access travel with the data

If the source has PII, the snapshot does too. Restrict the bucket or
table, encrypt at rest the way the rest of the platform does, and
note the classification for [ml-secops](../ml-secops/SKILL.md). Do
not copy a production dump onto a laptop to "just train".

## Related skills

Upstream: [ml-solution-design](../ml-solution-design/SKILL.md).
Downstream: [data-validation](../data-validation/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) to schedule the
extract, [ml-secops](../ml-secops/SKILL.md) for access and PII.
