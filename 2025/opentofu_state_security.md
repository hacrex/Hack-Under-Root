---
id: hur-2025-opentofu-state-security
status: draft
category: Cloud & DevOps
---

# OpenTofu: Protecting Infrastructure State

## Introduction

Infrastructure state maps declared resources to real infrastructure and may contain sensitive values. Treat it as a privileged operational database, not a disposable build artifact.

## Architecture and setup

Choose a remote backend with restricted access, versioning and supported locking. Separate production state from development state. Enable encryption at rest and evaluate OpenTofu's state encryption support for your version.

## Practical implementation

Use short-lived CI identities and review plans before applying changes. Never upload raw state or unredacted plans to public repositories. When importing existing infrastructure, verify resource addresses and reconcile configuration before applying.

## Operational considerations

Test state recovery from a backup in isolation. Coordinate state migrations and key rotation with all operators to avoid unreadable state or competing writes.

## Further reading

- https://opentofu.org/docs/
