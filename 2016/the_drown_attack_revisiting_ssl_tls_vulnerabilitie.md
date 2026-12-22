---
id: hur-2016-service-owners
status: draft
archive_year: 2016
category: System administration
labels:
- System administration
- Service ownership
- Patch management
description: Turn an OpenSSL maintenance notice into a service register. Account for the mail gateway, the standby machine and a supplier's part of the work.
---

# After the March OpenSSL notice, which team still owes you an answer?

The website team has finished its maintenance. The hosting company says the load balancer is up to date. The mail administrator hasn't replied because the subject of the email was “Website SSL update”.

There goes half a day, and nobody has asked about the machine that takes over if the mail gateway stops.

The March notices and the attention around DROWN give administrators a good reason to change the way they assign this work. Give each service an owner and a finish line. A single tick beside a domain name is too small a record for an office that runs its own servers and rents part of the rest.

## Put the service on the left of the page

Start with the organisation's approved inventory, supplier agreements and deployment records. Ask each service owner to identify the software they maintain and which parts a supplier maintains. A user's description of “the website” can cover several independent maintenance arrangements.

Here's an example for a small publisher. The names are fictional.

| Service in use | Who maintains it | Evidence still needed |
|---|---|---|
| Reader subscriptions | Hosting supplier | Confirmation covering the publisher's account |
| Staff webmail | Office administrator | Applicable update and completed restart |
| Incoming mail | Mail provider | Written scope of its maintenance |
| Standby webmail | Office administrator | Record for the replacement image |

Notice that the supplier's reply for reader subscriptions can be entirely accurate while telling you nothing about incoming mail. Keep its original scope beside the reply. Ask a specific follow-up if the agreement covers more than one product.

## What counts as finished on a machine you own?

Take Ubuntu's USN-2914-1 of 1 March as an example of how to read a maintenance instruction. Identify the distribution release first. The notice lists separate package revisions for the supported releases and calls for a reboot after the standard update. Check the current applicable guidance from the distributor for the exact installation you're managing.

Suppose the administrator's log shows the update at 17:40 and the last boot at 06:00 that morning. The package work is recorded. The requested restart is still outstanding. A message saying “server available at 17:45” doesn't settle it. The same running service can answer before and after package installation.

Plan the restart with the people using the service. Following the change, confirm that the correct machine returned, record its maintenance status and perform an ordinary test transaction with a test account. For webmail, check that a message can be sent and received. An attractive login screen tells you very little about delivery.

## Keep one line open for the spare

The standby in this example is rebuilt from an image every Sunday. Updating a running copy on Wednesday won't necessarily change what appears next Monday.

Have the administrator prepare a disposable replacement on the approved test network. Compare its initial package record and startup procedure with the maintained machine. If they differ, correct the image or build instructions and repeat the rehearsal.

When the last reply arrives, file it under the service name with the responsible person and the next review date. The next notice might have a different heading. The mail administrator should still get it.

[Ubuntu security notice USN-2914-1](https://ubuntu.com/security/notices/USN-2914-1) · [NIST's 2013 guide to enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r3/final)
