---
id: hur-2020-remote-vpn-capacity
status: draft
archive_year: 2020
category: Remote work
labels:
- Remote work
- VPN
- Capacity planning
description: Compare session counts, sign-in bursts and office bandwidth during the morning rush. Work out why adding VPN licences might leave calls just as choppy.
---

# The office VPN slows down at 10 am. Which limit did you hit?

At ten every morning, half the office joins a video call from home. A minute later the help desk gets two complaints. People already connected sound as if they're underwater. People just starting work can't sign in.

Keep those complaints separate. A bigger licence pack can admit more people to a gateway whose Internet connection is already full.

## Follow one minute of a meeting

Take a fictional office with a 100 Mb/s Internet circuit in each direction. Its VPN sends all laptop traffic through the office, including calls to a conferencing service on the public Internet.

For a remote employee watching a colleague, the video arrives from the service at the office. The gateway forwards it through the tunnel to the laptop. On the return journey the employee's camera stream arrives at the office through the tunnel and goes out to the service.

Suppose each of 40 participants receives 1.5 Mb/s and sends 0.5 Mb/s. The office receives 60 Mb/s from the service and another 20 Mb/s from the laptops. It sends roughly 80 Mb/s too, before tunnel overhead and other work. A scheduled 30 Mb/s outbound transfer can now push demand past the circuit's capacity.

Check the actual route and the gateway's interface graphs. If calls already go directly to the provider, the entire calculation describes a path your video never takes.

## Separate the queue at sign-in

Imagine 120 people reconnect within two minutes. That's one login per second on average. If 50 of them click Connect in the same ten seconds, the authentication service sees a burst of five per second. Check time spent waiting for the identity provider, second-factor prompts and address allocation alongside concurrent sessions and gateway CPU.

A flat session count at the configured ceiling suggests an admission problem. Existing calls breaking up while outbound traffic hits the line rate points elsewhere. Both can happen together.

## Try the change you can reverse at lunchtime

Move the scheduled transfer outside the meeting and compare another morning with similar attendance. If audio improves but sign-in still stalls, keep investigating authentication separately.

Routing selected traffic outside the tunnel changes where filtering, logging and access controls apply. Review that design with the security team before a pilot. Give support a way to confirm both the new route and continued access to internal services. A faster meeting is little consolation if payroll stops opening.

[NIST guidance on remote access and telework](https://csrc.nist.gov/pubs/sp/800/46/r2/final)
