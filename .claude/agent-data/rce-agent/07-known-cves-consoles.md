# 07 — Known products, CVEs, exposed consoles

## Consoles & debug surfaces (code execution BY DESIGN — report reach, don't run commands)
| surface | check | proof without exec |
|---|---|---|
| Jenkins `/script`, `/scriptText` | 200 without login | page shows "Script Console" + version; `/whoAmI` = anonymous |
| Spring actuator `/actuator/env`, `/jolokia`, `/heapdump`, `/gateway/routes` | 200 + JSON | list endpoints & keys NAMES (mask values); jolokia `list` shows MBeans (logback reload → RCE path) |
| Werkzeug debugger `/console` | PIN prompt / open console | page + version; PIN lock = lower severity |
| Laravel Ignition `/_ignition/execute-solution` | 405/200 on GET, APP_DEBUG errors | version (CVE-2021-3129 < 2.5.2) — no exploit chain on prod |
| Symfony `/_profiler` | profiler UI | `/_profiler/phpinfo`, request tokens (secrets → mask) |
| phpinfo | exposed | report as info disclosure; useful for versions/disable_functions |
| Jupyter / JupyterLab, Airflow, Rundeck, Kibana Dev Tools, Grafana | open without auth | screenshot of the UI + version |
| Adminer/phpMyAdmin/H2 console | open | H2 `jdbc:h2:mem:` + `CREATE ALIAS` = RCE → stop at "console reachable without auth" |
| Docker API `:2375`, Kubelet `:10250`, etcd | port open (recon/naabu) | `GET /version` only |
| Tomcat manager `/manager/html` | 401 (default creds? DON'T guess creds unless program allows) | report exposure only |

**Default/weak credentials**: only if the program explicitly allows credential testing; max 3 attempts; else note as lead.

## Known CVEs
1. Product + version from recon (`http.jsonl` tech, headers, `/version`, JS banners, favicons, `X-Generator`).
2. Look up advisories: WebSearch "<product> <version> RCE CVE", vendor advisory, CISA KEV, nuclei template ids.
3. Use the DETECTION check only (version endpoint, a harmless marker the advisory describes, nuclei template with
   `-tags` limited to that CVE and `-rl` low). Nuclei templates marked intrusive/RCE that execute commands: run only
   ones that use OOB/arith proofs; read the template first.
4. Patched-but-misconfigured is common: check every reachable instance (staging/old hosts from recon).
5. Edge appliances (Citrix/Fortinet/Ivanti/F5/Pulse): version banner + advisory match is usually enough for the report;
   exploitation of appliances is high-risk — checkpoint before anything beyond version detection.

## nuclei (targeted, never full runs)
`nuclei -u https://host -id CVE-2023-XXXX -rl 2 -c 1 -proxy http://$CAIDO_PROXY -H "$HACKBOT_BB_HEADER"`
or `-tags <product> -severity critical,high` on ONE host. Never the full template set.

## Version fingerprints (read the version with ONE normal request, then `bin/rce-gadgets cve <product> --version V`)
| product | where the version shows |
|---|---|
| Jenkins | `X-Jenkins` header on any page; `/login` footer |
| Confluence | `<meta name="ajs-version-number">`; footer "Powered by Atlassian Confluence x.y" |
| Jira | `<meta name="ajs-version-number">`, `/rest/api/2/serverInfo` |
| GitLab | `/help` (logged in), `/assets/webpack/manifest.json` hashes, `/api/v4/version` (auth) |
| Spring Boot | `/actuator/info`, whitelabel error page = Spring; `X-Application-Context` (old) |
| Tomcat | default error page footer `Apache Tomcat/9.0.x`; `/docs/` |
| WebLogic | `/console/login/LoginForm.jsp` footer; T3 banner on 7001 |
| Apache httpd / nginx / IIS | `Server` header; error pages |
| PHP | `X-Powered-By: PHP/8.x`; phpinfo exposures |
| Laravel | `laravel_session` cookie; Ignition error page (APP_DEBUG) shows Laravel + PHP versions |
| Drupal | `X-Generator: Drupal N`; `/CHANGELOG.txt` (≤7) |
| WordPress | `<meta name="generator">`, `/wp-json/` namespaces, plugin `readme.txt` "Stable tag" |
| Magento | `/magento_version` (2.x) |
| Liferay | `Liferay-Portal` header |
| Solr | `/solr/admin/info/system?wt=json` (if open) |
| Elasticsearch / Kibana | `GET /` JSON `version.number`; Kibana `kbn-version` header |
| Grafana | `/api/health` → `version` |
| SonarQube | `/api/server/version` |
| Nexus | `Server: Nexus/x` header |
| TeamCity | `/login.html` footer, `/app/rest/server` |
| Citrix NetScaler | `/vpn/index.html` + `?v=<hash>` on static files → version tables (public) |
| Fortinet FortiOS | `/remote/login` + static asset hashes |
| Ivanti Connect Secure | `/dana-na/` paths; `/dana-na/nc/nc_gina_ver.txt` |
| Exchange | `/owa/auth/x.js` build number, `X-OWA-Version` header |
| Telerik UI | `Telerik.Web.UI.WebResource.axd`; JS `Telerik.Web.UI` version in resources |
| Next.js | `/_next/` assets, `x-powered-by: Next.js`; App Router = `/_next/static/chunks/app/` |
| Struts | `.action`/`.do` URLs, `struts` in errors |
| ColdFusion | `/CFIDE/administrator/`, `/cf_scripts/scripts/ajax/package/cfajax.js` |
| Craft CMS | `X-Powered-By: Craft CMS`; `/index.php?p=admin` |
Version ranges are in the advisory — quote the advisory URL in the report. "Version is in the vulnerable range" +
"vulnerable endpoint reachable" is a valid report for many programs even without exploitation; say so honestly.

## Workflow per product hit
1. `bin/rce-gadgets cve <product> [--version V]` → KEV entries (exploited in the wild = top priority) + templates.
2. Read the template file it prints (what does it send? DETECT / OOB / EXECUTES).
3. DETECT/OOB: `bin/rce-gadgets nuclei <id> <url>` prints the scoped, proxied, rate-limited command → run it once.
   EXECUTES: checkpoint first (the template runs a command such as `id` on the target).
4. No template: read the advisory (WebSearch), find the vendor's own indicator (version endpoint, behaviour change),
   test that only.
5. Check every other host running the same product (recon `http.jsonl` tech) — staging boxes lag on patches.
