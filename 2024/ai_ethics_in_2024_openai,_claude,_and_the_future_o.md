---
id: hur-2024-ai-calendar-consent
status: draft
archive_year: 2024
category: AI
labels:
- AI
- Product Design
- Privacy
description: Trace a calendar request from read access to a real invitation and design a confirmation that catches changes in audience.
---

# When does “find a meeting time” give an AI assistant permission to send an invite?

“Find half an hour with Rahul tomorrow.” The assistant finds a free slot, adds the two Rahuls in your contacts and includes the private notes from the original thread. A scheduling convenience has just turned into a disclosure problem.

For an assistant built with an OpenAI or Claude model, put the important decision in the calendar application. Make finding a time and sending an invitation separate operations with separate permissions.

## What should a preview actually promise?

In a test calendar with fictional contacts, let the assistant read free and busy intervals. It can return two choices without copying event descriptions into the conversation. If two people match the name, ask the organiser to select the intended address.

Show the exact recipients, time zone, title, shared notes and conferencing details before asking for confirmation. Bind the approval to those fields. A person agreeing to “Rahul, Tuesday at 3 pm” hasn't approved adding a distribution list a moment later.

This is a useful application of the distinction between a user's objective and the side effects of carrying it out. Model behaviour guidelines help shape a proposed action. Only the service holding the calendar permission can guarantee which action runs.

## Try changing the plan after approval

Use a fake delivery service that records invitations without sending mail. Change one recipient between preview and execution. The service should reject the stale approval and request a fresh decision. Repeat with an unchanged proposal and a simulated network retry. The record should contain one invitation.

Then let someone else take the slot while the preview is open. The safest helpful response is another choice of time. Automatically moving the appointment to Friday changes the agreement.

A good activity record tells the organiser who was invited and when, without storing the entire private conversation. If nobody can explain the recipient list after the fact, the confirmation screen is doing too little work.

[OpenAI Model Spec, May 2024](https://cdn.openai.com/spec/model-spec-2024-05-08.html)
