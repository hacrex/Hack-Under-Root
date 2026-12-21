---
id: hur-2014-swift-storage-policies
status: draft
archive_year: 2014
category: OpenStack
labels:
- OpenStack
- Swift
- Storage
description: Follow a Swift container through a storage policy change and plan a small migration that catches missing or overwritten objects.
---

# Moving from Icehouse to Juno — why your Swift files stayed on the old disks

The storage team adds a pool of fast disks to the OpenStack cloud. You put a fresh catalogue photograph into the same Swift container you've used all year. It lands on the old pool.

Before you lodge a ticket about the new disks, find out when the container was created. In Swift 2.0 the storage policy belongs to the container. A change to the default can give tomorrow's containers a different home while leaving today's uploads to an old container exactly where they were.

It's an easy detail to miss if you're moving from an Icehouse installation to Juno and most of your upgrade checklist is about the servers.

## Three names that sound more physical than they are

Take an application that stores product pictures. It uses an account for the shop, a container called catalogue and an object called kettle.jpg. The application can retrieve the photograph by that combination of names. It doesn't have to know which cabinet holds the bytes.

Swift uses a placement map called a ring to work out which devices should hold data. With storage policies an operator can maintain more than one object ring. One might include ordinary disks across several machines. Another could use only solid-state drives.

A policy name such as fast is a name chosen by the operator. Ask what devices and replica arrangement it actually represents. Giving an existing pool a grander name won't shorten a read.

## Put two containers side by side

Suppose catalogue already uses the original policy. The operator defines a second policy called fast and makes it the default for newly created containers. Assume the new policy is available throughout the cluster.

| Action | Expected policy |
|---|---|
| Upload a new photograph to catalogue | Original |
| Replace kettle.jpg in catalogue | Original |
| Create spring without naming a policy | Fast |
| Create archive using the original policy explicitly | Original |

During container creation, a client can supply the `X-Storage-Policy` header. Once the container exists, setting a different policy on a later object upload won't move it. Ask for the container's headers and inspect the assigned policy before interpreting a timing test.

There are two separate decisions here. Policy zero gives existing data a home when a deployment introduces policies. The default determines what happens on a new container request that leaves the choice open. They can start out equal and later diverge.

## Rehearse with the kettle before copying the shop

Create a separate test container under the intended policy. Copy a few ordinary photographs, including one with a recognisable description in its metadata. Retrieve them through the path your application will use. Compare the bytes, content types and metadata the application actually depends on. A photograph can survive intact and still arrive at the browser with an unexpected content type.

Now change the source photograph while your test copy is under way. Which version appears at the destination? If the answer depends on the order of two requests, plan for that race before copying the entire collection.

For a small shop you might pause uploads, reconcile changed and missing names, verify the final set and then switch the application to the new container. Keep the old one available until you've checked reads from the website and writes from the stockroom.

One last decision deserves a line in the change plan. If you switch back after the stockroom has uploaded ten new photographs, where will those ten go? A rollback that restores the old catalogue without carrying those changes back leaves somebody hunting for a kettle again.

[Swift 2.0 release](https://www.openstack.org/blog/openstack-swift-2-0-released-and-storage-policies-have-arrived/) · [Swift 2.2.0 storage policies](https://github.com/openstack/swift/blob/2.2.0/doc/source/overview_policies.rst)
