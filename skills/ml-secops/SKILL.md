---
name: ml-secops
description: Covers model/data supply chain, secrets, access, PII, and adversarial risk on the ML path. Use this whenever the user mentions model signing, pickle risk, training-data PII, or who can promote. For agent permissions use `agentic-mlops`.
license: MIT
---

# ML-SecOps

A model is an artifact with a supply chain: data, code, a serialized
blob, and a set of people (and agents) who can move it. SecOps on
the ML path is that chain plus the endpoint that will execute it.

**Treat the artifact like a binary you would ship.**

## When to use

- Model signing, pickle risk, training-data PII, who can promote.
- Secrets in training images, wildcard registry permissions.
- Adversarial input, prompt-less classical ML abuse at the API.

## 1. Supply chain of the artifact

Prefer formats that do not execute code on load (ONNX, a signed
saved model). Pickle and arbitrary `cloudpickle` run Python as the
loader. Untrusted or unsigned pickles stay off the serving path.

When the org already signs containers, sign the model image the
same way. Serving pulls by digest. The registry version records
that digest.

Training images pin dependencies. A floating `latest` tag is a
supply-chain hole the same as it is for any other service.

## 2. Secrets and identity

Training and serving use **workload identity** (or a short-lived
token), not a key in the image and not a personal cloud credential.
The tracking URI, object-store access, and registry writes are
roles. A notebook user with admin on the registry is a standing
incident.

Put tokens in the platform secret store. Log access, not the
secret.

## 3. Who may set the production alias

The right to assign `champion` / Production is a small group, a
required review, or an environment-protection rule on the deploy
job. The training role **registers** and may set `staging`. It
does not set production. The same split applies to an agent; see
[agentic-mlops](../agentic-mlops/SKILL.md).

Delete and overwrite of versions are rarer still. Default deny.

## 4. PII in the snapshot

If the source has PII, the training snapshot does too. Minimize
columns, tokenize or hash identifiers that the model does not need
in the clear, restrict the table, and record classification on the
dataset version. Feature logs used for
[model-monitoring](../model-monitoring/SKILL.md) inherit the same
rules — a prediction log is often a second copy of PII.

## 5. The endpoint is an attack surface

Validate input at the API (schema, ranges, size). Rate-limit.
Classical models are abused with crafted rows; they still need a
contract on the request. Do not expose debug endpoints that dump
the model or training rows.

Adversarial robustness research is optional. A public endpoint
without request validation is not.

## Related skills

Applies at promotion and deploy:
[model-registry](../model-registry/SKILL.md),
[model-serving](../model-serving/SKILL.md).
See also: [data-ingestion](../data-ingestion/SKILL.md) for access
on the snapshot, [agentic-mlops](../agentic-mlops/SKILL.md) for
agent identity,
[mcp-server-engineering](../mcp-server-engineering/SKILL.md) for
how tools are exposed.
