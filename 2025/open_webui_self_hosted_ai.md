---
id: hur-2025-open-webui-self-hosted-ai
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Self Hosting
- Open WebUI
- Local AI
description: Trace a fresh-looking Open WebUI installation to its data mount and test a container replacement without losing conversation history.
---

# Open WebUI lost its chats after an upgrade. Which volume did it open?

The sign-in screen asks you to create the first account again. Yesterday's models are still listed in Ollama. Did an upgrade wipe the chat history?

Pause before creating another administrator. The inference service holds model files. Open WebUI can keep its own accounts, documents and conversations in a separate data directory. A replacement container pointed at an empty directory can look exactly like a new installation.

## Find the storage behind the running instance

For a standard Docker deployment using Open WebUI's local database, check the actual mount rather than relying on the name in a setup note. Substitute the container name from your host.

```bash
docker inspect open-webui --format \
  '{{range .Mounts}}{{println .Destination .Name .Source}}{{end}}'
docker volume ls
```

Look for the mount at `/app/backend/data` in the standard image. A bind mount may show a host path without a volume name. If your deployment uses an external database or object store, include those in the inventory before drawing conclusions.

Imagine the original Compose project was named `desk` and the replacement runs under `assistant`. A logical volume called `data` can become two separate project-prefixed volumes. Compare the actual source names and the previous deployment definition. Leave both volumes intact while you investigate.

## Prove a replacement can read yesterday's conversation

Use a disposable installation with a fictional user, one harmless attachment and a chat containing a unique phrase. Take a consistent backup with writes stopped or use the database's supported backup process. Restore to a separate volume with the same application version first.

Start the isolated copy. Sign in, locate the phrase and open the attachment. Only then rehearse the upgrade on that copy. Avoid running two writers against the same local database.

If the old chat opens but new messages fail, check the configured inference URL from the backend. A browser reaching the interface proves only the first connection works. Keep administrative access restricted, protect remote sessions with HTTPS and review who can read saved documents. A private model server doesn't make a shared chat history private by itself.

[Open WebUI](https://docs.openwebui.com/) · [Environment settings](https://docs.openwebui.com/reference/env-configuration/)
