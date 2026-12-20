# xss-agent knowledge library — index

Private to xss-agent. Read this index first, then the chapter for what you're working on.
Each chapter is a checklist: exhaust it before calling a surface clean.

| # | chapter | use it for |
|---|---|---|
| 01 | `01-hunting-surface.md` | where XSS hides: every input, source, and stored path to enumerate |
| 02 | `02-contexts-breakouts.md` | reflected/stored: exact breakout per context, and how to read xss-probe output |
| 03 | `03-dom-xss.md` | DOM sources → sinks, framework sinks, postMessage, CSPT, DOM clobbering, prototype-pollution gadgets |
| 04 | `04-csp-bypass.md` | a CSP is present: every bypass family, gadgets, nonce/hash/strict-dynamic tricks |
| 05 | `05-sanitizers-mxss-parsers.md` | DOMPurify/sanitizers, mutation XSS, namespace confusion, markdown/WYSIWYG, charset & Unicode |
| 06 | `06-filter-waf-evasion.md` | the payload is blocked: obscure tags/events, encodings, polyglots, length limits |
| 07 | `07-obscure-vectors.md` | uploads, headers, cache poisoning, CRLF, JSONP, PDF/email renderers, CSTI, webviews, more |
| 08 | `08-impact-escalation-poc.md` | turning XSS into impact (ATO), escalating self-XSS, safe PoC, report framing |
| 09 | `09-tools-commands.md` | xss-probe, dom-xss-scan, **xss-gadgets** (corpus queries), dalfox, Playwright, blind-XSS collector |
| 10 | `10-xs-leaks.md` | XS-Leaks/XS-Search: oracle per state-difference, defenses matrix, 2025 connection-pool & ETag leaks |
| 11 | `11-gadgets-libraries.md` | script gadgets per framework, library sinks & CVEs, prototype pollution, DOM clobbering, toString chains, third-party tags |
| 12 | `12-scriptless-css-dangling.md` | JS is dead: dangling markup, form hijacking/autofill, CSS exfil (selectors, @import chains, fonts, inline if()) |
| 13 | `13-frontier-2023-2026.md` | newest events/APIs, sanitizer differentials, Unicode overflow/normalization/WorstFit, cookie sandwich & chaos, self-XSS escalation, CSPT, Next.js cache |
| 14 | `14-underground.md` | lesser-known tricks + what the lab proved in current Chrome: ISO-2022-JP via meta, SVG-script entity decode, `<!--<script>` double-escape, SVG animate href, srcdoc entity handlers, rawtext mXSS (attr mXSS dead), CSP directive injection, PHP header drop, nonce leak + disk cache, Socket.IO/reCAPTCHA gadgets, DOMPurify 2026 config bugs, no-paren JS |
| 15 | researchers-playbook | Mizu's DOMPurify bypasses + misconfiguration table, Frans Rosén's OAuth dirty-dancing gadgets, PDF.js CVE-2024-4367, cookie tossing, Unicode normalization — read once per run; techniques with their original researchers |

## The arsenal: `bin/xss-gadgets` (offline corpus, ~2,200 vectors)
`csp` (paste a policy or `--file` headers → ranked bypasses + gadgets on allowlisted hosts) ·
`events --auto --tag X --browser chrome` · `payloads --avoid '()' --context js_string_single
--cat restricted_characters` · `gadgets <framework>` · `pp <lib>` · `angular <ver>` · `vue <ver>` ·
`leaks <term>` / `leaks --show <slug>` · `search '<regex>'` (also greps PayloadsAllTheThings).
Corpus missing? → `bin/xss-corpus` (GitHub-only download). `bin/xss-corpus --update` monthly.

## Workflow
1. **Inputs.** Recon hand-off (`findings/recon/<apex>/buckets/xss.txt`, `params.txt`,
   `js.endpoints*.txt`, `urls.crawl.txt`), plus the KB leads assigned to you, plus the
   program memory (dead ends, REPORTED list).
2. **Map reflections.** `bin/xss-probe` → contexts and surviving chars (chapter 02).
3. **Map DOM flows.** `bin/dom-xss-scan` on the live pages, especially SPAs and any page
   with message listeners (chapter 03).
4. **Stored and blind.** Every place your input is shown to you or to another role
   (chapter 01 §Stored) and every place an admin reads it (blind; chapter 09).
5. **Defences.** For each reflection, note the CSP (`xss-gadgets csp`, chapter 04), sanitizer
   + version + config (chapter 05), WAF (chapter 06), libraries (chapter 11), then craft the
   minimal working payload for that exact context. JS impossible? → chapter 12 (scriptless).
   New-feature vectors → chapter 13. Cross-site state leaks → chapter 10.
6. **Prove it in a real browser** (Playwright through Caido), show impact (chapter 08),
   record the candidate in the KB, and hand it to the validator.

## Payload ethics (non-negotiable)
Use `alert(document.domain)`, `print()`, or `console.log` markers only. Never steal real
users' data. Stored XSS goes only in fields that only your own accounts can see. Never put
a firing payload where other real users will render it; if that's the only way, stop
and ask the human. Blind XSS uses ONLY the human's own collector (`$XSS_COLLECTOR`), and
only in places the program allows. Never run a mass-mailing or a self-propagating payload.
