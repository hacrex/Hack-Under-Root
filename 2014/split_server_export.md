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

## Choose a boundary the receiver understands

A byte split works well for a database dump that you'll reassemble before importing. A boundary can fall inside a customer's name, a quoted field or a line of SQL. Looking at the last line of one piece on its own can make a good transfer look corrupt.

For a job where different people must process different pieces independently, decide what counts as a complete record first. Splitting by line can work for a list of hostnames. A database dump can contain one statement spanning several lines, and an archive can require information from its very first block. Keep those pieces together until you've reconstructed the file.

The same distinction matters for retries. Finish writing the export before making the part list. If the export changes while the second piece is in transit, tomorrow's part two may belong to a completely different set of bytes.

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

### Read the two lists before sending anything

Each entry in parts.sha describes one little file. A failure there tells you which piece to send again. The entry in original.sha describes the exact sequence of bytes you want at the end. It catches a second class of mistakes, including joining the right pieces in the wrong order.

You can see the difference with a pencil. The three pieces in this example contain `abcd`, `efgh` and `ijk`. Joining the last two in reverse order produces `abcdijkefgh`. All three pieces are intact. The total still comes to eleven. Anyone checking the byte count alone will sign off a bad copy.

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

## How many filenames will you need?

Take a 12 GiB export and a limit of 100 MiB per piece. That's 12,288 MiB altogether. You get 122 full pieces and one last piece of 88 MiB. Starting at zero, the final filename should end in 122. With only two decimal digits you'd run out of names before finishing the job.

Write down the expected count, final suffix and final size alongside the transfer. Somebody troubleshooting a connection at the other end can spot an incomplete delivery before spending time reading 12 GiB from disk.

For a large binary export, choose a practical byte limit such as `-b 100M`. Allow space for the parts and the reconstructed file. If the receiver has barely enough room for one copy, arrange more space before starting the transfer.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3285)
