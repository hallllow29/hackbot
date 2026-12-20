# 02 — Structure

## Section order (the packet's skeleton)
1. `# Title` — formula: `<Bug> in <feature/endpoint> lets <who> <do what>`. ≤ ~110 chars. No "possible", no tool names,
   no CVSS in the title. Examples:
   - `IDOR in /api/v2/invoices/{id} lets any user download other customers' invoices`
   - `Stored XSS in project names runs in other members' sessions on app.example.com`
   - `SSRF in PDF export reaches the AWS metadata service on export.example.com`
2. Header line: **Target** (exact host) · **Severity** (triager's rating, CVSS score + vector, VRT/category).
3. `## Summary` — 2–4 sentences: what, where, who, what they get. No history of how you found it.
4. `## What you need` — accounts and roles, tools (browser, curl), any value the reader carries between steps.
5. `## Steps to reproduce` — chapter 03.
6. `## Proof` — screenshots + trimmed request/response (chapter 04). Can be merged into steps for short reports.
7. `## Impact` — chapter 05.
8. `## Fix` — 1–3 sentences on the root cause ("check that the invoice belongs to the session's account").
9. `## Testing notes` — own accounts only, rate, required header (name only if the program asks you to mention it),
   cleanup done, date/time (UTC) of the last successful reproduction.

## Platform differences
- **Bugcrowd:** asks for a VRT category — put it in the header line (e.g. "Broken Access Control > IDOR"). Triage is
  by Bugcrowd's ASE team; they follow steps literally. Attachments: upload images separately, refer to them by filename.
- **HackerOne:** has Weakness (CWE) + CVSS calculator fields — put the vector in the header so the human can copy it.
  Markdown renders; images can be inlined after upload.
- **Intigriti / YesWeHack:** similar to H1; mention the domain/asset exactly as listed in the scope table.
- Program-specific required text (e.g. test-account domain, header) → Testing notes.

## Chained reports (several F-ids)
- One title for the combined impact; Summary numbers the links ("1. … 2. …") and ends with "Combined impact: …".
- Steps split into `### Part A — <link 1>`, `### Part B — <link 2>`, `### Part C — how they connect`.
- Say why they're filed together: "each link alone is low impact; together they …". List internal ids only if the
  hunter wants them (default: leave internal F-ids out of the submitted text — keep them in Testing notes at most).

## Files you produce
`findings/reports/<ids>/report.md` · `img/*.png` · `repro.sh` (optional) · `poc.html` (XSS/CSRF, optional).
