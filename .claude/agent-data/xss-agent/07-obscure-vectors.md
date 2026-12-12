# 07 · Obscure vectors (where competitors don't look)

## File upload → XSS
- **SVG**: `<svg xmlns="http://www.w3.org/2000/svg" onload="alert(document.domain)"/>` or
  `<script>` inside. It executes when the SVG is opened directly (same origin) or embedded
  via `<object>`/`<iframe>`, not via `<img>`.
- **HTML/XHTML/XML uploads**: `.html`, `.htm`, `.xhtml`, `.xml` with the XHTML namespace
  (`<x:script xmlns:x="http://www.w3.org/1999/xhtml">alert(1)</x:script>`), `.shtml`, `.svgz`,
  `.mht`. Try extension tricks: double extension, case (`.HtMl`), trailing dot/space,
  `%00` (legacy), and a content-type mismatch (upload `image/png` with HTML content).
- **Content sniffing**: if the response has no `X-Content-Type-Options: nosniff` and a
  vague/missing Content-Type, browsers may render HTML from a "text/plain" or
  "application/octet-stream" file.
- Where is it served? A same-origin path = XSS on the main origin (high). A separate
  sandbox domain (`usercontent.acme.net`) = usually not a bug unless that domain shares
  cookies or is trusted by postMessage/CORS.
- **File name** reflected in the UI, activity feeds, or emails: `"><img src=x onerror=alert(1)>.png`.
- **Metadata** shown on the page: EXIF Artist/Comment, PDF Title/Author, audio ID3 tags,
  docx core properties.
- **Polyglot JS/image** to satisfy CSP `'self'` (chapter 04): a GIF/JPEG header that is
  also valid JS.
- **PDF**: JS in PDFs runs in the PDF viewer, not the page origin (low). But PDF.js-based
  in-page viewers with old versions had real XSS (CVE-2024-4367, arbitrary JS in PDF.js
  < 4.2.67 via a font matrix). Check the PDF.js version when the site embeds it.

## Server-side renderers (XSS → SSRF / file read)
HTML-to-PDF and HTML-to-image generators (wkhtmltopdf, headless Chrome/Puppeteer, PhantomJS,
Prince, WeasyPrint): invoices, reports, exports, certificates, and resume/CV renders. Inject
`<script>document.write(location.href)</script>` or `<iframe src=file:///etc/passwd>`. If
script runs server-side it's SSRF / local file read: much higher impact. Hand it to
ssrf-cloud-agent with the evidence. Similarly email HTML (blind XSS in webmail is rare;
template injection in emails is common).

## HTTP header and response tricks
- **Web cache poisoning → stored-like XSS**: an unkeyed header (X-Forwarded-Host,
  X-Forwarded-Scheme, X-Original-URL, X-Host) reflected into the page or a script src,
  and the response cached. Check `Age`, `X-Cache`, `CF-Cache-Status`, `Vary`. Use a
  cache-buster param while testing (never poison the real cache key without the human's
  OK), and prove it with your own unique cache key.
- **CRLF injection** in a reflected header (redirects, Set-Cookie) → `%0d%0a%0d%0a<script>...`
  body injection, or set a cookie for cookie-based XSS.
- **JSONP endpoints**: `callback=alert(1)//`. The callback name may be restricted to
  `[\w.]`, but `callback=alert` can still be a CSP gadget.
- **JSON reflected with `text/html`** (or no nosniff + navigation): direct XSS.
- **Error/stack-trace pages** reflecting raw headers or paths.
- **Redirect pages**: `Location: javascript:` doesn't execute, but many apps render an
  intermediate "Redirecting to <a href=X>" page, or use `meta refresh`/`location=` in JS.

## Client-side template injection & frameworks
- AngularJS `{{ }}` in server-rendered pages under `ng-app` (chapter 03): extremely common on
  old corporate sites, because the server HTML-encodes `<` but not `{{`.
- Vue (non-SFC, in-DOM templates) with server-rendered user input: `{{constructor.constructor('alert(1)')()}}`.
- Handlebars/Mustache client-side with triple-stash; Alpine/htmx attributes (script gadgets).

## Cross-surface and less-tested places
- **OAuth / SSO flows**: `redirect_uri` reflected into a page (`javascript:`), the `state`
  param reflected into an error page, `error_description` reflected by the IdP or the client.
- **Mobile webviews / deep links**: deep-link params loaded into a WebView with JS
  bridges (that's the mobile team's bug class too). In-app browsers often render
  user-controlled HTML.
- **Email-to-web**: content from inbound email (support desks) rendered in agent consoles
  → blind XSS.
- **WebSockets**: messages reflected to other users (chat) or into sinks.
- **Embedded widgets**: chat widgets, comment systems, help centers (Zendesk/Intercom
  themes with custom HTML), status pages, and the app's iframe-able embeds taking params.
- **Localization/i18n**: translation strings with user input interpolated unsafely
  (`t('hello', {name})` → `innerHTML`).
- **Notifications and toasts**: notification text built from object names (`"<name> shared
  a file"`) often goes through `innerHTML`.
- **Export features**: CSV is not XSS (CSV injection is often out of scope), but HTML/Excel
  XML exports opened in a browser are.
- **Search-as-you-type / autocomplete**: suggestion HTML built from stored queries.
- **Service workers**: a scope-reachable SW importing a script from a controllable URL
  (`importScripts(param)`) gives persistent XSS.
- **`document.domain` / subdomain trust**: XSS on a low-value subdomain can be high impact
  if the main app trusts it (CORS with credentials, postMessage origin allow-lists,
  cookies scoped to `.acme.com`, OAuth redirect allow-lists). Check these trust links
  before rating a subdomain XSS as low.
