---
id: hur-2024-vlan-access-port
status: draft
archive_year: 2024
category: Networking
labels:
- Networking
- RouterOS
- OpenWrt
description: Trace an untagged DHCP request across a guest access port and a tagged uplink before changing a router's address pool.
---

# A guest gets an office IP on RouterOS or OpenWrt. Follow the untagged frame

A visitor plugs into the guest socket and gets an address from the accounts department. The guest DHCP pool has hundreds of free addresses. Leave the pool alone for a minute. The visitor's first broadcast may never have reached it.

Use a spare switch and router with an independent management connection for this exercise. Enabling VLAN filtering on the interface carrying your only administrative session can leave you outside your own lab.

## Give each port a sentence

Suppose VLAN 10 serves the office and VLAN 30 serves guests. Port three connects to an ordinary laptop. The uplink carries both networks to the router.

An untagged frame arriving on port three should enter VLAN 30. A frame from VLAN 30 leaving towards the laptop should have its tag removed. The uplink should carry VLAN 30 tagged in both directions. Write those requirements down before comparing menus.

On a VLAN-aware RouterOS bridge, inspect the port's PVID for untagged ingress and the bridge VLAN table for membership and egress. On an OpenWrt device using Linux DSA, examine bridge VLAN filtering, the primary VLAN assignment and tagged or untagged membership for each bridge port. Hardware layouts vary. Match the printed socket to the interface first.

## Read the address as a clue

If port three still assigns incoming frames to VLAN 10, the office server might quite correctly answer the request it sees. If ingress is right but the uplink omits VLAN 30, the laptop may get no lease at all.

Renew the lease on a dedicated lab client. Check the server that issued it, the gateway and the expected test service. Repeat on an office socket to catch accidental reassignment.

Finally check access to a controlled office-only destination. A guest address proves the client reached the intended broadcast domain. Inter-VLAN routing and firewall policy decide what it can reach next.

[RouterOS bridge VLAN table](https://help.mikrotik.com/docs/spaces/ROS/pages/28606465/Bridge%2BVLAN%2BTable) · [Linux DSA configuration](https://docs.kernel.org/6.10/networking/dsa/dsa.html)
