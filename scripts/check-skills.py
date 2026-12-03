#!/usr/bin/env python3
"""Validate the skills tree.

Layout is flat: skills/<skill-name>/SKILL.md. Nested paths are rejected.
Frontmatter must have name (equals folder), license MIT, and a description
that contains 'Use this' and is at most 620 characters.

Also compiles bundled skill scripts and runs the stdlib CLIs. If kfp is
installed, compiles the illustration pipeline.
"""

from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
REGISTRY_SCRIPTS = SKILLS / "model-registry" / "scripts"
SERVING_SCRIPTS = SKILLS / "model-serving" / "scripts"
PIPELINE_SCRIPT = SKILLS / "ml-pipelines" / "scripts" / "pipeline.py"
PASS_METRICS = REGISTRY_SCRIPTS / "testdata" / "metrics_pass.json"
FAIL_METRICS = REGISTRY_SCRIPTS / "testdata" / "metrics_fail.json"
GATE = ["--max", "val_mae=80", "--max", "slice_region_b_mae=40", "--min", "val_recall=0.7"]


def fail(failures: list[str], message: str) -> None:
    failures.append(message)


def check_layout(failures: list[str]) -> None:
    if not SKILLS.is_dir():
        fail(failures, "missing skills/ directory")
        return
    for path in sorted(SKILLS.glob("*/*/SKILL.md")):
        fail(failures, f"nested skill path is not allowed: {path.relative_to(ROOT)}")


def check_skill(path: Path, failures: list[str]) -> str | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        fail(failures, f"{path}: missing YAML frontmatter")
        return None
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail(failures, f"{path}: frontmatter is not closed")
        return None
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.startswith(" "):
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip("\"'")
    name = meta.get("name", "")
    folder = path.parent.name
    if name != folder:
        fail(failures, f"{path}: name {name!r} != folder {folder!r}")
    if meta.get("license") != "MIT":
        fail(failures, f"{path}: license must be MIT")
    description = meta.get("description", "")
    if not description:
        fail(failures, f"{path}: empty description")
    elif "Use this" not in description:
        fail(failures, f"{path}: description must contain 'Use this'")
    elif len(description) > 620:
        fail(failures, f"{path}: description is {len(description)} chars (max 620)")
    if text[match.end() :].count("```") % 2:
        fail(failures, f"{path}: unbalanced code fences")
    return folder


def run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, check=False, capture_output=True, text=True)


def expect_exit(failures: list[str], args: list[str], code: int) -> None:
    proc = run_cli(args)
    if proc.returncode != code:
        detail = (proc.stderr or proc.stdout).strip() or "(no output)"
        fail(
            failures,
            f"{' '.join(args)}: exit {proc.returncode}, expected {code}: {detail}",
        )


def check_scripts(failures: list[str]) -> None:
    for path in sorted(SKILLS.glob("*/scripts/*.py")):
        try:
            py_compile.compile(str(path), doraise=True)
        except py_compile.PyCompileError as exc:
            fail(failures, str(exc))
    eval_gate = REGISTRY_SCRIPTS / "eval_gate.py"
    alias_plan = REGISTRY_SCRIPTS / "alias_plan.py"
    serve = SERVING_SCRIPTS / "serve_alias.py"
    python = sys.executable
    expect_exit(failures, [python, str(eval_gate), "--metrics", str(PASS_METRICS), *GATE], 0)
    expect_exit(failures, [python, str(eval_gate), "--metrics", str(FAIL_METRICS), *GATE], 1)
    expect_exit(
        failures,
        [
            python,
            str(alias_plan),
            "--name",
            "claims-severity",
            "--version",
            "12",
            "--alias",
            "staging",
            "--metrics",
            str(PASS_METRICS),
            *GATE,
        ],
        0,
    )
    expect_exit(
        failures,
        [
            python,
            str(alias_plan),
            "--name",
            "claims-severity",
            "--version",
            "12",
            "--alias",
            "champion",
            "--metrics",
            str(PASS_METRICS),
            "--apply",
            *GATE,
        ],
        2,
    )
    expect_exit(
        failures,
        [python, str(serve), "check", "--alias-version", "12", "--endpoint-version", "12"],
        0,
    )
    expect_exit(
        failures,
        [python, str(serve), "check", "--alias-version", "12", "--endpoint-version", "3"],
        1,
    )


def check_kfp_compile(failures: list[str]) -> None:
    try:
        import kfp  # noqa: F401
    except ImportError:
        return
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "train-and-register.yaml"
        proc = run_cli([sys.executable, str(PIPELINE_SCRIPT), "--out", str(out)])
        if proc.returncode != 0 or not out.is_file() or out.stat().st_size == 0:
            detail = (proc.stderr or proc.stdout).strip() or "(no output)"
            fail(failures, f"kfp compile failed: {detail}")


def check_plugin(skill_names: list[str], failures: list[str]) -> None:
    if not PLUGIN.is_file():
        fail(failures, "missing .claude-plugin/plugin.json")
        return
    data = json.loads(PLUGIN.read_text(encoding="utf-8"))
    listed = [Path(entry).name for entry in data.get("skills", [])]
    on_disk = set(skill_names)
    in_plugin = set(listed)
    for name in sorted(on_disk - in_plugin):
        fail(failures, f"plugin.json missing skill: {name}")
    for name in sorted(in_plugin - on_disk):
        fail(failures, f"plugin.json lists missing skill: {name}")


def main() -> int:
    failures: list[str] = []
    check_layout(failures)
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    names: list[str] = []
    for path in skill_files:
        name = check_skill(path, failures)
        if name:
            names.append(name)
    check_plugin(names, failures)
    check_scripts(failures)
    check_kfp_compile(failures)
    if failures:
        print("check-skills: FAIL")
        for item in failures:
            print(f"  - {item}")
        return 1
    print(f"check-skills: OK ({len(names)} skill(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
