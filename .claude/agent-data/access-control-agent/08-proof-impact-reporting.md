# 08 — Proof, impact, reporting

## The proof every triager accepts
1. Two accounts YOU own (named in the report as "attacker account" and "victim account" — both yours).
2. Victim's object created by you, with a unique marker (e.g. invoice note "HBX-VICTIM-7731").
3. Request as attacker (attacker's session) for victim's object → response containing the victim marker.
4. Control: the same request without session → 401; attacker's own object → their data. Shows it's not public.
5. For writes: victim's object before/after, viewed as the victim.
Raw request/response pairs from `bin/authz-replay` output + `findings/authz/<F-id>/` files.

## Never
Touch real users' data or ids (stop at the first response that shows a real user's data; report that one response, masked).
Sweep id ranges / enumerate. Delete or change objects you don't own. Keep data you saw (mask PII in reports: `a***@…`).
Use admin/impersonation features against real accounts.

## "But UUIDs are unguessable" — answer it in the report
Show where the victim's id LEAKS (chapter 11): another endpoint, emails, public pages, invitations, logs, JS, URLs shared in
the app. If no leak: still report (BOLA with unguessable ids is often Medium/Low by program policy) — state it honestly.

## Severity (CVSS 3.1 starting points; adjust by data sensitivity)
- Read PII/financial data of any user, ids enumerable or leaked: `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` = 6.5 (High in many
  programs when mass-exploitable; some score S:C for cross-tenant).
- Modify/delete other users' data: add I:H (8.1) / A:H.
- Vertical escalation to admin / cross-tenant admin: C:H/I:H (8.8), S:C if tenant boundary (9.9).
- Unauthenticated (PR:N) variants: +1–2 points.
- Unguessable ids with no leak: AC:H (5.3-ish) — say so.

## Report — findings/authz/<F-id>/
`request-attacker.txt`, `response-attacker.txt` (victim marker visible), `request-control.txt`, `steps.md` (create both accounts'
objects → attacker request → observed), `screenshot.png` when UI-based. Title: `IDOR in <operation> <object> allows <role>
to <read/modify> other <users/orgs>' <data>`. Root cause: "the endpoint checks authentication but not that <object> belongs
to the caller's <org/user>". Remediation: object-level check tied to the session's principal, deny by default.
