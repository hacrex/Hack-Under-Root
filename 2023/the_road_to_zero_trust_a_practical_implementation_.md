---
id: hur-2023-zero-trust-revocation
status: draft
archive_year: 2023
category: Security
labels:
- Security
- Zero Trust
- Identity
description: Measure the delay between a group change and a denied request across sign-in, active sessions and cached application data.
---

# How long can a removed user keep an open dashboard?

Removing a contractor from the reporting group takes five seconds. The contractor's browser already has the dashboard open. At what point does the next report stop loading?

A useful zero trust exercise starts with a stopwatch and an ordinary test account. It ends with a measured access window that the owner of the data understands.

## Test three different kinds of access

Use an isolated app with fictional reports, a test group and permission to change its membership. Open one session and load the first report. Keep a second authorised account as a control. Record the time you remove the first account from the group.

Try a fresh login, request a different report from the open session and revisit the original screen. Record the result of each request and the application's access decision. The old screen may simply be displaying bytes already in memory. A different report with a unique test marker makes a stronger check.

Suppose fresh access stops after 30 seconds while the existing session retrieves new data for another 14 minutes. The identity provider has probably received the change. Follow the application session, token claims and any authorisation cache. Compare the application's decision timestamps with the group change before blaming a particular token lifetime.

## Put the time limit in writing

For a dashboard that must block new reads within two minutes, a fifteen-minute permission cache needs an invalidation mechanism or a shorter decision interval. More frequent checks add load and introduce a dependency on the policy service. Decide what a sensitive request should do when that service is unavailable.

Repeat the test halfway through a session and just after issuing a fresh one. Include any continuously updating connection. A dashboard can subscribe once and receive updates without making a new page request.

Record the longest observed window and the enforcement point responsible. A sign-in audit proves who entered. The report owner also needs to know when access ended.

[NIST SP 800-207 Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
