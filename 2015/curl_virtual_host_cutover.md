---
id: hur-2015-curl-virtual-host-cutover
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Networking
- Web servers
description: Send one request to the replacement server under the real host name and check which virtual host answers before a DNS change.
---

# Test a new web server before changing DNS with curl

You type the new server's IP address into a browser and get a page congratulating you on installing the web server. The developer insists the shop is already there.

Both results can be genuine. A machine can serve several sites on one address. An HTTP request for the numeric address can land on the default site while the shop waits for a request carrying its own name.

With curl's `--resolve` option you can send one request to a chosen address while keeping the shop's name in the URL. Nobody else has to use your test settings.

## See the difference on your laptop

Run this tiny Python 3 server in one terminal. It listens only on the local loopback address and handles two requests. The response stands in for the two sites.

```python
from http.server import BaseHTTPRequestHandler, HTTPServer

class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        shop = self.headers.get('Host') == 'shop.test:8080'
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'shop build 42\n' if shop
                         else b'default site\n')

server = HTTPServer(('127.0.0.1', 8080), Site)
for request in range(2):
    server.handle_request()
server.server_close()
```

From a second terminal, try both addresses.

```bash
curl --noproxy '*' http://127.0.0.1:8080/
curl --noproxy '*' --resolve shop.test:8080:127.0.0.1 \
  http://shop.test:8080/
```

Both return HTTP 200. Only the second prints `shop build 42`. A monitoring check that records just the status code would have approved either page.

## What to put on the change sheet

Record the hostname, port, destination address and a response you can recognise on the new machine. A small release identifier works well when the home pages look identical.

The override belongs to one host and port pair. A redirect from the bare domain to www or from HTTP to HTTPS can send the next request back to the old site. Inspect the first response before following redirects and add a separate entry for each destination you intend to test. Leave certificate verification enabled for HTTPS.

Once DNS changes, repeat the check without the override. That's when you're finally testing the route your visitors take.

[curl 7.43.0 manual](https://github.com/curl/curl/blob/curl-7_43_0/docs/curl.1#L1468)
