---
name: js-analysis
description: Pull and analyze a target's client-side JavaScript for endpoints, secrets, hidden parameters, and logic worth attacking. Use when a web app has rich front-end JS and you want to mine it for attack surface. Scope-checked.
---

# JS-analysis skill

Front-end JS is a map of the backend. Mine it for endpoints and client-trusted
logic the `hacking` skill can then probe.

## Hard rules
- Only fetch JS from hosts that pass `bin/scope-check`.
- Fetching/reading JS is fine; acting on what you find still goes through the
  normal scoped request path.

## Procedure
1. Collect script URLs from an in-scope page (via `caido` history or the page source).
2. Fetch each (scope-checked) into `findings/js/<host>/`.
3. Grep for signal:
   ```
   grep -ahoE '(https?:)?//[a-zA-Z0-9./_-]+|/(api|v[0-9]|graphql|internal)[a-zA-Z0-9./_-]*' *.js | sort -u
   grep -ahnE '(api[_-]?key|secret|token|authorization|aws_|firebase|bearer)' *.js
   ```
4. Beautify minified files (`node`/prettier) before reading dense logic.
5. Extract: undocumented endpoints, hidden params/feature flags, client-side
   access checks (often bypassable), hardcoded keys, GraphQL schemas.
6. Hand the ranked endpoint list to `recon`/`hacking` with a hypothesis each.

## Watch for
- Keys that are actually sensitive (server-side) vs. public by design — don't
  cry wolf on a publishable Firebase/Maps key.
- Access control enforced only in JS → probe the raw endpoint server-side.
