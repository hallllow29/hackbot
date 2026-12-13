---
name: poc-writer
description: Write a complete, triager-ready proof-of-concept for a validated finding — cross-platform (Windows/macOS/Linux), runnable with zero tools, with credentials passed cleanly (never hardcoded). Use after a finding is validated, before reporting.
---

# PoC-writer skill

Goal: the triager reproduces the bug by doing almost nothing. They should not
have to write code, install tools, or understand the attack. You deliver a
finished package; they click or run one thing.

## Build it
1. `bin/poc <F-ID>` — scaffolds `poc/<F-ID>/` (index.html, poc.py, poc.config.json, README.txt).
2. FILL the FILL-ME sections in BOTH `poc.py` and `index.html` with the exact,
   minimal reproduction for THIS bug: the precise request(s), the single tamper,
   and the proof condition (what in the response proves it — a marker, a status,
   leaked data only the victim should see).
3. Keep it MINIMAL and NON-DESTRUCTIVE: the least action that proves impact. No
   mass actions, no real money, no destroying data. Prove, don't exploit at scale.

## Cross-platform rules
- `poc.py` uses the Python STANDARD LIBRARY ONLY (urllib, json, ssl) — never
  `requests` or anything needing pip. It must run on Windows (`py poc.py`),
  macOS, and Linux unchanged.
- `index.html` must be fully self-contained (no external scripts/CDNs) so it runs
  by double-clicking, on any OS, no install. Use it for browser-demonstrable bugs
  (XSS, CSRF, credentialed IDOR); note the CORS caveat and point to poc.py as the
  fallback for cross-origin APIs.
- `README.txt` gives both paths in plain language for all three OSes.

## Credentials — pass cleanly, never hardcode
- Real/test credentials go ONLY in `poc.config.json` (gitignored) or the browser
  fields — NEVER in poc.py, index.html, the report, or the KB.
- If the bug needs an account, the reporter (the human) can supply a test account:
  the triager pastes those creds into the config/fields. Say so in README.
- For account-specific bugs, parameterize attacker vs victim in the config so the
  triager can plug in their own two accounts if preferred.

## Verify before you ship
- Dry-run the logic mentally against the captured request/response bytes. The
  proof condition must key off something that is ONLY true when the bug fires
  (not a generic 200). Update the KB entry note with `poc: poc/<F-ID>/`.
