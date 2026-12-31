---
id: hur-2025-kubernetes-gateway-api-beyond-ingress
status: draft
category: Cloud & DevOps
archive_year: 2025
labels:
- Kubernetes
- Gateway API
- Networking
description: Read Gateway API status by parent, check listener attachment and distinguish a mismatched hostname from a missing backend grant.
---

# The Gateway has an address. Why does my HTTPRoute still return 404?

Moving an Ingress to Gateway API looks straightforward until two teams own opposite ends of the route. The platform team can show you a programmed Gateway. The application team can show you a healthy Service. Customers still get a 404.

The most useful piece of evidence sits on the HTTPRoute, inside the status entry for the Gateway you intended to use.

## Follow a request for the shop

Imagine a platform namespace called `edge` with a Gateway named `public`. The `shop` namespace owns an HTTPRoute named `orders`. Its rule should match `shop.example` under `/orders`. Use a supported Gateway API installation and read-only access to both namespaces for these checks.

```bash
kubectl -n edge describe gateway public
kubectl -n shop get httproute orders -o yaml
kubectl -n shop get svc orders
```

Find the right parent and controller under `status.parents`. Compare each condition's observed generation with the route's current generation. A green result from the previous edit can send you in circles.

If `Accepted` is false, read the reason and check the parent namespace, listener name and which namespaces that listener permits. An empty parent list also warrants checking that a controller recognises the referenced Gateway. A listener restricted to its own namespace won't accept the shop route.

## Two different permissions

Now suppose the route attaches and the application owner moves the backend Service to `inventory`. A route can have `Accepted=True` and `ResolvedRefs=False`. Check the backend namespace and Service port. A cross-namespace Service reference needs permission from the target namespace through a ReferenceGrant. Broadening the listener won't supply that permission.

If both conditions are current and true, send a request with the intended hostname and path to the test Gateway. Check access logs to see whether the application itself returned the 404. An old Ingress annotation may have stripped `/orders` before forwarding it. Recreate that behaviour with a supported filter only if the application expects it.

Keep the old route available until the same test covers the certificate, a normal request and a path that should remain unavailable.

[Gateway API](https://gateway-api.sigs.k8s.io/) · [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/) · [Gateway API reference](https://gateway-api.sigs.k8s.io/reference/api-spec/)
