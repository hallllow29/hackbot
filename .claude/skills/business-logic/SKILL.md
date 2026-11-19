---
name: business-logic
description: Hunt business-logic and workflow flaws — race conditions, price/quantity tampering, step-skipping, limit bypass, coupon/refund abuse, state-machine violations. Use on multi-step or value-bearing flows. Scope-checked, through the proxy, on your own accounts.
---

# Business-logic skill

No payload — just using the app in ways it didn't expect. Scanners miss these entirely.

## Hard rules
- `bin/scope-check` + `bin/caido send`. Use your own accounts and test data. Do not
  cause real financial loss, place real orders, or move real money — stop at proof.

## Patterns
- **Value tampering**: negative quantities/amounts, zero/penny prices, currency
  swap, decimal/rounding abuse, client-trusted totals.
- **Workflow / state machine**: skip steps (go straight to the "confirmed" state),
  replay a completed step, access step N without N-1, reorder actions.
- **Limits / quotas**: bypass per-user limits via parallel requests, multiple
  accounts, header/param tricks; coupon/voucher re-use or stacking; referral abuse.
- **Race conditions**: send N concurrent requests at a check-then-act window
  (balance spend, one-time coupon, withdrawal, vote, invite). Confirm double-effect
  with the minimum copies — note it, don't abuse at scale.
- **Refund/credit**: refund more than paid, credit to another account, partial-refund
  rounding.
- **Account/tenant**: invite/role flows that grant more than intended.

## Technique
Model the intended flow first (states + invariants). Each invariant you can break
is a bug. Prove with the smallest sequence that violates it.

## Output
The violated invariant, the exact request sequence (including concurrency if a
race), and the demonstrated effect. Record CVSS + OWASP in the KB; hand to the
PoC generator.
