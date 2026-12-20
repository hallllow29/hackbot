# ssrf-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | sinks | intake: where servers fetch URLs (params, features, file formats, headers, products) |
| 02 | detection | proving the server fetches at all: canary (full-read vs blind), callbacks, oracles (status/time/size) |
| 03 | filter-bypass | a blocklist/allowlist is in the way: IP encodings, DNS tricks, redirects, parser differentials, rebinding |
| 04 | cloud-metadata | the server is in a cloud: per-provider endpoints, which need headers, IMDSv2, what is safe to read |
| 05 | internal-pivots | you reach internal hosts: admin panels, actuator, k8s/docker, Redis/gopher — and where to STOP |
| 06 | renderers-files | PDF/HTML/screenshot renderers, SVG/XML/office files, ImageMagick/FFmpeg, headless browsers |
| 07 | protocols-schemes | file:// gopher:// dict:// jar: netdoc: php:// — what each library supports |
| 08 | proof-impact-reporting | before writing: proof levels, severity, the "blind SSRF is informational" pushback |
| 09 | commands | every tool + one-liner |
| 10 | frontier-2023-2026 | Next.js Server Actions/middleware SSRF, Ivanti SAML, cloud-service SSRFs, AI/agent URL tools, 0.0.0.0, parser research |
| 11 | host-header-routing | the Host header / absolute URL is the sink: routing-based SSRF, reverse proxies, connection-state |
| 12 | disclosed-patterns | what paid SSRF reports looked like (mined from the report library) |
| 13 | researchers-playbook | blind-SSRF canary chains per product (Assetnote), redirect-loop disclosure (Shubs 2025), Intigriti bypass lists, HTTP/2 CONNECT, parser differentials — read once per run; techniques with their original researchers |

## The order that pays
1. Params already carrying URLs (`ssrf.targets.md` "params carrying URLs") and features that fetch by design: webhooks,
   import-from-URL, link previews/unfurl, image proxies, PDF/screenshot generators, integrations (01).
2. Canary every sink first (02): FULL-READ (you see the fetched body) is worth far more than BLIND.
3. Then reach: loopback/internal page → cloud metadata ROOT (04/05) with bypasses when filtered (03).
4. Renderers (06) and Host-header routing (11) on hosts with reverse proxies/CDNs.
5. Products with SSRF CVEs (10, `ssrf.targets.md` product lines) — version first.

## Rules that never bend (detail in 08)
Canary = your own server (`bin/oob` or the program's allowed collaborator). Internal reach is proven with ONE harmless page
(a title, a metadata ROOT listing). NEVER request credential/token/user-data paths (iam/security-credentials/<role>,
service-account tokens, /user-data, env files), never use anything you saw, no port/IP sweeps (≤5 ports, named hosts only),
no state-changing internal requests (no gopher→Redis writes, no POSTs to internal admin). Stop at CHECKPOINT and ask.
