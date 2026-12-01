# Contributing

Read [`AGENTS.md`](AGENTS.md) before changing a skill. The authoring contract is
in [`docs/authoring-skills.md`](docs/authoring-skills.md).

This repository is **early access**. The domain map is locked. Skills land one
at a time, complete, with evals. Empty `SKILL.md` stubs will be rejected.

## In scope

- A new skill covering one MLOps responsibility that no existing skill covers
- A fix to an existing skill (wrong command, missing checkpoint, invented claim)
- A `references/` file for vendor syntax that would bloat `SKILL.md`
- An eval file for a new or rewritten skill

## Out of scope

- Vendor product tutorials that only work on one cloud or one library
- Duplicate skills that overlap an existing one — extend or cross-reference
- LLMOps (prompts, RAG, agent tracing) until the MLOps foundation is in place
- Copying homelab hostnames, credentials, or inventory into the repo

## Adding a skill

1. Put it under the domain it belongs to: `skills/<domain>/<skill-name>/`.
2. Write `SKILL.md` in the shape in `docs/authoring-skills.md`.
3. Add `evals/<skill-name>.json` with three cases (learn, diagnose, push back).
4. Add `./skills/<domain>/<skill-name>` to `.claude-plugin/plugin.json`.
5. Add a catalogue row to `README.md`.
6. Run `python scripts/check-skills.py` and fix what it reports.

One skill, or one concern, per pull request. The validator must pass.

## Reporting problems

Open a GitHub issue. For a skill that produced bad agent behavior, a transcript
(prompt, which skill loaded, what the agent did) is worth more than a prose
description.
