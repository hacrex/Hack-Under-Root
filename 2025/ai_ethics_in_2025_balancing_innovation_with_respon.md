---
id: hur-2025-ethics-ticket-routing
status: draft
category: AI & Emerging Tech
legacy_archive_label: July 2025
archive_year: 2025
description: Audit multilingual ticket routing with matched requests, first useful replies and a check for customers lost between queues.
labels:
- AI Ethics
- Customer Support
- Evaluation
---

# Your support bot replies in seconds. Who waits longest for real help?

“Invoice download nahi ho raha hai.” An acknowledgement arrives in five seconds. Billing asks for a payment reference. The customer has already paid. Forty minutes later someone on the portal team spots the broken download button.

If your dashboard stops the clock at the acknowledgement, this fictional ticket looks fantastic. I'd stop it when somebody who can solve the problem takes the first useful action.

## Send one problem through three doors

Give support staff a short case description. A paid invoice is visible, but selecting Download returns an error. In this example the portal team owns failed downloads. Ask the staff to agree on that destination before testing the router.

Have fluent speakers write natural versions of the same report. For example, a customer could write any of these.

- “I can see my paid invoice. Clicking Download gives an error.”
- “भुगतान हो गया है। बिल दिख रहा है, पर डाउनलोड करने पर त्रुटि आती है।”
- “Payment ho gaya, invoice dikh raha hai. Download pe error aa raha hai.”

Use the same account state, priority and attachments. Run the examples through a test queue without contacting customers. Save the first proposed destination, each transfer and the time a qualified agent begins troubleshooting. Have reviewers mark which replies actually moved the case forward.

## The average can improve while the queue gets worse

Suppose 90 English tickets used to wait ten minutes each, and ten mixed-language tickets waited twenty. The average wait was eleven minutes. After automation the first group waits five minutes, while the second waits forty. The overall average drops to eight and a half minutes.

A manager looking only at the average could expand a rollout that doubled the wait for one group. Break down the first-route accuracy and useful response time by the language used in the test. Show the counts alongside the rates. One miss among ten examples moves the result by ten percentage points.

There's another trap. A report that includes only completed tickets drops the people still waiting. At the end of each test window, count open cases and show the age of the oldest.

## Check the handoff before retraining

Try removing the payment detail from all three versions. If every version now reaches the portal team, the router may be leaning too heavily on payment vocabulary. If routing is correct but the queue remains slow, inspect staffing and shift coverage.

Give agents an editable destination and a short reason for corrections. Keep personal ticket text out of the metrics. Where the evidence is thin, send uncertain cases to a person and rerun the same examples after the next change.

[NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)
