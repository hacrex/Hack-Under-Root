---
id: hur-2020-parrot-usb-serial
status: draft
archive_year: 2020
category: Parrot OS
labels:
- Parrot OS
- USB
- Linux
- IoT
description: Identify serial adapters by device or by port on a Parrot 4.10 bench. Choose a stable name and test it by reversing the connection order.
---

# Why two USB sensors swap names after a Parrot OS reboot

The room probe reads 4 degrees and the fridge reads 26. Both values are perfectly believable once you swap the labels. If this started after a reboot, keep your hands off the calibration settings for a minute.

On a Parrot 4.10 bench, a program opening `/dev/ttyUSB0` gets the adapter currently assigned that device name. It has no way to know which cable you put through the fridge door.

## Find a name that describes the wiring

Use two spare USB serial adapters and stop the bench logger before moving cables. Label the physical units A and B. Connect A first and inspect the links made by the device manager.

```bash
ls -l /dev/serial/by-id/
ls -l /dev/serial/by-path/
```

Connect B and compare the listings. A link under `by-id` uses information supplied by the device. A link under `by-path` describes its connection through the computer's ports and hubs. The arrow in the listing shows which device node the link currently resolves to.

Suppose A has a distinct serial number. Disconnect both, attach B first and reconnect A. If A now appears as `ttyUSB1` but its original identity link follows it, give the logger that link. A USB hub can move to the other side of the desk without changing which probe you're tracking.

## Two identical adapters complicate things

Some inexpensive adapters provide no useful unique serial number. If both claim the same identity, one link cannot reliably distinguish them. Use labelled physical ports and check whether the path links stay consistent across a restart. Moving the hub or changing its upstream port can change those paths.

Take one more step before trusting the graph. Warm just the room probe in your hand and watch which trace rises. A stable adapter name follows the adapter. Somebody can still unplug the sensor from the far end of its cable and attach another one.

Keep the port, adapter identity and probe label in the lab notes. After the next cable change, a two-minute response test beats a month of beautifully recorded temperatures from the wrong room.

[USB serial naming rules in systemd 245](https://raw.githubusercontent.com/systemd/systemd/v245/rules.d/60-serial.rules) · [How udev creates device links](https://man7.org/linux/man-pages/man7/udev.7.html)
