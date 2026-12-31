---
id: hur-2026-tls-valid-certificate-connection-failure
status: draft
category: Cybersecurity & Hacking
archive_year: 2026
labels:
- TLS
- OpenSSL
- Containers
description: Compare the chain, hostname and trust store seen by a failing container with a working laptop. Learn what an OpenSSL success actually proves.
---

# The TLS certificate expires next year. Why does the container reject it?

The browser opens the orders dashboard. A worker in a container fails with “unable to get local issuer certificate”. Both clocks are correct and the leaf certificate has months left. Start by finding out which issuer the worker can reach through its certificate chain.

A TLS client has to build a path from the server certificate through any required intermediates to a root it trusts. The expiry date answers only one part of that check.

## Ask for the same hostname twice

From a working workstation and an authorised diagnostic environment matching the worker, try this OpenSSL 3 example. Substitute the actual hostname of your service.

```bash
host=orders.example
openssl s_client -connect "$host:443" \
  -servername "$host" -verify_hostname "$host" \
  -verify_return_error -showcerts </dev/null
```

The server name helps a shared listener select the certificate. The hostname check verifies the identity requested by the client. The return-error flag makes verification failures stop the handshake. Read the error and the list of certificates the server sent. That list alone doesn't establish trust.

If the two clients see different issuers, compare DNS answers, proxy settings and load balancer listeners. Updating a container image won't fix a private endpoint serving the wrong certificate.

## Same leaf, different result

Suppose both clients receive just the leaf, signed by an intermediate. The laptop has that intermediate available locally. A minimal container doesn't. Configure the listener to send the required intermediate chain and retry from a clean client.

If both receive the complete intermediate chain but the issuer is internal, check how your organisation distributes its trusted root to that workload. A Java worker may use a different trust store from OpenSSL even inside the same image.

Finish with the original application request, verification enabled. A successful OpenSSL check followed by an application failure is useful evidence. Check the runtime's trust settings, the name in its configured URL and whether the service requires a client certificate before replacing the server certificate again.

[OpenSSL s_client](https://docs.openssl.org/3.0/man1/openssl-s_client/)
