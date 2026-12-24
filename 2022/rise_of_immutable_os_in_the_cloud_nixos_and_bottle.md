---
id: hur-2022-rollback-state
status: draft
archive_year: 2022
category: Cloud
labels:
- Cloud
- NixOS
- Bottlerocket
description: Follow a configuration change and a persistent queue across two different operating system rollback mechanisms.
---

# What survives a rollback on NixOS and Bottlerocket?

A worker upgrade changes the format of pending print jobs. The new worker crashes. You select the previous operating system and the machine boots beautifully. The first job still won't print.

Before the next rollout, draw a line around the state each rollback mechanism can actually replace.

## Two ways back to a working host

On NixOS a rebuilt system configuration creates a system generation. Keeping the earlier generation available gives you a boot choice that can restore earlier system packages and service definitions. A queue stored under `/var/lib` usually lives outside that generation. A separately deployed application may also have its own version history.

Bottlerocket 1.9 writes OS updates to an inactive partition set. Booting the other set changes which OS image runs. A failed boot can trigger a fallback. A healthy boot with an unhealthy application needs a workload check. An orchestrator can immediately schedule the same broken container on the reverted host.

In both cases a volume carrying a version-two job can return to a version-one reader.

## Rehearse the first job after recovery

Use a disposable node and a copy of a harmless test queue. Write one job under the old version. Record its ID, the application image or package version and the host version. Upgrade and let the new worker write a second job with dispatch paused.

Revert the host using its supported procedure. Verify the application version separately. Ask the restored reader to decode both jobs without sending them to a real printer.

If only the second job fails, inspect the format change. If both fail, check whether the volume mounted and whether the restored service account still owns the directory. Those failures can look identical on the dashboard.

A safer release introduces a reader that understands both formats before any writer switches. Keep a tested data recovery path until the last old job drains. Rolling back the operating system is only one line in that plan.

[NixOS 22.05 upgrades](https://raw.githubusercontent.com/NixOS/nixpkgs/22.05/nixos/doc/manual/installation/upgrading.chapter.md) · [Bottlerocket 1.9 updates](https://raw.githubusercontent.com/bottlerocket-os/bottlerocket/v1.9.0/README.md)
