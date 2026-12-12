# 02 · Subdomains & DNS

Goal: maximum valid names, zero wildcard garbage, and every name scope-checked.

## Passive (engine phase 1) — breadth comes from API keys
- `subfinder -all`: its 50+ sources only pay off with keys in
  `~/.config/subfinder/provider-config.yaml`. The high-value keys are SecurityTrails,
  VirusTotal, Shodan, Censys, Chaos (PDCP), GitHub, AlienVault OTX, BeVigil, FullHunt, and
  URLScan. If results look thin, tell the human which keys are missing.
- crt.sh / Certificate Transparency: wildcard certs like `*.dev.acme.com` reveal **whole
  hidden zones**. Brute force under each one.
  CT time fence: certs from the last 90 days point to newly built assets (reconFTW
  `DNS_TIME_FENCE_DAYS`), so these go to the top of the list.
- Archive hosts (Wayback/CommonCrawl/OTX/URLScan via waymore or gau) find names that no
  longer resolve. Those are history, takeover candidates, and vhost material.
- `github-subdomains` (needs GITHUB_TOKEN): names hardcoded in code, often internal.
- **Scraping** (reconFTW `sub_scraping`): extract hostnames from crawled pages, JS, source
  maps, **CSP headers** (`Content-Security-Policy` lists every backend and API host),
  CORS `Access-Control-Allow-Origin`, redirects, `Link` headers, and robots/sitemaps.
  `csprecon` automates the CSP part.
- TLS SANs (reconFTW `sub_tls`): `tlsx -san -cn` on every resolved IP across ports
  443,8443,4443,10443,9443,… One certificate often lists 20 sibling names.

## Active DNS (engine phase 2)
- **Resolvers.** Use a fresh, validated public list (trickest/resolvers, refreshed with
  dnsvalidator), and a **trusted** list (1.1.1.1, 8.8.8.8, 9.9.9.9) for final validation.
  Stale resolvers are the #1 source of false subdomains.
- **Brute force.** puredns + massdns with the n0kovo or Assetnote best-dns wordlist for deep
  runs, or ~20k for normal runs. puredns does the wildcard filtering for you.
- **Permutations.** alterx (pattern DSL), gotator (`-depth 1 -numbers 3 -mindup -adv -md`),
  regulator (learns the org's regex naming patterns). Permute ONLY resolved names, and keep
  the candidate count bounded.
- **Learn the naming convention yourself.** `api-eu-1`, `app-stg-03`, `svc.k8s.prod.int`:
  write 20–50 targeted guesses that follow it. This beats generic lists.
- **Recursive.** Brute force one level below interesting labels
  (dev/stg/staging/uat/qa/test/int/internal/corp/admin/api/k8s/jenkins/vpn).
- **NOERROR trick** (reconFTW `sub_noerror`). On zones that return NOERROR for names that
  exist without the queried record type, query an unlikely record type: NOERROR means the
  name exists, NXDOMAIN means it doesn't. This finds names with no A record (TXT/MX-only,
  delegated).
- **Zone transfer.** `dig AXFR acme.com @<each NS>`. Rare, but costs nothing.
- **Deep wildcard filtering.** Test random labels at EVERY parent level
  (`rand.dev.acme.com`), not just the apex. Drop wildcard subtrees, but keep their
  wildcard IP on record (it is often a default vhost).
- Also record MX, TXT (SPF includes reveal SaaS vendors), NS, and CNAME for every name.

## Takeovers (engine phase 3)
- Strong signals: a CNAME to a provider whose **target is NXDOMAIN**, a provider "no such
  app / bucket / site" error page, and NS delegations to unclaimed zones (dangling NS on
  Route53/Azure DNS is a high-severity class).
- Weaker: an A record pointing to a cloud IP that is no longer owned (elastic IP
  takeover). Note it, and don't chase it without the human.
- Confirm with nuclei `-tags takeover`, dnstake (NS takeovers), and the provider
  fingerprints in can-i-take-over-xyz. NEVER claim the resource. Record the claim steps.

## Hygiene
- Scope-check after every expansion. out_of_scope wins.
- Keep provenance: which source found each name. Names only one obscure source found are
  the least tested.
