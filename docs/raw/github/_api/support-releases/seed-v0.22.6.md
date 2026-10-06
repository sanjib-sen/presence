# Cognitum Seed Agent v0.22.6
tag: seed-v0.22.6
published: 2026-05-16T09:15:32Z
prerelease: false
assets:
  - cognitum-agent-v0.22.6-arm (7015744 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm
  - cognitum-agent-v0.22.6-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm.sha256
  - cognitum-agent-v0.22.6-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm.sig

# Cognitum Seed v0.22.6

User-facing quality release: two bug-major fixes uncovered through customer reports and re-verified end-to-end across the full local fleet (`cognitum-c8ab`, `cognitum-3ffe`, `cognitum-8b40`).

## Highlights

- **`/framework` Identity card now populates on WiFi origins** (`#167`, closes `#151`). The page's `_mcpHeaders()` now attaches `Authorization: Bearer <cognitum_token>` from `localStorage`; `loadIdentity()` falls back to the unauthenticated REST endpoints (`/api/v1/identity` + `/api/v1/pair/status`, both in the public-GET allowlist at `api.rs:1108`) in parallel via `Promise.all` when the MCP call fails — so a WiFi-origin browser with no token in this origin's `localStorage` still sees a populated card instead of the empty `(error: HTTP 403)` half-state. Catch block updates all four fields uniformly to `—` and surfaces the diagnostic in `footerVer` + `console.error`. Reported by @mondweep at v0.22.2 (Setup-WiFi AP) and Ian McGraw at v0.22.5 (standalone WiFi after USB pair).

- **HTTP listener Slowloris guard** (`#168`, closes `#127`). Idle keep-alive HTTP connections used to hold the connection-handler permit indefinitely — with the HTTP semaphore at 8, eight stale sockets locked the seed out (every endpoint returned `{"error":"busy"}`). Worst case: a client dripping one byte every <socket-read-timeout> seconds defeated the per-syscall `read_timeout` (reset by every byte) and pinned the permit forever. Fix combines a user-space deadline scoped to header arrival (`REQUEST_READ_DEADLINE_SECS = 30s`) with kernel-level dead-peer detection (`SO_KEEPALIVE` + `TCP_KEEPIDLE=30s` + `TCP_KEEPINTVL=5s` + `TCP_KEEPCNT=3` → kernel reaps in ~45s instead of 7200s default). The deadline is gated on `!headers_complete` so legitimate slow body uploads (e.g. a 50 KB POST over a marginal link) are not killed.

## Hardware regression tests run

All three locally-attached seeds upgraded from v0.22.5 → v0.22.6 and re-verified against a 10-test matrix:

| Seed | device_id | Result |
|------|-----------|--------|
| `cognitum-c8ab` | `4f6b5b0d-…` | 10/10 ✓ |
| `cognitum-3ffe` | `1ee97068-…` | 10/10 ✓ |
| `cognitum-8b40` (canary) | `52442d13-…` | 10/10 ✓ — 5 paired clients persisted across restart |

Matrix: sha-match, API version on USB + WiFi, `/framework` serves on both origins, 8 fix-marker strings present in served HTML, REST fallback endpoints return 200 unauth on WiFi, `/mcp` no-bearer returns 401 (gate intact), Slowloris (10×1B/10s) reaped at t+28-32s, legit slow upload (50 KB / 45s) survives → HTTP 400.

## Known issues

- Pi Zero 2 W brcmfmac chip variant BCM43430/1 still falls back to exclusive AP mode (kicks the station off) per `#152`. Unchanged from v0.22.5.
- **Body-stage Slowloris not addressed in this release** — `#127` patched the header-arrival case (the bug @mondweep + Ian both hit). A separate body-stage variant exists where a client sends complete headers with `Content-Length: 1000000` then drips body bytes; bounded on the TLS path by the 64 KB `buf.len()` cap (~7.5 min max at 1B/10s) but pre-existing for plain HTTP. Worth a follow-up issue if we want to harden further.

## What's not in this release

- `#148` removal of the deprecated `X-MCP-Session` header alias (server-side emission + accept, plus `framework.html:259` and `guide.html:1881` consumer references) — parked for the next release; pre-flight check confirmed no consumers exist outside `cognitum-one/seed`.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

