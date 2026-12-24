---
id: hur-2024-linux-security-modules
status: draft
archive_year: 2024
category: Linux
labels:
- Linux
- Security
- Kernel
description: Check the active Linux security modules, the process label and the policy decision behind a file permission error.
---

# Why lsmod can't tell you whether AppArmor is protecting a process

A service can't read a configuration file. A colleague searches `lsmod` for AppArmor, sees nothing and rules it out. The word “module” has sent the investigation to the wrong list.

Linux Security Modules provide hooks where the kernel can ask for security decisions. These implementations can be built into the kernel and selected during startup. A list of dynamically loaded modules doesn't tell you which security hooks are active.

## Check three separate facts

On an authorised Linux 6.8 lab host, try these read-only checks. The second command deliberately examines the current shell.

```bash
cat /sys/kernel/security/lsm
cat /proc/$$/attr/current
id
```

The first file lists active security modules when the interface is available. If the file is missing in a container, check the host's security filesystem and what the container can see. Absence from that restricted view can't establish the host's configuration.

The second reading describes the shell's current security context where supported. The failing service may run under a different account and profile. Identify the actual service process and use the host's policy inspection tools to check its confinement and enforcement mode.

## Match a decision to one failed read

Suppose the application reports permission denied at 11:42 on `/srv/reports/settings.ini`. Check the service account's file permissions and traversal rights on each parent directory. Then correlate the time, operation, process and path with the host audit records.

A matching enforced denial gives the policy owner something specific to review. A complaint recorded in a non-enforcing mode could accompany a failure caused by ordinary directory permissions. Also check whether the service has a private filesystem view.

Reproduce the read through the service after correcting the narrow cause. A successful read from an administrator's shell exercises a different identity and can leave the original application just as broken.

[Linux 6.8 security module usage](https://raw.githubusercontent.com/torvalds/linux/v6.8/Documentation/admin-guide/LSM/index.rst)
