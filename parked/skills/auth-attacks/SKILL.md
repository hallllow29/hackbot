---
name: auth-attacks
description: Hunt authentication, session, and OAuth/SSO flaws — login, password reset, MFA, JWT, session fixation, OAuth redirect/flow abuse, SAML. Use on any auth surface. Scope-checked, through the proxy, using accounts you control.
---

# Auth-attacks skill

Auth bugs are high impact and often logic, not payloads. Map the flow, then break it.

## Hard rules
- `bin/scope-check` + `bin/caido send`. Test against accounts you control. Never
  attempt takeover of real users' accounts. No credential brute force against prod.

## Targets
- **Password reset**: token predictability/reuse/no-expiry, host-header poisoning
  of reset links, reset-token leak in response, changing email mid-flow, race.
- **Login/session**: session fixation, missing rotation after login, long-lived or
  non-invalidated sessions on logout/password-change, "remember me" token weakness.
- **MFA**: bypass via flow-skip, response tampering (`"mfa":true`), backup-code
  abuse, missing rate-limit on OTP (note, don't brute).
- **JWT**: see protocol-analysis (alg:none, alg-confusion, weak secret, kid abuse).
- **OAuth/OIDC/SSO**: `redirect_uri` validation bypass (open redirect → token
  theft), `state` missing (CSRF), code/token leakage via referer, `prompt=none`
  abuse, mixing accounts, PKCE downgrade.
- **SAML**: signature wrapping, unsigned assertions (see protocol-analysis).
- **Registration**: account pre-hijack, email verification bypass, username/email
  normalization confusion.

## Output
The exact broken step, the identities involved, and the minimal repro. These
often need the human's test account — flag that to the PoC generator so it wires
credentials cleanly. Record CVSS + OWASP in the KB.
