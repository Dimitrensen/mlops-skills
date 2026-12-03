# Control-plane illustrations

Vendor examples for `agentic-mlops`. The skill owns the procedure. This file
names how common platforms encode the same gates.

## Registry stages

MLflow Model Registry (and equivalents: SageMaker Model Registry, Vertex
Model Registry, Azure ML registries) keep a model version behind aliases
such as `staging` and `champion` (older APIs used stages). Moving an
alias is an auditable event. Production is a named alias that points at
a version.

The agent may request a transition. The platform records who approved it.

## Evaluation as a gate

Promotion is supposed to carry an eval report: quality, regression on
known slices, and a deploy plan (shadow, canary, or champion/challenger).
An agent that promotes on a single aggregate metric is skipping the gate.

## Deploy path

GitHub/GitLab environment protection, Argo CD sync windows, and cloud
"approval for Production" are the same idea: the prod environment requires
a reviewer. The agent opens the change (PR, sync request, pipeline run in
a non-prod environment). A person or a required check releases Production.

## MCP

MCP exposes platform APIs as tools. Production pattern: read-only tools by
default; mutating tools either draft an artifact (PR, eval JSON, diff) or
stop for elicitation before anything irreversible. MCP is plumbing. Skills
and platform policy say how the tools may be used.

## Kubernetes / jobs

`kubectl diff` and a GitOps PR are gated mutates. `kubectl apply` to the
prod serving namespace is irreversible without the environment's approval
path. Training jobs in a non-prod queue are gated mutates; they still need
a named queue and a resource quota, not cluster-admin.
