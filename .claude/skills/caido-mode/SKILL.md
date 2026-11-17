---
name: caido-mode
description: Send, inspect, and replay HTTP traffic through the Caido proxy so requests land in history and can be iterated on. Use whenever you need to craft, modify, or replay a request against an in-scope target. Every send is scope-checked.
---

# Caido-mode skill

You interact with targets through the Caido proxy, never by hitting them blind. This keeps a full record and lets you replay/modify requests.

## Hard rules
- Send only via `bin/caido send <url>` — it scope-checks and rate-limits for you. Do not bypass it with raw `curl` to a target host.
- Read-leaning by default. Do not send `DELETE`, destructive `POST`/`PUT`, or anything that mutates other users' data. For a state-changing request needed to prove a bug, use a throwaway account you control and say so in the finding.

## Common moves
- Replay a saved request with a tweak:
  ```
  bin/caido send "https://api.example.com/v2/me" -H "Authorization: Bearer $TOK"
  ```
- Check the proxy/API is up: `bin/caido up`
- Pull recent history (needs CAIDO_TOKEN set): `bin/caido history 30`
- Diff two responses (baseline vs. tampered) and note status, length, and reflected input.

## Technique
- Establish a baseline response first. Change ONE thing per request (a param, a header, an ID). Compare.
- For IDOR/BOLA: capture a request as user A, replay it with user B's session/token, look for A's data.
- Keep the exact request/response bytes for anything promising — the `validator` skill will need them.

## Getting CAIDO_TOKEN
Caido running → in the UI, Settings → generate an API token, then
`export CAIDO_TOKEN=...` before launching the panes. Without it, `send` still
works through the proxy; only `history`/`gql` need the token.
