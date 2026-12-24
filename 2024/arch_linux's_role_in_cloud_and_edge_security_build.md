---
id: hur-2024-archiso-clean-room
status: draft
archive_year: 2024
category: Arch Linux
labels:
- Arch Linux
- Archiso
- Release Engineering
description: Trace one harmless marker from an archiso profile to a booted image and check whether private workstation files can travel with it.
---

# What did you accidentally pack into the Arch Linux live image?

A portable Linux image for field engineers needs a browser, a serial terminal and a few manuals. Copying the maintainer's home directory into the build profile saves an hour of setup. It can also distribute the maintainer's session files to every USB stick.

Build from a small list of required files. Then test what crosses the boundary with a marker that has no value outside the exercise.

## Follow one file through archiso

On a disposable Arch builder with archiso installed, copy the supplied `releng` profile to a fresh working directory. Inspect the package list and the `airootfs` tree. Files placed in that tree can become part of the live root filesystem.

Run these example commands from the parent of your own profile copy. Use the normal privileged image build process only after reviewing the profile and build hooks.

```bash
mkdir -p profile/airootfs/etc
printf 'field-test-27\n' > profile/airootfs/etc/field-marker
sudo mkarchiso -v -w work -o out profile
```

Boot the resulting image in an isolated virtual machine and read `/etc/field-marker`. Seeing the marker confirms the path. Now imagine it was a saved wireless connection or a private configuration copied along with a dotfiles folder.

## Check the release from a clean build

Remove the harmless marker from the profile, build using new work and output directories and boot the second image without a persistent overlay. If the file survives, confirm which ISO the VM mounted and inspect any build step that recreates it.

Inventory the installed files against the approved list. Check default user directories, shell history and service configuration. Provision device-specific access separately after deployment. If a real credential has already travelled in an image, retire it through the owner's revocation process. Deleting it from the next build won't recall yesterday's copies.

[Archiso build options](https://man.archlinux.org/man/extra/archiso/mkarchiso.1.en) · [Archiso profiles](https://wiki.archlinux.org/title/Archiso)
