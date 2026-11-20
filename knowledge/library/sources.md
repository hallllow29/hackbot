# Disclosed-report sources (publicly disclosed only)

Feed these to `bin/library ingest <url>` or read + `bin/library add`.

## Primary
- HackerOne Hacktivity (disclosed): https://hackerone.com/hacktivity (filter: disclosed)
  - Individual disclosed reports: https://hackerone.com/reports/<id>
- PentesterLand writeups: https://pentester.land/writeups/
- Bugcrowd disclosures / VRT: https://www.bugcrowd.com/
- Google/Meta/etc. bug hunter blogs and advisories

## Aggregators (GitHub)
- devanshbatham/Awesome-Bugbounty-Writeups
- ngalongc/bug-bounty-reference
- Various "awesome-bugbounty" lists

## Pattern corpora (not reports, but encode known bugs)
- nuclei-templates (ProjectDiscovery) — each template is a known-pattern card source
- PayloadsAllTheThings

## Rules
- PUBLICLY DISCLOSED material only.
- Fetch individual URLs politely; never bulk-scrape a platform against its ToS.
- Store techniques/patterns, never researchers' private data or credentials.

## Workflow
```
bin/library ingest https://hackerone.com/reports/123456   # distill one disclosed report
bin/library match graphql jwt s3 nextjs                    # what applies to this target
bin/library list --class access-control                    # browse by class
```
