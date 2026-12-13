---
description: Send xss-agent at a host, apex or XSS lead ids
argument-hint: "<host | apex | F-ids> [notes]"
---
Send xss-agent at: $ARGUMENTS
Before you brief it:
- scope-check the target and make sure recon exists for it (if not, propose recon-agent first).
- Make sure no other agent is on that host.
- Pull context: ranked reason (`bin/c2 must-see`), tech, the recon hand-off paths, related KB ids, dead ends and
  reported bugs from memory, and 2–3 relevant `bin/reports search … --class xss` hits for this stack.
Then brief it (harness section 5).
