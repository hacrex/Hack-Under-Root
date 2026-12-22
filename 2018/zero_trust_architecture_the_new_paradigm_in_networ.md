---
id: hur-2018-beyondcorp-device-access
status: draft
archive_year: 2018
category: Access control
labels:
- Access control
- Zero trust
- BeyondCorp
description: Compare two laptops requesting one payroll report. Trace the decision through sign-in, device inventory and application permissions.
---

# Why the same employee gets two answers from an access proxy

An employee signs in from a company laptop and opens a payroll report. Ten minutes later the same person signs in at home on a personal laptop and gets a denial. Should the help desk reset the password?

Start with the last successful step. If both sign-ins succeeded, a new password is unlikely to change which laptop the company recognises.

## Follow the report request

Take a simplified policy based on the access proxy design in Google's BeyondCorp papers. The payroll application accepts requests through a proxy. The proxy can check the user's identity, look up the device and decide whether the pair meets the application's policy. Payroll still decides which reports that person may read.

Suppose the training handbook is available to all employees. Payroll also requires membership in a finance group and a managed device with a recent inventory report. The personal laptop can open the handbook. That success is useful. It confirms the person can sign in and reach a protected application while leaving the device question open.

Now replace the personal laptop with a freshly issued company machine. The asset team recorded its serial number yesterday, but the inventory feed hasn't reached the proxy. The employee sees the same denial. The correct fix this time may be to repair the feed.

## Ask for a decision record

For an authorised test account, record a request identifier, the resource, the policy version, the device record's age and the point that denied access. Avoid copying session cookies into a ticket. Compare the request with a successful one for the same report.

If the proxy allowed both and payroll rejected one, check the account mapping and report permissions inside payroll. If the proxy has no record at all, establish whether the hostname points to the intended entry point.

One last check matters before retiring a network restriction. Can a client still reach the payroll server directly around the proxy? Review the backend's allowed callers and test from a controlled network. A beautifully documented decision at the front door helps only when requests have to pass through it.

For a stale inventory feed, give support a way to check enrolment and escalate an urgent request. Otherwise the quickest apparent fix will be to wave every device through.

[BeyondCorp and the access proxy](https://research.google/pubs/beyondcorp-the-access-proxy/)
