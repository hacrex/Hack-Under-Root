---
id: hur-2025-linux-secure-boot-trust-chain
status: draft
category: Linux & OS
archive_year: 2025
labels:
- Linux
- Secure Boot
- Maintenance
description: Check the boot chain and a third-party module separately, then prove a spare machine can reach its storage after a kernel update.
---

# Secure Boot is enabled. Will the storage driver load after the kernel update?

The server reaches a login prompt after a kernel update. The application volume is missing. Its storage adapter needs a third-party driver, and the driver that worked yesterday was built for yesterday's kernel.

A successful boot answers only part of the maintenance question. Firmware, boot components and the running kernel make different trust decisions. A kernel that starts successfully can still reject a module, or have no compatible module to load at all.

## Check the kernel you intend to boot

For a representative UEFI lab machine with mokutil and kmod installed, take an inventory before the maintenance window. The driver name and release below are placeholders.

```bash
mokutil --sb-state
uname -r
modinfo -k TARGET_RELEASE -F filename DRIVER
modinfo -k TARGET_RELEASE -F signer DRIVER
modinfo -k TARGET_RELEASE -F vermagic DRIVER
```

The running release and target release may differ until reboot. A missing module for the target is a packaging or build question. A familiar signer string tells you what the module reports. It doesn't establish that the next kernel trusts the signing certificate or that the driver will initialise the hardware.

Check the distribution's supported signing and enrolment procedure. For a driver needed before the root filesystem mounts, verify the new initial RAM filesystem contains the required components too.

## Test past the login screen

Boot the spare through its normal trusted path. Check the active kernel version, kernel messages, device recognition and the expected mount. Read a known test file from that volume. A successful read from a directory on the underlying root filesystem can look remarkably similar, so confirm its mount source first.

If the device is absent, look for a signature rejection, an incompatible module or a firmware error. Each calls for a different repair. Preserve the previous working kernel and verify access to the recovery console before touching the fleet.

Keep the boot policy enabled during the rehearsal. Otherwise the test answers a question about a machine you don't intend to run.

[Linux kernel module signing](https://docs.kernel.org/admin-guide/module-signing.html) · [Secure Boot checks](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_monitoring_and_updating_the_kernel/signing-a-kernel-and-modules-for-secure-boot)
