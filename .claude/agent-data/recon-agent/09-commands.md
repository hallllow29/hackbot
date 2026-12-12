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
