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

## Follow one file from your laptop to the image

Say the site directory looks like this. You're sitting in menu when you type the build command.

```text
menu/
    Dockerfile
    index.html
    exports/
        orders.sql
    photos/
        counter.jpg
```

The client walks down from menu and prepares the files for the daemon. If the daemon is local, the data still has to be read and passed across. If it's running on a separate build machine, orders.sql can travel over the network even though nothing in the finished page refers to orders.

There are two useful questions to ask about each file. Does the builder receive it? Does the resulting image contain it? Before any exclusions, here's how the answers look for the single COPY instruction above.

| File | Sent to daemon | Copied into image |
|---|---|---|
| index.html | Yes | Yes |
| exports/orders.sql | Yes | No |
| photos/counter.jpg | Yes | No |

An inspection of the final image can therefore give you a perfectly clean result and still miss a problem with what left your laptop. Use a made-up file for the exercise. Real customer records have no place in a build test.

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

## When the smaller build breaks

Suppose you now add a photograph of the lunch counter to the home page. You put the JPEG into photos, add a COPY instruction for it, and Docker complains that it can't find a file you can plainly see.

Check where the build command ends. Running `docker build menu` from the parent directory makes menu the root of the context. A source path starting with `menu/photos` then asks for a second menu directory inside the first. Next check the ignore file in that root. Once the client leaves a file out, the daemon can't recover it by changing the destination on a COPY line.

If you use exceptions, order matters. With these rules, the README is the one Markdown file that remains available at the root.

```text
*.md
!README.md
```

Reverse the lines and the broader rule wins. A long list of exceptions is usually a sign that the directory contains several projects with different needs.

## An easier rule for a messy project

Imagine a directory containing two years of customer uploads and a small site generator. You could maintain a list of every folder the generator should never see. Or you could put the Dockerfile and the handful of inputs it needs in a separate directory and build that directory.

I'd take the smaller directory. When someone saves a new export beside the project tomorrow, it stays outside the build by default. That matters even more when the daemon runs on another machine.

[Docker 1.9.1 build context and ignore rules](https://github.com/moby/moby/blob/v1.9.1/docs/reference/builder.md#L189)
