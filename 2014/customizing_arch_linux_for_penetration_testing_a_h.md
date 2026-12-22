---
id: hur-2014-arch-explicit
status: draft
archive_year: 2014
category: Arch Linux
labels:
- Arch Linux
- pacman
- Lab setup
description: Build a short list of Arch packages you chose, account for dependencies and find out why a second lab machine still behaves differently.
---

# What belongs on a small Arch Linux lab machine?

A student asks for the list of programs needed for tomorrow's security practical. You run `pacman -Q` on the Arch machine in the lab. Several hundred lines later you have a fairly good description of that machine and a very poor answer to the question.

Start with the packages you chose to install. Then sit down at a second machine and try to finish the exercise with the instructions you're about to hand out. That second step is where a surprising amount of the work turns up.

## Ask pacman three different questions

On an Arch installation you maintain, open a terminal as an ordinary user. These queries read the local package database. They don't refresh it or change a package.

```bash
pacman -Q
pacman -Qe
pacman -Qeq
```

The first query prints installed package names and versions. The second keeps those marked as explicitly installed. Adding the quiet option in the last line gives you just their names, handy for comparing two machines.

Imagine you installed an editor that needed a library. On a clean machine pacman brought in both packages. You'll see two entries in the full inventory and ordinarily just the editor in the explicit list. The library still has to be there for the program to work.

Now suppose you had installed the same library yourself last week for a programming exercise. It can appear in both lists. A package can be required by something else and still have an explicit installation record. That's why counting entries in the shorter list makes such a poor measure of how much disk space you'll save.

## Where did that command come from?

Say the practical involves examining a copy of a web server log. The worksheet assumes everyone can open a compressed file with `gzip`. Someone at the back gets “command not found”.

```bash
type gzip
pacman -Qo /usr/bin/gzip
pacman -Qi gzip
```

Run the first two on the working computer. The shell tells you what typing the name actually does. The package manager tells you who owns that particular file. If the first result names an alias or a different directory, follow that lead before you copy the package name into your notes. The last query gives details of the installed package, including the reason for installation.

On the student's computer, an installed package and a missing command can coexist. If the executable works by its full path, check the shell's search path. Installing another copy would only make the next class harder to explain.

## Keep two lists in the lab book

I'd give the class a small worksheet with each required program, the job it does and one result to look for. For this exercise a student should be able to read the sample log without modifying the compressed original and identify the first entry. Supply a made-up log with an answer you know.

Keep the longer package inventory with the teaching machine's notes. If a later update changes the output, you'll want the old version numbers. A list of names alone can't reconstruct yesterday's Arch installation. Save a known working guest image separately if the class depends on that exact setup.

One last test. Sign in with a fresh student account. If the worksheet fails only there, look in the instructor's home directory for shortcuts and personal configuration. Those don't turn up in either package list.

[Pacman query options](https://man.archlinux.org/man/pacman.8) · [Arch discussion of installation reasons](https://bbs.archlinux.org/viewtopic.php?pid=729164)
