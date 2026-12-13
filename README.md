# hackbot

A multi-agent, LLM-driven bug bounty framework built on Claude Code and the Caido proxy.

Agents handle recon, exploitation and validation in parallel and share a single
knowledge base. Every request is forced through a default-deny scope gate and
logged in Caido. Nothing is called a vulnerability until an adversarial
validator has failed to disprove it. The human stays in the loop and submits
every report.

```mermaid
flowchart LR
    H[you] <--> HN[harness]
    HN -- per apex --> R[recon-agent]
    HN -- XSS surface / leads --> X[xss-agent]
    S[scope.yaml] --> G{scope-check}
    R --> G
    X --> G
    G -- ALLOW --> C[Caido proxy] --> T[targets]
    R -- leads, priorities --> KB[(knowledge base)]
    X -- candidates --> KB
    KB --> HN
    HN -- other bug classes: KB leads --> H
    R & X -. live .-> D[dashboard :5000]
```

## Why

LLM agents are good at the tedious parts of bug hunting: enumerating surface,
reading JavaScript, replaying requests with small changes. They are also good
at being confidently wrong and at wandering off scope. hackbot is built around
those two failure modes:

- **Scope is enforced in code, not in the prompt.** Every script that touches a
  host calls `bin/scope-check`, which denies anything not explicitly listed.
- **False positives are filtered by a second agent whose job is to reject them.**
  The validator starts from REJECT, reproduces from a clean session and has to
  confirm real impact before a finding is promoted.

## Features

| | |
|---|---|
| **Scope gate** | `bin/scope-check`: default-deny, glob matching, `out_of_scope` always wins. Called by every wrapper, agent and prompt. |
| **Proxied traffic** | `bin/caido send` scope-checks, rate-limits and routes every request through Caido, so the whole hunt is in history and replayable. |
| **Agent graph** | A `harness` orchestrator (the main session) routes every task to exactly one specialist: `recon-agent` per target, `xss-agent` per XSS surface — in parallel. More specialists are parked in `parked/`. |
| **Knowledge base** | `bin/kb`: JSONL store of findings with OWASP class, CVSS v3.1 vector and auto-computed base score. |
| **Adversarial validation** | `bin/validate`: reproduces each candidate twice from a fresh context; only survivors become `validated`. |
| **Model tiering** | `bin/worker`: mechanical work (ranking, report drafting) goes to a cheap model via opencode; reasoning stays on Claude. |
| **Human-in-the-loop** | The autonomous runner stops at every stage for a go/no-go. `--yolo` exists, but is not meant for real targets. |
| **Guarded PoCs** | `bin/exploit` only runs scripts under `exploits/`, scope-checks every URL in them and forces traffic through Caido. |
| **Triager-ready PoCs** | `bin/poc` builds a self-contained package per finding (browser HTML + stdlib-only Python + README) that reproduces on any OS with no tools; credentials go in a git-ignored config, never in the report. |
| **Deep OSINT** | `bin/osint` pulls certificate-transparency subdomains (crt.sh) and historical URLs (Wayback), scope-filtered — surfaces forgotten/dev hosts and archived parameters. |
| **Secrets hunting** | `bin/secrets` runs trufflehog plus a high-signal regex sweep over collected JS/responses/recon; verified hits auto-seed the KB. |
| **Asset monitoring** | `bin/monitor` re-discovers assets over time and alerts on new subdomains — fresh attack surface, fewer duplicates, first to report. |
| **Persistence** | `prompts/persistence.md` keeps the hunt working the (endpoint × bug-class) matrix until you stop it — no "that's enough for today". |
| **Program memory** | `knowledge/<program>.md` records stack, what worked, dead ends and the reported list, so the bot improves per program and dedups before resubmitting. |
| **Disclosed-report learning** | `bin/library` distills publicly disclosed reports/writeups into technique cards and matches them to a target's fingerprints — so when a target looks like a known writeup, the bot already knows what to try. |
| **Strix wrapper** | `bin/strix-safe` puts the scope gate, a USD budget and a turn cap in front of Strix. |
| **Dashboard** | `bin/viewer` serves a live view of the knowledge base on `127.0.0.1`. |
| **Mission control** | Docker web app on `127.0.0.1:5000` (`bin/mission-control up`): every agent live (what it runs, on which target), every finding (lead → reported), every program's subdomains, screenshots, stack and must-see hosts. |

## Safety model

> Only point this at targets you are **authorised** to test: a bug bounty
> program's published scope, or systems you own.

- `scope.yaml` is the single source of truth. Copy it from the program's policy
  page exactly. An empty `in_scope` blocks everything.
- Agents run under `.claude/settings.json`: a tight allow-list of tools; `rm`,
  `sudo`, `dd`, writes to `scope.yaml` and writes outside `findings/` and `logs/`
  are denied.
- Target traffic goes through `bin/caido send` (rate-limited by `HACKBOT_RPS`),
  never directly.
- No DoS, no destructive writes, no account takeover against real users, no
  credential brute force. These rules are repeated in every prompt.
- Reports are drafts. The tool never claims a report was submitted.

## Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code) (`claude` on `PATH`)
- [Caido](https://caido.io) running on `127.0.0.1:8080`
- ProjectDiscovery `subfinder`, `httpx`, `nuclei` and `dnsx`
- `python3`, `curl`, `jq`, `tmux`, `node`/`npx` (Playwright MCP for browser-based validation)
- `trufflehog` for the secrets scanner (regex sweep works without it)
- Optional: [opencode](https://opencode.ai) for the cheap worker tier, [Strix](https://github.com/usestrix/strix)

## Setup

```bash
git clone https://github.com/hallllow29/hackbot.git && cd hackbot

cp env.example.sh env.sh            # Caido endpoint, rate limit, worker model
cp scope.example.yaml scope.yaml    # fill in from the program's policy page
mkdir -p targets logs findings/{candidates,validated,reports,recon}
echo "app.example.com" > targets/predefined.txt

source env.sh                       # puts bin/ on PATH
scope-check app.example.com         # ALLOW / DENY
caido up                            # proxy and API reachable?
```

To get the `hackbot` command in every shell, add this to `~/.bashrc`:

```bash
source /path/to/hackbot/hackbot.rc
```

## Usage

```
hackbot               orchestrator session: reads scope, KB, program memory and queue, proposes a plan, waits for you
hackbot panes         tmux cockpit with four Claude panes: recon, hacking + Caido, JS analysis, notes
hackbot recon <apex>  quick look: subfinder + httpx + nuclei, ranked
hackbot fullrecon <apex> [--deep] [--ports] [--phases 1,2] [--force]
                      complete 10-phase recon engine -> findings/recon/<apex>/summary.md (resumable)
hackbot tools         install/update the recon toolchain (go tools into ~/go/bin)
hackbot osint <apex>  deep passive recon: crt.sh subdomains + Wayback URLs, scope-filtered
hackbot secrets       trufflehog + regex sweep for leaked keys/tokens in collected data
hackbot monitor <apex> diff assets vs the last snapshot and surface NEW ones (add --recon to auto-recon them)
hackbot library <args> learn from disclosed reports: ingest <url>, match <tech>, list, stats
hackbot hunt <target> FULL auto on one target: osint+recon+secrets -> library match -> every bug class -> validate -> PoC -> report (gated)
hackbot auto [host]   gated hunt over targets/predefined.txt, or one host
hackbot validate      run the validator over new candidates
hackbot poc <F-ID>    build a triager-ready PoC package for a finding
hackbot report        draft reports for validated findings
hackbot kb <args>     query or update the knowledge base
hackbot exploit <poc> run a PoC from exploits/ through the gate and the proxy
hackbot viewer        live dashboard on 127.0.0.1:8899
hackbot status        one-screen summary (status watch to refresh)
hackbot strix <args>  Strix with the scope gate, budget and turn cap
hackbot scope         print the current scope
```

### A typical run

```bash
hackbot osint example.com                       # crt.sh + Wayback -> forgotten hosts & archived params
hackbot recon example.com                       # live surface, ranked -> findings/recon/
hackbot secrets                                 # leaked keys in collected JS/responses -> KB
hackbot auto app.example.com                    # hunt, stopping for approval at each stage
hackbot validate                                # try to disprove each candidate
kb list --status validated                      # what survived
hackbot poc F-0003                              # triager-ready PoC package
hackbot report                                  # drafts in findings/reports/, you review and submit
hackbot monitor example.com --loop 3600         # keep watching for new assets (run in a side pane)
```

### Knowledge base

```bash
kb add --target app.example.com --url https://app.example.com/api/orders/42 \
       --title "IDOR on order details" --class IDOR --owasp "API1:2023" \
       --cvss "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N"
kb set F-0003 status=validated
kb stats
```

## Agents and skills

Every agent does exactly one thing. The active team is three agents: `hackbot` (= `claude --agent harness`) starts the **harness** as your main
session: it plans per program, talks to you, and routes work by bug class — it never sends traffic to a target
itself. Each specialist preloads only its own skills (`skills:` in its frontmatter).

| Agent | Model | Role |
|---|---|---|
| `harness` | Opus | **Orchestrator (main session).** Starts every session with `bin/brief` (state + ranked next moves), proposes ≤3 moves, briefs specialists in a fixed format (target, context, dead ends, accounts, RPS budget), parses their HANDOFF block, desk-checks candidates with `bin/review`, hands you reproduction cards, keeps `knowledge/<program>.md` (incl. *Next session*). Max 2 specialists in parallel, rate budget split between them. Never sends target traffic. |
| `recon-agent` | Sonnet | **The only recon agent.** Holds the full reconnaissance & enumeration methodology inline (not as a shared skill, so no other agent loads it) and drives `bin/full-recon`: horizontal roots, passive + brute + permutation DNS, takeovers, ports (opt-in), HTTP fingerprinting, URLs, JS, params, nuclei. Hands ranked leads to the KB. |
| `xss-agent` | Opus | **XSS specialist.** Private 14-chapter library (contexts, DOM/postMessage/CSPT/clobbering/prototype pollution, CSP bypass, sanitizers & mXSS + DOMPurify bypass history, WAF evasion, obscure vectors, XS-Leaks, script gadgets per framework, scriptless CSS/dangling-markup exfil, 2023–2026 research, impact/ATO). Uses `bin/xss-probe` (reflection context mapper) → `bin/xss-craft` (ranked payloads for the exact context + surviving chars + CSP), `bin/dom-xss-scan` (DOM Invader-style sink hooking in Chrome + library/CSP fingerprint, prototype-pollution source and CSPT detection) and `bin/xss-gadgets` (offline query engine over ~2,200 vectors: events, payloads by blocked chars, CSP analyser + allowlisted-host gadgets, AngularJS/Vue by version, prototype-pollution gadgets, script gadgets, XS-Leaks; corpus fetched by `bin/xss-corpus`, gitignored). Proves in the browser, writes candidates. |

Parked for later (not loaded): access-control, auth, injection, ssrf, logic, chain and validator agents — see
`parked/README.md`. Until they return, the harness records those leads in the KB for you, and you reproduce candidates.

**Talking to the harness** — plain language works, plus slash commands (`.claude/commands/`):
`/brief [program]` situation + plan · `/next [what]` do the next best move · `/recon <apex>` · `/xss <host|apex|F-ids>` ·
`/review [F-id]` reproduction cards · `/program <slug>` switch program · `/wrap` save memory and end.
From the shell: `hackbot brief`, `hackbot program [use <slug>]`, `hackbot review [F-id]`, `hackbot reports …`.

**Recon skills**

| Skill | Purpose |
|---|---|
| `recon` | Quick surface check only (subfinder + httpx + nuclei). Full recon is delegated to `recon-agent`. |
| `deep-recon` | crt.sh, Wayback, leaked secrets, forgotten dev/staging hosts, archived params. |
| `api-recon` | REST/OpenAPI/Swagger, GraphQL introspection + field mining, gRPC, Postman. |
| `content-discovery` | Hidden paths, parameters, vhosts, backups and debug surfaces. |
| `js-analysis` | Mines client-side JavaScript for endpoints, parameters and secrets. |

**Support skills** (exploit-class skills are parked in `parked/skills/`)

| Skill | Purpose |
|---|---|
| `caido-mode` | Send and replay through the proxy: baseline first, then tamper. |
| `program-memory` | Read and maintain `knowledge/<program>.md`; dedup before resubmitting. |
| `disclosed-learning` | Distil disclosed reports into technique cards; match them to the target's stack. |
| `hacking` | Bug-class methodology the harness uses to classify leads. |

Persistence is governed by `prompts/persistence.md`: the hunt never stops on its
own — it works the (endpoint × bug-class) matrix until you say stop.

## Mission control (dashboard, 127.0.0.1:5000)

```bash
hackbot dashboard             # start it if needed + open the browser   (= bin/mission-control open)
bin/mission-control install   # ONE TIME: starts on login/boot + "Hackbot Dashboard" in the app menu
bin/mission-control status|logs|restart|down|url|uninstall
bin/mission-control local     # same app without a container
```
Works with Docker or rootless Podman (`docker` CLI → Podman socket). Localhost only, read-only container,
`restart: always` + init, so it stops cleanly and comes back after a reboot.

- **Overview** (home): stat strip (agents working, live hosts, must-see, candidates, leads), who is working now and
  what they're doing in plain English, **Needs your attention** (candidates to reproduce, agents waiting on you or
  stalled, leads with no specialist, must-see hosts, programs without recon, recent failures), an actions-per-15-min
  chart per agent, and the key moments (prompts, agent starts/finishes, findings, priorities, failures).
- **Activity**: one entry per agent run; each run reads as a story ("Ran the full recon pipeline on x", "Marked y as
  must-see", "Failed: …"), file reads grouped, child runs linked from the harness, Result box at the end. Click any
  line for the exact (secret-redacted) input/output; "Raw log" shows every event.
- **Programs**: the program list comes from `scopes/*.scope.yaml` (one file per program). Every agent action is
  linked to a program by matching the hosts it touches against those scopes; an agent keeps that program for the
  rest of its run. The switcher in the top bar filters every page to one program.
- **Agents**: every specialist in `.claude/agents/` with its model, the skills it uses, its knowledge library (click a
  chapter to read it), tools, commands, what it is doing right now and its recent runs.
- **Reset**: `bin/mission-control reset` archives the dashboard database to `findings/c2/archive/` and starts fresh.
- **Findings**: the KB as a pipeline board (lead → candidate → validated → reported) with severity/CVSS, plus a viewer
  for everything in `findings/candidates|validated|reports|evidence|handoff`.
- **Programs**: per bug bounty program — subdomains, screenshots, stack, must-see board, recon coverage, recon findings,
  and the agent actions on that program (see "Recon C2" below).
- **How agents report**: Claude Code hooks in `.claude/settings.json` run `bin/c2-hook` (async, never blocks) on every
  tool call, including inside subagents. Tokens, cookies, passwords, JWTs and API keys are redacted before storage; file
  bodies are never sent. If the container is down, events are spooled to `findings/c2/spool.jsonl` and replayed later.
  Turn it off per session with `HACKBOT_TELEMETRY=0`.
- **Container hardening**: published on 127.0.0.1 only, read-only root FS, all capabilities dropped, no-new-privileges,
  your code and findings mounted read-only (only `findings/c2/` is writable), no tools and no target traffic inside.
  Works with rootless Docker.

## Recon C2 (127.0.0.1:5000)

```bash
bin/c2 serve --open                 # dashboard: http://127.0.0.1:5000/
bin/full-recon acme.com --program acme-h1    # recon reports progress + pushes hosts/screenshots automatically
bin/c2 push acme.com --program acme-h1       # (re)ingest a recon run by hand — also legacy findings/recon/<apex>.jsonl
bin/c2 priority api.acme.com must-see --reason "Swagger, unauth" --class "access control"
bin/c2 must-see                     # the agent's + auto priority list, in the terminal
```

- **Split by program**: sidebar per bug bounty program (`--program`, `$HACKBOT_PROGRAM`, or scope.yaml `program:`),
  with live/host counts, must-see/high/new badges and a pulse while recon runs.
- **Tabs**: Overview (KPIs, priority strip, stack, activity) · Must-see (big screenshot cards with the agent's reason
  and bug class) · Hosts (screenshot grid or table; filter by tier, status, tech, apex, new, search) · Stack (tech,
  web servers, CDN/WAF, status codes) · Coverage (methodology steps A–L per apex: done / skipped + why / blocked) ·
  Findings (takeovers, nuclei, 401/403, JS endpoints, secrets scan, TLS SAN names, param buckets) · Activity.
- **Priority**: an auto score with visible reasons (non-prod/admin/devops names, tooling or debug titles, API docs,
  401/403, odd ports, takeover, nuclei, login form, NEW since last run, minus CDN/static and duplicate clusters).
  The agent's (or your) classification always wins. Click a host to re-tier it or add notes.
- **Recon intel phases** (run by full-recon after the screenshots and JS phases):
  - **12 exposed files**: `bin/recon-wellknown` checks every app cluster for `.git`, `.env`, OpenAPI/Swagger,
    GraphQL, actuator, OIDC, app links and stack-specific debug paths. A hit counts only when the content
    matches (no soft-404 noise), and `.env` hits store variable names only.
  - **13 source maps**: `bin/js-sourcemaps` rebuilds the original front-end source into `js/src/` and mines it
    for routes (including unlinked admin pages), endpoints, env var names, internal hosts, developer comments,
    client-side authz checks and cloud buckets.
  - **14 diff + profiles**: `bin/recon-diff` compares this run with the last one (new hosts, changed stacks,
    redeployed JS); `bin/recon-profile` writes one card per app (`profiles.md`), where the agent adds its
    attack hypotheses.
  - All of it lands on the dashboard: host scores, the host panel, and the "What changed / App profiles /
    Exposed files / Source maps intel" tabs.
- **Screenshots**: `bin/recon-screens <apex>` (full-recon phase 11) screenshots every live service with **gowitness**
  through Caido (BB header, ≤4 threads). Hosts whose redirect leaves scope never go to gowitness (it follows redirects);
  they go to `bin/recon-shots`, headless Chrome through Caido. Out-of-scope hosts
  under the target, including redirects to them, are blocked; the bug-bounty header is added only to in-scope
  requests; ≤ `$HACKBOT_RPS` page loads/s.
- **Recon report**: the default tab of every program page — pipeline per phase with counts, what changed, hosts to
  look at first (with the agent's reasons), exposures/takeovers, the screenshot gallery, technology, coverage A–L
  with notes, and every subdomain.
- **Safety**: data stays in `findings/c2/` (gitignored). The server binds 127.0.0.1, rejects foreign `Host` headers,
  needs a token for writes, and renders target-controlled text escaped under a strict CSP (a hostile page title
  can't XSS you).

## Local XSS lab (benchmark)

`labs/xss/` is a deliberately vulnerable app with 47 cases, served on **127.0.0.1 only**. It covers
reflected contexts, filters and WAFs, CSP bypasses, DOM sources and sinks, prototype pollution,
client-side path traversal (CSPT), stored XSS, and 9 "underground" cases (u01–u09: charset, parser-state, mXSS, CSP-directive injection tricks). Each case has a reference solution.

```bash
labs/xss/run                 # self-test every case, then score the automated pipeline
labs/xss/run --only r13,d04  # a subset
labs/xss/run --serve         # just start the lab for manual practice
```

The tools run from a sandbox copy of `bin/` whose scope is `127.0.0.1` only, so your real
`scope.yaml` is never touched. Traffic goes through a stand-in proxy that forwards to the lab
only and checks that every request carries the hackbot header. "Exploited" counts only when
headless Chrome actually fires a dialog. Results go to `labs/xss/results/last-run.md`
(gitignored). Re-run it after changing any XSS tool or chapter; a drop in the score means a
regression.

## Layout

```
hackbot/
├── README.md, hackbot.rc      start here · `hackbot` (harness) · `hackbot dashboard` (opens the web UI)
├── scope.yaml                 ACTIVE program scope (git-ignored; template: scope.example.yaml)
├── env.sh                     your config + API keys: CAIDO_PROXY, SHODAN_API_KEY, PDCP_API_KEY… (git-ignored; template: env.example.sh)
│
├── .claude/                   what Claude Code loads
│   ├── agents/                ACTIVE team: harness (orchestrator) · recon-agent · xss-agent
│   ├── agent-data/            each agent's private knowledge library (recon 00–10, xss 00–14)
│   ├── skills/                skills the active agents use (recon, deep-recon, api-recon, content-discovery,
│   │                          js-analysis, caido-mode, hacking, program-memory, disclosed-learning)
│   └── settings.json          permissions + live-dashboard hooks
├── parked/                    agents & skills for later (auth, access-control, injection, ssrf, logic, chain,
│                              validator) — not loaded; see parked/README.md to bring one back
│
├── bin/                       every command (grouped index: bin/README.md)
├── mission-control/           the dashboard container (Dockerfile + compose) — run via `hackbot dashboard`
├── labs/xss/                  local XSS benchmark lab
│
├── scopes/                    one <program>.scope.yaml per program (= the dashboard's program list)
│   └── sources/               original scope exports/PDFs from the platforms
├── knowledge/                 per-program memory (<program>.md, private) + technique library cards
├── findings/                  everything a hunt produces (git-ignored)
│   ├── recon/<apex>/          full recon per target: subdomains, http, shots/, js/, intel.md, deep.md, summary.md…
│   ├── kb.jsonl               the knowledge base (all leads/candidates/findings)
│   ├── candidates/ validated/ reports/ evidence/   BB report pipeline
│   ├── c2/                    dashboard database (+ archive/ of resets)
│   └── dashboard/c2.html      the web UI
├── exploits/, poc/            PoC scripts and generated triager-ready PoC packages
├── prompts/                   headless prompts (playbook, hunt, validate, persistence)
├── targets/, logs/            per-run state used by bin/autonomous / bin/status
└── archive/                   old cleared data (private, git-ignored)
```

## Credits

The workflow is inspired by the Critical Thinking Bug Bounty Podcast and
Rhynorater's Claude Code hacking setup.

## Disclaimer

For authorised security testing only. You are responsible for staying inside
each program's scope and rules of engagement.
