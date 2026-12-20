# 02 — Kill list (eligibility)

## HackerOne core ineligible findings (docs.hackerone.com, May 2025) — closed as N/A unless clear security impact is shown
**Unlikely interaction / circumstances:** EOL browsers/OS only · broken link hijacking · tabnabbing · content spoofing /
text injection · physical access · **self-exploitation (self-XSS, self-DoS) unless usable against another account**.
**No real-world impact shown:** clickjacking on pages with no sensitive action · CSRF on non-sensitive forms (logout) ·
permissive CORS without demonstrated impact · version/banner disclosure, descriptive errors/stack traces · CSV injection ·
**open redirect unless additional impact is demonstrated**.
**Hardening / best practice:** SSL/TLS config · SSL pinning · jailbreak detection · cookie flags (HttpOnly/Secure) · CSP
opinions · SPF/DKIM/DMARC · most rate-limiting issues.
**Hazardous testing (must never have been done):** DoS/excessive traffic · availability impact · social engineering ·
noisy attacks (spamming users/admins/forms) · physical attacks. → if the evidence shows any of these: KILL + tell the human.

## Program-level
- `scope.yaml`: host in `in_scope` and not in `out_of_scope` (exact asset, not a sibling subdomain/third-party SaaS).
- `excluded_findings` in scope/program rules (`bin/program show`) — common: blind SSRF without impact, IDOR with
  unguessable ids, reflected XSS needing unlikely interaction, issues in third-party services.
- Asset type: staging/dev assets often excluded or reduced bounty; "acquisitions < 6 months" rules.
- Testing rules: was the required header/account type used? Prohibited techniques?

## Third-party / intended behavior
- Bug lives in a vendor's SaaS (Zendesk, Intercom, S3 owned by someone else) → usually not the program's — KILL or redirect.
- Documented features (public profiles, share-by-link by design, admin features working as designed) → KILL unless a
  boundary is actually crossed.
