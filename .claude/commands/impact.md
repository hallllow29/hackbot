---
description: "Impact & chaining pass (impact-agent): turn low/N-A findings into proven chains, within program limits"
---
Impact pass: $ARGUMENTS   (F-ids, or empty = `bin/chain list` for the active program)
Normally runs inside the pipeline (`/triage`): quick check → **impact** → triager → report. Ids should have passed `bin/triage check`.

1. `bin/chain list` — pick the ids (STRENGTHEN-for-impact, KILLed for no impact, Low/Medium SUBMITs, leads that need a piece).
   Batch findings of the same program/host into one spawn — chains often span them.
2. Spawn `impact-agent` with: the ids, the program's limits/rules (scope file + memory), accounts available, `HACKBOT_RPS`,
   and "prove only up to the rung the program allows; every escalation rung is a checkpoint".
3. Every finished id → `triager-agent` (UPGRADED with its partners, NO-CHAIN as is). NEEDS-HUMAN → put the exact question
   to the human first. Triager SUBMIT → `reporter-agent`.
