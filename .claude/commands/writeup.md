---
description: "Write submission reports (reporter-agent): human voice, step-by-step reproduction, dry-run + lint"
---
Write reports for: $ARGUMENTS   (SUBMIT ids — several ids = one chained report; empty = every SUBMIT without a report)

1. `bin/writeup list` — pick the SUBMIT ids without a report (or use the ones given). Untriaged → run /triage first.
2. Spawn `reporter-agent` with: the ids (chained ids together, as the triager's note says), the program's platform and
   required text (header, test-account domain) from program memory, `HACKBOT_RPS`, and "dry-run your own steps; never escalate".
3. Report back per report: path · lint result · dry-run result · final title/severity. Tell the human it's on the
   dashboard under **My reports** (read, edit, copy into the platform). The human submits.
