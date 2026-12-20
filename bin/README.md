# bin/ — every hackbot command, by purpose

Run from the repo root (`bin/<tool> --help` on any of them). Target traffic always goes through Caido with
`$HACKBOT_BB_HEADER` and `bin/scope-check`; anything marked *offline* or *third-party* never touches the target.

## Start / operate
| command | what |
|---|---|
| `hackbot` (hackbot.rc) | start the **harness** (main session) — or `hackbot dashboard`, `hackbot fullrecon <apex>` … |
| `mission-control` | the dashboard container: `open` · `install` (boot + app menu) · `status` · `logs` · `restart` · `down` · `reset` |
| `c2`, `c2-hook` | dashboard server/API + the Claude Code hook that streams agent activity to it |
| `status`, `hackbot-panes`, `autonomous`, `worker` | terminal status view, tmux cockpit, unattended loop, cheap sub-model worker |

## Scope & safety
| `scope-check` | ALLOW/DENY a host or URL against scope.yaml (default-deny) — everything calls it |
| `caido` | send / replay requests through Caido |
| `hbnet.py` | shared safe HTTP for the python recon tools (scope + proxy + header + rate limit, no redirects) |

## Recon (recon-agent) — `full-recon` runs them all in order 1,2,3,5,16,11,12,6,7,15,13,8,9,14,10
| `full-recon` | the engine: passive → DNS → takeovers → HTTP → intel → screenshots → exposed files → URLs → JS → deep → source maps → params → nuclei → diff/profiles → report |
| `recon-check` | recon quality gate → grade A/B/C with what to fix (the recon-agent must clear blockers before hand-off) |
| `recon-auth`, `accounts` | `accounts browser <name>` loads a test account into the Playwright browser profile; phase 17: crawl as the program's test accounts through Caido → per-role `auth.md`; `accounts` lists names (never values) from gitignored `accounts.json` |
| `recon-xss-targets` | hosts ranked by XSS surface (HTML-answering params, DOM sinks/sources with file:line, postMessage w/o origin check, old libs) → `xss.targets.md` |
| `recon-keys` | which data sources/API keys are active (never prints values) |
| `recon-intel` | phase 16, third-party only: Shodan InternetDB/search, Censys, urlscan → intel.md |
| `recon-screens`, `recon-shots` | phase 11 screenshots: gowitness via Caido; Playwright fallback for out-of-scope redirects |
| `recon-wellknown` | phase 12: content-validated .git/.env/OpenAPI/actuator/… sweep |
| `recon-deep` | phase 15: hidden webpack/Vite chunks, removed endpoints (Wayback JS), SaaS/SRV/NSEC, private-IP names |
| `js-sourcemaps` | phase 13: source maps → original source, routes/env/hosts/authz mining |
| `recon-diff`, `recon-profile` | phase 14, offline: what changed since last run; one card per app |
| `recon`, `osint`, `secrets`, `monitor` | quick surface check, OSINT, secret scanning, change monitoring |
| `install-recon-tools` | installs/updates the Go/Python recon tools (gowitness, uncover, subfinder, …) |

## XSS (xss-agent)
| `xss-probe` | reflection context mapper |
| `xss-craft` | ranked payloads for the exact context + surviving chars + CSP |
| `dom-xss-scan` | DOM sink hooking in Chrome, prototype pollution / CSPT detection |
| `xss-gadgets`, `xss-corpus` | offline vector/gadget query engine and its corpus fetcher |

## Findings & reports
| `brief` | the harness's situation report: program rules, agents, recon, ranked hosts × XSS coverage, KB, memory, readiness, ranked NEXT MOVES (`--all`, `--json`) |
| `program` | list programs / `program use <slug>` switches the active scope.yaml (human decision) |
| `review` | desk check of a candidate before the human reproduces it: scope, proof, XSS bar, exclusions, duplicates → verdict |
| `ssti-probe` | rce-agent: template injection by arithmetic canary + engine fingerprint (no code runs) · `--blind`: error-echo + boolean error pairs ("Successful Errors") |
| `cmdi-probe` | rce-agent: command injection by proportional time delay (S, 2·S) + optional OOB DNS variants |
| `oob` | blind-proof callbacks via interactsh: one unique host per injection point, `hits` = the proof |
| `recon-rce-targets` | phase 14: hosts ranked by code-execution surface → `rce.targets.md` (for rce-agent) |
| `ysoserial`, `phpggc` | offline deserialization payload generators (wrappers for ~/tools; ysoserial adds the --add-opens flags Java 16+ needs) |
| `academy` | PortSwigger Academy evals, unattended: `setup` · `login` (once — you sign in) · `launch <class> <lab>` · `run <class> --n 5` (launch → agent → "Solved"? → score) |
| `marker` | random marker/canary string for probes (`hb…`) — never derive markers from the local username/hostname |
| `triage` | pipeline gate + triager-agent's helper (offline): `check F-id…\|--new` (QUICK CHECK: scope, vendor/third-party CNAME, duplicates → gate PASS/HOLD/FAIL + route impact/triager) · `list` untriaged candidates · `packet F-id` (evidence, scope/exclusions, memory, dup search, kill-list matches, CVSS, objection checklist) · `verdict F-id SUBMIT\|STRENGTHEN\|KILL --note` |
| `chain` | impact-agent's helper (offline, any program): `list` findings needing an impact pass (STRENGTHEN-for-impact, KILLed for no impact, Low/Medium SUBMIT, leads that need a piece) · `packet F-id` (gives/needs, program limits → allowed proof rungs, recipes, half-recipes with ✓ where a partner/recon has the missing piece, ranked chain partners, recon facts) · `record F-id UPGRADED\|NO-CHAIN\|NEEDS-HUMAN` (UPGRADED clears triage → triager re-checks) |
| `writeup` | reporter-agent's helper (offline): `list` SUBMITs with/without a report · `packet F-id [F-id…]` (KB + triage + evidence + program rules + voice examples + skeleton) · `lint report.md` (sections, steps with expected results, placeholders, secrets, local identity, AI-sounding phrasing, repro.sh syntax) · `done F-ids report.md`. Reports are readable/editable on the dashboard's **My reports** page (old versions kept in `.history/`) |
| `ssrf-probe` | ssrf-agent's core tool: canary (FULL-READ/BLIND via bin/oob), loopback reach with ~16 encodings, allowlist wrappings, cloud metadata roots — refuses credential paths |
| `recon-ssrf-targets` | phase 14: hosts ranked by server-side-fetch surface (params carrying URLs, webhooks, renderers, products, cloud) → `ssrf.targets.md` |
| `ssrf-eval` | ssrf-agent scorecard on PortSwigger SSRF labs (`labs/ssrf-eval/`) — same tool as xss-eval |
| `authz-replay` | access-control-agent's core tool: replay one request as every test account + anonymous, verdict per identity (LEAK/SAME/DENIED), 403-bypass variants |
| `recon-authz-targets` | phase 14: hosts ranked by authorization surface (role-only paths, object refs, admin routes, 401/403) → `authz.targets.md` |
| `access-control-eval` | access-control-agent scorecard on PortSwigger labs (`labs/access-control-eval/`) — same tool as xss-eval |
| `rce-gadgets` | rce-agent's offline arsenal: KEV + nuclei RCE templates per product (DETECT/OOB/EXECUTES), SSTI/cmdi/upload payloads, ysoserial/phpggc chains |
| `rce-corpus` | downloads the rce-gadgets corpus (GitHub only, gitignored) and indexes local nuclei templates |
| `patterns-refresh <agent> <class>` (rce-agent rce · access-control-agent access-control · ssrf-agent ssrf) | regenerates an agent's chapter 12 statistics from the report library (`bin/reports patterns`); `rce-patterns-refresh` = the RCE shortcut |
| `rce-eval` | rce-agent scorecard on PortSwigger labs (`labs/rce-eval/`) — same tool as xss-eval |
| `hyp` | the shared test plan (host × surface × class → untested/testing/confirmed/rejected/blocked, with why) — dashboard: Findings › Test plan |
| `xss-eval` | xss-agent scorecard on PortSwigger Academy XSS labs (`labs/xss-eval/`): start / result / score |
| `kb` | the knowledge base (findings/kb.jsonl): add / list / get / set / stats |
| `library` | disclosed-technique cards: `library match <tech…>` |
| `reports` | report library (SQLite + full text): disclosed HackerOne reports + yours — `index`, `fetch --class xss`, `import-own`, `search`, `show` |
| `validate`, `poc`, `exploit`, `report`, `viewer` | reproduce candidates, build triager-ready PoCs, run exploits, draft reports, browse findings |
| `strix-safe` | scope-locked wrapper for the strix scanner |
