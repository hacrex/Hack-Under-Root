---
id: hur-2025-ransomware-resilient-backup-design
status: draft
category: Cybersecurity & Hacking
archive_year: 2025
labels:
- Disaster Recovery
- Backups
- Access Management
description: Run an isolated recovery exercise that tests access to backups, keys and instructions when the usual production identities cannot help.
---

# Can the backup team restore a service if production sign-in is unavailable?

The backup console promises thirty days of immutable copies. The person restoring them signs in through the same directory as everyone in production. If that directory is unavailable, how much of the thirty days can the team actually use?

Try the question in a rehearsal. Leave the real directory and retention settings alone. Give the recovery operator a clean test environment and put ordinary production accounts out of scope for the exercise.

## Start the clock before the download

Choose one non-sensitive test service. Ask the operator to find the recovery instructions, obtain the approved emergency identity and locate a clean copy. Include any independent approval steps in the timer.

A common dependency becomes visible here. The backup catalogue opens, but the operator needs a separate key service to read the data. Another team owns that service, and its contact list lives inside the unavailable directory. Add the missing dependency and an independently accessible contact route to the recovery plan.

Verify retention through configuration evidence and the provider's supported policy checks. Use disposable objects for any tests of deletion controls. The production backup set should remain intact throughout the drill.

## A restore can meet its deadline and still fail

Suppose approval takes 35 minutes, key access takes 25, copying takes 70 and application checks take 20. The total is 150 minutes against a three-hour target.

Now inspect the data. An 08:00 backup is the newest clean copy for an incident at 11:30. A one-hour data loss objective has already been missed by two and a half hours. Faster downloads won't close that gap. Investigate whether independently protected transaction logs can safely narrow it.

Bring up the restored service without production routes, email or payment integrations. Have its owner retrieve a known record and complete a local test transaction. Record the recovery point, elapsed time, gaps and the person responsible for each fix.

Repeat with a different operator. A plan that depends on somebody remembering an undocumented account is still missing a step.

[CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide)
