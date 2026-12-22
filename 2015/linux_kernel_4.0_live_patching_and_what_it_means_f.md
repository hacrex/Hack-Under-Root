---
id: hur-2015-livepatch
status: draft
archive_year: 2015
category: Linux
labels:
- Linux
- Kernel
- Maintenance
description: Tell live patch support apart from an active fix on Linux 4.0. Check the running release, patch state and whether a replacement host stays covered.
---

# Linux 4.0 live patching — what can you prove without rebooting?

The change request says “Install kernel fix without stopping the accounts server”. A colleague has attached the output of `uname -r`. It says 4.0.

Would you sign the ticket?

Linux 4.0 includes the machinery to replace selected kernel functions while the system runs. The release number tells you very little about which corrections are active on this particular machine. Even after a successful live patch, that number can stay exactly where it was.

## Follow a single call

Imagine a kernel function that calculates a length incorrectly. A suitable patch module contains a replacement function. When the patch is registered and enabled, the live patch mechanism can redirect calls to the new implementation. Programs can continue to use the same system interface.

There's a catch worth discussing before promising uninterrupted service. Suppose the old function has already stored incorrect lengths in thousands of objects. Changing the next calculation doesn't go back and repair those objects. A change that also requires all callers to agree on a new data layout poses a different problem again.

This is why the availability of a supported fix for your exact kernel build matters. The presence of the framework doesn't make every change suitable for live application.

## Three bits of evidence

On a Linux host you administer, these are read-only checks for the upstream interface. Run them on the host where the kernel is managed. A restricted guest view of the filesystem can leave important information out.

```bash
uname -r
if [ -d /sys/kernel/livepatch ]; then
  for flag in /sys/kernel/livepatch/*/enabled; do
    [ -r "$flag" ] || continue
    printf '%s ' "$flag"
    cat "$flag"
  done
else
  echo 'Live patch interface unavailable here'
fi
```

The first line identifies the running release. The directory, if exposed, lets you look for registered patches. For the Linux 4.0 interface, a readable enabled flag returning 1 means that patch is enabled. A zero deserves a separate entry in your notes.

If you see just the release number, the directory may exist without any readable patch flags. Don't turn that into a successful check. Compare the names you find with the supplier's advisory and package records. One enabled module can cover a completely different issue from the one on your ticket.

## What happens on the next power cut?

Consider two accounts servers. Both show the required patch enabled. The first boots a corrected kernel on its next restart. The second boots its old kernel and relies on a service to load the patch again.

For the second server, the service is now part of the fix. A disabled startup job or a replacement image built last month can bring the problem back. Rehearse a restart on a spare copy through the normal maintenance process. Record the booted release, the supplier's patch status and the result of an ordinary accounts transaction with test data.

I'd sign the live change when the running machine is covered and the application check passes. Keep the restart plan on the calendar until the next boot is accounted for as well.

[Linux 4.0 configuration requirements](https://github.com/torvalds/linux/blob/v4.0/kernel/livepatch/Kconfig) · [Live patch interface in Linux 4.0](https://github.com/torvalds/linux/blob/v4.0/kernel/livepatch/core.c) · [LWN on early limitations](https://lwn.net/Articles/634205/)
