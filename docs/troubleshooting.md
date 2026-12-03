# Investigation methodology

Shared by every skill's troubleshooting path. Skills point here. They do not
restate this procedure.

## Rules

- Never invent log lines, metrics, traces, GPU stats, or tracking runs.
- Label every finding **confirmed**, **suspected**, or **unknown**.
- Prefer read-only diagnostics. Propose mutating commands and wait.
- Distinguish the MCP server (exposes tools) from the agent (decides).
- Default mutating tools to dry-run / draft. Propose apply; wait for named approval.

## Procedure

1. **Frame the problem.** Affected model, service, run, environment, time window.
2. **Name the evidence source.** Which log, metric, event, tracking URI, GPU
   stat, or pipeline step would actually answer the question.
3. **Collect evidence.** If it is missing, say so and give the next diagnostic
   command. Do not fill the gap from memory.
4. **Correlate.** Data → training → registry → serving → infra. A serving 5xx
   is often a bad artifact, a missing feature, or a GPU OOM — not "restart the
   pod".
5. **Hypothesise.** Rank hypotheses by how cheap they are to falsify.
6. **Act small.** Smallest reversible change. Read-only first.
7. **Verify.** State the check that would prove the fix. Name remaining unknowns.

## Report

Every troubleshooting run ends with:

1. Problem summary
2. Evidence collected (and evidence still missing)
3. Findings, each tagged confirmed / suspected / unknown
4. Likely root cause and confidence
5. Recommended actions
6. Verification steps
7. Remaining unknowns
