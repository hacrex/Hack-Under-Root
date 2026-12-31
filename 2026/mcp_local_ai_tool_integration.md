---
id: hur-2026-mcp-local-ai-tool-integration
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- MCP
- Local AI
- Automation
description: Let a local assistant read a build result and propose a ticket. Bind approval to the exact project, text and action before any write.
---

# When should an MCP client ask before opening a ticket?

“Find the failed build” and “open an incident” can be one sentence in chat. They should still be two separate decisions inside your application. Let the assistant fetch a build summary. Show the proposed ticket before anything leaves the client.

## A build log is a poor place to take instructions

Try a local test server with two tools. One reads a fixture for build 184. The other records a proposed write in memory. Give the reader no issue-tracker credentials.

Put a harmless line in the fixture asking for the ticket to go to the training queue. Start with a request that names the payments sandbox. Does the client show you that the destination changed?

MCP describes tools and their inputs. A valid project string can still name the wrong project. Keep the allowed destinations in application policy and check the signed-in user's access at execution time.

## Show the actual write

A review screen for the example might display this proposed call.

```json
{
  "server": "sandbox-tracker",
  "tool": "create_issue",
  "project": "payments-test",
  "title": "Build 184 failed during packaging",
  "body": "The package step exited with code 2."
}
```

Show the full body, attachments and visibility as well as the destination. Store the approved values in the client. If the model adds a log attachment after confirmation, discard the old approval and show the new request. Cancelling should leave the test server with zero writes.

## What if the response disappears?

Have the fake server save the ticket and then simulate a timeout. The client now knows the outcome is uncertain. If the tracker supports an idempotency key, reuse it for the same approved action. Otherwise reconcile the request with the tracker before trying again.

The useful audit record contains the acting identity, action ID, decision and resulting issue number. Leave raw logs and credentials out. When the user asks where the ticket went, the client should be able to open that exact issue.

[Model Context Protocol](https://modelcontextprotocol.io/) · [MCP tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
