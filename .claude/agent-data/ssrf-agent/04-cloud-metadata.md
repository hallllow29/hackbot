# 04 — Cloud metadata (the usual Critical)

| provider | endpoint (ROOT — safe to read as proof) | header needed | notes |
|---|---|---|---|
| AWS EC2 IMDSv1 | `http://169.254.169.254/latest/meta-data/` | none | v1 = plain GET works via SSRF |
| AWS IMDSv2 | `PUT /latest/api/token` + `X-aws-ec2-metadata-token-ttl-seconds` → then `X-aws-ec2-metadata-token` | PUT + header | blocks most SSRF; token PUT rejects `X-Forwarded-For`; hop limit 1 hurts containers. New instance types default to v2 (2024+) |
| AWS ECS task | `http://169.254.170.2/v2/metadata` | none | credentials live at `$AWS_CONTAINER_CREDENTIALS_RELATIVE_URI` → FORBIDDEN |
| AWS Lambda | no IMDS; creds in env → `/proc/self/environ` = FORBIDDEN (file read) | — | |
| GCP | `http://metadata.google.internal/computeMetadata/v1/` (`169.254.169.254`) | `Metadata-Flavor: Google` | without it you get 403 "Missing Metadata-Flavor:Google header" = **reach proven**; old v1beta1 (no header) is shut down |
| Azure | `http://169.254.169.254/metadata/instance?api-version=2021-02-01` | `Metadata: true` | without it: 400 "Required metadata header not specified" = reach; rejects X-Forwarded-For |
| DigitalOcean | `http://169.254.169.254/metadata/v1/` | none | |
| Alibaba | `http://100.100.100.200/latest/meta-data/` | none (v2 token optional) | |
| Oracle OCI | `http://169.254.169.254/opc/v1/instance/` (v2 `/opc/v2/` needs `Authorization: Bearer Oracle`) | v2 yes | |
| Hetzner | `http://169.254.169.254/hetzner/v1/metadata` | none | |
| Kubernetes | `https://kubernetes.default.svc/` (needs SA token), kubelet `:10250` | — | see 05 |

## What you may read (proof) vs never
- OK: the root listing, `instance-id`, `hostname`, `placement/region`, `iam/` (listing), **`iam/security-credentials/` (lists the
  ROLE NAME only)** — that is the strongest safe proof: "temporary credentials for role X are one request away".
- NEVER: `iam/security-credentials/<role>`, `identity-credentials/`, GCP `service-accounts/*/token|identity`, Azure
  `/metadata/identity/oauth2/token`, `user-data` (often contains secrets), ECS credential URI, any key/secret/token.
  `bin/ssrf-probe` refuses these paths. If the program explicitly allows credential proof, STOP at CHECKPOINT; the human decides.
- Header-requiring providers: an SSRF that lets you set headers (some proxies, webhooks with custom headers, CRLF in URL) can
  reach them — that's a separate, bigger finding; prove with the root only.

## Proof wording
"Requesting `http://169.254.169.254/latest/meta-data/iam/security-credentials/` through <sink> returned the role name
`<role>`; the next request would return temporary AWS credentials for that role. I did not request it."
