---
id: hur-2015-parrot-kali
status: draft
archive_year: 2015
category: Parrot Security OS
labels:
- Parrot Security OS
- Kali Linux
- Virtual machines
description: Test two Linux guests on one classroom PC. Check which work survives a reset, whether the handout is safe and what the next student can see.
---

# Parrot or Kali for a shared workshop? Try the second student test

Meena finishes her Linux workshop at noon. At one o'clock, Arjun sits down at the same PC, opens the editor and sees Meena's report in the recent files list.

Somebody asks if switching from Kali to Parrot would solve it. You can answer that without arguing about the software menus. Find out where the report was saved and what the instructor resets between classes.

I'd use that handover to compare the two systems before choosing a workshop image. It's quite possible for both to pass the technical exercise and for neither setup to be ready for students.

## Set up one short editorial job

On a teaching PC you control, prepare separate disposable virtual machines for Parrot Security OS and Kali Linux. Use the same memory allowance, the same keyboard layout and a clean starting snapshot for each. Keep personal accounts and real student records out of the experiment.

Supply a read-only sample handout. Ask the first user to open it, copy a paragraph into a new document and add a unique phrase such as “green notebook 17”. Save the draft in the guest's home folder. Export a separate copy through the approved submission route.

Before the user leaves, open the submitted copy from the instructor's side. Can you find the phrase? Check the spelling and the last line. A file with the right name and yesterday's text is an easy mistake to miss when everybody is packing up.

## Reset one thing at a time

For the rehearsal, compare an ordinary guest restart with restoring the clean snapshot. Record the results for each image.

| Location | Question for the second session |
|---|---|
| Guest home folder | Is the first user's draft still there? |
| Editor history | Is the filename or a preview visible? |
| Shared host folder | Can another student read the submission? |
| Instructor's copy | Did the finished work survive the reset? |

A restart normally preserves files on a persistent virtual disk. Restoring a snapshot can return that disk to its earlier contents. A folder shared from the host lives outside that disk. The guest can look brand new while last week's reports are still sitting one click away.

Try the same reset with a draft saved only inside the guest. If it disappears and the instructor has no copy, you've just found a procedure that protects privacy by losing the assignment.

## Make the choice on the teaching PC

Kali's 2.0 release offers a lighter Xfce option. That makes it worth a trial on a cramped lab machine. On the Parrot guest, check whether the editor, document viewer and export format your students need are ready under their ordinary account. Give the Kali guest exactly the same task.

If both work, time the handover including the submission check. A two-minute difference across six sessions buys twelve minutes of teaching time. If one setup exposes the previous user's work, fix that before comparing speeds.

For this workshop I'd keep the source handout read-only, collect each report somewhere other students cannot browse and reset the disposable workspace after collection. Give the second student the final vote. They should be able to start the lesson without learning the first student's name.

[Parrot project history](https://parrotsec.org/docs/) · [Kali 2.0 desktop choices](https://www.kali.org/blog/kali-linux-2-0-release/) · [VirtualBox 5.0 manual, snapshots and shared folders](https://download.virtualbox.org/virtualbox/5.0.0/UserManual.pdf)
