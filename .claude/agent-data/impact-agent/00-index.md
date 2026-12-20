# impact-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | process | every run: inputs, the three results, where you sit between triager and reporter |
| 02 | thinking | building chains: attacker model, gives/needs, "what's the missing piece and where could it come from" |
| 03 | chain-library | the known chains, indexed by the bug you START from (redirect, XSS, self-XSS, CSRF, CORS, IDOR, leaks, SSRF, upload, cache, takeover, OAuth, secrets…) |
| 04 | proof-ladder | how far you may go: rungs per chain, mapped to program limits (no-ATO, no-DoS, no-destructive) and checkpoints |
| 05 | stack-surfaces | where missing pieces hide in common stacks: OAuth/OIDC/SAML, SPAs & Next.js/React, GraphQL, CDNs & caches, cloud (AWS/Azure/GCP), uploads & processors, mobile APIs, multi-tenant SaaS, Microsoft Entra/App Proxy |
| 06 | writing-the-chain | the note/evidence the triager and reporter need: links, preconditions, honest severity |
| 07 | dead-chains | chains triagers reject, and why — don't spend requests on them |
| 08 | commands | every tool + one-liner |

## The pipeline (per finding)
packet → think (02, 03, 05) → chains.md (ranked) → disclosed precedent → prove up to the allowed rung (04) →
record UPGRADED / NO-CHAIN / NEEDS-HUMAN → notes for triager/reporter (06) → hand-off.

## Stance
Assume a chain exists until you've looked properly; assume it's unproven until a request shows it. Both halves matter:
the first finds money, the second keeps the hunter's reputation.
