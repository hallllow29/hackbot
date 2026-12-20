# 03 — Function-level & vertical access control

## Targets
- Role-only paths from logged-in recon (admin saw it, user didn't).
- Admin routes in JS bundles (`js.src.routes.txt`: `/admin/*`, `/settings/billing`, `/manage`, `/staff`, `/internal`), API docs
  (OpenAPI paths tagged admin), GraphQL mutations named `admin*`, `*Role*`, `impersonate*`, `export*`, `invite*`.
- Actions the UI hides from lower roles: invite members, change roles, export all users, billing changes, API key creation,
  audit logs, SSO/SCIM configuration, webhooks, integrations, feature flags, impersonation.

## Test
1. As the admin/higher account, capture the action request (read-only actions first: list users, export, view audit log).
2. `bin/authz-replay --raw admin-req.txt --owner adminA --as userA,anon` → LEAK/SAME = vertical access.
3. For state-changing admin actions (invite, role change): only targeting YOUR accounts/org, `--allow-write`, verify effect as
   the admin account afterwards; revert it.
4. No admin account? Use docs/JS to construct the request; a 200 with real data/effect as a normal user is the proof.
   A 200 with an empty body or generic page is NOT proof (SPA catch-all) — compare with a random path.

## 403 / 401 bypass families (`--variants` covers the first group automatically)
- Path normalisation: `/admin/` `/admin/.` `//admin` `/./admin` `/admin;` `/admin..;/` `/%2e/admin` `/ADMIN` `/admin%20`
  `/admin%09` `/admin.json` `/admin?` `/admin#` — front proxy vs back-end disagree.
- Rewrite headers: `X-Original-URL`, `X-Rewrite-URL` (IIS/Symfony), `X-Forwarded-Prefix`, `X-Forwarded-Path`.
- Trust headers: `X-Forwarded-For: 127.0.0.1`, `X-Real-IP`, `X-Client-IP`, `True-Client-IP`, `X-Forwarded-Host: localhost`
  (IP allowlists on admin panels).
- Method: GET denied → POST/PUT/PATCH/HEAD/OPTIONS; `X-HTTP-Method-Override`, `_method=`.
- Version / alternate API (v1, mobile, GraphQL equivalent of a REST admin route).
- Framework-specific: Spring `/admin;jsessionid=x`, `/admin/..;/`; Tomcat `..;`; Nginx `alias` off-by-slash; Express case
  sensitivity off; Next.js middleware header (10).
- Referer/Origin-based checks (PortSwigger "Referer-based access control"): add `Referer: https://host/admin`.
- Multi-step flows: step 1 checked, step 2/3 (confirm) not — call the final step directly as the lower role.

## Parameter-controlled roles
`?admin=true`, cookie `role=admin`/`isAdmin=1`, JWT claims (alg/none, unsigned — hand to auth specialist/human),
hidden form fields `<input type=hidden name=role>`, `X-Role` headers, local-storage flags only checked client-side.
