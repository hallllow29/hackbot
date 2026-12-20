# 05 — Internal reach & where to stop

## Proving internal reach (one page, read-only)
- Loopback admin/status pages: `http://127.0.0.1:<port>/` on the port the app itself uses, common sidecars (8080, 8000, 3000,
  5000, 8443, 9000, 9090, 15000 Envoy admin, 8500 Consul UI, 9200 Elasticsearch `/`, 2375 Docker `/version`, 10255 kubelet
  read-only `/pods`, 6443 k8s API `/version`). ≤5 ports per sink, chosen from evidence (stack, error messages, headers).
- Internal hostnames from recon (`deep.md`, JS, error pages, TLS SANs, `X-Backend` headers): `http://jenkins.internal/`,
  `http://admin.corp/`. Proof = title / version banner of ONE page.
- Spring Boot actuator `/actuator` listing (NOT `/env`, `/heapdump`), Elasticsearch `/` banner (NOT `_search`), Docker
  `/version` (NOT `/containers/json` beyond a count), Consul `/v1/status/leader`.

## STOP — CHECKPOINT (needs_human)
- Anything that would WRITE: gopher→Redis `SET`/`CONFIG`, FastCGI, SMTP send, Docker `/containers/create`, k8s POST, internal
  admin actions, memcached set. These are RCE-class chains → describe the path, don't execute; rce-agent/human decides.
- Reading secrets/data from internal services (env, DB rows, files, `.git`, backups).
- Internal port/host enumeration beyond 5 named targets.

## Escalation notes (for the report's impact section, not for executing)
SSRF → internal Jenkins script console (RCE), → Redis via gopher (RCE), → Docker API (RCE), → kubelet `/run` (RCE),
→ cloud credentials (account takeover of cloud resources), → internal admin without auth, → Shellshock on internal CGI
(PortSwigger lab). State the path and evidence for the first hop; the human decides whether to go further.
