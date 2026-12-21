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

## When an overlap matters

A summary route can deliberately cover smaller networks. Ask who owns the addresses underneath it. If the VPN points at a remote office using the very same addresses you plan to issue locally, a computer can try to reach a colleague's server on its own LAN.

Check the allocation list at both ends before handing out leases. It's much easier to correct one row while the office still consists of a floor plan and a box of cables.

[Python 3.4.3 network comparisons](https://github.com/python/cpython/blob/v3.4.3/Doc/library/ipaddress.rst#L462)
