# MLOps Skills

Agent Skills for the machine learning lifecycle — from a scoped problem to a
monitored production model. Thirteen skills, no LLMOps.

Compatible with Claude Code, Cursor, Codex, Copilot, Gemini CLI, and any
harness that reads the [Agent Skills](https://agentskills.io) format.

[![13 skills](https://img.shields.io/badge/skills-13-0969DA?style=flat-square)](#skills)
[![MIT](https://img.shields.io/badge/license-MIT-2EA043?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-8250DF?style=flat-square)](https://agentskills.io)

## Skills

| Skill | Description |
| ----- | ----------- |
| [`ml-solution-design`](skills/ml-solution-design/SKILL.md) | Scope the problem, data, metrics, and deploy path before a stack is chosen |
| [`data-ingestion`](skills/data-ingestion/SKILL.md) | Land batch or stream data in a versioned store an ML job can read |
| [`data-validation`](skills/data-validation/SKILL.md) | Catch schema, leakage, and quality failures before they become a model |
| [`feature-engineering`](skills/feature-engineering/SKILL.md) | Train/serve-consistent features; a feature store only when reuse requires it |
| [`experiment-tracking`](skills/experiment-tracking/SKILL.md) | Record params, metrics, and artifacts so a run can be compared |
| [`model-training`](skills/model-training/SKILL.md) | A training job that can resume, tune, and explain itself |
| [`model-registry`](skills/model-registry/SKILL.md) | Version, stage, promote. Production is an alias, not a folder |
| [`ml-pipelines`](skills/ml-pipelines/SKILL.md) | Orchestrate the DAG — Kubeflow first; Airflow/Prefect as peers |
| [`model-serving`](skills/model-serving/SKILL.md) | Online or batch inference with canary and rollback |
| [`model-monitoring`](skills/model-monitoring/SKILL.md) | Live quality, drift, and the retraining trigger |
| [`ml-secops`](skills/ml-secops/SKILL.md) | Supply chain, secrets, access, PII, adversarial risk |
| [`agentic-mlops`](skills/agentic-mlops/SKILL.md) | Agent on the same control plane as any other producer |
| [`mcp-server-engineering`](skills/mcp-server-engineering/SKILL.md) | MCP servers that expose the platform as tools |

## Lifecycle

```mermaid
flowchart TD
    SD["ml-solution-design"] --> DI["data-ingestion"]
    DI --> DV["data-validation"]
    DV --> FE["feature-engineering"]
    FE --> MT["model-training"]
    ET["experiment-tracking"] -.-> MT
    MT --> MR["model-registry"]
    MR --> SV["model-serving"]
    SV --> MM["model-monitoring"]
    MM -->|retrain| MT

    PL["ml-pipelines"] -.-> DV
    PL -.-> MT
    PL -.-> MR
    PL -.-> SV

    SEC["ml-secops"] -.-> MR
    SEC -.-> SV
    AG["agentic-mlops"] -.-> MR
    MCP["mcp-server-engineering"] -.-> AG

    click SD "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/ml-solution-design/SKILL.md"
    click DI "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/data-ingestion/SKILL.md"
    click DV "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/data-validation/SKILL.md"
    click FE "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/feature-engineering/SKILL.md"
    click ET "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/experiment-tracking/SKILL.md"
    click MT "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/model-training/SKILL.md"
    click MR "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/model-registry/SKILL.md"
    click PL "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/ml-pipelines/SKILL.md"
    click SV "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/model-serving/SKILL.md"
    click MM "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/model-monitoring/SKILL.md"
    click SEC "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/ml-secops/SKILL.md"
    click AG "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/agentic-mlops/SKILL.md"
    click MCP "https://github.com/Dimitrensen/mlops-skills/blob/main/skills/mcp-server-engineering/SKILL.md"
```

`ml-pipelines` is the DAG around the chain. `ml-secops` and `agentic-mlops`
apply at promotion and deploy. `mcp-server-engineering` is how the agent
reaches the platform.

## Install

```bash
npx skills add Dimitrensen/mlops-skills
```

Claude Code:

```text
/plugin marketplace add Dimitrensen/mlops-skills
/plugin install mlops-skills@Dimitrensen
```

Or copy `skills/<name>/` into the directory your harness documents.

## Skill shape

```text
skills/<skill-name>/
    SKILL.md           required
    scripts/           optional CLIs the agent can run
    references/        optional vendor depth
```

Each `SKILL.md` is a short procedure: when to use it, numbered steps, related
skills. Tools illustrate the principle. They are not the subject.

`model-registry`, `ml-pipelines`, and `model-serving` ship a handful of
scripts (eval gate, alias plan, KFP compile, alias vs endpoint check).
Stdlib checks need no extra packages. To compile the DAG or apply an
alias: `pip install -r requirements-scripts.txt`.

The illustration stack is
[`skills/ml-pipelines/references/stack.md`](skills/ml-pipelines/references/stack.md).

## License

[MIT](LICENSE)
