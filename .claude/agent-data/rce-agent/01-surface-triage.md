# 01 — Surface triage: where RCE hides

## Start from recon (never re-enumerate)
- `findings/recon/<apex>/rce.targets.md` — hosts ranked by code-execution surface (products with RCE history, exposed
  consoles, nuclei rce/cve hits, command/file/template-like params, input-processing features, serialized blobs).
- `wellknown.jsonl` (consoles, actuator, phpinfo, profilers), `nuclei.jsonl`, `buckets/ssti.txt`, `buckets/lfi.txt`,
  `buckets/debug.txt`, `profiles.md` (stack per app), `auth.md` (logged-in features), `js.src.*` (backend hints, env names).
- `bin/hyp tried <host> --class rce` / `--class ssti` — what was already tried. Don't repeat it.

## Feature → likely sink (think like the developer)
| feature | what runs underneath | chapter |
|---|---|---|
| ping / traceroute / DNS lookup / "test connection" / webhook tester | shell `ping`, `nslookup`, `curl` | 02 |
| image upload / avatar / thumbnail / resize / crop | ImageMagick, GraphicsMagick, libvips, ExifTool | 05 |
| PDF export / invoice / report / "print" | wkhtmltopdf, headless Chrome, LaTeX, Ghostscript, Prince | 05, 03 |
| document import (docx/xlsx/odt/csv) / preview | LibreOffice/soffice, Apache POI, pandoc | 05 |
| archive upload (zip/tar) / theme / plugin / backup restore | extraction (zip slip), code loading | 05 |
| email templates / notification text / "customize message" / invoice notes | template engine | 03 |
| video/audio upload | ffmpeg (HLS playlist SSRF/LFI) | 05 |
| git URL / repo import / mirror | `git clone` with `--upload-pack`, ext:: transports | 02 |
| "run report" / "custom formula" / rules engine / calculated fields | expression languages, eval | 06 |
| search with advanced syntax / filters on Java stacks | OGNL/SpEL/EL | 06 |
| cookies/params that are long base64 blobs | serialized objects | 04 |
| admin/devops tools (Jenkins, Airflow, Jupyter, Rundeck, Nexus, SonarQube) | code execution BY DESIGN | 07 |

## Stack → first moves
- **Java** (Spring, Struts, Tomcat, WebLogic, JBoss, Liferay, Confluence): actuator/jolokia (07), SpEL/OGNL (06),
  Java deserialization `rO0AB` (04), Log4Shell lookups in headers (06), template engines FreeMarker/Velocity/Thymeleaf (03).
- **PHP** (Laravel, Symfony, WordPress, Drupal, Magento): debug modes (Ignition, `_profiler`), uploads (05),
  `unserialize` / PHAR (04), Twig/Smarty/Blade (03), plugin CVEs (07).
- **Python** (Django, Flask, FastAPI): Jinja2/Mako/Tornado SSTI (03), pickle/YAML (04), debug console (Werkzeug `/console`).
- **Node** (Express, Next, Nest): server-side prototype pollution (06), Pug/EJS/Handlebars/Nunjucks SSTI (03),
  `node-serialize`, `eval`/`vm` in "formula" features, child_process in converters.
- **Ruby** (Rails): ERB/Slim SSTI, Marshal/YAML deserialization (cookies with old `secret_key_base`), ImageMagick.
- **.NET** (ASP.NET, IIS): ViewState (needs machineKey), Telerik, `$type` JSON.NET, Razor SSTI, upload to `.aspx`.

## Budget
Per host: map the inputs first (20–40 requests), then probes on the 3–10 most promising params. Probes are
`ssti-probe` (~12 req/param) and `cmdi-probe` (~16 req/param + sleeps). Never spray every param of every URL.
