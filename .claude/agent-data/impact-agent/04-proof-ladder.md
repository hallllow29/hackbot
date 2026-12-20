# 04 — Proof ladder and program limits

Every chain has rungs. You climb to the highest rung the program allows and that the human approved; you describe the rest.

| rung | what it shows | typical gate |
|---|---|---|
| R0 reasoning | links exist (code, config, docs) | none — but worth nothing alone |
| R1 mechanism | each link works separately (own accounts) | none |
| R2 connected | the chain runs end-to-end on own accounts up to "attacker obtains X" (code, token, id, response) | none, if no limit forbids |
| R3 use | X is used (token redeemed, session used, data read via the chain) | **CHECKPOINT** + program must allow (ATO, data access) |
| R4 maximum | admin/internal/RCE-level outcome | **CHECKPOINT**, specialist rules (rce/ssrf chapters) |

## Mapping program limits (scope file `limits:` + policy text)
- `no_account_takeover: true` → stop at R2 for any ATO chain: "the attacker receives the victim's authorization code"
  on your own two accounts. Describe the redemption step; don't do it.
- `no_dos: true` → no chain whose proof needs load, races with many requests, locking accounts, filling storage.
  "Application-level DoS with non-disruptive PoC allowed" → a single request on your own object at most, and only with
  the human's OK.
- `destructive_actions: deny` → create-and-undo on your own objects; never delete/modify things you didn't create.
- `max_rps` → obey `HACKBOT_RPS`.
- `no_automated_scanning` → no tools that spray; hand-crafted requests only.
- Policy says "no social engineering" → chains that need a victim click are fine to DESCRIBE (that's UI:R), but never
  message real people.
- Policy excludes a class ("self-XSS", "open redirect without impact") → the chain must clearly add the impact the
  exclusion is about; say so in the note.
- No machine-readable limits → read the policy text in program memory; if still unclear, NEEDS-HUMAN before R2.

## Always checkpoints (regardless of program)
Using any obtained credential/token/code/session · reading files, internal pages, metadata beyond the root · anything
touching real users' data · persistent payloads others will see · cache poisoning outside a buster key · writes outside
your own objects.
