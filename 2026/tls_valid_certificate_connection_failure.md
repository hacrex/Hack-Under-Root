---
id: hur-2026-tls-valid-certificate-connection-failure
status: draft
category: Cybersecurity & Hacking
---

# Why TLS certificates can be valid and connections still fail

A certificate can be within its validity period and still be rejected by a client. Expiration is only one part of certificate validation.

## Inspect what the server actually presents

A server hosting multiple HTTPS names may choose a certificate based on Server Name Indication (SNI). Connecting directly to an IP address without the intended server name can produce a different certificate.

```bash
openssl s_client -connect example.com:443 -servername example.com -verify_hostname example.com -verify_return_error </dev/null
```

Replace example.com with the intended hostname. This command requests hostname verification and fails on verification errors, using the available trust configuration. Check the certificate chain and verification result rather than merely looking for a successful TCP connection.

## Follow the client's trust decision

The certificate must match the requested hostname, chain to a trusted authority and be valid at the client's current time. A missing intermediate certificate can break clients that cannot construct the chain. A private CA may be trusted by a workstation but absent from a container image.

Check the affected application's trust store. Java applications, browsers and operating-system tools do not necessarily use identical stores. Compare the client clock and the hostname used in the actual request.

TLS can also fail before certificate validation because the peers cannot agree on a supported protocol or cipher, or because mutual TLS requires a client certificate. Inspect the actual error and handshake stage.

Do not solve a trust problem by disabling verification. That changes the security guarantee of the connection. Install the correct trust chain through the approved mechanism, correct the hostname or repair the server configuration, then repeat the test from the affected client.

Reference: [OpenSSL s_client documentation](https://docs.openssl.org/3.0/man1/openssl-s_client/).
