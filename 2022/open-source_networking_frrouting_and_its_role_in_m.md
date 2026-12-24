---
id: hur-2022-frr-prefix-boundaries
status: draft
archive_year: 2022
category: Networking
labels:
- Networking
- FRRouting
- BGP
description: Work through prefix lengths and rule order in FRRouting 8.2 before changing a route filter between two clouds.
---

# Why FRRouting accepts the cloud network but drops its subnets

The office can reach the original cloud network. A second cloud advertises a smaller subnet for a migration and that route never appears in the accepted list. Before asking the other team to reset BGP, read the number after the slash in your prefix list.

Take this illustrative policy on an FRRouting 8.2 lab router. The team owns `10.42.0.0/16` and wants to accept its aggregate and subdivisions down to /24. One maintenance subnet must stay local.

```text
ip prefix-list FROM-LAB seq 10 deny 10.42.7.0/24
ip prefix-list FROM-LAB seq 20 permit 10.42.0.0/16 le 24
```

## Do the addresses and lengths agree?

Without `le 24` the permit line matches the /16 exactly. With it, `10.42.8.0/21` qualifies because it sits inside the aggregate and its length falls between 16 and 24 inclusive. A /25 is too specific. A neighbouring `10.43.0.0/16` has an acceptable length but fails containment. Unmatched entries in this defined list fall through to denial.

Move the permit ahead of the deny and the maintenance /24 wins the first match. Rule order matters even though the exception has a longer prefix.

## The traffic that still reaches maintenance

Denying the /24 advertisement doesn't prevent traffic following the covering /16. If maintenance must be unreachable, put the access restriction at the forwarding boundary as well. Route selection and access control solve different problems.

Use `show ip prefix-list FROM-LAB` in the lab CLI to confirm the installed order. Check the inbound policy reference and address family, then compare the accepted prefixes with the four cases above. If an accepted route still misses the forwarding table, check next-hop reachability and competing routes. Repeatedly loosening the filter won't fix an unreachable next hop.

[FRRouting 8.2 prefix lists](https://docs.frrouting.org/en/frr-8.2.2/filter.html) · [Zebra route management](https://docs.frrouting.org/en/stable-8.2/zebra.html)
