# IPv6 Dual-Stack Cloud Networking

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Networking
**Status:** Draft — newly written archive contribution

---

## Introduction

IPv4 scarcity makes dual-stack networking increasingly useful, but enabling IPv6 introduces a second addressing and policy plane that must be operated deliberately.

## Architecture and setup

Allocate IPv6 prefixes according to provider constraints. Configure routes, DNS AAAA records and load balancers alongside IPv4. Review security groups and firewall rules independently for both address families.

## Practical implementation

Test client connectivity, path MTU discovery and application address handling. Preserve required ICMPv6 traffic rather than blocking it indiscriminately. Check dependencies that still require IPv4 and plan translation only where necessary.

## Operational considerations

Monitor latency and errors by address family. Roll out DNS changes gradually and retain a tested rollback path.

## Further reading

- https://www.rfc-editor.org/rfc/rfc8200
