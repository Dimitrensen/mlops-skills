# Contributing

Read [`AGENTS.md`](AGENTS.md) before changing a skill.

## In scope

- A new skill covering one MLOps responsibility no existing skill covers
- A fix to an existing skill (wrong command, missing step, invented claim)
- A `references/` file for vendor syntax that would bloat `SKILL.md`
- A small `scripts/` CLI the agent can run (dry-run default, stdlib if possible)

## Out of scope

- Vendor product tutorials that only work on one cloud or one library
- Duplicate skills that overlap an existing one — extend or cross-reference
- LLMOps (prompts, RAG, agent tracing)
- Homelab hostnames, credentials, or inventory

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` at the top of `skills/` — no
   domain folder.
2. Follow the shape in `AGENTS.md`.
3. Add `./skills/<skill-name>` to `.claude-plugin/plugin.json`.
4. Add a catalogue row to `README.md`.
5. Run `python scripts/check-skills.py` and fix what it reports.

One skill, or one concern, per pull request. The validator must pass.

## Reporting problems

Open a GitHub issue. For a skill that produced bad agent behavior, a
transcript (prompt, which skill loaded, what the agent did) is worth
more than a prose description.
