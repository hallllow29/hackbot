# HACKBOT PLAYBOOK — the full methodology for one target

Follow these phases in order for every target. Obey scope.yaml, the rate limit,
and prompts/persistence.md throughout. Record everything in the knowledge base
(bin/kb). Consult the technique library (bin/library) automatically — never wait
to be told.

## Phase 0 — Load context
- Read scope.yaml. Read knowledge/<program>.md (program-memory skill): known
  stack, what worked, dead ends (skip them), reported list (dedup).

## Phase 1 — Full reconnaissance (map everything)
- `bin/recon <target>` (subfinder + httpx + nuclei + ranking + auto library-match).
- `bin/osint <target>` — crt.sh subdomains + Wayback history (archived params are gold).
- `js-analysis` on JS-heavy hosts: endpoints, params, secrets, source maps.
- `api-recon`: find OpenAPI/Swagger/GraphQL/gRPC; introspect; enumerate every operation.
- `content-discovery`: hidden paths, params, backups, debug, vhosts.
- Fingerprint the stack (framework, server, auth style, API style, cloud).

## Phase 2 — Secrets & low-hanging fruit
- `bin/secrets` over collected JS/responses/recon. Verified hits → KB candidates.
- Check the nuclei signals and ranked list for immediate wins.

## Phase 3 — Match disclosed techniques (automatic)
- `bin/library match <tech> <keywords>` for the fingerprinted stack. For every
  card whose `signals` are present on THIS target, add a prioritized KB lead
  (note the T-id). These are approaches proven to work on this kind of target —
  try them FIRST.

## Phase 4 — Systematic exploitation (the matrix)
Build the matrix: every interesting endpoint × every applicable bug class. Work it
cell by cell (persistence: never stop early). For each cell, use the right skill:
- `access-control` — IDOR/BOLA, authz, mass-assignment, tenant isolation (do this
  on EVERY object-bearing endpoint — highest ROI).
- `injection` — SQLi/NoSQLi/cmd/SSTI/XSS/XXE/CRLF where input reaches a parser.
- `ssrf-cloud` — any URL/webhook/import/render feature → canary → metadata.
- `auth-attacks` — login/reset/MFA/JWT/OAuth/SAML on the auth surface.
- `business-logic` — races, value tampering, workflow/limit bypass on value flows.
- `protocol-analysis` — decode protobuf/gRPC/WS/JWT before tampering.
One hypothesis per cell: baseline → change ONE thing → compare. Record candidates
in the KB (`bin/kb add --status candidate` with cvss/owasp) + a candidate file with
exact bytes. Dead cell → note why in KB, move on.

## Phase 5 — Chain
- `chaining` skill: combine findings and low/info quirks into higher-impact chains
  (open-redirect+OAuth→ATO, SSRF→metadata→creds, IDOR read+write→takeover). File
  the chain as its own KB entry with the elevated severity.

## Phase 6 — Validate
- For each candidate: `validator` skill (adversarial, default REJECT). Reproduce
  from a clean context ≥2x, cross-account, prove real impact, use the browser for
  XSS/DOM. Survivors → `bin/kb set <id> status=validated` + findings/validated/.

## Phase 7 — PoC & report
- For each validated finding: `bin/poc <id>` and fill it (poc-writer skill) —
  cross-platform, credentials via config. `bin/report` drafts the submission.
- NEVER auto-submit. The human reviews and submits.

## Phase 8 — Learn & continue
- Append learnings to knowledge/<program>.md (stack, what worked, dead ends).
- Ingest any new writeups you read (`bin/library ingest`).
- Then RETURN to the matrix / expand recon. Do not stop until the human says so.
