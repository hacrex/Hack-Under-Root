---
id: hur-2025-ipv6-dual-stack-cloud
status: draft
category: Networking
archive_year: 2025
labels:
- IPv6
- Cloud Networking
- DNS
description: Compare IPv4 and IPv6 requests to the same cloud endpoint and find the broken step before changing public DNS.
---

# The website works on office Wi-Fi but stalls on mobile data. Try IPv6 first

A shop adds an AAAA record on Friday. The office still gets a checkout page in half a second. Customers on a mobile network see a blank screen followed by a perfectly usable site several seconds later. Should you blame the mobile provider?

First check whether the two groups reached the shop over the same address family. A browser can try more than one address and recover from a broken path. By the time the page appears, the successful connection has hidden most of the evidence.

## Make two requests from one place

Use a dual-stack test machine and a harmless URL on a service you operate. Replace the reserved name in this example. The options keep the hostname and certificate checks intact while changing the address family.

```bash
for family in -4 -6; do
  curl "$family" -sS --max-time 10 -o /dev/null \
    -w '%{remote_ip} %{http_code} %{time_connect} %{time_total}\n' \
    https://shop.example/status
done
```

Suppose IPv4 returns 200 and IPv6 times out. Verify the test machine has a working IPv6 route to a known service first. Then compare the published AAAA address with the one on the intended load balancer. Inspect the listener, route and corresponding cloud firewall rules. An IPv4 address range covers no IPv6 clients.

A certificate mismatch gives you a much better clue than a timeout. Something completed a connection. Check whether the AAAA record leads to an older frontend with a different certificate.

## Try the page that actually failed

A tiny status response can succeed while a larger checkout response stalls. Compare a small file and a larger static object served through the same path. Ask the network team to check path MTU discovery and delivery of ICMPv6 Packet Too Big messages. A large response can also be slow at the origin, so compare its server timings.

During rollout, chart connection failures and time to first byte separately for each family. Keep a tested DNS rollback and allow for cached answers. A browser eventually finding IPv4 is a poor reason to declare the IPv6 rollout finished.

[IPv6 specification](https://www.rfc-editor.org/rfc/rfc8200) · [Happy Eyeballs](https://www.rfc-editor.org/rfc/rfc8305) · [curl options](https://curl.se/docs/manpage.html)
