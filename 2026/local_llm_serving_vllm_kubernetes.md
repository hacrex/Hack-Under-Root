---
id: hur-2026-local-llm-serving-vllm-kubernetes
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- vLLM
- Kubernetes
- GPU inference
description: Follow a replica from Pending to its first usable answer. Separate a missing GPU slot from a slow model load before tuning autoscaling.
---

# Why a second vLLM Pod can leave Kubernetes serving from one GPU

You double the replica count for a busy model. Ten minutes later the queue is still growing. Check where the second Pod is spending those ten minutes. A scheduler waiting for a GPU and a server loading 30 GB of weights need different fixes.

## Count the devices Kubernetes can allocate

In this example a node has two GPUs, the NVIDIA device plugin advertises them individually and sharing is disabled. A model server takes one GPU. A batch job reserves the other but spends most of its time waiting for data. A graph showing 15% GPU utilisation can coexist with zero free devices.

With read access to your cluster, substitute your namespace, Pod and node names in these diagnostic commands.

```bash
kubectl -n inference get pods -o wide
kubectl -n inference describe pod model-2
kubectl describe node gpu-worker-1
```

If events report insufficient `nvidia.com/gpu`, compare allocatable devices with requests from all scheduled Pods. Inspect node affinity and taints as well. A free accelerator on a node excluded by the workload won't solve the problem.

## A scheduled Pod has a different clock

Suppose the Pod gets a device immediately. Pulling the image takes 40 seconds, fetching the model takes 90 and initialisation takes another 50. That's three minutes before the first usable response. A two-minute traffic burst is over by then.

Follow image-pull events and timestamped server logs. Allow a measured startup window before liveness checks take effect. Hold readiness until the server can accept requests. Use a small synthetic generation through the service to confirm the model name and response separately from the recurring probe.

If model transfer dominates, test a versioned local cache with a cold node as the control. If every node starts cold at opening time, compare scheduling capacity ahead of the rush with keeping a warm replica overnight. Judge the extra expense by queue age and time to first token during the rush. A second green Pod at lunchtime says very little about the morning.

[vLLM](https://docs.vllm.ai/) · [Kubernetes GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · [vLLM Kubernetes deployment](https://docs.vllm.ai/en/latest/deployment/k8s/)
