---
id: hur-2020-solarwinds-orion-inventory
status: draft
archive_year: 2020
category: Incident response
labels:
- Incident response
- Supply chain
- Monitoring
description: Separate an Orion purchase record from installation and update evidence. Build a response timeline that includes old servers, standby hosts and access owners.
---

# SolarWinds Orion is on the inventory. Which systems need a closer look?

The purchase register contains one SolarWinds renewal. The server list shows three monitoring machines. Somebody remembers a fourth machine that was retired in August. Which number goes into the incident report?

Keep all four leads until you can account for them. A licence tells you what was bought. The December disclosures about compromised Orion software make the installed component and its history the urgent questions.

## Reconstruct the installation history

Microsoft's December analysis describes malicious code in a signed Orion component. A familiar publisher on an installer is therefore insufficient evidence for clearing a server. Follow the current incident guidance for the affected product and versions. Escalate a potential match to your response team immediately and follow its containment and evidence-preservation instructions.

For each machine, record its stable asset identifier, exact Orion build where known, installation and update records, period in service and the source of each fact. Include standby installations and old virtual machines. Keep credentials and sensitive logs out of a shared tracking sheet.

Consider a fictional primary server showing a recent build. An older deployment ticket records an update in June. Today's version answers what is present now. Recover the June package inventory and deployment result to establish what actually ran then. An approved change ticket by itself may describe a job that never completed.

## The standby server has a different history

Suppose the standby received updates manually and the team can't find its records. Mark that interval unknown and assign an owner. Check retained inventory reports and backup catalogues through the incident team. Keep retired images offline. Booting an old monitoring server on the production network just to inspect it can introduce another problem.

Next ask which service identities each installation used, who owns those accounts and which systems accepted them. A monitoring platform can have a wider view of the organisation than its place in the server count suggests. The response lead needs that context to coordinate access reviews and recovery.

Report the evidence in separate columns. Was an affected build present? What activity has the team established? Which periods lack records? A matching build warrants action. It cannot, on its own, tell you what happened to every system the tool monitored.

[Microsoft's 18 December analysis of the Orion component](https://www.microsoft.com/en-us/security/blog/2020/12/18/analyzing-solorigate-the-compromised-dll-file-that-started-a-sophisticated-cyberattack-and-how-microsoft-defender-helps-protect/) · [NIST incident handling guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
