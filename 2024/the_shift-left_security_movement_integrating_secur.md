---
id: hur-2024-kubectl-diff-exit
status: draft
archive_year: 2024
category: DevOps
labels:
- DevOps
- Kubernetes
- CI/CD
description: Handle all three kubectl diff outcomes in a review job without hiding an API failure or exposing sensitive manifest values.
---

# Why kubectl diff turns a perfectly good pull request red

A developer changes the replica count from two to three. The review job prints exactly that change and exits with status one. The next developer adds `|| true` to make the job green. Now an expired cluster credential gets a green tick too.

The command has three outcomes. A shell pipeline that recognises only success and failure loses the distinction the reviewer needs most.

## Capture the status before another command runs

Use a dedicated review context and a sanitised manifest containing no secrets. The following shell example treats a visible change as a successful preview that still needs review. It performs no deployment.

```bash
set -eu
rc=0
kubectl diff -f review.yaml || rc=$?
case "$rc" in
  0) echo "No differences" ;;
  1) echo "Changes detected. Review the diff." ;;
  *) echo "Preview failed" >&2
     exit "$rc" ;;
esac
```

The command on the left of `||` can return a nonzero status without ending this script under `set -e`. The assignment immediately saves that status. Zero means no differences, one means differences and a higher value signals an error. A custom external diff program must follow the same convention.

## Give the preview three fixtures

Try an unchanged lab manifest, the same file with a replica change and a deliberately invalid manifest. Check the job result as well as its output. The third case must fail. If the pipeline only tests the changed file, a broken error path can go unnoticed for months.

For a drift check you might deliberately fail on status one. Keep a separate explanation for an unavailable API. Server-side dry runs also need appropriate authorisation even when nothing is persisted.

Keep the diff in a restricted review channel. Manifests and live values can contain sensitive information. A preview should help a reviewer decide whether to approve a change without turning the build log into another copy of private configuration.

[kubectl diff exit status](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/)
