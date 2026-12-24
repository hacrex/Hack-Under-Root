---
id: hur-2021-routerboard-versions
status: draft
archive_year: 2021
category: Networking
labels:
- Networking
- MikroTik
- RouterOS
- Firmware
description: Read the version fields on a MikroTik RouterBOARD. Find out what changed after the first reboot and when to plan a second maintenance window.
---

# RouterOS is updated. Why is RouterBOOT still on the old version?

The branch router came back after the update. You log in, check the version and mark the job complete. A colleague opens the RouterBOARD screen and sends a picture of the old version.

Before you schedule another outage, check the label beside that number. A MikroTik board can tell you about the software it's running, the boot firmware it started with and the firmware available for the next change.

## Read both records in the same session

On a RouterBOARD you manage, use the terminal to view these records. Both commands are read-only. Leave serial numbers out of shared tickets.

```text
/system resource print
/system routerboard print
```

The first report includes the running RouterOS version and uptime. The second describes the board and its bootloader. RouterBOOT starts the hardware and loads the operating system. A newer RouterOS package can include a newer RouterBOOT image while the board continues using its existing firmware.

Here's an illustrative pair of fields for a board on the 6.48 release line.

```text
current-firmware: 6.48.2
upgrade-firmware: 6.48.4
```

Read that as “running 6.48.2, available 6.48.4.” The available image hasn't necessarily been applied. The separate `factory-firmware` field can stay older through several upgrades. Making that field match the other two would be the wrong maintenance target.

## Is another reboot worth it today?

Check the release information for the exact model and the branch's recovery arrangements. On a router with automatic bootloader upgrades enabled, establish whether the upgrade has already been staged. Repeating an upgrade action just because the displayed running value is old can confuse the maintenance record.

If a firmware change is needed, plan it with stable power, a current backup and a tested way back into the site. A remote branch whose only connection passes through this router deserves a local recovery contact. Follow the vendor's procedure for that board during the approved window.

After the restart, read both reports again. Confirm the expected active firmware, the RouterOS version and the new uptime. Have someone at the branch try a normal business task over the link. A successful management login can come through a different path from the point-of-sale terminal.

Record both versions in the ticket. The next engineer should be able to tell which part of the router changed without digging through screenshots.

[MikroTik RouterBOOT version fields](https://manual.mikrotik.com/docs/getting-started/installation-and-upgrade/routerboot/) · [RouterBOARD upgrade reference](https://manual.mikrotik.com/docs/cli-reference/system/routerboard/upgrade/)
