# 05 — File upload & processing → RCE

## Direct code upload (the web server executes your file)
- Find where uploads are STORED and SERVED (same origin? path predictable? response gives URL?).
- Extensions: `.php .phtml .php5 .phar .pht` · `.jsp .jspx` · `.aspx .ashx .asmx .cer` · `.cgi .pl`; case `.pHp`;
  double `.php.jpg` (Apache AddHandler), `.php%00.jpg` (old), trailing dot/space (Windows), `::$DATA` (IIS).
- Content-Type / magic-byte checks: `GIF89a;` prefix, polyglot JPEG with comment.
- Config uploads: `.htaccess` (`AddType application/x-httpd-php .jpg`), `web.config`, `.user.ini` (auto_prepend_file).
- **Proof file** = inert marker that proves execution WITHOUT taking commands:
  PHP `<?php echo 1847*593; ?>` → page shows `1095271`. JSP `<%= 1847*593 %>`. ASPX `<%= 1847*593 %>`.
  NEVER a file with `system($_GET[...])`. Note the uploaded path and ask the human to delete it (or delete via the app).

## Processing pipelines (the server PARSES your file)
| processor | technique | safe proof |
|---|---|---|
| ImageMagick | MVG/SVG `url(https://oob/)`, `msl:`, old ImageTragick `|` coders, Ghostscript in PS/EPS/PDF | OOB fetch |
| Ghostscript (EPS/PS/PDF → image) | `-dSAFER` bypass CVEs (check version) | OOB / arithmetic in output image |
| ExifTool < 12.24 | DjVu metadata eval (CVE-2021-22204) | OOB DNS |
| ffmpeg | HLS playlist `#EXT-X` with `http://oob/` → SSRF; `file://` → LFI (report as SSRF/LFI) | OOB |
| LibreOffice/soffice | macros (usually disabled), `=WEBSERVICE("http://oob")` in CSV/XLSX, external links | OOB |
| wkhtmltopdf / headless Chrome PDF | HTML injection → `<iframe src=file:///etc/hostname>` (LFI) / SSRF / JS exec in renderer | OOB, rendered text |
| XML-based (docx/xlsx/svg/odt) | XXE → file read / SSRF (it's XXE, report as such) | OOB |
| archive extraction | zip slip `../../` names → write outside dir (potential RCE via overwrite) | write a harmless NEW file name only if checkpoint OK; usually stop at "path traversal in extraction confirmed" by listing |
| pickle/joblib/ML model upload | `__reduce__` | OOB DNS |
| YAML/config import | unsafe load | OOB DNS |

## Steps
1. Upload a normal file, map: where stored, served from where, what transformations (resized? converted? EXIF stripped?).
2. Fingerprint the processor (EXIF in output, error messages, conversion artefacts, `Producer` in generated PDFs).
3. Pick the technique for THAT processor/version → OOB proof → record.

## Upload bypass matrix (try in this order, one change at a time; learn what's validated)
| check | bypasses |
|---|---|
| client-side only | send the request directly (Caido replay) |
| Content-Type header | set `image/png` / `image/jpeg` for the script file |
| extension blacklist | PHP: `.phtml .php3 .php4 .php5 .php7 .pht .phps .phar .pgif .inc` · ASP: `.asp .aspx .ashx .asmx .cer .asa .config .soap` · JSP: `.jspx .jspf .jsw .jsv` · case `.PhP` · trailing `.` / space / `::$DATA` (Windows) |
| extension whitelist | `shell.php.jpg` (Apache multi-ext `AddHandler`), `shell.jpg.php`, `%00`/`\x00` (very old), `;` IIS6 `shell.asp;.jpg`, `/` path info Nginx+PHP-FPM `upload.jpg/x.php` (cgi.fix_pathinfo=1), double extension in multipart filename vs Content-Disposition `filename*=` |
| magic bytes | prepend `GIF89a;` / valid JPEG header; polyglot (exiftool comment with code) |
| image re-encoding (GD/Imagick) | payload in parts that survive (PNG IDAT/PLTE crafted, JPEG with code surviving GD quantization) — heavy; prefer config/processor attacks |
| stored outside web root | look for path traversal in filename (`../../shell.php`, `..%2fshell.php`, URL-encoded), or a download/include endpoint that executes |
| served with no exec (static bucket/CDN) | no code exec there → pivot to HTML/SVG (→ xss-agent) or processing pipeline below |
| race (validate after save) | request the file between save and delete — **checkpoint**, multiple fast requests |
| config files | `.htaccess` (`AddType application/x-httpd-php .png`), `.user.ini` (`auto_prepend_file=x.png`, PHP-FPM, dir with a .php), `web.config` (IIS handlers / inline ASP), `uwsgi.ini` (`@(exec://…)` magic var if uwsgi re-reads), Python `__init__.py` overwrite in a package dir |
| archive upload | zip slip `../../` entries; symlink entries (CVE ZIP Symbolic Link) → read/write outside; extracted into web root? |

Proof file content: arithmetic only (`<?php echo 1847*593; ?>`), unique name (`hb-<token>.php`), record the path.

## Processing pipelines — version tells
- ImageMagick: `convert -version` banners in errors, EXIF `Software`, output PNG `tEXt` chunks. CVE-2022-44268
  (PNG `tEXt profile` → file content embedded in OUTPUT image) = arbitrary file read (report as LFI; ImageMagick
  7.1.0-49 / 6.9.11-60 range). ImageTragick (CVE-2016-3714) = command exec via MVG/`https:` delegate on old builds.
- Ghostscript (EPS/PS/PDF thumbnails): `-dSAFER` bypasses CVE-2023-36664 (pipe `%pipe%` in OutputFile, < 10.01.2),
  CVE-2024-29510 (format-string, < 10.03.1). Tell: `%!PS` accepted, thumbnails generated for EPS/PDF.
- ExifTool: CVE-2021-22204 (DjVu ANT eval, 7.44–12.23); CVE-2022-23935 (filename ending `|` → command, < 12.38).
- ffmpeg: HLS `.m3u8`/`.avi` with `#EXT-X-*` concat → `file://` read into the transcoded video (LFI) / SSRF.
- LibreOffice: CVE-2023-2255 (external links in frames), CVE-2024-3044 (graphic on-click scripts) — needs macro/link
  execution in headless conversion; usually only external fetch (SSRF) is provable.
- wkhtmltopdf (EOL, unpatched): `<iframe src="file:///etc/hostname">` → LFI in the PDF; `--enable-local-file-access`
  defaults; also SSRF. Chrome headless PDF: JS runs → SSRF/LFI depending on flags.
- PDF.js / pdfkit server-side are not RCE (CVE-2024-4367 is client-side).
- Python `Pillow` < 9.x `ImageMath.eval` (CVE-2022-22817) — rare, only with ImageMath on user input.
