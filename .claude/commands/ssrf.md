---
description: Send ssrf-agent at a host, apex or SSRF lead ids
---
Send ssrf-agent at: $ARGUMENTS

1. Check the target is in scope (`bin/scope-check`) and that recon exists (`findings/recon/<apex>/ssrf.targets.md`);
   missing recon → propose recon-agent first. Check the program allows out-of-band callbacks (interactsh) — if it requires
   its own collaborator, put that in the brief. Start `bin/oob start` if it isn't running.
2. Brief it like any specialist (section 5 of your instructions), plus: whether blind SSRF / DNS-only callbacks are excluded,
   the cloud provider if recon saw one, test account names for authenticated sinks, `bin/hyp tried <host> --class ssrf`,
   reported bugs from memory, and 2–3 relevant `bin/reports search … --class ssrf` hits.
3. Its CHECKPOINTs (file:// reads, internal state changes, credential proof) go to the human verbatim — never approve them yourself.
