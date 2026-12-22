---
id: hur-2019-kali-pi-boot
status: draft
archive_year: 2019
category: Raspberry Pi
labels:
- Raspberry Pi
- Kali Linux
- ARM
description: Separate a board-specific image problem from power, display and storage trouble when moving a portable Kali lab to a Raspberry Pi 4.
---

# Kali on Raspberry Pi 4 won't boot from a known-good card

Your microSD card boots a Pi 3 every time. Move it to a Pi 4 and the monitor stays dark. Put it back and the old lab is alive again.

Keep that card intact. You've proved that it works on one board, which makes it the most useful comparison you have.

## An ARM label leaves out the first part of boot

Before your desktop appears, the board has to find boot files, start a compatible kernel and learn about hardware such as its storage controller. Two computers can run ARM instructions and still need different files for those steps. Kali supplies a Raspberry Pi 4 image for this reason.

For a bench test, use a spare card, a suitable Pi 4 power supply and a display cable you have checked. Get the board-specific image from Kali and verify the download using its published verification procedure. Write it as a disk image with your usual imaging tool. Copying the archive into a folder on a formatted card leaves the board looking for boot files that were never installed.

## A black screen is a particularly unhelpful error message

Disconnect optional USB equipment and start with a single display in the connector nearest the power input. If the desktop appears, open a terminal and check the running system.

```bash
cat /proc/device-tree/model
echo
uname -m
findmnt /
```

The first line identifies the board when the device tree exposes it. The next command describes the running kernel architecture. The last shows what actually backs the root filesystem. Record all three before restoring your project.

If the screen stays black, check your own lab router for a fresh lease from the wired board. A fresh lease suggests the machine got far enough to configure networking. Try another display or cable before writing a third card. An old lease from yesterday proves very little.

With no sign of boot, try a known working Pi 4 operating system on another spare card using the same bare setup. If both fail, investigate the supply, media and board. If only Kali fails, revisit the image and write verification. Move your notes and scripts over once the new installation survives a cold start.

[Kali's Raspberry Pi 4 release](https://www.kali.org/blog/raspberry-pi-4-and-kali/) · [Raspberry Pi 4 hardware announcement](https://www.raspberrypi.com/news/raspberry-pi-4-on-sale-now-from-35/)
