---
id: hur-2017-kali-roll
status: draft
archive_year: 2017
category: Kali Linux
labels:
- Kali Linux
- APT
- Lab maintenance
description: Read an APT simulation on a disposable Kali guest, investigate a proposed removal and decide whether the new image can run tomorrow's lesson.
---

# Kali Rolling wants to remove a package before tomorrow's class

There are twenty lab machines to update before tomorrow's practical. The first one offers several hundred upgrades and one removal.

Which line would you read first? I'd start with the removal. A single missing program can make every copy of the worksheet wrong, and a single removed package can also be completely harmless. The count won't tell you which.

## The date on the ISO tells you where you started

Kali's September 2017.2 release gathers changes made since the April image. Install the earlier image and point it at the rolling repository and there's quite a distance to travel before you're current.

APT has to find a combination of packages that satisfies their dependencies. Sometimes an application depends on a library that's changed names. Sometimes two packages can't be installed together. A full upgrade can propose removing an installed package to arrive at a combination that works.

That means a successful calculation and a useful classroom computer are two different tests. APT has the dependencies. You have tomorrow's lesson plan.

## Ask for the plan first

Use a disposable copy of the teaching machine with the approved repository configuration and a current package index. A simulation using last month's lists answers last month's question. On a Debian-based Kali guest, ask APT to show the proposed full upgrade without installing it.

```bash
apt-get -s dist-upgrade
```

Read the packages listed for removal and the individual lines beginning with `Remv`. Lines beginning with `Inst` identify proposed installations or upgrades. Keep the output together with the date and the identity of the guest.

The simulation doesn't lock the system. A second package job can change the answer underneath you. An ordinary account may also be unable to read parts of the configuration. If APT warns you about that, have the lab administrator repeat the review with the appropriate access.

## The same removal can mean two things

Imagine the following invented fragment. These names are examples.

```text
Remv lesson-viewer [1.4]
Inst lesson-viewer-gtk (2.0)
```

The new package looks like a replacement. Does it provide the command the worksheet calls? Does it still open a file saved by version 1.4? Will the students find the export option in the same place?

On a test guest where the administrator has applied the reviewed update, open a harmless saved exercise, export it and compare the result with the expected copy. If the new program reads the old file but changes the column order, the practical may run perfectly and every automatic marking script may fail.

Now take away the second line. If the old program is the only reader for the class files, you have a reason to stop the rollout and resolve the dependency with the maintainer. Don't force an old package into a new set of libraries just to silence the warning.

## Leave the lab ready for the second period

Keep a known working guest for an isolated rehearsal and document the difference in the new one. If an important security update is outstanding, keep the old environment off the shared network and change the exercise until the corrected image is ready.

I'd roll out the tested image once the first student's exported answer and the instructor's marking program agree. That last check takes five minutes on one machine. It takes an entire class when you miss it.

[Kali Linux 2017.2 release](https://www.kali.org/blog/kali-linux-2017-2-release/) · [Debian Stretch apt-get manual](https://manpages.debian.org/stretch/apt/apt-get.8.en.html)
