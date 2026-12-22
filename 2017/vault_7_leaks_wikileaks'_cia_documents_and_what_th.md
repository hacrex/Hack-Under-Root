---
id: hur-2017-vault-seven
status: draft
archive_year: 2017
category: Security advisories
labels:
- Security advisories
- IT support
- Asset management
description: Turn a broad product headline into a precise answer about two branch switches. Track the evidence for each decision and the questions still open.
---

# Vault 7 reached the help desk. What can you tell the branch manager?

The first call comes from a branch manager who has read about Vault 7. “We've got Cisco switches too. Has somebody been reading our traffic?”

You can tell her two things straight away. The manufacturer's name on the front of a switch isn't enough to settle whether a particular advisory applies. Even a confirmed need for a software correction would leave her question about past activity open.

Give her a time when you'll call back. Then find the last maintenance record for that branch.

## Read the supplier's response in order

On 7 March WikiLeaks began publishing material under the name Vault 7, describing capabilities attributed to the CIA. Cisco opened an investigation into its own products. Its published response describes how that review identified a problem in software used by some of its equipment and directs customers to the relevant product guidance.

Those events answer different questions. The publication explains why the supplier began looking. The supplier's review gives equipment owners a basis for making a maintenance decision. Neither is an observation from the branch in question.

That distinction gets lost very quickly when a headline travels through three forwarded emails. Keep the original vendor reference, its revision date and the date your team reviewed it. A message saying “investigation in progress” may have been accurate on Tuesday and incomplete by Friday.

## Two switches and one purchase order

Imagine a regional office with these records. The labels are invented.

| Asset | What the register says | What changed |
|---|---|---|
| BR-04 | Installed in July | Software updated in December |
| BR-05 | Installed in July | Replaced under warranty in February |

Both rows originally came from the same invoice. For BR-04 the invoice tells you nothing about the version installed in December. For BR-05 it might even describe a box that's now sitting in the supplier's warehouse.

Have the authorised administrator confirm the current model and software release from the managed inventory. Match each record to the manufacturer's guidance. If the branch equipment is managed under a contract, ask the provider to include both asset references in its reply and identify any exclusions.

Suppose the provider confirms that BR-04 is covered by a completed maintenance job. BR-05 is missing because the replacement has a new serial number. You now have a very specific problem to solve with the provider, and a reason to correct the register permanently.

## Make the return call useful

I'd tell the manager which machine has been accounted for, which still needs confirmation and when the next answer is due. Keep the question about unusual activity on a separate line. If staff have observed an actual incident, involve the response team promptly and preserve the relevant records under the organisation's procedure.

A branch manager who calls with a newspaper question has done you a favour. In this example you've found a replacement switch that fell out of the support records. Fix the handover form so the next warranty exchange carries the maintenance history with it.

[Cisco's March response to Vault 7](https://blogs.cisco.com/security/the-wikileaks-vault-7-leak-what-we-know-so-far) · [NIST guide to enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r3/final)
