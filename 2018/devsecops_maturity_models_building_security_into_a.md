---
id: hur-2018-required-ci-check
status: draft
archive_year: 2018
category: DevSecOps
labels:
- DevSecOps
- GitHub
- Continuous integration
description: Use a harmless fixture to follow a failed test through a shell pipeline, the CI status and the branch rule that decides whether a change can merge.
---

# Can a failed security test still let a pull request merge?

A red line in the build log and a green tick beside the commit can both be accurate. The test failed. The program writing its output to a file succeeded. Guess which exit code the build server received.

Before you add another check to a release pipeline, follow one ordinary failure all the way to the merge button.

## Reproduce the green build in Bash

Run this in an empty scratch directory in Bash with automatic exit on error disabled. The two tiny files stand in for an approved list of permissions and the list a proposed change requests. Nothing here changes real permissions.

```bash
printf '%s\n' read > approved
printf '%s\n' read write > proposed
diff -u approved proposed | tee result.log
echo "$?"
```

The line `+write` appears in the output. Yet the printed status is normally zero. By default Bash takes the status of the last command in a pipeline. Here `tee` successfully copied the report. A CI job that returns that status tells GitHub everything went well.

```bash
set -o pipefail
diff -u approved proposed | tee result.log
echo "$?"
```

Expect 1 for the difference when the log write succeeds. In a real job make the pipeline the final command or propagate its status explicitly. That handy `echo` can itself turn the job green. Treat trouble reading either file as a failed check too. A missing baseline deserves a different diagnostic from a permission change.

## Try to merge the harmless change

In a private practice repository, require the job's status on the protected branch. Open a pull request with the extra line and check that the failed status belongs to the latest commit. Leave it unmerged.

Remove the line and push again. The new commit should pass. If both versions pass, compare the runner's shell and job exit status with your terminal. If both fail, inspect the baseline path in the checkout.

One more case matters. What happens when the job never reports? A required check should keep the change waiting. That delay has a cost when CI is down. Decide who repairs the runner before the next urgent release.

[Bash pipeline status](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html) · [GitHub required checks](https://github.blog/news-insights/product-news/protected-branches-and-required-status-checks/)
