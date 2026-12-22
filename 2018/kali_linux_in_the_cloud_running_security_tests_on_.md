---
id: hur-2018-kali-ec2-storage
status: draft
archive_year: 2018
category: Cloud
labels:
- Cloud
- Kali Linux
- Amazon EC2
- Storage
description: Trace the volumes and snapshots left behind by a stopped EC2 lab. Decide what to keep by testing which parts you can rebuild.
---

# Why your Kali EC2 lab still has a storage bill after you stop it

You used a Kali machine on EC2 for one afternoon. The console says Stopped. A week later the bill still shows storage. Before deleting anything, find the file you would most regret losing.

For an EBS-backed instance, the separation between the machine and its disks is what lets you stop for lunch and pick up where you left off. It's also why stopping the machine leaves a storage charge.

## Draw the lab as three objects

Suppose your private lab has a 20 GiB root volume for the operating system, a 40 GiB data volume for exercise files and a snapshot from Friday. Open the instance's storage details and match each device to its volume ID in the same region. Record which volume holds your notes. A name like `lab-final` tells you very little once a second student has copied the setup.

If you leave both volumes provisioned for half of a 30-day planning month, budget roughly 30 GiB-months of provisioned volume capacity. That is 60 multiplied by one half. Writing only 2 GiB of notes changes neither volume's provisioned size. Price the region and volume type separately and check for other charges such as provisioned performance.

Don't add another 60 GiB automatically for the snapshot. Snapshot storage depends on the blocks saved and shared across snapshots. The billing line for snapshots deserves its own investigation.

## A rehearsal before the last shutdown

Take a new disposable machine in an isolated lab and recover the exercise notes from your approved backup. Open one report and the input it references. If the report loads but points at a missing file under a home directory, your supposed data volume held only half the work.

Once recovery works, check the delete-on-termination flag on **each** attached volume before deciding what can go. Terminating an instance can discard the root disk and leave a second disk charging independently. Stopping preserves both.

For a repeat class, keep a short rebuild recipe, a tested copy of the exercise files and a named owner for retained snapshots. A student who needs their desktop again tomorrow may prefer to pay for the disks. A class that meets once a quarter has a different calculation.

[Kali's EC2 image](https://www.kali.org/blog/kali-linux-amazon-ec2-ami/) · [EC2 instance lifecycle](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) · [EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html)
