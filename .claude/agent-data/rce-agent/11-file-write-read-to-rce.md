# 11 — Turning a primitive into RCE (impact reasoning — explain, don't demonstrate)
Many RCE reports are really "file write", "file read" or "SSRF" + the chain. Prove the primitive with the least
invasive step, then explain the chain with evidence (versions, paths, config) — that's usually paid as RCE.

## Arbitrary file write → execution targets
| stack | target | condition |
|---|---|---|
| PHP | any `.php` in web root; `.htaccess` (AddType); `.user.ini` (auto_prepend_file) | writable web dir served by PHP |
| Java/Tomcat | `.jsp` in webapp dir; WAR in autodeploy `webapps/` | Tomcat autodeploy on |
| ASP.NET | `.aspx`/`.ashx`/`.cshtml` in web root; `web.config` | IIS app dir writable |
| Python | `__init__.py`/module the app imports on reload; `*.pth` in site-packages (runs at interpreter start); uwsgi `.ini` with `touch-reload`; Jinja template file the app renders | restart/reload happens |
| Node | files `require()`d lazily; `node_modules/<lazy dep>`; `/proc/self/fd/<pipe>` (libuv IPC) | lazy require / pipe access |
| Ruby | `bootsnap` cache, ERB view files, `config/initializers` (on restart) | dev/reload mode |
| any | cron dirs, `~/.ssh/authorized_keys`, `~/.bashrc` | **NEVER** test these — mention only |
| logs as code | log file later `include`d (PHP LFI + log poisoning) | LFI exists |
Proof: write ONE inert file in a harmless location with a unique name (or show the write via a read-back), list it for
deletion; explain which target makes it code exec.

## Arbitrary file read / LFI → RCE
- PHP `include` LFI → php filter chain (chapter 10 §7) = RCE directly. `file_get_contents` read + unpatched glibc →
  CNEXT (chapter 10 §6).
- Read framework secrets → forged signed objects: Rails `secret_key_base` (Marshal cookies), Laravel `APP_KEY`
  (encrypted serialized cookies), Django `SECRET_KEY` + PickleSerializer, ASP.NET `machineKey` (ViewState), Flask
  `SECRET_KEY` (session forgery = auth bypass, not RCE unless pickle), Werkzeug debugger PIN (computable from
  `/proc/self/...` files + machine-id + MAC → `/console` = RCE), JWT signing keys.
  Policy: you may NOTE that the file is readable and which secret TYPE it holds; never use a real secret to forge
  anything without the checkpoint, never copy the value into notes/KB.
- `/proc/self/environ`, `.env`, cloud credential files → stop, report as critical info disclosure.

## SSRF → RCE paths (hand the SSRF to the human/ssrf specialist; explain chain)
Internal Jenkins/Docker API (`:2375/containers/create`), Redis (`gopher://` → write cron/webshell/module), Memcached,
FastCGI (`gopher://…:9000` → PHP-FPM `PHP_VALUE auto_prepend_file`), Kubelet `:10250/run`, Consul/Nomad, Spring
actuator on localhost, Elasticsearch scripting, internal admin consoles, cloud metadata → credentials → cloud RCE
(SSM/RunCommand). Rung: prove internal reachability (banner/version), never send the write payload.

## SQL injection → RCE (if the injection is proven by someone else / the human)
MSSQL `xp_cmdshell` (needs sysadmin), PostgreSQL `COPY … FROM PROGRAM` (superuser), MySQL `INTO OUTFILE` web root
(FILE priv + secure_file_priv empty), SQLite `ATTACH DATABASE` to `.php`, Oracle Java procs. Explain only.

## XXE → RCE
PHP `expect://` (rare extension), Java XXE + jar: protocol upload tricks; mostly report as file read/SSRF.

## Deserialization reachable but no known gadget
Report as "untrusted deserialization (format X) reachable at Y; classpath/framework contains Z" with DNS proof — many
programs pay high/critical even without a full chain.
