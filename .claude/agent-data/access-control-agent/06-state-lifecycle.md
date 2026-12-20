# 06 — Lifecycle & revocation (access that should have ended)

Checks are written for the happy path; revocation paths are forgotten. All tests on YOUR two accounts.

| scenario | how to test |
|---|---|
| member removed from org | B in A's org → capture B's requests → A removes B → replay B's saved requests (session, API key, webhook, OAuth app) |
| role downgraded | B admin → capture admin actions → downgrade B → replay |
| object unshared | A shares doc with B → B captures → A unshares → B replays (also cached thumbnails/exports) |
| object deleted | A deletes → B (or A) fetches by id; soft-deleted objects still readable/restorable via other endpoints |
| account deleted/deactivated | sessions/tokens still valid? |
| password/email change | old sessions/tokens still valid (auth class — note as lead) |
| plan downgraded | paid features still callable (business logic — note) |
| invite revoked | old invite link still works |
| API key rotated/deleted | old key works |
| exports/signed URLs | download links valid after access removal (expiry?) |
Proof: before/after evidence pair — the revocation action and the request that still works afterwards, timestamps.
