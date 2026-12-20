"""hbnet — shared, safe HTTP for hackbot recon helpers (imported by bin/recon-wellknown, bin/js-sourcemaps).

Every request: host must pass bin/scope-check (default-deny), goes through Caido ($CAIDO_PROXY), carries
$HACKBOT_BB_HEADER, is paced to $HACKBOT_RPS, never follows redirects (the caller sees the 3xx and decides),
and reads at most `max_bytes`. Refuses to run without a proxy.
"""
import os, ssl, subprocess, sys, threading, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCOPE = os.path.join(HERE, "bin", "scope-check")
PROXY = os.environ.get("CAIDO_PROXY", "")
RPS = max(0.1, float(os.environ.get("HACKBOT_RPS", "2") or 2))
BB = os.environ.get("HACKBOT_BB_HEADER", "")
def _bb_for_active():
    """the BB header belongs to one program (HACKBOT_BB_HEADER_FOR): never send it while another program is active"""
    want = os.environ.get("HACKBOT_BB_HEADER_FOR", "")
    if not want: return True
    try:
        for l in open(os.path.join(HERE, "scope.yaml"), errors="replace"):
            if l.startswith("program:"): return want in l
    except OSError: pass
    return False
if BB and not _bb_for_active(): BB = ""
UA = os.environ.get("HACKBOT_UA", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
_scope, _lock, _last = {}, threading.Lock(), [0.0]


def need_proxy():
    if not PROXY:
        sys.exit(f"{os.path.basename(sys.argv[0])}: CAIDO_PROXY is not set — target traffic never bypasses the proxy")


def allowed(hosts):
    """batch scope check -> set of allowed hostnames (cached)"""
    hosts = {h.lower() for h in hosts if h} - set(_scope)
    if hosts:
        r = subprocess.run([SCOPE, "-"], input="\n".join(sorted(hosts)), capture_output=True, text=True)
        ok = {l.split()[1] for l in r.stdout.splitlines() if l.startswith("ALLOW")}
        for h in hosts: _scope[h] = h in ok
    return {h for h, v in _scope.items() if v}


_SC = {}
def path_ok(url):
    """out_of_scope PATH rules (e.g. '*/arcgis/*') need the whole URL, not just the host"""
    if "m" not in _SC:
        import importlib.util, importlib.machinery
        l = importlib.machinery.SourceFileLoader("hb_scope_check", SCOPE)
        sp = importlib.util.spec_from_loader("hb_scope_check", l); m = importlib.util.module_from_spec(sp); l.exec_module(m)
        _SC["m"] = m; _SC["out"] = m.load_scope(os.path.join(HERE, "scope.yaml"))[1]
    return _SC["m"].path_hit(url, _SC["out"]) is None


def host_ok(h):
    h = (h or "").lower()
    if h not in _scope: allowed([h])
    return _scope.get(h, False)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None


_ctx = ssl.create_default_context(); _ctx.check_hostname = False; _ctx.verify_mode = ssl.CERT_NONE   # Caido re-signs TLS
_opener = None


def _op():
    global _opener
    if _opener is None:
        p = PROXY if "://" in PROXY else "http://" + PROXY
        _opener = urllib.request.build_opener(urllib.request.ProxyHandler({"http": p, "https": p}),
                                              urllib.request.HTTPSHandler(context=_ctx), _NoRedirect())
    return _opener


def pace():
    with _lock:
        w = _last[0] + 1.0 / RPS - time.time()
        if w > 0: time.sleep(w)
        _last[0] = time.time()


ACCOUNT = None   # set_account(name): test account whose auth headers go ONLY to the hosts it lists


def set_account(name):
    """load a test account from accounts.json (bin/accounts) for the active program; values are never printed"""
    global ACCOUNT
    import importlib.util, importlib.machinery
    def _load(n):
        sp = importlib.util.spec_from_loader("hb_" + n, importlib.machinery.SourceFileLoader("hb_" + n, os.path.join(HERE, "bin", n)))
        m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
    acc, c2 = _load("accounts"), _load("c2")
    a = next((x for x in acc.for_program(c2.default_program()) if x["name"] == name), None)
    if not a: sys.exit(f"{os.path.basename(sys.argv[0])}: no account '{name}' for this program (bin/accounts)")
    a["_match"] = acc.matches
    ACCOUNT = a



# Program limit "stop_on_500: true" (scope.yaml limits): the program is alerted on every HTTP 500. After the first 500
# on an endpoint (host + path) every later request to it is refused here, across runs, until the human clears
# findings/stop500.txt. Tools see status 0 and a STOP500 line on stderr.
STOP500 = os.path.join(HERE, "findings", "stop500.txt")
def _stop_on_500():
    try:
        lim = False
        for l in open(os.path.join(HERE, "scope.yaml"), errors="replace"):
            if l.startswith("limits:"): lim = True; continue
            if lim and l[:1] not in (" ", "\t", "#", "\n"): lim = False
            if lim and l.split("#")[0].strip().replace(" ", "") == "stop_on_500:true": return True
    except OSError: pass
    return False
_S500 = _stop_on_500()
def _ep(url):
    u = urllib.parse.urlsplit(url); return f"{(u.hostname or '').lower()}{u.path or '/'}"
def _stopped(url):
    try: return _ep(url) in {l.split("\t")[0].strip() for l in open(STOP500)}
    except OSError: return False
def _record500(url, method):
    os.makedirs(os.path.dirname(STOP500), exist_ok=True)
    with open(STOP500, "a") as fh: fh.write(f"{_ep(url)}\t{method}\t{time.strftime('%Y-%m-%dT%H:%M:%S')}\n")
    print(f"STOP500 {method} {_ep(url)} returned 500: the program is alerted on 500s. Endpoint now blocked; tell the human.", file=sys.stderr)

def get(url, max_bytes=2_000_000, timeout=15, headers=None):
    """-> (status, headers_dict_lower, body_bytes) ; status 0 on network error; None if out of scope"""
    return request("GET", url, None, max_bytes, timeout, headers)


def request(method, url, data=None, max_bytes=2_000_000, timeout=15, headers=None):
    """any method; data = bytes/str body. Same guarantees as get(). -> (status, headers_lower, body) | None"""
    need_proxy()
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    if not host_ok(host) or not path_ok(url): return None
    if _S500 and _stopped(url):
        print(f"STOP500 refused {method} {_ep(url)}: it returned 500 before (findings/stop500.txt)", file=sys.stderr); return 0, {}, b""
    h = {"User-Agent": UA, "Accept": "*/*"}
    if ":" in BB: k, v = BB.split(":", 1); h[k.strip()] = v.strip()
    if ACCOUNT and ACCOUNT["_match"](ACCOUNT, host):
        h.update({k: v for k, v in (ACCOUNT.get("headers") or {}).items() if v and "PASTE" not in v})
    h.update(headers or {})
    if isinstance(data, str): data = data.encode()
    pace()
    try:
        r = _op().open(urllib.request.Request(url, data=data, headers=h, method=method), timeout=timeout)
        return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read(max_bytes)
    except urllib.error.HTTPError as e:
        try: body = e.read(max_bytes)
        except Exception: body = b""
        if _S500 and e.code == 500: _record500(url, method)
        return e.code, {k.lower(): v for k, v in (e.headers or {}).items()}, body
    except Exception:
        return 0, {}, b""
