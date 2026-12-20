# 02 — Thinking in chains

## 1. Attacker model first
Who is the attacker (anonymous / any registered user / low-priv employee / other tenant)? Who is the victim (any user /
staff / admin / a specific tenant)? What does the attacker start with? Write it down; every chain must start there.

## 2. What the bug GIVES
State it as a capability, not a class: "run JS on app.example.com", "make the server fetch a URL", "learn other users'
order numbers", "make the victim's browser send a GET with cookies", "read a response cross-origin", "control
content on assets.example.com". Capabilities chain; class names don't.

## 3. What it NEEDS to hurt someone
The triager's note usually says it: "needs the victim's UUID", "only the attacker's own session", "DNS callback only",
"no sensitive action reachable", "requires a click". That need is your search target.

## 4. Where the missing piece could come from (in this order)
1. **Other findings and leads** on the same program (packet: chain partners, ✓ half-recipes).
2. **Recon facts**: OAuth endpoints and redirect params, upload/webhook/import features, cache headers, postMessage
   listeners, GraphQL, JS-revealed endpoints, archived URLs (ids in old URLs), source maps.
3. **The app's normal features**: share links, invitations, exports, notifications, public profiles, search,
   autocomplete, "recently viewed", referral codes, emails that contain ids, PDF/receipt URLs, support chat.
4. **Stack behaviour** (chapter 05): what this framework/IdP/CDN does by default.
5. **Disclosed reports** of the same chain (`bin/reports search`).

## 5. Rank
(impact if it works) × (likelihood, given what you know) ÷ (requests to prove). Prefer chains whose every link is
already proven except one.

## 6. The "so what" test
For each chain finish the sentence: "An attacker can ___ to ___ without ___." If the blank after "to" isn't a
person or their data/money/account/action, it isn't impact.

## Common reframes that turn N/A into valid
- Open redirect → "steals OAuth codes" (if an OAuth flow on an allowed redirect_uri host passes through it).
- UUID IDOR → "with the id from <leak>" (export, share link, notification email, GraphQL node, public page, archive).
- Self-XSS → "planted via CSRF" / "executed via login CSRF" / "triggered via cache".
- Blind SSRF → "reaches internal <service> (oracle)" or "via redirect, reads <root>".
- CORS with credentials → "read via XSS/takeover on a trusted subdomain".
- Leaked key/token → "proves <scope> with one harmless call".
- Missing rate limit → never by itself; only with a concrete brute-forceable secret of small space AND the program allows it.
