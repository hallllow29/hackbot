# 07 · OSINT, code leaks, public API collections, cloud, SaaS, mobile

Mostly passive. All of it is about the company's assets, not attacking third parties.
A SaaS tenant or a bucket is only in scope if the program says so.

## Code & secret leaks
- **GitHub org + members.** Enumerate the org's repos (enumerepo) and scan them with
  trufflehog/gitleaks, *including full git history*. Then search code across GitHub for the
  company domain and internal hostnames:
  `"acme.com" password`, `"acme-internal"`, `"api.acme.com" token`,
  `org:acme filename:.env`, `"acme.com" filename:config.yml`, `filename:.npmrc _auth acme`,
  `"jdbc:" "acme"`, `"BEGIN RSA PRIVATE KEY" acme`. Use the gitdorks_go dork lists
  (needs GITHUB_TOKEN).
- **GitHub Actions / CI logs.** Public workflow runs can leak secrets in logs. Look for
  misconfigured workflows (gato audit; `pull_request_target` plus checkout of PR code).
- **GitLab/Bitbucket public projects**, **Docker Hub images** (`docker history`, env in
  layers), **npm/PyPI packages** published by the org (internal package names leaked in
  `package.json` → dependency-confusion recon: an unclaimed internal package name is a
  candidate; NEVER publish one).
- **Public Postman workspaces** (porch-pirate, postleaksNG) and **SwaggerHub** (SwaggerSpy).
  These hold real requests, often with live tokens, internal hosts, and undocumented endpoints.
- **Paste sites / code search engines** (grep.app, searchcode, publicwww).
- Found credentials: record the location and type only (redact), flag them for the human,
  and never log in with them.

## Search-engine dorks (TBHM / reconFTW google_dorks)
`site:acme.com -www.acme.com` (iterate exclusions) · `site:acme.com ext:pdf|doc|xls|sql|log|bak|env|conf`
· `site:acme.com inurl:admin|login|dashboard|api|swagger|graphql` · `site:acme.com intitle:"index of"`
· `site:*.acme.com -site:www.acme.com` · `site:trello.com|atlassian.net|notion.site "acme"`
· `site:s3.amazonaws.com "acme"`. Document metadata (metagoofil + exiftool) gives
usernames, internal paths, software versions, and printer/server names.

## Cloud storage
- Bucket name candidates: the company name, brands, domains with `.`→`-`, subdomain
  labels, and names found in JS/CSP/source maps, combined with suffixes
  (`-prod`, `-dev`, `-staging`, `-backup`, `-assets`, `-static`, `-media`, `-uploads`, `-logs`,
  `-data`, `-public`, `-private`, `-files`, `-cdn`, `-www`) and prefixes.
- Check S3 (`<n>.s3.amazonaws.com`), GCS (`storage.googleapis.com/<n>`), Azure
  (`<n>.blob.core.windows.net/<container>` for public/static/media/images/assets/backup/files/cdn),
  and DigitalOcean Spaces. 200 = public listing, 403 = exists, 404 = free. (cloud_enum / S3Scanner.)
- Firebase: from the JS config, check `https://<project>.firebaseio.com/.json` (open DB) and
  Firestore/Storage rules. API keys found in an APK or JS are expected; the misconfigured
  rules are the bug.
- Only listing/reading the existence state is recon. Never write to a bucket.

## SaaS tenants (reconFTW third_party_misconfigs)
Atlassian (`acme.atlassian.net`: public Jira/Confluence spaces, open signup), Slack
(`acme.slack.com` signup domains), Zendesk/Freshdesk (public KB, open ticket creation),
Okta (`acme.okta.com`), Salesforce communities (`acme.my.site.com`, guest-user Aura
access), ServiceNow (`acme.service-now.com` public KB/widgets), HubSpot, Intercom.
M365/Azure: tenant ID and domains via OpenID config
(`login.microsoftonline.com/acme.com/.well-known/openid-configuration`). Note each
tenant and whether the program includes it.

## Mobile apps (if in scope or listed)
- Find app IDs from the store, `assetlinks.json`, and `apple-app-site-association`.
- APK: decompile (jadx/apktool) and extract base URLs, API hosts, endpoints, keys,
  deep-link schemes, certificate pinning, and Firebase config. Feed the hosts and
  endpoints into chapters 02/05/06. Mobile backends are often less hardened than web.

## Email & identity hygiene (low bounty value, quick)
SPF/DMARC (`dig TXT acme.com`, `dig TXT _dmarc.acme.com`). Most programs exclude spoofing
reports, so this is only context. SPF `include:`s reveal SaaS vendors and mail IPs (origin hints).
