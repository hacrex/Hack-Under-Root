# Kubernetes Gateway API: Moving Beyond Ingress

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Cloud & DevOps
**Status:** Draft — newly written archive contribution

---

Ingress made HTTP routing portable, but annotations often became a second, controller-specific configuration language. Gateway API separates infrastructure ownership from application routing through GatewayClass, Gateway and HTTPRoute resources.

## A better ownership model

Platform teams select a supported GatewayClass and manage listeners, TLS and network exposure. Application teams attach HTTPRoutes to permitted listeners. Cross-namespace references require explicit authorization where applicable. This separation makes it easier to delegate routing without handing every developer control over public infrastructure.

## Migration without downtime

Inventory existing Ingress rules, certificates, rewrites and controller-specific annotations. Check the chosen implementation's conformance and supported features. Deploy a parallel Gateway, attach test routes and compare responses before moving DNS or load-balancer traffic. Keep the original Ingress available until error rates and latency are stable.

## Operational checklist

Monitor route acceptance and reference resolution conditions, certificate expiry, upstream failures and request latency. Test host matching, path precedence and namespace restrictions. Gateway API does not itself provide a data plane; the controller and its configuration determine actual behavior.

## Conclusion

Gateway API is an opportunity to standardize routing ownership, not simply rename Ingress resources. Start with one service and expand only after validating policy and observability.

## References

- https://gateway-api.sigs.k8s.io/
- https://kubernetes.io/docs/concepts/services-networking/ingress/
