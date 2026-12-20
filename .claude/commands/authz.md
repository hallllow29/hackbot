---
description: Send access-control-agent at a host, apex or IDOR/access-control lead ids
---
Send access-control-agent at: $ARGUMENTS

1. Check the target is in scope (`bin/scope-check`), that recon exists (`findings/recon/<apex>/authz.targets.md`, ideally
   logged-in recon `auth.md`), and that `bin/accounts list` shows at least two test accounts for this program (different
   orgs if the app has organisations). Missing accounts → ask the human first; missing recon → propose recon-agent.
2. Brief it like any specialist (section 5 of your instructions), plus: the account names and roles, the program's rules on
   IDOR (unguessable-id policy, enumeration limits), `bin/hyp tried <host> --class idor` and `--class access-control`,
   reported bugs from memory, and 2–3 relevant `bin/reports search … --class idor` hits for this stack.
3. If it returns needs-human (second account, admin account, approval for a state change), show the human the exact ask.
