---
id: hur-2023-istio-invoice-access
status: draft
archive_year: 2023
category: Kubernetes
labels:
- Kubernetes
- Istio
- Service Mesh
description: Separate authenticated connections from service permissions with two test identities, one invoice endpoint and an Istio policy review.
---

# Istio mTLS is strict. Why can the catalogue still read invoices?

The invoice team turns on strict mutual TLS. A request from the catalogue service still returns a sample invoice. Before assuming the mesh ignored the setting, check the identity Envoy authenticated. It may be exactly the service you wanted to keep out.

Mutual TLS lets the peers establish identities and protect traffic. The question of which authenticated caller may read an invoice belongs to authorisation policy.

## Give two callers the same job

Use an isolated Istio sidecar lab with a synthetic invoice endpoint. The billing worker and the catalogue run under separate Kubernetes service accounts. Confirm both clients and the destination participate in the mesh. Make the same read request from each using their normal application paths.

An illustrative rule inside an ALLOW policy for the invoice workload could look like this. It assumes the default trust domain, an HTTP service and a billing account in the shop namespace.

```yaml
rules:
  - from:
      - source:
          principals:
            - cluster.local/ns/shop/sa/billing
    to:
      - operation:
          methods: ["GET"]
          paths: ["/sample-invoice"]
```

This fragment leaves out the workload selector and policy metadata. Review those fields and every other policy selecting the destination before testing. Applicable ALLOW rules can grant access independently. A broad existing rule can keep the catalogue working after you add a narrower one.

## Check a refusal as carefully as a success

Expect the billing worker to read the sample and the catalogue request to be denied under the intended policy. Trace the denial to the destination proxy. An application-generated 403 or a failed TLS handshake proves something different.

If both callers appear as the same principal, inspect their service account assignments. Two deployments sharing the default account can look identical to this rule. Separate them and repeat. Then ask whether the billing worker may read this particular customer's invoice. That ownership check still belongs in the application.

[Istio security model and policy evaluation](https://istio.io/latest/docs/concepts/security/)
