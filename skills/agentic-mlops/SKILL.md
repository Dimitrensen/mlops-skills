---
name: agentic-mlops
description: Puts an agent on the same control plane as any other producer — identity, least privilege, promotion gates, audit. Use this whenever the user mentions an agent training or promoting a model, MCP tools on the platform, or skipping staging. For building an MCP server use `mcp-server-engineering`.
license: MIT
---

# Agentic MLOps

Teams already have a control plane for models: a registry with
aliases, a pipeline that evaluates before promote, a deploy path
with canary and rollback, and an audit of who moved what. An agent
that can call those systems is another producer on that plane. The
failure is that chat becomes a back door around the gates every
other job has to pass.

**The agent inherits the platform's identity, gates, and audit.**

## When to use

- An agent that would train, register, promote, or deploy.
- MCP tools on the tracking server, registry, or cluster.
- A request to skip staging, or to "just ship it" from chat.

## 1. Put the agent on the existing plane

Industry practice treats agents like code and like jobs: versioned,
permissioned, and reviewed. That means a per-agent identity,
least-privilege credentials, and the same promotion path a CI job
uses.

MCP is the wiring: a standard way to expose tracking, registry,
pipelines, and serving as tools. It is not the control plane.
Policy still lives in the registry, the pipeline, and the
environment protection on the deploy job. See
[references/control-plane.md](references/control-plane.md).

Building the server itself is
[mcp-server-engineering](../mcp-server-engineering/SKILL.md).

## 2. Scope every tool: read, gated mutate, irreversible

| Class | Examples | Default |
| ----- | -------- | ------- |
| Read | list runs, get version, describe endpoint | allowed |
| Gated mutate | Staging alias, open a PR, queue a train job | draft, then named approval |
| Irreversible | Production alias, prod deploy, delete a version | stop and escalate |

Read-only credentials on platform MCP servers are the production
default. A mutating tool that cannot dry-run or open a reviewable
artifact (PR, eval report, `kubectl diff`) is unsafe to expose.

Label every proposed call before making it.

## 3. Promote and deploy through the same gates as CI

A model becomes Production because the registry transition, the
eval suite, and the environment protection on the deploy job all
passed — the same checks a human-triggered pipeline would run.

The agent may draft the eval, open the PR, or request the alias
change. It does not set a Production alias, flip a serving traffic
split, or dispatch a prod workflow from chat.

Any promote/deploy plan names the existing gate it will pass
through. See [model-registry](../model-registry/SKILL.md) and
[model-serving](../model-serving/SKILL.md).

## 4. Stop for a named human at the point of risk

Blanket permission ("just do it", "you have access") is not a
gate. Approval names the artifact and the environment: *set
`claims-severity` v12 alias `staging`*, *merge the serving PR to
the prod environment*.

The reviewer is not the same agent that proposed the change.

## 5. Audit what happened

Quote the platform record (run id, alias move, workflow run), not
the chat transcript, as evidence. Missing logs stay missing. The
next command is the registry or pipeline read for that id.

## Related skills

Upstream: [mcp-server-engineering](../mcp-server-engineering/SKILL.md)
(the tools).
Touches: [model-registry](../model-registry/SKILL.md),
[ml-pipelines](../ml-pipelines/SKILL.md),
[model-serving](../model-serving/SKILL.md).
See also: [ml-secops](../ml-secops/SKILL.md) for who may set
production.
