---
id: hur-2015-docker-build-context
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Docker
- Builds
description: Find the files Docker sends before the first build step and measure the difference a small .dockerignore makes.
---

# Why Docker sends your database export to build a one-page website

Watch the line just above Step 1 the next time you build an image. If Docker spends most of its time on `Sending build context to Docker daemon`, changing the order of your Dockerfile instructions won't get those minutes back.

In Docker 1.9 the client sends the build directory to the daemon before the daemon starts working through the instructions. That little dot at the end of `docker build .` can include a database export, last night's logs and every photograph you've ever put in the project.

A line such as `COPY index.html /site/` decides what goes into the image. By the time the builder reads it, the rest of the directory has already made the trip.

## Put a spare file beside the page

Use a new empty directory on a development machine with a local Docker daemon. The following Docker 1.9 exercise is illustrative. The image holds a file and has no web server or startup command.

```bash
printf '<h1>Lunch menu</h1>\n' > index.html
printf 'FROM scratch\nCOPY index.html /site/\n' > Dockerfile
mkdir exports
dd if=/dev/zero of=exports/sample.db bs=1M count=8
docker build -t menu-context .
```

Write down the context size. Now exclude just the directory you created.

```bash
printf 'exports/\n' > .dockerignore
docker build -t menu-context .
```

Expect the reported context to shrink by roughly 8 MiB. The second build may also use the cache. Comparing elapsed time alone would give the ignore file credit for both effects.

## An easier rule for a messy project

Imagine a directory containing two years of customer uploads and a small site generator. You could maintain a list of every folder the generator should never see. Or you could put the Dockerfile and the handful of inputs it needs in a separate directory and build that directory.

I'd take the smaller directory. When someone saves a new export beside the project tomorrow, it stays outside the build by default. That matters even more when the daemon runs on another machine.

[Docker 1.9.1 build context and ignore rules](https://github.com/moby/moby/blob/v1.9.1/docs/reference/builder.md#L189)
