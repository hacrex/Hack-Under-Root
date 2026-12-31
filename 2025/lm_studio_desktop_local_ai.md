---
id: hur-2025-lm-studio-desktop-local-ai
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- LM Studio
- Offline Computing
description: Test a local chat and a document question separately. Find the missing model or unreadable page before your laptop loses its connection.
---

# Will LM Studio still answer questions about a PDF on a train?

A laptop can finish a perfectly good chat in flight mode and still fail on the first question about a manual. The conversation needs a language model. The document workflow may also need a way to extract text and a separate model to find relevant passages.

Pack a test document along with the weights. Five minutes at a desk can save a long journey spent reading a progress bar.

## Make up an answer the model can't guess

Create a small PDF from a text editor. Write “The spare key for locker 14 is in drawer Tulip-83.” Put a different drawer number on the next page for locker 41. Use fictional details throughout.

While connected, download a compatible model through LM Studio and check the licence. Open the file once and complete any additional downloads requested by the document workflow. Record the model variant and context setting. A short document may fit directly into the conversation, so repeat with a manual close to your actual working length.

Quit the application, disconnect the network and start a new session. First ask for a simple sentence without any attachment. Then attach a fresh copy of the PDF with the drawer changed to Cedar-26. Ask for the drawer and the sentence that supports it.

## A wrong answer can narrow the search

If ordinary chat fails, check the selected runtime, available memory and local weights. If chat works but the document won't open, try selecting text in a PDF viewer. A scan can display beautifully while offering no readable text layer.

If the assistant answers Tulip-83, remove the earlier attachment and inspect the file path. Ask about locker 41 as a control. A correct quotation from the wrong locker is a retrieval error worth catching before you trust a longer answer.

Finally, ask about locker 99. A useful reply should tell you that the supplied pages don't establish its location.

Keep the local server disabled unless another program needs it. Test that program separately if you plan to use it on the train. An editor configured for a remote provider won't become local simply because LM Studio is open.

[LM Studio manual](https://lmstudio.ai/docs) · [Offline operation](https://lmstudio.ai/docs/app/offline)
