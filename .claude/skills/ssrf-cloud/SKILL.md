---
name: ssrf-cloud
description: Hunt SSRF and cloud/metadata exposure — URL/webhook/import params reaching the server, cloud metadata (IMDS), internal service access, and related cloud misconfig. Use when the app fetches URLs server-side. Scope-checked; use a canary you control.
---

# SSRF-cloud skill

SSRF turns the server into your proxy into the internal network and cloud metadata.

## Hard rules
- `bin/scope-check` the target host. For the SSRF *destination*, use ONLY a canary
  you control (your own collaborator/OOB host) or in-scope internal targets the
  program authorizes. Do NOT pivot into arbitrary third parties.
- No scanning of networks you aren't authorized to reach.

## Find the sink
- Params/features that fetch: `url=`, `redirect=`, `callback=`, webhooks, link
  previews, PDF/HTML-to-image renderers, file "import from URL", SSO metadata URLs,
  image proxies, XML/SVG parsers.

## Exploit
- Point it at your OOB canary; confirm server-side callback (DNS + HTTP).
- Escalate (only if authorized & in scope): cloud metadata —
  AWS `http://169.254.169.254/latest/meta-data/` (+ IMDSv2 token dance),
  GCP `metadata.google.internal` (`Metadata-Flavor: Google`), Azure IMDS.
  Internal services, `file://`, `gopher://` for protocol smuggling.
- Bypasses: IP encodings (decimal/octal/hex), `localhost`/`[::1]`, DNS rebinding,
  redirect chains, `@`-tricks, unicode.

## Cloud adjacent
- Exposed buckets, misconfigured CORS to credentialed endpoints, SSRF→metadata→creds
  chains. Prove with the minimum (a metadata path, a listed bucket) — never
  exfiltrate real credentials or data beyond proof.

## Output
The sink, the canary callback evidence, and (if reached) the minimal internal
proof. Record CVSS (often High/Critical) in the KB; hand to the PoC generator.
