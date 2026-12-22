---
id: hur-2018-contour-ingress-404
status: draft
archive_year: 2018
category: Kubernetes
labels:
- Kubernetes
- Contour
- Envoy
- Ingress
description: Use the same hostname on two requests to separate DNS trouble from an Envoy route mismatch. Then follow a request to the Service endpoints.
---

# Contour returns 404 but the Kubernetes Service works

You can fetch the catalogue from inside the cluster. Put the load balancer's IP address into a browser and the catalogue disappears behind a 404. Before restarting the pods, put the name of the shop back into the request.

Contour watches Kubernetes resources and supplies routes to Envoy. Envoy receives the HTTP request. Several shops can share that one IP because the request also carries a hostname.

## Change the destination without changing the question

Suppose your private test Ingress serves `shop.example.test` at `/catalogue` over HTTP. Substitute your own lab address for the documentation address below. Use the same client and bypass any configured HTTP proxy for both requests.

```bash
curl --noproxy '*' -i http://192.0.2.10/catalogue
curl --noproxy '*' -i \
  --resolve shop.example.test:80:192.0.2.10 \
  http://shop.example.test/catalogue
```

The first request names an IP in the Host header. The second still connects to that address but asks for the shop by name. If the first gets a 404 and the second returns the catalogue, the route can serve the named request. Try the named URL without `--resolve`. If that fails, check which address DNS supplied before editing the Ingress.

## Two places can answer with the same 404

If the named request also fails, use the access logs for that exact time and path. Did Envoy find a route? Did the application receive the request? A backend that expects `/products` can quite reasonably return 404 for `/catalogue`. Changing a Service selector won't teach it another path.

If a route matches but Envoy has no available backend, inspect the Service and its Endpoints in the application's namespace.

```bash
kubectl -n shop get svc catalogue
kubectl -n shop get endpoints catalogue
```

For a selector-based Service with no ready addresses, compare the selector to pod labels and inspect readiness. With addresses present, check the target port against the application's listening port. A successful request to one pod tells you that pod can answer. The Ingress still needs a route and a usable destination for that particular name.

[Contour architecture](https://raw.githubusercontent.com/projectcontour/contour/v0.7.0/README.md) · [curl name resolution](https://everything.curl.dev/usingcurl/connections/name.html)
