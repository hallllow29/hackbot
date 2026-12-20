# 03 — Chain library (by the bug you START from)

Each entry: chain → missing piece → proof rung (chapter 04 caps it by program rules).

## Open redirect
- → OAuth/OIDC code or token theft: redirect_uri allows the host/path with the redirect (or prefix/subpath matching) →
  code/token in the query/fragment reaches attacker. Proof: your victim account's code arrives at your collaborator.
  Don't redeem it unless ATO proof is allowed.
- → SSRF allowlist bypass (server follows redirects from an allowed host).
- → `javascript:` redirect = DOM XSS (client-side redirects via location/href).
- → phishing alone = N/A.

## XSS (reflected / stored / DOM)
- → account actions as the victim (same-origin fetch bypasses CSRF tokens and SameSite) — change email/phone (stop
  before ATO if not allowed), create API keys, read /api/me, invite attacker to org.
- → token theft (non-HttpOnly cookies, localStorage JWT, tokens in page/JS) — show readable, redacted.
- → reflected needing a click: fine for P3 usually; strengthen by showing it's GET-triggerable/no interaction beyond one link.
- → XSS on a subdomain trusted by CORS / cookie scope / postMessage / OAuth redirect_uri → cross-app impact.

## Self-XSS
- + login CSRF / session fixation → victim's browser runs payload in attacker's session; with same-origin windows it can read
  the victim's other tab (classic "self-XSS to XSS").
- + CSRF on the vulnerable field → stored in victim's account.
- + cache poisoning/deception → served to others (buster key only).
- + copy-paste / drag-drop alone = N/A.

## CSRF
- Only matters on a sensitive state change. → change email (ATO path), add SSH key/API key, transfer, invite, disable 2FA.
- Missing token but SameSite=Lax default → needs GET state change, top-level POST within 2 min of login (Chrome), or a
  same-site foothold (XSS / takeover on a sibling subdomain).

## CORS misconfiguration
- `Origin: null` / regex bypass / any subdomain trusted with credentials → read API responses. Needs: a script on a trusted
  origin (XSS, takeover, upload) unless the origin check is fully reflective.

## IDOR / missing authorization
- UUID/GUID ids → find the leak: lists, search, exports, share links, emails, GraphQL `node`, WebSocket messages, public
  profiles, archive URLs, referrer leaks, analytics calls, error messages.
- Read → write: does the same id work on PUT/PATCH/DELETE (own objects only for proof)?
- Low-value object → follow references (order → payment → address → document).
- Horizontal → vertical: role fields in the request (mass assignment), act-as/impersonation endpoints, tenant headers.

## Information leaks (ids, tokens, PII, URLs)
- Find what trusts the leaked value (bearer-style ids, signed URLs, reset links, magic links, invite codes).
- Cache/CDN leaks of per-user data → harvest from shared cache (prove with your own two sessions).

## SSRF
- Blind → internal reach via status/timing oracle on hostnames from recon; redirect-following to read responses;
  protocol smuggling only if the specialist's chapter allows.
- → cloud metadata ROOT (never credentials); → internal admin panels (title only); → internal APIs that trust the network.

## File upload
- HTML/SVG/XML served same-origin → stored XSS. Served from a sandbox domain → usually N/A unless cookies/postMessage trust it.
- Processor chains (ImageMagick, ExifTool, LibreOffice, ffmpeg, zip/tar extraction) → rce-agent territory; canary only.
- Upload + CSPT → JSON gadget fetched by the app.

## Web cache
- Poisoning: unkeyed header/param reflected → stored for others (test on a buster key only).
- Deception: `/account.css` style paths cached with private data → attacker reads victim's page (own accounts).
- Per-user data in shared cache (ISR/SSG, Vary missing) → leak of others' data.

## Subdomain takeover
- → cookies scoped to the parent domain, CORS/CSP/OAuth allowlists trusting `*.example.com`, postMessage origin checks
  using endsWith. Proof per program rules (many allow a harmless static page; some forbid claiming).

## OAuth / OIDC / SAML
- missing state → login CSRF; redirect_uri prefix/regex → code theft; missing PKCE on public clients + code leak → code
  injection; implicit flow tokens in fragment + open redirect; account linking by unverified email → pre-account takeover;
  id_token audience confusion; SAML signature/XSW (specialist).

## Exposed secrets / keys
- Determine scope with ONE harmless call (whoami/list-own-account/metadata endpoint). Never pull data. Many programs pay
  little for leaked third-party keys — check rules.

## postMessage
- No origin check + sink (navigate, innerHTML, eval, setProps, storage, fetch URL) → DOM XSS or data theft from any
  site; listeners that SEND data to `*` → leak to any opener/iframe parent.

## Business logic
- Price/quantity/coupon + race → monetary impact (respect "small monetary loss not eligible" rules; never complete real
  payments unless the program provides test cards).
