# Installation

Skills follow the [Agent Skills](https://agentskills.io) format. Any compatible
agent can load them.

This repository is early access. Installing it today gives you the catalogue
and authoring standard. Individual skills land on `main` as they are completed.

## Any harness (skills CLI)

```bash
npx skills add Dimitrensen/mlops-skills
```

`--skill <name>` installs one skill once it exists.

```bash
npx skills update
```

refreshes skills you already installed.

## Claude Code

```text
/plugin marketplace add Dimitrensen/mlops-skills
/plugin install mlops-skills@Dimitrensen
```

Or copy a single skill:

```bash
cp -r skills/foundations/ml-fundamentals ~/.claude/skills/
```

(after that skill exists).

## Codex, Cursor, Copilot, Gemini, others

Point the agent at this repository, or copy `skills/<domain>/<skill>/` into the
directory your harness documents (`.agents/skills/`, `.claude/skills/`,
`.cursor/skills/`, …).

Google Antigravity wants a flat `.agents/skills/<skill>/` tree. That layout is
generated on demand and is not committed. When the generator lands, the command
will be `python scripts/build-antigravity.py`.
