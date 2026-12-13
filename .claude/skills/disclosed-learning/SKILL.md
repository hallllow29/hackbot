---
name: disclosed-learning
description: Learn from publicly disclosed bug bounty reports (HackerOne Hacktivity, PentesterLand, writeups) and reuse that knowledge — consult the technique library when fingerprinting a target, and add new cards when you read a writeup. Turns other people's disclosed bugs into your playbook.
---

# Disclosed-learning skill

The best hunters read disclosed reports constantly and pattern-match: "this target
looks like that writeup — try the same thing." This skill gives the bot that reflex
via a growing technique library (`bin/library`), and the full-text **report library** `bin/reports`
(disclosed HackerOne reports + the hunter's own, SQLite + full-text search: `bin/reports search <words> --class xss`,
`bin/reports show <id>`; the dashboard's Reports page reads the same DB).

## Consult (every hunt, before forming hypotheses)
1. After recon fingerprints the target (tech, endpoints, auth style), run:
   `bin/library match <tech> <keywords>` — e.g.
   `bin/library match graphql apollo jwt s3 nextjs`.
2. For each high-scoring card, check if its `signals` are present on THIS target.
   If they are, you already have a tested approach — add it to the hunt matrix as a
   prioritized lead (`bin/kb add --notes "from library <T-id>"`).
3. Prefer library-backed hypotheses first: they're proven to have worked somewhere.

## Contribute (whenever you read a disclosed report/writeup)
- From a URL: `bin/library ingest <url>` — fetches and distills it into a card
  (title, class, tech, signals, technique steps, tags) via the cheap worker.
- If a page is blocked/thin, read it yourself and `bin/library add --title ...
  --class ... --tech ... --signals "..." --technique "..." --source <url>`.
- After YOU find a novel bug, add your own card so the bot reuses the technique.

## Good sources (publicly disclosed only)
See `knowledge/library/sources.md`. HackerOne Hacktivity (disclosed), PentesterLand,
GitHub writeup collections, project blogs, nuclei templates.

## Ethics / ToS
Learn only from PUBLICLY DISCLOSED material. Fetch individual URLs politely — do not
bulk-scrape a platform against its terms. The library stores techniques and patterns,
never other researchers' private data or credentials.
