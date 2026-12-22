---
id: hur-2015-openwrt-selection
status: draft
archive_year: 2015
category: OpenWrt
labels:
- OpenWrt
- Router firmware
- Home networking
description: Read a Chaos Calmer filename against the router label and current firmware. Learn when to stop before taking the only household connection offline.
---

# Four OpenWrt downloads for one router name. Which one fits?

A friend sends you a photograph of the front of a router and asks which OpenWrt image to download. Ask for a second photograph of the model and hardware version underneath. Have them cover the serial number, wireless key and other private details first.

Even that second picture answers only half the question. You also need to know what's running on the box today.

## Read the directory as a set of questions

Open the ar71xx generic directory for OpenWrt Chaos Calmer 15.05. Find the entries containing `tl-wr841n`. Here are four shortened names from the listing. They're an exercise in reading the directory, without a flashing procedure.

| Hardware in the name | Image ending |
|---|---|
| tl-wr841n-v8 | squashfs-factory.bin |
| tl-wr841n-v8 | squashfs-sysupgrade.bin |
| tl-wr841n-v9 | squashfs-factory.bin |
| tl-wr841n-v9 | squashfs-sysupgrade.bin |

The v8 and v9 here refer to hardware revisions. They don't tell you which version of OpenWrt you prefer. Manufacturers can keep the retail name while changing components or the way a device starts. A higher revision number in a filename is no reason to choose it for an earlier unit.

The second choice concerns the software that will read the image. For devices using this convention, the factory image is intended for an initial installation through a supported vendor procedure. The sysupgrade image is for an appropriate existing OpenWrt installation. Different starting systems can expect different headers or layouts. Renaming a file changes neither.

## Take two identical boxes

Suppose both labels match the supported v9 hardware. The first router is still on the manufacturer's firmware. The second is running an earlier OpenWrt build. The hardware check leaves two entries for each router. The supported installation path may lead you to a different entry for each.

Verify the exact model, revision, region and starting software against the device instructions. If the label is unreadable or the instructions exclude the installed vendor version, stop. A filename match alone gives you no recovery plan. Never force an image past a compatibility warning.

## The part to do while the Internet still works

Write down how the provider hands out the connection, where you keep any required account details and which port leads to the modem. Keep a private configuration backup and a separate list of the changes you actually need. A saved configuration may contain passwords. Treat it accordingly.

If this is the only household router, arrange a spare connection and keep the instructions available offline. Practise on a spare unit you own. Work through the documented recovery options before deciding to proceed at all.

After a supported change, use a wired client to check that it gets an address and can reach the administration page from the trusted side. Confirm name resolution and normal browsing separately. If the client reaches the router but cannot look up a website, inspect the upstream connection and DNS settings before blaming the radio.

I'd keep the two photographs and the selected filename in the maintenance notes. The next time somebody asks which of those four files belongs to this box, you'll have the two answers the download page couldn't supply.

[Chaos Calmer 15.05 directory](https://archive.openwrt.org/chaos_calmer/15.05/ar71xx/generic/) · [OpenWrt release discussion](https://lists.openwrt.org/pipermail/openwrt-devel/2015-September/009839.html) · [OpenWrt upgrade guide](https://openwrt.org/docs/guide-user/installation/generic.sysupgrade)
