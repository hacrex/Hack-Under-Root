---
id: hur-2016-sdn-table
status: draft
archive_year: 2016
category: Networking
labels:
- Networking
- OpenFlow
- Software-defined networking
description: Work through a small OpenFlow table, predict which rule wins and use counter changes to tell a priority problem from a missing rule.
---

# The SDN controller accepted the change. Why is traffic taking the old path?

Move the training room's video stream to a second link and leave the office traffic alone. That's the request. The controller accepts the new entry. Five minutes later the old link is just as busy and the second one is practically idle.

Before ordering more bandwidth, read the table on the switch. Find **every** entry that matches a packet from the training room. The one you added last may have no say in the decision.

## Give one packet a seat in the meeting

In a software-defined network the controller can arrange the forwarding rules. The switch applies those rules to traffic as it arrives. That division lets one team manage quite a few switches, but it also gives you two records to compare. What did the controller ask for? What did this switch actually install?

Take one OpenFlow table on a classroom switch. Assume every example packet is IPv4 and the destinations below are documentation addresses. The links lead to two test receivers. There are no other tables or actions in the exercise.

| Priority | Destination match | Send to |
|---|---|---|
| 200 | 192.0.2.0/24 | Old link |
| 100 | 192.0.2.42/32 | New link |
| 0 | Anything else | Default link |

A packet for 192.0.2.42 matches both of the first two rows. If you're used to ordinary IP routing, you might choose the second row because it names just one address. In this OpenFlow table the entry with the higher priority wins. The packet goes out on the old link.

Moving the second row to the top of a printed report doesn't change a thing. Give the specific entry priority 300 in the paper exercise and try it again. Now .42 uses the new link and .43 continues along the old one.

## Read the difference between two counts

Imagine a quiet test period with 30 packets for .42 and 70 for .43. Assume the switch supplies packet counters for both entries. With the original priorities, the broad rule should gain 100 and the specific rule zero. After the priority change, expect gains of 70 and 30 respectively.

Write down the value before and after each test. A counter reading 80,000 at the end sounds impressive until you discover it also read 80,000 at the start. If an entry was replaced during the test, check whether the counter restarted before subtracting the two figures.

Now suppose the specific rule gains 30 but the second receiver sees nothing. That changes the investigation. The selection worked at this table. Follow the output port, cabling and the next forwarding decision. Changing priority again won't make the receiver see those packets.

## When the same rule goes to fifty switches

Start with one known switch and one unaffected destination. If both .42 and .43 move to the new link, you've failed half the request even if the video looks excellent.

Keep that pair of expectations with the controller change. The next time a colleague edits the general office rule, they'll have a small test for a very easy mistake to distribute.

[OpenFlow Switch Specification 1.3.3, sections 5.1–5.4](https://opennetworking.org/wp-content/uploads/2014/10/openflow-spec-v1.3.3.pdf) · [Documentation address ranges in RFC 5737](https://www.rfc-editor.org/rfc/rfc5737)
