---
id: hur-2026-cloud-iam-permission-boundaries
status: draft
category: Cybersecurity & Hacking
archive_year: 2026
labels:
- AWS
- IAM
- Cloud Security
description: Trace a denied report download through identity policies, a permissions boundary and organisation controls using a small sandbox example.
---

# The AWS role allows the action. Why does its permissions boundary still matter?

A nightly job needs one object from the monthly reports bucket. The role policy permits `s3:GetObject`. The object exists. The job receives AccessDenied.

Before attaching another allow policy, find the identity that made the request and the maximum permissions it was allowed to use. A permissions boundary can limit grants made through identity policies. Adding the same grant twice doesn't change that ceiling.

## Put one action on paper

Consider a same-account exercise with no resource policy grant, no explicit deny, no additional encryption permission requirement and no restrictions from the session or organisation. The role permits reading objects under `reports/monthly/`. Its boundary allows reading only under `reports/daily/`.

A request for `monthly/april.csv` passes the role policy but falls outside the boundary. A request for `daily/april.csv` fits the boundary but has no matching identity grant. In this simplified example the role can read neither file.

Align both with the approved monthly prefix in a sandbox. A monthly read should now succeed while a daily read and a write remain unavailable. Record all three results. A single successful read tells you nothing about whether the role can also replace the report.

## Check the identity before changing the policy

Run `aws sts get-caller-identity` inside the same authorised test job. Compare the account and assumed role with the deployment configuration. Keep account details in the restricted job record. A shell on an administrator's laptop may use entirely different credentials.

For the real request, inspect applicable session policies, organisation controls, resource policies and explicit denies. A bucket policy granting directly to a particular principal can affect the evaluation differently depending on the principal type. The two-policy intersection above doesn't describe every resource-based grant.

Check the exact operation too. Listing a bucket and reading a known object use different actions and resource forms. If a client insists on listing before reading, decide whether it actually needs discovery. A known report key may let you remove that extra request altogether.

[IAM permissions boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)
