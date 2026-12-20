# 07 — Mass assignment / over-posting

## Find writable-but-shouldn't fields
- Read responses list every field the object has (`GET /api/me` shows `role`, `org`, `plan`, `verified`, `credits`, `owner_id`).
  Send them back in the update (`PATCH/PUT`) with new values — only on YOUR objects.
- Create endpoints: add `owner_id`, `org_id`, `created_by`, `is_admin`, `approved`, `status`, `price` on create.
- Nested: `{"user":{"role":"admin"}}`, `{"profile":{"org":{"id":B}}}`, Rails `user[role]=admin`, `roles[]=admin`.
- Different naming: `isAdmin`/`is_admin`/`admin`/`role`/`roles`/`permissions`/`groups`/`scopes`/`accountType`/`tier`.
- GraphQL input types with extra fields (introspection of `UpdateUserInput`).
- API docs vs reality: docs say `{name,email}`, server accepts more.

## Verify the effect (not just the echo)
The response echoing `"role":"admin"` is NOT proof. Prove the effect: re-fetch `/api/me` with a fresh request, then call an
admin-only endpoint that was denied before (403 → 200). Revert the change afterwards (or note that the lab/your account
needs a reset).

## High-value fields
role/permissions (vertical), org/tenant id (tenant switch → cross-tenant), owner_id (steal objects), email + verified
(→ account takeover chains: hand to auth/human), price/amount/credits (business logic), plan/tier (paid features).
