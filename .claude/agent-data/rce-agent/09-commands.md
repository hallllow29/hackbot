# 09 — Commands

```bash
# intake
cat findings/recon/<apex>/rce.targets.md            # recon's ranked hand-off
bin/hyp tried <host> --class rce                    # what was tried (also: --class ssti / cmdi / deserialization / upload)
bin/reports search "<product or technique>" --class rce   # disclosed reports on this tech
bin/kb list --target <host>

# callbacks (blind proof)
bin/oob start          # once per session (interactsh)
bin/oob url ssti-name-search        # unique host for ONE injection point
bin/oob hits ssti-name-search       # proof (timestamp, protocol, source IP)

# detection probes (through Caido, scope-checked, BB header, paced)
bin/ssti-probe 'https://h/page?name=x' [--account userA] [--params name]
bin/ssti-probe -f findings/recon/<apex>/buckets/ssti.txt --max 30
bin/ssti-probe --post https://h/preview --data 'subject=x&body=y'
bin/cmdi-probe 'https://h/tools/ping?host=127.0.0.1' --sleep 5 [--oob]
bin/cmdi-probe --post https://h/api/diag --data 'target=example.com' --params target --oob

# manual requests (one-offs) — see caido-mode skill; always through $CAIDO_PROXY with $HACKBOT_BB_HEADER
curl -sk -x "http://$CAIDO_PROXY" -H "$HACKBOT_BB_HEADER" 'https://h/path?x=%7B%7B1847*593%7D%7D' | grep -o 1095271

# targeted CVE detection (one host, one template id/tag)
nuclei -u https://h -id CVE-XXXX-YYYY -rl 2 -c 1 -proxy "http://$CAIDO_PROXY" -H "$HACKBOT_BB_HEADER"

# test plan & record
bin/hyp add <host> rce "<surface>" "<idea>" --agent rce-agent
bin/hyp set <H-id> rejected --note "<why: filtered X / not evaluated / sandboxed>"
bin/hyp set <H-id> confirmed --finding F-xxx
bin/kb add ...            # candidate (see agent file, step Record)
bin/review F-xxx          # desk check before hand-off
```
