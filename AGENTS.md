# AGENTS.md

Contract for changing this repository. `README.md` is the public catalogue.

## What this is

Thirteen Agent Skills for the MLOps lifecycle. Canonical path:
`skills/<skill-name>/SKILL.md`. Flat. Nested `skills/<domain>/<skill>/`
is rejected.

Skills land complete. Empty `SKILL.md` stubs are forbidden. LLMOps is
out of scope.

## Audience

MLOps engineers. Teach the control plane the industry already uses
(registry aliases, eval gates, environment protection, audit). The
author's homelab is a test harness, not a template.

## Shape of every skill

1. **Frontmatter** — `name` equals the folder; `description` is third
   person, contains `Use this`, points at a sibling with
   `For X use \`sibling\``; `license: MIT`.
2. **Intro** — one or two paragraphs, ending in a bold principle line.
3. **When to use** — the utterances that should load this skill.
4. **Numbered procedure** — why, then what to do. One vendor as
   illustration.
5. **Related skills** — upstream / downstream.

Optional `references/` for vendor syntax that would bloat `SKILL.md`.
Optional `scripts/` for small CLIs the agent can run. Default to
dry-run; `--apply` is opt-in. Stdlib if the check can be stdlib.

## Rules

- One responsibility per skill. Cross-reference siblings by name.
- Be opinionated and explain why.
- Principles over vendors. MLflow, Kubeflow, KServe, GitHub illustrate.
- Never invent evidence. Missing logs stay missing. Name the next command.
- Read-only first. Propose mutating commands; do not run them unasked.
- No placeholders, no homelab secrets, no emoji in `SKILL.md`.

## Before committing

```bash
python scripts/check-skills.py
```

Also add the path to `.claude-plugin/plugin.json` and a row to the
README table.
