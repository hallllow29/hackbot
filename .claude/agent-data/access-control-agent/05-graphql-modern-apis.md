# 05 — GraphQL & modern APIs

## GraphQL
- Schema: introspection (if on) or field suggestions ("Did you mean…") / clairvoyance-style recovery; JS bundles contain
  persisted queries and operation names.
- `node(id:)` / `nodes(ids:)` with global ids (base64 `Type:123`) — decode, swap type and number; often bypasses per-type checks.
- Nested resolvers: `me { org { members { email } } }` vs `org(id: B) { … }`; authz on the top field but not nested
  connections (`project(id:A){ owner { apiKeys } }`).
- Aliases & batching: per-request checks with per-item gaps; arrays of operations in one POST.
- Mutations without the check the UI implies (`updateUser(id:B, input:{…})`) — write tests only on your objects.
- REST ↔ GraphQL parity: the same object via the other API often has a different (weaker) check.
- Subscriptions (WebSocket): subscribe to B's channel/topic id.

## REST patterns
- OpenAPI/Swagger from recon: test every path with path params; look for admin-tagged operations; `x-internal` extensions.
- Bulk/batch/export/report endpoints (`/export?account_id=`) — check per-object authz in bulk paths.
- Search/autocomplete/typeahead across tenants.
- File endpoints: `/files/{id}`, presigned URL generators (`/attachments/{id}/url`), thumbnails/previews of B's files.
- Async jobs: `/jobs/{id}/result` from B's export job.
- Webhooks: `GET /webhooks/{id}` reveals B's secret; deliveries history.

## gRPC-web / protobuf / JSON-RPC
Decode messages (protocol-analysis skill), find id fields, re-encode with B's ids. JSON-RPC `method` names: call admin methods.

## WebSockets / realtime
Channel/room ids in subscribe messages; presence/typing events leaking B's data; server-pushed object updates after access removal.

## Mobile APIs
Different host/prefix (`/mobile/`, `m-api.`), older versions; same objects with weaker checks — recon's urls from mobile
apps / JS for mobile web.
