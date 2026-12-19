---
id: hur-2026-terraform-state-not-infrastructure-backup
status: draft
category: Cloud & DevSecOps
---

# Terraform state is not a backup of your infrastructure

If a Terraform state file disappears, the virtual machines it describes do not disappear with it. What disappears is Terraform's record of which remote objects correspond to the resource addresses in your configuration.

## What state actually preserves

State records resource bindings and attributes needed to plan changes. It may contain sensitive values even when outputs are marked sensitive. Treat it as confidential operational data, not a document to commit to a public repository.

A remote backend can provide shared storage and, depending on the backend, locking. Locking prevents cooperating Terraform processes from modifying state concurrently; it does not protect against every external change or accidental deletion.

## Recover carefully

After suspected state loss, stop automated applies. Identify the correct backend and workspace, and check whether versioned state is recoverable. Inspect the existing infrastructure independently.

```bash
terraform workspace show
terraform state list
terraform plan
```

Run these only after confirming the intended backend and credentials. A plan can contact providers and may expose sensitive information; do not publish its output indiscriminately. Do not apply a plan that proposes recreating infrastructure you know already exists.

If state cannot be restored, resource imports may reconstruct bindings. Import does not recreate application data or guarantee that the configuration matches the remote object. Review each resulting plan before making changes.

## Back up the things state cannot restore

A database requires its own backups and restore procedure. Object storage may need versioning or replication. Secrets require an appropriate recovery strategy. Infrastructure configuration belongs in version control, while state belongs in protected storage with access controls and recovery procedures.

Test these separately. Recovering Terraform's resource map is not the same as recovering a working application.

Reference: [Terraform state](https://developer.hashicorp.com/terraform/language/state), [Import](https://developer.hashicorp.com/terraform/language/import).
