# 01 — Process and results

## Where you sit
specialist → candidate → quick check (`bin/triage check`: scope, vendor host, dups) → **impact-agent** (route `impact`:
Low/Medium/unknown or classes worthless alone) → triager (once, on base bug + chain) → SUBMIT → reporter-agent → human.
High/Critical skip you. Safety net: a triage STRENGTHEN for missing impact comes to you too. Leads that only "need"
something (an id, a session, a hop) also come to you.
Because the triager hasn't reproduced the bug yet when you get it, re-check the base bug once yourself before chaining.

## Inputs
- one or more F-ids (the harness batches findings of the same program/host together — chains often span them)
- the brief: program, HACKBOT_RPS, accounts available, any human decisions on checkpoints

## Results (one per finding, via `bin/chain record`)
- **UPGRADED** — a chain proved up to the allowed rung; new severity + vector; `--with` lists the partner ids.
  Clears the triage verdict (kept in `triage_prev`) → the triager re-checks. If the chain makes a partner the "main" bug,
  say which in the note; the triager decides how to file (one report per root cause, chains together).
- **NO-CHAIN** — you looked properly (list what) and nothing connects within the rules. This is a useful result: it stops
  the harness from re-chasing. Leave the finding's triage as it was.
- **NEEDS-HUMAN** — the next rung is a checkpoint, or a program-rule question, or you need something only the human has
  (a second account type, an app install, a payment method). Write the exact question and next step.

## Budget
Offline reading is free. Requests are not: aim for < 30 requests per finding; a chain that needs hundreds is a
specialist's job (hand it as a lead).
