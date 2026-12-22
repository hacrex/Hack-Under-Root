---
id: hur-2020-offline-windows-inventory
status: draft
archive_year: 2020
category: Endpoint management
labels:
- Endpoint management
- Windows
- IT operations
description: Reconcile asset records with device check-ins. Work through a fleet where the patch dashboard looks healthy because the missing laptops dropped out.
---

# How many Windows 7 laptops are still out there?

The dashboard says 100 percent of reporting laptops are up to date. A colleague calls from home with a Windows 7 machine that hasn't contacted the office since March. Both statements can be true.

As you plan the next round of replacements, ask which machines disappeared from the denominator.

## Count the desks before counting the patches

Ordinary extended support for Windows 7 ended on 14 January 2020. Some customers have specific Extended Security Updates arrangements. Check the edition and actual entitlement for each remaining machine. A version label alone doesn't tell you which updates a device can receive.

Take an invented inventory of 120 issued laptops. The management console shows 104 recent check-ins, all compliant with the configured policy. That gives 100 percent of reporting machines and about 87 percent of issued machines with confirmed compliance. The remaining 16 are unknown.

Reconcile them by asset tag or serial number. A reused computer name can make a replacement laptop appear to be the one issued three years ago. Compare purchase records, handover receipts and the last known user before contacting staff.

## Follow the sixteen missing machines

Suppose six have signed disposal records, four are locked in a cupboard awaiting reissue and six are still at home. Remove the six retired devices from the active register with their disposal references. Keep the four spares in a separate queue that requires an update check before issue.

That leaves 110 machines in use, 104 recently verified and six requiring follow-up. Your confirmed coverage is now about 94.5 percent. No laptop received a patch during that calculation. The change came entirely from better inventory.

For the six at home, arrange an approved check-in or a managed replacement. Verify the operating system, last successful update and whether the machine can still receive fixes. For a legacy application tied to Windows 7, name the owner responsible for testing it on a supported replacement and record a review date.

Keep the count of unknown devices next to the percentage. If a machine misses tomorrow's reporting window, you want somebody to call its owner before the graph congratulates you again.

[Microsoft Windows 7 lifecycle and extended updates](https://learn.microsoft.com/en-us/lifecycle/products/windows-7) · [NIST enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r3/final)
