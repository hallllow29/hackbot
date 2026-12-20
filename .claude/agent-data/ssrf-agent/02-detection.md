# 02 — Detection: does the server fetch?

## Canary first (bin/ssrf-probe does it)
- `bin/oob start` once; `bin/ssrf-probe '<url with FUZZ>'` → unique host per sink. Or a self-hosted logger: `--canary/--hits`.
- **FULL-READ**: the response contains your canary's body (interactsh returns the reversed id; your server a marker) → you
  can read what the server fetches = strongest SSRF.
- **BLIND (HTTP)**: an HTTP callback from the target's IP/UA → server-side fetch confirmed, response not shown.
- **DNS-only callback**: the name was resolved — weaker (resolvers, pre-fetch validators, email scanners also resolve).
  Report DNS-only as a lead unless you also get HTTP or another oracle.
- Check WHO called: source IP in the target's ASN/cloud, User-Agent (`Java/`, `python-requests`, `Go-http-client`, `curl`,
  `HeadlessChrome`, `wkhtmltopdf`, `Slackbot-LinkExpanding`) — it tells you the library (→ 07 schemes, 03 parser quirks).
- Beware third parties: link-preview services (Iframely, Embedly), CDNs and security scanners fetch too → callback from THEIR
  IP is not the target's SSRF.

## Blind oracles (when nothing is reflected)
| oracle | read |
|---|---|
| status / error text | `connection refused` vs `timed out` vs `200` vs `invalid content-type` per destination |
| timing | open port answers fast, filtered port waits for timeout (compare against 192.0.2.1 unroutable control) |
| size / delivered flag | webhook "delivered: true/false", import "0 items" vs error |
| redirects | your canary 302s → internal; whether the app follows (and with which method) |
Prove the oracle with a KNOWN-open and KNOWN-closed pair (your canary port vs a closed port on your canary), then apply to ≤5
internal ports. Never sweep ranges.

## Store-then-trigger sinks
Webhook URL saved now, fetched on an event; avatar URL fetched by a worker later; PDF rendered by a queue. Keep `bin/oob hits`
open for minutes, trigger the event (test button, place an order on YOUR account), note which component called.
