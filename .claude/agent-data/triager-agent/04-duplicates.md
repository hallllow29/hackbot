# 04 — Duplicates

Check all, cite what you checked:
1. Program memory `knowledge/<program>.md` REPORTED section and the KB (`bin/kb list --target <host>`): same root cause
   on the same endpoint family = dup of our own report (even if a different parameter).
2. Your own past reports: `bin/reports search "<host or feature>" --own`.
3. Disclosed reports for the program: `bin/reports search "<program or host>"` — same bug publicly disclosed = known/fixed
   or dup; similar root cause fixed before = possible regression (that's valuable — say so).
4. Scanner-level findings (nuclei template hits, known CVE on an exposed product, default pages): many hunters find them
   within hours → likely dup unless fresh (CVE < ~7 days) — note the risk, don't kill.
5. Same root cause, many endpoints: programs pay ONE report — recommend consolidation.
Verdict impact: confirmed dup → KILL; likely dup → SUBMIT with a dup-risk note or STRENGTHEN to find a distinct impact.
