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

## Watch what happens on the second write

Keep the two directories from the example. The next commands use a restrictive mask inside the team directory. Predict the permissions before running them.

```bash
(
  umask 077
  printf '13\n' > team/total
  printf '14\n' > team/next
  stat -c '%a %n' team/total team/next
)
```

The first file stays at 640. The second gets 600. Both were written by the same user, in the same directory, a fraction of a second apart.

The shell opened the existing total and discarded its old contents. The filesystem kept the original file, including its permissions. When the shell looked up next there was nothing to open. It had to create a file, which brought the mask into play.

Now suppose your reporting tool writes the entire report to next, closes it and renames it over total. That's a sensible way to keep a reader from opening a half-written report. It also puts the new file's permissions under the familiar name. A colleague checking only the name and timestamp may never realise the file itself changed.

## Before you change the scheduled job

Compare the group owner of the file with the groups your reader belongs to. Then check every directory leading to it. One private parent directory can make the readable file just as unreachable as before.

### Read the whole path as the reporting user

Imagine the file lives at `/srv/accounts/monthly/total`. A reader needs search permission on each directory in that path. Directory read permission lets the user list names. Search permission lets the user follow a known name to the next component. Granting one doesn't automatically grant the other.

For an illustrative failure, assume accounts is owned by the finance group with mode 750 while monthly belongs to the reports group with mode 750. A user who belongs only to reports can get stopped at accounts before Linux even reaches the directory you've spent the morning fixing.

Confirm which group is meant to see the report before changing a parent directory. Broadening access there can affect every other report below it.

If those checks pass, record the mask from inside the job. Your interactive shell may start with a different one. An application that explicitly requests 600 will still create a private file under 027. A default directory ACL can also change the calculation.

Test the next newly generated report with a group member. Opening the copy you repaired on Friday tells you very little about Monday.

[Linux umask manual, May 2015](https://github.com/mkerrisk/man-pages/blob/man-pages-4.00/man2/umask.2#L44)
