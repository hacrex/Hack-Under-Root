---
id: hur-2021-openwrt-pi-dns
status: draft
archive_year: 2021
category: OpenWrt
labels:
- OpenWrt
- Raspberry Pi
- DNS
- IoT
description: Compare a Pi's application lookup with an OpenWrt DNS reply. Trace a missing private address to local records, a stale override or an upstream rejection.
---

# OpenWrt DNS fails on a Raspberry Pi even though the collector is reachable

A Raspberry Pi sends readings to a collector across your workshop. The IP address still works. The name printed on the installation sheet stopped working the day you moved DNS to a company resolver.

Keep the host name in the application while you investigate. Replacing it with the address can break certificate checks and ties the Pi to a number that may change again.

## Ask the same question in two places

Imagine the Pi uses an OpenWrt 21.02 router at `192.168.40.1`. Your organisation's internal DNS server should return `192.168.60.8` for the collector. Substitute the real lab name and router below. The example assumes a Linux Pi with `getent` and the DNS utilities installed.

```bash
name=collector.lab.example
getent ahostsv4 "$name"
dig @192.168.40.1 "$name" A
```

The first query follows the operating system's configured name sources. The second asks the router directly for an IPv4 address. Keep the full `dig` output so you can distinguish an empty answer from a timeout or a reply saying the name doesn't exist.

If the router returns the expected address but `getent` prints an old one, check the Pi's `/etc/hosts` and resolver configuration. A local entry left over from installation can win before DNS gets involved. Repeated lines for different socket types in `getent` can all describe one address.

## When the router and the company resolver disagree

Have the DNS administrator check the same record on the approved internal resolver. Suppose it returns the private address, but the router does not. Check which upstream server the router used and read its dnsmasq log for that name at the test time.

OpenWrt's default DNS rebinding protection can reject a private address returned by an upstream server. That protection helps prevent outside names from unexpectedly directing clients towards local machines. A legitimate internal zone can produce a similar answer.

If the log confirms a rejection, establish who controls the zone. For a small bench, a managed local record on the router may be enough. For a company zone, agree on scoped internal DNS handling with the network team. Leave the general protection enabled.

Repeat both lookups, then submit one labelled test reading over the normal encrypted connection. If it resolves correctly but the collector still sees nothing, move on to routing, certificate names and application logs. The DNS question now has an answer.

[OpenWrt 21.02 dnsmasq defaults](https://raw.githubusercontent.com/openwrt/openwrt/v21.02.0/package/network/services/dnsmasq/files/dnsmasq.init) · [dnsmasq upstream reply checks](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html)
