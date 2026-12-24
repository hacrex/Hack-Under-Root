---
id: hur-2024-health-ai-review-queue
status: draft
archive_year: 2024
category: AI
labels:
- AI
- Healthcare
- Statistics
description: Work through two fictional screening populations to see how prevalence changes the number of flagged records a review team must handle.
---

# A screening AI flags 585 records. How many are true positives?

An evaluation sheet reports 90% sensitivity and 95% specificity. A manager expects almost every flagged record to be a true positive. In a low-prevalence population, that assumption can leave a review team badly understaffed.

Consider a hypothetical evaluation of 10,000 records with a known reference result for every record. These numbers illustrate a statistical question and describe no actual product or clinical recommendation.

## Count people before dividing percentages

Suppose 100 records have the condition according to the reference standard. At 90% sensitivity, the system flags 90 of those and misses ten.

The other 9,900 records are negative according to the reference. At 95% specificity, 5% of that much larger group still receive a flag. That's 495 false positives.

The review queue now contains 585 flags. Of those, 90 are true positives. The positive predictive value is about **15.4%**. Specificity answered a question about reference-negative records. The manager was asking a question about flagged records.

## Move the same calculation to a referral centre

Keep the two performance rates fixed for illustration and raise prevalence to 10%. There are now 1,000 positive records and 9,000 negative ones. The queue contains 900 true positives and 450 false positives. The positive predictive value rises to roughly 66.7%, while the workload increases to 1,350 flags.

Real populations can also differ in disease severity, equipment, patient selection and how the reference result was obtained. Sensitivity and specificity may change along with prevalence. Request local validation, confidence intervals and a description of excluded cases before planning capacity.

A review of flagged records alone can't count missed cases among unflagged people. Ask how the evaluation team established those outcomes and who will monitor them. A shorter queue can conceal an important loss of sensitivity.

[FDA statistical guidance for diagnostic studies](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) · [WHO guidance on AI in health](https://www.who.int/news/item/18-01-2024-who-releases-ai-ethics-and-governance-guidance-for-large-multi-modal-models/)
