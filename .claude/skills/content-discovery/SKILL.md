---
name: content-discovery
description: Find hidden paths, parameters, virtual hosts, backups, and debug surfaces through disciplined fuzzing. Use after mapping a live host to uncover endpoints that recon missed. Scope-checked, rate-limited, through the proxy.
---

# Content-discovery skill

Recon finds what's linked; this finds what's hidden. Stay surgical — fuzz with
curated lists at the scope's rate limit, not blind megalists.

## Hard rules
- `bin/scope-check` the host first; all traffic via `bin/caido send`; honor max_rps.
- No DoS. Content discovery is still rate-limited. Prefer small, smart wordlists.

## What to look for
- **Paths**: `/admin` `/internal` `/debug` `/actuator` `/.git/` `/.env` `/backup`
  `/api/v{1,2,3}` `/graphql` `/swagger` `/metrics` `/.well-known/`.
- **Backups/leaks**: `app.js.map`, `.bak` `.old` `~` `.swp`, `/.DS_Store`,
  config files, exposed `.git` (dump with care).
- **Parameters**: hidden query/body params that change behavior — mine from JS
  first, then test (`debug=1`, `admin=true`, `id`, `redirect`, `url`, `callback`).
- **Virtual hosts**: Host-header fuzzing for internal vhosts on the same IP.

## Technique
- Seed wordlists from the app itself (words in JS, sitemap, robots, API fields),
  not just generic lists — app-derived words hit far more.
- Diff responses by status + length + content; chase anomalies, ignore the
  uniform 404 wall. A 403 is interesting (it exists but you're blocked).
- Found something live? `bin/scope-check` it, add a KB lead, hand to the right
  exploit skill.

## Tools
`ffuf`/`feroxbuster` if present (set `-x http://127.0.0.1:8080` to route via Caido
and `-rate`), else loop `bin/caido send` over a curated list. Parameter mining:
`arjun`/`x8` if available, else JS-derived candidates.
