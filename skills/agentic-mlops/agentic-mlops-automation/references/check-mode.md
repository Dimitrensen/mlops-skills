# Check-mode commands

Vendor illustrations for `agentic-mlops-automation`. The skill owns the
procedure. This file owns the flags.

## Ansible

```bash
ansible-playbook playbook.yml --syntax-check
ansible-playbook playbook.yml --check --diff
ansible-playbook playbook.yml --check --diff --limit <pattern>
# apply only after named approval
ansible-playbook playbook.yml --diff --limit <pattern>
```

`--check` is dry-run. `--diff` shows the proposed change. Some modules ignore
check-mode; treat "changed" with no real diff as untrusted.

An MCP wrapper around `ansible-playbook` must default `check=true`. `check=false`
is apply.

## Kubernetes

```bash
kubectl diff -f manifest.yaml
kubectl get deploy,po,svc -n <namespace>
# apply only after named approval
kubectl apply -f manifest.yaml
```

## CI/CD

```bash
# inspect, do not dispatch
gh workflow view <name> --yaml
gh run list --workflow <name> --limit 5
```

The agent may draft or review a workflow file. It does not
`gh workflow run` a job that deploys, retrains, or promotes unless the user
named that workflow and that environment.
