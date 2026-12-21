---
id: hur-2014-sparse-vm-disk
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Virtualization
- GNU Coreutils
description: Check how much space a raw VM disk uses and how much room a copy could need before moving it.
---

# Why ls shows a 20 GiB virtual disk and du shows almost nothing

Would you move a 20 GiB virtual disk onto a drive with 8 GiB free? If all you have is the size in your file manager, leave the copy for a minute. You need two numbers and one detail about the copy program.

A raw disk image can have holes. The guest can read those regions and get zeros even though the host filesystem has allocated no data blocks for them. That makes the length of the file a poor estimate of what you can squeeze onto another disk.

## Three sizes you can see from the same desk

Suppose the guest reports 6 GiB of files on a 20 GiB disk. On the host, `ls` shows a 20 GiB image and `du` reports 11 GiB. Which number is wrong?

Quite possibly none. The guest counts the files it still knows about. The host sees one long file containing the guest's partition table, filesystem structures, live data and perhaps old data that the guest has marked free. The host has no reason to read the guest's directory and work out which blocks you threw away.

Imagine copying a 5 GiB DVD image into the guest, then deleting it. The guest can reuse those blocks immediately. Unless the storage stack passes the information down and releases the space, the host continues paying for them. That explains how a machine with very few files can gradually grow into a very large backup.

This distinction applies to a sparse raw file on a filesystem. A disk format that keeps its own allocation tables needs its own inspection tools. Reading the length of a compressed or layered image won't tell you the capacity the guest sees.

## Make a small disk with a large address space

Open an empty scratch directory on a Linux filesystem that supports sparse files. Use a new filename here. Running `truncate` against an existing image can destroy data.

```bash
truncate -s 256M lab.raw
ls -lh lab.raw
du -h lab.raw
du -h --apparent-size lab.raw
```

The first and last size reports should agree on 256 MiB. The middle one can be zero. You have given the file a last byte without writing a guest operating system into it.

Now put a single byte near the end.

```bash
printf X | dd of=lab.raw bs=1 seek=268435455 conv=notrunc
du -h lab.raw
ls -lh lab.raw
```

On a typical filesystem the allocation grows by at least one block. The length stays put. The offset starts at zero, so that rather awkward number lands exactly on the final byte.

## Copy the same bytes two ways

If your scratch filesystem has at least 300 MiB free, keep the sample and run this comparison. The second copy deliberately asks for a fully written file, so stick to the small lab image.

```bash
cp --sparse=always lab.raw holes.raw
cp --sparse=never lab.raw written.raw
du -h holes.raw written.raw
du -h --apparent-size holes.raw written.raw
cmp holes.raw written.raw && echo 'Same bytes'
```

On a filesystem without compression or deduplication, expect the first pair of numbers to be far apart. Both apparent sizes should be 256 MiB. The comparison should still succeed. Reading a hole returns zeros, and those zeros compare equal to zeros someone actually wrote.

If both copies consume very little space, find out what the destination does with zero-filled blocks. A result on your laptop can't predict what an external drive or network share will do. Repeat this small comparison on the actual target.

[How GNU cp handles sparse files](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L8370)

## Budget for the trip

A copy program that reads every byte and writes every zero can fill those holes. GNU `cp --sparse=always` asks the destination filesystem to keep long runs of zeros sparse. Try it on the small sample first and run both size checks on the destination.

For the real move, shut the guest down cleanly or use a consistent snapshot. Leave room for new writes after the first boot. If the target has 8 GiB free and the copy consumes 7 GiB, the guest can run the host out of space by writing just over 1 GiB into untouched regions. For a machine that must keep running unattended, reserve room for that growth or move it to a larger drive. I'd keep the smaller drive for a verified offline copy.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L11365)
