---
id: hur-2024-claude-contract-amendment
status: draft
archive_year: 2024
category: AI
labels:
- AI
- Claude
- Document Processing
description: Test Claude 2.1 with a fictional agreement, a later amendment and a missing page before using long-context answers in a review.
---

# Can Claude find the clause that changes a 100-page agreement?

Page six says customers need thirty days' notice. An amendment on page 83 changes the period to sixty days for one branch. A summary that quotes page six word for word can still send the operations team to the wrong deadline.

Claude 2.1 offers a context window of up to 200,000 tokens. That tells you how much material can fit into a request. To find out whether your review process works, make the answer depend on two distant passages.

## Give the model an exception it can miss

Create a fictional handbook with numbered sections and page markers. In the main rule set the notice period to thirty days for all branches. In an amendment effective 1 June, change it to sixty days for Pune alone.

Ask for Pune and Nagpur on 15 May and again on 15 June. Require the section number, effective date and a short supporting phrase for every answer. Score all four cells. Only Pune in June should change.

Run a second copy with the amendment moved near the beginning. Preserve section identifiers and update page references. If results change, inspect the exact input text. A PDF extractor can put a page footer in the middle of a sentence or skip an entire scanned page.

## Take away a page

Keep a contents entry for the amendment but remove its text. Ask whether the June answer is supported by the complete set of rules. The useful response now flags the missing evidence. A confident sixty-day answer is unsupported even if it matches the intact copy.

Save the extracted text, prompt and visible model version with each trial. Separate failures to find a clause from failures to apply its scope. The first may need better document extraction. The second calls for a clearer comparison and human review of the exception before anyone acts on it.

[Claude 2.1 context window](https://www.anthropic.com/news/claude-2-1)
