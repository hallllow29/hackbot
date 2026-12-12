# 06 · Content discovery, parameters, API schemas, well-known files

Light and targeted. Top-ranked hosts only, through the proxy, at program RPS, with
soft-404 filtering. Never fuzz state-changing endpoints.

## Always check (cheap, high signal) — one GET each
- **Well-known / metadata:** `/robots.txt`, `/sitemap.xml`, `/.well-known/security.txt`,
  `/.well-known/openid-configuration` (lists auth and token endpoints, scopes, and the
  issuer, which reveals the IdP), `/.well-known/oauth-authorization-server`,
  `/.well-known/assetlinks.json` and `/.well-known/apple-app-site-association` (reveal
  mobile app IDs and deep-link paths), `/.well-known/change-password`, `/crossdomain.xml`,
  `/clientaccesspolicy.xml`, `/humans.txt`.
- **API schemas:** `/swagger.json`, `/swagger/v1/swagger.json`, `/v2/api-docs`, `/v3/api-docs`,
  `/openapi.json`, `/openapi.yaml`, `/api-docs`, `/swagger-ui/`, `/swagger-ui.html`, `/docs`,
  `/redoc`, `/api/swagger.json`, `/.well-known/openapi.json`, plus the same under every
  discovered `/api/vN/` prefix.
- **GraphQL:** `/graphql`, `/api/graphql`, `/graphiql`, `/v1/graphql`, `/query`, `/gql`,
  `/playground`. One introspection POST. If introspection is off, record the endpoint and
  hand it to api-recon (field suggestion / clairvoyance is the exploit side's job).
- **Debug/ops:** `/actuator`, `/actuator/env`, `/actuator/heapdump`, `/metrics`, `/health`,
  `/server-status`, `/server-info`, `/debug/pprof/`, `/_profiler/` (Symfony), `/telescope`
  (Laravel), `/horizon`, `/elmah.axd`, `/trace.axd`, `/phpinfo.php`, `/.env`, `/config.json`,
  `/env.js`, `/__env.js`.
- **VCS/backup:** `/.git/HEAD`, `/.git/config`, `/.svn/entries`, `/.hg/`, `/.DS_Store`,
  `/backup.zip`, `/<host>.zip`, `/db.sql`, `/*.bak`, `/*.old`, `/*~`.

## Wordlists — context beats size
- Build a **target wordlist** from the target's own words: JS paths, URL path segments,
  parameter names, and page vocabulary (reconFTW `wordlist_gen`, cewl/getjswords). Use it first.
- Stack-specific lists from SecLists `Discovery/Web-Content/` (spring-boot, IIS, PHP,
  Django, API endpoints, quickhits) and Assetnote's httparchive/kiterunner lists.
- **Kiterunner** (`kr scan <host> -w routes-large.kite`) sends API-shaped requests with
  correct methods and bodies to find API routes that plain path brute force misses.
- ffuf baseline: `-mc all -fc 404 -ac` (auto-calibration against soft 404s), `-rate $RPS`,
  `-x http://$CAIDO_PROXY`, and the header. Recursion depth 1–2 only on dirs that matter.

## Parameters
- Mine names from JS, historical URLs, and HTML forms (`params.txt` from the engine).
- Discover hidden params on the top endpoints with **Arjun** or **x8** (they batch many
  params per request). Do it through the proxy, on GET endpoints, at low rate.
  Typical hits: `debug`, `admin`, `test`, `callback`, `redirect`, `format`, `lang`, `template`, `id`.
- Bucket params by bug class (the engine does gf-style buckets) and hand them over with the endpoint.

## HTTP methods & routing hints (recon only, not exploitation)
- `OPTIONS` / `Allow` header on key endpoints. Note PUT/PATCH/DELETE availability.
- Note 401/403 paths with a sibling that returns 200: path-normalisation bypass material
  for the exploit agent. Don't run bypass fuzzers yourself.

## API versions
- If the app uses `/api/v3/`, probe `/v1/` and `/v2/`. Old versions often skip new authz
  checks. Mobile and partner APIs (`m.`, `mobile-api.`, `partner.`, `b2b.`) usually have
  weaker controls than the web API.
