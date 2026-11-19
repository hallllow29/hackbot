---
name: injection
description: Hunt injection flaws — SQL/NoSQL, command, SSTI, XSS, XXE, LDAP, header/CRLF, template. Use when user input reaches a parser, query, template, or renderer. Scope-checked, through the proxy, safe probes first.
---

# Injection skill

Input that reaches an interpreter. Probe safely, escalate only enough to prove.

## Hard rules
- `bin/scope-check` + `bin/caido send`. Start with NON-destructive probes. Never
  run data-destroying payloads (`DROP`, `DELETE`, `rm`, etc.) against live data.

## By class
- **SQLi**: start `'` `"` `1 OR 1=1` and boolean/time pairs (`AND sleep(5)` vs
  `AND sleep(0)`), compare timing/content. Confirm with a benign differential, not
  a dump. Note DBMS. (`sqlmap` only through the proxy, `--level` low, if allowed.)
- **NoSQLi**: `{"$ne":null}`, `{"$gt":""}`, operator injection in JSON bodies.
- **Command injection**: `;id` `|id` `$(id)` backticks; blind via timing (`;sleep 5`)
  or OOB to a canary you control.
- **SSTI**: `{{7*7}}` `${7*7}` `<%= 7*7 %>` `#{7*7}` — a 49 tells you the engine.
  Escalate to RCE only enough to prove (read a constant), not to run real commands.
- **XSS**: reflected/stored/DOM. Confirm EXECUTION with the browser MCP
  (dialog/marker fires), not just reflection. Pick the context (HTML/attr/JS/URL).
- **XXE**: in XML/SVG/DOCX uploads — external entity to fetch a canary; blind via OOB.
- **CRLF / header / host / open-redirect**: injection into headers, `redirect=`,
  `Host:`; chain to cache poisoning / SSRF where applicable.

## Output
The exact injectable parameter, the proof payload, the context/engine, and a
minimal differential. Record CVSS + OWASP in the KB; hand to the PoC generator.
