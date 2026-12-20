# 02 — IDOR / BOLA (horizontal access)

## Core test (bin/authz-replay)
1. As owner A, capture a request for A's object → `bin/authz-replay --raw req.txt --owner A` → replays as every other account
   and anonymous. LEAK/SAME = candidate. DENIED everywhere = try the variants below.
2. As B, request A's object id inside B's own request (B's session, A's id): `--owner B --swap <B_id>=<A_id>` on B's request —
   catches checks that verify "the id exists in SOME org of the caller" or that trust a second id.
3. Repeat for every operation (R/W/D/actions). Writes: `--allow-write`, only on A's objects that belong to YOUR accounts.

## Where the id hides — change it everywhere
path `/invoices/1001` · query `?id=` · JSON `{"invoice_id":1001}` · nested `{"invoice":{"id":1001}}` · arrays `{"ids":[1003,1001]}`
· headers (`X-User-Id`, `X-Account`, `X-Org-Id`, `X-Tenant-ID`) · cookies (`uid=`, `account=`) · GraphQL variables / global
node ids · multipart field names · filenames (`/files/<user>/<name>`) · WebSocket subscribe messages · signed-URL params.

## Bypass techniques when the obvious swap is denied
| technique | try |
|---|---|
| second id wins | send both: `?id=B&id=A`, `{"id":B,"id":A}` (duplicate JSON keys — parser differential), path B + body A |
| type juggling | `1001` → `"1001"`, `[1001]`, `{"id":1001}`, `1001.0`, `0x3e9`, `+1001`, `1001%00`, ` 1001` |
| wrapping | `{"id":{"$eq":1001}}` (NoSQL), `{"id":[1001]}`, `id[]=1001` |
| alternate identifiers | email/username/slug/legacy numeric id instead of uuid for the same object (`/users/alice@…`, `/users/me` → `/users/<id>`) |
| "me" shortcuts | `/users/me/orders/1001` vs `/orders/1001`; `/me` checked, `/users/{id}` not |
| method | GET denied → POST/PUT with same id; HEAD; `X-HTTP-Method-Override` (authz-replay `--variants`) |
| version / client | `/api/v2/` → `/api/v1/`, `/v3/`, `/mobile/`, `/internal/`, `/legacy/`, `?api-version=` (variants do v±1) |
| format | `.json`, `.xml`, `/export`, `/download`, `/pdf`, `/print` of the same object |
| path normalisation | trailing slash, `//`, `;`, `/./`, `%2f`, case (variants) |
| batch / bulk | `/batch`, `/bulk`, GraphQL aliases — per-item checks often missing |
| related objects | `/projects/A/members` where A not yours; `/invoices/1001/attachments/9` with attachment of another invoice |
| parent/child mismatch | `/orgs/MINE/projects/THEIRS` — check validates org membership but not that project ∈ org |

## ID formats — how to get the victim's id (see 11 for sources)
- Sequential ints: use your OTHER account's id (never sweep ranges). Off-by-one from your own is NOT enough proof — use B's.
- UUIDv4: unguessable → the bug needs an id leak (11). UUIDv1: time-based, partly predictable (sandwich attack) — note it.
- Hashids / base64 / encoded: decode (`echo … | base64 -d`), protobuf/JWT ids — protocol-analysis skill.
- MongoDB ObjectId: 4-byte timestamp + counter → predictable neighbours of your own ids.
- Snowflake ids (Twitter/Discord-style): timestamp-derived.
- Hashed (md5(email)/md5(id)): recompute from known inputs.

## What counts
- READ of another account's private data (PII, invoices, messages, files, keys) = High/Critical by data sensitivity.
- WRITE/DELETE/ACTION on another account's object = usually higher than read.
- Info that is public anyway (public profile) = not a bug. Check what the UI shows to B normally.
