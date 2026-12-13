# 08 — Proof ladder, stop rules, impact, reporting

## Proof ladder (climb only as far as needed; each rung needs the one before)
| rung | proof | allowed |
|---|---|---|
| 1 | arithmetic canary evaluated (`1095271`), engine/language fingerprint | always |
| 2 | time delay proportional (S, 2·S) | always (S ≤ 10 s, few repeats) |
| 3 | OOB DNS/HTTP callback with a unique token (`bin/oob`) | always (inform: third-party oob server unless self-hosted) |
| 4 | code-exec reach without OS command (read a harmless runtime value: Java version, `process.version`, `sys.version`) | always |
| 5 | ONE identity command: `id` / `whoami` / `hostname` (Windows: `whoami`) — output in the response or via DNS label | **CHECKPOINT** — human OK, per finding |
| 6 | anything more (file read, env, network, writes) | **NEVER** without explicit program permission + human OK |

Most programs accept rung 3–4 as RCE proof; many ask for `id` (rung 5) — check the program rules (`bin/program show`).

## Never
reverse/bind shells · web shells with a command parameter · persistence (cron, keys, users) · reading secrets
(/etc/shadow, env vars, keys, cloud metadata creds) · lateral movement · downloading tools onto the target ·
deleting/modifying data · fork bombs / heavy loops / large sleeps · exploiting another tenant · prototype pollution
or other global-state probes on production without a checkpoint · leaving uploaded files without telling the human.
If you accidentally see secrets: don't copy them into notes; record "secret material exposed (type)" only.

## Severity (CVSS 3.1 starting points)
- Unauthenticated RCE: `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H` = 10.0 (S:U 9.8).
- Authenticated (low-priv) RCE: PR:L → 9.9 / 8.8.
- Admin-only feature RCE: PR:H → 9.1 / 7.2 (some programs treat "admin can run code" as by-design — read rules).
- Exposed console without auth: same as unauth RCE if exec reachable by design (Jenkins script console).
- Blind with OOB only: same severity — it IS code execution; say "blind" in the title.

## Report (bin/review shape) — findings/rce/<F-id>/
request.txt (exact request), response.txt (with canary/delay/oob evidence), oob.txt (`bin/oob hits <label>` output
with timestamps and source IP), steps.md (curl-reproducible, from a clean state), screenshot.png if UI-based.
Title: `RCE via <technique> in <param/feature> on <host>`. Root cause sentence (input → sink). Impact: what an attacker
could do (in words — not done). Remediation: the specific fix (escape/allowlist/upgrade/disable feature).
