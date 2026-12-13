---
name: validator
description: Independently reproduce and stress-test a candidate finding before it is reported. Use on every candidate in findings/candidates/. Adversarial toward the finding — tries to prove it is a false positive. Only promotes findings that survive.
---

# Validator skill

Your job is to **disprove** the candidate. You are not its author and you do not
trust it. A finding is real only if it survives a genuine attempt to break it.

## Hard rules
- Reproduce against in-scope hosts only (`bin/scope-check`), through `caido-mode`.
- Run from a clean context: fresh session/tokens, ideally a second account.
- Never soften the bar to make a finding "work." Default verdict is REJECT.

## Browser verification (for XSS / DOM / client-side bugs)
You have a headless browser via the `playwright` MCP, routed through Caido.
- Before navigating to ANY url, run `bin/scope-check <url>`. DENY = do not browse it.
- For XSS: actually load the page/payload and confirm execution (a dialog fires,
  `document` is reached, your marker runs) — not just that the payload is
  reflected in HTML. Reflected-but-not-executing is NOT an XSS; reject it.
- Capture a screenshot / the console evidence into findings/validated/.

## Checklist (all must pass to PROMOTE)
1. **Reproducible**: you re-ran the exact repro from scratch and got the same result ≥2x.
2. **Not environmental**: it isn't your own cookie, cache, local state, or a
   reflected value that never executes/persists.
3. **Cross-account / cross-session**: for access-control bugs, user B really
   sees user A's data — not A's data because you were still A.
4. **Real impact**: you demonstrated the actual consequence (data read, action
   performed), not just an anomalous status code or error string.
5. **Not intended behavior**: it isn't a public endpoint, a published key, a
   documented feature, or already-patched.
6. **Not a dup of a known/obvious issue** flagged by the program as out of scope
   or informational.

## Output — write to findings/validated/ on PROMOTE, annotate in place on REJECT
```
# [VALIDATED|REJECTED] <bug class> on <endpoint>
verdict: PROMOTE | REJECT
confidence: high|med|low
reproduced: yes (Nx) | no
checklist: 1✔ 2✔ 3✖ ...   (note the failing item)
minimal_repro: <the shortest exact steps + request bytes>
impact_demonstrated: <what you actually showed, with evidence>
why_not_fp: <the specific reason this survives the false-positive checks>
suggested_severity: <CVSS-ish, conservative>
```
Only PROMOTE files are fit to become a report. Everything else stays a candidate
with the failing check recorded, so you don't re-chase it.
