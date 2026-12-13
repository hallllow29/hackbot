# 10 — Underground recon: what most hunters and every scanner skip

Open this after the engine finishes (phase 15 `bin/recon-deep` automates part of it) and whenever a wildcard
program feels "picked clean". The duplicates are on the hosts everyone finds with subfinder + httpx; the bugs that
pay are on the assets and code paths those tools can't see. Each item says WHAT, WHY it's missed, HOW, and the
safety line. `[auto]` = phase 15 already does it; read `deep.md` first.

Source tags: **[V]** confirmed in a public source (list at the end) · **[P]** common practice, no single source checked.

---

## A. Assets that aren't in the DNS datasets

1. **Certificate org search** [V] — crt.sh accepts an ORGANIZATION name, not just a domain. Certificates with
   `O=<Company>` list sibling roots that share no name with the apex (acquisitions, regional brands, product
   domains). Check ownership of every new root before it goes to the scope list — the human decides scope.
2. **Real-time CT** [V] — new certificates appear minutes after a dev spins up a host, before it is hardened.
   For programs you hunt repeatedly, a CT stream (e.g. gungnir) filtered to the apexes beats any weekly run.
   Hand to the human as a monitor suggestion (`bin/monitor`).
3. **Cloud certificate datasets (SNI ranges)** [V] — public, regularly refreshed scans of every AWS/GCP/Azure/
   Oracle/DigitalOcean IP with the names in its TLS certificate (kaeferjaeger "sni-ip-ranges"). `grep` the apex
   in those files: it gives `IP → hostname` pairs for cloud hosts that never appeared in passive DNS. This is a
   download from a third party, not target traffic. Assetnote's point stands: an IP without the right Host header
   says nothing. Always probe by NAME (with SNI), never by bare IP. [V]
4. **TXT verification records → SaaS tenants** `[auto]` [V] — `atlassian-domain-verification`, `MS=`,
   `docusign`, `postman-domain-verification`, `_github-challenge`, SPF `include:` and so on list every SaaS the
   company has verified. For each: is there a tenant on `<company>.atlassian.net`, `.zendesk.com`, `.okta.com`,
   Postman team workspaces, a GitHub org? Tenant misconfig (open signup with any email, public spaces/boards,
   SSO not enforced) is often in scope as "company data". Stale verification for a dropped service is a
   claimable-domain lead: report it, **never claim it**.
5. **SRV records** `[auto]` [P] — `_autodiscover`, `_sip`, `_xmpp`, `_ldap`, `_kerberos`, `_collab-edge`… point at
   mail, VoIP, identity and VPN hosts that brute-force wordlists never guess. New names → `deep.hosts.txt` → the
   next run resolves them.
6. **DNSSEC NSEC zone walking** `[auto: detection]` [V] — an NSEC-signed zone links each name to the next, so the
   WHOLE zone can be listed (`ldns-walk`, nmap `dns-nsec-enum`). NSEC3 hashes the names, but weak setups crack
   offline (`nsec3map`). Detection is one query. Walking is one query per name against their nameservers, so
   it needs `--walk` plus program permission, like a port scan. A full zone list is the best seed for everything else.
7. **Public names that resolve to private IPs** `[auto]` [V] — `vpn.x.com → 10.20.30.40` leaks the internal naming
   scheme. Use it three ways: (a) permutation seeds (the internal naming convention: `-int`, `-corp`, `.ad.`, env
   prefixes), (b) SSRF targets for later testing (now you know internal names and ranges), (c) a low-severity report
   on programs that accept it (NASA VDP accepted exactly this on Bugcrowd).
8. **IPv6 on CDN-fronted hosts** `[auto]` [P] — the A record points at the CDN, but the AAAA record sometimes
   points straight at the origin or a different edge. If the IPv6 address is not in the CDN's ranges, it's an
   origin/WAF-bypass candidate (chapter 03 "Origin IP discovery"). Verify by NAME with the IPv6 address pinned, through Caido.
9. **Preview / branch deployments** [P] — Vercel `<project>-git-<branch>-<team>.vercel.app`, Netlify
   `deploy-preview-<n>--<site>.netlify.app`, Cloudflare Pages `<hash>.<project>.pages.dev`, Amplify
   `<branch>.<appid>.amplifyapp.com`. These are staging builds with debug flags, unreleased features and
   sometimes no auth. Find names in JS (`js.src.hosts.txt`), CT logs and urlscan. **Scope trap:** these
   live on the platform's domain. Netlify, for example, puts `*.netlify.app` out of scope in its own program [V].
   They're only testable when the target's program names them or "any asset of the company" applies.
   Otherwise record them, don't touch them.
10. **Analytics / tag IDs and favicon hashes** [V] — one GA/GTM/AdSense/Hotjar ID or favicon hash links every
    property of the company, including acquisitions and regional sites. The how-to is in chapters 01 and 04;
    use it here on every NEW root you find.
11. **Sibling-name scope pitfall** [V] — `*.target.com` does NOT include `target-foo.com` or `targetfoo.io`.
    Put every new root in the hand-off as "needs scope decision", never test it.

## B. Code paths the crawler never executed

12. **Unloaded webpack / Vite chunks** `[auto]` [V for the mechanism] — webpack's runtime maps every lazy chunk
    id to a filename (`__webpack_require__.u`, webpack 4 `jsonpScriptSrc`). Vite lists them in
    `__vite__mapDeps`. A crawler only gets the chunks of the pages it visited. Admin panels, internal tools,
    and pages for other roles or behind feature flags sit in the chunks nobody loaded. Phase 15 computes all chunk
    URLs WITHOUT executing target code, downloads the missing ones, and phase 13 mines them. Read
    `js.src.routes.txt` / `js.src.endpoints.txt` afterwards for routes that never appeared in `urls.txt`. Those are
    your top leads for access-control testing (call the API as a low-privilege user) — record them as KB leads.
13. **Historical JavaScript** `[auto]` [V] — old bundles on the Wayback Machine show endpoints and parameters
    the current frontend dropped. Removed from the UI ≠ removed from the server, and old endpoints often miss
    newer authz checks or validation. `js.history.removed.txt` lists them with the date. Probe each once
    (status only); the live ones go to the hand-off with "legacy endpoint" as the reason.
14. **Service-worker manifests** [V for Workbox, P for Angular] — `sw.js` with a Workbox precache list
    (`[{url, revision}]`) lists every asset the app ships. Angular's `ngsw.json` also has `dataGroups` with **API
    URL patterns**. One GET each (`/sw.js`, `/service-worker.js`, `/ngsw.json`) on every SPA host.
15. **Framework route manifests** [P] — beyond Next's `_buildManifest.js` (phase 13): Nuxt
    `/_nuxt/builds/meta/<buildId>.json` and `__NUXT__` payload, Remix `window.__remixManifest` (every route
    module), SvelteKit `/_app/version.json` + `/_app/immutable/nodes/*.js` (one file per route), Gatsby
    `/page-data/app-data.json` + `/page-data/<path>/page-data.json`, Angular `loadChildren` paths in `main.*.js`.
    Each one is a complete route list, admin routes included.

## C. Leaks in other people's systems (passive, zero target traffic)

16. **urlscan.io public scans** [V] — people and security tools submit URLs as public scans. Those URLs carry
    password-reset tokens, invite links, signed S3 URLs, internal hostnames and API keys in query strings.
    Search `domain:<apex>` and `page.domain:<apex>`, then read the URL list. Positive Security's research
    documents real leaks. **Never use a token you find**: record the URL pattern and send it to the harness as
    a third-party data leak (the program decides).
17. **CI/CD** [V] — public GitHub Actions logs and build artifacts have leaked `GITHUB_TOKEN`s and cloud keys (Unit42).
    Researchers have systematically mined workflows of bug bounty orgs (nikitastupin/pwnhub). Check the org's
    public repos for `pull_request_target` workflows, verbose logs and uploaded artifacts. Read only; misusing a
    found token is out of bounds. Hand to the harness.
18. **Container images & packages** [V] — public Docker Hub images of the org (a $50k supply-chain chain started
    there; Google paid $31,337 for a token baked into an image). Also npm packages, including "test" or
    "internal" ones, which ship `.env`/`config.js`. Read layers and package files offline (`docker save` /
    `npm pack` from the PUBLIC registry, never from the target). Record internal hostnames for the scope list and
    report secrets.
19. **Search engines for infra** [V] — Censys/Shodan certificate and HTTP queries like
    `services.tls.certificates.leaf_data.subject.organization:"<Company>"` or the apex together with
    `internal`/`staging` surface hosts no DNS source has.
20. **Common Crawl** [P] — `index.commoncrawl.org` is a second URL archive independent of Wayback, with
    different coverage, especially for big sites. Use it when `urls.txt` looks thin.

## D. How to use this without becoming noise
- Every new name → scope-check → `deep.hosts.txt` or the hand-off. New ROOTS always go to the human for a
  scope decision.
- Rank what comes out of here ABOVE the regular output in the hand-off. The hosts and paths are rare, so the
  duplicate risk is low.
- Record each item you did or skipped as a coverage note: `bin/c2 step <apex> G|H|E done --note "chunks: 14
  hidden, 3 admin routes; history: 22 removed endpoints, 4 live"`. The Recon report on the dashboard shows it.
- Hard lines: no claiming of domains/tenants/buckets, no use of found credentials or tokens, no zone walking or
  active brute force without permission. Third-party datasets (CT, SNI ranges, Wayback, urlscan, Docker Hub)
  are fine because they don't touch the target.

## Sources
- crt.sh org search: Comodo announcement; Let's Encrypt community CT resources. CT monitoring / gungnir and
  sibling-domain scope pitfall: Full-Bug-Bounty-Hunting-Methodology-2026 (github.com/Emildawood123), chs.us guide.
- SNI ranges: "Scrape Cloud for SSL/TLS Certificate" (hashnode); Assetnote "Internet-wide recon: moving past
  IP-centric approaches" (assetnote.io/resources/blog/internet-wide-recon-moving-past-ip-centric-approaches).
- TXT/SaaS: NetSPI "Analyzing DNS TXT Records to Fingerprint Online Service Providers"; mubix/saas-enum;
  Push Security DNS reconnaissance.
- NSEC: APNIC "Subdomain enumeration with DNSSEC" (2023); Pen Test Partners "DNSSEC NSEC: the accidental
  treasure map"; nmap dns-nsec-enum docs.
- Private IPs: Bugcrowd disclosure "Internal IP Disclosure via Public DNS Record (blue.guest.hq.nasa.gov)";
  DomainTools on RFC1918 in DNSDB.
- Netlify scope: netlify.com/bug-bounty.
- Webpack runtime: webpack docs/examples (`__webpack_require__.u`, chunk loading). Historical JS: Intigriti
  "7 overlooked recon techniques" / hidden-parameters guides.
- Workbox precache format: developer.chrome.com/docs/workbox/modules/workbox-precaching. SWMap (bl4ck0w1/swmap).
- urlscan leaks: positive.security/blog/urlscan-data-leaks.
- CI/CD and images: Unit42 "GitHub repo artifacts leak tokens"; nikitastupin/pwnhub; Lupin & Holmes
  "How We Hacked a Software Supply Chain for $50K" (2025).
- Censys "internal" searches: HackerOne "How to: Recon and Content Discovery".
