---
id: hur-2014-hard-link-backup
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Backups
- GNU Coreutils
description: Use inode numbers and a two-directory experiment to see why some edits change both snapshots while a rename leaves yesterday intact.
---

# A hard link can quietly change yesterday’s backup

Yesterday's copy of a configuration file contains a change you made five minutes ago. Before blaming the clock, compare the files with `ls -li`. If both names live on the same filesystem and have the same inode number, you're editing one file through two directory entries.

Hard links make a daily backup tree wonderfully cheap. A thousand unchanged files can appear in seven directories while the disk holds a single copy of each. The catch is what happens when somebody opens one of those files for writing.

## Two days in an empty directory

Try this in a fresh scratch directory with GNU tools. No administrator privileges needed.

```bash
mkdir mon tue
printf 'port=8000\n' > mon/app.conf
ln mon/app.conf tue/app.conf
ls -li mon/app.conf tue/app.conf
printf 'port=9000\n' > tue/app.conf
cat mon/app.conf
```

Monday now says `port=9000`. The shell opened Tuesday's name, truncated the file behind it and wrote the new line. Monday still points at that very same inode. The link count of two in the listing was your warning.

## Give Tuesday a file of its own

```bash
printf 'port=7000\n' > tue/new.conf
mv tue/new.conf tue/app.conf
ls -li mon/app.conf tue/app.conf
cat mon/app.conf tue/app.conf
```

This time you should read 9000 followed by 7000. The rename replaced Tuesday's directory entry with one pointing at the new file. Monday keeps the earlier inode, including the damage from the first experiment. Nothing brings back 8000.

That difference explains why an editor might appear safe in one test while a shell redirect spoils the next snapshot. Check how your backup program replaces changed files. Keep completed trees out of the working directory and test a restore against a known older value. A directory labelled Monday is a remarkably weak guarantee.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L9751)
