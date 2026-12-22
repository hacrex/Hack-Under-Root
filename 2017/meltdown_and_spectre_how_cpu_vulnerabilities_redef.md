---
id: hur-2017-intel-microcode
status: draft
archive_year: 2017
category: Processors
labels:
- Processors
- Debian
- Hardware maintenance
description: Use the June and July Debian advisories to read an Intel microcode record. Separate a package update from the processor revision active after boot.
---

# The Intel Hyper-Threading warning reached the lab. Which PCs need attention?

A college buys thirty computers under one purchase order. The invoice describes them all as Core i5 desktops. Does that give the lab administrator enough information to deal with June's Hyper-Threading warning?

Have a look inside the operating systems before you answer. The supplier may have filled the order from more than one generation of machines. Even two computers with the same processor can start the day with different microcode.

## Keep the two Debian messages together

On 25 June, Debian developers warned about a processor defect affecting certain Intel Skylake and Kaby Lake systems. Under particular conditions a computer using Hyper-Threading could behave incorrectly. This is a reliability issue worth taking seriously on machines used to compile software or process results.

In July the maintainers followed up with more specific information. They reported that the Debian intel-microcode updates based on 3.20170707.1 included corrections for all processors then known to be affected. The correction lets affected processors use Hyper-Threading. A workaround and the eventual fix have different consequences for a busy lab.

Read both messages. Printing only the first one and leaving it on the notice board could leave the department following yesterday's advice long after an applicable vendor correction became available.

## Collect the identity and the running revision

On a physical Linux workstation you manage, these queries display the processor description and selected fields for the first logical processor.

```bash
lscpu
awk -F: '/^(vendor_id|cpu family|model[[:space:]]|stepping|microcode)/ {print}
         /^$/ {exit}' /proc/cpuinfo
```

Look for the vendor, family, model, stepping and microcode. Stepping identifies a hardware revision. Microcode is the low-level update the processor is currently using. On a machine with several processors, check the full listing and the manufacturer's inventory. The short command is just a first look.

A virtual machine can show a processor identity chosen by the host. If you're using rented machines, ask the provider how it handles the underlying hardware. A guest package record can't establish what the physical processor loaded.

## Three numbers you should keep apart

Consider a maintenance sheet with columns for the PC's asset number, the Debian package version and the running microcode revision. A colleague pastes `3.20170707.1` into both of the last two columns. That's a copying error. The package can carry updates for many processor models. The processor uses the one applicable to its identity.

Match the processor signature to the vendor's guidance before comparing revisions. A larger revision number on a different chip doesn't settle anything about yours.

After the approved firmware or operating system maintenance and the required restart, take the same readings again. If a revision hasn't changed, check whether firmware was already supplying the appropriate correction, whether the package applies to the processor and whether the update was loaded during boot.

I'd give the lab manager a list of verified machines, machines awaiting maintenance and machines whose identity still needs checking. The original invoice can go back to accounts.

[Debian's 25 June warning](https://lists.debian.org/debian-devel/2017/06/msg00308.html) · [July update and processor-specific guidance](https://lists.debian.org/debian-devel/2017/07/msg00365.html) · [lscpu reference](https://man7.org/linux/man-pages/man1/lscpu.1.html)
