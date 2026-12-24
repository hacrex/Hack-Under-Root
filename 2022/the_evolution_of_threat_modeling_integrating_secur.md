---
id: hur-2022-export-permissions
status: draft
archive_year: 2022
category: Security
labels:
- Security
- Threat Modeling
- Access Control
description: Trace a queued PDF through a permission change and turn an overlooked access decision into a regression test.
---

# Who can download yesterday's payroll export after a team transfer?

A manager requests the branch payroll report at 4:55. At five the manager moves to a different branch. At 5:03 an email arrives with a download link. Should the old branch's salaries still be one click away?

For a report restricted to current branch managers, the answer is no. Writing that rule down takes less time than drawing the architecture. Now follow the request through the system and see where the rule has to hold.

## One click leaves three copies of a decision

The web application checks the manager's role and queues a job. A background worker reads payroll with its own service identity and creates a PDF. A notification service sends an address for the finished file.

The first check was correct at 4:55. It can't predict a transfer. The worker's ability to read every branch proves very little about the recipient. A direct link that remains valid on its own may keep working long after the application removes the manager's menu item.

Bind the job to its requester, branch and reporting period. Decide whether a transfer should cancel queued work. For current-membership access, make the download handler check the authenticated reader's present permission for that report. Consider cached copies and the lifetime of any temporary file links.

## Give the reviewer a clock

Use two fictional branches and synthetic salaries. Let a manager request a report, pause the worker, transfer the manager and resume. Check the old link from the existing session and a fresh session. Confirm an eligible reviewer can still retrieve the intended document.

Repeat with the transfer after the PDF is ready. A failure only in the second case points towards delivery or caching. Record the decision and report ID without logging salaries or a usable link.

Once someone downloads a file, a later role change can't recall that copy. If that consequence is unacceptable, reconsider whether the workflow needs an export at all.

[OWASP threat modeling project](https://owasp.org/www-project-threat-modeling/)
