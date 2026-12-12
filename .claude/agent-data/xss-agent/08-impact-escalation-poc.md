# 08 · Impact, escalation, PoC, report

Triagers pay for impact, not `alert(1)`. Prove the most severe *realistic* consequence
with your OWN accounts.

## Severity drivers
- **Where it runs**: the main app origin with the session > a sensitive subdomain > a
  marketing subdomain > a sandbox domain.
- **Who triggers it**: zero-click stored (feed, profile view) > one-click reflected (link) >
  needs unusual interaction > self-only.
- **What the session can do**: account settings (email/phone change), API tokens, payment,
  admin actions, other tenants' data.
- **Defences in place**: HttpOnly cookies don't stop impact. You act *as the user* via
  same-origin fetch with their cookies. Don't say "can steal cookies" if they're HttpOnly.
  Say what the session can do.

## Escalation to account takeover (demonstrate on your own two accounts)
1. Read the CSRF token from a same-origin page, then `fetch` the email-change (or
   phone/MFA/recovery) endpoint → the attacker controls the recovery channel → ATO.
2. Create an API token / OAuth grant / SSH key for the attacker.
3. Read sensitive data via the authenticated API (show it with your test account's data only).
4. Admin-role XSS (stored in a field admins view): create an admin user / change roles.
   Demonstrate only up to the request, using your own test admin if the program allows it.
Write the escalation JS as a separate, readable file in the PoC. Keep the payload itself
minimal (`import('//collector/x.js')` is not allowed against real users; for the PoC,
inline the code or load it from a file you serve, only against your own account).

## Self-XSS → real XSS
- **Login CSRF / session fixation**: log the victim into the ATTACKER's account where the
  self-XSS lives, then the payload runs. With a CSRF-able logout/login, you can even
  restore the victim's session (classic chain).
- **Cookie tossing**: XSS/header control on a sibling subdomain sets a cookie that feeds
  the self-XSS (cookie-based reflection).
- **Cache poisoning** turns a header-only reflection into a stored one (chapter 07).
- **Clickjacking + drag-and-drop/copy-paste** into a vulnerable field (needs the page to be
  frameable; weaker).
- **postMessage** from an attacker page into a self-only sink.
- **CSPT** to make the victim's client fetch your stored content.
If none of these work, self-XSS is usually out of scope. Record it in program memory
(it may chain later) and move on.

## Blind XSS
Payload with the human's collector (`$XSS_COLLECTOR`, e.g. a self-hosted XSS Hunter
or ezXSS instance), placed in fields back-office staff will read: support tickets,
contact forms, names, addresses, User-Agent/Referer on pages that log them, order notes,
and account deletion reasons. Use a unique ID per injection point and record
point → ID in the KB, so a callback days later maps to the right field. The collector
captures the URL, DOM, and screenshot of the internal page. Never take further actions
on internal systems.

## PoC requirements (hand off to poc-writer / validator)
- Exact request(s) or URL, the context, the surviving chars, and the final payload.
- Browser and version where verified (Playwright Chrome through Caido), plus whether a
  user interaction is needed.
- A **screenshot** of the alert showing `document.domain` (Playwright `browser_take_screenshot`).
- For stored XSS: who can see it (roles), where it renders, and steps with two test accounts.
- For DOM XSS: the source → sink and the code line (from the dom-xss-scan stack), plus
  the attacker page HTML if postMessage/window.name is used.
- For CSP bypasses: the policy text and the reason the bypass works.
- Impact paragraph: what an attacker achieves (ATO steps), not generic XSS text.

## KB entry
`bin/kb add --target <host> --url <url> --title "<Stored|Reflected|DOM> XSS in <feature> via <param/field>" --class "XSS (<type>)" --status candidate --notes "<context, payload, csp, interaction, impact path>"`
Then the validator re-verifies it in a clean browser session before anything is reported.

## Dedup and scope
Check the REPORTED list in `knowledge/<program>.md` and `bin/kb list`. Programs often
exclude self-XSS, XSS on sandbox domains, XSS requiring unlikely interaction, and
XSS in outdated browsers only. Rate realistically.
