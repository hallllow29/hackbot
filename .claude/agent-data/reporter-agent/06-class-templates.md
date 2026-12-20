# 06 — Class templates (adapt, don't paste blindly)

## XSS (reflected / stored / DOM)
What you need: a browser; for stored: two accounts (A attacker, B victim) or one + a logged-out view.
Steps: (setup) where the payload goes → (attack) exact payload in a code block → (trigger) what B does (or nothing) →
You should see: `alert(document.domain)` showing `<target domain>`. Add the CSP situation in one line.
Impact: what script in that origin can do here (read B's data from /api/me, act as B, steal a non-HttpOnly token) —
only what the specialist showed or what's plainly reachable from that origin.

## IDOR / broken access control
What you need: two of your own accounts (A, B), same role (horizontal) or different roles (vertical).
Steps: B creates/has object → note `<B_ID>` → A requests it with A's session → You should see B's data →
control: A requests a random id → 404/403. Say how ids look (sequential, UUID) and where an attacker gets them.
Impact: whose data, which fields, read vs write, whether ids are guessable.

## SSRF
Steps: the parameter + your callback URL (OOB) → You should see a request from `<target IP/ASN, User-Agent>` →
internal step only if the specialist proved it (e.g. internal page title, metadata root listing — never credential paths).
Impact: what the server can reach that you can't; stop at what was shown.

## RCE / SSTI / command injection
Steps: the injection point → the SAFE proof payload (arithmetic `{{7*7}}` → `49`, `sleep` delay ×2 with a fast control,
OOB DNS/HTTP with a random marker) → You should see …. If the specialist ran `id` at an approved checkpoint, show that
output only.
Impact: "code execution as `<user>` on `<host>`" only when proven; otherwise "template injection evaluating expressions".

## Information leak / cache leak
Steps: how to make the leak happen (cache timing etc.) → where it shows → how to tell it's someone else's data, without
showing real people's data (describe the shape, use your own controlled example).

## Chains
Part A / Part B / Part C (how they connect) — chapter 02. Each part reproducible on its own with its own
"You should see"; Part C explains why A feeds B.
