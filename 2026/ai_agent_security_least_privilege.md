---
id: hur-2026-ai-agent-security-least-privilege
status: draft
category: Cybersecurity & Hacking
archive_year: 2026
labels:
- AI Agents
- Access Control
- Tool Use
description: Separate reading, proposing and executing a refund. Test a changed amount, duplicate request and expired approval against a fake payment service.
---

# Should a support agent be able to issue a refund just because it can read a ticket?

An AI assistant reads a complaint about a missing delivery. A minute later the support screen shows a ₹2,400 refund awaiting approval. The invoice total is ₹2,400 too. The order had two items, and only one went missing.

An amount can be plausible, within a spending limit and still be wrong. Start the design with the decision the agent owns. In this workflow it can assemble a proposed remedy. The payment system owns the calculation and a named reviewer authorises the transaction.

## Give the agent a smaller vocabulary

A general-purpose account that can search customers, modify orders and send money makes it difficult to tell which action the operator intended. Offer a tool that returns the eligible items for the current ticket and a second tool that creates a proposal. Bind both to the signed-in user's scope.

Suppose the missing item cost ₹900 after a discount. The service should look up the order line and remaining refundable balance itself. If the model supplies ₹2,400, display the mismatch. Text in a customer message or an attachment has no authority to approve an amount.

## Put four cases through a fake payment service

Use a disposable order and a recorder in place of a payment provider. A read-only request should create no proposal or payment. A reviewed proposal for the missing item should produce one recorded action for ₹900.

Change the item after review. The execution service should reject the old approval because the reviewed details changed. Now replay the unchanged approved request after a simulated timeout. With the same idempotency key, the service should return the original result without paying twice.

Run the test again after the approval expires. A stale proposal should return to review. Record the proposal identifier, policy result and payment reference without retaining raw ticket text or credentials.

A useful operational switch lets support disable execution while keeping order lookup available. During a payment incident, the desk can still explain what happened without adding another uncertain transaction.

[OWASP LLM risks](https://owasp.org/www-project-top-10-for-large-language-model-applications/) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
