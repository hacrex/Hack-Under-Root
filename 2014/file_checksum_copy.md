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

Copy the correct file and repeat the check.

```bash
cp source/orders backup/orders
(cd backup && sha256sum -c check.list)
```

For a real backup, make the manifest from a stable source and keep a trusted copy separately. A successful check covers the files you listed. It says nothing about a missing table you forgot to export. Open the restored data and check a record you know should be there.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L4110)
