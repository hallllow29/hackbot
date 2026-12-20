# 06 — Objections a triager will raise (answer each, in the report, or the finding isn't ready)

## XSS
- "Self-XSS" — does it work against ANOTHER user (link/stored/CSRF-able)? If only the attacker's own session → KILL (or chain needed).
- "Requires unlikely interaction" — clicks, drag-drop, specific browser? Auto-firing (autofocus, onerror) beats onclick.
- "Sandboxed domain / no impact" — runs on the main origin? Session cookies HttpOnly? Show a concrete impact (read user
  data via fetch, CSRF token theft, account change) — or honestly low.
- "CSP blocks it" — proof in a real current browser with the target's CSP.
- "Payload only works in Caido/curl" → not XSS until a browser executes it.

## RCE / code injection
- "Arithmetic in a template isn't RCE" — correct: SSTI without command execution is often P4/Medium. Say what's proven;
  the human decides about the CHECKPOINT step (id).
- "Delay could be network jitter" — proportional delays repeated (S and 2S), with a fast control.
- "OOB callback from a scanner/WAF" — source IP/ASN and timing tie it to the target.
- "Sandbox / container only" — state privilege level honestly.

## Access control
- "UUIDs are unguessable" — where does the victim's id leak? No leak → P4/Low, say so.
- "That data is public anyway" — show it's not visible to the attacker via the UI/normal API.
- "Both accounts are yours / same org" — fine, but show the boundary crossed (different org/tenant/role).
- "Intended: admins/members can see this" — check docs/role matrix.
- "Writes on other users' objects shown?" — only own-account proof; explain impact on real users without touching them.

## SSRF
- "Blind SSRF / DNS only is informational" — HTTP callback from target IP/UA at least; internal reach or metadata root for P2–P3.
- "Callback came from a link-preview service / third party" — attribute to the target.
- "Only external URLs" — external-only SSRF is P5 unless it bypasses something (IP allowlist, internal DNS).

## Any class
- "Out of scope asset" · "duplicate" · "no security impact" · "reporter caused harm" (spam, DoS, real-user data accessed).
