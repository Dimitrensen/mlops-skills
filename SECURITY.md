# Security Policy

This repository ships Markdown instructions for AI agents and a small Python
validator. It runs no service and has no runtime dependencies. The threat model
is the content itself and what an agent does after reading it.

## What counts as a security issue

- A skill that instructs an agent to do something destructive: delete models,
  force-push, drop a registry, disable a safety control, or run a command whose
  blast radius is wider than the text implies.
- A skill that instructs an agent to do something insecure: skip TLS, hardcode a
  credential, grant a wildcard IAM policy, or weaken an existing control.
- A real credential, hostname, or connection string in the repository. Examples
  must be obviously fake. Homelab details stay out of this repo.
- A change to `scripts/` that executes untrusted input, reaches the network, or
  writes outside the repository.

Ordinary content errors — a wrong flag, an outdated API, a stale link — are not
security issues. Open a normal GitHub issue for those.

## Reporting

Report privately through GitHub Security Advisories:

https://github.com/Dimitrensen/mlops-skills/security/advisories/new

Include the file path, the specific text, and what an agent following it would
do. Do not open a public issue for an exposed credential.

## Response

Reports are reviewed on a best-effort basis. Confirmed issues are fixed on
`main`. An exposed credential must be treated as compromised and rotated.

## Supported versions

`main` is the only supported branch.
