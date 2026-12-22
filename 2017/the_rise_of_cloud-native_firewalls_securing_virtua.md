---
id: hur-2017-vpc-return
status: draft
archive_year: 2017
category: AWS
labels:
- AWS
- VPC
- Network access controls
description: Follow an HTTPS request and its reply through a VPC subnet boundary. Read a security group and a network ACL using the right destination port.
---

# Why an AWS firewall rule for port 443 can still leave a client waiting

A web service in a test VPC receives a request from another subnet. The client eventually gives up. The administrator opens the network access list and points to port 443 in both directions.

There are two ports in this conversation. Only one of them is 443.

Write down the address and port at each end before opening the console. Once you turn the paper around to follow the reply, the missing part of the rule becomes much easier to see.

## A connection with four numbers

Use an imaginary application server and a client in separate subnets of the same Amazon VPC. Assume the routes are in place, the service is listening and the client subnet permits the exchange. We're interested in the server subnet's boundary.

The client chooses a temporary source port, 51024 in this example, and contacts the server's HTTPS port. The server sends the response back to the address and port that started the exchange.

| At the server subnet | Source | Destination |
|---|---|---|
| Request entering | 10.0.1.8 port 51024 | 10.0.2.9 port 443 |
| Reply leaving | 10.0.2.9 port 443 | 10.0.1.8 port 51024 |

The outbound destination in the second line is 51024. An outbound network ACL entry matching only destination port 443 doesn't cover this reply. It would cover a different conversation where the server itself contacted an HTTPS service.

## Two controls with different memories

A security group associated with a network interface is stateful. Traffic returning as part of an allowed connection can pass through that group without a separate rule for the reply. That's useful here because the temporary port belongs to the client.

A subnet network ACL evaluates traffic in each direction independently. It examines numbered rules in order, beginning with the lowest number, and uses the first match. For a custom list you need to account for both halves of the exchange. An earlier matching denial can settle the question before a later allowance is reached.

An allowed security group decision doesn't overrule a subnet denial. That explains how a colleague can show you a correct security group and still have a genuine networking problem.

## Don't build a permanent rule around 51024

Imagine the next connection uses 51025. A rule tailored to yesterday's single example would leave you back at the start. Find out which temporary port range the actual client population uses. Different operating systems and intermediaries can make different choices.

For a controlled change, review the documented range and intended peer subnets with the network owner. Model the return path on paper before testing in an isolated copy. Keep the source and destination ranges as narrow as the application design permits.

Now put a load balancer in front of the server. It may establish a separate connection to the backend. Your second table needs the addresses and ports the server actually sees on that connection. Copying the browser's numbers into it would send you looking in the wrong subnet.

Keep both tables with the change record. A diagram with a single arrow marked HTTPS would have hidden the very number you needed.

[AWS security group behaviour](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) · [Network ACL evaluation](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) · [AWS examples of temporary port ranges](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html)
