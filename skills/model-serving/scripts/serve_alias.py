#!/usr/bin/env python3
"""Check that a serving endpoint tracks the registry alias.

`check` is stdlib when you pass both versions (the usual 'registered
but prod still serves v3' case). MLflow is optional to resolve the
alias. `serve` loads the alias behind a small FastAPI app.

Examples:

    python serve_alias.py check --alias-version 12 --endpoint-version 12
    python serve_alias.py check --alias-version 12 --endpoint-version 3
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check", help="compare alias version to endpoint version")
    check.add_argument("--alias-version", default="", help="version the alias points at")
    check.add_argument("--endpoint-version", default="", help="version the endpoint reports")
    check.add_argument("--name", default="", help="registered model name (MLflow lookup)")
    check.add_argument("--alias", default="champion", help="alias to resolve (with --name)")
    check.add_argument("--tracking-uri", default="")

    serve = sub.add_parser("serve", help="load models:/name@alias with FastAPI")
    serve.add_argument("--name", required=True)
    serve.add_argument("--alias", default="champion")
    serve.add_argument("--tracking-uri", default="")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    return parser


def resolve_alias(name: str, alias: str, tracking_uri: str) -> str:
    try:
        import mlflow
        from mlflow.tracking import MlflowClient
    except ImportError as exc:
        raise SystemExit("pip install mlflow  # required to resolve --name/--alias") from exc
    if tracking_uri:
        mlflow.set_tracking_uri(tracking_uri)
    mv = MlflowClient().get_model_version_by_alias(name, alias)
    return str(mv.version)


def run_check(args: argparse.Namespace) -> int:
    alias_version = args.alias_version
    if args.name:
        alias_version = resolve_alias(args.name, args.alias, args.tracking_uri)
    if not alias_version:
        print(json.dumps({"ok": False, "error": "provide --alias-version or --name"}), file=sys.stderr)
        return 2
    payload: dict[str, Any] = {
        "alias": args.alias,
        "alias_version": str(alias_version),
        "endpoint_version": args.endpoint_version or None,
        "aligned": None,
    }
    if args.endpoint_version:
        payload["aligned"] = str(alias_version) == str(args.endpoint_version)
        print(json.dumps(payload, indent=2))
        return 0 if payload["aligned"] else 1
    print(json.dumps(payload, indent=2))
    return 0


def run_serve(args: argparse.Namespace) -> int:
    try:
        import mlflow
        import uvicorn
        from fastapi import FastAPI
    except ImportError as exc:
        raise SystemExit("pip install mlflow fastapi uvicorn  # required for serve") from exc
    if args.tracking_uri:
        mlflow.set_tracking_uri(args.tracking_uri)
    uri = f"models:/{args.name}@{args.alias}"
    model = mlflow.pyfunc.load_model(uri)
    version = resolve_alias(args.name, args.alias, args.tracking_uri)
    app = FastAPI(title=args.name)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"name": args.name, "alias": args.alias, "version": version, "uri": uri}

    @app.post("/predict")
    def predict(body: dict[str, Any]) -> dict[str, Any]:
        instances = body.get("instances")
        if instances is None:
            return {"error": "JSON body must include 'instances'"}
        prediction = model.predict(instances)
        if hasattr(prediction, "tolist"):
            prediction = prediction.tolist()
        return {
            "name": args.name,
            "alias": args.alias,
            "version": version,
            "predictions": prediction,
        }

    uvicorn.run(app, host=args.host, port=args.port)
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "check":
        return run_check(args)
    return run_serve(args)


if __name__ == "__main__":
    sys.exit(main())
