# 01 · Hunting surface — where XSS hides

Most hunters test the search box. Test *every* way a string can travel into a rendered page.

## Reflected inputs
- Every query param, including ones the page doesn't use: frameworks often reflect unknown
  params into canonical/og:url/hreflang/pagination links. Use `xss-probe --guess`.
- **Path segments**: `/user/<x>`, `/search/<x>`, 404 pages that echo the path, and
  `/;<x>`, `/%2f<x>` (routers and error pages).
- **Fragment-derived server params** (rare), POST form fields, and JSON bodies reflected in
  HTML error pages.
- **Headers**: Referer, User-Agent, X-Forwarded-Host/For, Origin, Accept-Language, and
  cookies (theme, lang, tracking cookies echoed into JS config). These are self-only unless
  cached or stored → chapter 07 §cache, chapter 08 §self-XSS.
- **Redirect targets** (`next`, `return_to`, `redirect_uri`): `javascript:` URIs when the
  value lands in `href`, `location`, a meta refresh, or `window.open`.
- **Error and debug pages**: framework error pages often echo raw input.
- **Callback/JSONP** params: `callback=`, `cb=`, `jsonp=`.

## Stored inputs (the higher-paying class)
Everything persisted and later rendered, by you or by **another role**:
- Profile fields: display name, bio, company, website (the `href` context!), avatar
  filename and alt text, address, phone.
- Content: comments, posts, reviews, messages/chat, support tickets, notes, titles and
  descriptions of projects/boards/files/folders/tags/labels/teams/orgs.
- **Names that appear elsewhere**: org name in invitation emails, team name in admin
  panels, file names in activity feeds, the device name in a security log, a webhook
  name in audit logs, and API key labels.
- Imports: CSV/XLSX import (cells rendered in a grid), ICS calendar import, vCard,
  Markdown/HTML import, Notion/Trello-style importers, RSS feed URLs (titles of a feed
  you host).
- Integrations: OAuth app names and descriptions shown on the consent screen, webhook
  payload displays, Slack/GitHub integration previews, link unfurl/preview cards (the
  title and description come from a page YOU host).
- Uploads: SVG/HTML/XML files, file names, EXIF/metadata shown on the page.
- **Admin/back-office views** of user data are the blind-XSS targets: support consoles,
  moderation queues, fraud/review dashboards, log viewers, analytics (UA/Referer stored).

## DOM sources (see chapter 03)
`location.search/hash/pathname`, `document.referrer`, `window.name`, `postMessage`,
`localStorage/sessionStorage`, cookies, `document.URL`, IndexedDB, WebSocket messages,
API JSON responses that are rendered unsafely (stored-DOM).

## Where to look first (ranking)
1. Rich-text/markdown editors and anything that "allows some HTML".
2. Fields rendered in a **different place or to a different role** than where they were entered.
3. SPAs with hash routing, message listeners, or old jQuery.
4. Legacy pages: old API versions, `/old/`, server-rendered admin tools, marketing CMS pages.
5. File upload and preview features.
6. Error pages and 404s on custom apps.
