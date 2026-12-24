---
id: hur-2024-container-host-etc
status: draft
archive_year: 2024
category: Cloud
labels:
- Cloud
- Bottlerocket
- Container-Optimized OS
description: Compare a temporary edit on Container-Optimized OS with a managed Bottlerocket setting and test what survives node replacement.
---

# Why a host configuration file vanishes after a container node restarts

A technician adds a local name mapping on a container host. The reporting worker connects again. After routine maintenance it loses the same hostname, and the incident lands on a different engineer's desk.

Start with the place the worker actually looks up the name. A container can have its own generated hosts file. Even a perfect edit on the host may have helped only a diagnostic command run outside the application.

## Same filename, different owner

On Google's Container-Optimized OS, `/etc` is writable but its contents are reconstructed at boot. A temporary edit there can survive several application restarts and disappear on a host reboot. A startup configuration needs to recreate required state using the supported provisioning mechanism.

Bottlerocket exposes supported settings through its API. For example, its `settings.network.hosts` setting can generate content for `/etc/hosts`. The input to the setting is a better thing to record than a copy of the generated file. Make sure the particular OS variant supports the setting you plan to use.

## Try three restarts in increasing order of cost

Use a disposable node and an internal test name. Record the answer from the application and from the host separately. Restart the workload first. If the name vanishes only inside the container, inspect workload DNS and how the runtime builds its hosts file.

Reboot the node and repeat both lookups. Then replace the node using the same launch configuration. A change made through a persistent local setting can survive a reboot while remaining completely absent from the replacement.

If every worker needs the same mapping, a managed internal DNS record may be simpler. Check how quickly a changed answer reaches a long-running worker as well. A process caching the old address can make a corrected DNS record look broken long after the resolver returns the right one.

[Container-Optimized OS filesystem](https://docs.cloud.google.com/container-optimized-os/docs/concepts/disks-and-filesystem) · [Bottlerocket settings](https://raw.githubusercontent.com/bottlerocket-os/bottlerocket/v1.9.0/README.md)
