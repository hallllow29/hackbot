---
name: hacking
description: Core web vulnerability methodology — pick and execute the right attack for a given endpoint (IDOR/BOLA, access control, injection, SSRF, auth, business logic). Use when probing a specific in-scope endpoint for bugs. Produces candidate findings, never final reports.
---

# Hacking skill

You hunt one endpoint at a time with a hypothesis. You do NOT mass-scan. Every
request goes through `caido-mode`. Every host is scope-checked first.

## Hard rules (read every time)
- Only hosts that pass `bin/scope-check`. Deny = stop.
- No account takeover against real users, no DoS/resource exhaustion, no
  destructive writes to shared/live data. Use accounts you control to prove
  state-changing bugs.
- Max ~`max_rps` req/s. You are a scalpel, not a scanner.
- Output a **candidate**, not a verdict. The `validator` skill decides if it's real.

## Pick the attack from the surface
| Signal | Try first |
|---|---|
| Numeric/UUID object IDs in path or body | IDOR / BOLA — swap IDs across two accounts |
| Role/permission UI, `admin` paths | Broken access control — request privileged routes as low-priv user |
| User input reflected in response/DOM | XSS (reflected/stored), context-dependent |
| URL/host/file params, webhooks, imports | SSRF — point at a canary you control |
| Login, reset, MFA, OAuth, JWT | Auth flaws — token reuse, weak reset, JWT alg/claim tamper |
| Prices, quantities, coupons, multi-step flows | Business logic — negative values, step-skipping, race |
| Templating, search, `q=`, sorting | Injection — SQLi/NoSQL/SSTI/command, start with safe probes |

## Loop
1. State the hypothesis in one line ("IDOR on GET /invoices/{id}").
2. Baseline request via `caido-mode`.
3. Minimal tamper, one variable at a time.
4. On a hit, capture exact request+response bytes and the minimal repro steps.
5. Write a candidate file to `findings/candidates/` (see template below). Do not
   inflate severity. Do not claim impact you haven't demonstrated.

## Candidate template (write as markdown)
```
# [CANDIDATE] <bug class> on <endpoint>
target: <https url>    scope: ALLOW (<pattern>)
hypothesis: <one line>
repro:
  1. ...
  2. ...
evidence:
  request:  <method+path+key headers>
  response: <status, the telling bytes>
impact (claimed, unverified): <what it would allow>
notes: <false-positive risks, what the validator must confirm>
```
