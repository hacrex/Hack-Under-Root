---
id: hur-2014-shellshock-package-check
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Ubuntu
- Patch management
description: Read three Ubuntu security notices in sequence and check a local Bash package against the right distribution revision.
---

# Shellshock — why a Bash update on Wednesday needed another look on Saturday

The maintenance log says “Bash updated, 24 September”. It's signed, timed and perfectly accurate. Three days later the machine is back on the list.

Did somebody restore an old disk? Did the update fail? There's a simpler explanation worth checking first. The list of fixes changed while the machine stayed exactly as you left it.

For anyone looking after more than a handful of Linux installations, Shellshock is a good reason to keep the package revision beside the date in the maintenance book.

## Why a shell matters to a server nobody logs into

Bash starts up in more places than a terminal window. Software can start a shell to carry out a task. The new process inherits a collection of named values called its environment. Bash also supports carrying shell functions into a child shell.

The September notices describe problems in the way Bash handled that information when starting up. A service that started an affected shell could therefore matter even on a machine where no customer had a login. Whether a particular application passed outside data along that route depended on how it was built and configured.

For the administrator, separate the inventory question from the exposure question. You can identify and update the installed package while the service owner works out where it was used. You don't have to reproduce the fault on a public server.

## Read across one release

Here's one distribution and one release, Ubuntu 14.04 LTS. Keep your finger on the same row of each notice.

| Notice date | Ubuntu notice | Bash revision listed for 14.04 |
|---|---|---|
| 24 September | [USN-2362-1](https://ubuntu.com/security/notices/USN-2362-1) | 4.3-7ubuntu1.1 |
| 25 September | [USN-2363-1](https://ubuntu.com/security/notices/USN-2363-1) | 4.3-7ubuntu1.2 |
| 27 September | [USN-2364-1](https://ubuntu.com/security/notices/USN-2364-1) | 4.3-7ubuntu1.4 |

A report that records only 4.3 looks identical on all three days. The distribution revision at the other end of the string carries the information you need. These are milestones from the notices. Use the latest applicable vendor guidance for the machine you're responsible for.

## Test the inventory rule on paper first

Suppose the package log from one 14.04 machine reads 4.3-7ubuntu1.2. Would you mark it complete against the third notice? You can ask Debian's package comparison utility using just the two example strings.

```bash
if dpkg --compare-versions 4.3-7ubuntu1.2 ge 4.3-7ubuntu1.4
then
    echo 'Meets the selected revision'
else
    echo 'Check the later update'
fi
```

It should print the second message. Swap the example revision on the left for 4.3-7ubuntu1.4 and the result changes. The command didn't inspect your computer. It checked the decision you'd make given those two pieces of evidence.

To read the actual installed revision on a machine you maintain, use the local package database.

```bash
dpkg-query -W -f='${Package} ${Version} ${Status}\n' bash
```

Check that the last word is `installed`. Record the operating system release with that result. Don't compare a different distribution's version string with the Ubuntu row above.

## The copy most likely to escape the list

Imagine a server you rebuild from a saved image every Monday. You can patch the running copy on Saturday, write down the correct version and undo the work two mornings later by starting a fresh machine from Friday's image.

Start a disposable copy of the image on an isolated test network and check it the same way. Correct the source image or the provisioning procedure, then repeat that first-boot check. A useful maintenance record tells the next administrator which revision was running and which revision will appear when the machine is replaced.
