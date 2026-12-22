---
id: hur-2017-arch-path
status: draft
archive_year: 2017
category: Arch Linux
labels:
- Arch Linux
- Bash
- Package management
description: Follow a command from Bash to the file on disk. Find a local copy that takes precedence over an updated Arch package and test the repair.
---

# Which copy of a tool does your Arch Linux lab actually run?

You updated the lab machine before the workshop. Pacman shows the new package. The instructor opens a terminal, runs the program and gets the old output again.

Before reinstalling anything, ask the instructor to run the command from their own account. On a customised Arch desktop, the package manager and the person at the keyboard may be talking about two different files.

## Give the problem two names and one keyboard

An instructor often keeps a personal directory of small utilities. Put that directory near the beginning of the shell's search path and a locally written helper can take precedence over a packaged program with the same name. This can be quite deliberate. It's easy to forget six months later.

Try the following in Bash in a new, empty directory as an ordinary user. You'll make two harmless programs called labnote. Everything that changes the search path happens inside the parentheses.

```bash
mkdir personal packaged
printf '#!/bin/sh\necho classroom-copy\n' > personal/labnote
printf '#!/bin/sh\necho package-copy\n' > packaged/labnote
chmod u+x personal/labnote packaged/labnote
(
  PATH="$PWD/personal:$PWD/packaged:$PATH"
  type -a labnote
  labnote
  "$PWD/packaged/labnote"
)
```

Look for two paths followed by `classroom-copy` and `package-copy`. Typing the short name lets the shell choose. Giving the complete path takes that choice away. Reverse the order of the first two directories and repeat the part inside parentheses. Now you should get the package message twice.

Suppose instead that the first answer from type describes an alias or a function. Read that definition before deciding to rearrange directories. An alias can supply extra options to the correct executable and still change a whole class's results.

## Ask a narrower question of pacman

On an Arch installation, these are read-only examples for the standard sort program.

```bash
type -a sort
pacman -Qo /usr/bin/sort
pacman -Q coreutils
```

Normally the second line identifies coreutils as the owner of that pathname. The last line reports the package version. Neither command inspects the first entry in a particular student's search path.

If a local copy appears first, ask why it exists. It might be a wrapper that selects a particular language setting because the worksheet depends on a specific sort order. Removing it might fix the version display and break tomorrow's lesson. Compare a small, known input under both commands before changing the setup.

## Leave the next student a clean starting point

For a shared machine I'd give the wrapper a name that describes its job, such as `sort-class-list`. Keep personal tools out of the system package directories and avoid putting a directory other students can write to ahead of trusted programs.

Finally, sign in as a new student. Try the exercise from a folder that contains only the supplied data. If the lesson depends on a helper hidden in the instructor's account, that's the part of your custom distribution you forgot to distribute.

[Bash command lookup](https://man7.org/linux/man-pages/man1/bash.1.html) · [Pacman query options](https://man.archlinux.org/man/pacman.8)
