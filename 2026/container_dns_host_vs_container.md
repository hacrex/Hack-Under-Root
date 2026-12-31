---
id: hur-2026-container-dns-host-vs-container
status: draft
category: Networking
archive_year: 2026
labels:
- Docker
- DNS
- Networking
description: Compare a public hostname, an internal service name and the resolver inside the failing container before changing DNS settings.
---

# Docker can resolve the database on the host. Why does the app get a DNS error?

A database client connects from the host. The application container prints “name or service not known.” Someone suggests copying the host's resolver file into the image.

First ask which name worked. A host connecting to `localhost` through a published port and a container looking for `db` are testing two different routes. The host may never have looked up a name at all.

## Run both lookups in the failing environment

For a lab container named `app` with getent available, compare a known public name with the intended database service name. Use a real approved test hostname in place of the example.

```bash
getent hosts api.example.com
docker exec app cat /etc/resolv.conf
docker exec app getent hosts api.example.com
docker exec app getent hosts db
docker inspect app --format '{{json .NetworkSettings.Networks}}'
```

On a user-defined network Docker normally supplies its embedded resolver at `127.0.0.11`. It can resolve names on the attached network and forward other lookups upstream. Docker's default bridge handles name discovery differently. A loopback address inside a container also belongs to that container's network namespace.

If the image lacks getent, use the application's own resolver or an approved diagnostic container attached to the intended test network. A missing executable produces no evidence about DNS.

## When only the short name fails

Suppose public resolution works and `db` fails. Inspect the database container's network memberships and aliases. Two Compose projects can each declare a network named `backend` and end up with separate project-scoped networks.

Check `docker network inspect my-network` with the actual network name. Keep the output private. If the services are meant to communicate, define their shared network explicitly and verify the alias after recreating the lab stack.

If both lookups fail, inspect upstream resolver reachability and recent VPN changes. If both succeed but the application still times out, check the port and listener next. The internal service port may differ from the one published on the host. Replacing DNS servers won't make a database listen on the wrong port.

[Docker networking](https://docs.docker.com/engine/network/)
