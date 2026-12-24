---
id: hur-2024-ai-subnet-check
status: draft
archive_year: 2024
category: Networking
labels:
- Networking
- Python
- Automation
description: Use ipaddress to catch a nested subnet and a misaligned network before an infrastructure change reaches the cloud account.
---

# Check an AI-generated subnet plan in seven lines of Python

A proposed subnet begins at `10.18.6.0`. The spreadsheet has no other row starting with that address. The network is already in use.

An assistant scanning names or first addresses can miss a subnet entirely contained in a larger block. A small Python check can settle the address arithmetic before anyone runs a deployment.

## Start with the ranges that share routing

Use Python 3.12 and an offline inventory for a single address space. The following example mixes one existing block and two proposed allocations.

```python
from ipaddress import ip_network
from itertools import combinations
ranges = ["10.18.4.0/22", "10.18.6.0/24", "10.18.8.0/24"]
nets = [ip_network(s) for s in ranges]
for left, right in combinations(nets, 2):
    if left.overlaps(right):
        print(left, right)
```

The /22 spans `10.18.4.0` through `10.18.7.255`. The first /24 falls inside it. The second begins immediately after it, so only one pair prints.

Change the larger range to `10.18.6.0/22`. The default strict parser raises a value error because that address has host bits set. A forgiving parser could silently move the start back to `10.18.4.0`. In an allocation review, ask the author which boundary they intended.

## Some overlaps are deliberate

A parent network is supposed to contain its subnets. Comparing every parent with every child produces a screen of expected matches. Validate containment separately, then compare sibling allocations that must be disjoint. Include remote ranges reachable through planned network connections.

An empty result covers only the inventory you supplied. Before accepting a new block, compare against the address manager's latest reservations and record the allocation there. Two teams can pass the same offline test on Monday morning and still ask for the same space.

[Python 3.12 network objects](https://docs.python.org/3.12/library/ipaddress.html)
