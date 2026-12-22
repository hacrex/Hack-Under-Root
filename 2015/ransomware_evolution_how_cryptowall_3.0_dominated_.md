---
id: hur-2015-cryptowall-restore
status: draft
archive_year: 2015
category: Ransomware
labels:
- Ransomware
- Backups
- Disaster recovery
description: Choose a recovery point for a small accounts office, check restored invoices and calculate how much work a successful backup can still leave behind.
---

# CryptoWall 3.0 and the backup that was too recent

The backup ran at six. At half past six the accounts clerk rang to say none of the day's invoices would open. Which copy would you restore?

Before answering, find out when the invoices last opened correctly. The six o'clock job could have made an excellent copy of a directory full of unusable files.

CryptoWall 3.0 is a good reason to rehearse this question away from a real emergency. In June the FBI's Internet Crime Complaint Center reported 992 CryptoWall-related complaints from April 2014 through June 2015. Those reports cover the family, including variants. They count complaints received. They cannot tell you how many computers specifically encountered version 3.0.

## Walk through a bad Tuesday

Take an imaginary firm making invoices in a shared folder. The automatic system keeps several versions. A separate daily copy is disconnected after the job and kept under another person's control.

| Time | What the office can establish |
|---|---|
| Monday, 19:00 | Separate copy completed and disconnected |
| Tuesday, 12:00 | Midday backup retained |
| Tuesday, 14:10 | Clerk printed invoice 318 |
| Tuesday, 18:00 | Evening backup reported success |
| Tuesday, 18:30 | Clerk reported unreadable files |

The printout is useful. It tells you one invoice could be rendered at 14:10, assuming the clerk printed the current file. It doesn't certify the whole directory at two o'clock. Discovery at 18:30 gives you another boundary, with the same limitation.

In an actual incident, involve the response team immediately, contain affected systems under the response plan and protect the remaining backups. Leave original evidence intact. Don't connect the separate drive to the affected office computer to see whether it still works.

## Rehearse the choice with dummy invoices

Use a clean, isolated test area and harmless documents. Have the administrator restore each candidate to a different empty location. Keep everything away from the live share. Check that the accounts application can open the files and that the clerk can read the customer name, amount and invoice number.

Imagine the evening copy lists 326 files but several won't open. The midday copy opens correctly through invoice 309. Monday's separate copy ends at 298. Check the invoice register for gaps, duplicates, cancelled numbers and revisions before deciding how much work is missing.

If numbers 310 through 326 each represent one valid invoice, the midday recovery leaves 17 to reconcile. Monday's leaves 28. With five minutes of checking per invoice that's 85 minutes against 140. Neither estimate includes rebuilding the workstation or establishing that the recovered data is clean.

## Why keep the older drive?

Change one detail. The workstation had permission to overwrite the online backup folder too. You now need independent evidence that the retained versions are intact. Monday's disconnected copy may be worth the extra 55 minutes of paperwork.

Ask the accounts clerk to sign off on a reconciled set in the rehearsal. The backup operator can prove that bytes came back. The clerk can spot an invoice with yesterday's total and today's filename.

[Cisco Talos on CryptoWall 3.0](https://blogs.cisco.com/security/talos/cryptowall-3-0) · [IC3 advisory of 23 June 2015](https://www.ic3.gov/PSA/2015/PSA150623.pdf) · [NIST incident handling guidance](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
