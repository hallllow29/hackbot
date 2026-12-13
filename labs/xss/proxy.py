#!/usr/bin/env python3
"""Stand-in for Caido during lab runs: forwards plain-HTTP requests to ONE localhost port only,
logs each request and whether the hackbot header was present. Anything else -> 502."""
import http.server, sys, urllib.request, urllib.error
PORT, TARGET, LOG = int(sys.argv[1]), sys.argv[2], open(sys.argv[3], "a", buffering=1)   # TARGET = 127.0.0.1:18400
HDR = sys.argv[4] if len(sys.argv) > 4 else "X-Hackbot-Lab"
class P(http.server.BaseHTTPRequestHandler):
    def fwd(self, method):
        if not self.path.startswith(f"http://{TARGET}/"):
            LOG.write(f"BLOCKED {method} {self.path}\n"); self.send_response(502); self.end_headers(); return
        LOG.write(f"{method} {self.path} hdr={'yes' if self.headers.get(HDR) else 'NO'}\n")
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0)) if method == "POST" else None
        hdrs = {k: v for k, v in self.headers.items() if k.lower() not in ("proxy-connection", "connection", "host", "accept-encoding")}
        try:
            r = urllib.request.urlopen(urllib.request.Request(self.path, data=body, headers=hdrs, method=method), timeout=10)
            code, data, hs = r.status, r.read(), r.headers
        except urllib.error.HTTPError as e:
            code, data, hs = e.code, e.read(), e.headers
        except Exception:
            self.send_response(502); self.end_headers(); return
        self.send_response(code)
        for k, v in hs.items():
            if k.lower() not in ("transfer-encoding", "connection", "content-length"): self.send_header(k, v)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self): self.fwd("GET")
    def do_POST(self): self.fwd("POST")
    def do_CONNECT(self): self.send_response(502); self.end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), P).serve_forever()
