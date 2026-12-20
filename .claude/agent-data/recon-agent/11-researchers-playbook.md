# 11 — Researchers' playbook (distilled from primary write-ups, read 2026-12)

## Jason Haddix — The Bug Hunter's Methodology (application analysis)
- Tech profiling per layer: ports/services, web server, framework, custom code, libraries, integrations (Wappalyzer /
  webanalyze; nuclei for known CVEs — but on popular programs that mostly yields dupes).
- Content discovery types: tech-based wordlists (include `swagger.json`, framework dirs), COTS/OSS (get the product's demo or
  source to build its route list — "source2url"), historical (gau → wordlist), **recursive under 401/403 paths** (children
  often lack auth), mobile APIs (APK → apkleaks), **change detection** (watch JS/pages for new features — be first after
  deploys).
- Heat map: uploads, third-party integrations, external storage (S3), multipart forms, account sections, APIs, error pages.
- Feed the six app-analysis questions (access-control-agent chapter 13) into each host's profile.

## Sam Curry — finding the soft targets
- Follow CNAME chains of customer-facing hosts to their real backends; sibling hostnames there (`portal.`, `admin.`,
  `dealer.`, `employee.`, `internal.`) are the targets. Record CNAME chains in `dns.jsonl` and surface "employee/dealer/admin
  portal" titles at the top of the profiles.
- JS bundles give API bases, keys, routes and ROLE names; mobile apps map APIs that have web twins.
- API descriptors to probe on Java hosts: `/application.wadl`, `/rest/api/application.wadl`, `/v2/api-docs`, `/swagger.json`.
- Self-registration on side apps that share SSO/LDAP → flag "public signup on host X (same SSO as Y)".

## Assetnote — DNS for internal hosts
Public names resolving to PRIVATE IPs or CNAMEing to `internal-*.elb.amazonaws.com` = internal service names (ssrf-agent's
target list). Keep them in `unresolved.txt`/`dns.jsonl` with the private answer.

## 2024–2025 Top-10 themes to fingerprint for
Next.js version + router type (Pages vs App, self-hosted) · Apache httpd version (< 2.4.60 Confusion) · Windows/IIS + PHP-CGI
(WorstFit) · .NET SOAP/WSDL integrations (SOAPwn) · HTTP/2 CONNECT on front-ends · DOMPurify/PDF.js versions in JS bundles
(xss) · filter/search APIs taking field names (ORM leaks) · CDN/caching layers (cache deception).
