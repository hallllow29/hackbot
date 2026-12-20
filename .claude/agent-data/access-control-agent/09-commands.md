# 09 — Commands

```bash
# intake
cat findings/recon/<apex>/authz.targets.md        # ranked hosts: role-only paths, object refs, id params, 401/403, admin routes
cat findings/recon/<apex>/auth.md                 # what each test account saw logged in
bin/accounts list                                 # your test accounts (names, roles, hosts) — values never printed
bin/hyp tried <host> --class idor                 # also --class access-control
bin/reports search "<feature or stack>" --class idor        # and --class access-control

# browser as an account (captures requests in Caido)
bin/accounts browser alice   → then browser_close → browser_navigate (opens logged in as alice)

# the core test
bin/authz-replay --url 'https://h/api/invoices/1001' --owner alice                 # every other account + anon
bin/authz-replay --raw findings/authz/h/req-invoice.txt --owner alice --variants   # + 403-bypass variants for denied ones
bin/authz-replay --raw req.txt --owner bob --swap <bob-id>=<alice-id>              # bob's request, alice's id
bin/authz-replay --url 'https://h/admin/users/export.csv' --as alice --marker bob@…  # function-level
bin/authz-replay --url 'https://h/api/me' --method PATCH --data '{"role":"admin"}' --owner alice --as alice --allow-write

# record
bin/hyp add <host> --class idor --surface "GET /api/invoices/{id}" --idea "cross-org read" --agent access-control-agent
bin/kb add --target <host> --url "<exact>" --title "…" --class "IDOR (…)" --cvss "CVSS:3.1/…" --status candidate --evidence "…"
bin/review F-xxx
```
