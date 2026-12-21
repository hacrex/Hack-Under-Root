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

## Which timeout ended the download?

If you only have the client's error message, two failures can look identical. Put a time beside the last byte received and another beside the start of deregistration.

A connection can be busy the entire time it's draining. Take a client receiving a few kilobytes every second. Those bytes keep the connection active, but they don't buy another minute once the drain deadline arrives. A failure that repeatedly lands sixty seconds after deregistration deserves a look at the drain setting.

Now imagine an application spending a long time preparing a statement before sending the first byte. It can hit an idle timeout on an ordinary Tuesday when nobody is deploying anything. Lengthening the drain period won't fix that. Repeat the request without a deployment and check where the long silence occurs.

There's a third clock inside the application. If the worker gets ten seconds to finish after a shutdown signal, giving the load balancer five minutes still leaves you with a ten-second worker. Compare the timestamp of the signal with the time the worker actually exited.

[AWS guidance on idle connections](https://aws.amazon.com/blogs/aws/elb-idle-timeout-control/)

## Rehearse with a file you can check

On a staging load balancer, make sure the remaining instances can carry the traffic. Start a deliberately slow download of a known file and confirm which backend is serving it from the access logs. Deregister that backend. Send fresh requests on separate connections and check that they land elsewhere.

Wait for deregistration to finish before stopping the application. Compare the downloaded file with the original and inspect the client exit status. A line showing HTTP 200 in the access log only tells you how the response began.

## Can the rest of the pool cope?

Imagine two instances handling 45 requests per second each. A staging test puts the acceptable limit for one machine at 70. Draining the first sends roughly 90 requests per second to the survivor. Even customers who start brand new requests can see trouble.

Adding a third healthy instance before the change leaves two machines to share those 90 requests while one drains. Give the newcomer time to warm its caches and check its response times under traffic. If the remaining machines are already queuing work, pause the rollout. Restarting a second worker to make the deployment finish faster removes the very capacity you're short of.

Bring the updated instance back, wait for it to pass health checks and try a normal request before touching the next one. Before you call the deployment complete, check that the replacement can serve the same statement all the way to its final byte.

[AWS connection draining and instance status](https://aws.amazon.com/blogs/aws/elb-connection-draining-remove-instances-from-service-with-care/)
