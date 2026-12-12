# 05 · URLs, JavaScript, source maps, framework manifests

JS is where modern apps hide their entire API surface. Most bots stop at "grep for /api/".
Go further.

## URL collection (engine phase 6)
- Live crawl: katana through the proxy with `-jc` (JS parsing) and `-duf` (keep
  identical-body SPA routes), skipping state-changing links. Headless crawl
  (`katana -headless`) for SPAs that build links at runtime. Use it only on the top hosts,
  because it's heavy.
- History: waymore (Wayback, CommonCrawl, OTX, URLScan, VirusTotal) beats gau for volume.
  Keep crawled and historical URLs separate: historical-only paths that still answer are
  "removed from the UI, still deployed" endpoints.
- Historical **robots.txt** versions from Wayback (reconFTW `roboxtractor`): old Disallow
  entries name hidden paths.
- Sort by extension (js, json, xml, config, bak, sql, zip, log, env, yml).
  `.json`/`.config`/backup hits get checked first.

## JavaScript deep analysis (engine phase 7 does the basics; you do the rest)
1. **Source maps.** For each JS file, check for a `//# sourceMappingURL=` comment, a
   `SourceMap:` header, or simply try `<file>.js.map`. If one is exposed, recover the full
   original source tree (sourcemapper / unwebpack-sourcemap). You get readable code,
   comments, internal API clients, feature flags, and sometimes secrets. Often a finding
   on its own, and always a recon jackpot.
2. **Webpack chunks.** The runtime/main bundle contains the chunk map (`{123:"a1b2c3"}` plus
   the publicPath). Rebuild every chunk URL and download them ALL, including lazy-loaded
   admin chunks that the UI never loads for normal users.
3. **Next.js.** `/_next/static/<buildId>/_buildManifest.js` lists every page route,
   including admin and internal pages. `/_next/static/<buildId>/_ssgManifest.js` and
   `__NEXT_DATA__` in the HTML (props, buildId, runtime config, sometimes API URLs or keys).
   `/_next/data/<buildId>/<page>.json` returns page data, which is IDOR material.
   Middleware-protected routes: note them for the exploit agent.
4. **Nuxt.** `window.__NUXT__` / `_payload.json`, `/_nuxt/` chunks, `/_nuxt/builds/meta/*.json`.
5. **Angular.** Route config inside `main.*.js` (`path:"admin"`, `canActivate`). The guards
   are client-side only, so list every guarded route.
6. **Vue/React routers.** `routes:[{path:...}]` and lazy `import()` chunk names.
7. **Service workers / PWA.** `/sw.js`, `/service-worker.js`, `/ngsw.json` (Angular lists every
   asset), `/manifest.json`, `/asset-manifest.json` (CRA lists every chunk).
8. **What to extract** (jsluice, xnLinkFinder, plus your own reading):
   endpoints and HTTP methods · GraphQL operation names, persisted-query hashes, and
   fragments · base URLs per environment (`dev`, `staging`, `internal` API hosts → feed back
   into DNS) · feature flags and role names (`isAdmin`, `beta_`, `internal_`) · hidden
   params · S3/GCS/Azure bucket names · third-party keys (Google Maps, Firebase config,
   Algolia, Sentry DSN, Stripe pk, Mapbox, Segment). Classify each key: public by design,
   or a privileged secret.
9. **Secrets.** trufflehog/mantra/jsluice secrets on downloaded JS. For any key, decide its
   type with KeyHacks-style knowledge. Only do a harmless read-only liveness check if the
   program allows it, and never use a key to access data.
10. **Diff JS over time.** Hash every JS file per run. A changed main bundle means a new
    deploy: diff the extracted endpoint lists between runs. New endpoints are the freshest,
    least-tested surface, and this is where you beat other hunters (chapter 08).

## Feed-back loops
Hosts found in JS, CSP, or source maps → chapter 02 (scope-check, then resolve).
Endpoints → engine probe (which ones exist?) → chapter 06 (params, methods).
