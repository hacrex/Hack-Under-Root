---
id: hur-2019-nethunter-spare-phone
status: draft
archive_year: 2019
category: Android
labels:
- Android
- Kali NetHunter
- Device support
description: Check the exact handset, Android build and recovery options before assigning a phone to a mobile Linux class. Plan a safe fallback for mismatched hardware.
---

# Will a spare Android phone work for a NetHunter workshop?

Two students put identical-looking phones on the desk. One has the model number listed for the workshop image. The other has an extra letter at the end. Can both students follow the same setup sheet?

Keep the second phone on its existing software until you can match the variant. The name on the retail box is a poor guide to what the kernel can drive.

## Start with the exercise

Suppose the class involves reading a supplied log file, sorting entries by time and comparing the output with a desktop Linux machine. The educational requirement is a terminal and access to a sample file. A working Linux workstation can cover the lesson while you check the phone.

Now suppose the class records temperature readings from a USB serial sensor. The phone must act as a USB host, supply enough power for the accessory and provide support for that adapter. A shell opening successfully tells you very little about any of those things.

Kali's 2019.2 announcement lists additions to NetHunter device support. Check the listed devices against the available software builds. Treat them as compatibility information for those combinations. A working image for one Android release doesn't establish that a carrier variant on a different build is interchangeable.

## Run a ten-minute acceptance check

Use an authorised spare handset with no personal accounts or work profile. Record the exact model and build from Settings. Confirm you have the correct manufacturer recovery instructions and a tested backup before considering changes. Android bootloader unlocking can erase user data. A student's everyday phone makes a particularly expensive experiment.

For a prepared lab phone, open an invented log, save the sorted result and reboot. Can the next student find it? For the sensor exercise, check that the adapter appears, take a known reading, reconnect it and repeat. If the phone only charges the accessory, check host support and the cable before changing software.

Keep a small compatibility sheet with one line per **tested exercise**. A phone can earn a yes for log analysis and a no for the sensor bench. That tells the instructor what to put on each desk and saves the class from spending the first hour chasing a model number.

[Kali 2019.2 device additions](https://www.kali.org/blog/kali-linux-2019-2-release/) · [Android USB host requirements](https://developer.android.com/develop/connectivity/usb/host) · [Android device state changes](https://source.android.com/docs/core/architecture/bootloader/locking_unlocking)
