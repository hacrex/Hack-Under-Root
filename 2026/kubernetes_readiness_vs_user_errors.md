---
id: hur-2026-kubernetes-readiness-vs-user-errors
status: draft
category: Cloud & DevSecOps
---

# Why a Kubernetes readiness probe can pass while users see errors

A green readiness probe tells Kubernetes that a container meets the condition you configured. It does not tell you that a customer's request can travel through DNS, a load balancer, an ingress controller and every application dependency.

## Start at the Service

Inspect the workload and the endpoints selected by its Service:

```bash
kubectl get pods -n demo -o wide
kubectl get svc -n demo
kubectl get endpointslices -n demo -l kubernetes.io/service-name=web
kubectl describe svc web -n demo
```

Use your actual namespace and Service name. Compare selectors, target ports and endpoint readiness. A healthy pod with the wrong labels will not become an endpoint for that Service.

Next, make a request from an existing authorized diagnostic pod inside the cluster, using the Service DNS name and its port. Compare that result with a request through the public ingress. If the internal request succeeds and the public one fails, investigate the additional routing and TLS layers rather than restarting the application.

## Make readiness mean something useful

A probe that only checks whether a process responds on a port can miss a broken request handler. Conversely, a probe that fails whenever a shared database is briefly unavailable can remove every replica from service at once.

Choose readiness conditions that reflect whether an individual replica should receive traffic. Keep liveness focused on failures a restart can actually resolve. Use startup probes for applications that need extra initialization time.

End-to-end synthetic requests and application error-rate metrics answer a different question from readiness. Monitor both. During a rollout, compare error rates across versions and check whether terminating replicas have sufficient time to drain connections.

A useful incident investigation traces the failing request from the outside inward. A green pod is evidence about one layer, not a verdict on the whole system.

Reference: [Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/), [Services](https://kubernetes.io/docs/concepts/services-networking/service/).
