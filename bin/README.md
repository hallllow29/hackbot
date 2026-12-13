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
| `hyp` | the shared test plan (host × surface × class → untested/testing/confirmed/rejected/blocked, with why) — dashboard: Findings › Test plan |
| `xss-eval` | xss-agent scorecard on PortSwigger Academy XSS labs (`labs/xss-eval/`): start / result / score |
| `kb` | the knowledge base (findings/kb.jsonl): add / list / get / set / stats |
| `library` | disclosed-technique cards: `library match <tech…>` |
| `reports` | report library (SQLite + full text): disclosed HackerOne reports + yours — `index`, `fetch --class xss`, `import-own`, `search`, `show` |
| `validate`, `poc`, `exploit`, `report`, `viewer` | reproduce candidates, build triager-ready PoCs, run exploits, draft reports, browse findings |
| `strix-safe` | scope-locked wrapper for the strix scanner |
