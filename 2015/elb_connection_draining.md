---
id: hur-2015-elb-connection-draining
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- AWS
- Load balancing
description: Walk through a timed deployment to see how connection draining, worker shutdown and spare server capacity affect active requests.
---

# Deploying behind ELB without cutting off active downloads

An application update takes twenty seconds. A customer downloading the monthly statement needs another forty. If the deployment script kills the old worker as soon as it removes the instance from the load balancer, the customer loses that race.

Elastic Load Balancing can stop assigning new requests to a departing instance while the old ones finish. You still have to keep the application alive long enough for that courtesy to mean anything.

## One download, three clocks

Suppose connection draining is enabled with a 60-second timeout. A download starts at 11:59:50 and takes 50 seconds. You deregister the instance at noon.

| Time | What happens |
|---|---|
| 12:00:00 | The instance starts draining with 40 seconds of work left. |
| 12:00:10 | A deployment script that stops the worker here breaks the download. |
| 12:00:40 | The download can finish if the worker stays alive. |
| 12:01:00 | The drain deadline closes any connections still remaining. |

The timeout starts at deregistration. It sets an upper limit. A quiet server can leave service sooner. A download with ninety seconds left can still get cut off.

There's a small trap in the status display. During deregistration ELB can still show InService alongside a message that deregistration is in progress. Read the message before deciding that the request failed and sending it again.

## Rehearse with a file you can check

On a staging load balancer, make sure the remaining instances can carry the traffic. Start a deliberately slow download of a known file and confirm which backend is serving it from the access logs. Deregister that backend. Send fresh requests on separate connections and check that they land elsewhere.

Wait for deregistration to finish before stopping the application. Compare the downloaded file with the original and inspect the client exit status. A line showing HTTP 200 in the access log only tells you how the response began.

Bring the updated instance back, wait for it to pass health checks and try a normal request before touching the next one. With two equally loaded servers, removing one can double the other's share. A perfect drain won't help if the remaining server falls over.

[AWS connection draining and instance status](https://aws.amazon.com/blogs/aws/elb-connection-draining-remove-instances-from-service-with-care/)
