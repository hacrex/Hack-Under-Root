---
id: hur-2026-terraform-state-not-infrastructure-backup
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- Terraform
- State
- Disaster recovery
description: Investigate an unexpected create plan without touching the database. Separate workspace mistakes, lost state bindings and application recovery.
---

# Terraform wants to create a database that already exists. What went missing?

The database is answering queries. Terraform proposes creating it. Pause automated applies before trying to make the plan green. The database may be healthy while Terraform is reading a perfectly valid state file for a different environment.

## Check both sides of the binding

Suppose the production configuration declares `module.orders.aws_db_instance.primary`. State associates that address with a particular remote object. The provider uses the binding to refresh attributes. An empty state gives Terraform no binding to follow for that address.

Start with the last successful deployment. Compare its repository revision, backend key, workspace, provider account and region with the failing job. Confirm the real database identifier independently in the cloud console.

In a trusted, initialised checkout with the intended credentials, these example commands help narrow the fault.

```bash
terraform workspace show
terraform state list
```

If the workspace says `default` while the last run used `production`, investigate how the runner selected it. Importing the database here could leave two states trying to manage one object.

## What if the workspace is right?

Look for the same database under an older address. A module rename can produce a create at the new address and a destroy at the old one. Review the refactor and its move declarations before treating the state as lost.

If bindings really disappeared, check protected backend versions and activity since the last good snapshot. Locking helps coordinate writers. It can't recover a deleted version. Where restoration is impossible, plan an import for each verified object into exactly one address.

After a reviewed recovery, inspect the plan privately.

```bash
terraform plan
```

A plan can contact providers and expose sensitive details. Investigate every unexpected replacement or deletion. Keep raw state and plans out of tickets and source control.

## Ask the database a different question

A recovered binding can produce a clean plan while yesterday's orders are missing. Restore a database backup into an isolated environment and check a known order and its related items at the intended recovery point. Record how far back the data goes and how long the restore took. Those are two answers Terraform can't give you.

[Terraform state](https://developer.hashicorp.com/terraform/language/state) · [Terraform import](https://developer.hashicorp.com/terraform/language/import)
