---
id: hur-2016-ubuntu-two-copies
status: draft
archive_year: 2016
category: Ubuntu 16.04
labels:
- Ubuntu 16.04
- Snaps
- Package management
description: Trace a launcher and a shell command to the installed application on Ubuntu 16.04. Separate a deb version, a snap revision and a running process.
---

# Ubuntu 16.04 updated the application. Why does the old version still open?

The help desk has an interesting pair of screenshots. One shows a successful update. The other shows the old version of the same application, opened five minutes later.

On Ubuntu 16.04 LTS, ask the person who sent them to show you exactly how they opened the program. Did they click the icon they've used for two years, or type the command printed on the new download page?

Ubuntu now supports snaps alongside its traditional deb packages. If the publisher supplies both and the packages can coexist, you may have two perfectly good installations. Updating one leaves the other with a story of its own.

## Start with a name the computer understands

Suppose a fictional drawing program called Sketchpad has a distribution package and a snap. The two launchers both say Sketchpad. In our example the older deb supplies a command in /usr/bin and the newer snap exposes one under /snap/bin.

Open an ordinary Bash terminal. Replace sketchpad with the actual command name for a program you use. The lines below are inventory checks for a machine with snap support. The example application is invented.

```bash
type -a sketchpad
dpkg-query -S /usr/bin/sketchpad
snap list
```

The first command asks Bash to show how it can resolve the name. If an alias appears first, read it before deciding which executable runs. The second asks the Debian package database who owns a particular pathname. Change the path to match the file you're checking. The third lists installed snaps.

A failed ownership query for the example path could mean the file has another name or lives elsewhere. It doesn't establish that the snap owns it. Follow the actual path and keep the package name separate from the command name.

## Read the two sets of numbers

Imagine the distribution copy reports version 1.8. The snap listing shows version 2.0 and revision 14. Revision 14 identifies a particular build in the snap system. Comparing 14 with 1.8 won't tell you which program has the newer drawing tools.

Suppose Bash resolves the name to the distribution copy first. Opening version 1.8 is exactly what you'd expect. If the menu icon opens 2.0, check the launcher's Exec entry. It may specify a path or a different command without ever asking your interactive shell.

There's one more possibility. Some applications pass a request to an instance that's already running. Save your work, close the application completely and try the intended launcher again. If the version changes only then, the old process explains at least part of the mystery.

## Use a drawing you can afford to lose

Before removing either installation, make a disposable drawing and save a copy. Try opening it through each launcher. Check where each copy looks for preferences, templates and saved files. A different set of recent documents can make a perfectly intact drawing look lost.

If the office needs one particular build, write the launch method beside the package source in the support notes. Give the user a clearly labelled shortcut and test it from their own account. That's the version check worth putting in the closing screenshot.

[Ubuntu on snaps alongside deb packages](https://ubuntu.com/blog/snaps-for-classic-ubuntu) · [Snap commands in December 2016](https://ubuntu.com/blog/snapd-2-18-the-snap-command-strikes-back) · [Desktop entry Exec field](https://specifications.freedesktop.org/desktop-entry-spec/latest/exec-variables.html)
