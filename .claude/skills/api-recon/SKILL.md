---
name: api-recon
description: Discover and map API surface — REST/OpenAPI/Swagger, GraphQL (introspection + field mining), gRPC, Postman collections. Use when a target exposes or hints at an API. Scope-checked, through the proxy.
---

# API-recon skill

APIs are where the real bugs live. Map every operation, then hand each to an exploit skill.

## Hard rules
- `bin/scope-check` every host; all traffic via `bin/caido send`.

## REST / OpenAPI / Swagger
- Look for specs: `/openapi.json` `/swagger.json` `/v2/api-docs` `/api-docs` `/swagger-ui.html` `/.well-known/openapi`.
- If found, enumerate EVERY path+method, required params, auth scheme. Record each as a KB lead (`bin/kb add --class "api/<method> <path>"`).
- No spec? Harvest endpoints from JS (`js-analysis`), mobile apps, and `caido` history; build your own operation list.

## GraphQL
- Endpoints: `/graphql` `/api/graphql` `/v1/graphql` `/graphiql`.
- Try introspection: `{"query":"query{__schema{types{name fields{name args{name}}}}}"}`. If enabled, dump the schema.
- Introspection off? Field-stuff / use error messages (`did you mean`) to recover fields; try known suggestions.
- Hunt: missing authz on mutations, IDOR via node/global IDs, batching/alias abuse for rate-limit & cost attacks, nested query DoS (DON'T actually DoS — note it).

## gRPC / Connect / Postman
- gRPC-web endpoints: look for `application/grpc` / `grpc-web` content types; reflection via `grpc.reflection.v1alpha.ServerReflection`.
- Postman collections leak full API shape — if you find one (`postman://` or an exported json), parse every request.

## Output
One KB lead per operation worth attacking, with the auth it needs and the bug class to try. Feed to access-control / injection / auth-attacks skills.
