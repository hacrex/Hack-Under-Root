---
id: hur-2020-openwrt-upgrade-manifest
status: draft
archive_year: 2020
category: OpenWrt
labels:
- OpenWrt
- Backups
- Firmware
description: Compare a sysupgrade file list with installed packages. Rehearse a spare-router restore that checks whether an optional service actually starts.
---

# What an OpenWrt 19.07 backup leaves off the router

The router comes back after an upgrade. The Wi-Fi name is familiar, the password works and the office can browse. An hour later somebody asks why the printer attached to the router has disappeared.

An OpenWrt configuration backup can preserve the instructions for a service even when the next firmware image contains no program to follow them.

## Make two lists while everything works

On a router you administer, check what OpenWrt 19.07 intends to include in the configuration backup and what software is currently installed.

```bash
sysupgrade -l
opkg list-installed
```

The first command lists paths. It doesn't create a backup or install firmware. The second lists packages and versions, including components already built into the image. Save both outputs securely off the router and make a separate configuration backup using the administration interface. Treat that archive as sensitive because it may hold credentials.

Suppose `/etc/config/p910nd` appears in the first list and the print server package appears in the second. Check the proposed image's package list. Restoring the settings to a system without the daemon gives you a perfectly readable file and no print service.

## Rebuild one optional feature on a spare

Use a compatible spare of the correct hardware revision on an isolated network. Confirm the supported upgrade path and recovery instructions before changing anything. Restoring a production configuration can duplicate addresses and wireless names. Keep that rehearsal separate from the office.

Compare the installed packages on the spare with your saved inventory. Identify the optional features you need and obtain compatible builds from the appropriate release feed. Carrying old kernel modules across releases can create compatibility problems. Avoid blindly reinstalling every package from the original list.

Now check whether the printer appears as a device, whether the print service starts and whether a test page reaches the physical printer. If the service runs but the device is absent, look at USB support and cabling. If the printer works locally but a permitted client cannot use it, check the listening interface and firewall policy.

A backup passes this test when a sheet of paper comes out. Seeing the old wireless name was only the first clue.

[OpenWrt 19.07 release announcement](https://lists.openwrt.org/pipermail/openwrt-devel/2020-January/026877.html) · [OpenWrt 19.07 sysupgrade file selection](https://raw.githubusercontent.com/openwrt/openwrt/v19.07.0/package/base-files/files/sbin/sysupgrade)
