# 08 — Commands

```bash
bin/triage list                           # candidates and their triage state (untriaged first)
bin/triage packet F-0012                  # everything for one candidate → findings/triage/F-0012/packet.md
                                          #   (KB entry, evidence files, scope/exclusions, program memory REPORTED/DEAD ENDS,
                                          #    dup search hits, CVSS recomputed, class checklist, kill-list matches)
bin/triage verdict F-0012 SUBMIT --severity High --cvss 'CVSS:3.1/…' --title "…" --note "…"
bin/triage verdict F-0013 STRENGTHEN --note "show where victim uuid leaks; add control request"
bin/triage verdict F-0017 KILL --note "open redirect without additional impact (H1 core ineligible)"
bin/kb get F-0012 · bin/review F-0012 · bin/reports search "<x>" [--own] · bin/program show · bin/accounts list
bin/authz-replay / bin/ssrf-probe / bin/ssti-probe / bin/cmdi-probe — ONLY to re-run exactly what the report did
```
