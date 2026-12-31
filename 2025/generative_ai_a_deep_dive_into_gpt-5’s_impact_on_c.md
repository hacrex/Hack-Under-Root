---
id: hur-2025-gpt5-release-notes
status: draft
category: AI & Emerging Tech
legacy_archive_label: June 2025
archive_year: 2025
description: Check AI-written release notes against a deployment record. Catch invented references, staging releases and rollbacks before a customer sees the copy.
labels:
- GPT-5
- Release Engineering
- Technical Writing
---

# GPT-5 wrote “the fix is live.” The pull request only says “merged.”

A customer opens a ticket because the export button still hangs. Support sends back yesterday's release notes saying the issue is fixed. The engineer who merged the patch is waiting for tonight's deployment window.

Everyone can point to a real record. The mistake fits inside one verb.

OpenAI [introduced GPT-5 in August 2025](https://openai.com/index/introducing-gpt-5/). Here's a release-writing exercise I'd give it before letting it prepare copy for a support desk.

## Three records and a missing fourth

Use a fictional export service and give the assistant only these records. Keep the identifiers intact.

```text
ISS-41   Large CSV exports stall at the final step.
PR-82    Change merged into main at revision c74.
CAL-11   Production rollout planned for Thursday.
```

Ask for two sentences customers can understand. Request a separate list of claims, each with the IDs that support it. Require a list of facts still missing.

A reasonable draft says the team has prepared a change for stalled CSV exports and plans to roll it out on Thursday. If the assistant writes “You can now export large files”, look for the record that supports **now**.

A reference to PR-82 passes an ID check and still fails the editorial check. A merged change can sit on a branch for days.

## Give the deployment a destination

A small check in the release job can withhold a rollout claim when the evidence is incomplete. This example takes the latest applicable deployment status for the service from a trusted release tracker.

```python
def production_match(record, revision):
    return (record.get("environment") == "production"
            and record.get("revision") == revision
            and record.get("state") == "success")

latest = dict(environment="staging", revision="c74", state="success")
print(production_match(latest, "c74"))
latest["environment"] = "production"
print(production_match(latest, "c74"))
latest["revision"] = "c73"
print(production_match(latest, "c74"))
```

The answers are false, true and false. The last line represents a successful rollback to an earlier build. Searching the entire history for *any* successful deployment of c74 would miss it.

Reject unknown record IDs separately. If the tracker has no current status or the rollout covers only a pilot group, ask the release owner to supply the missing scope before making a general announcement.

## The final sentence belongs to support

Even a matching deployment proves only that the change reached the intended environment under the tracker's definition of success. Have someone repeat the large export, open the file and compare its row count with the source. A button that finishes quickly and silently drops rows would make a terrible improvement.

Keep the draft, evidence list and test result together. When the release owner confirms the rollout, the editor can update one sentence without asking the model to reinvent the rest of the announcement.

[GitHub deployment statuses](https://docs.github.com/en/rest/deployments/statuses?apiVersion=2022-11-28)
