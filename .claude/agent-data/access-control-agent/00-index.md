# access-control-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | mapping | intake: build the object × role × tenant matrix for a host before testing anything |
| 02 | idor-bola | any object reference (id, uuid, slug, filename, key) — horizontal access |
| 03 | function-level-vertical | admin/privileged routes, 401/403, role-only paths — vertical access, 403 bypasses |
| 04 | multi-tenant | orgs/workspaces/teams/projects, invites, sharing, membership changes |
| 05 | graphql-modern-apis | GraphQL, REST↔GraphQL parity, gRPC-web, WebSockets, batch/bulk/export APIs |
| 06 | state-lifecycle | revocation: removed members, downgraded roles, deleted objects, old sessions/tokens, cached data |
| 07 | mass-assignment | writable fields you shouldn't control (role, org, owner, plan, verified, price) |
| 08 | proof-impact-reporting | before writing anything: two-account proof, impact, CVSS, "UUIDs are unguessable" answers |
| 09 | commands | every tool + one-liner |
| 10 | frontier-2023-2026 | middleware/proxy authz bypasses (Next.js CVE-2025-29927), path-normalisation differentials, ORM leaks, parser differentials, cache deception, AI/agent features |
| 11 | id-sources | an endpoint needs SOMEONE ELSE's id: where ids leak (yours → theirs) |
| 12 | disclosed-patterns | what paid IDOR/access-control reports looked like (mined from the report library) |
| 13 | researchers-playbook | Sam Curry's employee/dealer-portal patterns, Intigriti's 9 IDOR techniques (JSON globbing, content-type, static keywords, second-order), elttam ORM leaks per stack, Haddix's six questions, email-atom splitting — read once per run; techniques with their original researchers |

## The order that pays
1. Role-only paths from logged-in recon (`authz.targets.md` "role-only") — call them as the lower role (03).
2. Every object endpoint the owner can read → replay as the other account (`bin/authz-replay`) (02).
3. WRITE/DELETE/ACTION endpoints on objects (update, share, invite, export, approve) — often less protected than reads.
4. Old/undocumented API versions, mobile APIs, GraphQL vs REST for the same object (05).
5. Tenant boundary: org switch headers/params, invites, shared links (04).
6. Lifecycle: removed member still has access? downgraded admin still can? (06)
7. Mass assignment on profile/org/object updates (07).

## Rules that never bend (detail in 08)
Only YOUR test accounts (≥2, by name via `bin/accounts`). Never read, change or delete real users' data — if an endpoint
would expose a real user, stop after the first response proves it and don't iterate. State-changing tests only on objects
owned by your accounts. No enumeration sweeps over ID ranges (prove with your OTHER account's object).
