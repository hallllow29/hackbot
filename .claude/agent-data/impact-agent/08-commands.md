# 08 — Commands

```bash
bin/chain list [--program S]                 # who needs an impact pass, best first
bin/chain packet F-0086                      # → findings/impact/F-0086/packet.md
bin/chain record F-0086 UPGRADED --with F-0090 --severity High --cvss 'CVSS:3.1/…' --note "XSS on lockers + … → …"
bin/chain record F-0062 NO-CHAIN --note "download ids are random 128-bit; no listing/leak found in KB, recon, JS, archive"
bin/chain record F-0059 NEEDS-HUMAN --note "next rung = act-as with a second employee role; needs a staff test account"
bin/kb get F-x · bin/kb list --target <host> · bin/kb set F-x "notes=…" · bin/kb add … --status candidate
bin/reports search "open redirect oauth" [--class xss] · bin/reports show <id>
bin/scope-check <host> · bin/caido send … · bin/marker · bin/accounts list · bin/oob start (callbacks)
grep -i '<pattern>' findings/recon/<apex>/{urls.txt,js.endpoints.txt,params.txt,endpoints.jsonl}
```
