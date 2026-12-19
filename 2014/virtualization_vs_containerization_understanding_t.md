---
id: blogger-4441549364798428895
status: published
date: '2014-09-14'
published_at: '2014-09-14T10:10:00.001-07:00'
blogger_post_id: '4441549364798428895'
original_url: https://hackunderroot.blogspot.com/2014/09/virtualization-vs-containerization.html
category: Cloud & DevSecOps
---

# Virtualization vs Containerization: Understanding the Key Differences

[Read the original post on Hack Under Root](https://hackunderroot.blogspot.com/2014/09/virtualization-vs-containerization.html)

## Archive notes added in 2026

A team needs to run an old accounting application and a new web service on the same server. The accounting software depends on a particular guest operating system. A virtual machine gives it that environment. The web service can share the host kernel and ship its libraries in a container image.

## Test the recovery path

Before deciding, try moving both workloads to a spare host. Time the boot, restore the application data and check a saved transaction. A tiny container image can still take hours to recover if its database is large. Keep the application package and the data recovery plan together.

*Original author: hacrex*
