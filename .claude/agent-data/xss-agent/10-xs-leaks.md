# 10 · XS-Leaks — cross-site leaks (no script on the target needed)

An XS-Leak reads ONE BIT per probe about the victim's state on the target (logged in? has
result? is admin? which redirect?), from YOUR page, using side channels the browser exposes
cross-origin. Repeat the bit → XS-Search: leak a secret char by char (search endpoints,
private titles, emails, tokens in redirect hosts).

Corpus: `bin/xss-gadgets leaks [term]` lists every wiki technique with its defenses;
`bin/xss-gadgets leaks --show <slug>` prints the full page with code. Interactive oracle
tester (run in YOUR browser, never against real users): https://xsinator.com.

## When to hunt them (bounty reality)
Programs pay XS-Leaks when the leaked bit is sensitive and the attack is realistic:
- **XS-Search on private data** (private messages, docs, tickets, emails, repo names) → P2–P3.
- **Deanonymization** ("is the visitor user X?") on privacy-focused programs.
- **Leaking a secret in a URL/redirect** (OAuth code host, subdomain of a private tenant).
- **Login/state detection alone** is usually informative/N/A — chain it or skip it.
Check the program policy: many list "login detection / XS-Leaks" as out of scope. Ask the human.

## Step 1 — the two states
Find an endpoint whose response differs by victim state AND is reachable cross-site with
cookies: GET, top-level or subresource, and cookies that are `SameSite=None` (subresource /
iframe / fetch leaks) or any SameSite when the oracle works from a top-level navigation
(`window.open` / `location`) — Lax cookies still flow on top-level GET.
Typical diffs: 200 vs 404/403, results vs empty, a redirect vs none, different frame count,
an attachment download vs a page, different size, different load time, an `id` present.

## Step 2 — pick the oracle (match the diff → technique)
| diff between states | technique | primitive | works if... |
|---|---|---|---|
| status 2xx vs 4xx/5xx | **error events** | `<script>/<img>/<link rel=stylesheet>/<object>` onload vs onerror | SameSite=None; no CORP/fetch-metadata blocking; `nosniff`+CORB nuance (`leaks --show browser-features/corb`) |
| status, no JS allowed | **object fallback** | `<object data=//t/x><object data=//me/?error></object></object>` | renders fallback on error |
| # of iframes | **frame counting** | `w=open(url); w.length` (or `iframe.contentWindow.length`) | windows: no COOP; iframes: framable + SameSite=None |
| redirect or not / where | **navigations** | `history.length` delta, iframe onload count, `w.origin` throws after cross-origin nav, CSP `connect-src`/`form-action` violation event on redirect, max-20-redirects counting, URL-inflation (2 MB / server 414/431) | see `leaks --show navigations` |
| download vs page | **download detection** | sandboxed iframe (no `allow-downloads`) → inner frame stays same-origin | ignores XFO/COOP |
| element with id exists | **id-attribute / focus** | `iframe src=t#secretid` → parent `onblur` fires if focusable element got focus | framable |
| `opener`/COOP differs | **window references** | `w.opener` null / `w.closed` | |
| postMessage sent or not / content | **postMessage broadcasts** | listen on your window for messages the target `postMessage(*, '*')`s | target posts to `*` |
| media size/dimensions/duration | **element leaks** | `<img>`/`<video>`: `width/height/duration/videoWidth` | image/media responses |
| response type (CSS/script/PDF) | **element leaks** | `getComputedStyle` change, CORB-empty → not cached, PDF postMessage API | |
| response time | **timing** | `performance.now()` around onload; **Timeless** (HTTP/2 concurrency); **connection pool** | noisy — needs many samples |
| cached or not | **cache probing** | AbortController fetch with 3–9 ms abort; error-based (overlong referer) | partitioned cache: works on same-site subdomains & top-level navigations |
| response length (any) | **ETag-length / 431** (2025) | see below | Chromium, Node-style 16 KB header limit |
| redirect TARGET hostname | **connection-pool ordering** (2025) | see below | Chromium |
| text on page | **scroll-to-text-fragment** `#:~:text=` | IntersectionObserver / lazy-load in attacker-controlled element; detection is restricted in modern Chrome | needs injection of a lazy image or a user gesture |
| CSS-visible state | **CSS tricks** | `:visited` (mostly patched), `image-set`, evil-captcha / autocomplete abuse | |

## Step 3 — the 2024–2026 oracles (newest, least patched)
**Connection-pool host ordering (Abello 2025, Chromium).** Chromium has 256 global sockets,
6 per origin, and when sockets are saturated, queued equal-priority requests are served
by (port, scheme, host) lexicographic order, not FIFO. Exhaust 255 sockets with hanging
requests to your hosts → trigger the target request (or a redirect navigation, priority
VeryHigh — race it with a frame navigation of the same priority) → queue a probe to
`<guess>ffff.attacker.tld` → free one socket. If the probe completes quickly, the guess sorts
below the hidden host; if it stalls, above. Binary-search char by char → leaks a
cross-origin redirect hostname / private subdomain (e.g. `tenant-secret.app.com`). Also:
request counting, delaying a POST, leaking scheme/port. Google: "working as intended".

**Cross-site ETag length leak (Kaneko 2025, Chromium).** Preconditions: a search-like
endpoint whose size depends on the secret; Express/`etag` style `W/"<size-hex>-<hash>"`;
a server header limit (Node 16 KB → 431). Pad (via CSRF-created content) so a hit crosses a
hex-digit boundary (0xfff→0x1000 → the ETag is 1 byte longer). Second load sends
`If-None-Match` → with URL padding tuned to the limit, the hit gives **431**, the miss 200.
Detect a failed same-URL navigation through `history.length` on your window (Chromium
replaces instead of pushes on a failure). Binary-search the padding, then extend the prefix.
ETag present-vs-absent is also a binary oracle.

**Navigation-rate / redirect stalling (j0r1an 2025).** Ways to STOP a victim's redirect so you
can read state or keep an OAuth code in the URL: `<`+tab/newline in the URL (Chrome
dangling-markup block); a huge `state` → 414/431 error page, then read
`w.navigation.entries()` once same-origin again (Chrome); cookie bomb on
`Path=/callback` (≈100×4 KB cookies → 431 on that path only); a WAF block on a malicious-looking
`state`; ~200 same-site navigations in 10 s trigger the client-side navigation throttle;
a window opened from an iframe sandboxed without `allow-forms` keeps the sandbox and blocks
auto-submitted forms. Use: OAuth "dirty dancing" (chapter 08), and leaking codes.

**Crash oracles (CSS-only, see chapter 12):** a conditional renderer crash
(`@starting-style` + attribute selector) detected via `history.length` / onload.

## Step 4 — defenses tell you instantly what is dead
| defense on target | kills | doesn't kill |
|---|---|---|
| `SameSite=Lax` (default in Chrome for cookies with no attribute) | subresource/iframe/fetch leaks | `window.open`/top-level navigation leaks |
| `COOP: same-origin` | window references (`w.length`, `w.origin`, `history.length` via window) | iframe leaks; bypass: get a ref via your own iframe, `parent/top` if the target frames you, `<a target=name>` hijack |
| XFO / `frame-ancestors` | iframe-based leaks | window-based, subresource |
| `CORP: same-origin` / fetch-metadata resource isolation (`Sec-Fetch-Site` check) | error events, cache probes on subresources | navigations |
| `Vary: Sec-Fetch-Site` | partitioned-cache bypass | |
| random tokens in URLs | cache probing, XS-Search on GET | |
First request in Caido: note `Set-Cookie` SameSite, COOP, CORP, XFO/CSP frame-ancestors, and
whether the server checks `Sec-Fetch-*`. That table decides which rows of step 2 are viable.

## PoC rules
- Attacker page served from YOUR origin (local `python3 -m http.server`, or an origin the
  human controls), opened in the Playwright browser **logged in as YOUR test account**.
- Leak a value YOU planted (e.g. a private note titled `hbx-secret-42` in your own account).
- Show both states (logged in vs out, hit vs miss) with timings / console output, and the
  number of probes and time per char. Include the browser version. Never run it against users.
- Report the impact as "attacker learns <specific private fact> about any user who visits
  a page", and name the missing defense (SameSite=None, no COOP, no fetch-metadata).
