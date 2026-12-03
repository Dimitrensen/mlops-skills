# MLOps Skills

**Early access.** Field guides for operating machine learning systems — loaded
on demand by a coding agent.

[![early access](https://img.shields.io/badge/status-early%20access-yellow?style=for-the-badge&labelColor=24292E)](https://github.com/Dimitrensen/mlops-skills)
[![11 domains](https://img.shields.io/badge/domains-11-0969DA?style=for-the-badge&labelColor=24292E)](#-skills-catalogue)
[![1 shipped](https://img.shields.io/badge/shipped-1-2EA043?style=for-the-badge&labelColor=24292E)](#v01-skills)
[![11 planned skills](https://img.shields.io/badge/planned%20skills-11-6E7781?style=for-the-badge&labelColor=24292E)](#v01-skills)
[![Harness agnostic](https://img.shields.io/badge/harness-agnostic-8250DF?style=for-the-badge&labelColor=24292E)](https://agentskills.io)
[![MIT License](https://img.shields.io/badge/license-MIT-0969DA?style=for-the-badge&labelColor=24292E)](LICENSE)

> Learn the system. Investigate the incident. Resolve with evidence.

MLOps engineers already know the lifecycle. Agents do not run it consistently.
They skip lineage, invent a metric, restart a training job, and treat the
registry as a folder of pickle files.

Each skill here is the written-down procedure for one job: numbered steps, a
check you can actually run against a real system, and a final report that names
what is still unknown. Tools illustrate the principle. They are not the subject.

| # | Section |
| - | ------- |
| 1 | [Skills catalogue](#-skills-catalogue) |
| 2 | [Lifecycle](#-lifecycle) |
| 3 | [How a skill behaves](#-how-a-skill-behaves) |
| 4 | [Quick start](#-quick-start) |
| 5 | [Installation](#-installation) |
| 6 | [Homelab](#-homelab) |
| 7 | [Roadmap](#️-roadmap) |
| 8 | [Documentation](#-documentation) |
| 9 | [Contributing](#-contributing) |

## 📚 Skills catalogue

Eleven domains. Organised around the ML lifecycle, not around a vendor list.
Reliability, capacity, and cost fold into GPU, serving, and observability.
Security is **ML-SecOps**.

| Domain | v0.1 | Focus |
| ------ | ---- | ----- |
| 📘 Foundations | 1 planned | Datasets, features, labels, training vs inference, evaluation |
| 🗄️ Data engineering | 1 planned | Ingestion, validation, quality, versioning, feature engineering |
| 🧠 Model training | 2 planned | Training jobs, HPO, PyTorch failures, distributed training |
| 🧪 Experiment tracking | 2 planned | MLflow tracking, registry, lineage, promotion |
| 🔄 Pipelines | 1 planned | Kubeflow / DAG orchestration, retries, failed components |
| 🚀 Serving | 1 planned | Inference APIs, canary, rollback, batch vs online |
| 📊 Observability | 1 planned | Drift, prediction quality, latency, alerting |
| ⚡ Accelerators | 1 planned | CUDA, GPU scheduling, NPU/edge inference, memory errors |
| ☁️ Cloud & platform | later | Kubernetes, IAM, storage, Terraform — not a single-cloud tutorial |
| 🤖 Agentic MLOps | 1 shipped, 1 planned | MCP servers, Ansible check-mode, agentic CI/CD |
| 🔐 ML-SecOps | later | Supply chain, secrets, access, adversarial risk |

LLMOps (prompts, RAG, agent tracing) is a later domain. Classic MLOps first.

### v0.1 skills

Skills land one at a time, complete, with evals. No stubs.

| Skill | Domain | Status | What it does |
| ----- | ------ | ------ | ------------ |
| [`agentic-mlops-automation`](skills/agentic-mlops/agentic-mlops-automation/SKILL.md) | Agentic MLOps | shipped | Dry-run first; apply only after named approval |
| `ml-fundamentals` | Foundations | planned | Shared vocabulary so the agent and the engineer mean the same thing |
| `data-validation` | Data engineering | planned | Catch silent training-set lies before they become a model |
| `model-training-basics` | Model training | planned | A training job you can reproduce, resume, and explain |
| `pytorch-troubleshooting` | Model training | planned | Diagnose CUDA OOM, NaNs, frozen graphs, and "it won't learn" |
| `mlflow-tracking` | Experiment tracking | planned | Runs, params, metrics, artifacts — comparison without folklore |
| `mlflow-model-registry` | Experiment tracking | planned | Version, alias, promote, roll back. Lineage or it did not happen |
| `kubeflow-pipelines` | Pipelines | planned | Why this component failed, and whether retrying it is sane |
| `gpu-troubleshooting` | Accelerators | planned | Drivers, visibility, scheduling, utilisation, NPU/edge devices |
| `model-serving` | Serving | planned | Ship an artifact behind an API with a rollback path |
| `ml-monitoring` | Observability | planned | Drift and quality from evidence, not from a dashboard vibe |
| `mcp-server-engineering` | Agentic MLOps | planned | Build and operate MCP servers that expose the platform to agents |

## 🔄 Lifecycle

```mermaid
flowchart TD
    F["📘 ml-fundamentals"] --> DV["🗄️ data-validation"]
    DV --> TR["🧠 model-training-basics"]
    TR --> PT["🧠 pytorch-troubleshooting"]
    TR --> GPU["⚡ gpu-troubleshooting"]
    TR --> ET["🧪 mlflow-tracking"]
    ET --> MR["🧪 mlflow-model-registry"]
    MR --> KF["🔄 kubeflow-pipelines"]
    KF --> SV["🚀 model-serving"]
    SV --> MON["📊 ml-monitoring"]
    MON -->|retrain| TR

    MCP["🤖 mcp-server-engineering"] -.-> KF
    MCP -.-> SV
    AG["🤖 agentic-mlops-automation"] -.-> MCP
    AG -.-> MON
```

Cross-cutting once they exist: **ML-SecOps** on every promotion, **cloud &
platform** under the cluster those jobs actually run on.

## 🧩 How a skill behaves

A directory containing a `SKILL.md`. YAML frontmatter declares when it applies.
The body is a short opinionated guide, not a manual and not an API cheatsheet.

Every skill has two paths:

| You ask | Mode | What happens |
| ------- | ---- | ------------ |
| "What is a model registry, and why not just S3?" | Learn | Mental model, why the thing exists, one concrete example, then commands |
| "Staging still serves last week's champion after we promoted v12" | Troubleshoot | Evidence, confirmed vs suspected vs unknown, smallest reversible fix |

Troubleshooting never invents logs, metrics, or MLflow runs. If the evidence is
missing, the skill says so and names the next diagnostic. Mutating commands are
proposed, not fired. Ansible and MCP default to check / dry-run.

The authoring contract is in [`AGENTS.md`](AGENTS.md). The investigation
procedure is in [`docs/troubleshooting.md`](docs/troubleshooting.md).

### Intended load behaviour

Once a skill exists, you should not have to name it. The `description` is the
trigger.

| You say | What should load | What should change |
| ------- | ---------------- | ------------------ |
| "just run the playbook, check mode takes too long" | `agentic-mlops-automation` | Refuses apply; asks for `--check --diff` and a named environment |
| "the accuracy plot looks fine but prod is garbage" | `ml-monitoring` | Asks for a training/serving skew check before a retrain |
| "we promoted the model and the endpoint still serves v3" | `mlflow-model-registry` | Traces alias → version → artifact URI; does not restart the pod first |

## 🚀 Quick start

```bash
npx skills add Dimitrensen/mlops-skills
```

Early access: this installs the collection as it stands. Skills appear in the
installer as they land on `main`.

To invoke one deliberately, name it: *"use the agentic-mlops-automation skill"*.

## 📥 Installation

**Claude Code**

```text
/plugin marketplace add Dimitrensen/mlops-skills
/plugin install mlops-skills@Dimitrensen
```

**Any harness** — Codex, Cursor, Copilot, Gemini, others — through the skills
CLI above, or by copying `skills/<domain>/<skill>/` into the directory your
agent documents.

Full notes: [`docs/installation.md`](docs/installation.md).

## 🏠 Homelab

Skills are developed and exercised against a live homelab: k3s, MLflow tracking
and registry, Prometheus / Grafana / Loki, GPU and NPU inference, Ansible MCP
in check mode.

The lab is a test harness. It is not a dependency. Inventory, hostnames, and
credentials stay out of this repository. Every skill must work against any
cluster or tracking server.

## 🗺️ Roadmap

- [x] Domain map, authoring standard, dual-mode contract
- [x] Plugin skeleton, validator, CI
- [x] `agentic-mlops-automation` — dry-run first, named approval to apply
- [ ] `ml-fundamentals` — first complete skill + evals
- [ ] Data validation and training pair
- [ ] MLflow tracking and registry
- [ ] Pipelines, accelerators, serving, monitoring
- [ ] `mcp-server-engineering`
- [ ] ML-SecOps and cloud/platform skills
- [ ] skills.sh listing
- [ ] Eval runner against a no-skill baseline

## 📖 Documentation

| Guide | Covers |
| ----- | ------ |
| [Architecture](docs/architecture.md) | Domains, layers, directory map, what is locked |
| [Authoring](docs/authoring-skills.md) | Frontmatter, body shape, evals |
| [Investigation](docs/troubleshooting.md) | Evidence rules, report shape |
| [Installation](docs/installation.md) | Claude plugin, skills CLI, other harnesses |

## 🤝 Contributing

New skills must be single-responsibility, take a position and explain it, and
end with a Report. Match the format in [`AGENTS.md`](AGENTS.md). The validator
must pass. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

The most useful contribution, once skills exist, is a transcript of an agent
doing the wrong thing.

## 🙏 Acknowledgements

The `SKILL.md` format follows the [Agent Skills specification](https://agentskills.io).

Authoring standards (trigger-oriented descriptions, `Done when:` checkpoints,
Report sections, evals) draw on
[arjunprabhulal/devops-skills](https://github.com/arjunprabhulal/devops-skills).

The composable, harness-agnostic skill idea, and the user-invoked vs
model-invoked split, draw on
[mattpocock/skills](https://github.com/mattpocock/skills).

Lifecycle coverage is measured against
[timwukp/MLOps-agent-skills](https://github.com/timwukp/MLOps-agent-skills).
That collection is the tool-complete encyclopaedia. This one is the
investigation field guide for the same job, plus agentic operations.

## ⚖️ License

[MIT](LICENSE)
