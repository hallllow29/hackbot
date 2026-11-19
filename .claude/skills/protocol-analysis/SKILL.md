---
name: protocol-analysis
description: Decode and attack non-obvious wire formats and protocols — Protocol Buffers, gRPC, MessagePack, WebSockets, JWT/JWS/JWE, SAML, serialized objects, custom binary blobs. Use when traffic isn't plain JSON/form. Scope-checked, through the proxy.
---

# Protocol-analysis skill

When a request body isn't readable JSON, that opacity is often where authz and
validation are weakest. Decode it, understand it, then tamper intelligently.

## Hard rules
- `bin/scope-check` + `bin/caido send` for all traffic. Non-destructive.

## Protobuf / gRPC
- Spot it: `Content-Type: application/x-protobuf | application/grpc[-web]`, or a
  binary body with field-tag patterns.
- Decode without the .proto: `protoc --decode_raw < body.bin` (field numbers +
  wire types). Map fields by diffing requests that change one input at a time.
- Attack: flip IDs/roles in specific fields, add unexpected fields, type-confuse
  (varint vs length-delimited), oversized fields. Protobuf parsers often skip
  authz that the JSON path enforces.

## WebSockets
- Capture the upgrade + frames (Caido shows WS). Replay/modify frames.
- Hunt: missing authz per-message (only checked at connect), IDOR in message
  payloads, injection reaching a backend, cross-session message delivery.

## JWT / JWS / JWE
- Decode header+claims (base64url). Check: `alg:none`, alg-confusion (RS256→HS256
  using the public key as HMAC secret), weak/guessable HMAC secret, `kid` path
  traversal / SQLi, expired-but-accepted, missing signature verification, claim
  tampering (`role`, `sub`, `aud`).

## SAML / serialized objects / MessagePack
- SAML: signature wrapping (XSW), comment truncation, unsigned-assertion accept.
- Java/PHP/.NET/Ruby serialized blobs (`rO0`, `O:`, `AAEAAAD`): flag as potential
  insecure deserialization — note it, prove carefully, never run destructive gadgets.
- MessagePack/CBOR: decode, then apply the same tamper logic as JSON.

## Output
A decoded view of the format + a tamper hypothesis → hand to the exploit skills,
and record the decoded structure in the KB note so it's reusable.
