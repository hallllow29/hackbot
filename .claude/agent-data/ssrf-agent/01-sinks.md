# 01 — Where servers fetch URLs (sinks)

## Inputs
`findings/recon/<apex>/ssrf.targets.md` (params carrying URLs, URL-ish names, fetch features, products, cloud), `urls*.txt`,
`buckets/ssrf.txt` + `buckets/redirect.txt`, `js.src.endpoints.txt`, OpenAPI (params with `format: uri`), `bin/hyp tried <host> --class ssrf`.

## Parameters
Value is already a URL (`?url=https%3A…`) = test first. Names: url uri link href src source dest redirect callback webhook
feed rss image img avatar icon logo proxy fetch load preview import endpoint server host domain site target remote page
html pdf document template xml wsdl metadata_url jwks_uri issuer openid. Also JSON bodies (`{"imageUrl":…}`), GraphQL inputs,
multipart fields, and partial URLs (`?host=api.x.com`, `?path=/v1/…` concatenated server-side → path/host injection).

## Features that fetch by design
| feature | where |
|---|---|
| webhooks / "send test event" | settings → integrations; blind but reliable (delivery logs sometimes show the response!) |
| import from URL | CSV/bookmarks/calendar (ICS)/RSS/OPML/contacts/"add from link"/repository import (GitLab/Gitea) |
| link previews / unfurl / oEmbed | chat, comments, CMS editors, social posts — fetch title/og:image |
| image proxies / optimizers | `/_next/image?url=`, `/proxy?url=`, imgproxy, thumbor `/unsafe/…`, camo, avatar-from-URL, "upload from URL" |
| renderers | HTML→PDF (invoices, reports, tickets), screenshots, "print", export to PDF/PNG — HTML you control → `<iframe>/<img>` fetches (06) |
| federation / discovery | SSO/SAML metadata URL, OIDC discovery/`jwks_uri`, WebFinger, ActivityPub, OAuth `logo_uri`/`request_uri` (dynamic client registration) |
| XML/office/media | XXE external entities, SVG `<image href>`, DOCX/XLSX relationships, FFmpeg HLS playlists |
| connection tests | "test connection" for databases/S3/SMTP/LDAP/Jira/Slack integrations in admin/BI tools (Superset, Metabase, Grafana datasources) |
| headers | `Host`/absolute request line (11), `X-Forwarded-Host` used to build callback URLs, `Referer` fetched by analytics |
| AI features | "summarize this URL", browsing agents, MCP fetch tools, RAG "add website" (10) |

## Products (check version → chapter 10 / `bin/reports search <product> --class ssrf`)
WordPress (`xmlrpc.php pingback.ping`, `/wp-json/oembed/1.0/proxy` for logged-in users), Next.js, Jira, Confluence, Grafana,
GitLab, Ivanti, Exchange, WebLogic UDDI, AEM, Solr, Zimbra, imgproxy/thumbor, MinIO, Airflow/Superset/Metabase.
