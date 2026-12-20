# reporter-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | voice | every run: how experienced hunters actually write; words and habits that make a report look generated |
| 02 | structure | drafting: section order, title formula, Bugcrowd vs HackerOne vs Intigriti differences, chained reports |
| 03 | steps | writing Steps to reproduce: one action per step, exact values, "You should see", setup vs attack |
| 04 | evidence | screenshots, trimming request/response, redaction, repro.sh / poc.html templates |
| 05 | impact-severity | writing Impact honestly, keeping the triager's severity, limits that build trust |
| 06 | class-templates | ready-made step and impact patterns for XSS, IDOR/authz, SSRF, RCE/SSTI, info leak, chains |
| 07 | dry-run-lint | proving the report is reproducible before the human reads it |
| 08 | commands | every tool + one-liner |

## The pipeline (per report)
packet (`bin/writeup packet`) → read all evidence + triage.md → one-sentence story → draft (02, 03, 06) → evidence &
repro.sh (04) → impact (05) → dry run (07) → lint (07) → 60-second triager re-read → `bin/writeup done` → hand-off.

## The test of a good report
A triager who has never seen this app reproduces it on the first try, without asking a question, in under 10 minutes,
and writes the same severity you did.
