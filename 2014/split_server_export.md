---
id: hur-2014-split-server-export
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- File transfer
- GNU Coreutils
description: Cut an export into numbered parts, test the join and catch a missing final chunk even when cat reports success.
---

# How to split a server export without losing the last piece

A missing middle file leaves a gap in a numbered list. A missing **last** file leaves a perfectly tidy list. That is the unpleasant part of reassembling a large export after a transfer breaks.

Give the receiving machine two facts before the transfer starts. It needs the expected part names and a checksum for the complete export. You can rehearse both with a file small enough to read on screen.

## Eleven bytes, three parts

Run this in a fresh directory with GNU Coreutils.

```bash
printf 'abcdefghijk' > export.dat
sha256sum export.dat > original.sha
split -b 4 -d -a 3 export.dat part-
wc -c part-*
sha256sum part-* > parts.sha
```

You should see four bytes in `part-000`, four in `part-001` and three in `part-002`. Fixed-width suffixes keep the pieces in order when the shell expands the pattern. Three digits give you room for a thousand pieces starting at zero.

## Simulate a short transfer

```bash
mkdir inbox
cp part-000 part-001 *.sha inbox/
(cd inbox && cat part-* > export.dat)
(cd inbox && sha256sum -c parts.sha)
```

The join succeeds because every file the shell handed to `cat` was readable. The list catches the missing third piece. Send only that piece, then join again.

```bash
cp part-002 inbox/
cd inbox
sha256sum -c parts.sha &&
  cat part-??? > export.dat &&
  sha256sum -c original.sha
```

The last line should report OK for the complete file. Use an empty destination each time. A stale part from an older export can sneak into the wildcard even when all the expected pieces pass their checks.

For a large binary export, choose a practical byte limit such as `-b 100M`. Allow space for the parts and the reconstructed file. If the receiver has barely enough room for one copy, arrange more space before starting the transfer.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3285)
