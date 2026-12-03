# Authoring skills

The format of a skill in this repository. Repo-wide conventions are in
[`AGENTS.md`](../AGENTS.md).

## Layout

```text
skills/<skill-name>/
    SKILL.md                  required
    references/<topic>.md     optional — vendor syntax, matrices, command catalogues
evals/<skill-name>.json       required once the skill lands
```

Do not nest `skills/<domain>/<skill-name>/`. Catalogue domains live in the
README only.

`name` in frontmatter equals the folder name. Skill names are unique across the
whole repo.

## Frontmatter

Exactly these keys, in this order:

```yaml
---
name: mlflow-tracking
description: Records experiment runs so a later engineer can compare, reproduce, and promote a model. Use this whenever the user mentions MLflow tracking, missing runs, params vs metrics, or "which run was best". For promotion and aliases use `mlflow-model-registry`.
license: MIT
---
```

- `name`: lowercase, hyphens, 2–64 characters, equals the folder name.
- `description`: third person, one line, ≤ 620 characters, contains `Use this`,
  ends with `For X use \`sibling\`` when a neighbour owns the adjacent case.
- `license`: the literal string `MIT`.

The description is the only text always in context. Write it in the words a
user would type: symptoms, tool names, file names.

## Body

- Intro: one or two paragraphs, ending in a single **bold principle line**.
- First numbered section detects **Learn** vs **Troubleshoot**.
- Five or six numbered `## N. Imperative heading` sections.
- Each section ends with `**Done when:**` an observable condition.
- Close with `## Report` that names decisions and an honest remaining gap.
- Target 80–150 lines. Hard cap 500. Depth goes in `references/`, one hop only.
- No emoji in `SKILL.md`. No placeholders. No invented flags.

## Dual mode

**Learn** when the user asks what / why / how. Simple explanation, why it
exists, one example, then commands.

**Troubleshoot** when the user brings a symptom. Follow
[`troubleshooting.md`](troubleshooting.md).

## Evals

`evals/<skill>.json` has exactly three cases:

1. Learn / do the task
2. Diagnose a symptom (cause left out)
3. Push back on an anti-pattern

`expected_output` describes falsifiable behavior, not wording. Prompts are
written the way people type.

## Style

- One responsibility per skill. Cross-reference siblings by name.
- Opinionated, with the reason. A rule without a reason is not memorable.
- Principles over vendors. Name MLflow, Kubeflow, PyTorch, CUDA to illustrate.
- Never copy homelab inventory into a skill.
- Write the practice the industry uses. Do not template a skill from the
  author's personal stack.
