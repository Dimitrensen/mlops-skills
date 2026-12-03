#!/usr/bin/env python3
"""Plan a registry alias move after the eval gate passes.

Default is a dry-run: print the plan JSON and exit. --apply talks to
MLflow and is opt-in. Production aliases (champion / production / prod)
also need --allow-production.

Example (no MLflow required):

    python alias_plan.py --name claims-severity --version 12 \\
        --alias staging --metrics metrics.json --max val_mae=80
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from eval_gate import evaluate, load_metrics, parse_threshold, report

PRODUCTION_ALIASES = {"champion", "production", "prod"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--name", required=True, help="registered model name")
    parser.add_argument("--version", required=True, help="version to point the alias at")
    parser.add_argument("--alias", required=True, help="alias to move (staging, champion, ...)")
    parser.add_argument("--metrics", required=True, type=Path, help="eval report JSON")
    parser.add_argument("--max", action="append", default=[], metavar="NAME=VALUE")
    parser.add_argument("--min", action="append", default=[], metavar="NAME=VALUE")
    parser.add_argument("--apply", action="store_true", help="set the alias (needs MLflow)")
    parser.add_argument(
        "--allow-production",
        action="store_true",
        help="required with --apply when the alias is champion/production/prod",
    )
    parser.add_argument("--tracking-uri", default="", help="MLflow tracking URI for --apply")
    return parser


def apply_alias(name: str, alias: str, version: str, tracking_uri: str) -> None:
    try:
        import mlflow
        from mlflow.tracking import MlflowClient
    except ImportError as exc:
        raise SystemExit("pip install mlflow  # required for --apply") from exc
    if tracking_uri:
        mlflow.set_tracking_uri(tracking_uri)
    MlflowClient().set_registered_model_alias(name, alias, version)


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
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 2

    gate = report(evaluate(metrics, maxima, minima))
    plan = {
        "action": "set_alias",
        "name": args.name,
        "alias": args.alias,
        "version": str(args.version),
        "gate": gate,
        "apply": False,
    }
    if not gate["passed"]:
        print(json.dumps(plan, indent=2))
        return 1

    if not args.apply:
        print(json.dumps(plan, indent=2))
        return 0

    if args.alias.lower() in PRODUCTION_ALIASES and not args.allow_production:
        plan["error"] = "refusing production alias without --allow-production"
        print(json.dumps(plan, indent=2))
        return 2

    apply_alias(args.name, args.alias, str(args.version), args.tracking_uri)
    plan["apply"] = True
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
