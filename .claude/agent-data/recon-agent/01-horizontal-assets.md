# 01 · Horizontal recon — find more roots

Only when the scope covers the company, not a fixed host list. **Every new root is a
PROPOSAL to the human. Never add it to scope.yaml yourself.**

## Ownership pivots (strongest signal first)
1. **Acquisitions.** Crunchbase, Wikipedia M&A lists, the company's press/"about" pages, SEC
   filings. Recently acquired = least tested (TBHM). Check the program's acquisition rule:
   some programs exclude acquisitions for N months.
2. **TLS certificate org.** crt.sh org search: `https://crt.sh/?O=<Org Name>&output=json`.
   Certs issued to the same legal entity reveal unrelated-looking domains.
3. **Analytics / tag IDs.** Pull `UA-`, `G-`, `GTM-`, `fbq('init'`, Hotjar, Segment, and Intercom
   app IDs from page source. Search those IDs on BuiltWith, PublicWWW, or the
   AnalyticsRelationships tool (reconFTW `sub_analytics`). A shared ID means the same owner.
4. **Favicon hash.** Compute the mmh3 favicon hash (`httpx -favicon`), then search Shodan
   `http.favicon.hash:<h>` or the equivalent on Censys/FOFA. This finds other roots, bare IPs,
   and forgotten staging servers that serve the same favicon.
5. **Reverse WHOIS.** Registrant email, org, or phone (WhoisXML, ViewDNS). Weaker since GDPR
   redaction, but still good for older domains.
6. **Microsoft tenant domains.** All domains federated to the company's M365/Azure tenant
   (msftrecon / AADInternals-style lookups; reconFTW `domain_info`). These are often
   regional or legacy brand domains.
7. **Copyright / footer strings, privacy-policy legal entity, trademark text.** Search them
   as exact-match strings (TBHM).
8. **Same nameservers / same MX / same SPF includes.** Unusual, company-specific
   nameservers or SPF `include:` chains are strong signals. Shared commodity DNS
   (Cloudflare, Route53) means nothing.

## Network ownership
- **ASN.** `asnmap -org "<Org>"` or bgp.he.net search → CIDRs. Only CIDRs that are explicitly
  in scope (or "all company assets") get active work.
- For every in-scope CIDR: reverse DNS (`dnsx -ptr`), TLS SAN harvest on all IPs
  (`tlsx -san -cn` on ports 443,8443,…), and the HTTP Host header seen on default vhosts.
  See chapter 03.

## Output
For each candidate root, record: the evidence (which pivot or pivots), a confidence level,
and whether the program's scope wording covers it. Write it into the hand-off under
"needs human decision".
