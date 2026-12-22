---
id: hur-2016-arch-pacnew
status: draft
archive_year: 2016
category: Arch Linux
labels:
- Arch Linux
- pacman
- Configuration management
description: Use a three-way comparison to separate a local privacy setting from a package update. Rehearse a conflict with small disposable files.
---

# Arch Linux left a .pacnew file. Which settings should survive?

The package upgrade finished. Your old configuration is still in place and a second file has appeared beside it with .pacnew on the end.

You can make the warning disappear in seconds by picking one file and throwing the other away. You can also lose a setting you spent an afternoon getting right.

For an Arch lab machine, keep three pieces of information together. What did the package originally supply? What did you change? What has the maintainer changed since then? The third file makes the first two much easier to understand.

## Why pacman left you a choice

For configuration files a package marks for backup, pacman can compare the previous packaged contents, the local file and the incoming version. When you and the maintainer have both made different changes, it can leave the incoming copy as .pacnew and keep the local one in place.

The old packaged version is the common starting point. If you keep clean copies of the supplied configuration with your build notes, you can use one now. Otherwise, look for the exact previous package in your trusted local archive. Don't treat a nearby release as an exact match.

## Try an upgrade on three scraps of paper

In a new empty directory with GNU diffutils installed, make these files. They describe an imaginary classroom application. Nothing reads them automatically.

```bash
printf 'reports=public\nformat=text\ncopies=1\n' > old
printf 'reports=private\nformat=text\ncopies=1\n' > local
printf 'reports=public\nformat=text\ncopies=2\n' > incoming
diff3 -m local old incoming > proposed
cat proposed
```

Read the arguments from left to right. Your file comes first, the common starting point goes in the middle and the incoming file comes last. The m option writes a proposed merge to standard output. We've saved it under a fourth name.

Expect private reports, text format and two copies. A plain comparison of local against incoming would show two different lines. With the old file you can see who changed each one.

Would you actually accept that result? If the second copy goes to a shared printer, an automatic merge has just undone part of your privacy policy without touching the word private.

## Now make both sides disagree

In the same scratch folder, change the incoming report setting as well.

```bash
printf 'reports=group\nformat=text\ncopies=2\n' > newer
diff3 -m local old newer > review
printf 'Merge status %s\n' "$?"
cat review
```

Run this in an interactive shell that allows a non-zero result. Expect status 1 and conflict markers around the competing choices. Keep the output away from the real application. A parser might reject the markers or silently use a default.

For an actual update, read the maintainer's notes to learn whether the old value is still supported. Prepare a clean candidate, check its syntax using the application's documented method and try it on a disposable machine. Sign in as an ordinary student and check where both copies land.

Save the new, untouched packaged version for next time. Six months from now, that's the file you'll wish you had called old.

[Pacman backup file handling](https://man.archlinux.org/man/pacman.8) · [GNU three-way merging](https://man7.org/linux/man-pages/man1/diff3.1.html)
