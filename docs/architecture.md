# Architecture

How this repository is put together, and why. Authoring rules live in
[`authoring-skills.md`](authoring-skills.md). Investigation rules live in
[`troubleshooting.md`](troubleshooting.md).

## What this is

A collection of **Agent Skills** for operating machine learning systems. Each
skill is a field guide an agent loads on demand: numbered steps, a checkable
`Done when:` line, and a `Report` that names the remaining gap.

The public face is a catalogue. The unit of work is one responsibility.

## Three layers

```text
Layer 1  Machine learning      data, train, evaluate, infer
Layer 2  MLOps platform        tracking, pipelines, serving, accelerators, monitoring
Layer 3  Agentic automation    MCP servers, agents, Ansible, agentic CI/CD
```

Layer 3 operates layers 1 and 2. It is not a substitute for understanding them.
Skills ship in that order.

## Domain map

Eleven domains under `skills/`. Reliability, capacity, and cost are not a
twelfth domain — they fold into GPU infrastructure, serving, and observability.

| # | Folder | Domain | Owns |
| - | ------ | ------ | ---- |
| 01 | `foundations` | ML Foundations | datasets, features, labels, training vs inference, evaluation |
| 02 | `data-engineering` | Data Engineering for ML | ingestion, validation, quality, versioning, feature engineering |
| 03 | `model-training` | Model Development & Training | training jobs, HPO, distributed training, training failures |
| 04 | `experiment-tracking` | Experiment Tracking & Model Management | runs, artifacts, registry, lineage, promotion |
| 05 | `ml-pipelines` | ML Pipelines & Orchestration | DAGs, scheduling, retries, failed components |
| 06 | `model-serving` | Model Serving & Deployment | online/batch inference, canary, rollback |
| 07 | `ml-observability` | ML Observability & Monitoring | drift, prediction quality, latency, alerting |
| 08 | `gpu-infrastructure` | GPU & ML Infrastructure | CUDA/NVIDIA, NPUs, drivers, scheduling, memory |
| 09 | `cloud-mlops` | Cloud & MLOps Infrastructure | K8s, IAM, storage, Terraform — not a single-cloud tutorial |
| 10 | `agentic-mlops` | Agentic MLOps & Automation | MCP, agents, Ansible, agentic CI/CD |
| 11 | `ml-secops` | ML-SecOps | supply chain, secrets, access, adversarial risk, MCP auth |

LLMOps (prompts, RAG, agent tracing) is a later domain. It is not mixed into
v0.1 except where MCP necessarily talks to agents.

## v0.1 skills

Twelve skills. Vendor names appear because that is how engineers search; the
skill body still teaches the principle, with vendor syntax in `references/`.

| Skill | Domain | Status |
| ----- | ------ | ------ |
| `agentic-mlops-automation` | agentic-mlops | shipped |
| `ml-fundamentals` | foundations | planned |
| `data-validation` | data-engineering | planned |
| `model-training-basics` | model-training | planned |
| `pytorch-troubleshooting` | model-training | planned |
| `mlflow-tracking` | experiment-tracking | planned |
| `mlflow-model-registry` | experiment-tracking | planned |
| `kubeflow-pipelines` | ml-pipelines | planned |
| `gpu-troubleshooting` | gpu-infrastructure | planned |
| `model-serving` | model-serving | planned |
| `ml-monitoring` | ml-observability | planned |
| `mcp-server-engineering` | agentic-mlops | planned |

`cloud-mlops` and `ml-secops` have no v0.1 skill. Their folders exist so the
map does not churn when those skills land.

## Dual mode

Every skill has two paths in one `SKILL.md`:

- **Learn** — the user asks what / why / how. Explain the concept, why it
  exists, one practical example, then the commands.
- **Troubleshoot** — the user brings a symptom. Follow
  [`troubleshooting.md`](troubleshooting.md). Never invent evidence.

Mode is detected in the first numbered section. Do not split into `-learn` and
`-troubleshoot` skills.

## Directory map

| Path | Purpose |
| ---- | ------- |
| `skills/<domain>/<skill>/SKILL.md` | Canonical skill sources |
| `skills/<domain>/<skill>/references/` | Optional vendor depth, one hop from the skill |
| `evals/<skill>.json` | Three evaluation cases, required once a skill lands |
| `scripts/check-skills.py` | Validator (domains now; skills when they exist) |
| `.claude-plugin/plugin.json` | Claude Code plugin manifest |
| `.claude-plugin/marketplace.json` | Marketplace entry |
| `.agents/skills/` | Generated flat mirror for Antigravity. Gitignored. Not committed. |
| `AGENTS.md` | Authoring contract for agents editing this repo |
| `docs/` | Architecture, authoring, installation, troubleshooting |

`.agents/` is generated, never hand-edited, and never committed. skills.sh
indexes that path; a committed copy would double-count the collection.

## No placeholders

A domain folder may be empty. A `SKILL.md` may not. Skills land complete, with
evals, a plugin entry, and a README catalogue row.

## Homelab

Skills are exercised against a live homelab (k3s, MLflow, Prometheus / Grafana /
Loki, GPU/NPU inference, Ansible MCP in check mode). The lab is a test harness.
It is not a dependency and its inventory does not belong in this repository.
Every skill must work against any cluster or tracking server.

## Related collections

- [timwukp/MLOps-agent-skills](https://github.com/timwukp/MLOps-agent-skills) —
  28 skills covering the MLOps and LLMOps tool surface. The coverage bar.
- [arjunprabhulal/devops-skills](https://github.com/arjunprabhulal/devops-skills) —
  field-guide authoring (`Done when:`, Report, evals).
- [mattpocock/skills](https://github.com/mattpocock/skills) — small composable
  skills and the user-invoked / model-invoked split.
