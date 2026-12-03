#!/usr/bin/env python3
"""Fail if a metrics JSON misses the thresholds from the design.

Exit 0 when every --max / --min holds, 1 when a check fails, 2 on usage
error. Stdlib only. The pipeline evaluate step and alias_plan.py use the
same rules.

Example:

    python eval_gate.py --metrics metrics.json \\
        --max val_mae=80 --min val_recall=0.7
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def parse_threshold(raw: str) -> tuple[str, float]:
    name, sep, value = raw.partition("=")
    if not sep or not name.strip():
        raise ValueError(f"threshold must be name=number, got {raw!r}")
    return name.strip(), float(value)


def load_metrics(path: Path) -> dict[str, float]:
    payload: Any = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("metrics JSON must be an object of name -> number")
    metrics: dict[str, float] = {}
    for key, value in payload.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"metric {key!r} is not a number")
        metrics[str(key)] = float(value)
    return metrics


def evaluate(
    metrics: dict[str, float],
    maxima: dict[str, float],
    minima: dict[str, float],
) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    for name, limit in maxima.items():
        actual = metrics.get(name)
        checks.append(
            {
                "metric": name,
                "op": "<=",
                "limit": limit,
                "actual": actual,
                "passed": actual is not None and actual <= limit,
            }
        )
    for name, limit in minima.items():
        actual = metrics.get(name)
        checks.append(
            {
                "metric": name,
                "op": ">=",
                "limit": limit,
                "actual": actual,
                "passed": actual is not None and actual >= limit,
            }
        )
    return checks


def report(checks: list[dict[str, Any]]) -> dict[str, Any]:
    return {"passed": all(item["passed"] for item in checks), "checks": checks}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--metrics", required=True, type=Path, help="JSON object of metric -> number")
    parser.add_argument("--max", action="append", default=[], metavar="NAME=VALUE", help="metric must be <= VALUE")
    parser.add_argument("--min", action="append", default=[], metavar="NAME=VALUE", help="metric must be >= VALUE")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.max and not args.min:
        parser.error("provide at least one --max or --min")
    try:
        maxima = dict(parse_threshold(item) for item in args.max)
        minima = dict(parse_threshold(item) for item in args.min)
        metrics = load_metrics(args.metrics)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"passed": False, "error": str(exc)}), file=sys.stderr)
        return 2
    payload = report(evaluate(metrics, maxima, minima))
    print(json.dumps(payload, indent=2))
    return 0 if payload["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
