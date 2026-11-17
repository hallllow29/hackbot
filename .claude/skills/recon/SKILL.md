---
name: recon
description: Enumerate attack surface for an in-scope target — subdomains, live hosts, tech, endpoints. Use at the start of hunting a new target, or when you need to map what exists before probing. Always scope-checks hosts before touching them.
---

# Recon skill

Goal: turn a program's scope into a concrete, prioritized list of live endpoints — **without ever touching anything out of scope.**

## Hard rules
- Before hitting ANY host, run `bin/scope-check <host>`. If it says `DENY`, drop it. No exceptions.
- Honor `limits.max_rps` from `scope.yaml`. Passive sources first; active probing second.
- Never brute-force credentials or run destructive scans here. This skill only maps.

## Procedure
1. Read `scope.yaml` for `in_scope` apex domains.
2. Passive subdomain enumeration:
   ```
   subfinder -d <apex> -silent | sort -u > /tmp/subs.txt
   ```
3. Filter to scope — pipe every host through the gate:
   ```
   bin/scope-check - < /tmp/subs.txt | awk '/^ALLOW/{print $2}' > /tmp/in_scope_subs.txt
   ```
4. Find live hosts and capture tech/status/title:
   ```
   httpx -l /tmp/in_scope_subs.txt -silent -status-code -title -tech-detect -json > findings/recon/<apex>.jsonl
   ```
5. Prioritize: APIs, auth flows, admin panels, file upload, anything with parameters or odd tech. Write a short ranked list to `findings/recon/<apex>.ranked.md` with WHY each is interesting.

## Output
A ranked target list. For each: URL, status, tech, and a one-line hypothesis of what bug class to try (feed this to the `hacking` skill).
