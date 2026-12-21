---
id: hur-2014-sort-ipv4-addresses
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Networking
- GNU Coreutils
description: Sort a plain list of IPv4 addresses by all four octets and keep a hostname attached to each address.
---

# How to sort IPv4 addresses without putting .100 before .9

You're allocating seats for a LAN event. The printed address list jumps from 192.168.2.10 to 192.168.2.100 and eventually wanders back to 192.168.2.9. Finding the next desk is turning into a finger exercise.

Give GNU `sort` four numeric fields. A single numeric sort sees only the beginning of a dotted address as one number. It has no reason to understand the rest as a network address.

## Try to fool the sort

In an empty Linux directory, build a list that changes both the third and fourth octets. Each row starts with an address and ends with a desk name.

```bash
printf '%s\n' '192.168.2.100 desk-a' \
  '192.168.10.1 desk-b' '192.168.2.9 desk-c' \
  '192.168.2.10 desk-d' > seats
LC_ALL=C sort -t. -k1,1n -k2,2n -k3,3n -k4,4n seats
```

Read the desk labels down the page. The order should be C, D, A, B. Desk B comes last even though its final number is the smallest. The third field already decided that comparison.

The dot after `-t` sets the separator. In `-k3,3n` the two threes start and stop the key on the third field. The final n asks for a numeric comparison. In field four, the space before the desk label ends the leading number. The entire row travels with the address.

## One last check before printing

```bash
cut -d ' ' -f1 seats | LC_ALL=C sort | uniq -d
```

The sample should produce no output. Give desk B the same address as desk A and run that check again. It should print the repeated address once.

This works with clean, consistently written IPv4 addresses at the start of each line. It will happily sort an octet of 999. Check the input separately, and keep a copy of the original desk assignments before you start moving cables.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L4164)
