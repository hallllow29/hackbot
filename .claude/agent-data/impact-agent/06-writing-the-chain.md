# 06 — Writing the chain down

The triager re-checks you and the reporter writes from your notes. Give them:

1. **One line:** "<attacker> uses <bug A> (F-x) to get <piece>, then <bug B> (F-y) to <impact> on <victim>."
2. **Links table:** link · F-id · proven by (file) · rung reached.
3. **Preconditions:** account type, victim interaction (UI:R?), timing windows, what the attacker must already know.
4. **Where the missing piece came from** in the real world (not your test): "order numbers are sequential" /
   "UUIDs appear in the public share URL" / "codes pass through /redirect?url= on the allowed host".
5. **What you did NOT do** and why (program limit / checkpoint): "did not redeem the code (no-ATO rule)".
6. **Severity:** vector with one-line justification for AC/PR/UI/S. Compare with the old severity.
7. **Filing advice:** one report (same root cause / chain) vs separate; which F-id is the main one.

Append this to the KB notes of the main F-id (`bin/kb set <id> "notes=…"` — keep the old notes) and save it as
`findings/impact/<F-id>/chain.md`.
