# 07 — Dry run and lint

## Dry run (the point of this agent)
1. Fresh state: new Playwright context / new curl session, no cookies from the specialist's runs.
2. Open your report.md and follow it **literally**, step by step, as if you'd never seen the app.
3. Every time you need something the step doesn't say (a header, a wait, an id, a click) → edit the step, then continue.
4. Every "You should see" must match what you actually see. If the app changed (fixed? different ids?), stop and report
   it in the hand-off — never paper over it.
5. Run `repro.sh` once if you wrote one.
6. Skip steps that are CHECKPOINT actions (others' data, persistent payloads reaching staff, writes visible to others) —
   cite the existing evidence instead and note "not re-run (checkpoint)".
7. Undo what you created (delete test objects, release holds). Note the cleanup in Testing notes.
8. Put the dry-run date/time (UTC) in Testing notes: "Last reproduced 2026-12-14 16:40 UTC."

## Lint
`bin/writeup lint findings/reports/<ids>/report.md` → fix every BLOCK. Warnings: fix, or explain in the hand-off.
It checks: required sections, numbered steps with expected results, placeholders, secrets, the local identity of this
machine, code fences, repro.sh syntax/secrets, missing images, AI-sounding phrases, em-dash and bold overload, no date.

## Final 60-second read
Read only the title and Summary: do you know the bug? Read the Steps: could you do it with no other context? Read Impact:
would a skeptical triager agree with every sentence? Any "no" → fix it.
