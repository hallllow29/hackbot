---
name: program-memory
description: Read and maintain per-program memory so the hackbot gets smarter every session — stack fingerprints, what worked, dead ends, scope quirks, and already-reported bugs (dedup). Use at the START of any engagement and whenever you learn something reusable.
---

# Program-memory skill

The edge compounds: a bot that remembers a program out-hunts one that starts cold
every time. Keep a living memory per program in `knowledge/<program>.md`.

## At session start
1. Derive the program slug from scope.yaml `program:`.
2. If `knowledge/<slug>.md` exists, READ it first — load the stack, what worked,
   dead ends, scope quirks, and the reported list. Don't re-chase dead ends.
3. If it doesn't exist, copy `knowledge/_TEMPLATE.md` to `knowledge/<slug>.md`.

## During the hunt — append as you learn (keep it terse)
- Stack/fingerprints: framework, server, auth scheme, API style, WAF behavior.
- What works: a tamper/payload that produced signal, an endpoint that behaves oddly.
- Dead ends: things you tried that went nowhere — so you (and future sessions)
  skip them. A recorded dead end is as valuable as a finding.
- Scope quirks: in/out nuances, identification headers, rate limits.

## Dedup (money protection)
- Before reporting ANY finding, check the "Reported" section of the program memory
  AND `bin/kb list --status reported`. If it's substantially the same bug (same
  class + same endpoint/parameter), it's a likely DUPLICATE — flag it, don't
  resubmit. Duplicates burn reputation and pay nothing.
- When a report is submitted, add a one-line entry to the Reported section and set
  the KB status: `bin/kb set <id> status=reported`.

## Rules
- knowledge/<program>.md is git-ignored (private program details must never be pushed). Still NEVER put real credentials there. Names
  and behaviors only; creds live in env/poc.config.json.
