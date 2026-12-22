---
id: hur-2020-sqs-batch-retries
status: draft
archive_year: 2020
category: AWS Lambda
labels:
- AWS Lambda
- Amazon SQS
- Serverless
description: Follow a ten-record Lambda batch through a failed invocation. Work out why valid messages can repeat and what to check before replaying a queue.
---

# How one bad SQS message sends nine good ones back to Lambda

A dead-letter queue contains nine perfectly readable delivery notices and one broken message. The warehouse has already printed several of the labels. Why did those nine end up next to the broken one?

Look at the unit of success. Your code works through individual notices. The SQS integration sees the result of the whole Lambda invocation.

## One batch, ten different outcomes

Consider a standard queue and a batch of ten invented records. The function processes them in order. It saves labels for records one through nine, then fails while reading an invalid date in record ten.

Lambda's poller received the messages before calling the function. SQS temporarily hides those messages from other consumers. When the invocation fails, the batch hasn't completed successfully. After the visibility timeout, messages can become available again.

The next delivery may group them differently. If the same ten travel together three times and the bad record stays last, your function can attempt 27 valid writes for nine orders. If it comes first, the valid records may never reach the label code at all. SQS receive counts alone can't tell you which happened.

## Look in the warehouse before replaying the queue

Give a label a stable business identity, for example order 391, parcel 2, revision 1. Store the completed result so a repeat request can return the existing label. If a separate printer service accepts the job, check whether it also recognises repeats. A database entry and a physical print are two separate events.

In a test queue, replace the printer with a recording stub. Send two good notices and one malformed one. Compare the message receive counts with the unique label identities recorded by the stub. Force a failure after saving a result as well as before it. The two cases exercise different gaps.

For a persistent malformed record, check the source queue's redrive policy and inspect the dead-letter queue. Reducing the batch size can limit how many neighbours share a failure, at the cost of more invocations. Check visibility against the real processing time too. A timeout that expires during healthy processing can invite a second worker to begin early.

Repair the input and reconcile completed work before replay. Otherwise the quickest sign of a successful recovery may be a pile of duplicate labels.

[AWS SQS event source announcement](https://aws.amazon.com/blogs/aws/aws-lambda-adds-amazon-simple-queue-service-to-supported-event-sources/) · [AWS dead-letter queue replay](https://aws.amazon.com/blogs/compute/using-amazon-sqs-dead-letter-queues-to-replay-messages/)
