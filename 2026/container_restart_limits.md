---
id: hur-2026-container-restart-limits
status: draft
category: Cloud & DevSecOps
---

# What a container restart cannot fix

Restarting a container is useful when the process is stuck in a recoverable bad state. It is less useful when the reason it failed remains outside the process.

## Capture evidence before restarting

A restart can obscure the sequence of events that led to failure. Inspect the container state and recent logs first, when operational urgency permits.

```bash
docker inspect app --format '{{json .State}}'
docker logs --tail 100 --timestamps app
docker stats --no-stream app
```

Replace app with the container name. Logs may contain secrets or personal data; handle them accordingly. The stats snapshot shows current usage, not necessarily the peak before a crash.

An OOMKilled flag points toward memory exhaustion, while an exit code and application logs may indicate another failure. Neither should be interpreted without context.

## Identify what survives the restart

A normal restart does not clear persistent volumes or repair corrupt database data. It does not fix a broken upstream API, an expired credential or an unreachable DNS resolver. It also does not replace the container image with a newly built version.

If the application repeatedly exits at startup, inspect configuration and dependency availability. If it fails only under load, examine memory limits, queues and request concurrency. If several unrelated containers fail simultaneously, investigate the host and shared dependencies.

Restart policies can restore service after transient failures, but repeated restarts should trigger investigation rather than become the only recovery strategy. Track restart frequency alongside error rates and latency.

A useful post-incident record explains the failure mechanism and the change that prevents recurrence. A restart is an operational action; it is not, by itself, a root cause or a permanent fix.

References: [Docker restart policies](https://docs.docker.com/engine/containers/start-containers-automatically/), [Docker logs](https://docs.docker.com/reference/cli/docker/container/logs/).
