---
id: hur-2021-kali-parrot-live-usb
status: draft
archive_year: 2021
category: Linux
labels:
- Linux
- Kali Linux
- Parrot OS
- Live USB
description: Compare Kali and Parrot live sessions on the machines your class will use. Test what survives a restart and what the next student can see.
---

# Kali or Parrot for a shared lab? Test the second boot

A student spends an hour writing up an exercise. The laptop restarts and the report vanishes. At the next desk, a student opens the editor and finds somebody else's notes.

For a classroom, both outcomes can be a mistake. Decide whether the USB drive travels with the student or stays with the desk. That decision will narrow the choice between live images faster than counting their menu entries.

## Put the same short exercise on both desktops

Use two prepared USB drives, one with a verified Kali live image and one with a verified Parrot live image. Try both on the same spare laptop. Choose an ordinary live session on the first pass and keep the internal drive unmounted. Use invented text throughout. Start with a drive and account where the sample file does not exist.

Open the terminal, check the keyboard layout and run these commands.

```bash
mkdir -p "$HOME/class-check"
printf 'desk-07 first boot\n' > "$HOME/class-check/note"
findmnt -T "$HOME/class-check"
```

The last command shows the filesystem covering the working directory. A live environment can combine a read-only image with a writable layer. When you save a note, the desktop can read it straight back from that layer. The interesting question is where the layer lives after shutdown.

Close the editor, shut down cleanly and boot the same entry again. Look for the file before creating another one. With an ordinary temporary session, expect it to be gone. If it survives, inspect the selected boot entry and mount details. A home folder on a separate disk would change the result too.

## The second boot is where the setup differs

Kali documents a persistence partition and a corresponding live boot option. Parrot documents a persistent live workflow using mkusb. Follow the instructions for the actual image you selected on a dedicated spare drive. Preparing boot media can erase its contents.

For a personal drive, repeat the exercise with persistence enabled. Open the file, edit it, reboot and check the edit. If the original survives but the edit disappears, make sure both boots used the same persistence option.

For a shared drive, I'd choose a temporary session with an explicit export step. Ask students to reopen the exported report from their own storage before shutdown. Then check the next session for recent files as well as the note itself. A clean desktop is a poor substitute for that test.

[Kali live USB persistence](https://www.kali.org/docs/usb/usb-persistence/) · [Parrot persistent live media](https://www.parrotsec.org/docs/usb/persistent-usb/)
