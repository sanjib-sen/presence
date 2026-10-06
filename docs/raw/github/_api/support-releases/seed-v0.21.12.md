# Cognitum Seed Agent v0.21.12
tag: seed-v0.21.12
published: 2026-05-06T10:37:52Z
prerelease: false
assets:
  - cognitum-agent-v0.21.12-armhf (5901624 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf
  - cognitum-agent-v0.21.12-armhf.sha256 (96 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf.sha256
  - cognitum-agent-v0.21.12-armhf.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf.sig

Cognitum Seed firmware — armhf binary for Raspberry Pi Zero 2 W (target `armv7-unknown-linux-gnueabihf`).

## What's new

**MCP Streamable HTTP spec compliance + session enforcement** (cognitum-one/seed#126)

- Server emits `Mcp-Session-Id` header (canonical) per the MCP Streamable HTTP spec. `X-MCP-Session` is preserved as a legacy alias for the v0.21.x deprecation window and removed in v0.22.
- Inbound `Mcp-Session-Id` (or legacy `X-MCP-Session`) is now required on every non-initialize method. Missing or forged session headers are rejected with a clean `-32002` JSON-RPC error envelope (no more null-field response).
- CORS `Access-Control-Allow-Headers` + `Access-Control-Expose-Headers` updated so browser-based MCP clients can both echo and read the session header.
- `/framework` UI updated to capture the session ID from the initialize response and echo it on subsequent MCP calls.

Closes cognitum-one/support#10 (Claude Code MCP clients failing to connect) and cognitum-one/seed#68 (forged/missing session IDs accepted; null-envelope error).

## Verification

Built and verified end-to-end on two Pi Zero 2 W seeds (`cognitum-3ffe` 7e272946-…, `cognitum-8b40` 84ab83b4-…). 35-check regression suite (REST + MCP lifecycle + headless-browser UI) all green.

## Install

OTA: published to the `stable` channel; production fleet picks this up automatically on the next `seedCheckUpdate` cycle.

Manual:
```bash
# Verify integrity
sha256sum cognitum-agent-v0.21.12-armhf
# expected: 10854580a236dfc5f173a8f0c8a202d9f13a10db52ee6fea2a1cae4fed5bb73d

# Install (USB-attached seed)
ssh genesis@169.254.42.1 'sudo systemctl stop cognitum-agent'
scp cognitum-agent-v0.21.12-armhf genesis@169.254.42.1:/tmp/agent
ssh genesis@169.254.42.1 'sudo cp /tmp/agent /opt/cognitum/cognitum-agent && sudo chmod 755 /opt/cognitum/cognitum-agent && sudo systemctl start cognitum-agent'
```

## Assets
- `cognitum-agent-v0.21.12-armhf` — stripped ARM ELF, 5.6 MiB
- `cognitum-agent-v0.21.12-armhf.sig` — Ed25519 signature (64 bytes, hex)
- `cognitum-agent-v0.21.12-armhf.sha256` — SHA-256 checksum

The signing public key is at `config/keys/release-signing.pub` in the seed repo (public key hex `126f58cfa6d3f423bcc0b0204fc03e5add85f50028077b7e51429417010c50c6`).

## Source
- Squash commit: cognitum-one/seed@39c7f64
- Version bump: cognitum-one/seed@84589ac
- PR: cognitum-one/seed#126

## Build
`armv7-unknown-linux-gnueabihf`, `--features mesh`, cross-compiled via `Dockerfile.armhf`.
