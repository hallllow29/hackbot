# rce-agent library — index (read at the start of every run)

| # | chapter | open it when |
|---|---|---|
| 01 | surface-triage | intake: where code execution hides on THIS target, in what order to test |
| 02 | command-injection | params/features that reach a shell (ping, convert, archive, git, ffmpeg, PDF) |
| 03 | ssti | input rendered by a template engine; `ssti-probe` hit or ERROR-SIG |
| 04 | deserialization | serialized blobs in cookies/params/bodies/ViewState; Java/.NET/PHP/Python/Ruby/Node |
| 05 | file-upload | uploads, imports, avatars, document/image processing, archive extraction |
| 06 | expression-code-injection | SpEL/OGNL/EL/MVEL, eval-like sinks, server-side prototype pollution, Log4Shell-style lookups |
| 07 | known-cves-consoles | a product+version with RCE history, exposed admin/debug consoles |
| 08 | proof-impact-reporting | BEFORE any escalation: the proof ladder, stop rules, CVSS, report wording |
| 09 | commands | every tool + one-liner |

## The order that pays
1. Exposed consoles / debug surfaces (07) — often unauthenticated, near-zero effort, critical.
2. Known product + version with RCE CVEs (07) — detection templates, then advisory-specific safe checks.
3. Template injection (03) — fast to detect with math, frequent in emails/PDFs/previews/error pages.
4. Command injection in "network tools" and converters (02, 05).
5. Uploads → processing (05): ImageMagick/ExifTool/Ghostscript/LibreOffice, archive extraction.
6. Deserialization (04) — when you SEE a serialized format; URLDNS-style DNS proof first.
7. Expression injection & prototype pollution (06) — Java (Spring/Struts) and Node backends.

## Rules that never bend (detail in 08)
Proof by arithmetic, time delay or a DNS callback first. Running `id`/`whoami`/`hostname` = checkpoint (human OK).
Never: reverse shells, web shells with command parameters, file writes beyond one inert proof file, reading secrets
(/etc/shadow, env, keys), pivoting, persistence, DoS-capable payloads, touching other tenants.
