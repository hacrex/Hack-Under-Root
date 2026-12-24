---
id: hur-2022-futex-waitv-queues
status: draft
archive_year: 2022
category: Linux
labels:
- Linux
- Kernel
- Concurrency
description: Trace a two-worker race to see what the index returned by futex_waitv actually guarantees and when a worker must retry.
---

# Linux 5.16 futex_waitv and the job that disappears after a wake-up

Two workers sleep until an order arrives or the service asks them to stop. An order lands, a worker wakes and the queue is empty. Did Linux lose the order?

It's entirely possible that the other worker is already packing it. The new `futex_waitv` system call in Linux 5.16 lets a thread wait on several futex words at once. A successful return identifies an entry in that wait vector. It doesn't reserve an item for the thread.

## Follow one delivery through the queue

Imagine a runtime using two aligned 32-bit words. Entry zero holds a work sequence number. Entry one signals shutdown. A worker inspects the protected state, sees an empty queue and records sequence 41 and shutdown zero before releasing the lock.

The producer appends an order, advances the sequence to 42 under the lock and wakes waiters. Here are two ways the consumer can reach the next line of code.

- If the producer wins the race before the consumer sleeps, the expected value 41 no longer matches. The wait can fail with `EAGAIN`. Recheck the queue immediately.
- If the consumer is asleep, it can wake with index zero. Before it reacquires the queue lock a second worker takes the order. The queue really is empty again.

Both paths lead back to the same state check. Keep the predicate, sequence snapshot and queue changes under a consistent synchronization scheme. Merely waking a thread provides no queue ownership protocol.

## Make shutdown a deliberate choice

Now let the stop flag change while one order remains. A drain-on-stop worker can take the order. A service that promises immediate cancellation needs a different branch. Choosing by the returned index would make that business rule depend on scheduling.

For a runtime test, pause the first consumer before reacquiring its lock. Let the second take the only item, then release the first. Check for exactly one completion and a clean exit when shutdown arrives. For ordinary application code a condition variable and a predicate loop may already cover the whole job.

[Linux 5.16 futex_waitv selftest](https://raw.githubusercontent.com/torvalds/linux/v5.16/tools/testing/selftests/futex/functional/futex_waitv.c)
