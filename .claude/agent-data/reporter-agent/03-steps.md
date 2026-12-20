# 03 — Steps that reproduce on the first try

## Rules
1. **One action per step.** "Log in as A" and "open Settings" are two steps.
2. **Start from zero.** A fresh browser/account. No step may rely on state that only exists on the hunter's machine.
   Object ids the reader needs are created in an earlier step ("note the `id` in the response; this is `<B_ORDER_ID>`").
3. **Exact, copy-paste values.** Full URL, method, headers that matter, body. Payloads in code blocks, never inline
   prose (markdown eats `*`, `_`, `<`, backticks).
4. **Placeholders are named and defined once**: `<B_ORDER_ID>`, `<your session cookie>`, `<marker>`. Never leave a
   placeholder the reader can't fill from an earlier step.
5. **Every step ends with "You should see: …"** — the status code, text, or value that proves the step worked. This is
   what makes a report reproducible: the reader knows immediately where they diverged.
6. **Separate setup from the attack.** "Setup (both accounts)" then "Attack". Long setup = fine; the attack part short.
7. **Two ways when possible:** browser steps for UI bugs (with screenshot), curl for the core request. The curl must
   work without Burp/Caido.
8. **Control step** for authz/leak bugs: show that the same request with a random/foreign value fails or is different,
   so the triager knows the "success" isn't a generic response.
9. **No "as before", "etc.", "similarly"** — write it out.
10. **Timing / race / cache bugs:** say how many tries and how long to wait ("repeat every 10 minutes until the response
    has `x-cache: STALE`; this took me 2 tries").
11. **Name the browser** for client-side bugs ("Chrome 13x, default settings").

## Shape of one step
```
3. As account A, request B's invoice:
   ```
   curl -s 'https://app.example.com/api/v2/invoices/<B_INVOICE_ID>' -H 'Cookie: <account A session cookie>'
   ```
   You should see: `200` and a JSON body with `"customer_email": "<account B email>"`.
```

## Checklist before moving on
- Could a triager do step N knowing only steps 1..N-1? (If you hesitate, add a step.)
- Does every placeholder have a step that produces it?
- Is the attacker/victim role obvious in every step?
