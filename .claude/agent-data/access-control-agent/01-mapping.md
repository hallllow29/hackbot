# 01 — Mapping: the matrix before the attack

## Inputs (never re-enumerate what recon has)
- `findings/recon/<apex>/authz.targets.md` — hosts ranked by authz surface: role-only paths, object references, id params,
  privileged routes, 401/403 paths, client-side authz checks.
- `auth.md`, `urls.auth.<account>.txt` — what each test account sees when logged in.
- `js.src.routes.txt` (SPA routes incl. admin), `js.src.endpoints.txt`, `js.src.authz.txt` (isAdmin / role === / can() —
  the FRONT-END decides → does the server?), OpenAPI/Swagger/GraphQL introspection found by recon.
- `bin/hyp tried <host> --class idor` / `--class access-control` — don't repeat.

## Build the matrix (write it in your notes / test plan)
| object type | endpoints (R / W / D / actions) | id format | owner A sample | owner B sample | roles allowed |
For each object type, list EVERY operation: read, list, update, delete, share, export, download, comment, approve, invite,
archive, restore, duplicate, move, transfer ownership. Writes and actions are where checks are forgotten.

## Get two of everything
- Two accounts in DIFFERENT tenants (org/workspace) AND, if possible, two roles in the SAME tenant (admin + member).
- Create one object of each type in each account (invoice, project, document, comment, API key, webhook…).
  Record ids in `bin/accounts` "markers" only if they're not secret (ids, emails of YOUR accounts are fine).
- Missing second account / role → `needs_human: "need account in a second org for <host>"` and test only what one account can
  prove (anonymous access, function-level as user vs admin docs).

## Capture requests the right way
- Walk the feature as owner in the browser (Playwright through Caido) → requests land in Caido history.
- Save the interesting ones raw (`findings/authz/<host>/req-<name>.txt`) → `bin/authz-replay --raw`.
- Note every place the id appears: path, query, JSON body, nested JSON, headers (`X-Account-Id`, `X-Tenant`), cookies,
  GraphQL variables, multipart fields, WebSocket messages.

## Tells that authorization is done in the wrong place
- Front-end hides buttons by role (js.src.authz.txt) but API accepts the call.
- IDs in requests that the server could derive from the session (`user_id` in a "get my profile" body).
- Different microservices behind one gateway (paths with different `Server`/error formats) — each checks differently.
- "Legacy", "v1", "mobile", "internal" API prefixes still routed.
