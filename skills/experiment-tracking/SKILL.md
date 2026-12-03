---
name: experiment-tracking
description: Records params, metrics, and artifacts so a run can be compared and reproduced. Use this whenever the user mentions MLflow tracking, W&B, missing runs, or "which run was best". For promotion and aliases use `model-registry`.
license: MIT
---

# Experiment tracking

A run that cannot be compared did not happen. Tracking is the lab
notebook for jobs: parameters, metrics, tags, and artifacts, keyed so
a person (or an agent) can answer "which attempt, on which data, with
which code".

**Log enough to reproduce the run. Promote in the registry, not here.**

## When to use

- MLflow Tracking, W&B, or "which run was best".
- Missing runs, missing params, a metric with no matching code.
- Wiring a training job so the registry can see lineage.

## 1. One experiment per problem, one run per attempt

An experiment is the design in
[ml-solution-design](../ml-solution-design/SKILL.md) (one decision,
one primary metric). A run is one attempt: one data version, one
code SHA, one param set. Do not dump every notebook cell into a
single run named `test`.

## 2. Log the four things the registry will need

Inside the training job (MLflow shown; W&B is the same idea):

```python
import mlflow

mlflow.set_experiment("claims-severity")
with mlflow.start_run():
    mlflow.log_params({"model": "hgb", "max_depth": 6})
    mlflow.log_metrics({"val_mae": mae, "slice_region_b_mae": slice_mae})
    mlflow.set_tags(
        {
            "data.uri": dataset_uri,
            "data.version": dataset_version,
            "git.sha": git_sha,
            "features.artifact": features_uri,
        }
    )
    mlflow.sklearn.log_model(pipe, name="model")
```

- **Params** — what you chose.
- **Metrics** — the design metric plus the protected slice.
- **Tags** — data version, git SHA, feature artifact.
- **Artifacts** — the model (or a handle), plots, the validation report.

## 3. Compare on the named metric

"Best" means best on the metric and slice from the design, on the
same data version. Sorting the UI by a vanity metric (train accuracy)
is how a worse model ships. Record the comparison (run ids, scores)
so [model-registry](../model-registry/SKILL.md) can cite it.

## 4. Tracking is not the registry

Runs are cheap and numerous. Production is an alias on a registered
version. A tracking URI (`runs:/…/model`) is an input to
`register_model`. Serving loads `models:/name@champion`, not a run
id someone pasted into a Deployment.

## 5. Missing runs are an instrumentation bug

If the job ran and nothing appeared: the tracking URI is wrong, the
job never entered `start_run`, or credentials cannot write. Read the
job log for the tracking URL it printed. Do not invent a run id.

## Related skills

Upstream: [model-training](../model-training/SKILL.md) (the job that
logs). Downstream: [model-registry](../model-registry/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) — the pipeline run
id belongs on the tracking run as a tag.
