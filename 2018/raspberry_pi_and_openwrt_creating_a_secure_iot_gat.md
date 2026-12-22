---
id: hur-2018-openwrt-pi-gateway
status: draft
archive_year: 2018
category: OpenWrt
labels:
- OpenWrt
- Raspberry Pi
- IoT
- Firewalls
description: Trace three connections from a Pi through an OpenWrt gateway. Separate traffic to the router from traffic the router must forward.
---

# Can your Raspberry Pi sensor reach the collector without reaching the office LAN?

A Raspberry Pi gets an address on the new sensor Wi-Fi. It can resolve the collector's name. Every attempt to submit a temperature reading times out.

That combination makes sense when the router supplies DNS and the collector lives on another network. The first conversation ends at the router. The second needs permission to cross it.

## Put the destination on paper

Imagine an OpenWrt 18.06 gateway with a separate sensor network. The Pi is `192.168.30.12`. Its DNS server is the router at `192.168.30.1`. The collector is `192.168.10.8` on the office side and accepts readings over HTTPS.

A DNS request to the gateway uses the sensor zone's input policy and any matching exceptions. A request to the collector arrives on the sensor side and leaves on the office side. That's forwarding. Opening access to the router's own web interface would solve a different problem and expose an administration page to the sensors.

On the Pi, these read-only checks show what the client intends to do.

```bash
getent hosts collector.example.test
ip route get 192.168.10.8
```

Use your lab name and address. If the lookup returns an old address, fix that first. If the route goes directly out of the Wi-Fi device without the expected gateway, compare the subnet mask and routes. A broad mask can convince the Pi that the collector is a neighbour.

## Test the exception from both sides

In an isolated lab, allow the sensor zone to reach just the collector address on TCP port 443. Keep administration on a separate trusted path. Submit one invented reading with a unique label and verify its arrival at the collector. A successful TLS connection alone leaves the application free to reject the reading.

Use a second test service you control on another office address. Confirm it works from the office and stays unreachable from the Pi. Otherwise a stopped service can make a wide-open rule look restrictive.

Move the collector onto the same bridge as the Pi and the reasoning changes. The packets can pass directly between neighbours. If you need the gateway to enforce this boundary, keep the two sides on distinct routed networks and repeat the checks for IPv6 wherever enabled.

[OpenWrt 18.06 firewall configuration](https://raw.githubusercontent.com/openwrt/openwrt/v18.06.0/package/network/config/firewall/files/firewall.config)
