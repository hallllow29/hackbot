# 03 · Infrastructure: CDN/WAF, origin IPs, ports, virtual hosts

## Classify every IP first
- `cdncheck` (or `httpx -cdn`) splits CDN/WAF edges from origin IPs. **Never port-scan CDN
  edges**: it's noise, it tells you nothing, and it's someone else's infrastructure.
- `wafw00f` on the live web set records which WAF fronts which host. A non-WAF sibling of a
  WAF-protected app is the soft path.

## Origin IP discovery behind CDNs (verified: Trickest research)
Candidate sources, cheapest first:
1. Historical DNS A records from before the move to the CDN (SecurityTrails history,
   ViewDNS, Wayback DNS-ish data).
2. DNS-only names that are not proxied: `mail`, `ftp`, `cpanel`, `dev`, `direct`, `origin`,
   `staging`. These often resolve straight to the origin or its neighbours.
3. MX records and the SPF `ip4:` ranges in TXT. CDNs rarely front mail.
4. CT hostnames for legacy or staging names.
5. Search engines for the same certificate, title, or favicon: Shodan
   `ssl.cert.subject.cn:"acme.com"`, `http.title:"<exact title>"`, `http.favicon.hash:<h>`,
   and Censys `services.tls.certificates.leaf_data.subject.common_name: acme.com`.
6. Exhaustive fallback (heavy, needs the human's OK): scan cloud ranges with the target
   Host header. Trickest ran this over AWS ranges with httpx, then filtered by a unique
   string, clustered by title/length/simhash, and verified with hakoriginfinder.

**Confirm** each candidate by sending the real Host/SNI to the IP *through the proxy*, then
compare title, body hash, length, and certificate with the CDN response. An origin that
answers directly bypasses the WAF and IP allow-lists, and is usually its own reportable
issue plus a force multiplier for everything else. Before testing an origin IP, check that
it is in scope: the IP itself or the hostname rules.

## Ports (only with program permission)
- Passive first, with zero target contact: Shodan InternetDB (`https://internetdb.shodan.io/<ip>`)
  or smap. These give open ports, CPEs, and vulns from Shodan's own scans.
- Active: `naabu` SYN/CONNECT on top 1000 (or the web-ports list) as a prefilter, then
  `nmap -sV -Pn --open` on what's open. reconFTW defaults to
  `--top-ports 200 -sV -n -Pn --open --max-retries 2 --script vulners`.
- Uncommon web ports are where forgotten admin panels live (reconFTW probes about 100):
  81,300,591,593,832,981,1010,1311,2082,2087,2095,2096,2480,3000,3128,3333,4243,4567,4711,4712,
  4993,5000,5104,5108,5601,5800,6543,7000,7396,7474,8000,8001,8008,8014,8042,8069,8080,8081,
  8088,8090,8091,8118,8123,8172,8222,8243,8280,8281,8333,8443,8500,8834,8880,8888,8983,9000,
  9043,9060,9080,9090,9091,9200,9443,9800,9981,12443,16080,18091,18092,20720,28017.
- High-value services: Jenkins, GitLab, Grafana, Kibana (5601), Elasticsearch (9200),
  Prometheus (9090), Consul (8500), the k8s API (6443) and kubelet (10250), the Docker API
  (2375), Redis (6379), Mongo (27017), Postgres/MySQL, RabbitMQ mgmt (15672), Solr (8983),
  Spring admin, Jupyter (8888), and gRPC with reflection (50051, `grpcurl -plaintext ip:port list`).
- Report-worthy as-is: unauthenticated data stores and admin consoles. Record them; don't
  dump data.

## Virtual hosts
- Many IPs serve different apps depending on the Host header. For every origin IP and
  every interesting live IP, fuzz `Host:` with the known subdomain list plus the dead names
  from `unresolved.txt` plus `localhost`, `admin`, `internal`, `intranet`, `staging`. Use
  `ffuf -H "Host: FUZZ.acme.com" -u https://<ip>/ -fs <default-size>` through the proxy,
  with low RPS. Requires program permission for active fuzzing.
- Dead DNS names that still answer as vhosts are often decommissioned-but-running apps:
  prime targets.
