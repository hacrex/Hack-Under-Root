---
id: hur-2017-vpc-ipv6
status: draft
archive_year: 2017
category: AWS
labels:
- AWS
- IPv6
- Cloud networking
description: Trace a dual-stack worker through a VPC route table and a DNS lookup. Learn how an IPv4 success can hide a missing IPv6 route.
---

# Your EC2 instance has an IPv6 address. Where does its traffic go?

The inventory says every worker has an IPv6 address. The nightly catalogue download finished on time. Are you ready to tell the customer the download works over IPv6?

You still need to know which address the worker used. A machine with two ways to get somewhere can finish a job quite happily while one of the roads ends at the subnet boundary.

## Give the worker a destination

Amazon's January expansion of IPv6 support for EC2 lets a VPC use IPv4 and IPv6 together. Take a worker in a private subnet. It needs to start a connection to a supplier each night. The supplier has no reason to start a new connection back to the worker.

The supplier publishes an A record for IPv4 and an AAAA record for IPv6. A client gets both answers. Depending on the software, it may try one first or arrange competing attempts and use the connection that succeeds. That's good for the person waiting for the catalogue. It makes a green job report rather poor evidence about which route worked.

Consider this simplified design for destinations outside the VPC. Local VPC routes are left out of the table.

| Destination | Target |
|---|---|
| 0.0.0.0/0 | IPv4 NAT gateway |
| ::/0 | Egress-only Internet gateway |

The first row covers IPv4 destinations. No IPv6 address can match it. For the worker's IPv6 traffic, the second row provides an outbound path that allows replies while preventing new connections initiated from the Internet through that gateway.

## Try the match without an AWS account

Use Python 3.3 or later. Both addresses below are reserved for documentation. The script compares numbers locally and sends no traffic.

```python
from ipaddress import ip_address, ip_network

routes = [("0.0.0.0/0", "NAT"), ("::/0", "egress-only")]
for text in ("192.0.2.7", "2001:db8::7"):
    address = ip_address(text)
    matches = [name for prefix, name in routes
               if address in ip_network(prefix)]
    print(text, matches)
```

Each address should find one row. Take the IPv6 row out and run the example again. The second list is now empty even though the address itself is perfectly valid. This exercise shows address family matching only. A real route table can have more specific entries that take precedence.

## The route exists. The application still chose IPv4.

Look at the route table associated with the worker's subnet, the security group rules for the relevant address family and the network access list in both directions. Check whether the supplier actually serves that hostname over IPv6. Publishing an address and listening on it are separate jobs.

For a controlled rehearsal, have the application record the remote address it connected to for a harmless test download. Keep the normal dual-stack run and an IPv6-only test against a service you operate. Compare the actual file received in each case.

If the ordinary job still succeeds and the second one fails, you've found a useful distinction. The catalogue is available to today's workers. The next worker that has only IPv6 will need a little more work.

[AWS IPv6 regional expansion](https://aws.amazon.com/about-aws/whats-new/2017/01/announcing-internet-protocol-version-6-ipv6-support-for-ec2-instances-in-amazon-virtual-private-cloud-vpc-regional-expansion/) · [Dual-stack client behaviour in RFC 6555](https://www.rfc-editor.org/rfc/rfc6555) · [Python 3.6 address handling](https://github.com/python/cpython/blob/v3.6.3/Lib/ipaddress.py)
