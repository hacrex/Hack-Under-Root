---
id: hur-2026-nginx-streaming-ai-responses
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- NGINX
- Local AI
- Reverse proxy
description: Use a slow three-line response to locate buffering between an inference server and the browser. Compare direct and proxied output with curl.
---

# Why an AI answer arrives all at once behind NGINX

On the model server, words appear one by one. Through the application URL, the screen stays blank and then a paragraph lands in one piece. Before paying for a faster GPU, replace the model with a server that takes exactly the same deliberate pause between every line.

## Make the pauses obvious

Save this Python example as `ticks.py` and run it on a development machine. It listens on loopback and emits three small records about a second apart.

```python
from http.server import BaseHTTPRequestHandler, HTTPServer
from time import sleep

class Ticks(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson")
        self.end_headers()
        for n in range(3):
            self.wfile.write(('{"tick":%d}\n' % n).encode())
            self.wfile.flush()
            sleep(1)

HTTPServer(("127.0.0.1", 18080), Ticks).serve_forever()
```

First run `curl -NsS http://127.0.0.1:18080/ticks`. The capital N disables curl's own output buffering. If the lines already arrive together, check your terminal or the program capturing its output before changing NGINX.

## Change one setting on a test route

Inside a disposable NGINX server listening on `127.0.0.1:18081`, compare this location with the same block using `proxy_buffering on`.

```nginx
location = /ticks {
    proxy_pass http://127.0.0.1:18080;
    proxy_buffering off;
}
```

Validate and reload the test configuration after each change. Run `curl -NsS http://127.0.0.1:18081/ticks` both times. With buffering enabled, these tiny writes can collect until the upstream closes. Switching it off lets NGINX pass the response along as it receives it. In a loopback test with NGINX 1.28.3, curl received all three lines at 3.01 seconds with buffering on. With it off, the lines arrived at 0.01, 1.02 and 2.02 seconds. The upstream still spent about three seconds on the request. Larger writes can behave differently because they fill a buffer sooner.

`proxy_request_buffering` controls the other direction. Changing it for this GET request won't help you see the first line sooner.

## When curl streams and the page doesn't

Look for a browser client waiting on `response.text()`, which reads the whole body. Check the real application's compression and any additional proxy too. Test one hop at a time.

Keep the adjustment specific to streaming routes. With less buffering, a slow reader can keep upstream resources occupied longer. Test a client that pauses mid-answer before applying the change to every download on the site.

[NGINX proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) · [curl manual](https://curl.se/docs/manpage.html) · [Response.text()](https://developer.mozilla.org/en-US/docs/Web/API/Response/text)
