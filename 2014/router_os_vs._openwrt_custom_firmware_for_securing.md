---
id: hur-2014-router-guest-wifi
status: draft
archive_year: 2014
category: Networking
labels:
- Networking
- OpenWrt
- RouterOS
description: Choose a guest network setup by checking device support, address assignment, printer isolation and recovery before changing the office router.
---

# RouterOS or OpenWrt for guest Wi-Fi? Start with the office printer

A visitor walks into reception with a laptop. You give her the guest Wi-Fi password. A minute later she asks which of the three office printers she should use.

That's a much more interesting router test than a speed test. Did her machine remember a printer from another visit? Is it seeing a service announcement? Can it actually send a document into the office?

If you're choosing between MikroTik RouterOS and OpenWrt for a small office, write down what that visitor should be able to do before comparing the administration screens.

## Start with the hardware you can afford to lose for an afternoon

With a MikroTik RouterBOARD, check the installed RouterOS licence and the capabilities of that particular board and radio. If you're considering OpenWrt on a spare wireless router, read the hardware revision printed underneath it and check the exact device against the release you plan to use. Similar cases can hide different amounts of flash memory and different radios.

You're deciding whether the box can provide separate paths for office and guest traffic. Two wireless names are useful only if you can keep the traffic apart behind them. If the installed hardware can't do what you need, include the price of a second access point or a replacement in the comparison.

Do the trial on a spare device with a known way back to its working configuration. Discovering that you need a cable you don't own is irritating at home and rather more serious at the office on Monday morning.

## Draw the path to the printer

Say office machines use 192.168.10.0/24 and visitors use 192.168.30.0/24. The test printer sits at 192.168.10.40. These are example addresses for an isolated setup you administer.

A visitor needs a way to obtain an address, resolve names and reach the Internet. Those requirements are separate from the permission to reach office devices or change the router configuration. Write the intended behaviour down in a few lines.

| Test with a guest device | Expected result |
|---|---|
| Connect after forgetting the old network | Address from the visitor range |
| Open a public page by name | Page loads |
| Open the office test printer's status page | No access |
| Open the router's administration page | No access |

First confirm that the printer page works from the staff network. Otherwise a printer that's switched off could pass your isolation test with flying colours.

## Read the failures in order

If both machines get office addresses, trace where each wireless interface joins the wired network. Two names feeding the same bridge can leave the devices on the same local segment. Traffic between them may never go through the routing rules you spent the afternoon editing.

If the guest gets the right address but can still open the printer page, review what traffic the router permits between those two networks. A different address range makes a distinction possible. The forwarding policy decides what can cross it.

If the visitor can reach the Internet but the administration screen opens too, check the rules for traffic addressed to the router itself. That's a different destination from a packet passing through it.

Try the same tests after rebooting the spare. Where IPv6 is available, include that path as well. I'd choose the supported device whose configuration the next person on duty can restore and demonstrate with these checks. The visitor shouldn't need to know what software is inside the box.

[OpenWrt Barrier Breaker release notes](https://openwrt.org/releases/14.07/notes-14.07) · [MikroTik licensing reference](https://manual.mikrotik.com/docs/getting-started/routeros-licensing/)
