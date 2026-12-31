---
id: hur-2025-zero-trust-workload-identity
status: draft
category: Cybersecurity & Hacking
archive_year: 2025
labels:
- Zero Trust
- SPIFFE
- Cloud Identity
description: Follow a short-lived workload credential between services and test audience, action and renewal with separate staging identities.
---

# One workload identity, two services and a token the second service should refuse

The invoice worker can read a customer address. It can also change the customer's payment destination. Both operations use the same shared service account, so the audit log tells you almost nothing about which program initiated the change.

Give the worker its own identity before replacing the credential format. Shortening a shared credential's lifetime still leaves every holder with the same reach during that lifetime.

## Start with one permitted operation

Imagine a staging worker identified as `spiffe://lab.example/billing/invoice`. Its job is to request a shipping address from the directory service. It never needs to write payment details.

In a SPIFFE deployment, a workload can obtain identity documents through the local Workload API after the implementation establishes which workload is asking. The receiving service needs the correct trust material and policy. With an X.509 identity, a mutual TLS connection can authenticate the caller. The directory still decides whether that caller may read an address.

For an audience-specific JWT-SVID, obtain a token for the directory. Have the receiver use a supported verifier to validate the token against the trust domain and expected audience, including its time limits. Keep raw credentials out of application logs.

## Ask the staging team for three results

Use synthetic accounts. A directory read by the invoice worker should succeed. An attempted update of the same synthetic record should receive a policy denial. A separate reporting service should reject the directory-only token even if it recognises the workload identity.

If the update succeeds, inspect which rule authorises the operation. If both requests fail after a routine rotation, examine trust bundle updates, clock agreement and whether the client still holds an expired identity document.

Finally, leave a test worker running through renewal. Record the identity and decision before and after the change. A process that acquires credentials only at startup may look healthy throughout a short deployment test and stop working after lunch.

Retire the old shared credential only after confirming the new path works and the application has stopped using its fallback. Include a plan for isolating a workload during an incident while existing credentials or connections remain valid.

[SPIFFE overview](https://spiffe.io/docs/latest/spiffe-about/overview/) · [Workload identity concepts](https://spiffe.io/docs/latest/spiffe-about/spiffe-concepts/)
