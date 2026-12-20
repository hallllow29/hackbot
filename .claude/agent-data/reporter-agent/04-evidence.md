# 04 — Evidence

## Request/response
- Trim to what matters: request line, Host, the 1–3 headers that matter, body; response status, the 1–3 headers that
  matter, the relevant part of the body. Mark removed parts with `…`.
- Point at the key line in prose right under the block: "Note `owner_id` is B's id, not A's."
- Redact: cookies, tokens, CSRF tokens, passwords, API keys → `<REDACTED>`. Real people's data → never present at all.

## Screenshots
- Take with Playwright from your dry run: `browser_take_screenshot` into `findings/reports/<ids>/img/NN-what.png`.
- One per key moment (the payload firing, the foreign data on screen, the callback log). 1–4 total; more is noise.
- Each gets a one-line caption: `![Account A viewing B's invoice](img/03-foreign-invoice.png)` + a sentence.
- XSS: show `alert(document.domain)` with the target domain visible in the address bar.
- Reuse specialist/triager screenshots from the evidence files when they're clear; copy them into `img/`.

## repro.sh (when the bug reproduces with curl)
Lets the triager run one command. Rules: inputs from env/args (never hard-coded cookies), prints each step and
PASS/FAIL, read-only by default, undoes anything it creates, rate-limited.
```bash
#!/usr/bin/env bash
# Reproduces: <title>.  Usage: A_COOKIE='…' B_INVOICE_ID='…' ./repro.sh
set -euo pipefail
: "${A_COOKIE:?set A_COOKIE to account A's session cookie}" "${B_INVOICE_ID:?set B_INVOICE_ID (step 2 of the report)}"
H='https://app.example.com'
echo "[1] A requests B's invoice"
r=$(curl -s -w '\n%{http_code}' "$H/api/v2/invoices/$B_INVOICE_ID" -H "Cookie: $A_COOKIE")
code=${r##*$'\n'}; body=${r%$'\n'*}
echo "    HTTP $code"
grep -q '"customer_email"' <<<"$body" && [ "$code" = 200 ] && echo "PASS: A can read B's invoice" || { echo "FAIL"; exit 1; }
```
Mention it in Steps: "Or run `repro.sh` (attached) — it does steps 3–4 and prints PASS/FAIL."
The program header (e.g. a required bug-bounty header) belongs in the script if the program requires it on all traffic —
as `-H "$BB_HEADER"` from env, not a literal that contains the hunter's username unless the program asks for it.

## poc.html (XSS / CSRF / clickjacking-with-impact)
Minimal, no external scripts, a comment at the top saying what it does. The reader opens it while logged in as the victim.
