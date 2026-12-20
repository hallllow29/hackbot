# 07 — Schemes & protocols

| scheme | who supports it | use (proof only) |
|---|---|---|
| `http(s)://` | everything | canary, internal pages, metadata |
| `file://` | curl/libcurl, Java URL, Python urllib (`file:`), wkhtmltopdf, PHP | `file:///etc/hostname` harmless proof → CHECKPOINT for anything else |
| `gopher://` | curl/libcurl (PHP curl!), old Java | raw TCP bytes → Redis/SMTP/FastCGI/MySQL — WRITE-capable: describe, never send writes |
| `dict://` | curl | banner grabbing: `dict://127.0.0.1:6379/INFO` (read-only) |
| `ftp://` `tftp://` `ldap://` | curl, Java | port/oracle, LDAP lookup |
| `jar:` | Java | `jar:http://CANARY/x.zip!/a` — fetch + temp file |
| `netdoc:` | old Java | like file: |
| `php://`, `phar://`, `expect://`, `data:` | PHP wrappers (file_get_contents) | `php://filter` reads → CHECKPOINT; `phar://` = deserialization → rce-agent |
| `ws://`, `wss://` | some fetchers | internal websockets |
Fingerprint the library from the canary UA / error messages first, then try only the schemes that library supports.
CRLF in the URL (`%0d%0a`) for header injection into the outgoing request (adds `Metadata: true`? — reach header-guarded metadata).
