---
id: hur-2014-email-transport
status: draft
archive_year: 2014
category: Email
labels:
- Email
- Privacy
- Networking
description: Follow one invoice through a browser, two mail servers and a forwarding rule to see where TLS protection begins and ends.
---

# Who can read an email after it leaves your encrypted connection?

An accountant is about to send a salary statement. She points at the padlock beside her webmail address and asks whether the attachment will stay private all the way to the employee.

You can give her a definite answer about one part of that journey. The browser has an encrypted connection to the webmail site. For the rest, put the word “email” aside for a minute and count how many separate machines need to handle the statement.

## Follow a single message out of the office

Suppose the sender uses a web browser, her company uses a hosted mail service, and the employee reads mail through another provider. To keep the drawing simple, assume the two providers exchange mail directly.

| Part of the journey | Who arranges protection on that connection? |
|---|---|
| Browser to company webmail | Browser and webmail service |
| Sending mail server to receiving mail server | The two mail systems |
| Employee's browser to their inbox | Receiving service and employee's browser |

Those rows can have three different answers. The sending service receives the message so it can process it. It decides where the destination lives and opens a separate connection. The first browser has no part in negotiating that connection.

If the employee has set a rule to forward every message to a second mailbox, add another delivery to your table. The address typed into the original message didn't tell you about it.

## What STARTTLS changes

An SMTP connection can begin with the two machines exchanging greetings and information about what they support. A receiving server can advertise STARTTLS. If the sending side requests it and the negotiation succeeds, the pair can carry on over an encrypted connection.

The useful word there is pair. A mail relay can receive a message over a protected link, process it and send it onwards over a different link. The relay and its next neighbour have their own negotiation to make.

Ask the mail administrator a question with a clear answer. If the intended partner can't establish the required secure connection today, does the sender defer delivery or can it continue without that protection? A company sending sensitive statements may prefer a visible delivery delay. The same policy can be a nuisance for a public mailing list.

## Two tests for a supplier who says “all mail is encrypted”

Ask whether the promise covers each connection, copies stored in mailboxes, or the contents of the attachment itself. Then ask who has the means to open a saved copy.

A provider can protect disks against somebody walking off with a drive and still display a perfectly readable attachment to anyone signed into the mailbox. A well-protected connection can also deliver a statement to the wrong employee if someone chose the wrong entry from the address book.

For a harmless rehearsal, send a made-up statement with a distinctive reference to a test mailbox you control. Ask the administrator to trace that message through the systems they operate. Record which links they can account for and where their records end. Evidence about one successful delivery tells you what happened on that trip. It won't tell you what the system would do when the next connection fails.

## Does the employee need an attachment at all?

For payroll, consider keeping the statement in the company's access-controlled employee system and emailing a short notification. A forwarded notification needn't carry the salary data. Check that opening the statement requires the employee to sign in and that a second test employee cannot read it.

If an attachment must travel, agree how the intended recipient will open it and how you'll verify their identity before sending it. The browser padlock is a useful answer to a real question. It's simply the first question on the accountant's list.

[SMTP STARTTLS, especially the security considerations in section 6](https://www.rfc-editor.org/rfc/rfc3207.html#section-6)
