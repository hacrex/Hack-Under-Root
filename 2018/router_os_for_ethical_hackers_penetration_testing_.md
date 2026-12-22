---
id: hur-2018-routeros-safe-mode
status: draft
archive_year: 2018
category: Networking
labels:
- Networking
- RouterOS
- Change management
description: Plan a RouterOS Safe Mode rehearsal with a spare session, a recovery path and a fresh login that tests the rule you actually changed.
---

# A RouterOS change can lock you out while your terminal still works

The terminal you used to change a firewall rule is a poor place to prove that you'll be able to log in tomorrow.

Imagine a RouterOS router that accepts established connections early in its rule list. Your management session already qualifies. A new connection from the same desk has to pass the rules for new traffic. One missing address in a management list can separate a perfectly responsive terminal from a locked door.

## Rehearse the return journey

Start with a spare router and local console access. Save a known working configuration securely. Pick one harmless change you can recognise, such as a comment on an existing lab rule. Ask other administrators to pause their changes during the exercise.

In the RouterOS terminal, press Ctrl-X and look for confirmation that Safe Mode is active. Make the comment change. On the spare device, simulate an unplanned loss of that session and allow time for the router to detect it. Reconnect through the independent console and check the comment. Once the abandoned session has timed out, RouterOS should undo the change.

If the comment remains, find out whether the session is still alive or Safe Mode was released normally. Do this while the only thing at stake is a comment.

## Give the second login a fair test

For an actual maintenance window, keep the console available. Enter Safe Mode again and make a small, reviewed change. Start a genuinely new connection from the management network. An SSH client reusing an existing master connection can give you another shell without sending a new connection through the firewall.

Verify the router identity and perform a harmless read in the new session. If you manage several branches, repeat from the approved remote path too. A local success says nothing about the source address a branch presents after routing or address translation.

Release Safe Mode with Ctrl-X in the owning session only after the checks pass. Confirm the mode change and record the working configuration.

Keep the batch small. RouterOS has finite undo history, and changes made in other sessions during Safe Mode can be rolled back too. That's a good reason to reserve the window for one operator. A teammate's unrelated fix shouldn't depend on the quality of your Wi-Fi.

[MikroTik configuration management and Safe Mode](https://manual.mikrotik.com/docs/getting-started/configuration-management/)
