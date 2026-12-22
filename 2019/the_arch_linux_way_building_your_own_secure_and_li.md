---
id: hur-2019-arch-lab-rebuild
status: draft
archive_year: 2019
category: Arch Linux
labels:
- Arch Linux
- Package management
- Lab setup
description: Use pacman to separate deliberately installed packages from dependencies. Rebuild a small workstation and find the files a package list leaves behind.
---

# How small can your Arch Linux lab be and still rebuild tomorrow?

You can fit a very small Arch Linux installation on a spare SSD. The interesting part comes on Monday when a student asks for a second machine that behaves like the first one.

Start with the packages you chose. Then rebuild one complete exercise. A short package list is useful only if the exercise survives.

## Ask pacman three different questions

On the reference machine, run these read-only queries in a fresh working directory.

```bash
pacman -Qqen > chosen.txt
pacman -Qqem > foreign.txt
pacman -Q > versions.txt
```

The first list contains explicitly installed packages found in your configured sync databases. The second covers explicitly installed packages outside those databases. The third records installed package names and versions, including dependencies.

A foreign package could be something you built locally or something that disappeared from a repository. Look up its origin before including it in a rebuild. Also inspect `pacman -Qm` for foreign dependencies that the explicit list leaves out.

Suppose the machine contains 630 packages. Of those, 84 appear in the first list and six in the second. That gives you 90 deliberate selections to review. It tells you nothing about whether you can remove the remaining 540. Some are the libraries and utilities keeping those 90 alive.

## Let a clean account expose the missing pieces

Take a disposable Arch installation with the same repository configuration. Review the selected packages, rebuild from trusted sources and try a small exercise as a new user. For example, open a supplied log, filter a date range and save a report.

If the program starts but the date filter is missing, compare its configuration with the original user's home directory. A shell function or a private plugin may have supplied the feature. Write down the setting or package the helper separately. Copying an entire home directory into a classroom image risks carrying personal tokens and history along with it.

Finally compare the versions. On a rolling distribution, today's repositories can satisfy yesterday's names with newer builds. Keep the version record for diagnosis. If the class relies on exact behaviour, test and retain a reproducible image for that class and schedule its updates explicitly.

[Pacman query options](https://man.archlinux.org/man/pacman.8) · [Arch package list practices](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks)
