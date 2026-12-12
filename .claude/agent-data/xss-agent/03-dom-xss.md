# 03 · DOM XSS — sources, sinks, frameworks, postMessage, CSPT, clobbering, prototype pollution

`bin/dom-xss-scan` finds canary→sink flows automatically. You then read the JS at the
reported stack frame and craft the payload that survives the code path in between.

## Sources
`location.search` / `hash` / `pathname` / `href`, `document.URL`, `document.documentURI`,
`document.baseURI`, `document.referrer`, `window.name` (survives cross-origin navigation;
an attacker page sets it, then navigates to the target), `postMessage` data,
`localStorage`/`sessionStorage` (often poisoned by a stored or reflected step),
`document.cookie` (cookie tossing from a sibling subdomain), WebSocket messages, API
responses (stored-DOM), and `URLSearchParams` over the hash in SPA routers.

## Sinks (by severity)
- **Execution**: `eval`, `Function`, `setTimeout/setInterval(string)`, `script.src/text/textContent`,
  `import()`, `new Worker(url)`, `location = 'javascript:'` (also `location.href/assign/replace`),
  `window.open('javascript:')`, `a.href` and `form.action`/`formaction` + a user click, `iframe.src = 'javascript:'`.
- **HTML**: `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write/writeln`,
  `createContextualFragment`, `setHTMLUnsafe`, `DOMParser` + insert, `iframe.srcdoc`.
- **jQuery**: `$(userInput)` (HTML if the string contains `<`; in old jQuery <1.9,
  `$(location.hash)` → `#<img src=x onerror=alert(1)>`), `.html()`, `.append()`,
  `.prepend()`, `.after()`, `.before()`, `.replaceWith()`, `.wrap*()`, `$.parseHTML`,
  `.attr('href', x)`, and `$.getScript(x)`, `$.ajax({dataType:'script'})`.
- **Frameworks**:
  - React: `dangerouslySetInnerHTML`, `href={user}` (the `javascript:` URL is still
    rendered in many versions, with only a warning), refs that set `innerHTML`, and SSR of
    unescaped props into `<script>` (hydration data).
  - Vue: `v-html`; user input compiled as a template (Vue 2 CSTI:
    `{{_c.constructor('alert(1)')()}}`); `:href` with `javascript:`.
  - Angular (2+): `bypassSecurityTrust*`, `[innerHTML]` is sanitized (look for bypass
    calls), and server-side template injection into an Angular template.
  - AngularJS 1.x CSTI: anywhere `{{ }}` from user input is inside `ng-app` →
    `{{constructor.constructor('alert(1)')()}}` (1.6+ has no sandbox). Old versions need
    sandbox escapes; see the PortSwigger XSS cheat sheet "AngularJS" section.
  - Svelte `{@html}`, Lit `unsafeHTML`, Handlebars `{{{triple}}}`, Ember `htmlSafe`, Alpine
    `x-html`, and Alpine/htmx attributes on injected markup
    (`<div x-data x-init="alert(1)">`, `hx-on:*`). These are script gadgets.
- **URL sinks for later abuse**: `fetch(userPath)` → CSPT (below).

## postMessage
1. Inventory listeners. dom-xss-scan lists them with a `checksOrigin` hint. Also search the
   JS for `addEventListener("message"` and `onmessage`.
2. Origin-check bypasses: `indexOf('acme.com')` (use `acme.com.evil.net`),
   `startsWith('https://acme.com')` (use `https://acme.com.evil.net`), regex with an
   unescaped `.` or a missing `$`, `endsWith('acme.com')` (use `evilacme.com`), a check
   on `event.source` instead of origin, and the `null` origin from a sandboxed iframe or
   data: URL when the check allows `'null'`.
3. Data flows: the listener writes `data.html`/`data.url` to a sink, or calls
   `location = data.redirect`, or eval-like plumbing (analytics/tag-manager listeners
   are frequent offenders).
4. Exploit page shape (for the PoC): `w = window.open(target)` or an iframe (if it isn't
   framing-protected), wait, then `w.postMessage(payload, '*')`.
5. Also check the reverse direction: the page sends sensitive data with
   `postMessage(data, '*')` → info leak, often a chain step.

## Client-side path traversal (CSPT)
The front end builds `fetch('/api/items/' + id)` with `id` taken from the URL. Use
`id=../../../some/other/endpoint` to make the authenticated client hit an
attacker-chosen same-origin endpoint. That leads to XSS when the response is rendered,
for example from an upload endpoint that returns attacker HTML/JSON. It also yields
CSRF-like state changes (CSPT2CSRF). Look for path params flowing into fetch/axios URLs
in JS.

## DOM clobbering
When code reads a global that may be undefined (`window.config`, `someObj.url`), named
HTML elements can define it:
- `<a id=config href="javascript:alert(1)">` → `config + ''` becomes the href string.
- Nested: `<form id=x><input name=y value=...>` → `x.y`. Two elements with the same id give
  an HTMLCollection, so `<a id=x><a id=x name=y href=...>` → `x.y`.
- `<img name=getElementById>` style clobbering of document properties.
- Used against sanitizers that allow `id`/`name` (DOMPurify blocks some cases; check the
  config) to hijack script `src` values, base URLs, or config flags.

## Client-side prototype pollution → XSS gadget
1. Find pollution: `?__proto__[hbx]=1`, `?__proto__.hbx=1`, `?constructor[prototype][hbx]=1`,
   and the same in the hash (`#__proto__[hbx]=1`), plus JSON merges from postMessage or
   API. Check in the browser console: `({}).hbx === "1"`.
2. Find a gadget: a library that reads an unset property into a sink. Known families:
   jQuery (old `$.extend` deep, and `$.get`/selector gadgets), script loaders reading
   `src`/`url`, sanitizer configs (DOMPurify `ALLOWED_ATTR` reading inherited props in
   some versions), analytics and tag managers, Vue/Ember/Knockout templates. Reference:
   BlackFan's "client-side-prototype-pollution" gadget list, plus ppmap and DOM Invader's gadget scan.
3. Typical payload: `?__proto__[innerHTML]=<img src=x onerror=alert(1)>` or
   `?__proto__[src]=data:,alert(1)//`, depending on the gadget.

## Workflow for each dom-xss-scan hit
Read the stack frame's JS (download it, prettify it, use the source map if exposed) →
trace the transformations (decodeURIComponent? split? replace?) → build the minimal
payload for that sink → verify in Playwright (chapter 09) → write it up with the source,
the sink, and the code line.
