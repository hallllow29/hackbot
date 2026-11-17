# hackbot

An LLM-driven bug bounty setup modeled on the Critical Thinking / Rhynorater
workflow: Claude Code with specialized skills, driven through the Caido proxy,
with a hard scope gate and an adversarial validator so nothing reaches you
unreproduced.

## Safety model (read first)
- **`scope.yaml` is law.** Nothing is in scope until you add it. `out_of_scope`
  always wins. `bin/scope-check` is the chokepoint every agent and script calls.
- Only ever point this at targets you are **authorized** to test (a bug bounty
  program's defined scope, or systems you own). Fill `scope.yaml` from the
  program's policy page, exactly.
- The autonomous loop runs under `.claude/settings.json`: tight allow-list,
  destructive tools (`rm`, `sudo`, writes outside `findings/`) denied.

## Setup
1. `source ~/Github/hackbot/env.sh`  (sets Caido endpoint + puts `bin/` on PATH)
2. For `caido history`/`gql`, paste a token into `env.sh` (see the file). Not
   needed for normal proxy sending.
3. Edit `scope.yaml` — add the program's in-scope hosts.
4. Put one target per line in `targets/predefined.txt`.

## Verified on this machine
- Caido proxy + API: `127.0.0.1:8080` (single listener).
- API endpoint: `http://127.0.0.1:8080/graphql` (POST; a trailing slash serves the UI).
- `requestsByOffset` is the history query; it requires a token.
- Proxy sending works; it only failed in-sandbox because this box has no
  outbound DNS — on a reachable network it proxies normally.

## Use
### Manual cockpit (four panes)
    bin/hackbot-panes
Four Claude Code panes: recon / hacking+caido / js-analysis / notes. You drive.

### Autonomous
    bin/autonomous            # one pass over targets/predefined.txt
    bin/autonomous --loop     # continuous, pause between passes
    bin/autonomous --once api.example.com
Each target is scope-checked, hunted headless, candidates written to
`findings/candidates/`, then auto-validated.

### Validate
    bin/validate --new        # validate candidates not yet validated
    bin/validate findings/candidates/<file>.md
Survivors land in `findings/validated/` with verdict PROMOTE. Only those are
report-worthy.

## Skills (`.claude/skills/`)
- **recon** — scope-gated surface mapping (subfinder/httpx).
- **caido-mode** — send/replay through the proxy; baseline-then-tamper.
- **hacking** — one-hypothesis-at-a-time methodology; writes candidates.
- **js-analysis** — mine client JS for endpoints/secrets/params.
- **validator** — adversarial; tries to disprove a finding before it ships.

## Layout
    scope.yaml            authoritative scope (deny beats allow)
    env.sh                Caido + PATH config
    bin/scope-check       the gate (python, default-deny)
    bin/caido             proxy send / gql / history, scope-checked
    bin/hackbot-panes     tmux 4-pane launcher
    bin/autonomous        background hunt loop
    bin/validate          run the validator
    prompts/              hunt.md, validate.md (headless prompts)
    findings/             candidates/ -> validated/
    targets/              predefined.txt
