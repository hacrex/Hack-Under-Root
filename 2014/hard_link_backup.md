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

## What a directory actually remembers

Think of the directory as a list of names paired with numbers. On a Linux filesystem the number identifies an inode, the record that holds the file's ownership, permissions and the information needed to find its data. Creating a hard link adds another name to the list. Neither entry has seniority.

That last point is easy to miss if you're used to desktop shortcuts. Remove the name you created first and the second still works. Change the permissions through the second name and the change applies when you open the first one too.

A backup program can use this arrangement to make each day's directory look complete. You can browse Tuesday without knowing which files changed since Monday. To make that safe, the program has to leave shared files alone when it builds Wednesday's tree.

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

If the columns in `ls` look unfamiliar, here's how to read an illustrative pair of rows. The owner and timestamp columns are omitted.

```text
4182  -rw-r--r--  2  ...  mon/app.conf
4182  -rw-r--r--  2  ...  tue/app.conf
```

The left column answers “which file?” and the 2 answers “how many names point to it?” Your numbers will differ. If those directories sit on different mounts, include the device number in your comparison. Two independent filesystems can each have an inode numbered 4182.

```bash
stat -c 'device=%d inode=%i links=%h %n' mon/app.conf tue/app.conf
```

Run that command again after the next step. The device should stay the same while the inode numbers diverge and each link count drops to one.

[GNU stat output fields](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L11690)

## Give Tuesday a file of its own

```bash
printf 'port=7000\n' > tue/new.conf
mv tue/new.conf tue/app.conf
ls -li mon/app.conf tue/app.conf
cat mon/app.conf tue/app.conf
```

This time you should read 9000 followed by 7000. The rename replaced Tuesday's directory entry with one pointing at the new file. Monday keeps the earlier inode, including the damage from the first experiment. Nothing brings back 8000.

## Test the restore before trusting a month's history

Choose a harmless file with a value you can recognise. Save the first backup, change the working file through the same program you use every day, and take the second backup. Restore both dates into separate empty directories. If both restores show today's value, stop the rotation before it expires the last independent copy.

Check the file's mode and owner too. In the lab the new file took its permissions from the shell's creation settings. Replacing a configuration file can preserve the text you intended and still leave the service unable to read it.

Keep completed trees out of the working directory. A directory labelled Monday is a remarkably weak guarantee.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L9751)
