# 05 — Where missing pieces hide, per stack

## OAuth / OIDC (Auth0, Okta, Keycloak, Cognito, Entra ID, Google)
- `.well-known/openid-configuration` → endpoints, response types (implicit?), PKCE support.
- redirect_uri matching: prefix, subpath, subdomain wildcard, localhost/custom schemes for public clients.
- `response_mode=fragment|form_post|web_message` changes where the code lands (web_message + postMessage origin bugs).
- Entra ID: multi-tenant apps (`/common`), app proxy pre-auth vs passthrough, `login_hint`/`domain_hint` quirks.
- Account linking by email: does the app trust unverified emails from the IdP?

## SPAs (React, Next.js, Angular, Vue)
- Ids in URLs (share/receipt/order pages) → archived URLs, referrer, analytics beacons.
- Next.js: ISR/SSG caching of per-user params, Server Actions callable without auth, `_next/data` JSON, middleware
  bypass headers, image optimizer as SSRF/redirect.
- Client-side routers: `redirect`/`next` params → open redirect or `javascript:`; CSPT in `fetch(`/api/${param}`)`.
- Tokens in localStorage → any XSS = token theft.

## GraphQL
- `node(id:)` / global ids (base64 "Type:123") → enumerable; introspection reveals admin mutations; batching for
  enumeration (respect rps); field-level auth gaps on nested objects.

## CDNs and caches (CloudFront, Akamai, Fastly, Cloudflare, Varnish)
- Cache keys ignoring query/headers; `Vary` missing on auth-dependent responses; static-extension rules (deception);
  `x-cache`, `age`, `cf-cache-status` tell you what's cached.

## Cloud
- AWS: metadata v1 vs v2 (IMDSv2 needs PUT — blocks most SSRF), S3 bucket naming from JS, Cognito identity pools
  (unauth roles), presigned URLs in responses. Azure: metadata needs `Metadata: true` header, blob SAS URLs, App Service
  `*.azurewebsites.net` defaults, APIM developer portals. GCP: `Metadata-Flavor: Google`.

## Uploads and processors
- Where files are served from (same origin? sandbox domain? content-type sniffing? `Content-Disposition`?), which
  processor touches them (thumbnails, PDF, office preview, antivirus), archive extraction paths.

## Mobile APIs
- Same backend as web with weaker auth (API keys in the app, older API versions `/v1/`), deep links (`app://` redirect
  targets for OAuth), certificate pinning only on mobile (backend still reachable).

## Multi-tenant SaaS
- Tenant id in header/subdomain/path → swap it; invitations across tenants; shared resources (templates, files) with
  tenant-scoped ids; SSO per tenant (tenant A's IdP asserting users of tenant B).

## Microsoft-heavy enterprises
- Entra App Proxy (pre-auth vs passthrough), SharePoint/Teams bots exposed, ADFS endpoints, OWA; staff-only apps
  reachable from the internet are often where "employee" chains end — check scope and rules before touching.
