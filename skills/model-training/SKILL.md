---
name: model-training
description: Runs a training job that can resume, tune, and explain itself (HPO and distributed as needed). Use this whenever the user mentions training jobs, Optuna, DDP, CUDA OOM, or a model that will not learn. For logging the run use `experiment-tracking`.
license: MIT
---

# Model training

Training is a job with inputs (data URI, config, code SHA) and
outputs (an artifact and metrics). A notebook can prototype. The
thing that lands in the registry is the job, because the job can be
retried, parameterized, and scheduled.

**The job is the unit of work — resumable, parameterized, observable.**

## When to use

- Training jobs, Optuna / HPO, DDP, mixed precision.
- CUDA OOM, a model that will not learn, a run that cannot resume.
- Right-sizing GPUs or stopping a search that is not moving.

## 1. Define the job before the algorithm

Inputs: snapshot URI from [data-ingestion](../data-ingestion/SKILL.md),
fitted-or-to-fit transform from
[feature-engineering](../feature-engineering/SKILL.md), a config
(hyperparameters, seed, max epochs). Outputs: model artifact, metrics
dict, the tracking run id. The same entrypoint runs locally, on a
GPU node, and inside a Kubeflow component.

Checkpoint on an interval so a preempted job resumes. A job that can
only start from epoch 0 is not production training.

## 2. Log from inside the job

The trainer writes to tracking itself. See
[experiment-tracking](../experiment-tracking/SKILL.md). If logging is
a wrapper the job does not know about, crashed jobs leave empty runs
and successful jobs leave runs with no artifact.

## 3. HPO is a search over the same job

Optuna (or the platform tuner) calls the same entrypoint with a
different config. Each trial is a tracking run under the same
experiment. The search objective is the design metric on validation,
plus a constraint on the protected slice. Early-stop trials that
cannot beat the current champion by a margin that would survive
eval.

Distributed training (DDP, FSDP) is for models or batches that do
not fit one node. It is not a default. Start on one GPU, then scale
the job.

## 4. When the model will not learn

Work the list in order:

1. **Data** — label rate, leakage, split in time. Confirm the
   validation report passed.
2. **Target and metric** — the loss matches the decision (ranking vs
   calibration vs thresholded class).
3. **Scale** — learning rate, batch size, whether the transform is
   fitted.
4. **Capacity** — underfit vs overfit on the train/val gap.

A random-label sanity check (performance should collapse) is cheaper
than a week of architecture search.

## 5. CUDA OOM and cost

OOM: lower batch size, gradient accumulation, mixed precision, then
a smaller model. Do not "just request 8 GPUs" until the single-GPU
job is understood.

Cost: pick the smallest GPU that holds the batch, cap the search
with a trial budget, stop on plateau. Spot/preemptible nodes are
fine when checkpoints exist.

## Related skills

Upstream: [feature-engineering](../feature-engineering/SKILL.md).
Downstream: [experiment-tracking](../experiment-tracking/SKILL.md),
then [model-registry](../model-registry/SKILL.md).
See also: [ml-pipelines](../ml-pipelines/SKILL.md) to schedule and
retry the job.
