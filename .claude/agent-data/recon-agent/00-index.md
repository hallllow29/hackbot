# recon-agent knowledge library — index

Private to recon-agent (not a skill; nothing else auto-loads it). Read this index at the
start of every run, then open the chapter for the phase you are in. Each chapter is a
checklist: work through it, skip only with a written reason.

| # | chapter | open it when |
|---|---|---|
| 01 | `01-horizontal-assets.md` | scope is wildcard / company-wide / "any asset owned by X" |
| 02 | `02-subdomains-dns.md` | enumerating names (engine phases 1–3) |
| 03 | `03-infra-origin-ports-vhosts.md` | IPs, CDNs/WAFs, origin servers, ports, virtual hosts |
| 04 | `04-web-fingerprinting.md` | live web services exist (engine phase 5) |
| 05 | `05-urls-js-sourcemaps.md` | URLs, JavaScript, recovered source maps (engine phases 6–7, 13) |
| 06 | `06-content-params-apis.md` | hidden paths, params, API schemas, GraphQL, well-known files (engine phase 12) |
| 07 | `07-osint-leaks-cloud-saas.md` | code leaks, Postman/Swagger, buckets, SaaS tenants, mobile apps |
| 08 | `08-prioritization-edge.md` | ALWAYS before the hand-off — what to attack first, how to beat other hunters/bots |
| 10 | `10-underground.md` | after every engine run (read `deep.md` first) and whenever a program feels picked clean — assets and code paths scanners never see |
| 09 | `09-commands.md` | exact commands with proxy / header / rate flags already wired |
| 11 | researchers-playbook | Haddix TBHM (recursive 401 discovery, change detection, heat map), Sam Curry's CNAME-chain/employee-portal hunting, Assetnote's internal-DNS mining, Top-10 fingerprints — read once per run; techniques with their original researchers |

## Pick the playbook by target type
- **Wildcard (`*.acme.com`)** → 02 → 03 → 04 → 05 → 06 → 08. Add 01 + 07 if the program
  allows "any asset of the company".
- **Single app (`app.acme.com`)** → skip mass DNS. Go deep instead: 04 → 05 (all JS, source
  maps, routes) → 06 (schemas, params, well-known) → authenticated recon (08 §Auth recon).
- **IP ranges / CIDR** → 03 (reverse DNS, TLS SANs on every IP:port, vhosts) → 04.
- **Mobile app in scope** → 07 §Mobile first, then feed the extracted hosts and endpoints into 04–06.
- **Refresh of a known target** → diff mode (08 §Monitoring). Only new or changed assets get deep work.

## Non-negotiables (repeat of the agent rules)
scope-check every host and URL · all target HTTP via Caido + `$HACKBOT_BB_HEADER` · respect
`$HACKBOT_RPS` · port scans and active vhost brute force only with program permission · passive
before active · never claim takeovers, never log in with harvested credentials, never use
leaked keys beyond a read-only "is it live" check that the program allows · credentials never
written to disk.

## Sources
Distilled from: reconFTW docs (docs.reconftw.com: OSINT/subdomains/hosts/web/vulns modules),
Jason Haddix TBHM (02_Discovery), NahamSec resources, Trickest research (origin-IP discovery
behind CDNs), and Assetnote wordlists. Plus general modern bug bounty practice
(source maps, framework manifests, SaaS tenant discovery, authenticated recon). The last
group was not verified against a single source; when a technique fails on a live target,
note it in program memory.
