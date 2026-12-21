---
id: hur-2013-kali-live-lab
status: draft
archive_year: 2013
category: Linux
labels:
- Linux
- Kali Linux
- Virtualization
description: Choose between a live USB and a virtual disk for a Kali Linux lab. Test where your notes go before trusting either with a week's work.
---

# Kali Linux for your first lab — what survives a reboot?

The first file I'd put on a Kali Linux machine is a note saying what I plan to do tomorrow. Then I'd turn the machine off.

If the note is gone when I switch it on again, I've learned something rather useful before spending three hours on a lab report.

Kali is the Debian-based successor to BackTrack. You can try the distribution from live media or install it on a disk, including a virtual one. Both can give you the same desktop. Where they put your changes makes quite a difference once you leave the classroom.

## The USB stick is still plugged in. Where did the file go?

Imagine starting a PC from an ordinary live image, without persistence. The image supplies a starting filesystem. While the system runs, a writable layer lets you create a directory, change a setting or save a text file. Opening the file again proves the running system can find it. That writable layer can live in memory.

Shut down and the memory goes away. Boot the same stick and you're back to the starting image. The stick did its job perfectly.

There's a useful distinction here. A live session can also write to a separate mounted drive. That file belongs to the other drive. Starting a fresh session doesn't undo what you wrote there. For the same reason, don't assume that a live boot protects an attached computer's disks from changes.

## Try it with a disposable note

Use a spare lab machine you have permission to use. Leave personal drives disconnected. In a terminal, check that the example directory doesn't already exist, then run these commands once.

```bash
mkdir "$HOME/kali-notes-test" &&
  printf 'Next class: check the disk\n' > "$HOME/kali-notes-test/plan"
cat "$HOME/kali-notes-test/plan"
df -h "$HOME/kali-notes-test"
```

Read the line from df. The filesystem and mount point tell you which mounted filesystem contains the note. A live system may show a layered root filesystem there. That alone won't tell you whether its changes survive power loss.

Shut down normally. Start the machine from the same media with the same boot choice and sign in as the same user. Run **only the last two commands**. Repeating the first two would quietly recreate the evidence you're looking for.

If the file is missing, check that you're in the same home directory before drawing a conclusion. If it survives, write a different line and try again. You want to know that your changes persist, rather than finding a file that happened to exist in the original image.

## A virtual machine has two places to boot from

A VM with an empty virtual hard disk and a live disc in its virtual drive is still a live session. Giving it twenty gigabytes of disk space doesn't install Linux. To keep a working system, install onto the disposable virtual disk and boot from that disk after removing the installation media.

For a weekly class, I'd keep a clean VM snapshot for repeating exercises and a separate copy of the report outside the guest. Restoring a snapshot also restores the guest files to their earlier state. That's convenient for undoing a configuration exercise and painful if your only copy of the report was on the same disk.

For a one-hour introduction, an ordinary live session is simpler. Save a copy of your work on a separate permitted device, unmount it cleanly and open the copy on another machine before you leave. The most convincing part of the test is seeing tomorrow's note with yesterday's machine switched off.

[Kali Linux 1.0 release announcement](https://www.kali.org/blog/kali-linux-1-0-0-release/) · [Debian Live manual](https://live-team.pages.debian.net/live-manual/html/live-manual/customizing-run-time-behaviours.en.html)
