# 05 — Severity (re-score honestly)

## CVSS 3.1 honesty rules
- AV:N only if reachable over the internet; PR = what the ATTACKER needs (an account = L, admin = H); UI:R if the victim must
  click/visit; S:C only when impact crosses a security authority (other origin/tenant, cloud account, host from web app).
- C/I/A = what you PROVED, not what might follow. "Could lead to RCE" without proof is not I:H.
- Unguessable ids with no leak → AC:H. Victim needs a rare state → AC:H.

## Bugcrowd VRT priorities (v1.19) — sanity anchor
| finding | P |
|---|---|
| RCE, command injection | P1 |
| IDOR view/modify sensitive, iterable ids | P1 (modify P2, view P3) · GUID/UUID ids: P4 · non-sensitive: P5 |
| exposed admin portal (unauth) | P1 |
| secrets disclosed for public asset | P1 |
| stored XSS non-privileged → anyone | P2 · privileged user → privilege elevation P3 · no elevation P4 · self P5 |
| reflected XSS non-self | P3 · self P5 · cookie-based P5 · UXSS P4 |
| CSRF application-wide | P2 · logout P5 |
| OAuth misconfiguration → ATO | P2 |
| SSRF internal secrets P2 · internal data P3 · internal port/service scan P3–P4 · external low impact / DNS only P5 |
| SSTI basic (no RCE shown) | P4 |
| open redirect GET | P4 · header/POST P5 |
| clickjacking sensitive action P4 · non-sensitive P5 | missing security headers P5 · version disclosure P5 · GraphQL introspection P5 |
| no rate limit on login/registration/email/SMS forms | P4 |
Rough map: P1 ≈ Critical, P2 ≈ High, P3 ≈ Medium, P4 ≈ Low, P5 ≈ informational.

## Program tables win
If the program publishes its own severity table/examples (`bin/program show`, program page notes in memory), use them over CVSS.
State both: "CVSS 3.1: 6.5 (Medium); program table: High (PII of any customer)".
