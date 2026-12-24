---
id: hur-2023-sase-first-byte
status: draft
archive_year: 2023
category: Networking
labels:
- Networking
- SASE
- Performance
description: Split a branch request into connection, TLS and first-byte timings before blaming a cloud security gateway.
---

# The SASE gateway is nearby. Why is the first page still slow?

The branch office can reach its new secure access gateway in a few milliseconds. Opening the expense portal still takes two seconds. Both observations can be accurate. The gateway may finish its part of the connection close to the user and fetch the page from much farther away.

Measure a real request through the approved path. A ping to the nearest point of presence ends too early to tell you much about the rest of the trip.

## Take one request apart

Use a harmless, authorised test endpoint that follows the same policy as the application. Replace the reserved example hostname below. This curl command makes one request and prints cumulative seconds from the start.

```bash
curl -sS -o /dev/null \
  -w '%{http_code} %{time_namelookup} %{time_connect} %{time_appconnect} %{time_starttransfer} %{time_total}\n' \
  https://portal.example/status
```

Imagine a 200 response with times of 0.02, 0.06, 0.15, 1.85 and 1.90. About 1.70 seconds pass between TLS completion and the first response byte. The body arrives in another 0.05 seconds. Buying bandwidth to move that small body faster has little upside.

An explicit proxy or tunnel changes which peer the connection times describe. Confirm the client follows the intended path. A redirect or a login page can also give a deceptively quick result.

## Compare the other side of the gateway

Match a request ID with the gateway and application logs. If the application spends 1.6 seconds building the response, investigate that work first. If it spends 40 milliseconds, inspect the upstream route, inspection queue and connection reuse with the network team.

Repeat with the same object, time window and policy at a second branch. A delay confined to one site suggests a different investigation from a delay every branch sees at payroll time.

[Cloudflare One architecture](https://blog.cloudflare.com/introducing-cloudflare-one/) · [curl time to first byte](https://curl.se/libcurl/c/CURLINFO_STARTTRANSFER_TIME.html)
