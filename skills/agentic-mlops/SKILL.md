---
name: agentic-mlops
description: Puts an AI agent on the same ML control plane as any other producer — identity, least privilege, promotion gates, audit. Use this whenever the user mentions agentic MLOps, an agent training or promoting a model, MCP tools on the ML platform, chat-to-prod deploys, or skipping staging. For building an MCP server itself use `mcp-server-engineering`.
license: MIT
---

# Agentic MLOps

Teams already have a control plane for models: a registry with stages, a
pipeline that evaluates before promote, a deploy path with canary and
rollback, and an audit of who moved what. An agent that can call those
systems is another producer on that plane. The failure is not that the
agent is inaccurate. It is that chat becomes a back door around the gates
every other job has to pass.

**The agent inherits the platform's identity, gates, and audit. It does not
get a side channel.**

## 1. Choose Learn or Troubleshoot

**Learn** when the user asks what agentic MLOps is, how it differs from
handing an LLM cloud credentials, where MCP fits, or how an agent should
promote or deploy.

**Troubleshoot** when an agent trained, registered, promoted, or deployed
outside the normal path, or production moved after a chat session. Follow
[docs/troubleshooting.md](../../docs/troubleshooting.md). Never invent
registry stages, eval scores, or workflow runs.

**Done when:** the mode is stated in one sentence.

## 2. Put the agent on the existing control plane

Industry practice treats agents like code and like jobs: versioned,
permissioned, and reviewed. That means a per-agent identity, least-privilege
credentials, and the same promotion path a CI job uses.

MCP is the wiring: a standard way to expose tracking, registry, pipelines,
and serving as tools. It is not the control plane. Policy still lives in
the registry, the pipeline, and the environment protection on the deploy
job. See [references/control-plane.md](references/control-plane.md).

**Done when:** the agent is described as a producer on the platform, not as
a user with admin keys.

## 3. Scope every tool: read, gated mutate, irreversible

Classify each connected tool before calling it:

| Class | Examples | Default |
| ----- | -------- | ------- |
| Read | list runs, get version, describe endpoint | allowed |
| Gated mutate | Staging transition, open a PR, queue a train job | draft, then named approval |
| Irreversible | Production alias, prod deploy, delete a version | stop and escalate |

Read-only credentials on platform MCP servers are the production default.
A mutating tool that cannot dry-run or open a reviewable artifact (PR, eval
report, `kubectl diff`) is unsafe to expose to an agent.

**Done when:** every proposed call is labeled read, gated, or irreversible.

## 4. Promote and deploy through the same gates as CI

A model does not become Production because the agent said the metrics look
good. It becomes Production because the registry transition, the eval suite,
and the environment protection on the deploy job all passed — the same
checks a human-triggered pipeline would run.

The agent may draft the eval, open the PR, or request the stage transition.
It does not set a Production alias, flip a serving traffic split, or
dispatch a prod workflow from chat.

**Done when:** any promote/deploy plan names the existing gate (registry
stage, required review, environment protection) it will pass through.

## 5. Stop for a named human at the point of risk

Blanket permission ("just do it", "you have access") is not a gate.
Approval names the artifact and the environment: *transition `fraud-scorer`
v12 to Staging*, *merge the serving PR to the prod environment*.

The reviewer is not the same agent that proposed the change. Industry
incident reviews keep proposing and approving apart for a reason.

**Done when:** no irreversible call was made, or the user named artifact
plus environment and the platform record of the change is quoted.

## Report

State the mode, the agent's identity and tool scope in this session, every
call labeled read / gated / irreversible, which existing gate would apply,
whether anything mutated, and the verification from the registry or serving
plane. Name the honest gap: usually an agent using personal cloud keys, a
Production transition from chat, or a missing eval report.
