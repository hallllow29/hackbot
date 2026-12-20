# 04 — Multi-tenant isolation (orgs, workspaces, teams, projects)

The most valuable access-control bugs in SaaS: one customer reading/acting in another customer's tenant.

## Where the tenant comes from — attack each source
| source | test |
|---|---|
| path `/orgs/{org}/…` | swap to B's org id; keep A's object ids, swap only the org; mismatched org/object pairs |
| header `X-Org-Id`, `X-Tenant`, `X-Workspace` | change it while keeping A's session; add it when the app doesn't send it |
| subdomain `acme.app.com` | call B's subdomain with A's session (cookie scoped to parent domain?) |
| session "current org" switch endpoint | switch to B's org id (`POST /session/org {id}`) |
| JWT claim `org_id` | (auth specialist) — note it |
| body field `organization_id` on create | create an object INSIDE B's org (write-into-tenant) |

## Invites & membership
- Invite acceptance: accept B's invite link while logged in as A (token not bound to email?); reuse an accepted invite;
  invite tokens predictable/leaked in responses; invite yourself with a higher role than the inviter has.
- Role assignment: member changing own role (`PATCH /members/{me} {"role":"owner"}`); member inviting with `role=admin`.
- Removal: removed member's session/API key/webhook still works (06).
- Domain auto-join: sign up with an email on B's verified domain? (needs an email you control — usually not possible; note).

## Sharing
Shared links (`/share/<token>`) after sharing is disabled; "anyone with the link" ids derived from object ids; share to
"public" then revoke; share permission levels (viewer calling editor endpoints).

## Cross-tenant via integrations
Webhooks/integration configs referencing another tenant's resources; SCIM/SSO config endpoints; billing/subscription objects;
support/impersonation features; exports/reports that take a tenant parameter; search/autocomplete endpoints (often query
across tenants — search for B's unique marker string as A).
