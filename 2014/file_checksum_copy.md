---
id: hur-2014-file-checksum-copy
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Backups
- GNU Coreutils
description: Build a SHA-256 manifest and catch a verification mistake that can report success while checking the original twice.
---

# Did the backup arrive intact? Check it from the other disk

Here's a neat way to get an impressive green OK out of a broken backup. Put the original file's absolute path in the checksum list, copy that list to the backup drive and run the check there. The checker obediently follows the path straight back to the original.

The filename beside the digest deserves as much attention as the digest itself.

## What the checker actually opens

A checksum list is a set of instructions. Each line records a fingerprint of the bytes read when the list was made, along with a filename. To verify it later, the program opens that name, reads the bytes it finds there and compares the new fingerprint with the recorded one.

The directory containing the list has no special powers. If a line names `/srv/orders`, the lookup starts at the root of the filesystem. If it names `orders`, the lookup starts in the checker's working directory. Moving the list to a USB drive changes neither rule.

That gives you a useful desk check before you read a single gigabyte. Pick one line from the manifest. If you typed the filename at the end of that line into a command in your current directory, which copy would it open?

## Make the mistake visible

In a new Linux scratch directory, put two different files under the same name. These directories stand in for the source and the mounted backup drive.

```bash
mkdir source backup
printf 'orders=127\n' > source/orders
printf 'orders=126\n' > backup/orders
sha256sum "$PWD/source/orders" > backup/wrong.list
(cd backup && sha256sum -c wrong.list)
```

Read the full line of output. It says OK beside the path ending in `source/orders`. You could unplug the backup data drive entirely if the list lived elsewhere and still pass this check.

## Move the point of reference

```bash
(cd source && sha256sum orders) > backup/check.list
cat backup/check.list
(cd backup && sha256sum -c check.list)
```

This check should fail. That's the useful result. The list contains the bare name `orders`, and the subshell starts the checker in the destination directory. Both versions occupy the same number of bytes, which also shows why a size comparison would have let this one through.

There are three results worth distinguishing when you automate the check.

| Result | What to investigate |
|---|---|
| The file opens and the digest differs | Compare the export times and the copy log. A source that changed halfway through a transfer can produce this result. |
| The checker cannot read the file | Check the mount, the working directory and the account doing the restore before blaming the disk. |
| Every listed entry passes | Confirm that the list itself covers the complete job and refers to the intended destination. |

For a scheduled job, use the exit status. Searching the output for the word OK can pass a run with one successful file and ninety-nine failures. Keep the error messages with the job record.

Copy the correct file and repeat the check.

```bash
cp source/orders backup/orders
(cd backup && sha256sum -c check.list)
```

## Check the copy with the source out of reach

For a stronger rehearsal, restore the backup into a scratch directory on a separate machine that has no source share mounted. Start the checker from the restored directory. An accidental reference to the production export now has a chance to fail loudly.

In the orders example I'd also ask for the last order number and the export cutoff time. A perfect copy of yesterday's export passes a checksum made yesterday. It still misses today's orders.

For a real backup, make the manifest from a stable source and keep a trusted copy separately. A successful check covers the files you listed. It says nothing about a missing table you forgot to export. Open the restored data and check a record you know should be there.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L4110)
