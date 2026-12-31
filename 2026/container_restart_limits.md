---
id: hur-2026-container-restart-limits
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- Docker
- Incident Response
- Troubleshooting
description: Distinguish a restart from a replacement, examine exit state and logs, and test whether recovery survives a repeat workload.
---

# Before restarting a Docker container, save the evidence that will disappear

A worker crashes three times during the morning import. Someone restarts it. The dashboard turns green, and the team closes the incident. Tomorrow the same input file arrives.

A restart can free process memory and reopen connections. It can also replace the state you needed to explain the failure. If service restoration allows a short pause, capture the evidence first.

## Record which container failed

Use the actual container name on a host you administer. The commands are read-only. Logs and error fields can contain private data, so inspect them in a restricted session.

```bash
docker inspect app --format '{{.Id}} {{.RestartCount}}'
docker inspect app --format '{{json .State}}'
docker logs --timestamps --tail 100 app
docker stats --no-stream app
```

Keep the container ID, image reference and observation time alongside the results. A deployment tool may have removed the failed container and created another under the same name. The replacement's restart count can be zero even after a difficult morning.

Look at `OOMKilled`, the exit code and timestamps together. Exit 137 is consistent with a process being killed by signal 9. Several causes can produce that result. Correlate it with kernel events, memory limits and any operator actions before attributing it to memory exhaustion.

## Put the file back into the experiment

Use a sanitised copy in an isolated worker with external writes disabled. Suppose a 20 MB file succeeds but a 200 MB file fails halfway through. Observe memory while the worker parses it. A single snapshot after restart won't show the peak.

Now send two small jobs simultaneously. If only concurrency reproduces the failure, check shared memory use and worker limits. If the same row fails at every file size, inspect the record and parser instead.

A restart policy can restore availability after a transient exit. It can also keep resubmitting the same unfinished operation. Check how the worker records progress and handles duplicate deliveries. The useful recovery signal is one complete import with the expected row count and no repeated side effects.

[Restart policies](https://docs.docker.com/engine/containers/start-containers-automatically/) · [Docker logs](https://docs.docker.com/reference/cli/docker/container/logs/)
