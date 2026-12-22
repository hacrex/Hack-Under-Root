---
id: hur-2018-gdpr-support-exports
status: draft
archive_year: 2018
category: Privacy
labels:
- Privacy
- GDPR
- Support engineering
description: Diagnose a broken CSV import with invented records. See when removing names still leaves identifying details and how to reduce copies of customer data.
---

# What belongs in a support ticket when a customer export fails?

An import stops at row 8,431. Support asks for the CSV so a developer can reproduce the problem. Before attaching a file containing thousands of customers, find out what the parser actually disliked about that row.

For a quoting error you can often send a file with one invented customer and no connection to the original person.

## Keep the punctuation

Suppose the importer expects three fields. Here are two synthetic rows you can try in a local test with Python 3.

```python
import csv
rows = ['17,North, West,active',
        '17,"North, West",active']
for row in rows:
    fields = next(csv.reader([row]))
    print(len(fields), fields[1])
```

The first row produces four fields and the second field reads `North`. In the second row the quotes tell the reader that the comma belongs inside the region. You get three fields and `North, West`. Give the developer both cases, the importer version and the expected count. They now have a failing example and a useful check for the repair.

If both files pass in the application, check the delimiter and quoting settings used by the original job. An export from a different spreadsheet locale may use semicolons. Recreate that format with the same invented values before asking for a real record.

## Why deleting the name can leave a person in the ticket

Imagine replacing the customer name with a number but leaving a small branch office, an exact appointment time and a rare service. The branch manager may know exactly who visited. A lookup table linking the number back to the account makes identification easier still. Handle that sample accordingly.

For teams working under the GDPR, Article 5 covers data minimisation and storage limitation. Apply those ideas to the ticket as well as the source database. Who receives emailed copies? Does the attachment land in a second issue tracker? Deleting a file from the original ticket may leave those copies intact.

Where the fault really depends on a particular record, arrange a restricted investigation with the person responsible for the data. Record the reason, who needs access and when to review removal. Keep the synthetic regression test in the project. It can outlive the ticket.

[GDPR, Recital 26 and Articles 4 and 5](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) · [Python CSV reader](https://raw.githubusercontent.com/python/cpython/v3.6.8/Doc/library/csv.rst)
