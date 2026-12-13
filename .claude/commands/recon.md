---
description: Send recon-agent to map an apex (full recon)
argument-hint: "<apex> [notes]"
---
Send recon-agent to do full recon of: $ARGUMENTS
First `bin/scope-check` the apex and check `bin/brief` that no other recon runs on this program. Write the brief with
the harness section 5 format: include known dead ends, the program's port-scan rule, and the RPS budget. Run it in the
background and tell me when it hands off.
