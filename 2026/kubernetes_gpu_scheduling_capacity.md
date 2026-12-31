---
id: hur-2026-kubernetes-gpu-scheduling-capacity
status: draft
category: Cloud & DevOps
archive_year: 2026
labels:
- Kubernetes
- GPUs
- Scheduling
description: Trace a two-GPU request through per-node availability, placement rules and device plugin status before scaling the cluster.
---

# Four free GPUs and a Pending Pod. Where did Kubernetes run out of room?

A dashboard reports four available GPUs. A training Pod asks for two and stays Pending. You check the drivers, restart the notebook and get the same result.

Write down the free count **on each eligible node**. If four workers have one device left apiece, a single Pod asking for two whole devices has nowhere to run.

## Ask the scheduler which constraint failed

On a lab cluster with a supported device plugin, read the Pod events and the resources advertised by a candidate node.

```bash
kubectl -n training describe pod fit-demo
kubectl get nodes -L accelerator
kubectl describe node gpu-worker-1
```

The label is an example. Inspect your own pool's labels, taints, allocatable resources and already allocated requests. Device utilisation and scheduler availability can disagree. A running notebook that hasn't launched a kernel for ten minutes can still hold a device allocation.

For a plugin exposing whole NVIDIA GPUs, a container might request this resource through its limits.

```yaml
resources:
  limits:
    nvidia.com/gpu: 2
```

Kubernetes uses the limit as the request when the GPU request is omitted. Check the resource name the plugin actually publishes. A pool exposing partitioned devices or a sharing configuration may represent capacity differently.

## Try moving one number

Imagine node A has two free GPUs but only 6 GiB of schedulable memory. The Pod requests 12 GiB. Node B has plenty of RAM and one GPU. Adding up those columns across the cluster makes the job look easy. No row satisfies both requirements.

If the Pod fits on paper, check node affinity, tolerations, storage topology and plugin health. If it schedules but the framework can't initialise the device, shift attention to the runtime and driver combination.

Before adding nodes, measure how long jobs wait for a contiguous allocation. Reserving a suitable worker for larger jobs may help more than scattering another device across small workers. Test the effect on interactive users and on capacity during maintenance.

[Kubernetes GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/)
