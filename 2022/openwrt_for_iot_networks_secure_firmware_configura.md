---
id: hur-2022-openwrt-firewall4
status: draft
archive_year: 2022
category: Networking
labels:
- Networking
- OpenWrt
- IoT
description: Check which guest restrictions reach the nftables ruleset when a router moves to OpenWrt 22.03 and firewall4.
---

# Will your IoT isolation rules survive an OpenWrt 22.03 upgrade?

A smart plug still checks in after the router upgrade. Everyone goes home happy. There's one more question worth answering before putting the router back in the cupboard. Can that plug also reach the office printer?

OpenWrt 22.03 switches the default firewall implementation to firewall4 and nftables. Much of the familiar UCI configuration carries over. A shell script that used to issue individual iptables commands deserves a separate review.

## Put one exception under the microscope

Suppose the IoT zone can reach the internet and an old startup script blocks a path to the office network. Keep a configuration backup and a local recovery connection. On a spare router with the same image and configuration, compare three views from an administrative shell.

```sh
uci show firewall
fw4 print
nft list ruleset
```

The first shows configuration. The second shows what firewall4 generates. The last shows what's loaded, including rules other components may have installed. Keep the output private. Follow the zone's actual interface and the forwarding path. A rule about access to the router itself can look convincing while having no effect on traffic crossing it.

## Give the test a working destination

Set up a harmless status page on a lab computer representing the printer. Check it first from an allowed office client. Then try that same page from a test client in the IoT zone and confirm the client can still reach its intended update service. Repeat for IPv6 if both networks use it.

If both clients fail, fix the test page or routing before claiming isolation. If both succeed, trace any custom include back to its owner and express the intended restriction in supported configuration. Retest after a reboot. A rule someone added interactively on Friday won't necessarily greet you on Monday.

[OpenWrt 22.03 release announcement](https://lists.openwrt.org/pipermail/openwrt-announce/2022-September/000032.html)
