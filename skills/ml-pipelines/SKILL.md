---
name: ml-pipelines
description: Orchestrates the DAG — Kubeflow Pipelines first; Airflow/Prefect as peers — with retries and failed-component diagnosis. Use this whenever the user mentions Kubeflow, pipeline DAGs, a failed component, scheduling, or wiring train → evaluate → register. For serving the artifact use `model-serving`.
license: MIT
---

# ML pipelines

A pipeline is the DAG that turns a snapshot into a registered version:
validate, transform, train, evaluate, then register only if the gate
passes. The orchestrator retries, stores artifacts, and names the
failed step. A notebook that "ran on my machine" is not that DAG.

**The DAG is the contract; a failed component is a named step.**

## When to use

- Kubeflow Pipelines, Airflow, Prefect, a failed component, scheduling.
- Wiring train → evaluate → register with a quality gate.
- Retries, caching, or compiling a pipeline for CI.

## 1. Pick the orchestrator

Kubeflow Pipelines (KFP) is the default when the work already runs
on Kubernetes: typed artifacts, per-step containers, native GPU
requests. Use a peer when the company already standardized on it.

| Situation | Orchestrator |
| --------- | ------------ |
| ML on Kubernetes, typed artifacts | Kubeflow Pipelines |
| Company-wide DAGs, ML is one tenant | Airflow |
| Python-first, no cluster requirement | Prefect |

Do not run two orchestrators for the same DAG.

## 2. One DAG, typed artifacts, a gate

KFP v2 (illustration):

```python
from kfp import dsl

@dsl.component(base_image="python:3.11")
def evaluate(model: dsl.Input[dsl.Model], min_mae: float) -> bool:
    import json
    metrics = json.loads(open(f"{model.path}/metrics.json").read())
    return metrics["val_mae"] <= min_mae

@dsl.pipeline(name="train-and-register")
def pipeline(dataset_uri: str, min_mae: float = 80.0):
    snap = ingest(dataset_uri=dataset_uri)
    valid = validate(dataset=snap.outputs["dataset"])
    trained = train(dataset=valid.outputs["dataset"])
    passed = evaluate(model=trained.outputs["model"], min_mae=min_mae)
    with dsl.If(passed.output == True):
        register(model=trained.outputs["model"])
```

Each component is the matching skill:
[data-ingestion](../data-ingestion/SKILL.md) →
[data-validation](../data-validation/SKILL.md) →
[feature-engineering](../feature-engineering/SKILL.md) →
[model-training](../model-training/SKILL.md) →
[model-registry](../model-registry/SKILL.md).
Pass URIs and artifacts. Do not pass DataFrames through the
orchestrator's metadata store.

The eval component is the gate. Registration does not run when it
fails. Serving is a **separate** pipeline or a deploy job, so a
training failure cannot touch production traffic.

## 3. Schedule, retry, cache

- **Schedule** from data cadence (nightly snapshot, weekly retrain)
  or from an event (new partition landed).
- **Retry** transient steps (pull, GPU capacity) with backoff.
  Do not retry a step that failed the data contract — that is poison,
  not flake.
- **Cache** on input hashes so a rerun does not retrain when data
  and code are unchanged.

Compile the pipeline in CI (`kfp.compiler.Compiler().compile(...)`)
and submit the YAML. Pipeline definitions are versioned like code.

## 4. Diagnose a failed component

1. Name the step and the pipeline run id. Do not guess from a Slack
   screenshot.
2. Read that step's logs (KFP: pod logs for the component).
3. Inspect its output artifacts (validation report, metrics JSON).
4. Classify: flake (retry), contract (fix data), code (fix the
   image), resource (OOM / quota).

Missing logs stay missing. The next command is the platform's log
fetch for that run id, not a reconstructed stack trace.

## Related skills

Upstream: [ml-solution-design](../ml-solution-design/SKILL.md).
Downstream: [model-serving](../model-serving/SKILL.md) after a
version is registered.
See also: [experiment-tracking](../experiment-tracking/SKILL.md)
(tag the pipeline run id on the tracking run).
