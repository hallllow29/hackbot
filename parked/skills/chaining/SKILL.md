---
name: chaining
description: Combine multiple findings (and low-severity quirks) into a single higher-impact exploit chain. Use when the KB has several leads/candidates on one target — chains pay far more than their parts. Scope-checked, non-destructive.
---

# Chaining skill

The biggest bounties are usually chains, not single bugs. A self-XSS is nothing;
self-XSS + a CSRF + a login-CSRF becomes account takeover. Think in chains.

## Method
1. List everything you know on the target from the KB (`bin/kb list`), including
   low/info items and "quirks" you noted but dismissed.
2. Look for links where one bug's output is another's input:
   - **Open redirect / weak `redirect_uri`** + OAuth → token theft → ATO
   - **SSRF** + cloud metadata → credentials → infra access
   - **IDOR read** + **IDOR write** → full account/tenant control
   - **Reflected XSS** + no CSRF protection + sensitive action → ATO
   - **Info leak** (IDs, emails, tokens) feeding an **access-control** bug
   - **Subdomain takeover** + cookie scope → session theft
   - **Cache poisoning** + XSS → stored, wide-impact
   - **File upload** + path/extension bypass → stored XSS or RCE
3. Build the shortest chain that reaches high impact (ATO, RCE, mass data access).
4. Prove each hop minimally and non-destructively; capture the end-to-end flow.

## Record
- Add a KB entry for the CHAIN itself with the elevated CVSS (the chain's impact,
  not the weakest link), OWASP, and references to the component finding ids in
  notes. The PoC should walk the full chain so the triager sees the real impact.

## Mindset
Never discard a low/info finding — file it in the KB as a potential chain link.
Re-run this skill whenever new findings land; a new bug may complete an old chain.
