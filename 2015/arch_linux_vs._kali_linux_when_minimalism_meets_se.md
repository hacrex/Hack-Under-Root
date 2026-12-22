---
id: hur-2015-arch-or-kali
status: draft
archive_year: 2015
category: Linux
labels:
- Linux
- Arch Linux
- Kali Linux
description: Try a timed classroom exercise on both distributions. Find out when a small Arch install saves time and when a prepared Kali image makes more sense.
---

# Arch or Kali for a one-hour Linux practical?

The instructor has an hour, the lab has twelve PCs and the Internet connection comes and goes. Would you put Arch Linux or Kali on the desks?

For a class on building a Linux workstation, I'd give students the smaller Arch environment and let them account for every addition. For a class on interpreting evidence, I'd give them whichever prepared image gets the last student to the first question sooner. That can be Kali. You can work out the answer before you copy several gigabytes around the room.

## Choose a finish line both systems can cross

Give each student a little directory of fictional support tickets. The job is to find every ticket that mentions a printer, including those in a folder whose name contains a space. A student should be able to explain why one answer disappeared when somebody changed a capital letter.

Try this in a fresh, empty working directory on each guest with GNU grep installed. Run it as the account a student will use.

```bash
mkdir 'Front desk'
printf 'Printer offline\n' > 'Front desk/one'
printf 'Replace printer cable\n' > two
printf 'New monitor\n' > three
grep -r -l 'printer' .
grep -r -il 'printer' .
```

The first search should name only `./two`. The second should also name `./Front desk/one`. Recursion takes the search into the subdirectory. The extra i tells grep to ignore the difference in case. The letter l asks for filenames, so a long ticket mentioning the printer six times still earns one line.

If neither guest finds the first ticket on the second search, check which directory you started in and whether you could create the files. Look at the messages printed before the results. Changing distributions won't fix a read-only exercise folder.

## Put a price on the first ten minutes

Here's an example of how a rehearsal might turn out. These times are invented. Measure from power-on to a correct answer, including the time somebody spends walking to the slowest PC.

| Prepared guest | First desk ready | Last desk ready |
|---|---|---|
| Arch with exercise files supplied | 4 minutes | 18 minutes |
| Kali with exercise files supplied | 7 minutes | 10 minutes |

If you explain the result only once everyone has it, the second arrangement gives you eight extra minutes. Now suppose the Arch delay came from three students waiting for a missing package. Add it to the teaching image and repeat the rehearsal offline. If the last desk now finishes in six minutes, your choice may change.

## What are the students supposed to remember?

Arch makes package selection an explicit part of preparing a small system. Kali puts a collection of specialist software within reach, helpful when you have a second practical to run on the same guest. Neither advantage decides this particular search.

For a single lesson I'd keep the faster, repeatable setup. For a term, I'd save a clean copy of each guest and give the class a different assignment in week two. Ask them to explain every difference in the two results before they touch the package manager.

[Arch package queries](https://man.archlinux.org/man/pacman.8) · [Kali 2.0 release choices](https://www.kali.org/blog/kali-linux-2-0-release/) · [GNU grep options](https://www.gnu.org/software/grep/manual/grep.html)
