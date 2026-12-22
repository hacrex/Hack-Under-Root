---
id: hur-2015-superfish
status: draft
archive_year: 2015
category: Windows
labels:
- Windows
- Lenovo
- Certificate management
description: Follow a support ticket from the installed software list to browser trust settings, and see how a recovery image can undo the repair.
---

# Removing Superfish from a Lenovo laptop takes two checks

A customer brings back a Lenovo notebook after seeing the Superfish announcement. The shopping suggestions disappeared yesterday. VisualDiscovery has disappeared from the installed programs list too. Can the customer safely get back to online banking?

Keep the notebook out of sensitive use until you've checked the trust settings as well. Lenovo's removal instructions deal with the application and the certificate separately. It's quite possible to finish one job and leave the other on the ticket.

## Why the browser accepted a different conversation

When a browser visits an HTTPS site, it checks the site's certificate against authorities it trusts. That list matters. The person using the browser normally relies on the machine and browser vendor to maintain it.

The Superfish software on affected machines used technology from Komodia to inspect secure web traffic. Software on the computer could sit between the browser and the website. The browser would see a certificate presented by that local component, while the component made its own connection to the site.

A trusted root certificate installed on the computer made that arrangement acceptable to the browser. CERT describes serious problems with the way the software handled certificate validation and trust. The familiar padlock could be present while the user was relying on a component they had no idea was involved.

## Work through one repair desk ticket

Imagine a family notebook with two browsers. The owner normally uses Chrome. A second family member uses Firefox. On the affected Windows setup, Lenovo gives instructions for the Windows certificate store and separate instructions for Mozilla software.

First identify the actual machine and follow Lenovo's advisory for the affected software. A photograph of a similar computer or a Lenovo badge alone tells you nothing about an individual installation. On an office machine, ask the administrator to handle the change.

Record each check separately.

| Item | Useful evidence for the repair note |
|---|---|
| VisualDiscovery | Vendor removal procedure completed and installation checked again |
| Windows trust store | Specified Superfish entry absent after verification |
| Mozilla software in use | Relevant stores checked using Lenovo's separate instructions |

Use the vendor's official procedure and removal utility where applicable. Leave unrelated certificates alone. If you cannot identify an entry with confidence, ask support before deleting anything. A company may have installed its own certificates to keep internal applications working.

## When a clean result doesn't settle it

Suppose the owner reports that Firefox was never opened during the repair. A successful Windows check doesn't answer the Firefox question. Likewise, opening a familiar page without a warning tells you very little about what else the browser is prepared to trust.

Restart as directed and repeat the checks in the relevant profiles. If the notebook is ever restored from its factory recovery image, repeat them before treating it as ready for use. A recovery operation can put bundled software back exactly as it arrived.

For a repair shop, put that reminder on the recovery paperwork. It's the piece of paper the next technician will actually see when a hard disk fails six months from now.

[Lenovo removal and verification instructions](https://support.lenovo.com/in/en/product_security/ps500066-superfish-uninstall-instructions) · [CERT coordination note VU#529496](https://kb.cert.org/vuls/id/529496)
