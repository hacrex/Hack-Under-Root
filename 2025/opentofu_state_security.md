---
id: hur-2025-opentofu-state-security
status: draft
category: Cloud & DevOps
archive_year: 2025
labels:
- OpenTofu
- Infrastructure as Code
- State Management
description: Compare what a reviewer sees in a plan with the access a CI identity needs to state. Practise recovery using a harmless marker.
---

# Why an OpenTofu sensitive output still needs a protected state backend

A reviewer sees `(sensitive value)` in a plan and approves sharing a copy of the state with a second team. That decision gives the team a much larger view than the plan suggested.

Marking a value sensitive changes how OpenTofu displays it in normal output. When a resource needs the value in state, the state still has to carry it. Design permissions around the stored object.

## Try a harmless marker

In a fresh local directory with no remote backend, create a practice configuration containing only these blocks. The deliberately fake value makes the exercise safe to inspect.

```hcl
variable "demo" {
  type      = string
  sensitive = true
  default   = "training-marker-17"
}

output "demo" {
  value     = var.demo
  sensitive = true
}
```

Initialise the practice directory with `tofu init`. Review `tofu plan`, then apply only this isolated example after checking it creates no infrastructure. Compare the ordinary output with the local state using a text editor. With the default unencrypted local state, expect the marker to be present even though normal output conceals it.

A backend that encrypts stored objects changes what someone can read from the underlying storage. An identity authorised to retrieve decrypted state still deserves careful review.

## Give the second team a smaller interface

Suppose the reporting stack needs only a database hostname. Publish that approved value through a separately controlled configuration entry. Granting access to the entire infrastructure state for a single hostname also exposes whatever else the stack manages.

Use short-lived CI identities, restrict saved plans and state versions and enable supported locking. A lock helps coordinate writers. It doesn't limit who can read a backup.

Practise restoring a version into a separate backend with no production credentials. Confirm the workspace, lineage and expected resource addresses before considering a recovery. An older copy may omit live resources created since that version. Stop concurrent jobs and reconcile those differences before any real apply.

[OpenTofu](https://opentofu.org/docs/) · [Sensitive variables](https://opentofu.org/docs/language/values/variables/)
