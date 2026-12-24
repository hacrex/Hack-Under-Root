---
id: hur-2024-network-policy-controls
status: draft
archive_year: 2024
category: Kubernetes
labels:
- Kubernetes
- Networking
- Security
description: Use a working client, a restricted client and a known service to tell a policy denial from a missing endpoint or DNS failure.
---

# A Kubernetes NetworkPolicy test timed out. Did the policy actually work?

A sandbox client can't reach the test API. That sounds like a successful isolation check until the developer in the allowed namespace tries the same request and gets the same timeout.

A failed connection has several possible causes. Design the test so you can eliminate them one at a time, using only a disposable namespace and endpoints your team controls.

## Establish a working path before applying the restriction

Use a cluster whose networking implementation supports NetworkPolicy. Deploy a harmless HTTP status endpoint and two test clients. Verify both clients can retrieve the same distinctive response before adding the policy. Record the namespace labels and target ports.

```bash
kubectl -n policy-lab get pods --show-labels
kubectl -n policy-lab get svc
kubectl -n policy-lab get endpointslices
kubectl -n policy-lab get networkpolicy
```

An empty EndpointSlice for the service is a reason to check selectors and readiness. A service with no ready destination can't demonstrate that a network rule works.

## Change one permission

In the lab, apply the intended ingress policy selecting the API pods and permitting the approved client's labels on the application port. Wait for the network implementation to apply it. Have each client start a fresh connection.

The approved client should still get the same body. The other should fail to connect. If both succeed, verify the target selector and review any other applicable policies. Allowed traffic is additive across policies in the same direction. A broader allow rule can make your narrower example ineffective.

If both fail, check DNS resolution separately. An egress restriction on a client can prevent name resolution before a connection ever reaches the API. A selected source's egress rules and a selected destination's ingress rules must both allow the connection.

Repeat after recreating the test pods. If the result depends on a label someone added by hand, put the correct label in the workload template before relying on the policy.

[Kubernetes NetworkPolicy semantics](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
