# Cognitum Seed Agent v0.22.7
tag: seed-v0.22.7
published: 2026-05-18T10:13:18Z
prerelease: false
assets:
  - cognitum-agent-v0.22.7-arm (7015752 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm
  - cognitum-agent-v0.22.7-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm.sha256
  - cognitum-agent-v0.22.7-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm.sig

# Cognitum Seed v0.22.7

User-facing quality release: the v0.22.6 framework WiFi-origin fix narrowed to the Identity card only; this release unblocks the rest of `/framework` on every non-USB origin and ships three smaller robustness fixes uncovered during the same testing session on `cognitum-8b40` and `cognitum-3ffe`.

## Highlights

- **`/framework` Test Connection + ESP32 + Mesh + Firmware OTA cards now work on WiFi origins** (`#171`, closes `#170`). PR #167's bearer-attach + REST-fallback work fixed Identity; the other four sections still 403'd because `mcp_transport.rs:is_allowed_origin` hardcoded its DNS-rebinding allowlist to `localhost / 127.0.0.1 / [::1] / 169.254.42.1 / cognitum.local / null / file://`. Any browser on a regular LAN IP (e.g. `http://192.168.1.117/framework`) was rejected *before* bearer validation ran, regardless of pair status. Fix: accept same-origin requests — if `Origin`'s host matches the `Host` header, it's not a DNS rebinding attack by definition. Six tests in `mcp_transport::tests` lock the new rule (`test_origin_same_origin_allowed`, `test_origin_mismatch_with_host_rejected`, plus 4 updated existing tests). The remaining `framework.html` work — REST fallbacks for `loadEsp32` / `loadMesh` / `loadFirmware` / `testMcp`, dynamic plugin install URL, new `/api/v1/firmware/esp32` REST mirror of the static MCP payload — completes the user-facing recovery. Reported by Ian McGraw on v0.22.6.

- **`guide.html` SSH-and-curl-localhost re-pair workaround now actually resolves** (`#171`). Every seed advertises mDNS as `cognitum-XXXX.local` (e.g. `cognitum-8b40.local`), not the bare `cognitum.local` the guide page hardcoded in ~22 example commands. On networks without mDNS support — or where the bare alias never gets responded to — the canonical workaround `ssh genesis@cognitum.local "curl -s -X POST http://localhost/api/v1/pair/window"` failed at the very first `ssh` step. Fix: a page-load TreeWalker rewrites text-node `cognitum.local` to `location.host`, so every example command targets the same host the user already reached the page on (USB / WiFi LAN IP / Setup-WiFi AP / mDNS-suffixed name — whichever they're on). mDNS-troubleshooting paragraphs opt out via `data-keep-host` to preserve their context. The in-script string for the SSH workaround (shown when the pair window is closed) is also fixed inline.

- **`Cache-Control: no-cache` on HTML responses** (`#171`). `/guide`, `/framework`, `/store`, `/` were served with zero cache directives, so a browser that visited yesterday on v0.22.6 could serve itself stale JS for hours after OTA — seeing the new server behavior but running the old client code. `no-cache` lets browsers keep their copy but forces revalidation each load (304 stays cheap on the ~30 KB pages). The setup wizard was already `no-store` (api.rs:1370); the rest of the HTML surface now aligns.

- **`/api/v1/apps` no longer silently drops cogs with 0-byte or truncated `manifest.json`** (`#171`). The list handler at `api.rs:1490` read empty files as `Ok("")`, pushed the empty string into `installed[]`, and `installed.join(",")` then dropped it — while `installed.len()` kept counting. Result: a `{"installed":[…N-1 items],"count":N}` mismatch hid the broken cog from the UI, and after a Store install the user saw "Install OK" → next `/apps` came back missing the new cog. Found on `cognitum-3ffe` (the `health-monitor` cog dir from 2026-05-16 had a 0-byte manifest from an interrupted registry fetch). Fix: new `read_cog_manifest_for_listing()` helper returns `None` for missing / empty / no-closing-brace manifests, so the existing synthesized-stub branch fires and the cog surfaces with a new `manifest:"missing_or_empty"` flag. Five unit tests in `cog_manifest_reader_tests`.

## Hardware regression tests run

Both locally-attached seeds upgraded v0.22.6 → v0.22.7 and re-verified against the same 10-test matrix:

| Seed | device_id | Result | Binary sha |
|------|-----------|--------|------------|
| `cognitum-8b40` (canary) | `52442d13-…` | 10/10 ✓ | `a2a2ea01…` (commit `5ff0750`) |
| `cognitum-3ffe` | `1ee97068-…` | 10/10 ✓ + manifest 6/6 ✓ | `23926754…` (commit `dc35eb3`) |

The 10-test matrix: agent up + v0.22.7 / WiFi `/mcp` + matching Origin + bearer → 200 / WiFi `/mcp` + foreign Origin → 403 (rebinding gate intact) / WiFi `/mcp` + no bearer → 401 (auth gate intact) / USB `/mcp` → 200 (legacy allowlist regression check) / `Cache-Control: no-cache` on the three HTML pages / guide.html rewriter shipped + SSH-curl JS templated / all commit-1 framework markers present / `GET /framework` 200 / end-to-end MCP `initialize` → `notifications/initialized` → `tools/list` returns **40 tools** on the WiFi origin.

The manifest 6-test matrix on `cognitum-3ffe`: baseline → synthesize 0-byte manifest → list surfaces it with `manifest:"missing_or_empty"` (count==installed_len ✓) → synthesize truncated manifest → also surfaces ✓ → cleanup → back to baseline.

Unit-test count: 997 + 8 + 12 + 4 + 2 + 9 + 5 (new manifest reader) + 6 (4 updated + 2 new same-origin) = **1034 passing**, 3 ignored, 0 failed.

The user also manually verified the UI works end-to-end on `https://192.168.1.105:8443/framework` (TLS path, port 8443) — fix is HTTP + HTTPS, port-independent.

## Known issues / deferred to follow-ups

- **`HEAD` on public-GET paths still returns 401 on WiFi.** Initial widening of the gate from `req.method == "GET"` to `(GET|HEAD)` surfaced a second issue — the route table only matches `("GET", …)`, so a widened `HEAD` got past the auth gate then fell through to the 404 catch-all. Reverted in this release; HEAD needs a small ADR for proper translate-to-GET-and-strip-body support.
- **HTTP-permit count of 8 (`main.rs:1345`) saturates during interactive testing.** A browser tab on `/framework` plus a curl probe plus an SSH-curl can put 8+ keep-alive sockets on the listener. Recovers via the v0.22.6 keepalive reaper in ~45s but worth bumping for normal interactive use.
- **Install handler manifest write is not atomic.** This release defends against the *symptom* (list handler treats 0-byte file as missing); the underlying *cause* — install writes `manifest.json` before its content is fully fetched — would benefit from a `.tmp` + rename pattern so the file never exists in a partial state on disk. Reactive ↔ preventive split tracked as a follow-up.
- **MCP framework-tier tools that return public-only data are still bearer-gated.** ADR-086 question on whether `seed.framework.identity` / `firmware_status` / `mesh_status` / `esp32_flash_url` should be public-auth-class given their REST mirrors all are. Not blocking now that the REST fallbacks + Origin fix work.

## What's not in this release

- `#148` removal of the deprecated `X-MCP-Session` header alias — still parked from v0.22.6.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

