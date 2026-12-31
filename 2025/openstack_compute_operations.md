---
id: hur-2025-openstack-compute-operations
status: draft
category: Virtualization
archive_year: 2025
labels:
- OpenStack
- Nova
- Cloud Operations
description: Trace a Nova resize through the guest, network and volumes. Decide when to confirm a change and when the original server still matters.
---

# OpenStack resize stuck at VERIFY_RESIZE? Check the guest before confirming

The dashboard offers a Confirm button. Nova says `VERIFY_RESIZE`. The owner of the reporting VM says the morning job has stopped. Which status should decide the next click?

Treat the verification period as your opportunity to prove the replacement works. Nova has progressed far enough to offer a choice between accepting the resize and reverting it. Your cloud may also have a timer for automatic confirmation. Ask the operator about that window before starting.

## Take an inventory you can compare

With an OpenStack client scoped to your project, record the server ID, flavor, attached ports and volumes before a planned resize. These read-only examples use a fictional server name.

```bash
openstack server show reports
openstack port list --server reports
openstack server event list reports
```

Use the UUID if names collide. Event visibility depends on policy. Keep the request ID when asking the operator to trace an error. At the infrastructure level, a suitable host must have available resources, satisfy scheduling constraints and support the required network and storage connections. A dashboard showing spare vCPUs across the whole cloud answers only one part of that question.

## Follow the morning job

Suppose the new flavor doubles memory. Inside the guest, verify the operating system sees it. Then read a known report from the expected volume and confirm the mount source. A healthy boot with an empty directory at the usual path could mean the data volume never mounted.

If the file opens locally but the scheduler can't reach the guest, compare the service listener, port addresses and security groups with the inventory. Test from the scheduler's actual network. A successful console login takes a different route.

Confirm through the normal change process once the owner can complete a harmless report. If verification fails, coordinate with the operator before reverting. Establish which writes occurred after the move and which disks hold them. Reverting the compute change can't undo a transaction another system has already accepted.

[Nova operations](https://docs.openstack.org/nova/latest/) · [Server commands](https://docs.openstack.org/python-openstackclient/latest/cli/command-objects/server.html)
