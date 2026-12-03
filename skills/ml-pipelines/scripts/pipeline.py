#!/usr/bin/env python3
"""Compile a Kubeflow Pipelines v2 DAG: train -> eval gate -> register.

This is the wiring, not a trainer. `train` writes a metrics JSON in the
same shape `eval_gate.py` reads. `evaluate` is the gate. `register` runs
only when the gate passes and prints a plan — it does not talk to MLflow.

Compile (needs kfp):

    python pipeline.py --out /tmp/train-and-register.yaml
"""

import argparse
import sys
from pathlib import Path


def build_pipeline():
    from kfp import dsl
    from kfp.dsl import Dataset, Input, Model, Output

    @dsl.component(base_image="python:3.11")
    def train(
        dataset_uri: str,
        val_mae: float,
        model: Output[Model],
        report: Output[Dataset],
    ) -> None:
        import json
        from pathlib import Path

        Path(model.path).mkdir(parents=True, exist_ok=True)
        (Path(model.path) / "source.json").write_text(
            json.dumps({"dataset_uri": dataset_uri}),
            encoding="utf-8",
        )
        Path(report.path).write_text(
            json.dumps({"val_mae": val_mae}),
            encoding="utf-8",
        )

    @dsl.component(base_image="python:3.11")
    def evaluate(report: Input[Dataset], max_val_mae: float) -> bool:
        import json
        from pathlib import Path

        metrics = json.loads(Path(report.path).read_text(encoding="utf-8"))
        return float(metrics["val_mae"]) <= max_val_mae

    @dsl.component(base_image="python:3.11")
    def register(model: Input[Model], model_name: str) -> str:
        return f"plan: register {model.path} as {model_name}@staging"

    @dsl.pipeline(name="train-and-register")
    def train_and_register(
        dataset_uri: str,
        val_mae: float = 12.0,
        max_val_mae: float = 80.0,
        model_name: str = "claims-severity",
    ) -> None:
        trained = train(dataset_uri=dataset_uri, val_mae=val_mae)
        passed = evaluate(
            report=trained.outputs["report"],
            max_val_mae=max_val_mae,
        )
        with dsl.If(passed.output == True):  # noqa: E712 — KFP compares the channel
            register(model=trained.outputs["model"], model_name=model_name)

    return train_and_register


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", required=True, type=Path, help="compiled IR YAML path")
    args = parser.parse_args(argv)
    try:
        from kfp import compiler
    except ImportError:
        print("pip install 'kfp>=2.10,<3'  # required to compile", file=sys.stderr)
        return 2
    args.out.parent.mkdir(parents=True, exist_ok=True)
    compiler.Compiler().compile(build_pipeline(), package_path=str(args.out))
    print(args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
