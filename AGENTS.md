# AGENTS.md

Guidance for AI agents (and humans) working in this repository. `README.md` is
the public catalogue. This file is the contract for changing it.

## What this repo is

A collection of MLOps Agent Skills organised around the machine learning
lifecycle. Canonical path: `skills/<domain>/<skill-name>/SKILL.md`.

Early access: the eleven domains are locked. Skills land complete. Empty
`SKILL.md` stubs are forbidden.

## The shape of every skill

1. **Frontmatter** — `name` (equals the folder), `description` (third person,
   `Use this whenever…`, `For X use \`sibling\``), `license: MIT`.
2. **Intro** — one or two paragraphs, ending in a single **bold principle line**.
3. **Mode** — first numbered section chooses Learn or Troubleshoot from the
   user utterance.
4. **5–6 numbered `## N. Imperative heading` sections** — each explains why,
   and ends with `**Done when:**` an observable condition.
5. **`## Report`** — decisions made, and the honest remaining gap.

Detail: [`docs/authoring-skills.md`](docs/authoring-skills.md).
Investigation: [`docs/troubleshooting.md`](docs/troubleshooting.md).

## Rules

- **One responsibility per skill.** Cross-reference siblings by name.
- **Be opinionated and explain why.**
- **Principles over vendors.** MLflow, Kubeflow, PyTorch, CUDA illustrate.
  Vendor syntax lives in `references/`.
- **Never invent evidence.** Missing logs stay missing. Name the next command.
- **Read-only first.** Propose mutating commands; do not run them unasked.
- **No placeholders, no homelab secrets, no emoji in `SKILL.md`.**
- **Audience is MLOps engineers.** Teach when asked. Do not talk down.

## Before committing

```bash
python scripts/check-skills.py
```

When you add a skill, also add its path to `.claude-plugin/plugin.json`, a
README catalogue row, and `evals/<skill>.json`.

## Locked domains

`foundations`, `data-engineering`, `model-training`, `experiment-tracking`,
`ml-pipelines`, `model-serving`, `ml-observability`, `gpu-infrastructure`,
`cloud-mlops`, `agentic-mlops`, `ml-secops`.

Do not add a twelfth domain. Reliability, capacity, and cost fold into GPU,
serving, and observability. Security is `ml-secops`.
