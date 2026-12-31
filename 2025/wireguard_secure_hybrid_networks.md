---
id: hur-2025-wireguard-secure-hybrid-networks
status: draft
category: Networking
archive_year: 2025
labels:
- WireGuard
- Hybrid Cloud
- Routing
description: Check the return path, peer address rules and DNS when two WireGuard gateways can communicate but the application behind them stays unreachable.
---

# WireGuard has a recent handshake. Why can't the branch reach the cloud app?

The two gateways exchange traffic. The WireGuard status shows a recent handshake. The branch accountant still can't open the reporting page.

The handshake involves the gateways. The reporting request involves a laptop, two routers and a server that needs a route back to the laptop. Draw those addresses on the same sheet before changing the tunnel.

## Pick one request and its reply

Take a lab branch using `10.21.0.0/24` and a cloud application subnet using `10.42.0.0/24`. The laptop is `10.21.0.15` and the server is `10.42.0.8`. Assume a routed design with no address translation between sites.

On the branch Linux gateway, inspect the path towards the server. On the cloud side, repeat the route lookup towards the laptop.

```bash
wg show wg0 latest-handshakes
wg show wg0 transfer
ip route get 10.42.0.8
```

These are illustrative administrative checks. A locally generated lookup can differ from forwarded traffic when policy routing uses the source address or incoming interface. Check those rules too.

The operating system decides which interface gets the packet. WireGuard uses `AllowedIPs` to associate a destination with a peer and to check the source of received traffic. The cloud gateway has to associate the branch subnet with the branch peer. The server's network also needs a return route through that gateway.

## Change just the name lookup

Use a harmless status page on your own lab service. Compare the address returned by the branch resolver with the intended private address. If a controlled request to that address using the original HTTPS hostname succeeds, investigate private DNS and any stale public answer.

If requests reach the server but replies leave through a different router, fix the return route before changing peer settings. Keep forwarding and firewall rules limited to the intended applications. Confirm that a permitted client can finish a request and an unrelated test network still cannot.

Save the working address map with the maintenance notes. The next person replacing a peer will need the routed networks as much as the tunnel addresses.

[WireGuard quick start](https://www.wireguard.com/quickstart/) · [WireGuard routing](https://www.wireguard.com/)
