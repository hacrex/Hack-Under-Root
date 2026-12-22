---
id: hur-2018-checkout-script-inventory
status: draft
archive_year: 2018
category: Web security
labels:
- Web security
- E-commerce
- JavaScript
description: Trace a checkout script to the tag that loaded it. Decide when removal, integrity checking or a separate payment page makes sense.
---

# Magecart and the checkout script nobody remembers adding

Open your shop's checkout in a staging browser. How many companies supply code that runs on that page? Start with the Network tab. The answer in the source repository may be several companies short.

The reporting on the British Airways incident makes a dry subject urgent. A browser can receive a page over an encrypted connection and still run an unwanted change to a script delivered with it. A padlock alone won't settle which code belongs at checkout.

## Follow one request back to its owner

Use a clean browser profile and a test cart with dummy details. Open developer tools before loading the page, preserve the network log, then follow the journey from basket to payment. Filter for scripts and inspect the initiator of each request. Repeat after choosing a delivery option. A tag may load only after that click.

Imagine the payment template names two scripts. One is the shop bundle. The other loads a tag manager, which in turn loads a survey widget. Searching the template for the survey company's name gets you nowhere. The person who can remove it may be the campaign manager.

Ask what the widget contributes before payment. If the survey belongs on the receipt, move it there. Repeat the journey, including a rejected test payment. Error templates often have their own collection of tags.

## Where an integrity check earns its keep

For a fixed external library, Subresource Integrity lets the page specify the expected digest of a reviewed file. A supporting browser refuses changed bytes. Cross-origin use also needs a suitable CORS response from the host. Try a deliberately mismatched fixture in staging and inspect the console. Can the customer still tell whether an order went through?

A tag manager is a harder case. Even if the loader stays identical, the scripts it selects can change. Pinning the loader alone leaves the survey decision elsewhere. And if a deployment can alter both the page and its integrity metadata, you need independent review of that deployment.

For a small shop, compare keeping the payment form here with sending customers to a provider-hosted checkout. Follow the redirect and return path in either design. Someone still owns the page that decides where customers go next.

[Reporting on the British Airways incident](https://www.wired.com/story/british-airways-hack-details/) · [W3C Subresource Integrity](https://www.w3.org/TR/2016/REC-SRI-20160623/)
