---
id: hur-2020-wireguard-return-route
status: draft
archive_year: 2020
category: Linux
labels:
- Linux
- WireGuard
- Routing
description: Follow an office request past the WireGuard handshake. Check the selected route, peer address ranges and return path without exposing private keys.
---

# WireGuard has a recent handshake. Why can't you reach the office server?

The tunnel shows a handshake from twenty seconds ago. You can reach the office end of the tunnel. The file server one subnet beyond it still times out.

Keep the keys where they are. The successful exchange gives you a starting point for following the packet inland.

## Give each address a job

With WireGuard in Linux 5.6, imagine a laptop using `10.8.0.2` on `wg0`. The office gateway has `10.8.0.1` on the tunnel and `192.168.50.2` on the office LAN. The file server is `192.168.50.20`.

On your own configured laptop, ask Linux which path it would use. These commands show selected routing information and peer ranges without printing private keys.

```bash
ip route get 192.168.50.20
wg show wg0 allowed-ips
```

If the first answer names the home Wi-Fi interface, the packet can miss the tunnel entirely. Check for an overlapping home subnet or a missing route. If it names `wg0`, check whether the office peer's allowed addresses cover the server. WireGuard uses those ranges to choose a peer for outbound traffic and to check source addresses on receipt.

A peer entry covering just `10.8.0.1/32` explains why the tunnel endpoint works while the server doesn't. Review the intended network ranges with the administrator. Sending every destination through the office would change much more than this one connection.

## Ask the server how it gets home

Assume a routed design that preserves the laptop address. The office gateway must permit forwarding between the two networks. The server then sees a request from `10.8.0.2`. Its reply may go to a different default router, say `192.168.50.1`, that has no route to the tunnel network.

Have the office administrator check the return route to the laptop and the policy for that specific service. If the gateway translates source addresses, the server sees the translated address instead. Check which design you're using before requesting a route.

Retest the actual file service and confirm that unrelated destinations still take their intended paths. A fresh handshake is only the first stop on that trip.

[WireGuard 1.0 on Linux 5.6](https://lists.zx2c4.com/pipermail/wireguard/2020-March/005206.html) · [WireGuard peer routing](https://www.wireguard.com/)
