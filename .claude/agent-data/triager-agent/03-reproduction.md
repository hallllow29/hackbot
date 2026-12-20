# 03 — Reproduction protocol

1. Read ONLY: the KB entry (`bin/kb get`), `findings/<class>/<F-id>/steps.md`, the request/response files. Not the
   specialist's chat, not its tooling logs.
2. Fresh state: new browser context (`browser_close`), the account(s) the report names (`bin/accounts browser <name>`),
   no leftover cookies/objects except what the steps create.
3. Follow the steps literally, through Caido. Record every request you send under `findings/triage/<F-id>/repro/`.
4. Outcomes:
   - Reproduced exactly → continue to objections.
   - Reproduced only with an extra step/knowledge → STRENGTHEN ("steps miss X").
   - Not reproduced: retry once (state, timing, account); still no → KILL (or STRENGTHEN if environment-dependent and the
     evidence is strong — e.g. a lab reset).
5. Per class, what "reproduced" means:
   | class | needs |
   |---|---|
   | XSS | payload executes in a real browser on the TARGET origin (`document.domain`), not in a sandbox domain / not only in Caido |
   | RCE | the same arithmetic/delay/echo/OOB proof the report shows (never escalate) |
   | access control | attacker account gets victim's marker; control request denied; ids as the report says |
   | SSRF | your own canary gets the callback / full-read marker from the target's fetcher (attributed by IP/UA) |
6. Two independent reproductions for timing-based proofs (cmdi delays, boolean pairs).
