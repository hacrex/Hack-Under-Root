---
id: hur-2023-routeros-recovery
status: draft
archive_year: 2023
category: Networking
labels:
- Networking
- RouterOS
- Disaster Recovery
description: Compare a RouterOS text export with a binary backup and test which missing dependencies stop a spare router taking over.
---

# Why a RouterOS export isn't enough to reopen a branch office

The spare router boots. Its interfaces have the right names. Staff can browse the internet, yet the branch application won't connect. The certificate the branch needs never travelled with the configuration script.

A RouterOS export makes configuration review convenient. Treat it as one part of the recovery folder and decide how you'll recover the material it leaves out.

## Give the two files different jobs

A text export describes settings as commands. Compact exports omit defaults, so a change of software version or hardware can change the result of replaying them. RouterOS also excludes items such as installed certificates and system user passwords from the ordinary configuration export.

A binary backup holds device-specific state, including interface MAC addresses. MikroTik recommends restoring on the same device and RouterOS version. Protect backups with encryption and keep access to recovery secrets separate from everyday configuration review.

For a branch replacement, record the hardware model, version, interface mapping and which certificates need reissuing. A certificate name in a configuration line doesn't mean the private key is available on the spare.

## Rehearse without joining two identical routers

Keep the rehearsal isolated from production. Use a lab uplink and a test client. Work from an approved recovery copy on compatible equipment. Compare interface assignments before connecting access ports. A restored device identity on the live network can conflict with the original.

Let the test client obtain an address, resolve an internal name and connect to an authorised test application. If it gets an address but the application fails, check time synchronisation, certificate availability and routing to the service before rewriting the DHCP configuration.

Repeat the exercise assuming the original unit is unavailable. If the plan depends on exporting a key from that dead router, arrange secure escrow where permitted or document a reissue process. Measure the time to a working application. A successful import tells you very little about how long the branch will be closed.

[RouterOS configuration management](https://manual.mikrotik.com/docs/getting-started/configuration-management/) · [System backup](https://manual.mikrotik.com/docs/getting-started/configuration-management/backup/)
