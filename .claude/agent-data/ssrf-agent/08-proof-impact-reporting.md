# 08 — Proof, impact, reporting

## Proof ladder (stop at the highest rung you reach without crossing the line)
1. DNS callback only → lead (not reportable alone on most programs).
2. HTTP callback from the target's infrastructure (IP/ASN, UA) → blind SSRF (Low–Medium; many programs: "needs impact").
3. FULL-READ of your canary → response-reflecting SSRF (Medium+).
4. Internal reach: one internal page title / banner, or a proven open/closed port oracle on 2 named ports → High.
5. Cloud metadata ROOT or IAM role name → High/Critical (credentials one request away — not requested).
6. Anything beyond → CHECKPOINT, human decides.

## Never
Request credential/token/user-data paths · use anything seen · internal sweeps · writes to internal services (gopher/Redis/
Docker/k8s) · hammer webhooks (one test event per payload) · third-party destinations other than your canary.

## Severity (CVSS 3.1 starting points)
- Blind, callback only: `AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N` ≈ 4.3 (PR:N → 5.3).
- Full-read external only: C:L → 5.0–5.8.
- Internal reach / internal data visible: S:C/C:H → 7.7–8.6 (unauth 8.6).
- Metadata with credentials reachable: S:C/C:H/I:H → 9.1–9.9 (state that creds were NOT read).
Say which: authenticated? which account role? IMDSv1 or headers controllable?

## "Blind SSRF is informational" — answer it
Show an oracle (open vs closed internal port, internal hostname resolves vs not), a redirect-following fetch reaching an
internal page, or metadata reach. Without that, report honestly as blind SSRF and say what you could not prove.

## Report — findings/ssrf/<F-id>/
`request.txt` (the sink, payload visible), `response.txt` (canary marker / internal title / metadata root), `callbacks.txt`
(`bin/oob hits <label>` output: time, protocol, source IP, UA), `steps.md`. Title: `SSRF in <feature> (<param>) allows
<reading internal services | cloud metadata | blind requests> from <host>`. Root cause: "the server fetches user-supplied
URLs and the <blocklist/allowlist> check can be bypassed with <technique>". Fix: resolve-then-check with an allowlist,
disable redirects or re-check each hop, block link-local/private/loopback incl. IPv6 and encodings, IMDSv2 + hop limit 1.
