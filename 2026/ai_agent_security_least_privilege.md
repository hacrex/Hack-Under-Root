# Securing AI Agents: Least Privilege, Tool Boundaries and Audit Trails

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Cybersecurity & Hacking
**Status:** Draft — newly written archive contribution

---

An AI agent that can read documents, execute tools and modify infrastructure introduces a different trust boundary from a conversational chatbot. Its output may trigger real actions, so authorization must be enforced outside the model.

## Separate instructions from data

Treat retrieved webpages, emails and documents as untrusted input. They may contain text that attempts to redirect an agent. A model's interpretation of a document must never grant new permissions or override the user's authorized task.

## Design a restricted tool layer

Expose narrowly scoped tools with validated parameters. Use short-lived credentials and separate read-only operations from write operations. Require explicit approval for destructive or high-impact changes. Apply policy checks on the server even if the agent claims that an action was approved.

## Contain execution

Run generated code in an isolated environment with restricted network access, filesystem permissions and resource limits. Do not place production credentials in prompts or logs. For infrastructure automation, prefer reviewed plans and narrowly scoped deployment identities.

## Observe and test

Record tool calls, policy decisions and action results while redacting sensitive values. Test malicious document instructions, unexpected tool outputs and repeated execution attempts. Provide a way to stop ongoing tasks and revoke credentials.

## Conclusion

The agent should propose actions; deterministic authorization and policy systems should decide whether those actions are permitted.

## References

- https://owasp.org/www-project-top-10-for-large-language-model-applications/
- https://www.nist.gov/itl/ai-risk-management-framework
