# 08 · Prioritization & the edge over other hunters and hackbots

Everyone now runs subfinder → httpx → nuclei. Those bugs get found and duplicated within
hours. Our edge is to be **first on new surface**, go **deeper on surface bots can't
reach**, and **rank with judgement**.

## 1. Speed on change (monitoring)
- Every run is diffed against the last one: new subdomains, new live services, new ports,
  changed screenshots, changed JS bundles, new endpoints in JS, new CT certs (last 7–30 days).
  **New = first in the hand-off.** A fresh deploy has had zero eyes on it.
- For hot programs, the human can run `hackbot monitor` on a schedule. New assets go
  straight to recon-agent.

## 2. Depth where automation is blind
- **Authenticated recon.** If the human provides test accounts (credentials come from
  env/config, never written down), map the logged-in surface. Crawl as each role, pull the
  JS chunks only shown after login, list every API call the UI makes per role, and note
  objects with IDs. The authenticated attack surface is 5–10x the anonymous one, and
  unauthenticated bots never see it.
- **Multi-step and gated features.** Signup flows, invitations, org/tenant creation,
  billing, exports, integrations/webhooks, file import, SSO setup, API-key management,
  admin-invite flows. Map their endpoints and state machine. These are business-logic and
  access-control goldmines.
- **Source maps and lazy chunks** (chapter 05): bots grep the main bundle. You rebuild the app.
- **Non-default ports, vhosts, origin IPs** (chapter 03): mostly outside bot pipelines.
- **Acquisitions and odd roots** (chapter 01): outside most hunters' asset lists.
- **Mobile backends and old API versions** (chapters 06–07).
- **Region/brand variants**: `acme.de`, `acme.co.jp`, localized subdomains. Same code,
  less traffic, sometimes an older release.

## 3. Under-tested signals (TBHM + practice)
Recent redesign or functionality change · new mobile app version · recent acquisition ·
non-prod environments reachable from the internet · a tech stack that's unusual for the org ·
a CT cert issued in the last 30 days · a host found by only one obscure source · a
historical endpoint that still answers · a 401/403 host with siblings that return 200 ·
an app with no WAF while its siblings have one.

## 4. Ranking (what goes to the top of the hand-off)
Score each lead on **impact surface** × **freshness** × **likelihood of weak controls**:
1. Exposed secrets, source maps with secrets, open data stores/admin consoles, takeovers,
   and origin IPs bypassing a WAF. These are often reportable directly; hand them to the validator.
2. New or changed assets, and endpoints that only appear in lazy chunks or source maps.
3. APIs with object IDs (IDOR/BOLA), multi-tenant features, file/URL-handling endpoints
   (SSRF, upload, import), auth/OAuth/SSO flows.
4. Non-prod siblings of prod apps, old API versions, mobile/partner APIs.
5. 401/403 surfaces and version-leaking servers with known CVEs.
Last: static, marketing, CDN-only, third-party SaaS you can't test.

## 5. Dedup awareness
Before handing over, check `knowledge/<program>.md` (REPORTED list and dead ends) and
`bin/kb list`. Don't re-surface known leads as new. Mark them "previously seen".

## 6. Hand-off format (to the master)
- Asset counts and what's **new since the last run**.
- Top 10 leads: `host/url · why (evidence) · freshness · suggested bug class · suggested skill`
  (access-control, api-recon, auth-attacks, ssrf-cloud, injection, business-logic, js-analysis).
- "Needs a human decision": port scan or vhost brute permission, new roots, takeover
  verification, test accounts for authenticated recon, leaked credentials found.
- What you'd do next with more time or permissions.
