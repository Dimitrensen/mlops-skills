# Changelog

All notable changes to this project are documented here.

## [Unreleased]

### Added

- Scripts on the weekly skills: `eval_gate.py` and `alias_plan.py`
  (registry), `pipeline.py` (Kubeflow compile), `serve_alias.py`
  (alias vs endpoint). Illustration stack in
  `skills/ml-pipelines/references/stack.md`.
- Validator runs the stdlib CLIs and, when `kfp` is installed,
  compiles the illustration pipeline.

## [0.2.0] — 2026-12-04

### Added

- Thirteen complete skills covering the MLOps lifecycle:
  `ml-solution-design`, `data-ingestion`, `data-validation`,
  `feature-engineering`, `experiment-tracking`, `model-training`,
  `model-registry`, `ml-pipelines` (Kubeflow first), `model-serving`,
  `model-monitoring`, `ml-secops`, `agentic-mlops`,
  `mcp-server-engineering`.

### Changed

- README is a short catalogue: table, mermaid chain, install.
- Skill shape is a short procedure (when to use, numbered steps,
  related skills). Dual-mode Learn/Troubleshoot and eval JSON are
  gone.
- Validator checks the flat tree and frontmatter only.

### Removed

- Empty domain folders, evals, Arjun-style authoring and
  troubleshooting docs.

## [0.1.0]

Repository identity, Claude plugin, SHA-256 CI checkout fix, and
the first `agentic-mlops` skill.
