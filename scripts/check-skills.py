#!/usr/bin/env python3
"""Validate the skills tree.

Early access: zero SKILL.md files is valid. Domain folders must match the
locked catalogue. When a skill lands, this script enforces frontmatter,
Done-when checkpoints, a Report section, and a plugin.json entry.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
EVALS = ROOT / "evals"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"

EXPECTED_DOMAINS = [
    "foundations",
    "data-engineering",
    "model-training",
    "experiment-tracking",
    "ml-pipelines",
    "model-serving",
    "ml-observability",
    "gpu-infrastructure",
    "cloud-mlops",
    "agentic-mlops",
    "ml-secops",
]


def fail(failures: list[str], message: str) -> None:
    failures.append(message)


def check_domains(failures: list[str]) -> None:
    if not SKILLS.is_dir():
        fail(failures, "missing skills/ directory")
        return
    found = sorted(
        p.name for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    extra = [name for name in found if name not in EXPECTED_DOMAINS]
    missing = [name for name in EXPECTED_DOMAINS if name not in found]
    for name in extra:
        fail(failures, f"unexpected domain folder: skills/{name}")
    for name in missing:
        fail(failures, f"missing domain folder: skills/{name}")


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
    body = text[match.end() :]
    if "## Report" not in body:
        fail(failures, f"{path}: missing ## Report")
    if "**Done when:**" not in body:
        fail(failures, f"{path}: missing **Done when:** checkpoint")
    if body.count("```") % 2:
        fail(failures, f"{path}: unbalanced code fences")
    return folder


def check_eval(skill_name: str, failures: list[str]) -> None:
    path = EVALS / f"{skill_name}.json"
    if not path.is_file():
        fail(failures, f"missing evals/{skill_name}.json")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(failures, f"{path}: invalid JSON ({exc})")
        return
    if data.get("skill_name") != skill_name:
        fail(failures, f"{path}: skill_name must equal {skill_name!r}")
    cases = data.get("evals")
    if not isinstance(cases, list) or len(cases) != 3:
        fail(failures, f"{path}: evals must be a list of exactly 3 cases")
        return
    required = {"id", "prompt", "expected_output", "files"}
    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            fail(failures, f"{path}: eval {index} is not an object")
            continue
        missing = required - case.keys()
        if missing:
            fail(failures, f"{path}: eval {index} missing {sorted(missing)}")
        if str(case.get("id")) != str(index):
            fail(failures, f"{path}: eval {index} id must be {index!r}")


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
    check_domains(failures)
    skill_files = sorted(SKILLS.glob("*/*/SKILL.md"))
    names: list[str] = []
    for path in skill_files:
        name = check_skill(path, failures)
        if name:
            names.append(name)
            check_eval(name, failures)
    check_plugin(names, failures)
    if failures:
        print("check-skills: FAIL")
        for item in failures:
            print(f"  - {item}")
        return 1
    print(f"check-skills: OK ({len(names)} skill(s), {len(EXPECTED_DOMAINS)} domains)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
