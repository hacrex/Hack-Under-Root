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

## Budget for the trip

A copy program that reads every byte and writes every zero can fill those holes. GNU `cp --sparse=always` asks the destination filesystem to keep long runs of zeros sparse. Try it on the small sample first and run both size checks on the destination.

For the real move, shut the guest down cleanly or use a consistent snapshot. Leave room for new writes after the first boot. A successful copy onto that 8 GiB drive only proves the image fits **today**.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L11365)
