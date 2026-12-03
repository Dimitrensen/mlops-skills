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
Layer 3  Agentic MLOps         agents on the ML control plane (MCP, promotion gates, HITL)
```

Layer 3 operates layers 1 and 2. It is not a substitute for understanding them.
Skills ship in that order.

## Domain map

Eleven catalogue domains. They group skills in the README. They are not
directories. Reliability, capacity, and cost are not a twelfth domain — they
fold into GPU infrastructure, serving, and observability.

| # | Domain | Owns |
| - | ------ | ---- |
| 01 | ML Foundations | datasets, features, labels, training vs inference, evaluation |
| 02 | Data Engineering for ML | ingestion, validation, quality, versioning, feature engineering |
| 03 | Model Development & Training | training jobs, HPO, distributed training, training failures |
| 04 | Experiment Tracking & Model Management | runs, artifacts, registry, lineage, promotion |
| 05 | ML Pipelines & Orchestration | DAGs, scheduling, retries, failed components |
| 06 | Model Serving & Deployment | online/batch inference, canary, rollback |
| 07 | ML Observability & Monitoring | drift, prediction quality, latency, alerting |
| 08 | GPU & ML Infrastructure | CUDA/NVIDIA, NPUs, drivers, scheduling, memory |
| 09 | Cloud & MLOps Infrastructure | K8s, IAM, storage, Terraform — not a single-cloud tutorial |
| 10 | Agentic MLOps | agents on the control plane: identity, MCP, promotion gates, HITL |
| 11 | ML-SecOps | supply chain, secrets, access, adversarial risk, MCP auth |

LLMOps (prompts, RAG, agent tracing) is a later domain. It is not mixed into
v0.1 except where MCP necessarily talks to agents.

## v0.1 skills

Twelve skills. Vendor names appear because that is how engineers search; the
skill body still teaches the principle, with vendor syntax in `references/`.

| Skill | Domain | Status |
| ----- | ------ | ------ |
| `agentic-mlops` | Agentic MLOps | shipped |
| `ml-fundamentals` | Foundations | planned |
| `data-validation` | Data engineering | planned |
| `model-training-basics` | Model training | planned |
| `pytorch-troubleshooting` | Model training | planned |
| `mlflow-tracking` | Experiment tracking | planned |
| `mlflow-model-registry` | Experiment tracking | planned |
| `kubeflow-pipelines` | Pipelines | planned |
| `gpu-troubleshooting` | Accelerators | planned |
| `model-serving` | Serving | planned |
| `ml-monitoring` | Observability | planned |
| `mcp-server-engineering` | Agentic MLOps | planned |

Cloud and ML-SecOps have no v0.1 skill yet. They appear in the catalogue only.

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
| `skills/<skill>/SKILL.md` | Canonical skill sources (flat; no domain folder) |
| `skills/<skill>/references/` | Optional vendor depth, one hop from the skill |
| `evals/<skill>.json` | Three evaluation cases, required once a skill lands |
| `scripts/check-skills.py` | Validator |
| `.claude-plugin/plugin.json` | Claude Code plugin manifest |
| `.claude-plugin/marketplace.json` | Marketplace entry |
| `.agents/skills/` | Generated flat mirror for Antigravity. Gitignored. Not committed. |
| `AGENTS.md` | Authoring contract for agents editing this repo |
| `docs/` | Architecture, authoring, installation, troubleshooting |

`.agents/` is generated, never hand-edited, and never committed. skills.sh
indexes that path; a committed copy would double-count the collection.

## No placeholders

A `SKILL.md` is complete or it is absent. Skills land with evals, a plugin
entry, and a README catalogue row.

Write the practice the industry uses. The homelab is a test harness. It is
not a template and its inventory does not belong in this repository.

## Homelab

Skills may be exercised against a live homelab. The lab is not a dependency.
Every skill must work against any cluster or tracking server.

## Related collections

- [timwukp/MLOps-agent-skills](https://github.com/timwukp/MLOps-agent-skills) —
  28 skills covering the MLOps and LLMOps tool surface. The coverage bar.
- [arjunprabhulal/devops-skills](https://github.com/arjunprabhulal/devops-skills) —
  field-guide authoring (`Done when:`, Report, evals).
- [mattpocock/skills](https://github.com/mattpocock/skills) — small composable
  skills and the user-invoked / model-invoked split.
