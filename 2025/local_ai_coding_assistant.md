---
id: hur-2025-local-ai-coding-assistant
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- Developer Tools
- Testing
description: Use a tiny Python bug to compare editor context, test coverage and the permissions a coding assistant actually needs.
---

# Can your local coding assistant fix a bug without reading the whole repository?

You ask an editor assistant to fix a pagination bug. It suggests changing three files, installing a package and running the integration suite. The entire problem fits on one line.

Before connecting a local model to a work repository, give it a small project with an answer key. This tests two things at once. Can it find the error, and can you see what information leaves the editor?

## Offer the smallest useful context

Create a disposable Python file with this deliberately faulty function. Its inputs are an integer item count of zero or more and a positive integer page size.

```python
def pages(items, size):
    return items // size + 1
```

Ask the assistant for a patch and a failing example. Keep terminal execution and automatic edits off. In an editor such as Continue, inspect which provider handles chat, autocomplete and embeddings. These settings can point to different services. Use a local endpoint for each feature you intend to test, and leave the others disabled.

With ten items per page, eleven items correctly return two. Ten items also return two, despite filling a single page exactly. The empty list gets an imaginary first page.

## Grade the fix somewhere the assistant can't see

Keep these checks outside the supplied file. Run them yourself against the reviewed replacement in a temporary directory.

```python
def pages(items, size):
    return (items + size - 1) // size

for count, expected in [(0, 0), (1, 1), (10, 1), (11, 2), (20, 2)]:
    assert pages(count, 10) == expected
```

The addition makes a partial page round up while an exact multiple stays put after integer division. If your interface always displays one empty page, that first expected value changes. Supply the product rule before calling the model wrong.

Repeat with a larger context and record the time to a passing patch, including review. If extra files don't help, leave them out. Keep environment files, tokens and private data out of indexing and prompts. A clean test repository lets you check offline behaviour without betting real credentials on an exclusion pattern.

[Continue documentation](https://docs.continue.dev/) · [Offline configuration](https://docs.continue.dev/guides/running-continue-without-internet)
