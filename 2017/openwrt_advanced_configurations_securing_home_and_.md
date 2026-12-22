---
id: hur-2017-openwrt-printer
status: draft
archive_year: 2017
category: OpenWrt
labels:
- OpenWrt
- DHCP
- Office networking
description: Trace a printer's address through its wireless and wired adapters. Check the lease and print queue before changing a working OpenWrt configuration.
---

# An OpenWrt printer reservation works on Wi-Fi and fails on a cable

The new printer will be easier to share if it stays at one address. You reserve 192.168.8.40 on the office router. Everyone prints a test page. On Monday somebody moves the printer beside the switch, connects an Ethernet cable and the accounts queue stops working.

You open the router and the reservation is still there. Why didn't the printer get it?

Look at the hardware address beside the reservation and compare it with the **active** interface on the printer. One plastic box can contain two perfectly good network adapters.

## What the router recognises

On a typical OpenWrt installation, dnsmasq handles DHCPv4. A client asks for network settings and the server offers a lease. A host entry can associate a particular hardware address with a chosen IPv4 address.

That's useful because the printer can still learn its gateway and other settings from the router. You also have one place to keep track of assignments. The arrangement depends on the client presenting the identity you expected and actually asking for a lease.

Here's the network page from an imaginary printer. Both addresses are examples.

| Connection | Hardware address | Current address |
|---|---|---|
| Wireless | 02:00:00:00:01:10 | Disconnected |
| Ethernet | 02:00:00:00:01:11 | 192.168.8.126 |

The host entry for .40 names the address ending in 10. The cable uses the one ending in 11. A lease at .126 for that adapter is quite consistent with a correctly functioning router.

## Follow one job from the accounts desk

Print the printer's own network summary using its front panel. Check the active adapter, whether automatic addressing is enabled and which subnet it's on. Compare it with the lease information on the office router.

Then open the settings for the failing print queue. Does it point directly to .40, to the printer's name or to a shared queue on another computer? In the last case inspect the destination used by the print server. Altering the client's queue may do nothing at all.

If the Ethernet cable puts the printer on another subnet, stop there. An address reserved for the wireless network may be inappropriate on the wired one. Ask the network owner which segment should host the printer before changing any assignments.

## Make the repair last through the next move

For a small office with both connections on the same trusted LAN, I'd choose one interface, disable the unused one on the printer and update the reservation for the intended adapter. Confirm the address is available and belongs to the correct subnet. Keep a copy of the previous settings.

Renew the lease through the printer's normal controls during a quiet period. Check the new lease and send one identified test page from accounts. A page printed from the front panel only proves the paper mechanism works.

If both interfaces have to remain active, give them distinct addresses and document which destination the print server uses. Put that information on the installation sheet beside the printer. The next person moving it will probably have a cable in one hand and very little interest in DHCP.

[The DHCP protocol](https://www.rfc-editor.org/rfc/rfc2131) · [Host entries in the 17.01.4 dnsmasq startup script](https://github.com/openwrt/openwrt/blob/v17.01.4/package/network/services/dnsmasq/files/dnsmasq.init#L254)
