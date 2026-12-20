# 05 — Impact and severity

## Impact paragraph
- Start from the triager's note (the packet's "impact a triager accepts") — it already survived objections.
- Concrete: **what** data/action, **whose** (any user / same-org users / admins), **preconditions** (needs an account?
  needs the victim's id? user interaction?).
- Use bullets per CIA dimension only for chains or mixed impact; otherwise 2–4 sentences.
- Close with the honest limit if one exists: "The attacker needs B's invoice id; ids are sequential, so they can be
  enumerated (I only tested my own two accounts)."
- Never claim what you didn't prove: SSTI arithmetic ≠ RCE; a DNS callback ≠ internal access; self-XSS ≠ XSS.

## Severity
- Use the triager's severity and CVSS vector (`triage_severity`, `triage_cvss`). Don't raise it. If you think it's wrong,
  say so in the hand-off — the human decides.
- Give one line per non-obvious metric when it helps: "AC:H — the attacker can't choose the victim; one leak per 10 min."
- Bugcrowd: name the VRT entry. HackerOne: paste the vector.
- Program severity table (from program memory/scope) wins over generic CVSS — quote the row if it applies.
