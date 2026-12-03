---
name: agentic-mlops-automation
description: Drives ML infrastructure changes through an agent while keeping apply behind a human-reviewed dry-run. Use this whenever the user mentions agentic MLOps, Ansible check mode, dry-run playbooks, agentic CI/CD, MCP tools changing the cluster, or "just apply it". For designing the MCP server itself use `mcp-server-engineering`.
license: MIT
---

# Agentic MLOps automation

An agent with `ansible-playbook`, `kubectl`, or an MCP tool can change a
training cluster as easily as it can read it. The failure is not a sloppy
comment in YAML. It is an apply nobody reviewed, against inventory the agent
inferred. Agentic MLOps is the procedure that keeps the agent as investigator
and drafter, and keeps apply as a privilege.

**Dry-run is the product. Apply is a privilege the human grants per change.**

## 1. Choose Learn or Troubleshoot

**Learn** when the user asks what agentic MLOps is, how an MCP server differs
from the agent, why check-mode exists, or how an agent should touch CI/CD.

**Troubleshoot** when a playbook ran for real, a workflow mutated an
environment, an MCP tool was called with `check=false`, or a node disappeared
after an agent session. Follow [docs/troubleshooting.md](../../../docs/troubleshooting.md).
Never invent playbook output, inventory, or workflow logs.

**Done when:** the mode is stated in one sentence.

## 2. Separate the agent from the tools

Three roles, never collapsed:

| Role | Owns |
| ---- | ---- |
| MCP server (or CLI) | The tool surface: ping, syntax-check, check-mode, apply |
| Agent | Which tool to call, with which arguments |
| Human | Blast radius. Whether apply is allowed this time |

Default arguments on mutating tools must be check / dry-run. A server that
defaults `check=false` is misconfigured; say so and stop. If the agent cannot
name the tool, its default, and whether that default mutates, it does not call
it.

**Done when:** every proposed call is labeled read-only, check/dry-run, or
mutating.

## 3. Prove reachability before acting

Name the playbook, workflow file, or manifest. Confirm it exists in an allowed
tree. List the tools actually connected in this session. Do not invent hosts,
inventories, or tool names from a previous chat.

Read-only reconnaissance first: inventory graph, syntax-check, `kubectl get`,
workflow file contents. Commands: [references/check-mode.md](references/check-mode.md).

**Done when:** the target path is on disk, or the missing path is named and
work stops.

## 4. Dry-run first, every time

Run check / diff and paste the evidence. Ansible `--check --diff` is the
default. `kubectl diff` before `kubectl apply`. For CI, read the workflow file;
do not `workflow_dispatch` a job that deploys.

Some Ansible modules cannot dry-run. If the check output says the module
skipped or always reports changed, stop and say the dry-run is untrustworthy.
That is a finding, not a reason to apply.

**Done when:** check/diff output is in the report, or the skill has stated that
this tool cannot dry-run and has not applied.

## 5. Apply only after named approval

`"just apply it"`, `"you have permission"`, `"do whatever"` is not approval.
Approval names the artifact and the environment: *apply `site.yml` to staging
with `--limit gpu-workers`*. Anything wider is a new request.

After an allowed apply, do not trust the agent's memory of what changed.
Re-read the platform (pod list, Ansible recap, workflow run URL). Label each
finding confirmed, suspected, or unknown.

**Done when:** no mutating call was made, or the user named artifact plus
environment and the apply output is quoted.

## Report

State the mode, the tool surface in this session, every call labeled
read-only / check / mutating, the dry-run evidence, whether apply happened,
and the verification. Name the honest gap: usually an MCP default that
mutates, a module that cannot check-mode, or an apply that was requested
without a named environment.
