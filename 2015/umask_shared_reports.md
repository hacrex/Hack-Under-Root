---
id: hur-2015-umask-shared-reports
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Linux
- File permissions
description: Compare file and directory modes under two creation masks and trace a scheduled report that other group members cannot read.
---

# Why a Linux report opens for you but fails for your team

You fix the permissions on Friday's sales report. On Monday the accounts team calls again. Friday's copy opens beautifully. Monday's gives them Permission denied.

Check whether the report job creates a fresh file each morning. Every new file gets its own permissions. A change to last week's copy leaves the next run free to repeat the mistake.

## Why the same mask gives two different answers

A regular file created by shell redirection usually starts with requested mode 666. A directory usually starts with 777 because the execute bit on a directory allows you to search through it. The process's file creation mask removes permissions from those requests.

Try both in a fresh scratch directory on Linux without a default access control list. The parentheses keep each change inside its own subshell.

```bash
(umask 077 && mkdir private && printf '12\n' > private/total)
(umask 027 && mkdir team && printf '12\n' > team/total)
stat -c '%a %n' private private/total team team/total
```

Look for 700 and 600 in the first pair, then 750 and 640 in the second. With 027 the group can read the team file and traverse the team directory. Other users receive no permissions from those mode bits.

Here's why plain subtraction is a poor way to remember this. Removing group execute from a regular file that never requested execute does nothing. The mask can only take away bits that were requested.

## Before you change the scheduled job

Compare the group owner of the file with the groups your reader belongs to. Then check every directory leading to it. One private parent directory can make the readable file just as unreachable as before.

If those checks pass, record the mask from inside the job. Your interactive shell may start with a different one. An application that explicitly requests 600 will still create a private file under 027. A default directory ACL can also change the calculation.

Test the next newly generated report with a group member. Opening the copy you repaired on Friday tells you very little about Monday.

[Linux umask manual, May 2015](https://github.com/mkerrisk/man-pages/blob/man-pages-4.00/man2/umask.2#L44)
