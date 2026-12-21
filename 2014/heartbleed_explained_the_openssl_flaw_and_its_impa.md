---
id: hur-2014-heartbleed-operations
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- OpenSSL
- Operations
description: Follow a website through the Heartbleed update, service restart and certificate replacement. Find the machine that actually handles HTTPS.
---

# Heartbleed — why the OpenSSL update is only the first job

Your web administrator has applied the OpenSSL update. The person looking after certificates has sent you a new certificate. The site is open and the browser shows its usual padlock.

Before closing the Heartbleed ticket, ask both people for the name of the machine they worked on. You might get two different answers. You might also discover that neither of those machines accepts the HTTPS connection from the public.

## Find where the encrypted connection ends

Consider a small shop with two web servers behind a machine that handles HTTPS. A customer opens the checkout page. The front machine presents the certificate, handles the encrypted connection and forwards the request to one of the web servers.

The April OpenSSL disclosure matters because an affected process could expose portions of its memory. Depending on the process and what was in memory, sensitive information could be at risk, including private key material. Installing corrected software stops the affected behaviour once the fix is in use. It can't tell you what somebody might already have learned.

Draw the actual route through the shop. If the front machine handles the public connection, start there. If it opens a second encrypted connection to the application, put that on the list separately. If a supplier operates the front machine, ask for confirmation covering the service your domain uses.

## A package number needs a distribution beside it

Ubuntu's 7 April notice lists `1.0.1-4ubuntu5.12` as the corrected libssl1.0.0 revision for Ubuntu 12.04. A person looking only at the first three numbers could miss the distribution's fix. Other releases have different revision strings.

Here is a local inventory command for a Debian-style system you administer. It reads the package database.

```bash
dpkg-query -W -f='${Package} ${Version} ${Status}\n' libssl1.0.0
```

Read the last word as well as the version. A line ending in `installed` tells you the package is present. A line ending in `config-files` means the database remembers a removed package. If the package is absent, that may mean you're looking at the wrong system or that the application supplies its own library. Get the software supplier's guidance before drawing a conclusion. The command cannot identify every copy an application might be using.

Ubuntu's notice calls for a reboot after the update. Arrange it through your normal maintenance procedure and check the service after it returns. For a pair of front ends, keep a record for each member. One good response from the public address can come from the same member every time.

## A new certificate can still carry an old key

A certificate tells a client which public key belongs to a name. The corresponding private key stays with the service. It's possible to receive a newly issued certificate while retaining the same key pair. If the concern is possible disclosure of the old private key, a different expiry date alone doesn't solve that problem.

Once the affected endpoint is corrected, follow the issuer's replacement procedure with a fresh key pair, install the replacement where the connection terminates and arrange revocation of the affected certificate. Record the replacement certificate identity and verify what each front end serves. Keep private key material out of the change ticket.

For the application owner, there's another decision. Which sessions or credentials passed through the affected service, and what should be invalidated? Coordinate that response after the affected path is corrected. Asking customers to supply fresh secrets to a service you're still repairing defeats the purpose.

A useful closing note names the affected component, the correction in use, the replacement credential and the person who checked the running endpoint. “The site opens” answers a much smaller question.

[Ubuntu USN-2165-1](https://ubuntu.com/security/notices/USN-2165-1) · [Heartbleed response guidance](https://www.cisa.gov/sites/default/files/publications/Heartbleed%20OpenSSL%20Vulnerability_0.pdf)
