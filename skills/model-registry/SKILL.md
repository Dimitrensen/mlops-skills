---
name: model-registry
description: Versions, stages, and promotes a model with lineage. Production is an alias, not a folder. Use this whenever the user mentions MLflow Model Registry, staging vs production, lineage, rollback, or model cards. For putting it behind an API use `model-serving`.
license: MIT
---

# Model registry

The registry is the control plane for artifacts. A version is
immutable and points at a tracking run. Production is a named alias
that can move. Serving follows the alias; it does not follow "the
latest file in the bucket".

**Production is an alias that points at a version.**

## When to use

- MLflow Model Registry (or SageMaker / Vertex / Azure equivalents).
- Staging vs production, promotion, rollback, lineage, model cards.
- "Which artifact is live?" when several versions exist.

## 1. Register from a run

```python
import mlflow
from mlflow.tracking import MlflowClient

model_uri = f"runs:/{run_id}/model"
info = mlflow.register_model(model_uri, "claims-severity")
client = MlflowClient()
client.set_registered_model_alias("claims-severity", "staging", info.version)
```

The version inherits the run's params, metrics, and tags (data
version, git SHA, feature artifact). A file copied into the registry
with no run has no lineage. Refuse to register it.

MLflow 2.9+ prefers **aliases** (`staging`, `champion`) over the
older stage API. Use aliases.

## 2. Promotion is a gated alias move

Moving `champion` (or `production`) requires:

1. An eval report against the metric and slice from
   [ml-solution-design](../ml-solution-design/SKILL.md).
2. A comparison to the current champion, when one exists.
3. A passing data-validation report for the data version on the run.

The pipeline or a reviewer performs the move. Chat does not. See
[agentic-mlops](../agentic-mlops/SKILL.md).

```bash
python scripts/eval_gate.py --metrics metrics.json --max val_mae=80
python scripts/alias_plan.py --name claims-severity --version 12 \
    --alias staging --metrics metrics.json --max val_mae=80
# --apply is opt-in. champion also needs --allow-production.
```

## 3. Lineage on the version

Tags the version must carry (copied from the run if needed):

- data URI and version
- feature transform artifact
- git SHA
- eval report URI
- pipeline run id

A model card is that metadata in prose, plus intended use and known
limits. Write one for anything that will be served.

## 4. Rollback is moving the alias back

Keep the previous champion version. Rollback reassigns `champion` to
it and tags the outgoing version `rolled_back`. Serving already
loads `models:/name@champion`, so the endpoint picks up the previous
artifact on the next load or rollout. Deleting versions is a
separate, rarer act — and an irreversible one.

## Scripts

- [`scripts/eval_gate.py`](scripts/eval_gate.py) — thresholds on a
  metrics JSON. Stdlib. Exit 1 fails the pipeline.
- [`scripts/alias_plan.py`](scripts/alias_plan.py) — dry-run alias
  move after the gate. `--apply` talks to MLflow.

How this fits Kubeflow and serving:
[ml-pipelines/references/stack.md](../ml-pipelines/references/stack.md).

## Related skills

Upstream: [experiment-tracking](../experiment-tracking/SKILL.md),
[model-training](../model-training/SKILL.md).
Downstream: [model-serving](../model-serving/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) for the eval
component, [ml-secops](../ml-secops/SKILL.md) for who may set
`champion`.
