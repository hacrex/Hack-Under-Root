---
id: hur-2016-kernel-usercopy
status: draft
archive_year: 2016
category: Linux
labels:
- Linux
- Kernel
- Configuration management
description: Read a Linux kernel configuration and distinguish an enabled memory check, an explicit omission and missing evidence on the machine you're reviewing.
---

# Linux 4.8 is running. Did the builder enable hardened usercopy?

Two computers boot Linux 4.8. The first administrator says the new memory checks are enabled. The second says the distribution left them out. Both send you a photograph of the same version number.

Ask each of them for the configuration used to build the running kernel. The feature you're looking for is called `CONFIG_HARDENED_USERCOPY`. Linux 4.8 makes it available to suitable builds. The name of the release alone can't tell you which choice a builder made.

## Where the check belongs

Imagine a program asking the operating system to read a small amount of data. The program has its own address space. The kernel maintains its own objects and needs controlled ways of moving data between the two.

Linux has helper functions for these copies. Hardened usercopy adds checks on the kernel memory region involved in a copy. One example in the configuration description concerns the size of the allocated object. Knowing that a request describes a certain number of bytes is only part of the job. The region involved must also be suitable for that copy.

That's a fairly specific promise. The option says nothing about whether the person using a payroll program should have access to a particular employee's record. That decision still belongs to the application and its access controls.

## Read the build record

On a Linux machine you administer, try this read-only check. It assumes the distribution keeps a plain configuration file in /boot named for the running release. Some distributions put it elsewhere.

```bash
release=$(uname -r)
config="/boot/config-$release"
printf 'Running %s\n' "$release"
if [ -r "$config" ]; then
    grep -E '^(CONFIG_HARDENED_USERCOPY=|# CONFIG_HARDENED_USERCOPY )' "$config"
else
    echo 'Matching build configuration unavailable here'
fi
```

Read the result as one of three cases.

| Evidence | What to record |
|---|---|
| CONFIG_HARDENED_USERCOPY=y | Enabled in the build described by this file |
| # CONFIG_HARDENED_USERCOPY is not set | Explicitly disabled in this configuration |
| No matching line or no readable file | Check the build source and configuration location |

The last row is important. The 4.8 configuration entry depends on support from the architecture and the allocator. An option can be absent from a particular build's choices. A missing file can also mean you're looking at a restricted view of the machine. Ask whoever supplies the kernel for its matching build record.

## The newest file is a poor shortcut

Suppose a package update has placed a second kernel in /boot. Its configuration enables the check. The old kernel is still running because the restart is booked for Sunday.

If you inspect the newest file, you can write a perfectly accurate report about the wrong kernel. Keep the full running release beside the result and, for a locally rebuilt kernel, retain the build identity too. Two custom builds can share a release string.

On Monday, repeat the query. If the old release still appears, check the boot selection with the administrator before asking the packaging team to rebuild anything.

[Linux 4.8 security configuration](https://github.com/torvalds/linux/blob/v4.8/security/Kconfig) · [Linux 4.8 release overview](https://kernelnewbies.org/Linux_4.8)
