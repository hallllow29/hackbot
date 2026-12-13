---
description: Switch the active bug bounty program (changes the scope everything obeys)
argument-hint: "<program-slug>"
---
I want to switch to program: $ARGUMENTS
- Run `bin/program` and `bin/program show $ARGUMENTS`. Show me the in-scope count, the limits, and anything running on
  the current program.
- If no specialist is running, run `bin/program use $ARGUMENTS` (I asked for it by typing this command), then `bin/brief`.
- If agents are running, ask me first.
