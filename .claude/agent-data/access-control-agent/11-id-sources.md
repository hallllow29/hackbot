# 11 — Where other users' ids leak (turn "unguessable" into reportable)

Prove the leak with YOUR other account's id (B's id appearing somewhere A can see).
- **Other API responses**: `created_by`, `owner`, `assignee`, `author`, `updated_by`, `members[]`, comments, activity feeds,
  audit logs, notifications, mentions, search/autocomplete, "people you may know", org member lists, invoices/receipts.
- **Public/semi-public surfaces**: public profiles, shared links, embeds, RSS/ICS feeds, sitemaps, `robots.txt`-listed paths,
  public repos/issues, support portals, status pages, marketplace listings, reviews.
- **Emails & invites**: invitation/notification emails contain object ids/tokens (to YOUR inbox).
- **Client side**: JS bundles, `__NEXT_DATA__`/hydration JSON, localStorage, URLs in page HTML, websocket messages.
- **Archives**: Wayback/urlscan URLs with ids (recon `urls.txt`), Google-indexed share links (recon dorks).
- **Error messages & redirects**: "invoice 1003 belongs to org 2", redirect `Location` containing another id.
- **Predictability**: sequential, ObjectId neighbours, UUIDv1 time-based, snowflake, hashids with default salt, md5(email).
- **Exports/imports**: CSV exports including ids of other objects, import error reports.
Write the chain in the report: "victim's uuid is exposed via <endpoint> to any member/user, then <IDOR endpoint>".
