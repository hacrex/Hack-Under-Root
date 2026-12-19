---
id: blogger-6941665197273488858
status: published
date: '2014-01-09'
published_at: '2014-01-09T09:36:00.002-08:00'
blogger_post_id: '6941665197273488858'
original_url: https://hackunderroot.blogspot.com/2014/01/virtualization.html
category: Cloud & DevSecOps
---

# Virtualization <V12N>

[Read the original post on Hack Under Root](https://hackunderroot.blogspot.com/2014/01/virtualization.html)

## Archive notes added in 2026

A physical server can spend most of the day waiting for work. Running several guests on it can put that spare capacity to use. Each guest sees virtual devices, while a hypervisor coordinates access to the underlying processor, memory and storage.

## The cost of sharing

Picture a reporting job and an order service sharing one disk. Both guests may show plenty of free memory. When the reporting job reads a large table, orders can still slow down. Compare storage latency on the host with the timing of each job before increasing the memory assigned to either guest. The shared resource is easy to overlook from inside a VM.

*Original author: hacrex*
