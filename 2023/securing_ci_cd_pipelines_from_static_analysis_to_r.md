---
id: hur-2023-oidc-environment-subject
status: draft
archive_year: 2023
category: DevOps
labels:
- DevOps
- GitHub Actions
- AWS
description: Compare the GitHub OIDC subject for a branch with the subject for an environment and put branch checks in the right place.
---

# Why adding a GitHub environment breaks a working AWS deployment

Yesterday's deployment assumed an AWS role from the main branch. Today you add a GitHub environment for required reviews. The reviewer approves, the job starts and AWS refuses the role. The repository and branch names haven't changed.

The identity the job presents may have changed. With GitHub's default OpenID Connect subject format, a job referencing an environment identifies that environment in the subject.

## Compare the expected strings

For a fictional repository, a branch job on main and a job using the production environment have these respective subject values.

```text
repo:example/orders:ref:refs/heads/main
repo:example/orders:environment:production
```

An exact match for the first string won't match the second. The role trust policy controls who can obtain the AWS credentials. The role's permissions policy controls what those credentials can do. Giving the role wider resource permissions can't make a rejected identity pass the first check.

Verify the actual owner, repository and environment spelling, whether the organisation customises subjects and the configured audience. For the usual AWS action integration the audience is `sts.amazonaws.com`. Check that the job has permission to request an ID token. Keep raw tokens out of build logs.

## Keep the branch restriction when the subject changes

If production should accept deployments only from main, configure deployment branch restrictions on the GitHub environment and preserve required review. Match the exact environment subject and audience in the AWS trust policy. A repository-wide wildcard would admit more identities than this release needs.

Rehearse with a separate test role and environment. Confirm an allowed branch reaches the approval step and obtains only the planned identity after approval. A disallowed branch should stop at the environment boundary. Test the second path even if the first succeeds.

If role assumption succeeds and a later upload fails, move on to the individual AWS action and resource. That's a different decision with a different audit trail.

[GitHub OIDC for AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) · [AWS federation example](https://aws.amazon.com/blogs/security/use-iam-roles-to-connect-github-actions-to-actions-in-aws/)
