# 07 — Report quality (what gets "valid" in one read)

- **Title:** `<Vuln> in <feature/endpoint> allows <attacker type> to <impact>` — no "possible", no tool names.
- **Summary (2–3 sentences):** what, where, who can exploit, what they get.
- **Steps:** numbered, copy-pasteable, from a fresh account; every value the triager needs (test account roles, object ids
  created in step 1, exact payload). No hidden setup.
- **Evidence:** raw request/response pairs (secrets redacted), one screenshot/video for browser bugs, callback log for OOB.
- **Impact:** concrete and honest — data/actions, who is affected, preconditions. No "full compromise" unless proven.
- **Severity:** vector + one-line justification per non-obvious metric.
- **Remediation:** one or two sentences, root cause level.
Common killers: steps that only work with the hunter's state; missing account roles; payload mangled by markdown; impact
overstated (instant downgrade + credibility loss); multiple bugs in one report; testing on real users.
