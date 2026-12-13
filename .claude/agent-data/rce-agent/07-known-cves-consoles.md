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
