---
id: hur-2026-passkeys-enterprise-identity
status: draft
category: Cybersecurity & Hacking
archive_year: 2026
labels:
- Passkeys
- WebAuthn
- Identity
description: Run a lost-device exercise before enforcing passkeys. Verify which credentials still work and how the service desk restores access.
---

# Can your team still sign in after a passkey device is replaced?

Give a pilot user a new laptop and ask them to sign in with the old one switched off. If they reach the dashboard, ask which credential got them there. A restored browser session can make a failed passkey migration look flawless.

Start with a test account and a clean browser profile. Keep a separate administrator available throughout the exercise.

## Find out what moved

During registration the service stores a public key and credential identifier. At sign-in the authenticator proves possession of the corresponding private key by signing data bound to the service and a fresh challenge. The service verifies the response, including the expected origin and relying party identity.

A synced passkey may become available on a replacement device through its provider. A device-bound credential on the old laptop stays there. A separate hardware key can travel with the user if policy permits it.

For a pilot, register two independent credentials. Name them clearly in the account settings. Try each in a fresh session, then remove the old laptop from the exercise. Record which method succeeded in the identity provider's sign-in log.

## Removing one device can affect several others

Suppose the user has the same synced credential on a phone and a laptop. Removing its registration at the service can stop both copies working there. Two devices on a spreadsheet may represent just one registered credential.

Check that the independent backup works before retiring a registration. For a lost device, follow the incident procedure for active sessions and managed device access too. Removing a credential alone can leave an existing session alive.

## Test the call to support

Now simulate losing both methods on the test account. Have the service desk follow its documented identity checks and record who authorised recovery. Verify that temporary access expires and that the owner receives a notification.

Measure time to regain access and count exceptions. If administrators can recover through a weaker channel than normal sign-in, resolve that gap before making passkeys compulsory for the team.

[WebAuthn Level 2](https://www.w3.org/TR/webauthn-2/) · [Enterprise passkeys](https://fidoalliance.org/white-paper-replacing-password-only-authentication-with-passkeys-in-the-enterprise/)
