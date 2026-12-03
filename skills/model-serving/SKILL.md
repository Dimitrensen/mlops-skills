---
name: model-serving
description: Ships an artifact as online or batch inference with canary and rollback. Use this whenever the user mentions FastAPI, KServe, Triton, endpoints, A/B, or "the new version is registered but prod still serves v3". For drift after deploy use `model-monitoring`.
license: MIT
---

# Model serving

Serving is a traffic move. The endpoint (or the batch job) loads a
registry alias, runs the same transform the trainer used, and can
point back at the previous alias. Copying a pickle onto a VM is not
a deploy.

**A new version is a traffic move with a rollback.**

## When to use

- FastAPI, KServe, Triton, SageMaker/Vertex endpoints, batch scoring.
- Canary, A/B, "registered but prod still serves v3".
- Online vs batch is still being chosen.

## 1. Online or batch, from the design

The constraint in [ml-solution-design](../ml-solution-design/SKILL.md)
already chose this:

- **Online** — a request/response API. Features must be available at
  request time. Latency SLO is a serving requirement.
- **Batch** — a job reads a table, writes predictions, downstream
  systems consume the table. Freshness is the SLA.

A model used both ways still has **one** artifact and **one**
transform. Two serving paths, one alias.

## 2. Load the alias, not a path

```python
import mlflow
model = mlflow.pyfunc.load_model("models:/claims-severity@champion")
```

KServe (or the platform equivalent) points the InferenceService at
that alias or at an image built from it. FastAPI is fine for a first
online path; put it behind the same alias lookup. Triton when the
runtime must batch GPU inference.

The transform lives in the artifact (see
[feature-engineering](../feature-engineering/SKILL.md)). The API does
not re-encode columns by hand.

## 3. Canary, then the rest of traffic

1. Deploy the new version next to the current one (second revision,
   shadow, or a 10% canary).
2. Compare live latency, error rate, and a sample of predictions
   against the champion.
3. Shift traffic only if those hold. The registry alias `champion`
   moves **with** the traffic shift, so the next process that loads
   the alias sees the same version the endpoint serves.

"The new version is registered but prod still serves v3" means the
alias moved independently of the endpoint. Check it:

```bash
python scripts/serve_alias.py check --alias-version 12 --endpoint-version 3
```

Exit 1 until they match. Fix the wiring: the deploy job must read
the alias it just set, or the endpoint must watch that alias.

## 4. Rollback is the previous alias

Keep the previous revision warm, or be able to re-point at it in
one action. Rollback:

1. Point traffic at the previous revision.
2. Move `champion` back (see [model-registry](../model-registry/SKILL.md)).
3. Leave the bad version in the registry, tagged, so it is not
   canaried again by accident.

Production deploy is irreversible without this path. An agent does
not flip 100% traffic from chat; see
[agentic-mlops](../agentic-mlops/SKILL.md).

## 5. Log what monitoring will need

Every prediction should be able to join, later, to features and to
the label: request id, model name, version, timestamp. That log is
the input to [model-monitoring](../model-monitoring/SKILL.md).

## Scripts

- [`scripts/serve_alias.py`](scripts/serve_alias.py) — `check` compares
  alias vs endpoint versions (stdlib). `serve` loads
  `models:/name@alias` (needs MLflow + FastAPI).

Stack contract:
[ml-pipelines/references/stack.md](../ml-pipelines/references/stack.md).

## Related skills

Upstream: [model-registry](../model-registry/SKILL.md).
Downstream: [model-monitoring](../model-monitoring/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) for a deploy DAG,
[ml-secops](../ml-secops/SKILL.md) for the artifact you just loaded.
