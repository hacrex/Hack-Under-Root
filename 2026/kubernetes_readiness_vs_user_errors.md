---
id: hur-2026-kubernetes-readiness-vs-user-errors
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- Kubernetes
- Readiness
- Service Reliability
description: Map an intermittent failure to an EndpointSlice and one mismatched target port without taking healthy replicas out of rotation.
---

# Kubernetes says every Pod is Ready. Why does one checkout in four fail?

Four checkout replicas pass their readiness probes. About a quarter of customer requests fail just after a rollout. A developer opens the health URL on every Pod and gets four green responses.

Ask which port the probe used. A process can serve `/ready` on a management port while the customer listener is missing, misconfigured or returning errors.

## Follow the Service to the actual socket

With read access to your test namespace, inspect all four parts of the route. These names are illustrative.

```bash
kubectl get pods -n demo -o wide
kubectl get svc -n demo
kubectl get endpointslices -n demo -l kubernetes.io/service-name=web -o yaml
kubectl describe svc web -n demo
```

Match endpoint addresses to Pod IPs, inspect readiness conditions and compare the resolved endpoint ports with the ports the processes listen on. Review the Service selector too. An old Deployment can share a broad label with its replacement.

Imagine the probe checks port 9000 everywhere. The Service forwards to 8080. Three replicas accept traffic there, but the new revision starts the application on 8081. The health server has no reason to complain.

## Don't turn the fraction into a diagnosis

One failure in four suggests looking for one different endpoint. It doesn't prove requests are distributed evenly. Connection reuse, retries and session affinity can favour a single backend.

From an authorised diagnostic client in the lab, exercise the same harmless application route through the Service and each intended backend using the required host information. Correlate a request ID with the serving revision. If direct requests pass everywhere, inspect the ingress path and any route-specific timeout.

A readiness check should reflect whether this instance can accept useful work. Probing the application listener can catch a port mistake. Making every replica fail readiness when one shared downstream service hiccups can remove the entire pool at once.

Test the corrected revision with a small rollout. Watch the actual checkout success rate as well as the number of Ready Pods before continuing.

[Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [Services](https://kubernetes.io/docs/concepts/services-networking/service/) · [EndpointSlices](https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/)
