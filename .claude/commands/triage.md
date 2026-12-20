---
description: "Run the findings pipeline: quick check → impact → triager → report"
---
Pipeline for: $ARGUMENTS   (candidate ids, or empty = every new candidate of the active program)

1. **Quick check** — `bin/triage check <ids>` (or `--new`), offline. FAIL → tell the human, stop. HOLD → ask the human the
   one question it prints, wait. PASS → its route.
2. **Impact** (route `impact`) — spawn `impact-agent` with all those ids in one spawn (program limits, accounts, `HACKBOT_RPS`).
   High/Critical (route `triager`) skip this.
3. **Triager** — spawn `triager-agent` once on the final version (base bug + chain partners together), with the program's
   severity table/rules and "reproduce only what the write-up did — never escalate".
4. **Report** — every SUBMIT: spawn `reporter-agent` right away (no question; chained ids together).
5. Report back per id: gate · impact result · verdict · severity · final title + report path / what's missing / closing reason.
