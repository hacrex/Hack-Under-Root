---
id: hur-2022-pod-admission-deployments
status: draft
archive_year: 2022
category: Kubernetes
labels:
- Kubernetes
- DevSecOps
- Pod Security
description: Follow a failed rollout from Deployment to ReplicaSet and see where Kubernetes 1.25 enforces Pod Security Standards.
---

# Kubernetes accepted the Deployment. Why are there zero Pods?

A green tick beside `kubectl apply` can cost you twenty minutes of hunting through application logs. First check whether the application ever had a chance to start.

Suppose a new reporting Deployment in a Kubernetes 1.25 lab requests two replicas. The namespace enforces the restricted Pod Security Standard. The Deployment exists, the replica count stays at zero and there are no logs to read.

## Ask the object that tried to create the Pod

With read access to the lab, try these checks. The names and symptoms here are illustrative.

```bash
kubectl get ns reports --show-labels
kubectl -n reports describe deployment daily
kubectl -n reports get rs
kubectl -n reports get events --sort-by=.metadata.creationTimestamp
```

Find the ReplicaSet for the new revision. Describe that ReplicaSet by name and read its `FailedCreate` event. A message mentioning `restricted:v1.25` and `allowPrivilegeEscalation` tells you exactly which boundary the request reached.

The Deployment controller created a ReplicaSet. Its controller then submitted a Pod to the API server. Pod Security Admission can warn about a workload template at submission time, but its enforce mode applies to the Pod request. Even a successful server-side dry run of the Deployment stops short of running those controllers.

## Try the smaller request

Prepare a disposable Pod manifest with the same containers, init containers, service account and security settings. Submit it with `kubectl -n reports create --dry-run=server -f sample-pod.yaml`. Use a fresh name. Address each reported field in the workload template and repeat. A single corrected container can still leave an init container in violation.

Keep the namespace policy intact. Once the request passes, check a lab rollout through readiness. If the Pod exists and says `Pending`, admission has already happened. Scheduling events, image pulls and storage claims are now worth your time.

[Kubernetes 1.25 Pod Security Admission](https://raw.githubusercontent.com/kubernetes/website/release-1.25/content/en/docs/concepts/security/pod-security-admission.md)
