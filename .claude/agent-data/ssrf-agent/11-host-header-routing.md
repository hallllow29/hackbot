# 11 — Host header & routing-based SSRF

Reverse proxies / load balancers that route on the `Host` header (or an absolute request line) can be made to send YOUR
request to an internal host (James Kettle, "Cracking the Lens", 2017; PortSwigger routing-based SSRF labs).
- `Host: CANARY` → callback from the proxy = routing SSRF. Then `Host: 127.0.0.1`, `Host: internal-name`, `Host: 192.168.0.X`
  (≤5 named/evidenced targets).
- Absolute URL in the request line: `GET http://CANARY/ HTTP/1.1` with a valid Host → some proxies route on the line.
- Ambiguity: duplicate Host headers, `Host: valid:@CANARY`, `X-Forwarded-Host`, `X-Host`, `Forwarded: host=`.
- Connection-state: first request with valid Host on a keep-alive connection, second with internal Host (PortSwigger
  "Host validation bypass via connection state attack") — needs raw sockets / Caido replay with connection reuse.
- Also apps that BUILD URLs from Host: password-reset links (→ auth issue, human), server-side callbacks to "self".
Proof: callback from proxy IP; internal admin page title via routed request. Never route to third parties.
