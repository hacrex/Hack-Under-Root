---
id: hur-2014-kali-package-inventory
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Kali Linux
- Package management
description: Rebuild a classroom Linux exercise by tracing commands to packages, comparing versions and saving the expected output alongside the notes.
---

# Moving a BackTrack lab to Kali — which packages do you actually need?

A lecturer hands out a BackTrack worksheet. Step one says to open a particular menu, step two says to click an icon and step three shows the result the class should see. On a Kali desktop the menu looks different. Half the class is stuck before the exercise begins.

Start at step three. If you know what the student is supposed to learn, you can work backwards to the program, its package and the little bit of data it needs. Copying the entire old installation onto the new machine is a fairly expensive way to rescue a menu shortcut.

## Keep the exercise small enough to understand

Kali's developers rebuilt the distribution on Debian. That gives a class moving from BackTrack a useful opportunity to document how the lab is assembled. A list of installed packages is a starting point. For a reproducible lesson I'd also keep the command, an input file and an example of a correct answer.

Take a harmless exercise in counting the machines listed by two departments. The students have to spot a duplicated name. You can prepare the whole sample with a few lines in a clean terminal. Keep the terminal open for the rest of the exercise.

```bash
printf '%s\n' desk03 desk01 desk03 desk02 |
  LC_ALL=C sort | uniq -c
```

You should see desk01 and desk02 once each and desk03 twice. Sorting brings identical entries together. The language setting on sort makes the ordering predictable for this example. Now find out exactly what the shell ran.

```bash
type sort
type uniq
dpkg-query -S /usr/bin/sort /usr/bin/uniq
dpkg-query -W -f='${Package} ${Version} ${Status}\n' coreutils
```

On a conventional Debian installation the two programs belong to coreutils. The last command gives the version and package status. Check for `installed` at the end of the line. Keep your actual result in the notes. It would be a mistake to assume every computer carrying the same distribution name has the same package revision.

## When the program is there but the package search fails

The first two commands ask your shell how it resolves each name. The third asks the package database about two specific paths. Those are different questions.

Suppose the instructor has a private copy of sort in a directory that comes earlier in the search path. The package database can describe /usr/bin/sort quite accurately while the instructor runs something else. If the shell prints a different path, check that path before deciding a package is missing.

A shell alias is another possibility. A shortcut that supplies extra options can make two apparently identical commands produce different results. Try the packaged program by its full path with the class input. That comparison is often quicker than reinstalling anything.

## Give the worksheet a failure that teaches something

Ask the class to remove the sorting step and predict what will happen. The two desk03 entries are separated by desk01. With this input, the counting program now reports desk03 twice with a count of one each time.

That's an excellent check on the migration. Someone who understands both outputs can tell you what each program contributed. Someone following a menu path can make it to the end of the page without spotting the difference.

For the next lesson, save a short list of required packages, the versions you checked, the sample input and the two expected results. Rehearse it on a fresh guest before handing out the worksheet. Keep old configuration files separate until you can explain which setting a particular exercise needs.

[Kali Linux 1.0 announcement](https://www.kali.org/blog/kali-linux-1-0-0-release/) · [Debian package query reference](https://manpages.debian.org/buster/dpkg/dpkg-query.1.en.html)
