---
id: hur-2021-arch-repository-priority
status: draft
archive_year: 2021
category: Arch Linux
labels:
- Arch Linux
- Package management
- BlackArch
description: Trace two packages with the same name through pacman's repository order. Check which copy the next install would select without changing the machine.
---

# Why pacman can choose an older package after you add BlackArch

Your Arch workstation has version 3.2 of a library. A second machine in the lab gets 3.1 from a fresh install. Both administrators updated their package databases this morning. Before blaming a slow mirror, compare the order of the repositories.

Adding a third-party repository such as BlackArch changes the list of people supplying software to your machine. It can also change which package wins when two repositories offer the same name.

## Try the decision on paper

Suppose a private classroom repository called `lab` contains `report-viewer` version 3.1. The repository called `extra` carries 3.2. These names and versions illustrate a collision. They don't describe a particular BlackArch package.

For a fresh install by name, pacman gives the first eligible repository containing that name priority. Put `lab` above `extra` and the older build can win. Moving the line that includes the mirror list inside `lab` changes where that repository downloads from. It doesn't move `lab` behind `extra`.

Now change one detail. The laptop already has 3.2 installed. An ordinary system upgrade generally won't downgrade that installed package to 3.1. The laptop and the new workstation can disagree even with identical configuration files.

## Ask three questions before changing the order

On an Arch machine with existing sync databases, substitute a real package name for the example below. These queries make no installation changes.

```bash
name=report-viewer
pacman -Q "$name"
pacman -Sl | awk -v n="$name" '$2 == n {print $1, $2, $3}'
pacman -Sp --print-format '%r %n %v' "$name"
```

The first query shows the installed version. The second lists matches across the local repository databases. The last previews a transaction. Find the requested package in that output because dependencies can appear alongside it. Check the Repository field in `pacman -Si lab/report-viewer` if you want to inspect one particular candidate.

If a repository appears in the list but never wins, inspect its `Usage` setting and any files included from `pacman.conf`. A repository can be available for searches without participating in ordinary installs.

For a shared lab, record the chosen repository alongside each package that matters. A list containing only `report-viewer` leaves the next instructor to discover the other half of the setup on Monday morning.

[Repository order and Usage](https://man.archlinux.org/man/pacman.conf.5.en) · [Pacman query and print options](https://man.archlinux.org/man/pacman.8) · [Arch's guidance on unofficial repositories](https://wiki.archlinux.org/title/Unofficial_user_repositories)
