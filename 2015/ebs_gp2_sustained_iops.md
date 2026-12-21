---
id: hur-2015-ebs-gp2-sustained-iops
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- AWS
- Storage
description: Size a gp2 volume for repeated database imports by comparing the baseline IOPS with the work arriving in each batch.
---

# Why a five-minute EBS test can mislead you about a nightly import

Your database takes up 60 GB. You give it a 100 GB General Purpose SSD volume on EC2, run a five-minute test and see 1,200 I/O operations per second. The import needs 900. That sounds comfortable.

Now ask a slightly different question. If the import runs for two hours each night, how much of that performance can the volume deliver without dipping into its burst allowance?

For a 100 GB gp2 volume, the baseline works out to 300 IOPS. The extra space you allowed for database growth bought you some performance too. It still leaves a gap of 600 operations every second while the import is running at the proposed rate.

## Put the workload on a clock

These numbers are a sizing exercise. Assume small operations, one volume, steady demand and no other traffic. Use operations reaching the volume, since one database row can produce several writes.

```python
volume_gb = 100
rate = 900
seconds = 2 * 60 * 60
baseline = 3 * volume_gb
print('Baseline IOPS', baseline)
print('Operations requested', rate * seconds)
print('Above baseline', (rate - baseline) * seconds)
```

The job requests 6,480,000 operations. Of those, 4,320,000 sit above the baseline budget for the two hours. That figure tells you how heavily the job leans on bursting. It doesn't tell you what the volume has left when the job starts.

A second run straight after the first is a useful test. A volume that rested all afternoon and one that just finished a full import can give different answers. Keep the input size and instance type constant. Compare completion time, queue length and application latency throughout both runs.

## Would you pay for 200 GB of empty space?

At 300 GB the same sizing rule gives 900 baseline IOPS. That's enough to cover the assumed import rate with no margin for the rest of the application. Compare the cost with a smaller Provisioned IOPS volume, or see whether the job can run more slowly outside office hours.

If the queue stays short while the import slows down, check the database locks and CPU before buying disk performance. A faster volume can't make a transaction release a lock sooner.

[AWS General Purpose SSD performance model](https://aws.amazon.com/blogs/aws/new-ssd-backed-elastic-block-storage/)
