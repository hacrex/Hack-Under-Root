---
id: hur-2015-check-overlapping-subnets
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Networking
- Python
description: Check a proposed office network against existing routes with Python 3.4 and catch a collision that a spreadsheet can miss.
---

# Will the new office subnet overlap your VPN routes?

The branch office asks for 10.42.18.0/24. A search through the VPN spreadsheet finds no row starting with 10.42.18. Good to go?

There's a row for 10.42.16.0/22. That one entry covers four /24 networks, from 10.42.16.0 through 10.42.19.255. Your proposed office sits right inside it.

This is the kind of mistake that shows up as a remarkably selective outage. Most of the head office works over the VPN. One floor appears to have dropped off the planet.

## Work the first collision out on paper

An IPv4 address has 32 bits. A /22 keeps 22 of them fixed. That leaves ten bits to vary, giving 1,024 possible addresses. You can draw that as four consecutive blocks of 256 addresses each.

| Third octet | Address range covered by the summary |
|---|---|
| 16 | 10.42.16.0 through 10.42.16.255 |
| 17 | 10.42.17.0 through 10.42.17.255 |
| 18 | 10.42.18.0 through 10.42.18.255 |
| 19 | 10.42.19.0 through 10.42.19.255 |

Those are address ranges, including their boundaries. Don't use the total as your count of available desktop leases.

Why start at 16? The first two octets use sixteen bits. Six more bits of the third octet belong to the network. Its last two bits can run through four combinations. That puts the boundaries at multiples of four. If someone writes 10.42.18.0/22 as the network itself, stop and check the intention. It describes an address inside the block, two /24s away from its beginning.

## Let Python draw the boundaries

Python 3.4 includes the ipaddress module. Run this from a shell with Python 3 installed. The list is fictional, so you can experiment without touching any network settings.

```bash
python3 - <<'PY'
from ipaddress import ip_network

branch = ip_network('10.42.18.0/24')
routes = ['10.42.16.0/22', '10.42.20.0/24',
          '10.42.18.128/25']
for text in routes:
    route = ip_network(text)
    if branch.overlaps(route):
        print(route, route.network_address,
              route.broadcast_address)
PY
```

Two lines should appear. The /22 surrounds the proposed office. The /25 fits entirely inside it. A check that asks only whether the branch's first address belongs to each existing route misses the second collision.

Change the proposed network to 10.42.21.0/24 and run it again. Silence means it cleared these three entries. It can't tell you about a subnet somebody forgot to put in the sheet.

### A typo worth keeping visible

Try passing `10.42.18.0/22` to `ip_network` with its normal strict setting. Python raises a ValueError because the address has host bits set. Using `strict=False` gives you 10.42.16.0/22. That conversion is handy when the input is an interface address. For an allocation request it can silently widen a proposal beyond the office you discussed.

I'd put the rejected row back in front of the person who supplied it. They may have meant a /24 beginning at 18, or the complete /22 beginning at 16. Those answers reserve very different amounts of address space.

## When an overlap matters

A summary route can deliberately cover smaller networks. Ask who owns the addresses underneath it. If the VPN points at a remote office using the very same addresses you plan to issue locally, a computer can try to reach a colleague's server on its own LAN.

Think of a printer at 10.42.18.40 in the branch and a payroll server at the same address across the tunnel. A branch laptop configured for the local /24 can treat that destination as directly connected. The request never needs to reach the VPN gateway. A healthy tunnel status tells you nothing about that particular request.

Check the allocation list at both ends before handing out leases. It's much easier to correct one row while the office still consists of a floor plan and a box of cables.

[Python 3.4.3 network comparisons](https://github.com/python/cpython/blob/v3.4.3/Doc/library/ipaddress.rst#L462)
