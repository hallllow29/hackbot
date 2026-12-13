# 04 — Insecure deserialization

## Recognize the format (cookies, hidden fields, params, bodies, headers)
| marker | format | stack |
|---|---|---|
| `rO0AB` (base64) / `AC ED 00 05` (hex) | Java serialized | Java |
| `H4sIA` | gzip (often wrapping Java/JSON) | any |
| `O:8:"Classname":` / `a:2:{` / base64 `Tzo`/`YTo` | PHP serialize | PHP |
| `__VIEWSTATE` without MAC / `/wEP` | .NET ViewState (LosFormatter) | ASP.NET |
| `AAEAAAD/////` | .NET BinaryFormatter | .NET |
| `"$type":` in JSON | JSON.NET TypeNameHandling | .NET |
| `gASV` / `(dp0` / `ccopy_reg` | Python pickle | Python |
| `!!python/object` / `!ruby/object` in YAML | YAML unsafe load | Python/Ruby |
| `BAh` (base64 `\x04\x08`) | Ruby Marshal | Rails cookies |
| `{"rce":"_$$ND_FUNC$$_` | node-serialize | Node |
| `"@type":` in JSON (fastjson) / `["java.util...` (Jackson default typing) | Java JSON polymorphism | Java |

## Safe proof
- **Java**: `URLDNS` gadget (ysoserial) → DNS lookup to `bin/oob url deser-<label>`; pure-JDK, no command run.
  Then gadget-chain fingerprinting by DNS (which libs exist) — still no exec. Command gadgets only after checkpoint.
- **PHP**: change a property type/length and watch errors (`unserialize(): Error at offset`) = reachable;
  gadget chains via phpggc — pick ones whose effect is benign (e.g. a DNS fetch via a file_get_contents gadget) or stop at
  "object injection confirmed + gadget chain X exists in installed version" with evidence. PHAR: `phar://` in file ops.
- **.NET ViewState**: only exploitable with the machineKey (leaked web.config, default keys list via Blacklist3r/badsecrets
  — offline check of the observed VIEWSTATE against known keys is safe). JSON.NET `$type`: ObjectDataProvider gadget = exec → checkpoint.
- **Python pickle / YAML**: `__reduce__` → exec → only an OOB DNS proof (`socket.gethostbyname("<oob>")`) without checkpoint.
- **Rails**: known `secret_key_base` (leaked, default in public repo) → signed Marshal cookie; check with badsecrets offline.
- **fastjson/Jackson**: `{"@type":"java.net.Inet4Address","val":"<oob>"}` → DNS = autotype reachable (safe).

## Tools
ysoserial / ysoserial.net / phpggc / badsecrets / Blacklist3r — the human installs them; ask if missing.
Never send gadgets that write files, spawn shells, or burn CPU.
