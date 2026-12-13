---
name: access-control
description: Hunt broken access control — IDOR/BOLA, missing function-level authz, horizontal/vertical privilege escalation, tenant isolation breaks. The highest-ROI bug class in bug bounty. Scope-checked, through the proxy, cross-account.
---

# Access-control skill

Most paid bounties are access control. You need (at least) two identities to prove it.

## Hard rules
- `bin/scope-check` + `bin/caido send`. Non-destructive. Use accounts you control
  (ask the human for a 2nd test account / token if needed).

## IDOR / BOLA
- Find object references: numeric IDs, UUIDs, slugs, hashes, base64 blobs, GraphQL
  node IDs, filenames.
- As user A, capture the request. Replay it with user B's session/token. Does B
  get A's object? That's IDOR. Also try: unauth'd, sibling tenant, deleted object,
  guessable neighbor IDs (id-1, id+1), UUID in a response reused elsewhere.
- Methods matter: a GET may be protected but PUT/PATCH/DELETE on the same object not.

## Function-level / vertical
- Request admin/privileged endpoints as a low-priv user. Try: hidden admin routes
  from JS, HTTP method override, force-browsing, mass-assignment of `role`/`isAdmin`
  in a profile update.

## Tenant isolation
- Multi-tenant apps: swap org/tenant/workspace IDs in path, body, headers,
  subdomains. Cross-tenant read/write is critical.

## Proving it (for the PoC)
- Capture BOTH identities' exact requests and the leaked data. The validator and
  the PoC generator need: victim object, attacker identity, the single changed
  field. Record CVSS (usually PR:L, C:H → Medium/High) in the KB.
