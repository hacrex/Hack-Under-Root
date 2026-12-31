---
id: hur-2026-dns-security-dnssec-operations
status: draft
category: Networking
archive_year: 2026
labels:
- DNS
- DNSSEC
- Operations
description: Coordinate a managed DNSSEC rollover across the registrar and DNS provider while accounting for cached records and signature expiry.
---

# A DNSSEC rollover is scheduled. How will you know the parent zone is ready?

A DNS provider marks the new signing configuration active. The registrar shows a pending change. Some customers can still open the website and others receive a server failure. Which status should the operations team trust?

The part that matters to a validating resolver crosses an administrative boundary. The parent publishes a DS record for the child zone. The child publishes its DNSKEY records and signed answers. A healthy provider dashboard describes only part of that chain.

## Write down who controls each record

For a zone you administer, identify the registrar contact, authoritative DNS provider and owner of the change window. Record which parts of the rollover each provider automates. Use the supported rollover procedure for that combination of services. Different rollover methods have different overlap requirements.

For a read-only rehearsal, use an owned signed lab zone and a trusted validating resolver. Substitute the actual zone below.

```bash
dig +dnssec example.org DS
dig +dnssec example.org DNSKEY
dig +dnssec example.org A
```

These queries ask for DNSSEC information. Seeing signatures in the answer doesn't independently validate the chain. Check the validating resolver's result and the provider's evidence of parent publication. The authenticated data flag is meaningful only in the context of a resolver and path you trust.

## Give the old answer time to leave caches

Suppose a resolver cached a parent record at 09:58 with a one-hour lifetime. The registrar publishes the planned update at 10:00. That resolver may still have the older answer until roughly 10:58. A newly started test resolver could see the change immediately.

Record the actual publication time, relevant TTLs and signature validity periods. Use the provider's documented overlap and confirmation steps before retiring earlier material. One successful lookup at 10:01 is weak evidence about clients carrying older data.

If validation fails, pause the change and involve both providers with the observed times and records. Keep application monitoring running from multiple locations. A web server that never received the failing requests can show perfect health throughout a DNS incident.

[DNSSEC overview](https://www.rfc-editor.org/rfc/rfc4033) · [DNSSEC operations](https://www.rfc-editor.org/rfc/rfc6781)
