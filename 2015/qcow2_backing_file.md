---
id: hur-2015-qcow2-backing-file
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Virtualization
- QEMU
description: Trace a qcow2 backing chain, create an independent disk and compare the guest-visible contents before moving a virtual machine.
---

# Why copying a qcow2 snapshot can leave your VM behind

A 40 GB virtual machine lands on the backup server in seconds. The transferred file is barely 200 MB. Nice compression? Possibly. Before you unplug the original host, ask QEMU where the rest of the disk lives.

A qcow2 overlay stores changes. A read from an unchanged area can travel down to the backing file. Copy the top file on its own and you may have saved every edit to the operating system while leaving the operating system behind.

## Build a dependency you can see

Use QEMU's qemu-img in a fresh scratch directory. This exercise creates small empty disks with no running guest. For real disks, shut down the guest cleanly and make sure no other process is modifying any layer.

```bash
qemu-img create -f qcow2 base.qcow2 32M
qemu-img create -f qcow2 \
  -o backing_file=base.qcow2,backing_fmt=qcow2 work.qcow2
qemu-img info --backing-chain work.qcow2
```

Look for two image entries. The top file refers to base.qcow2 by a relative name. Move it to another directory by itself and that name points somewhere else. An unrelated file with the right name is an especially nasty surprise.

## Carry the disk without its family tree

```bash
mkdir transfer
qemu-img convert -f qcow2 -O qcow2 work.qcow2 transfer/shop.qcow2
qemu-img info --backing-chain transfer/shop.qcow2
qemu-img compare work.qcow2 transfer/shop.qcow2
```

The converted image should have one entry in its chain and compare equal to the original guest-visible disk. The files can have different sizes on the host. QEMU is comparing what the guest can read.

There's a limit to this rehearsal. Empty disks make a cheap way to check the commands, but they have no payroll records or boot loader to lose. For a real migration, record a known file from the guest, verify the converted disk, and boot an isolated copy with the correct virtual hardware. Check that file inside the guest.

Keep the originals until that test passes. Conversion gives you the selected disk state. You'll still need the VM definition, any other attached disks and a separate plan if you want to keep older snapshot states.

[QEMU 2.4 image utilities](https://github.com/qemu/qemu/blob/v2.4.0/qemu-img.texi#L264)
