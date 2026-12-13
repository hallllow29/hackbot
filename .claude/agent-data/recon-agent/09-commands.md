# 09 · Command cheatsheet (proxy, header, and rate already wired)

```bash
P="http://${CAIDO_PROXY:-127.0.0.1:8080}"; H="${HACKBOT_BB_HEADER:-X-Recon: hackbot}"; R="${HACKBOT_RPS:-2}"
# every host/URL list goes through the gate first:
bin/scope-check - < hosts.txt | awk '/^ALLOW/{print $2}' > ok.txt
```

## Engine
```bash
bin/full-recon acme.com                    # phases 1-3,5-10, resumable
bin/full-recon acme.com --deep             # big wordlists, recursion, full nuclei (slow)
bin/full-recon acme.com --ports            # + port scan (program permission!)
bin/full-recon acme.com --phases 5,6 --force   # re-run selected phases
```

## DNS
```bash
subfinder -d acme.com -all -silent
puredns bruteforce words.txt acme.com -r resolvers.txt --resolvers-trusted trusted.txt -q
alterx -l resolved.txt -silent -limit 60000 | puredns resolve -r resolvers.txt -q
dnsx -l names.txt -a -aaaa -cname -mx -txt -ns -resp -json -r resolvers.txt
dnsx -l ips.txt -ptr -resp                        # reverse DNS on in-scope CIDRs
dig AXFR acme.com @ns1.acme.com
tlsx -l ip_ports.txt -san -cn -silent             # names from certificates
```

## HTTP / crawl (always through the proxy)
```bash
~/go/bin/httpx -l ok.txt -http-proxy "$P" -H "$H" -rl "$R" -status-code -title -tech-detect \
  -web-server -cdn -favicon -tls-grab -ip -cname -content-length -location -json
katana -list live.txt -proxy "$P" -H "$H" -rl "$R" -jc -duf -d 3 -fs fqdn \
  -cos '(logout|signout|delete|remove|destroy|unsubscribe|revoke|reset)'
curl -sk -x "$P" -H "$H" https://app.acme.com/_next/static/<buildId>/_buildManifest.js
curl -sk -x "$P" -H "$H" -o /dev/null -w '%{http_code}\n' https://app.acme.com/static/js/main.abc.js.map
```

## Content / params (light, top hosts only)
```bash
ffuf -u https://app.acme.com/FUZZ -w list.txt -x "$P" -H "$H" -rate "$R" -mc all -fc 404 -ac
ffuf -u https://<ip>/ -H "Host: FUZZ.acme.com" -w subs.txt -x "$P" -rate "$R" -fs <default_len>   # vhosts (permission)
arjun -u https://app.acme.com/endpoint --proxy "$P" --headers "$H" --rate-limit "$R"
```

## Ports (permission) / passive ports
```bash
curl -s https://internetdb.shodan.io/<ip>        # passive: ports/CPEs/vulns, zero target contact
naabu -list noncdn.txt -top-ports 1000 -rate 100 -exclude-cdn -silent
nmap -iL noncdn.txt --top-ports 200 -sV -n -Pn --open --max-retries 2
```

## Nuclei (safe)
```bash
nuclei -l live.txt -proxy "$P" -H "$H" -rl "$R" -as -etags dos,fuzz,intrusive,bruteforce
nuclei -l live.txt -proxy "$P" -H "$H" -rl "$R" -tags exposure,misconfig,takeover,panel,config
```

## Record
```bash
bin/kb add --target <host> --url <url> --title "<lead>" --class "<bug-class>" --status lead --notes "<evidence>"
bin/library match <tech...>
```


## C2 dashboard & screenshots (127.0.0.1:5000)
```bash
bin/c2 serve --open                                   # human's dashboard, split by program
export HACKBOT_PROGRAM=<program-slug>                 # once per engagement (same slug as knowledge/<program>.md)
bin/c2 step <apex> <A..L> running|done|skipped|blocked --note "…"   # coverage: EVERY step, every apex
bin/c2 event <apex> "msg" --kind info|warn|lead
bin/recon-shots <apex> [--max N] [--force] [--in urls.txt]          # screenshots via Caido, scope-gated
bin/c2 push <apex>                                    # ingest findings/recon/<apex>/ (auto after shots + at end)
bin/c2 priority <host[:port]> must-see|high|normal|low|ignore --reason "…" --class "…"
bin/c2 note <host> "…" ;  bin/c2 must-see [--json] ;  bin/c2 programs
```

## Recon intel tools (engine phases 12–14; run standalone after adding data)
```bash
bin/recon-wellknown <apex> [--max-hosts 150] [--budget 2500] [--hosts file]   # exposed-file sweep, content-validated (proxy, scope, RPS)
bin/js-sourcemaps   <apex> [--no-guess] [--max-guess 150] [--keep-vendor]     # source maps -> js/src/, routes/env/hosts/notes/authz
bin/recon-keys                                                                # which data sources are active (never prints values)
bin/recon-intel     <apex> [--max-ips 1500] [--favicons 6] [--no-shodan|--no-censys|--no-urlscan|--no-internetdb]  # phase 16: Shodan/Censys/urlscan, no target traffic
bin/recon-deep      <apex> [--only chunks,history,dns] [--max-chunks 300] [--history-hosts 8] [--walk]  # phase 15: hidden chunks, removed endpoints, SaaS/SRV/NSEC, private-IP names
bin/recon-screens   <apex> [--force] [--tool auto|gowitness|playwright]       # phase 11: gowitness via Caido, out-of-scope redirects -> recon-shots
bin/recon-diff      <apex> [--no-snapshot] [--json]                           # offline: snapshot + diff vs previous run -> diff.md
bin/recon-profile   <apex> [--top 40]                                         # offline: one card per app -> profiles.md
bin/full-recon <apex> --phases 12,13,14 --force                               # re-run only the intel phases
```
All network tools share `bin/hbnet.py`: scope-check (default-deny), Caido only (refuse without `$CAIDO_PROXY`),
`$HACKBOT_BB_HEADER`, `$HACKBOT_RPS`, GET only, redirects never followed. Secrets are never written: `.env` → names only.

## Quality, logged-in surface, XSS hand-off (added 2026-12)
```bash
bin/recon-check <apex>            # quality gate: phases finished, sources alive, funnel, scope leaks, your judgement → grade A/B/C
bin/recon-check <apex> --json     # same for the harness / dashboard
bin/accounts                      # test accounts of the active program (names/roles/hosts only, never values)
bin/recon-auth <apex> [--account userA] [--depth 2]   # phase 17: crawl as each account through Caido → auth.md
bin/recon-xss-targets <apex>      # hosts ranked by XSS surface → xss.targets.md (runs automatically after phase 14)
bin/full-recon <apex> --phases 17,7,8,13,14 --force   # after adding accounts: map the logged-in app and re-mine it
cat findings/recon/<apex>/raw/src/counts.tsv           # names per passive source (0 = that source failed)
ls findings/recon/<apex>/.done/                        # phases that finished cleanly (others re-run on the next call)
```

