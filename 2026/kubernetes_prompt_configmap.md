---
id: hur-2026-kubernetes-prompt-configmap
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- Kubernetes
- ConfigMaps
- Local AI
description: Trace an edited prompt from a ConfigMap to a running process. Find out why a new replica changes its answers while an older one stays the same.
---

# Why two Kubernetes Pods use different versions of the same AI prompt

You edit the support assistant's instructions to ask for an order number before quoting a delivery date. It works in the morning. By lunchtime, roughly half the replies follow the old instructions.

Check whether the application scaled up between those two tests. A new Pod can start with a new ConfigMap value while an older replica continues using the value it received at startup.

## Follow the prompt through three places

Start with a non-sensitive revision label such as `delivery-v3`. Have the application log the revision it actually loaded alongside the Pod name. Leave the conversation and prompt text out of the logs.

On a test cluster with read access, substitute your namespace and resource names in these example commands.

```bash
kubectl -n support get configmap instructions \
  -o jsonpath='{.data.revision}{"\n"}'
kubectl -n support get pods -l app=assistant \
  -o custom-columns='NAME:.metadata.name,START:.status.startTime'
```

The first command describes the current object. The second gives you a timeline. Neither tells you what the process has in memory. Compare both with the loaded revision for each Pod.

- An environment variable populated from a ConfigMap is fixed for the running container. A replacement Pod reads the current value.
- A normal ConfigMap volume can receive updates after a delay. A process that read the file once at startup still has the old string.
- A file mounted using `subPath` misses those automatic volume updates.

Suppose the volume shows v3 on both replicas and the older process reports v2. Waiting another ten minutes won't help a program that never reopens the file.

## Make rollback include the words

For a prompt that changes business behaviour, consider a separate versioned ConfigMap per release. Reference its name in the Deployment's Pod template and keep the previous object available for rollback. A rolling update can still serve both revisions during the transition.

Send a test order through each replica and check the recorded revision as well as the reply. If every request used v3, inspect stored conversations and application-side prompt assembly. A history containing an older instruction can survive a perfectly good rollout.

[ConfigMap behaviour](https://kubernetes.io/docs/concepts/configuration/configmap/) · [Updating configuration](https://kubernetes.io/docs/tutorials/configuration/updating-configuration-via-a-configmap/) · [Deployment rollouts](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
