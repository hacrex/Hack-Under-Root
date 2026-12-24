---
id: hur-2022-parrot-upgrade-holds
status: draft
archive_year: 2022
category: Linux
labels:
- Linux
- Parrot OS
- APT
description: Compare APT's recorded holds with its proposed dependency changes before maintaining a Parrot 5.0 workstation.
---

# Parrot 5.0 left packages back. Which ones did you actually put on hold?

“Kept back” sounds like a setting somebody forgot to clear. On a shared Parrot 5.0 workstation it can also mean the update needs a new dependency and the upgrade command is unwilling to install one.

Find the difference before unholding anything. A technician may have deliberately pinned a working driver to keep tomorrow's class running.

## Read two proposed transactions

Use a test installation with current package indexes and the same configured repositories as the workstation. These APT commands inspect state and simulate changes. They don't perform the release upgrade.

```bash
apt-mark showhold
apt-cache policy
apt-get -s upgrade
apt-get -s dist-upgrade
```

Imagine `lab-viewer` is absent from the hold list and stays at version 1 in the first simulation. In the second, APT proposes to install `libview2` alongside version 2 of the viewer. These are example names. The plain `apt-get upgrade` transaction avoids adding or removing packages. The second simulation lets the solver consider both.

Read the removal lines before the new versions. A transaction that removes your desktop metapackage deserves investigation even if the application you care about gets updated.

## What if neither simulation moves it?

Run `apt-cache policy` followed by the actual package name. If the candidate equals the installed version, inspect repository origin, package preferences and index refresh errors. An old package list can make a machine look completely up to date. A simulation under a regular account can also miss configuration files that account can't read.

Record the proposed additions and removals, confirm the intent of any real hold with its owner and take a recoverable backup. Use Parrot's supported maintenance procedure for the actual change. Before handing the workstation back, open a sample project under the normal user account. A package database can be perfectly consistent while the application can no longer load yesterday's plugin.

[Parrot 5.0 release](https://parrotsec.org/blog/2022-03-24-parrot-5.0-press-release/) · [Debian Bullseye apt-get](https://manpages.debian.org/bullseye/apt/apt-get.8.en.html)
