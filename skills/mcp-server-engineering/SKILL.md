---
name: mcp-server-engineering
description: Builds MCP servers that expose tracking, registry, pipelines, and serving as tools an agent can call. Use this whenever the user is writing or reviewing an MCP server for an ML platform, choosing read vs mutate tools, or wiring dry-run. For putting an agent on the control plane use `agentic-mlops`.
license: MIT
---

# MCP server engineering

An MCP server wraps a platform API as tools. On an ML platform those
tools are tracking, registry, pipelines, serving, maybe the cluster.
The server is plumbing. Policy — who may set Production, what an
eval gate is — stays in the platform.

**The server exposes tools. The platform still owns policy.**

## When to use

- Writing or reviewing an MCP server for MLflow, Kubeflow, KServe,
  or the company's ML API.
- Choosing which tools are read, gated, or omitted.
- Wiring dry-run / check mode for a mutating tool.

## 1. Inventory the APIs the agent actually needs

List the operations a session needs, not the entire REST surface.

Typical read set: list experiments, get run, get model version,
describe endpoint, fetch a pipeline run.

Typical gated set: start a training pipeline in a non-prod queue,
set a **staging** alias, open a PR, write an eval report.

Omit or lock behind an approval the server cannot mint: set
Production / `champion`, prod traffic shift, delete version,
`kubectl apply` to the serving namespace.

How those tools may be used in a session is
[agentic-mlops](../agentic-mlops/SKILL.md).

## 2. Classify every tool in the schema

Each tool declaration carries:

- name and input schema (no free-form shell)
- side effect: read, gated mutate, irreversible
- whether `dry_run` / `check` is implemented

Irreversible tools are absent from the production server, or they
require a ticket id the server verifies against an external
approval record. A tool named `transition_model(name, "Production")`
with the engineer's cloud keys is the failure mode this skill
exists to prevent.

## 3. Dry-run on every mutate

A gated mutate with `check=true` (or `dry_run=true`) returns the
payload it would send — registry request, pipeline spec, `kubectl
diff` — and changes nothing. Default the production client to
check mode. Apply only when the user named the artifact and the
environment.

This matches how serious automation already works (Ansible
`--check`, `kubectl diff`, Terraform plan). MCP should not be
weaker.

## 4. Service identity, least privilege

The server uses a **workload identity** scoped to its tool
classes: read-only for a read server; register + staging for a
dev-mutate server. It does not forward a user's admin token to
prod. Secrets live in the platform secret store, not in the
server's environment file. See [ml-secops](../ml-secops/SKILL.md).

Log every call: actor, tool, redacted args, result, correlation
id. That log is the audit [agentic-mlops](../agentic-mlops/SKILL.md)
will quote.

## 5. Test with a read-only client first

Stand the server up against a non-prod tracking URI. Exercise
list/get tools. Confirm a mutate in check mode returns a plan and
writes nothing. Only then expose a gated mutate, still against
non-prod. Never develop a new tool pointed at the production
registry.

## Related skills

Downstream: [agentic-mlops](../agentic-mlops/SKILL.md) (how an
agent is allowed to call these tools).
See also: [model-registry](../model-registry/SKILL.md),
[ml-pipelines](../ml-pipelines/SKILL.md),
[ml-secops](../ml-secops/SKILL.md).
