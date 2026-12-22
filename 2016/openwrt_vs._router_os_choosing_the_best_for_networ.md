---
id: hur-2016-router-recovery
status: draft
archive_year: 2016
category: OpenWrt
labels:
- OpenWrt
- RouterOS
- Disaster recovery
description: Test how much of a branch router you can rebuild from a backup. Follow the guest network, a printer and the settings most likely to go missing.
---

# OpenWrt or RouterOS? Give both the spare router test

The courier has brought a replacement router to your branch. You have a file called office-backup, the broadband account number and a person on the phone who can tell you which lights are blinking.

Which would you rather have at the branch, OpenWrt or MikroTik RouterOS?

I'd ask one more question before choosing. Did anybody try that file on the spare? A backup that's excellent for undoing a change on the original box can be a poor set of instructions for its replacement.

## What did you actually save?

OpenWrt's sysupgrade utility can produce a compressed archive of selected configuration files. On a test installation you can inspect the list of files chosen for backup. Look especially for local additions. A little script that brings up the branch connection is easily forgotten if it lives outside the usual configuration directories.

Keep a record of the firmware build and additional packages as well. Restoring a program's settings doesn't install the program. You can end up with a beautifully preserved configuration for a service that never starts.

RouterOS offers a binary system backup and a readable configuration export. The backup is intended for restoring the device configuration. MikroTik recommends matching the software version and warns that a backup carries device-specific information such as MAC addresses. An export lets you review individual settings when planning a move. It can omit defaults and material that requires separate handling.

I would keep both forms where available, with access restricted. A readable export can reveal quite a lot about the office even if passwords have been left out.

## Give the spare an office of its own

Use an isolated bench, a supported spare and two test clients. Keep it disconnected from the production network. You don't want a restored router handing out addresses alongside the real one. Label the ports on paper by purpose before matching them to names in the saved settings.

Suppose the branch has a staff network, a guest network and a printer. Make the printer a harmless test service for the rehearsal.

| Test client | Expected result |
|---|---|
| Staff laptop | Receives a staff address and reaches the printer |
| Guest laptop | Receives a guest address and can use the test uplink |
| Guest laptop | Cannot use the printer or the management page |

Try the staff print job first. If both clients fail, the printer may simply be off. A guest's failed print job tells you very little about isolation until you have a successful comparison.

Now swap the spare for a model with a different port layout. A saved rule that refers to the old fourth port might now refer to a different socket or none at all. Trace each cable to the intended network before repeating the tests.

## Record the recovery time honestly

Start the stopwatch when the replacement arrives. Stop when the branch can do its normal work and the guest restrictions have passed. Include the hunt for the missing package, the call for account details and the time spent finding a compatible build.

If every branch has an identical spare, a rehearsed device backup can win on speed. If hardware changes frequently, the clearer rebuild notes may be worth much more. I'd send the courier home only after somebody at the branch has printed a test page.

[OpenWrt sysupgrade backup selection](https://github.com/openwrt-mirror/openwrt/blob/master/package/base-files/files/sbin/sysupgrade) · [RouterOS backups](https://help.mikrotik.com/docs/spaces/ROS/pages/40992852/Backup) · [RouterOS configuration exports](https://help.mikrotik.com/docs/spaces/ROS/pages/328155/Configuration%2BManagement)
