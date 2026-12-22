---
id: hur-2019-fuchsia-zircon-handles
status: draft
archive_year: 2019
category: Operating systems
labels:
- Operating systems
- Fuchsia
- Zircon
description: Follow a Zircon handle from an editor to a preview process. See why read access, a frozen snapshot and revocation are three different promises.
---

# In Fuchsia, what can a preview window do with your document?

You type a new sentence into an editor. The preview window updates. If the preview only has read access, how did it get the new sentence?

Read access limits what the preview can do to an object. It says very little about what the editor can still do to that same object. Fuchsia's Zircon kernel makes the distinction particularly easy to see.

## One object, two handles

Imagine an editor keeping a page in a virtual memory object, or VMO. Think of it as a collection of bytes managed by the kernel. The editor holds a handle, a reference in its process that comes with specific rights.

Suppose the handle permits reading, writing, duplication and transfer. The editor can duplicate it with a smaller set of rights and send the duplicate through a channel to the preview. For this sketch the preview reads bytes using the VMO read operation. The duplicate needs read access and the right to be transferred. Leave out write access.

The receiving process gets a handle in its own handle table. Printing the editor's handle number in a message would merely send an integer. The kernel-mediated transfer is what gives the receiver a reference.

## Change one word

The editor writes `draft` at the start of the page. The preview reads those five bytes. Now the editor replaces them with `final` and signals that the update is complete. A fresh read through the preview's restricted handle can return `final`. The duplicate still refers to the same underlying object.

What if the application promised to show the exact page sent to the printer? Take a stable copy while the editor coordinates writes and give the preview access to that separate object. The extra copy costs time and memory but gives the reader a fixed version to check.

Closing the editor's original handle introduces another surprise. A duplicate already held by the preview can keep the object alive. For a design that must decide permission separately on every request, keep the object behind a service and return just the requested result. Even then, bytes the preview has already received are its own copy.

[Zircon handle duplication](https://fuchsia.dev/reference/syscalls/handle_duplicate) · [Handle rights](https://fuchsia.dev/fuchsia-src/concepts/kernel/rights) · [Reading a VMO](https://fuchsia.dev/reference/syscalls/vmo_read)
