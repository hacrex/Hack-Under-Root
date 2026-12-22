---
id: hur-2019-pod-service-account
status: draft
archive_year: 2019
category: Kubernetes
labels:
- Kubernetes
- Service accounts
- Pod security
description: Check whether a Kubernetes workload needs API credentials. Test a Pod without the automatic token mount and find the hidden dependency in a second container.
---

# Does your thumbnail worker need a Kubernetes API token?

A thumbnail worker reads a photograph, creates a smaller JPEG and sends it back. Why does its Pod also have a credential for the Kubernetes API?

Kubernetes can supply a service account to a Pod even when the author of the deployment never asked for one by name. That makes life easy for a controller that watches the cluster. For an image resizer, it deserves a second look.

## Start with the job description

Suppose the worker receives image bytes over HTTP and returns the result in the same response. It doesn't look up Pods, watch configuration through the API or create Jobs. The kubelet pulls the image. The worker doesn't need to call the API just to start.

Try this fragment in the Pod template of a disposable copy of your Deployment. Keep its labels distinct so the production Service cannot select it.

```yaml
spec:
  template:
    spec:
      automountServiceAccountToken: false
```

In Kubernetes 1.15 the Pod setting takes precedence over the service account's automatic mounting preference. Inspect the **new** Pod's volume mounts using your normal administration console. Check the mount names and paths without displaying credential contents. An existing Pod won't change just because you changed a template.

This setting controls the automatic mount. Check for separately supplied credentials and explicit Secret volumes as well. The permissions associated with the service account remain a separate decision.

## The first photograph proves less than you think

Send an invented image to the test worker. Check the output dimensions and look at the logs for every container. Now trigger a configuration change in the test environment.

Imagine the resize still works but the watermark stays the same. A companion process was watching a ConfigMap through the API and writing a watermark into a shared directory. The first request used an old file. The problem only became visible when the file needed to change.

Can the companion read a mounted configuration file instead? If so, check how quickly the application notices a replacement. Otherwise consider separating the watcher and granting its own account only the access it needs.

For the simple worker, keep the automatic mount off once startup, requests and refresh behaviour all pass. The dependency worth documenting is the one you found on the second photograph.

[Kubernetes 1.15 service accounts and token mounting](https://raw.githubusercontent.com/kubernetes/website/release-1.15/content/en/docs/tasks/configure-pod-container/configure-service-account.md)
