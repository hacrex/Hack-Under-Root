---
id: hur-2018-arch-build-dependencies
status: draft
archive_year: 2018
category: Arch Linux
labels:
- Arch Linux
- Packaging
- Builds
description: Trace a missing build tool from a failed Arch package to its PKGBUILD and check whether it belongs on the build machine or the user's system.
---

# Why an Arch package builds on your laptop and fails in a clean chroot

The first useful line in a failed package build might be twenty lines above the red error at the bottom. Suppose it reads `asciidoc: command not found`. The compiler finished. Your binary exists. Why did the package fail?

The build also promised to install a manual page. On your Arch laptop, a tool you installed for another project quietly kept that promise. A clean build environment has just told you something useful about your package.

## Find out who supplied the missing command

On the machine where the build succeeds, try these Bash commands for this example.

```bash
type -a asciidoc
pacman -Qo /usr/bin/asciidoc
```

The first shows what the shell can run. The second asks the local package database who owns that particular file. If your shell lists a private copy first, check what it does before crediting the packaged version with a successful build. If neither tool finds it, check whether the laptop reused an old manual page and skipped the recipe entirely.

## Which machine needs AsciiDoc?

Imagine the source includes a text manual. The build runs AsciiDoc, installs the finished page and ships only the result. Add the package supplying the converter to `makedepends` in the PKGBUILD. Keep the other entries. A reader opening the completed page has no use for a document converter.

Now change the application. It lets readers import their own documents and calls AsciiDoc every time they open one. If that is a required feature, list the converter in `depends`. A successful package build alone would miss that mistake.

## Give the package two chances to fail

Use Arch's devtools with a freshly prepared build chroot, a separate filesystem containing the standard build tools and declared dependencies. Start from a fresh source tree. Check the log for the actual conversion and inspect the package for the manual page.

Then install it in a disposable user environment without your development tools. Open the manual and try the import feature if it exists. The second environment answers the question your laptop is particularly bad at answering. What does a reader actually have to install?

[Arch package dependency fields](https://man.archlinux.org/man/PKGBUILD.5.en) · [Building in a chroot](https://man.archlinux.org/man/extra/devtools/makechrootpkg.1.en) · [Pacman queries](https://man.archlinux.org/man/pacman.8)
