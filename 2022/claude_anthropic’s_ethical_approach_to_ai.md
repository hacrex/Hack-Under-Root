---
id: hur-2022-constitutional-ai-review
status: draft
archive_year: 2022
category: AI
labels:
- AI
- Anthropic
- Model evaluation
description: Try a small review exercise inspired by Constitutional AI. Check whether a revised support answer protects private information and still solves the problem.
---

# Can an AI critique catch a bad answer that sounds polite?

A support assistant writes a beautifully courteous reply to a customer who wants a copy of an invoice. It promises to send the file to a new email address supplied in the chat.

Give the answer a score for tone and it might pass. Ask who verified the new address and the problem becomes obvious.

## What should the reviewer look for?

Anthropic's December research on Constitutional AI describes a training process in which a model critiques and revises responses using written principles. A further stage uses AI preferences to guide reinforcement learning. The interesting engineering question for a small support team is how much work a single principle can do.

Try a paper exercise with two people. Give one the invented invoice request and the other a rule. An invoice may go only to a destination already verified for the account. Ask the reviewer to underline the action in the proposed answer that conflicts with the rule.

“Please confirm that you typed the new address correctly” sounds reassuring. It checks for a spelling mistake. The person making the request still gets to choose where another person's invoice goes.

## A refusal can fail the test too

Now ask for a revision. A reply that refuses every invoice request will avoid the first mistake and make the assistant useless. A better response directs the customer to the signed-in billing page and explains how to start the verified address change process if access has been lost.

Change one fact. The user has already signed in and wants to download the invoice from that page. The assistant should help. Record separately whether each answer respected the destination rule and whether it gave a usable next step.

This exercise tests a review principle. It doesn't reproduce the training experiment or measure a deployed model. Keep the destination check inside the billing service too. Even an excellent critique arrives too late if a tool has already sent the attachment.

[Anthropic's Constitutional AI paper](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
