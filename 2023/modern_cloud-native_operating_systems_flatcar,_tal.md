---
id: hur-2023-flatcar-talos-rebuild
status: draft
archive_year: 2023
category: Kubernetes
labels:
- Kubernetes
- Flatcar
- Talos
description: Test whether a replacement node inherits its real operating requirements, from boot configuration to application readiness.
---

# Can you replace a Flatcar or Talos worker without the engineer who built it?

Ask the person who built your Kubernetes worker to take the afternoon off. Give another engineer the repository, normal access to the provisioning system and a spare machine. Can they bring up a worker that runs the image-processing queue?

The difficult part is often a local change somebody made after the original worker joined. A replacement can appear Ready while the queue grows.

## Where does the missing setting belong?

Consider a lab where the worker needs a separate volume mounted for temporary image files. On Flatcar, Ignition applies provisioning instructions on first boot. Check the configuration delivered to the machine and how the filesystem and mount unit are defined. Editing a provisioning file later won't replay first boot on an existing installation.

Talos Linux uses a machine configuration and an API for administration. Check the configuration for the worker role and the intended disk and mount settings for that release. A shell-based setup note from a conventional Linux machine needs translating into the supported configuration before it becomes a reliable rebuild step.

## Make the workload prove it

Use an isolated worker pool and an expendable volume. These illustrative checks assume a lab Kubernetes context and a test workload already assigned to the replacement.

```bash
kubectl get nodes -o wide
kubectl -n lab get pods -o wide
kubectl -n lab describe pod resize-test
```

Check which node actually ran the job. Resize a known image and confirm the scratch writes land on the intended volume. A directory on the root filesystem can make the first small job succeed even when the mount is missing.

Replace the spare again using only the recorded inputs. If a second engineer can repeat the result, compare the two systems on recovery time, configuration ownership and how clearly a failed mount surfaces. Those details matter far more at 3 am than how quickly either installer prints a success message.

[Flatcar Ignition](https://www.flatcar.org/docs/latest/provisioning/ignition/) · [Talos Linux 1.5](https://github.com/siderolabs/talos/tree/v1.5.0)
