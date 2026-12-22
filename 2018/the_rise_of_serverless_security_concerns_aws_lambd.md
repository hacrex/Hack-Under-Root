---
id: hur-2018-lambda-retry-receipt
status: draft
archive_year: 2018
category: AWS Lambda
labels:
- AWS Lambda
- Serverless
- Queues
description: Trace an asynchronous retry through a receipt service. Find the point where a timeout turns a successful send into a duplicate.
---

# Why one Lambda event can send two receipts

The customer has two receipts. Your order table contains one payment. The Lambda log shows a timeout followed by a success. Which record is wrong?

Possibly none of them. A timeout tells the caller that it stopped waiting. The mail service may already have accepted the first message.

## Follow order 418 through the gap

Consider a shop that invokes Lambda asynchronously after accepting an order. In this example, the function asks a mail provider to send a receipt. The provider accepts the request, then the response stalls. The function times out before recording the provider's message ID.

Lambda can retry a failed asynchronous invocation. The next attempt reads the order, sees no message ID and sends a second receipt. Both attempts followed the programmer's instructions exactly.

It sounds easy to swap the writes. Mark the receipt sent before calling the provider and the duplicate goes away. Now pause the function just after that write. The next attempt skips an email that nobody ever sent.

## Give the provider a name for the operation

If the mail API supports idempotency, choose a stable key for the business action. For the example, use `order-418-receipt-1` on every attempt. A provider that remembers that key can recognise the repeat and return the original result. Check how long it remembers keys. An operator replaying a failed order next week may be outside that interval.

A fresh function request ID would defeat the design. A corrected receipt, on the other hand, deserves a deliberate second revision so the provider can accept it.

Without that facility, keep a durable record of pending sends and a way to reconcile uncertain outcomes against the provider's history. If the provider cannot answer, decide whether a delayed receipt or an occasional duplicate costs more. A money transfer would deserve a very different decision.

## Test the awkward failure

Use a fake mail sink that records the order key, accepts the first request and withholds the reply. Repeat the event. Count accepted messages at the sink, then check the order record. You want one message and a traceable result.

A dead-letter queue helps investigate events that exhaust retries. Here the second invocation succeeded, so that queue can be empty while the customer reads both emails.

[AWS Lambda dead-letter queues and asynchronous failures](https://aws.amazon.com/blogs/compute/robust-serverless-application-design-with-aws-lambda-dlq/)
