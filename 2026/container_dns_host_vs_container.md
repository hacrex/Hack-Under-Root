---
id: hur-2026-container-dns-host-vs-container
status: draft
category: Networking
---

# Why DNS works on the host but fails inside a container

The host resolves an API hostname, but the application inside Docker reports a name resolution error. Before changing DNS servers, find out whether the container is asking the same resolver as the host.

## Follow the lookup

Containers have their own network namespace. Docker's default bridge and user-defined networks handle DNS differently. On a user-defined network, Docker normally exposes an embedded resolver at 127.0.0.11, which resolves container names and forwards external queries. A host's loopback resolver is not automatically reachable through the container's loopback interface.

Compare the two environments:

```bash
getent hosts api.example.com
docker exec app cat /etc/resolv.conf
docker exec app getent hosts api.example.com
docker inspect app --format '{{json .NetworkSettings.Networks}}'
```

Replace the example hostname and container name. These diagnostic commands assume the image contains getent; minimal images may not. A successful lookup on the host does not establish that the container has a working DNS path.

## Separate internal names from external names

If a database service name fails but public names resolve, inspect network membership. Containers on different user-defined bridges do not automatically share service-name discovery. If both kinds of names fail, inspect resolver configuration and upstream connectivity.

```bash
docker network inspect my-network
```

A corporate VPN can complicate the picture: the host may use split DNS for internal domains while container traffic follows another resolver or route. Replacing everything with a public DNS server may break private names and expose queries outside the organization.

Fix the narrowest failing layer. Put cooperating services on the intended network, configure an approved reachable resolver where needed, and repeat the lookup from the application environment. Finally test the actual connection: successful DNS resolution says nothing about whether the destination port is reachable.

Reference: [Docker networking and DNS](https://docs.docker.com/engine/network/).
