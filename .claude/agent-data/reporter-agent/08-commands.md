# 08 — Commands

```bash
bin/writeup list                                   # SUBMIT findings and whether they have a report
bin/writeup packet F-0070 F-0072                   # one packet for a (chained) report → findings/reports/F-0070-F-0072/packet.md
bin/writeup lint findings/reports/F-0070-F-0072/report.md
bin/writeup done F-0070,F-0072 findings/reports/F-0070-F-0072/report.md
bin/kb get F-0070 · bin/triage packet F-0070 · bin/reports show <OWN-id> (the hunter's past reports, for tone)
bin/scope-check <host> · bin/caido send … (dry run) · bin/marker (random test markers)
bin/authz-replay / bin/ssrf-probe / bin/ssti-probe / bin/cmdi-probe — ONLY to re-run exactly what the report says
```
