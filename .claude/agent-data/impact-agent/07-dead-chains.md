# 07 — Dead chains (don't spend requests here)

- "Could be combined with XSS" when no XSS exists on the relevant origin.
- Open redirect + phishing (no token/code moves).
- Clickjacking on pages without a one-click sensitive action.
- CSRF on logout, language, theme, newsletter, non-sensitive preferences.
- CORS reflecting origin WITHOUT credentials on non-sensitive public data.
- Rate-limit "chains" that need brute force of large spaces, or that the program bans.
- Self-XSS + "victim pastes payload" (social engineering).
- Leaked keys for analytics/maps/public SDKs (Google Maps, Sentry DSN, Algolia search-only) — read-only by design.
- Takeover of a host nothing trusts (no cookies, no allowlists) — still a takeover, but the chain adds nothing.
- Chains whose only victim is the attacker.
- Chains that need the program's staff to do something unusual (unless the program focuses on staff surfaces).
- Anything whose proof needs DoS, real users, or real payments.
