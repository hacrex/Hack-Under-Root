---
id: hur-2026-kubernetes-network-policy-validation
status: draft
category: Networking
archive_year: 2026
labels:
- Kubernetes
- NetworkPolicy
- Access Control
description: Compare one peer with two selectors against two separate peers and validate the difference with four controlled requests.
---

# A Kubernetes policy lets the wrong Pod through. Check the dash in the YAML

The rule sounds precise. Only the invoice client in the finance namespace may reach the report service. The manifest contains the words “invoice” and “finance”. Somehow a second client in finance gets through as well.

Read the list under `from`. A single extra dash can turn a requirement to match both conditions into two independent ways to qualify.

## Keep the conditions on the same peer

This illustrative fragment belongs inside a NetworkPolicy whose Pod selector targets the report server. It assumes your network implementation enforces the API and your lab namespaces carry the stated team labels.

```yaml
ingress:
  - from:
      - namespaceSelector:
          matchLabels:
            team: finance
        podSelector:
          matchLabels:
            app: invoice
    ports:
      - protocol: TCP
        port: 8080
```

The two selectors describe one peer. The source Pod needs the invoice label and its namespace needs the finance label. Giving `podSelector` its own list item instead creates a separate peer. The namespace-only entry then accepts all Pods in matching namespaces. The standalone Pod selector applies within the policy's own namespace.

## Send four labelled requests

Use a harmless endpoint in a disposable environment. Establish that all four lab clients can reach it before applying the restriction. Compare an invoice client and a different client in finance, an invoice client in another team and an invoice client in the server's namespace. Keep the server namespace outside finance for this test.

With just the intended ingress rule and compatible egress, only the first client should get the test response. Start fresh connections after the policy takes effect. Check the response body so a proxy error page doesn't count as success.

If an unexpected client still succeeds, inspect the labels actually applied and every other policy selecting the server. Permissions from matching policies combine. A second broad allow can make a perfectly written restriction look ineffective.

Finally review who may assign the finance namespace label. A policy is only as selective as the process that grants its labels.

[NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
