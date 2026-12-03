# Architecture

How this repository is put together. The authoring contract is
[`AGENTS.md`](../AGENTS.md). The public catalogue is [`README.md`](../README.md).

## What this is

Thirteen Agent Skills for the machine learning lifecycle, from a scoped
problem to a monitored production model. LLMOps is out of scope.

Each skill is a short procedure an agent loads on demand: when to use
it, numbered steps, related skills. A few skills also ship small CLIs.
Tools illustrate the principle. They are not the subject.

## Lifecycle

The chain lives in the README mermaid. Cross-cutting:

- `ml-pipelines` is the DAG around the chain (Kubeflow first).
- `ml-secops` and `agentic-mlops` apply at promotion and deploy.
- `mcp-server-engineering` is how the agent reaches the platform.

## Directory map

| Path | Purpose |
| ---- | ------- |
| `skills/<skill>/SKILL.md` | Canonical skill sources (flat) |
| `skills/<skill>/scripts/` | Optional CLIs (dry-run by default) |
| `skills/<skill>/references/` | Optional vendor depth |
| `scripts/check-skills.py` | Validator |
| `.claude-plugin/plugin.json` | Claude Code plugin manifest |
| `.claude-plugin/marketplace.json` | Marketplace entry |
| `AGENTS.md` | Authoring contract |

## No placeholders

A `SKILL.md` is complete or it is absent. Skills land with a plugin
entry and a README row.

Write the practice the industry uses. The homelab is a test harness.
It is not a template and its inventory does not belong here.
