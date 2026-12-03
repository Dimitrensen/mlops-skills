# Installation

Skills follow the [Agent Skills](https://agentskills.io) format. Any
compatible agent can load them.

## Any harness (skills CLI)

```bash
npx skills add Dimitrensen/mlops-skills
```

`--skill <name>` installs one skill.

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
cp -r skills/ml-pipelines ~/.claude/skills/
```

## Codex, Cursor, Copilot, Gemini, others

Point the agent at this repository, or copy `skills/<skill>/` into the
directory your harness documents (`.agents/skills/`, `.claude/skills/`,
`.cursor/skills/`, …).
