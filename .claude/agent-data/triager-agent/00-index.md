# triager-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | process | every run: the triage pipeline, the three verdicts, what you may and may not do |
| 02 | kill-list | checking eligibility: HackerOne core ineligible findings, common N/A reasons per class |
| 03 | reproduction | reproducing from the write-up alone (fresh session, report's steps only) |
| 04 | duplicates | dedup: own reports, program memory REPORTED, report library, known CVEs/scanner noise |
| 05 | severity | re-scoring: CVSS 3.1 honesty rules, Bugcrowd VRT priorities, program severity tables |
| 06 | objections | the triager objections per class (XSS / RCE / access control / SSRF / other) and what answers them |
| 07 | report-quality | title, summary, steps, impact, PoC — what makes a triager say "valid" in one read |
| 08 | commands | every tool + one-liner |

## The pipeline (per candidate)
packet (`bin/triage packet F-id`) → eligibility (02) → duplicates (04) → reproduce from the write-up only (03) → attack it
with the objections (06) → re-score (05) → write the verdict (`bin/triage verdict`) → hand-off.
Default stance: the finding is NOT valid until you've reproduced it yourself and it survived every objection.
