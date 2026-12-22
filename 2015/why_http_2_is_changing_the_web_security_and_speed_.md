---
id: hur-2015-http2-waterfall
status: draft
archive_year: 2015
category: HTTP/2
labels:
- HTTP/2
- Web performance
- Networking
description: Follow a page through its HTML, stylesheet, font and photographs. Find the delay HTTP/2 can remove and the one the browser still has to wait for.
---

# Why an HTTP/2 page can still wait for one small file

The page weighs two megabytes. A designer cuts a photograph in half and the headline appears at exactly the same time as before. Then somebody moves a tiny stylesheet link nearer the top of the HTML and the headline appears earlier.

If you're hoping HTTP/2 will settle arguments about which file to optimise, open the browser's network timing view first. The most expensive file on the page may be the one the browser learns about last.

## One connection, several conversations

With HTTP/1.1 a browser can open several connections to the same site. On an individual connection using pipelining, responses have to come back in request order. A slow response at the front can keep a small one behind it waiting.

HTTP/2, published in May as RFC 7540, gives a request and its response a stream. The data travels in frames carrying stream identifiers. A server can send part of a photograph, send the small stylesheet on another stream and then continue the photograph. The browser knows which pieces belong together.

Sharing a connection this way is called multiplexing. It gives the server a choice about which ready bytes to send next. It doesn't mean the browser knows in advance which files the designer chose.

## Draw the part that has to happen in order

Imagine a simple page on one origin, a cold cache and no server push. The times below are invented. For this exercise the headline needs a web font, and the browser waits for it before showing the lettering.

| Time | Browser event |
|---|---|
| 0 ms | Starts receiving HTML |
| 40 ms | Discovers a photograph |
| 180 ms | Discovers the stylesheet |
| 260 ms | Reads the font address in the stylesheet |
| 380 ms | Has the required font |

Even a server ready to interrupt the photograph immediately at 180 ms had no request for the stylesheet at 40 ms. The browser still had to discover the link. The font had to wait for another discovery inside the CSS.

Move that link so the browser sees it at 40 ms. Keep the same 80 ms for the stylesheet and 120 ms for the font. The font could be ready at 240 ms, a saving of 140 ms under these assumptions. A browser that shows a fallback font immediately would give you a different visible result. Decide whether you're measuring the first readable headline or the final typeface.

## When several streams pause together

The streams still share a TCP connection. A lost piece of that ordered byte stream can delay later data reaching the browser even when those bytes belong to a different HTTP/2 stream. The photograph and the stylesheet may pause together. A busy server can produce a similar-looking gap.

Check the negotiated protocol, repeat the same page load several times and compare request start times with time spent waiting for responses. If the font request consistently starts late, follow the chain back to the stylesheet. If the requests start promptly and then stall together, investigate connection and server timing.

I'd still shrink the photograph for readers paying for mobile data. Just give that change credit for the bytes it actually saves.

[HTTP/2 framing and streams, RFC 7540](https://www.rfc-editor.org/rfc/rfc7540) · [HTTP/1.1 response order, RFC 7230](https://www.rfc-editor.org/rfc/rfc7230#section-6.3.2)
