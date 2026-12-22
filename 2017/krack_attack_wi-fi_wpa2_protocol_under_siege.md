---
id: hur-2017-wifi-updates
status: draft
archive_year: 2017
category: Wi-Fi
labels:
- Wi-Fi
- Endpoint management
- Ubuntu
description: Build a practical update list after the October Wi-Fi advisories. Check client packages, required restarts and devices missing from the office today.
---

# The office router is updated. Which Wi-Fi devices are still waiting?

The office router has new firmware. All twelve laptops can connect again. Someone has written “Wi-Fi fixed” on the whiteboard.

Leave a little space underneath for the thirteenth laptop. It's with a salesman who's been travelling since Friday, and its owner won't see that whiteboard for another week.

The October KRACK advisories make a good case for keeping a list of the devices that join the wireless network. Completing the work on an access point doesn't install the updates supplied by the makers of the computers and phones that use it.

## Start with the devices you expected to find

A router's list of connected clients is useful for answering who's here right now. Start a maintenance job from that list alone and you'll miss equipment that's switched off, working from home or locked in a drawer.

Take the asset register and let each department add the equipment it actually uses. Include the spare notebook used for presentations and the little computer that drives the reception display. Record the operating system or device model, the person responsible and the applicable vendor guidance. Keep personal information out of the general progress sheet.

Suppose a small firm owns 13 notebooks. Eleven have confirmed updates and restarts. One has installed its update and is waiting for a restart. One is away.

| Question | Answer |
|---|---:|
| How many are present? | 12 |
| How many have installed the update? | 12 |
| How many have completed the procedure? | 11 |

An installation report can say 100 per cent for the twelve machines it saw. The person scheduling tomorrow's maintenance still has two jobs.

## Work one Ubuntu machine all the way through

Ubuntu's notice USN-3455-1, dated 16 October, lists separate package revisions for the supported releases. For Ubuntu 16.04 LTS it lists `2.4-0ubuntu6.2` for wpasupplicant. Read the row for the installed package and release. Another package in the same notice has a similar-looking number.

On an Ubuntu computer you manage, these read-only queries identify the release and the package record.

```bash
cat /etc/os-release
dpkg-query -W -f='${Package} ${Version} ${Status}\n' wpasupplicant
```

Check the full version and that the status ends in installed. Use the distributor's applicable update guidance, including any later revisions. A missing package record is a reason to identify which software the machine uses. It isn't a completed maintenance record.

The notice calls for a reboot after updating. Arrange that with the owner, confirm the machine returned and check an ordinary piece of work over the approved office connection. A successful print job after the restart confirms the user has their service back. Keep the update evidence separately.

## Close the last two lines

Give the traveller a named support contact and a way to obtain the manufacturer's update through the company's normal maintenance process. If a device has no supported update, record that decision with the person responsible for restricting or replacing it.

Then ask for the whiteboard marker. “Eleven complete, one restart, one travelling” tells tomorrow's shift exactly where to start.

[Ubuntu's October update instructions](https://ubuntu.com/security/notices/USN-3455-1) · [Debian package status fields](https://manpages.debian.org/stretch/dpkg/dpkg-query.1.en.html)
