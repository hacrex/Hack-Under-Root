---
id: hur-2013-cloud-payroll-recovery
status: draft
archive_year: 2013
category: Cloud
labels:
- Cloud
- Amazon S3
- Backups
description: Follow a payroll export through a mistaken overwrite and deletion. Find out what S3 versioning saves and what your accounts team still has to check.
---

# Who can recover a payroll file after a bad cloud upload?

At 4:10 on Friday, accounts sends a payroll export to the company's online storage. At 4:15 somebody runs the export again with the branch office left out. Same filename. Same green message saying the upload succeeded.

At 4:20 the accountant opens the file and finds 87 names where there ought to be 112.

The storage service has done exactly what the second upload asked. The question worth putting to your cloud provider is whether you can still ask for the file from 4:10. The question for your own team is how you'll recognise it.

## One name can point to several versions

Take an Amazon S3 bucket with versioning enabled before either upload. An object has a key, the name your application uses to find it. With versioning enabled, S3 can keep successive versions under that one key. Each has its own version identifier.

Use a harmless test file and imagine the following sequence. A and B stand in for the longer identifiers returned by the service.

| Time | Operation on payroll.csv | Ordinary read by name |
|---|---|---|
| 4:10 | Write A with 112 rows | A |
| 4:15 | Write B with 87 rows | B |
| 4:22 | Delete by name without specifying a version | File appears missing |

That last row surprises people. An ordinary delete in this versioned bucket leaves a delete marker as the current version. Someone asking for the latest object sees a missing file. Someone authorised to retrieve the earlier version can still ask for A by its identifier.

There's a trap in simply removing the marker. The version immediately underneath it is B. You've made the file visible again and brought back the wrong payroll.

## Practise a recovery that leaves the evidence alone

For a rehearsal, use a private test bucket and three invented employee numbers. Give the first export numbers 101, 102 and 103. Leave 103 out of the second one. Keep the version identifiers with the export log, along with the expected count and a harmless control total.

Have a colleague who would actually cover a Friday absence retrieve the first version into a separate working location. Leave the current object alone during the check. Ask the colleague to identify the missing number and explain which record of the export told them it belonged there.

Now change the example. Put 103 back, but duplicate 102 in place of 101. The row count passes. A comparison against the expected employee list fails. That's why the storage administrator and the payroll clerk have different jobs in a restore.

## Which part of this arrangement are you renting?

On a rented virtual server, somebody on your side still has to arrange copies of the export and test how to recover them. In the S3 example you choose the bucket settings and who can retrieve older versions. If you pay for a hosted payroll application, you might never see a bucket. Ask the supplier to demonstrate a restore of a single export without rolling back everybody's later work.

Write down the answer while you still have time to change the arrangement. Include the name of the person who can authorise recovery, where the restored copy will go, and who can release it for payment.

Versioning has a cost. Repeated full exports keep consuming storage. A user with permission to remove specific versions can also permanently remove the copy you're counting on. Limit that permission, agree how long the records must be retained and keep a separately protected recovery copy where the risk justifies it.

For Friday's problem, the useful answer is quite specific. Accounts can retrieve the 4:10 version, verify all 112 intended records and prepare a fresh authorised export before the bank's cutoff. If you haven't rehearsed that last part, you still don't know whether you'll make the payment run.

[AWS introduction to S3 object versioning](https://aws.amazon.com/blogs/aws/amazon-s3-enhancement-versioning/)
