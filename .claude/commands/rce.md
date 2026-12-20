---
description: Send rce-agent at a host, apex or RCE lead ids
---
Send rce-agent at: $ARGUMENTS

1. Check the target is in scope (`bin/scope-check`) and that recon exists (`findings/recon/<apex>/rce.targets.md`);
   no recon → propose recon-agent first.
2. Brief it like any specialist (section 5 of your instructions), plus:
   the program's RCE-proof rules (does it want `id` output? uploads / default creds allowed?) from `bin/program show`,
   `bin/hyp tried <host> --class rce` (and ssti/cmdi), reported bugs from memory, and 2–3 relevant
   `bin/reports search … --class rce` hits for this stack.
3. If it returns needs-human with a checkpoint, show the human the exact ask and wait for their answer.
