---
name: deep-recon
description: Go beyond basic enumeration — certificate transparency, historical URLs (Wayback), leaked secrets, forgotten/dev/staging hosts, and archived parameters. Use to find attack surface competitors miss. Scope-checked, mostly passive.
---

# Deep-recon skill

Basic recon finds the live site everyone sees. Deep recon finds the forgotten
staging box, the archived endpoint with a debug param, and the leaked key — where
uncontested bugs live.

## Hard rules
- Everything scope-checked. Passive sources (crt.sh, Wayback) don't touch the
  target; active probing of discovered hosts goes through `bin/caido` at the rate limit.

## Run the passive sweep first
1. `bin/osint <apex>` — certificate-transparency subdomains (crt.sh) + historical
   URLs (Wayback/CDX), already scope-filtered. The `*.wayback.interesting.txt`
   output (params, /api, upload, redirect, token) is pure signal.
2. `bin/recon <host>` on any newly discovered live host (feeds the normal pipeline).
3. `bin/secrets` — trufflehog + regex over collected JS/responses/recon for leaked
   keys and tokens. Verified hits auto-seed the KB.

## Then mine deeper
- **Archived params**: Wayback URLs reveal parameters the live app hides — test
  each against the live endpoint (they often still work).
- **Dev/staging/forgotten hosts**: `dev`, `staging`, `test`, `uat`, `old`, `legacy`,
  `api-v1` subdomains — weaker auth, debug on, stale code.
- **JS source maps** (`.js.map`) — reconstruct original source, find endpoints/logic.
- **GitHub/org leaks**: if `gh` is available, dork the org for leaked endpoints,
  configs, and secrets in public repos (hand real secrets to `secrets`/KB).
- **Subdomain takeover**: dangling CNAMEs to unclaimed services (dnsx + fingerprint).

## Feed forward
Every discovered endpoint/host → a KB lead with a bug-class hypothesis. Deep recon
is a lead factory for the exploit skills; keep it running when the matrix empties
(see persistence).
