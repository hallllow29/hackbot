# 04 · Web fingerprinting & triage of live services

## Probe richly once (engine phase 5)
httpx with title, status, tech, server, CDN, favicon, TLS, IP, CNAME, length, location, hash,
on the 80/443 set and the uncommon-ports set (chapter 03). Keep the raw JSON: everything
downstream clusters on it.

## Cluster before you test
- Group by (title, body hash or length, status, favicon). One cluster is one application.
  Test the best member (a non-prod host, no WAF, older version) and list the rest as
  siblings: a bug found on one usually works on all of them.
- Singletons with unique titles are custom apps. Custom apps are where the bugs are.
  CDN/marketing clusters with 200 members are not leads.

## Screenshots and visual diff
- Screenshot every live service (gowitness or nuclei headless). Store hashes so the next run
  can diff them (reconFTW keeps `hashes_prev.txt` → `diff_changed.txt`). A visually changed
  page means a new feature or deploy, and new code is untested code.

## Signals that make a host a lead
- **401/403** at the root or on paths: access-control bypass material (path normalisation,
  verb change, header-based routing). Hand these to the exploit agent as a bucket.
- **Default pages**: "Welcome to nginx", IIS default, Tomcat manager, "Index of /",
  phpinfo, Spring Whitelabel error, Laravel/Django debug pages, Swagger UI, GraphiQL.
- **Non-prod in the name or title** (dev/stg/uat/qa/test/sandbox/demo/preview/beta/old/legacy/v1).
- **Version leaks** (Server, X-Powered-By, generator meta, asset paths with versions):
  map them to CVEs (nuclei `-as`, the vulners script, exploit-db). Record them as leads
  with the CVE id. Do not fire exploits.
- **Login portals** (SSO, Okta, ADFS, custom). They mark the authenticated surface and need
  accounts. Flag them for the human if the program provides test accounts.
- **Unusual tech for the org** (one Ruby app in a Java shop): often a contractor build or an
  acquisition.

## CMS / platform specifics
- WordPress: `/wp-json/wp/v2/users` (user enumeration), `/wp-json/` route list, plugin
  versions via readme.txt. CMSeeK/wpscan in passive mode.
- Drupal/Joomla/Magento/Sitecore/AEM: dispatcher bypass paths, `/system/console`, `.json`
  selectors, admin paths. AEM is a classic bounty goldmine.
- IIS: 8.3 short-name enumeration (`shortscan`) reveals hidden file and dir names. Also
  check trace.axd and elmah.axd.
- Java/Spring: `/actuator/*`, `/env`, `/heapdump`, `/jolokia`, `/swagger-ui.html`, `/v2|v3/api-docs`.
- Node/Next/Nuxt: see chapter 05 for build manifests.
- Jira/Confluence/GitLab/Jenkins self-hosted: version leak → known CVEs, plus anonymous
  access (public projects, signup enabled, `/rest/api/2/...`, `/explore`, `/script`).

## Record in the hand-off
Per cluster: representative URL, sibling count, tech plus version, WAF yes/no, why it's
interesting, suggested bug class.
