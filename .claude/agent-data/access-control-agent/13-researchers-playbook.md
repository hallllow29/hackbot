# 13 — Researchers' playbook (distilled from primary write-ups, read 2026-12)

## Sam Curry & team — auto-industry / Subaru research (2023, 2025)
The pattern behind dozens of critical authz bugs: **customer apps are hardened; employee/dealer/admin portals are not.**
- Find them: CNAME chains of customer hosts (`my.x.com` → `mys.prod.xcs.com` → sibling `portal.prod.xcs.com`), subdomain
  titles ("Admin Portal"), JS bundles (API base, keys, routes, ROLE NAMES), mobile-app API maps → pivot to the web equivalents,
  API descriptors (`/rest/api/application.wadl`, swagger).
- Bug shapes seen repeatedly:
  | shape | example |
  |---|---|
  | wildcard / partial search on user APIs | `GET /reset/api/users/example*` → user ids |
  | lookup by a public identifier | VIN, email, phone, plate → owner PII / vehicle actions |
  | reset without token | `POST /forgotPassword/resetPassword.json {email,password,passwordConfirmation}` |
  | OTP/2FA value exposed by an API | `GET /rest/api/chains/accounts/:id/totp` |
  | client-side-only 2FA / modal | remove the modal → API answers |
  | role/type field writable (mass assignment) | `"type":"CONSUMER"` → role from JS (`CORPORATE`); role ids enumerable |
  | self-assign roles | `POST /Users/:id/Roles` |
  | back-office API with key from JS | `GET /back-office/auth/bo-users` |
  | 403 blocklist on path words | `/%0dadmin` → 200 (403-vs-404 oracle tells you the blocklist) |
  | self-signup on a side app sharing the corporate directory | then log into SSO-gated apps |
  | add yourself as "authorized user" to someone's object | no owner notification |
  Bounty-safe version: do all of this only with YOUR accounts/objects; for reset/2FA/SSO findings stop at the first proof and
  hand to the human (auth class). Never touch real customers' vehicles/accounts — one masked response proves it.

## Intigriti (blackbird-eu, 2024) — nine IDOR techniques
basic numeric swap · parameter pollution (first/last/concatenated wins) · **JSON globbing**: replace the id with
`[1234,1235]`, `true`, `*`/`%` (careful), `00001235`, `-1`, `1235.0`, `"1234,1235"` · method switch (GET→POST) ·
**Content-Type switch** (JSON ↔ form ↔ XML takes a different code path) · deprecated API versions · **static keywords**
(`me`/`current` → your numeric id works? → then the other account's) · UUID leaks (public profiles/avatars, signup/reset
forms, share links, unsubscribe forms, in-app messages, Wayback, search engines) · **second-order IDOR** (an id stored now and
used later by a scheduled job/export — set it to the other account's id, wait for the job).

## elttam (Alex Brown) — "ORM Leaking More Than You Joined For" (Top 10 2025 #2)
Search/filter features that let the user choose the FIELD and/or OPERATOR leak hidden columns (password hashes, reset tokens,
API tokens, TOTP secrets) or other tenants' rows. Find: filter/sort/search params with field names, `__`, nested objects.
| stack | shape |
|---|---|
| Django | `?created_by__user__password__startswith=a` (dynamic `**kwargs` lookups) |
| Beego (Harbor CVE-2025-30086) | `q=email=~x` → `email__icontains`; `email__password__startswith` bypassed a deny-list |
| Prisma + Express extended parser | `resetToken[not]=E` (query or urlencoded) → `{resetToken:{not:'E'}}`; JSON cookie `j:{"not":"E"}` |
| OData (EF) | `$expand` to `CreatedBy` reaches the User entity; with functions disabled, `eq`/`gt`/`lt` still leak by comparison |
| Ransack (Rails) | `q[user_password_digest_start]=` (all attributes searchable by default in old versions) |
| custom Sequelize operator mappers, Directus (CVE-2025-64748 token/tfa_secret searchable), Strapi, Label Studio | |
Oracle: true/false = result count / empty list; character-by-character with startswith, or `gt/lt` comparisons (mind
collation: MySQL/MSSQL case-insensitive, SQLite binary, Postgres locale). Proof: leak a value from YOUR OTHER account
(e.g. its reset token you just requested, or its email) — never real users' secrets. Tools: elttam semgrep-rules, plormber.

## Haddix — the six app-analysis questions (ask them per app, write the answers in the test plan)
1. How does the app pass data (params vs method+path)? 2. Where/how does it reference users (uuid/id/email), and does it check
the session matches? 3. Multi-tenant / multi-role? Can a lower role see admin things? 4. Unique threat model (what's
precious here)? 5. Past vulns/attacks against this system? 6. How does it handle XSS/CSRF/injection, and how to bypass?
"Most of the good stuff is beyond authentication" — recursive content discovery under 401 paths finds unprotected children.

## Gareth Heyes — "Splitting the email atom" (PortSwigger 2024)
RFC-valid email addresses that parsers route differently (encoded-words `=?utf-8?q?…?=`, unicode overflows, quoted local parts)
bypass "only @company.com can join this org/SSO" checks → access to tenants/workspaces by email domain. Test only with
addresses at domains YOU control; it's an auth/tenant boundary bug — coordinate with the human.
