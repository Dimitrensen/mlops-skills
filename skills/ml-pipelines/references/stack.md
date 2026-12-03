# Illustration stack: Kubeflow + MLflow + alias serving

One way the three weekly skills fit together. Swap the product names;
keep the contract: a versioned run, a gated alias, an endpoint that
tracks that alias.

## Pieces

| Role | Tool |
| ---- | ---- |
| Tracking + registry | MLflow Tracking and Model Registry (2.9+ aliases) |
| DAG | Kubeflow Pipelines v2 |
| Gate | [`eval_gate.py`](../../model-registry/scripts/eval_gate.py) |
| Alias move | [`alias_plan.py`](../../model-registry/scripts/alias_plan.py) |
| Endpoint check | [`serve_alias.py`](../../model-serving/scripts/serve_alias.py) |

Training logs params, metrics, tags, and the model to a tracking run.
The pipeline's evaluate component fails the DAG when `eval_gate.py`
would exit 1. Registration sets `staging`. `champion` moves later,
through `alias_plan.py`, with a named reviewer for production.

Serving loads `models:/<name>@champion`. After a rollout, check:

```bash
python skills/model-serving/scripts/serve_alias.py check \
    --alias-version "$ALIAS_VERSION" \
    --endpoint-version "$ENDPOINT_VERSION"
```

A mismatch is a wiring bug: the alias moved independently of traffic,
or traffic moved independently of the alias.

## Compile the DAG

```bash
pip install 'kfp>=2.10,<3'
python skills/ml-pipelines/scripts/pipeline.py --out /tmp/train-and-register.yaml
```

Submit with your cluster's client (`kfp.Client(host=...).create_run_from_pipeline_func`
or the UI upload). This repo does not submit. The compiled YAML is
the artifact CI should keep.

## Diagnose a failed component

1. Pipeline run id from the UI or `kfp run list`.
2. Component logs: the pod for that step (`kubectl logs` in the
   pipeline namespace, or the KFP UI log panel).
3. Output artifacts: the metrics JSON on `evaluate`, the model dir on
   `train`.
4. Classify: flake (retry), contract (fix data), code (fix the image),
   resource (OOM / quota).

Missing logs stay missing. The next command is the platform log fetch
for that run id.

## Environment

Set `MLFLOW_TRACKING_URI` (or pass `--tracking-uri`) for `--apply` and
for `serve`. Workload identity for the pipeline service account; no
personal cloud keys in the component image.
