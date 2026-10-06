# Cognitum Seed: device REST API reference

Every endpoint the Seed serves, with the device's own description, the request format, and the real response captured from this unit. Built from calls made over USB on 2026-10-06.

- **Device:** `7935e77c-d7dc-4a68-8dad-60cc8eae4682`, hostname `cognitum-cfe3`, firmware `0.22.5`
- **Sources:** the Seed's API Explorer page (`/`), its User Guide (`/guide`), Framework page (`/framework`), Cog Store page (`/store`), its MCP documentation tools, and direct calls
- **Raw captures:** `docs/raw/api/`, `docs/raw/api2/`, `docs/raw/writes/log.json`

**Coverage:** 142 endpoints documented; 120 called on the device; 22 deliberately not called (listed with the reason); the rest have no captured response and are marked as such.

## Contents

- [Base URLs and transports](#base-urls-and-transports)
- [Authentication as it actually behaves](#authentication-as-it-actually-behaves)
- [Conventions, limits and errors](#conventions-limits-and-errors)
- [Where the documentation and this firmware disagree](#where-the-documentation-and-this-firmware-disagree)
- [Endpoint index](#endpoint-index)
- [System](#system)
- [Pairing](#pairing)
- [Vector Store](#vector-store)
- [Witness Chain](#witness-chain)
- [Custody](#custody)
- [Optimizer](#optimizer)
- [Boundary Analysis](#boundary-analysis)
- [Sensors](#sensors)
- [Temporal Coherence](#temporal-coherence)
- [Thermal / Overclock](#thermal-overclock)
- [Upgrade](#upgrade)
- [Delta / Delivery](#delta-delivery)
- [Profiles](#profiles)
- [Demo](#demo)
- [Cognitive Container](#cognitive-container)
- [Import / Export](#import-export)
- [Security](#security)
- [Sync & Swarm](#sync-swarm)
- [WiFi](#wifi)
- [Mesh Overlay](#mesh-overlay)
- [Cog Store](#cog-store)
- [Network](#network)
- [Framework](#framework)
- [Endpoints that were not called](#endpoints-that-were-not-called)
- [Non-API pages served by the device](#non-api-pages-served-by-the-device)

## Base URLs and transports

| Transport | Base URL | Notes |
|---|---|---|
| HTTPS over USB | `https://169.254.42.1:8443/api/v1` | Certificate is signed by a per-device local CA, so use `curl -k` or install the CA from the `COGNITUM` USB drive (`trust/`). |
| HTTP over USB | `http://169.254.42.1/api/v1` | Port 80. The device's STATUS.txt says this is exposed on the USB interface only. |
| mDNS | `https://cognitum-cfe3.local:8443`, `cognitum.local` | Advertised as `_cognitum._tcp` ("Cognitum Seed on cognitum-cfe3"). |
| WiFi | `https://<wifi-ip>:8443` | Only after the Seed joins a network. Bearer token required. |
| MCP | `POST http://169.254.42.1/mcp` or `https://169.254.42.1:8443/mcp` | JSON-RPC 2.0. See `03-device-mcp-reference.md`. |
| SSH | `ssh genesis@169.254.42.1` | Port 22 is open. The guide states the default password is `cognitum`. Not used for this document. |

Open TCP ports found on the USB interface: 22, 80, 8443. Ports 443, 8080, 8444, 9000 and 5006 were closed.

TLS certificate presented on 8443: subject `CN=cognitum-cfe3.local, O=Cognitum Seed`, issuer `CN=Cognitum Device Local CA (cognitum-3ffe), O=Cognitum Seed (local fallback)`, valid 2026-05-15 to 2036-05-12, SANs `cognitum-cfe3.local`, `cognitum.local`, `169.254.42.1`, `127.0.0.1`, `192.168.4.1`.

## Authentication as it actually behaves

The documentation describes a pairing flow that issues a bearer token for write endpoints. Tested behaviour on this unit:

1. **Reads need nothing.** Every GET endpoint answered without a token.
2. **Over USB, writes need nothing either.** `POST /store/ingest` succeeded with no `Authorization` header. The User Guide confirms this: USB (`169.254.x.x`), localhost, IPv6 link-local and the Setup WiFi AP (`192.168.4.x`) are "trust-bypassed", and STATUS.txt says "USB interface is implicitly trusted (ADR-057)".
3. **The exception is unpairing.** `DELETE /pair/{client_name}` returned 401 without a token, even over USB.
4. **Over WiFi a token is required** for write endpoints (per the guide; not tested, because the Seed is not on WiFi).
5. **A revoked token is not rejected over USB**, because the token is not checked there.

Pairing flow, as run on this device:

```bash
# 1. open the 30-second window (USB, localhost or Setup WiFi only once the device is paired)
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair/window
# -> 200 {"expires_at":1778830423,"window_open":true,"window_secs":30}

# 2. pair within 30 s; the token is returned once
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair -H 'Content-Type: application/json' -d '{"client_name":"my-laptop"}'
# -> 201 {"client_name":"my-laptop","device_id":"...","paired":true,"token":"<43 characters>"}

# 3. use it
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest -H "Authorization: Bearer $SEED_TOKEN" ...

# 4. unpair (token required)
curl -sk -X DELETE https://169.254.42.1:8443/api/v1/pair/my-laptop -H "Authorization: Bearer $SEED_TOKEN"
```

The device stores only the SHA-256 hash of each token, in `/var/lib/cognitum/clients.json` (per the guide). Tokens from one Seed do not work on another.

## Conventions, limits and errors

- **Content type:** JSON in and out. Firmware upload endpoints take a raw binary body.
- **IDs are unsigned 64-bit integers.** Values such as `18446744073709551615` exceed what JavaScript numbers hold exactly; parse them as big integers.
- **Vectors are 32-bit floats.** A value sent as `0.11` comes back as `0.10999999940395355` from `/store/sync` and as `0.11` from `/store/vectors/{id}`.
- **Store dimension is fixed at 8** on this device (set by the first ingest).
- **Timestamps** ending in `_us` are microseconds since boot. Unix timestamps (`created_at`, `computed_at`, `expires_at`) come from the device clock, which read mid-May 2026 during these calls made on 2026-10-06. The device has no internet connection, so its clock is not synchronised. Do not rely on its wall-clock time.
- **Body size limit:** 64 KB (`http_body_limit_bytes: 65536`); 16 MB for OTA uploads.
- **Rate limits** (from `/security/status`): unpaired 2 req/s sustained with a burst of 10; paired 20 req/s with a burst of 100; localhost 200 req/s with a burst of 1000. Max 32 connections.
- **CORS:** `Access-Control-Allow-Origin: *`, methods `GET, POST, PUT, DELETE, OPTIONS`, headers `Content-Type, Authorization, X-Signature, X-Signed, Mcp-Session-Id, X-MCP-Session`.
- **Errors** are always `{"error": "<message>"}`, sometimes with extra fields.

Status codes observed:

| Code | Meaning here | Example |
|---|---|---|
| 200 | OK | most calls |
| 201 | Created | `POST /pair` |
| 202 | Queued | `POST /boundary/recompute` |
| 400 | Bad JSON, missing field, wrong dimension, bad path | `{"error":"query dim mismatch: expected 8, got 2"}` |
| 401 | Token required | `DELETE /pair/{client_name}` without a token |
| 403 | Pairing window closed | `POST /pair` outside the window |
| 404 | Unknown path, unknown ID, file not found, cog not installed | `{"error":"not found"}` |
| 429 | Turbo scheduler in cooldown | `POST /thermal/boost` |
| 503 | Cloud unreachable | `POST /apps/install` while offline |

A wrong HTTP method on a known path returns 404 `{"error":"not found"}`, not 405.

## Where the documentation and this firmware disagree

Found by testing firmware 0.22.5. Each item is detailed under its endpoint.

| Topic | Documentation says | Device does |
|---|---|---|
| Query filter | `"filter": {"field_id":0,"op":"eq","value":"sensor"}` | 400. Needs an array and a typed value: `"filter":[{"field_id":0,"op":"eq","value":{"String":"sensor"}}]` |
| `POST /custody/witness` body | `{"event":"..."}` | 400. Field is `payload` |
| `PUT /cognitive/config` body | four fields | 400 unless `total_ticks` is also sent |
| `POST /store/export` | example path `/tmp/export.rvf` | 400 `Operation not permitted` for every path tried |
| Thermal frequency steps | 4 steps: 600, 1000, 1200, 1300 MHz | 5 steps: 600, 700, 800, 900, 1000 MHz; max 1000 |
| Optimizer schedule | every 10 s | `optimization_interval_secs: 3600` |
| GPIO 17 / GPIO 27 | status LED / factory-reset button | configured as relay outputs `fragility-cutoff` / `alarm` |
| Sensors | list shows PIR, reed switch, BME280, ADC | only `synthetic` data is produced; `/sensor/latest/<listed name>` is 404 |
| `/api/v1/csi/nodes` | polled by the ESP32 setup wizard | 404 |
| Endpoint count | "98", "90", "100+", "105+" in different places | 99 explorer entries plus 42 more found in the guide and page scripts |
| MCP tool count | 114 tools ("12 tools" in older text) | `tools/list` returns 130 at full scope, 40 at default, 34 at minimal |
| Public key | one device key | `/identity` and `/custody/*` report two different Ed25519 keys |
| Pairing window | `pair_window: "5m"` in framework settings | `window_secs: 30` |
| Compaction | reclaims space | the store failed its integrity check on the next restart and was emptied; see `POST /store/compact` |

## Endpoint index

| Method | Path | Summary | Called? |
|---|---|---|---|
| GET | [`/api/v1/status`](#get-api-v1-status) | Device status overview | yes |
| GET | [`/api/v1/identity`](#get-api-v1-identity) | Device UUID, public key, firmware version | yes |
| GET | [`/api/v1/pair/status`](#get-api-v1-pair-status) | Check if device is paired and window state | yes |
| POST | [`/api/v1/pair/window`](#post-api-v1-pair-window) | Open 30-second pairing window (step 1 of 2) | yes |
| POST | [`/api/v1/pair`](#post-api-v1-pair) | Pair this client to the device (step 2 of 2) | yes |
| GET | [`/api/v1/pair/clients`](#get-api-v1-pair-clients) | List paired clients (name, created_at, last_seen) | yes |
| DELETE | [`/api/v1/pair/{client_name}`](#delete-api-v1-pair-client-name) | Unpair a client (self-unpair, requires bearer token) | yes |
| GET | [`/api/v1/store/status`](#get-api-v1-store-status) | Store statistics: vector count, size, epoch | yes |
| POST | [`/api/v1/store/ingest`](#post-api-v1-store-ingest) | Write vectors to the store | yes |
| POST | [`/api/v1/store/query`](#post-api-v1-store-query) | k-nearest-neighbor similarity search | yes |
| POST | [`/api/v1/store/delete`](#post-api-v1-store-delete) | Soft-delete vectors by ID | yes |
| GET | [`/api/v1/store/sync`](#get-api-v1-store-sync) | Pull all live vectors for replication | yes |
| GET | [`/api/v1/store/vectors/{id}`](#get-api-v1-store-vectors-id) | Get single vector by ID | yes |
| PUT | [`/api/v1/store/vectors/{id}/metadata`](#put-api-v1-store-vectors-id-metadata) | Update metadata without re-ingest | yes |
| POST | [`/api/v1/store/compact`](#post-api-v1-store-compact) | Trigger manual compaction | yes |
| GET | [`/api/v1/store/deleted`](#get-api-v1-store-deleted) | List tombstoned vector IDs | yes |
| GET | [`/api/v1/store/graph/stats`](#get-api-v1-store-graph-stats) | kNN graph health metrics | yes |
| GET | [`/api/v1/store/graph/neighbors/{id}`](#get-api-v1-store-graph-neighbors-id) | kNN neighbors of a specific vector | yes |
| DELETE | [`/api/v1/store/vectors`](#delete-api-v1-store-vectors) | Batch delete (alias of POST /store/delete) | yes |
| POST | [`/api/v1/store/truncate-confirm`](#post-api-v1-store-truncate-confirm) | Confirm a boot-time truncation and re-enable writes (discards the corrupt data) | yes |
| GET | [`/api/v1/witness/chain`](#get-api-v1-witness-chain) | View the witness hash chain | yes |
| POST | [`/api/v1/witness/verify`](#post-api-v1-witness-verify) | Verify chain integrity end-to-end | yes |
| GET | [`/api/v1/custody/epoch`](#get-api-v1-custody-epoch) | Current custody epoch counter | yes |
| GET | [`/api/v1/custody/attestation`](#get-api-v1-custody-attestation) | Boot attestation and device provenance | yes |
| POST | [`/api/v1/custody/witness`](#post-api-v1-custody-witness) | Create a signed witness entry | yes |
| POST | [`/api/v1/custody/sign`](#post-api-v1-custody-sign) | Sign arbitrary data with device key | yes |
| POST | [`/api/v1/custody/verify`](#post-api-v1-custody-verify) | Verify an Ed25519 signature | yes |
| GET | [`/api/v1/custody/proof-stats`](#get-api-v1-custody-proof-stats) | Proof-gated operation statistics (tier counts, cache hits) | yes |
| GET | [`/api/v1/optimize/status`](#get-api-v1-optimize-status) | Background optimizer loop state | yes |
| GET | [`/api/v1/optimize/metrics`](#get-api-v1-optimize-metrics) | Compaction and rebuild statistics | yes |
| POST | [`/api/v1/optimize/trigger`](#post-api-v1-optimize-trigger) | Force an immediate optimization cycle | yes |
| GET | [`/api/v1/boundary`](#get-api-v1-boundary) | Latest boundary report: fragility, min-cut, partitions | yes |
| POST | [`/api/v1/boundary/recompute`](#post-api-v1-boundary-recompute) | Request fresh boundary analysis | yes |
| GET | [`/api/v1/sensor/list`](#get-api-v1-sensor-list) | Active sensor channels and driver info | yes |
| GET | [`/api/v1/sensor/stream`](#get-api-v1-sensor-stream) | Latest raw sensor readings per channel | yes |
| GET | [`/api/v1/sensor/store/status`](#get-api-v1-sensor-store-status) | Sensor embedding store metrics | yes |
| GET | [`/api/v1/sensor/embedding/latest`](#get-api-v1-sensor-embedding-latest) | Latest 45-dim sensor embedding vector | yes |
| GET | [`/api/v1/sensor/embedding/config`](#get-api-v1-sensor-embedding-config) | Embedding pipeline configuration | yes |
| GET | [`/api/v1/sensor/drift/status`](#get-api-v1-sensor-drift-status) | Real-time concept drift detection | yes |
| GET | [`/api/v1/sensor/drift/history`](#get-api-v1-sensor-drift-history) | Recent drift events with timestamps | yes |
| GET | [`/api/v1/sensor/actuators`](#get-api-v1-sensor-actuators) | Available actuator outputs and state | yes |
| GET | [`/api/v1/sensor/reflex/rules`](#get-api-v1-sensor-reflex-rules) | Reflex arc rules: sensor-to-actuator mappings | yes |
| GET | [`/api/v1/sensor/coprocessor/status`](#get-api-v1-sensor-coprocessor-status) | Hyperdimensional coprocessor state | yes |
| GET | [`/api/v1/sensor/gpio/pins`](#get-api-v1-sensor-gpio-pins) | GPIO pin layout and assignments | yes |
| GET | [`/api/v1/sensor/latest/{name}`](#get-api-v1-sensor-latest-name) | Latest reading from a named sensor | yes |
| GET | [`/api/v1/sensor/config`](#get-api-v1-sensor-config) | Full sensor subsystem configuration | yes |
| GET | [`/api/v1/sensor/coprocessor/latest`](#get-api-v1-sensor-coprocessor-latest) | Latest coprocessor reading | yes |
| PUT | [`/api/v1/sensor/embedding/config`](#put-api-v1-sensor-embedding-config) | Update embedding config | no (see reason) |
| PUT | [`/api/v1/sensor/reflex/rules`](#put-api-v1-sensor-reflex-rules) | Update reflex rules | no (see reason) |
| POST | [`/api/v1/sensor/actuator/fire/{n}`](#post-api-v1-sensor-actuator-fire-n) | Fire actuator N | no (see reason) |
| GET | [`/api/v1/coherence/profile`](#get-api-v1-coherence-profile) | Current temporal coherence profile | yes |
| GET | [`/api/v1/coherence/profile/history`](#get-api-v1-coherence-profile-history) | Last 10 temporal profiles (ring buffer) | yes |
| GET | [`/api/v1/coherence/phases`](#get-api-v1-coherence-phases) | Detected phase boundaries with persistence | yes |
| GET | [`/api/v1/coherence/orphans`](#get-api-v1-coherence-orphans) | Vectors with no kNN connections | yes |
| PUT | [`/api/v1/coherence/config`](#put-api-v1-coherence-config) | Update temporal coherence parameters | yes |
| GET | [`/api/v1/thermal/state`](#get-api-v1-thermal-state) | SoC temperature, thermal zone, CPU frequency | yes |
| GET | [`/api/v1/thermal/governor`](#get-api-v1-thermal-governor) | Governor decision: demand level, target, ceiling | yes |
| GET | [`/api/v1/thermal/telemetry`](#get-api-v1-thermal-telemetry) | Per-tick telemetry ring buffer | yes |
| GET | [`/api/v1/thermal/silicon-profile`](#get-api-v1-thermal-silicon-profile) | Per-chip stability test results | yes |
| GET | [`/api/v1/thermal/accuracy`](#get-api-v1-thermal-accuracy) | Boosted vs baseline accuracy comparison | yes |
| GET | [`/api/v1/thermal/dvfs-profile`](#get-api-v1-thermal-dvfs-profile) | Learned DVFS voltage/stability profile | yes |
| GET | [`/api/v1/thermal/turbo`](#get-api-v1-thermal-turbo) | Turbo burst scheduler: active/cooldown/ready | yes |
| GET | [`/api/v1/thermal/coherence`](#get-api-v1-thermal-coherence) | Frequency-phase correlation analysis | yes |
| GET | [`/api/v1/thermal/config`](#get-api-v1-thermal-config) | Current governor configuration | yes |
| GET | [`/api/v1/thermal/stats`](#get-api-v1-thermal-stats) | Session statistics: zone/freq distribution | yes |
| POST | [`/api/v1/thermal/characterize`](#post-api-v1-thermal-characterize) | Run silicon characterization test suite | no (see reason) |
| POST | [`/api/v1/thermal/boost`](#post-api-v1-thermal-boost) | Request a manual turbo burst | yes |
| PUT | [`/api/v1/thermal/config`](#put-api-v1-thermal-config) | Update governor config parameters | yes |
| GET | [`/api/v1/upgrade/status`](#get-api-v1-upgrade-status) | Current firmware version and build target | yes |
| POST | [`/api/v1/upgrade/apply`](#post-api-v1-upgrade-apply) | Upload new binary to replace firmware | no (see reason) |
| GET | [`/api/v1/upgrade/check`](#get-api-v1-upgrade-check) | Check for available firmware updates | yes |
| GET | [`/api/v1/ota/config`](#get-api-v1-ota-config) | Auto-update configuration | yes |
| POST | [`/api/v1/ota/check-now`](#post-api-v1-ota-check-now) | Force an immediate auto-update check | no (see reason) |
| GET | [`/api/v1/ota/log`](#get-api-v1-ota-log) | OTA update history | yes |
| POST | [`/api/v1/ota/config`](#post-api-v1-ota-config) | Change auto-update settings (disable or adjust interval) | yes |
| GET | [`/api/v1/delta/stream`](#get-api-v1-delta-stream) | Recent change events (ingest/delete/compact) | yes |
| GET | [`/api/v1/delta/history`](#get-api-v1-delta-history) | Full delta history since boot | yes |
| GET | [`/api/v1/delivery/image`](#get-api-v1-delivery-image) | Delivery image metadata for export | yes |
| GET | [`/api/v1/profiles`](#get-api-v1-profiles) | Named optimization profiles | yes |
| POST | [`/api/v1/profiles`](#post-api-v1-profiles) | Create a new profile | no (see reason) |
| GET | [`/api/v1/demo/coherence`](#get-api-v1-demo-coherence) | Quick coherence health check | yes |
| POST | [`/api/v1/demo/ingest-sample`](#post-api-v1-demo-ingest-sample) | Ingest 100 random sample vectors | yes |
| GET | [`/api/v1/cognitive/status`](#get-api-v1-cognitive-status) | Epoch, tick count, SCS score, chain validity | yes |
| GET | [`/api/v1/cognitive/snapshot`](#get-api-v1-cognitive-snapshot) | Full container snapshot (graph edges, evidence) | yes |
| GET | [`/api/v1/cognitive/witness`](#get-api-v1-cognitive-witness) | Latest cognitive receipt + chain verification | yes |
| GET | [`/api/v1/cognitive/witness/chain`](#get-api-v1-cognitive-witness-chain) | All retained cognitive receipts | yes |
| POST | [`/api/v1/cognitive/tick`](#post-api-v1-cognitive-tick) | Force immediate cognitive tick | yes |
| GET | [`/api/v1/cognitive/config`](#get-api-v1-cognitive-config) | Current cognitive container configuration | yes |
| PUT | [`/api/v1/cognitive/config`](#put-api-v1-cognitive-config) | Update cognitive container configuration | yes |
| POST | [`/api/v1/store/import`](#post-api-v1-store-import) | Import .rvf file from filesystem path | yes |
| POST | [`/api/v1/store/export`](#post-api-v1-store-export) | Export current store as .rvf file | yes |
| GET | [`/api/v1/store/import/formats`](#get-api-v1-store-import-formats) | Supported import formats and dimension info | yes |
| GET | [`/api/v1/security/status`](#get-api-v1-security-status) | Auth method, protections, witness algorithm, build key | yes |
| GET | [`/api/v1/security/build-key`](#get-api-v1-security-build-key) | Build key configuration and public key hex | yes |
| POST | [`/api/v1/security/build-key`](#post-api-v1-security-build-key) | Provision Ed25519 build key for OTA signing | no (see reason) |
| GET | [`/api/v1/firmware/status`](#get-api-v1-firmware-status) | A/B slot info, boot count, rollback state | yes |
| POST | [`/api/v1/firmware/update`](#post-api-v1-firmware-update) | Ed25519-verified OTA firmware update | no (see reason) |
| GET | [`/api/v1/boot/measurements`](#get-api-v1-boot-measurements) | Measured boot hashes and integrity | yes |
| GET | [`/api/v1/store/sync?since_epoch=N`](#get-api-v1-store-sync-since-epoch-n) | Delta pull — only changes since epoch N | yes |
| POST | [`/api/v1/store/sync`](#post-api-v1-store-sync) | Delta push — ingest vectors and deletions from peer | yes |
| GET | [`/api/v1/swarm/status`](#get-api-v1-swarm-status) | Peer count, discovery state, current epoch | yes |
| GET | [`/api/v1/swarm/peers`](#get-api-v1-swarm-peers) | List known peers | yes |
| GET | [`/api/v1/sync/delta`](#get-api-v1-sync-delta) | ADR-040 delta pull: vectors/deletions since given epoch | yes |
| POST | [`/api/v1/sync/delta`](#post-api-v1-sync-delta) | ADR-040 delta push: send vectors + deletions to peer | yes |
| GET | [`/api/v1/peers`](#get-api-v1-peers) | List known multi-seed peers with last-seen timestamps | yes |
| POST | [`/api/v1/peers/sync`](#post-api-v1-peers-sync) | Push vector sync to a peer seed | yes |
| GET | [`/api/v1/sync/stats`](#get-api-v1-sync-stats) | Delta sync bandwidth metrics (vectors sent/received, bytes) | yes |
| GET | [`/api/v1/cluster/health`](#get-api-v1-cluster-health) | Cluster status: peer count, sync age, discovery state | yes |
| GET | [`/api/v1/wifi/status`](#get-api-v1-wifi-status) | WiFi connection state | yes |
| GET | [`/api/v1/wifi/scan`](#get-api-v1-wifi-scan) | Scan for available networks | yes |
| POST | [`/api/v1/wifi/connect`](#post-api-v1-wifi-connect) | Connect to a WiFi network | no (see reason) |
| POST | [`/api/v1/wifi/disconnect`](#post-api-v1-wifi-disconnect) | Forget/disconnect a saved WiFi network | no (see reason) |
| GET | [`/api/v1/mesh/status`](#get-api-v1-mesh-status) | Overlay status: registration, NAT type, connected peers | yes |
| GET | [`/api/v1/mesh/peers`](#get-api-v1-mesh-peers) | List connected mesh peers with overlay IPs and state | yes |
| GET | [`/api/v1/mesh/security`](#get-api-v1-mesh-security) | Security config, feature flags, and all 7 disable methods | yes |
| POST | [`/api/v1/mesh/disable`](#post-api-v1-mesh-disable) | Disable mesh at runtime (localhost only) | no (see reason) |
| POST | [`/api/v1/mesh/enable`](#post-api-v1-mesh-enable) | Re-enable mesh at runtime (localhost only) | no (see reason) |
| POST | [`/api/v1/mesh/send`](#post-api-v1-mesh-send) | Send message to a remote peer (target + payload) | no (see reason) |
| GET | [`/api/v1/mesh/resolve/{name}`](#get-api-v1-mesh-resolve-name) | Resolve peer hostname to overlay IP | yes |
| GET | [`/api/v1/apps`](#get-api-v1-apps) | List installed cogs with status and PID | yes |
| GET | [`/api/v1/apps/available`](#get-api-v1-apps-available) | Browse 88 cogs from cloud registry | yes |
| POST | [`/api/v1/apps/install`](#post-api-v1-apps-install) | Install a cog from cloud | yes |
| POST | [`/api/v1/apps/{id}/start`](#post-api-v1-apps-id-start) | Start an installed cog | yes |
| POST | [`/api/v1/apps/{id}/stop`](#post-api-v1-apps-id-stop) | Stop a running cog | yes |
| GET | [`/api/v1/apps/{id}/config`](#get-api-v1-apps-id-config) | Read a cog's effective configuration | yes |
| PUT | [`/api/v1/apps/{id}/config`](#put-api-v1-apps-id-config) | Write configuration values for a cog | no (see reason) |
| GET | [`/api/v1/apps/{id}/logs`](#get-api-v1-apps-id-logs) | Recent stdout/stderr lines of a cog | yes |
| POST | [`/api/v1/apps/{id}/console`](#post-api-v1-apps-id-console) | Run an allowed_commands entry on a cog | no (see reason) |
| DELETE | [`/api/v1/apps/{id}`](#delete-api-v1-apps-id) | Remove an installed cog | no (see reason) |
| GET | [`/api/v1/csi/nodes`](#get-api-v1-csi-nodes) | List ESP32 CSI nodes connected to the Seed | yes |
| GET | [`/api/v1/network/status`](#get-api-v1-network-status) | Combined network state: setup AP, USB, WiFi, internet | yes |
| GET | [`/api/v1/network/internet-check`](#get-api-v1-network-internet-check) | Test internet connectivity (DNS + HTTP) | yes |
| GET | [`/api/v1/network/setup-wifi/credentials`](#get-api-v1-network-setup-wifi-credentials) | SSID and password of the Setup WiFi access point | yes |
| POST | [`/api/v1/network/setup-wifi/enable`](#post-api-v1-network-setup-wifi-enable) | Start the Cognitum-Setup-XXXX access point | no (see reason) |
| POST | [`/api/v1/network/setup-wifi/disable`](#post-api-v1-network-setup-wifi-disable) | Stop the Setup access point | no (see reason) |
| GET | [`/api/v1/network/mesh/status`](#get-api-v1-network-mesh-status) | Local WiFi mesh state: auto-mesh, password set, peers | yes |
| GET | [`/api/v1/network/mesh/discover`](#get-api-v1-network-mesh-discover) | Scan WiFi for nearby Seeds with Setup WiFi active | yes |
| POST | [`/api/v1/network/mesh/join`](#post-api-v1-network-mesh-join) | Join another Seed's mesh by SSID | no (see reason) |
| POST | [`/api/v1/network/mesh/auto`](#post-api-v1-network-mesh-auto) | Enable or disable auto-mesh | no (see reason) |
| POST | [`/api/v1/network/mesh/password`](#post-api-v1-network-mesh-password) | Set the fleet (mesh) password | no (see reason) |
| GET | [`/api/v1/framework/settings`](#get-api-v1-framework-settings) | Framework defaults: sensor source, pairing window, auto-update | yes |
| PUT | [`/api/v1/framework/settings`](#put-api-v1-framework-settings) | Save framework defaults | yes |

## System

### GET /api/v1/status

**Device status overview**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.device.status` (auth class `public`)

Returns device ID, uptime, vector count, store size, dimension, witness chain length, and pairing state. This is the primary health-check endpoint.

**Finding:** `epoch` and `witness_chain_length` are different numbers on this device, although the explorer's page header labels the epoch as "Witness chain entries".

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/status'
```

Response: HTTP 200

```json
{
  "deleted_vectors": 0,
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "dimension": 8,
  "epoch": 3651,
  "file_size_bytes": 349683,
  "integrity": {
    "forensic_expected_legacy": null,
    "forensic_expected_sha256": null,
    "forensic_hex_dump": null,
    "forensic_stored_witness": null,
    "on_disk_file_size_bytes": 588962,
    "truncated_at_entry": null,
    "truncated_at_offset": null,
    "truncation_reason": null,
    "writes_gated": false,
    "zero_hash_repairs": 0
  },
  "paired": true,
  "roles": [
    "custody",
    "optimizer",
    "delivery"
  ],
  "total_vectors": 1753,
  "uptime_secs": 1953,
  "witness_chain_length": 1758
}
```

### GET /api/v1/identity

**Device UUID, public key, firmware version**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.device.identity` (auth class `paired`)

Returns the device's unique identity: UUID, Ed25519 public key (hex), current epoch, firmware version, and vector dimension. Used for pairing verification and attestation.

**Finding:** The `public_key` here (PEM) decodes to `92e26622...00f5`. The custody endpoints report a different Ed25519 key (`5d92072a...c396`). So the device exposes two distinct public keys; use the one from `/custody/sign` or `/custody/attestation` to check custody signatures.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/identity'
```

Response: HTTP 200

```json
{
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "dimension": 8,
  "epoch": 3651,
  "firmware_version": "0.22.5",
  "public_key": "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAkuJmIsZOHg9rUdntYTuSeM8K+LAw5DY6hQ2B0mLxAPU=\n-----END PUBLIC KEY-----"
}
```

## Pairing

*Explorer heading: Pairing - Required for write operations*

### GET /api/v1/pair/status

**Check if device is paired and window state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.pair.status` (auth class `paired`)

Returns whether the device is currently paired, whether the pairing window is open, and how many seconds remain. Open a window via POST /pair/window (below) or press the physical button.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/pair/status'
```

Response: HTTP 200

```json
{
  "client_count": 4,
  "paired": true,
  "pairing_window_open": false,
  "window_remaining_secs": 0
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/pair/status'
```

Response: HTTP 200

```json
{
  "client_count": 4,
  "paired": true,
  "pairing_window_open": false,
  "window_remaining_secs": 0
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/pair/status'
```

Response: HTTP 200

```json
{
  "client_count": 4,
  "paired": true,
  "pairing_window_open": true,
  "window_remaining_secs": 30
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/pair/status'
```

Response: HTTP 200

```json
{
  "client_count": 5,
  "paired": true,
  "pairing_window_open": true,
  "window_remaining_secs": 30
}
```

### POST /api/v1/pair/window

**Open 30-second pairing window (step 1 of 2)**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.pair.window` (auth class `dangerous`)

Opens a 30-second pairing window — the explicit consent step. Accessible from USB (169.254.x.x), localhost, or Setup WiFi AP (192.168.4.x). After this returns window_open:true, click Send on POST /pair (below) within 30s to complete pairing.

**Finding:** The window is 30 seconds. The framework setting `pair_window` reads `5m`, which does not match the observed `window_secs: 30`.

**Captured on this device:**

Request (open 30s window from USB):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair/window
```

Response: HTTP 200

```json
{
  "expires_at": 1778830423,
  "window_open": true,
  "window_secs": 30
}
```

### POST /api/v1/pair

**Pair this client to the device (step 2 of 2)**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.pair.initiate` (auth class `dangerous`)

Pairs your client with the Seed and returns a bearer token. Requires the pairing window to be open — click Send on POST /pair/window (above) first, then click this within 30 seconds. Send client_name to identify this client.

**Request:** JSON body. `client_name` (string): a label for this client. Returns the bearer token once.

Example body from the explorer:

```json
{"client_name":"api-explorer"}
```

**Finding:** Returns HTTP 201. Outside the window it returns 403. The token is shown once.

**Captured on this device:**

Request (pair with window closed):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"client_name": "claude-docs"}'
```

Response: HTTP 403

```json
{
  "error": "pairing window closed — open with POST /pair/window from USB first"
}
```

Request (pair inside window):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"client_name": "claude-docs"}'
```

Response: HTTP 201

```json
{
  "client_name": "claude-docs",
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "paired": true,
  "token": "<redacted>"
}
```

### GET /api/v1/pair/clients

**List paired clients (name, created_at, last_seen)**

- Documented in: User Guide
- Auth: MCP tool `seed.pair.clients` (auth class `paired`)

**Finding:** Three entries share the name `guide-user` (created by the guide's Pair button). Names are not unique.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/pair/clients'
```

Response: HTTP 200

```json
{
  "clients": [
    {
      "client_name": "guide-user",
      "created_at": 1778771630,
      "last_seen": 1778771630
    },
    {
      "client_name": "guide-user",
      "created_at": 1778771842,
      "last_seen": 1778771842
    },
    {
      "client_name": "guide-user",
      "created_at": 1778805416,
      "last_seen": 1778805416
    },
    {
      "client_name": "api-doc-test",
      "created_at": 1778829954,
      "last_seen": 1778829954
    }
  ],
  "count": 4
}
```

### DELETE /api/v1/pair/{client_name}

**Unpair a client (self-unpair, requires bearer token)**

- Documented in: User Guide
- Auth: not stated

**Request:** Path parameter `client_name`. Requires `Authorization: Bearer <token>` even over USB.

**Finding:** This is the one endpoint that demanded a token over USB: without it the device answered 401.

**Captured on this device:**

Request (unpair WITHOUT token over USB):

```bash
curl -sk -X DELETE https://169.254.42.1:8443/api/v1/pair/claude-docs
```

Response: HTTP 401

```json
{
  "error": "Bearer token required to unpair"
}
```

Request (self-unpair with token):

```bash
curl -sk -X DELETE https://169.254.42.1:8443/api/v1/pair/claude-docs \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "client_name": "claude-docs",
  "remaining_clients": 4,
  "unpaired": true
}
```

## Vector Store

*Explorer heading: Vector Store - RVF-compatible vector storage*

### GET /api/v1/store/status

**Store statistics: vector count, size, epoch**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.status` (auth class `paired`)

Returns total vectors (live + deleted), file size on disk, current epoch, dimension, and witness chain length. The epoch increments on every write operation.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/status'
```

Response: HTTP 200

```json
{
  "total_vectors": 1753,
  "deleted_vectors": 0,
  "file_size_bytes": 349683,
  "dimension": 8,
  "witness_chain_length": 1758,
  "epoch": 3651,
  "profile_id": 0,
  "dead_space_ratio": 0.0,
  "zero_hash_repairs": 0,
  "truncated_at_entry": null,
  "truncated_at_offset": null,
  "truncation_reason": null,
  "on_disk_file_size_bytes": 588962,
  "writes_gated": false,
  "forensic_hex_dump": null,
  "forensic_stored_witness": null,
  "forensic_expected_sha256": null,
  "forensic_expected_legacy": null
}
```

### POST /api/v1/store/ingest

**Write vectors to the store**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.ingest` (auth class `privileged`)

Append vectors to the RVF store. Each entry is [id, [f32...]] where id is a u64 and the array must match the store dimension (default 8). Duplicate IDs overwrite. Triggers a witness chain entry and increments the epoch.

**Request:** JSON body. `vectors`: array of `[id, [f32, ...]]` pairs; `id` is a u64, and `0` means "derive the ID from the content hash". The inner array length must equal the store dimension (8 on this device). Optional `dedup` (bool): content-hash deduplication.

Example body from the explorer:

```json
{"vectors":[[9999,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}
```

**Finding:** Over USB this succeeded without a token. The response always reported `"verified": false`, and the dimension error mentions a "stub verifier", so proof verification is not active on this firmware. Two identical vectors sent with `id: 0` and `dedup: true` were stored as one content-hash ID, yet the response reported `count: 2, deduped: 0`.

**Captured on this device:**

Request (ingest WITHOUT token over USB (trust bypass check)):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [[990001, [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88]]]}'
```

Response: HTTP 200

```json
{
  "accepted": true,
  "count": 1,
  "new_epoch": 3652,
  "rejected": 0,
  "verified": false,
  "witness_head": "6afe221c6914bc488304fffdb3215c12f8d53055e2c50879d6568ac581a19866"
}
```

Request (ingest with token):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [[990002, [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2]]]}'
```

Response: HTTP 200

```json
{
  "accepted": true,
  "count": 1,
  "new_epoch": 3653,
  "rejected": 0,
  "verified": false,
  "witness_head": "071ae45cd052e5737042d54bcbb723ec10421457c541bab17ad32b261d0dbc46"
}
```

Request (id 0 = content-hash id, dedup):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [[0, [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.25]], [0, [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.25]]], "dedup": true}'
```

Response: HTTP 200

```json
{
  "accepted": true,
  "count": 2,
  "deduped": 0,
  "mode": "content_hash",
  "new_epoch": 3654,
  "rejected": 0,
  "verified": false,
  "witness_head": "b1c1288eade2153f707cd88894ab110ada0f5aef08b2e0eb8fd5f468fc6e78ad"
}
```

Request (dimension mismatch):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [[990003, [0.1, 0.2, 0.3]]]}'
```

Response: HTTP 400

```json
{
  "error": "proof verification failed: dimension mismatch for vector 990003: expected 8, got 3 (stub verifier)"
}
```

Request (revoked token, empty ingest over USB):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"vectors": []}'
```

Response: HTTP 200

```json
{
  "accepted": true,
  "count": 0,
  "new_epoch": 3665,
  "rejected": 0,
  "verified": false,
  "witness_head": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e"
}
```

Request (after a restart, while the store was in truncated state):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [[990010, [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]]]}'
```

Response: HTTP 500

```json
{
  "error": "store is in truncated state (corrupt entry id=10302729586686596762, offset=48, reason: witness chain corrupted at entry id=10302729586686596762; truncated here to allow agent to boot. Writes are gated until operator confirms via POST /api/v1/store/truncate-confirm. To preserve evidence: back up /var/lib/cognitum/rvf-store/memopt.rvf before confirming.); POST /api/v1/store/truncate-confirm to resume writes and discard the corrupt tail"
}
```

### POST /api/v1/store/query

**k-nearest-neighbor similarity search**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.query` (auth class `paired`)

Find the k most similar vectors using cosine similarity. Returns ranked results with IDs, distances, and the query vector. Uses BinaryHeap with O(n log k) complexity and pre-computed L2 norms for fast dot-product scoring.

**Request:** JSON body. `vector` (array of f32, required, length = store dimension), `k` (integer), optional `metric`: `"cosine"` (default), `"l2"` or `"dot"`, optional `filter`: an **array** of `{"field_id": <int>, "op": "eq", "value": {"String": "..."}}` objects. The typed `value` must be one of `U64`, `I64`, `F64`, `String`, `Bytes`.

Example body from the explorer:

```json
{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5}
```

**Finding:** The User Guide's filter example (`"filter": {"field_id":0,"op":"eq","value":"sensor"}`) is rejected with 400. The form that works is an array with a typed value, shown below. Results are sorted by ascending `distance`; for `dot` the distance is the negated dot product.

**Captured on this device:**

Request (cosine default):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3}'
```

Response: HTTP 200

```json
{
  "filtered": false,
  "k": 3,
  "metric": "cosine",
  "results": [
    {
      "distance": 0.4011802077293396,
      "id": 45073,
      "metadata": []
    },
    {
      "distance": 0.40772736072540283,
      "id": 45009,
      "metadata": []
    },
    {
      "distance": 0.4571344256401062,
      "id": 45092,
      "metadata": []
    }
  ],
  "total_searched": 1753
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 2, "metric": "l2"}'
```

Response: HTTP 200

```json
{
  "filtered": false,
  "k": 2,
  "metric": "l2",
  "results": [
    {
      "distance": 1.3921689987182617,
      "id": 45073,
      "metadata": []
    },
    {
      "distance": 1.4261542558670044,
      "id": 45092,
      "metadata": []
    }
  ],
  "total_searched": 1753
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 2, "metric": "dot"}'
```

Response: HTTP 200

```json
{
  "filtered": false,
  "k": 2,
  "metric": "dot",
  "results": [
    {
      "distance": -1.712497591972351,
      "id": 45009,
      "metadata": []
    },
    {
      "distance": -1.5061089992523193,
      "id": 45032,
      "metadata": []
    }
  ],
  "total_searched": 1753
}
```

Request (metadata filter):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 2, "metric": "l2", "filter": {"field_id": 0, "op": "eq", "value": "sensor"}}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: invalid type: map, expected a sequence at line 1 column 95"
}
```

Request (wrong dimension):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.1, 0.2], "k": 2}'
```

Response: HTTP 400

```json
{
  "error": "query dim mismatch: expected 8, got 2"
}
```

Request (malformed JSON):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{not json'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: key must be a string at line 1 column 2"
}
```

Request (missing vector):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"k": 2}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: missing field `vector` at line 1 column 8"
}
```

Request (filter on label just set):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3, "filter": {"field_id": 0, "op": "eq", "value": "docs-test-label"}}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: invalid type: map, expected a sequence at line 1 column 79"
}
```

Request (filter as array of objects):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3, "filter": [{"field_id": 0, "op": "eq", "value": "docs-test-label"}]}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: unknown variant `docs-test-label`, expected one of `U64`, `I64`, `F64`, `String`, `Bytes` at line 1 column 134"
}
```

Request (filter array, typed value):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3, "filter": [{"field_id": 0, "op": "eq", "value": {"String": "docs-test-label"}}]}'
```

Response: HTTP 200

```json
{
  "filtered": true,
  "k": 3,
  "metric": "cosine",
  "results": [
    {
      "distance": 5.960464477539063e-08,
      "id": 990001,
      "metadata": [
        {
          "field_id": 0,
          "value": {
            "String": "docs-test-label"
          }
        }
      ]
    }
  ],
  "total_searched": 1756
}
```

Request (filter as tuple):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3, "filter": [[0, "eq", "docs-test-label"]]}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: unknown variant `docs-test-label`, expected one of `U64`, `I64`, `F64`, `String`, `Bytes` at line 1 column 107"
}
```

Request (filter flat):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector": [0.11, 0.22, 0.33, 0.44, 0.55, 0.66, 0.77, 0.88], "k": 3, "filter": [0, "docs-test-label"]}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: invalid type: integer `0`, expected struct MetadataFilter at line 1 column 81"
}
```

### POST /api/v1/store/delete

**Soft-delete vectors by ID**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.delete` (auth class `privileged`)

Mark vectors as deleted by ID. Deleted vectors are excluded from queries but remain on disk until compaction. Increments epoch and adds a witness entry.

**Request:** JSON body. `ids`: array of u64 vector IDs.

Example body from the explorer:

```json
{"ids":[0]}
```

**Finding:** Deleting an ID that does not exist still returns `deleted: 1` and adds that ID to the tombstone list.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/delete \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ids": [990001]}'
```

Response: HTTP 200

```json
{
  "deleted": 1,
  "epoch": 3658
}
```

Request (nonexistent id):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/delete \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ids": [123456789]}'
```

Response: HTTP 200

```json
{
  "deleted": 1,
  "epoch": 3660
}
```

Request (cleanup: remove the 100 demo vectors added by this test):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/delete \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ids": [3671000, 3671001, 3671002, 3671003, 3671004, 3671005, 3671006, 3671007, 3671008, 3671009, 3671010, 3671011, 3671012, 3671013, 3671014, 3671015, 3671016, 3671017, 3671018, 3671019, 3671020, 3671021, 3671022, 3671023, 3671024, 3671025, 3671026, 3671027, 3671028, 3671029, 3671030, 3671031, 3671032, 3671033, 3671034, 3671035, 3671036, 3671037, 3671038, 3671039, 3671040, 3671041, 3671042, 3671 ...(shortened)'
```

Response: HTTP 200

```json
{
  "deleted": 100,
  "epoch": 3663
}
```

### GET /api/v1/store/sync

**Pull all live vectors for replication**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.sync_pull` (auth class `paired`)

Returns all live (non-deleted) vectors with their IDs and data. Used for seed-to-host replication. Response includes the current epoch for conflict detection.

**Finding:** Returns every live vector as JSON (110 KB for 1,753 vectors). On this device 1,653 of them are all-zero entries. `/sync/delta` shows these carry metadata `cognitive:epoch=...,hash=...`: they are bookkeeping entries written by the cognitive container, not sensor data.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/sync'
```

Response: HTTP 200

```json
{"current_epoch": 3651, "deletions": [], "from_epoch": 0, "is_delta": false, "vectors": [[10302729586686596762, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [7540844832768980995, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [5174041243913606634, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [13369986027244042128, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [5120262281838740485, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [15652949499162880814, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [8683074343181903052, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [9675220735995603636, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [6998590425375275828, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [655095237669157696, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [5964054029187507798, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [247719551442631501, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [13740058040112516508, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [6197540522808037020, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [15441307385178777565, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [13884397112134665272, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [1680541339119746596, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [8779597298335002000, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [16766211170937704211, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [11131613818637761845, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [12234788047451802710, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]], [8969122991302091216, [0.0, 0.0, 0.0, 0
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/store_sync.body`.

### GET /api/v1/store/vectors/{id}

**Get single vector by ID**

- Documented in: API Explorer
- Auth: none

O(1) lookup of a single vector by its u64 ID. Returns the vector data, metadata, slot position, and deletion status. Returns 404 if ID not found.

**Request:** Path parameter `id`: u64 vector ID.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/vectors/45000'
```

Response: HTTP 200

```json
{
  "id": 45000,
  "vector": [
    0.22996902,
    -0.7785702,
    -0.949306,
    0.12261462,
    -0.58593845,
    0.6666026,
    0.6624737,
    0.6741307
  ],
  "metadata": [],
  "slot": 35,
  "deleted": false
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/vectors/1'
```

Response: HTTP 404

```json
{
  "error": "vector 1 not found"
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/vectors/990001'
```

Response: HTTP 200

```json
{
  "id": 990001,
  "vector": [
    0.11,
    0.22,
    0.33,
    0.44,
    0.55,
    0.66,
    0.77,
    0.88
  ],
  "metadata": [],
  "slot": 1753,
  "deleted": false
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/vectors/990001'
```

Response: HTTP 200

```json
{
  "id": 990001,
  "vector": [
    0.11,
    0.22,
    0.33,
    0.44,
    0.55,
    0.66,
    0.77,
    0.88
  ],
  "metadata": [
    {
      "field_id": 0,
      "value": {
        "String": "docs-test-label"
      }
    }
  ],
  "slot": 1753,
  "deleted": false
}
```

Request (after soft delete):

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/vectors/990001'
```

Response: HTTP 200

```json
{
  "id": 990001,
  "vector": [
    0.11,
    0.22,
    0.33,
    0.44,
    0.55,
    0.66,
    0.77,
    0.88
  ],
  "metadata": [
    {
      "field_id": 0,
      "value": {
        "String": "docs-test-label"
      }
    }
  ],
  "slot": 1753,
  "deleted": true
}
```

### PUT /api/v1/store/vectors/{id}/metadata

**Update metadata without re-ingest**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication)

Update metadata for an existing vector without re-ingesting the vector data. Appends a META_ONLY entry to the RVF file. Requires pairing.

**Request:** Path parameter `id`. JSON body. `metadata`: array of `{"field_id": <int>, "value": {"String"|"U64"|"I64"|"F64"|"Bytes": ...}}`.

Example body from the explorer:

```json
{"metadata":[{"field_id":0,"value":{"String":"my-label"}}]}
```

**Captured on this device:**

Request:

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/store/vectors/990001/metadata \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"metadata": [{"field_id": 0, "value": {"String": "docs-test-label"}}]}'
```

Response: HTTP 200

```json
{
  "id": 990001,
  "new_epoch": 3655,
  "updated": true,
  "witness_head": "8adaca1528983867696c3685379f893433959445daf7b0f85804e77ee617c318"
}
```

### POST /api/v1/store/compact

**Trigger manual compaction**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.compact` (auth class `privileged`)

Triggers immediate compaction: rewrites the RVF file excluding deleted vectors. Returns bytes reclaimed, vectors surviving, and new epoch. Runs synchronously (< 5s for 20k vectors).

**Finding:** **Warning: compaction was followed by loss of the whole store on the next restart.** After the compactions run on 2026-10-06, the Seed was power-cycled. On boot it reported `witness chain corrupted` at the first entry, truncated the store to 0 vectors and blocked all writes (HTTP 500) until `POST /store/truncate-confirm`. The stored head hash was exactly the one returned by the last compaction, and live verification had passed right after it, so the on-disk file written by compaction appears not to replay correctly on firmware 0.22.5. An unclean power-off cannot be ruled out as a contributor. Avoid compaction on a store whose contents matter until this is understood, and export first (`GET /store/sync`). After compaction `witness_chain_length` dropped to the live vector count (1775 to 1754), so compaction rewrites the chain rather than only appending to it.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/compact \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "epoch": 3661,
  "reclaimed_bytes": 2936,
  "vectors_compacted": 1754,
  "witness_head": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e"
}
```

Request (cleanup):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/compact \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "epoch": 3664,
  "reclaimed_bytes": 12981,
  "vectors_compacted": 1754,
  "witness_head": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e"
}
```

### GET /api/v1/store/deleted

**List tombstoned vector IDs**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.deleted` (auth class `paired`)

Returns the set of soft-deleted vector IDs that have not yet been compacted. Useful for sync clients to detect deletions.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/deleted'
```

Response: HTTP 200

```json
{
  "count": 0,
  "deleted_ids": [],
  "epoch": 3651
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/deleted'
```

Response: HTTP 200

```json
{
  "count": 1,
  "deleted_ids": [
    990001
  ],
  "epoch": 3658
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/deleted'
```

Response: HTTP 200

```json
{
  "count": 4,
  "deleted_ids": [
    2112017569995710505,
    990002,
    990001,
    123456789
  ],
  "epoch": 3660
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/deleted'
```

Response: HTTP 200

```json
{
  "count": 0,
  "deleted_ids": [],
  "epoch": 3661
}
```

### GET /api/v1/store/graph/stats

**kNN graph health metrics**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.graph_stats` (auth class `paired`)

Returns kNN graph statistics: node count, edge count, average degree, orphan/boundary/core classification, mean max similarity, and pending inserts.

**Finding:** `orphan_count` 1653 matches the all-zero bookkeeping vectors; only the 100 demo vectors form a graph.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/graph/stats'
```

Response: HTTP 200

```json
{
  "nodes": 1755,
  "total_edges": 800,
  "avg_degree": 0.91168094,
  "orphan_count": 1653,
  "dirty_count": 0,
  "pending_inserts": 0,
  "mean_max_sim": -0.9049593,
  "core_count": 100,
  "boundary_count": 0
}
```

### GET /api/v1/store/graph/neighbors/{id}

**kNN neighbors of a specific vector**

- Documented in: API Explorer
- Auth: none

Returns the k=16 nearest neighbors of a vector from the kNN graph. Each neighbor includes its ID and quantized similarity score.

**Request:** Path parameter `id`: u64 vector ID.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/graph/neighbors/45000'
```

Response: HTTP 200

```json
{
  "degree": 16,
  "id": 45000,
  "neighbors": [
    {
      "id": 45074,
      "similarity": 0.7401574850082397
    },
    {
      "id": 45020,
      "similarity": 0.7165354490280151
    },
    {
      "id": 45027,
      "similarity": 0.6850393414497375
    },
    {
      "id": 45007,
      "similarity": 0.6692913174629211
    },
    {
      "id": 45062,
      "similarity": 0.6377952694892883
    },
    {
      "id": 45067,
      "similarity": 0.5826771855354309
    },
    {
      "id": 45018,
      "similarity": 0.5748031735420227
    },
    {
      "id": 45002,
      "similarity": 0.5669291615486145
    },
    {
      "id": 45013,
      "similarity": 0.5511810779571533
    },
    {
      "id": 45092,
      "similarity": 0.4645669162273407
    },
    {
      "id": 45004,
      "similarity": 0.4251968562602997
    },
    {
      "id": 45034,
      "similarity": 0.4173228442668915
    },
    {
      "id": 45059,
      "similarity": 0.4094488322734833
    },
    {
      "id": 45035,
      "similarity": 0.4015747904777527
    },
    {
      "id": 45046,
      "similarity": 0.4015747904777527
    },
    {
      "id": 45009,
      "similarity": 0.4015747904777527
    }
  ]
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/graph/neighbors/1'
```

Response: HTTP 404

```json
{
  "error": "vector 1 not found or deleted"
}
```

### DELETE /api/v1/store/vectors

**Batch delete (alias of POST /store/delete)**

- Documented in: User Guide
- Auth: not stated

**Request:** JSON body. `ids`: array of u64 vector IDs (same as POST /store/delete).

**Captured on this device:**

Request (DELETE alias):

```bash
curl -sk -X DELETE https://169.254.42.1:8443/api/v1/store/vectors \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ids": [990002, 2112017569995710505]}'
```

Response: HTTP 200

```json
{
  "deleted": 2,
  "epoch": 3659
}
```

### POST /api/v1/store/truncate-confirm

**Confirm a boot-time truncation and re-enable writes (discards the corrupt data)**

- Documented in: Device error message
- Auth: not stated

**Finding:** Not listed in the explorer, the guide or the MCP index; the device names it in its own error message. Needed after the incident described under `POST /store/compact`. After confirming, `/witness/verify` failed on the first new entry until `POST /store/compact` was run once; after that, verification passed and stayed passing.

**Captured on this device:**

Request (confirm truncation, re-enable writes):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/truncate-confirm
```

Response: HTTP 200

```json
{
  "message": "truncation confirmed — writes re-enabled; corrupt tail will be overwritten on next append",
  "status": "ok"
}
```

## Witness Chain

*Explorer heading: Witness Chain - Tamper-evident provenance log*

### GET /api/v1/witness/chain

**View the witness hash chain**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.witness.chain` (auth class `paired`)

Returns the append-only witness hash chain. Each entry links to the previous via SHA-256, creating a tamper-evident log of all write operations (ingest, delete, compact).

**Finding:** Returns only the head hash and depth, not the entries.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/witness/chain'
```

Response: HTTP 200

```json
{
  "depth": 1758,
  "epoch": 3651,
  "head_hash": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9"
}
```

### POST /api/v1/witness/verify

**Verify chain integrity end-to-end**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.witness.verify` (auth class `paired`)

Walks the entire witness chain and verifies every hash link. Returns valid: true if the chain is intact, or the index of the first broken link.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Response: HTTP 200

```json
{
  "algorithm": "sha256",
  "chain_length": 1775,
  "head_hash": "8b1a4e12affb66efb2e7f461138bf81e847f7682b009488baf1b4f7c6cbe1914",
  "note": "full SHA-256 chain replay verified",
  "replayed_head": "8b1a4e12affb66efb2e7f461138bf81e847f7682b009488baf1b4f7c6cbe1914",
  "verified": true
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Response: HTTP 200

```json
{
  "algorithm": "sha256",
  "chain_length": 1754,
  "head_hash": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e",
  "note": "full SHA-256 chain replay verified",
  "replayed_head": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e",
  "verified": true
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Response: HTTP 200

```json
{
  "algorithm": "sha256",
  "chain_length": 1754,
  "head_hash": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e",
  "note": "full SHA-256 chain replay verified",
  "replayed_head": "8a6d2b3c62f0d77378d6fe954d6df4bf3d2519c5a010e45a177cee3d2b7dbb5e",
  "verified": true
}
```

Request (after truncate-confirm and one ingest: verification fails until the store is compacted):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Response: HTTP 200

```json
{
  "algorithm": "sha256",
  "chain_length": 3,
  "error": "witness chain broken at entry 0 (id=990010): stored=08d0fb09692f85455d1003832d2fe2ea32ebc54bc1b656c4e418001305b5c569 expected_sha256=1b8f5b326b093deae0c7d1b989dd17ebab92533d618a842fe9e98e12912ef7c6 expected_legacy=bacfa36411205c3bbbfad264633b25ee0a4bf3e8bd11e31d9f4220daab226861",
  "head_hash": "3f13d07ec2b953023bf2d832c9aa7b64a38d9808ca8365fcc80b2b0c3bdd0d9e",
  "verified": false
}
```

## Custody

*Explorer heading: Custody - Ed25519 signing and attestation*

### GET /api/v1/custody/epoch

**Current custody epoch counter**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.custody.epoch` (auth class `paired`)

Returns the monotonic epoch counter. The epoch increments on every write operation and is included in witness entries for ordering.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/custody/epoch'
```

Response: HTTP 200

```json
{
  "epoch": 3651,
  "witness_head": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9"
}
```

### GET /api/v1/custody/attestation

**Boot attestation and device provenance**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.custody.attestation` (auth class `paired`)

Returns the boot attestation chain: device ID, public key, boot timestamp, firmware version, and a signed attestation proving the device booted with its identity key.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/custody/attestation'
```

Response: HTTP 200

```json
{
  "algorithm": "Ed25519",
  "attestation": {
    "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
    "epoch": 3651,
    "proof_verification": {
      "cache_hit_rate_bps": 0,
      "enabled": false,
      "errors": 0,
      "proofs_constructed": 68,
      "proofs_verified": 68,
      "reduction_steps": 0
    },
    "timestamp": 1778830162,
    "total_vectors": 1753,
    "witness_head": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9"
  },
  "public_key": "5d92072a9222d5e464c69e48f3951f59b4bbb20b98c89ff8b44d093f4ef0c396",
  "signature": "c056dbdee941e9f22005768a82cfdd2c4b35d4e94a04c54479f0353e3e2dad2cb7b408340c68889a17115b5f07f1d35e37920d321202fe09bc49c9ffdda7480b"
}
```

### POST /api/v1/custody/witness

**Create a signed witness entry**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.custody.witness` (auth class `privileged`)

Appends a new entry to the witness chain. The entry is hashed with the previous chain head, creating a tamper-evident link. Use event to describe the witnessed action.

**Request:** JSON body. `payload` (string). The explorer's example body uses `event`, which this firmware rejects.

Example body from the explorer:

```json
{"event":"manual-witness"}
```

**Finding:** Body field is `payload`, not `event`.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/witness \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"event": "docs-test-witness"}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: missing field `payload` at line 1 column 30"
}
```

Request (payload field (explorer example uses event)):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/witness \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"payload": "docs-test-witness"}'
```

Response: HTTP 200

```json
{
  "epoch": 3656,
  "payload_hash": "464e500763f9c006181696942a635586d2ee7bd47a1b8fa61806486a6260bc67",
  "verified": false,
  "witness_head": "bf58622ec08f03a1b025b16d3d9ded36ed3319e99833f77d27d6d55efca0ee63",
  "witness_id": 8227846652485493709
}
```

### POST /api/v1/custody/sign

**Sign arbitrary data with device key**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.custody.sign` (auth class `privileged`)

Signs the provided data using the device's Ed25519 private key. Returns the hex-encoded signature. Verify with /custody/verify using the device's public key from /identity.

**Request:** JSON body. `data` (string) to sign.

Example body from the explorer:

```json
{"data":"test data"}
```

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/sign \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"data": "test data"}'
```

Response: HTTP 200

```json
{
  "algorithm": "Ed25519",
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "public_key": "5d92072a9222d5e464c69e48f3951f59b4bbb20b98c89ff8b44d093f4ef0c396",
  "signature": "53d03eedd3163a23098419d957b964a60520e440ccf4a952e5b56ae97fff6fbac0acffe735fc4b2b722bc11441fceb824668c69ff197b2f492507ef2bf58da01"
}
```

### POST /api/v1/custody/verify

**Verify an Ed25519 signature**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.custody.verify` (auth class `paired`)

Verifies that the given signature matches the data using the device's public key. Returns valid: true/false. Use a signature obtained from /custody/sign.

**Request:** JSON body. `data` (string), `signature` (128 hex characters). The guide says an optional public key can be passed; the field name is not documented.

Example body from the explorer:

```json
{"data":"test data","signature":"..."}
```

**Captured on this device:**

Request (valid signature):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/verify \
  -H 'Content-Type: application/json' \
  -d '{"data": "test data", "signature": "53d03eedd3163a23098419d957b964a60520e440ccf4a952e5b56ae97fff6fbac0acffe735fc4b2b722bc11441fceb824668c69ff197b2f492507ef2bf58da01"}'
```

Response: HTTP 200

```json
{
  "algorithm": "Ed25519",
  "valid": true
}
```

Request (wrong data):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/verify \
  -H 'Content-Type: application/json' \
  -d '{"data": "tampered", "signature": "53d03eedd3163a23098419d957b964a60520e440ccf4a952e5b56ae97fff6fbac0acffe735fc4b2b722bc11441fceb824668c69ff197b2f492507ef2bf58da01"}'
```

Response: HTTP 200

```json
{
  "algorithm": "Ed25519",
  "valid": false
}
```

Request (malformed signature):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/verify \
  -H 'Content-Type: application/json' \
  -d '{"data": "test data", "signature": "00"}'
```

Response: HTTP 400

```json
{
  "error": "signature must be 128 hex chars (64 bytes Ed25519)"
}
```

### GET /api/v1/custody/proof-stats

**Proof-gated operation statistics (tier counts, cache hits)**

- Documented in: User Guide
- Auth: MCP tool `seed.custody.proof_stats` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/custody/proof-stats'
```

Response: HTTP 200

```json
{
  "algorithm": "Ed25519",
  "proof_stats": {
    "cache_hit_rate_bps": 0,
    "cache_hits": 0,
    "cache_misses": 0,
    "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
    "proofs_constructed": 73,
    "proofs_verified": 73,
    "timestamp": 1778830303,
    "total_reduction_steps": 0,
    "verification_errors": 0,
    "verified_proofs_enabled": false
  },
  "public_key": "5d92072a9222d5e464c69e48f3951f59b4bbb20b98c89ff8b44d093f4ef0c396",
  "signature": "3bf0f07807bffa9ff0daa983ddd621539c0262f9918e8d7a5a08015f32ea66153707952be6b22c6915d29f3ddf4a4314ad101a9e493556c4e3a28a160c1cd00b"
}
```

## Optimizer

*Explorer heading: Optimizer - Background compaction and kNN rebuild*

### GET /api/v1/optimize/status

**Background optimizer loop state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.optimize.status` (auth class `paired`)

Returns the optimizer's current state: last run timestamp, total optimizations performed, whether a run is in progress, and store metrics. The optimizer runs every 10s in the background, performing compaction and kNN graph rebuilds when changes are detected.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/optimize/status'
```

Response: HTTP 200

```json
{
  "compaction_threshold": 0.2,
  "dead_space_ratio": 0.0,
  "last_optimization_secs_ago": 0,
  "next_scheduled_in_secs": 3600,
  "optimization_interval_secs": 3600,
  "total_optimizations": 0
}
```

### GET /api/v1/optimize/metrics

**Compaction and rebuild statistics**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.optimize.metrics` (auth class `paired`)

Detailed metrics from the last optimization cycle: vectors compacted, bytes reclaimed, kNN graph nodes rebuilt, total run time, and cumulative statistics.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/optimize/metrics'
```

Response: HTTP 200

```json
{
  "dead_space_ratio": 0.0,
  "deleted_vectors": 0,
  "dimension": 8,
  "epoch": 3651,
  "file_size_bytes": 349683,
  "total_optimizations": 0,
  "total_vectors": 1753,
  "witness_chain_length": 1758
}
```

### POST /api/v1/optimize/trigger

**Force an immediate optimization cycle**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.optimize.trigger` (auth class `privileged`)

Requests an immediate optimization run (compaction + kNN rebuild) outside the normal 10s schedule. Useful after bulk ingestion or deletion. The run happens asynchronously.

**Finding:** The explorer text says the optimizer runs on a 10 s schedule; `/optimize/status` on this device reports `optimization_interval_secs: 3600`. With nothing to compact it answers `triggered: false`.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/optimize/trigger \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "reason": "no dead space to compact",
  "triggered": false
}
```

## Boundary Analysis

*Explorer heading: Boundary Analysis - Structural fragility via Stoer-Wagner min-cut*

### GET /api/v1/boundary

**Latest boundary report: fragility, min-cut, partitions**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.boundary.get` (auth class `paired`)

Returns the structural fragility analysis of the vector store's kNN graph. Includes fragility score (0.0=solid, 1.0=fragile), min-cut value, partition sizes, and SHA-256 boundary hash. Fragility drives the thermal governor's demand level for DVFS decisions.

**Finding:** `partitions` is a list of `[vector_id, side]` pairs.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/boundary'
```

Response: HTTP 200

```json
{"boundary_edge_count": 0, "coherence_trend": 0.0, "compute_ms": 17, "computed_at": 1778830159, "cut_value": 0.0, "epoch": 3651, "fragility": 0.0, "knn_nodes": 1755, "latest_phase_confidence": null, "nodes_analyzed": 101, "partitions": [[18446744073709551615, 1], [45000, 0], [45001, 0], [45002, 0], [45003, 0], [45004, 0], [45005, 0], [45006, 0], [45007, 0], [45008, 0], [45009, 0], [45010, 0], [45011, 0], [45012, 0], [45013, 0], [45014, 0], [45015, 0], [45016, 0], [45017, 0], [45018, 0], [45019, 0], [45020, 0], [45021, 0], [45022, 0], [45023, 0], [45024, 0], [45025, 0], [45026, 0], [45027, 0], [45028, 0], [45029, 0], [45030, 0], [45031, 0], [45032, 0], [45033, 0], [45034, 0], [45035, 0], [45036, 0], [45038, 0], [45039, 0], [45040, 0], [45041, 0], [45042, 0], [45043, 0], [45044, 0], [45045, 0], [45046, 0], [45047, 0], [45050, 0], [45051, 0], [45052, 0], [45053, 0], [45054, 0], [45055, 0], [45057, 0], [45058, 0], [45059, 0], [45060, 0], [45061, 0], [45062, 0], [45063, 0], [45065, 0], [45066, 0], [45067, 0], [45069, 0], [45070, 0], [45071, 0], [45072, 0], [45073, 0], [45074, 0], [45075, 0], [45076, 0], [45077, 0], [45078, 0], [45079, 0], [45080, 0], [45081, 0], [45082, 0], [45084, 0], [45085, 0], [45088, 0], [45089, 0], [45090, 0], [45091, 0], [45092, 0], [45093, 0], [45094, 0], [45096, 0], [45097, 0], [45098, 0], [45099, 0], [45083, 0], [45064, 0], [45086, 0], [45049, 0], [45048, 0], [45068, 0], [45056, 0], [45037, 0], [45087, 0], [45095, 0]], "phase_boundary_count": 0, "tempora
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/boundary.body`.

### POST /api/v1/boundary/recompute

**Request fresh boundary analysis**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.boundary.recompute` (auth class `privileged`)

Flags the boundary for recomputation on the next optimizer cycle. Boundary analysis is event-gated (only runs when changes_since_boundary exceeds threshold), so this forces a fresh run regardless.

**Finding:** Returns HTTP 202 (queued).

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/boundary/recompute \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 202

```json
{
  "note": "boundary analysis will run in next idle window (< 60s)",
  "queued": true
}
```

## Sensors

*Explorer heading: Sensors (ADR-041) - 6-channel synthetic sensor pipeline*

### GET /api/v1/sensor/list

**Active sensor channels and driver info**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.list` (auth class `paired`)

Lists all active sensor channels with their names, driver types, sample rates, and health status. Default configuration: 6 synthetic channels at 10 Hz (temperature, humidity, pressure, vibration, power, compound).

**Finding:** This lists the *configured* sensors (reed switch, PIR, vibration, ADC, BME280). It does not prove any of them is attached: `/sensor/stream` on this device only produces `synthetic` samples.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/list'
```

Response: HTTP 200

```json
{
  "enabled": true,
  "healthy": true,
  "sensors": [
    {
      "channels": 1,
      "name": "reed-switch",
      "pin": 5,
      "type": "gpio"
    },
    {
      "channels": 1,
      "name": "pir-motion",
      "pin": 6,
      "type": "gpio"
    },
    {
      "channels": 1,
      "name": "vibration",
      "pin": 13,
      "type": "gpio"
    },
    {
      "address": "0x48",
      "bus": 1,
      "channels": 4,
      "driver": "ads1115",
      "name": "adc-main",
      "sample_rate": 128,
      "type": "i2c"
    },
    {
      "address": "0x76",
      "bus": 1,
      "channels": 3,
      "driver": "bme280",
      "name": "env-sensor",
      "sample_rate": 10,
      "type": "i2c"
    }
  ],
  "total_channels": 10
}
```

### GET /api/v1/sensor/stream

**Latest raw sensor readings per channel**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.stream` (auth class `paired`)

Returns the most recent sensor samples from each channel: raw value, quality code (0=good, 1=saturated, 2=timeout, 3=error), and timestamp. Updated at the driver's sample rate (default 10 Hz).

**Finding:** Every sample has `"sensor": "synthetic"`. `sample_count` is 6 while `total_channels` is 10.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/stream'
```

Response: HTTP 200

```json
{
  "healthy": true,
  "sample_count": 6,
  "sample_rate_hz": 10,
  "samples": [
    {
      "channel": "ch0",
      "normalized": 0.9717114567756653,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": 0.9717114567756653
    },
    {
      "channel": "ch1",
      "normalized": 0.10489403456449509,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": 0.10489403456449509
    },
    {
      "channel": "ch2",
      "normalized": 0.735947847366333,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": 0.735947847366333
    },
    {
      "channel": "ch3",
      "normalized": -0.32041996717453003,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": -0.32041996717453003
    },
    {
      "channel": "ch4",
      "normalized": -0.5795544385910034,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": -0.5795544385910034
    },
    {
      "channel": "ch5",
      "normalized": 0.560929536819458,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 1954006011,
      "value": 0.560929536819458
    }
  ],
  "total_channels": 10
}
```

### GET /api/v1/sensor/store/status

**Sensor embedding store metrics**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.store_status` (auth class `paired`)

Returns statistics about the sensor embedding store: total embeddings ingested, window buffer depth, and embedding dimension (5C + C*(C-1)/2 = 45-dim for 6 channels).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/store/status'
```

Response: HTTP 200

```json
{
  "enabled": true,
  "has_embedding": true,
  "hd_gate_threshold": 128,
  "hd_hash_bits": 1024,
  "healthy": true,
  "last_embedding_us": 1953706087,
  "reflex_hz": 10,
  "store_dimension": 8,
  "total_channels": 10,
  "window_ms": 100,
  "window_overlap": 0.5
}
```

### GET /api/v1/sensor/embedding/latest

**Latest 45-dim sensor embedding vector**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.embedding_latest` (auth class `paired`)

Returns the most recent sensor embedding: a 45-dimensional vector computed from the sliding window of raw samples. Components: 5 statistics per channel (mean, std, min, max, slope) + all pairwise cross-correlations.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/embedding/latest'
```

Response: HTTP 200

```json
{
  "dimension": 45,
  "gate_passed": true,
  "hd_distance": 0,
  "timestamp_us": 1953706087,
  "vector": [
    0.3834148943424225,
    0.03851000592112541,
    -0.03661517798900604,
    0.5908077955245972,
    0.13073554635047913,
    0.5573010444641113,
    0.18302536010742188,
    0.02051330730319023,
    0.13636799156665802,
    0.06231148540973663,
    0.11177881062030792,
    0.12073749303817749,
    0.0,
    0.05603601410984993,
    0.0,
    0.0,
    0.13075070083141327,
    0.0,
    0.0002218766458099708,
    -0.0004063159867655486,
    0.0036785053089261055,
    0.0005087999161332846,
    0.0007183463894762099,
    0.0018915125401690602,
    0.00021649921836797148,
    0.0,
    0.004539503250271082,
    0.00043475753045640886,
    0.00011975036613876,
    0.003543613478541374,
    0.10904557257890701,
    0.09544110298156738,
    -0.03887525573372841,
    0.03175649791955948,
    0.10077173262834549,
    0.14211875200271606,
    -0.024240201339125633,
    0.016178073361516,
    0.04932651296257973,
    -0.05506334453821182,
    -0.03155646100640297,
    0.0637829378247261,
    0.039194174110889435,
    -0.03944985941052437,
    0.0365883894264698
  ]
}
```

### GET /api/v1/sensor/embedding/config

**Embedding pipeline configuration**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.embedding_config_get` (auth class `paired`)

Returns the embedding pipeline config: window size, hop size, normalization method (EMA), and feature extraction parameters.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/embedding/config'
```

Response: HTTP 200

```json
{
  "anti_spoofing": {
    "action": "warn",
    "enabled": true,
    "min_entropy_bits": 0.5,
    "streak_threshold": 3
  },
  "features": {
    "basic": true,
    "cross_channel": false,
    "spectral": false,
    "temporal": true
  },
  "hd_gate_threshold": 128,
  "hd_hash_bits": 1024,
  "normalization": {
    "ema_alpha": 0.1,
    "method": "ema_zscore",
    "warmup_samples": 50
  },
  "store_dimension": 8,
  "window_ms": 100,
  "window_overlap": 0.5
}
```

### GET /api/v1/sensor/drift/status

**Real-time concept drift detection**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.drift_status` (auth class `paired`)

Returns drift detection status from three detectors: Page-Hinkley (mean shift), ADWIN (distribution change), and Reservoir ESN (64-neuron echo state network for nonlinear drift). Reports drift_detected, severity, and per-detector state.

**Finding:** Drift detectors run on the synthetic channels too, so `detections_total` grows even with no real sensor.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/drift/status'
```

Response: HTTP 200

```json
{
  "current_drift_score": 0.08082010596990585,
  "detections_total": 9640,
  "detectors_active": 13,
  "drifting": false,
  "last_detection_us": 1953706049
}
```

### GET /api/v1/sensor/drift/history

**Recent drift events with timestamps**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.drift_history` (auth class `paired`)

Returns the ring buffer of recent drift events: which detector fired, when, severity, and affected channels. Useful for diagnosing sensor degradation over time.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/drift/history'
```

Response: HTTP 200

```json
{"count": 100, "events": [{"channel_name": "ch5", "detector": "PageHinkley", "message": "PageHinkley on ch5", "severity": 91.79558166683718, "timestamp_us": 1954214596}, {"channel_name": "ch3", "detector": "PageHinkley", "message": "PageHinkley on ch3", "severity": 100.46881226567075, "timestamp_us": 1954214596}, {"channel_name": "ch0", "detector": "PageHinkley", "message": "PageHinkley on ch0", "severity": 94.8773169363631, "timestamp_us": 1954214596}, {"channel_name": "ch5", "detector": "PageHinkley", "message": "PageHinkley on ch5", "severity": 91.594654203644, "timestamp_us": 1953714064}, {"channel_name": "ch3", "detector": "PageHinkley", "message": "PageHinkley on ch3", "severity": 100.02027459428268, "timestamp_us": 1953714064}, {"channel_name": "ch0", "detector": "PageHinkley", "message": "PageHinkley on ch0", "severity": 94.89478145181576, "timestamp_us": 1953714064}, {"channel_name": "ch5", "detector": "PageHinkley", "message": "PageHinkley on ch5", "severity": 90.48394023664731, "timestamp_us": 1953213613}, {"channel_name": "ch3", "detector": "PageHinkley", "message": "PageHinkley on ch3", "severity": 98.8691197513989, "timestamp_us": 1953213613}, {"channel_name": "ch0", "detector": "PageHinkley", "message": "PageHinkley on ch0", "severity": 94.13517969185892, "timestamp_us": 1953213613}, {"channel_name": "ch5", "detector": "PageHinkley", "message": "PageHinkley on ch5", "severity": 90.36493593862517, "timestamp_us": 1952713182}, {"channel_name": "ch3", "detector": 
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/sensor_drift_history.body`.

### GET /api/v1/sensor/actuators

**Available actuator outputs and state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.actuators` (auth class `paired`)

Lists all configured actuator outputs (GPIO, PWM) with their current state (active/inactive), duty cycle, and recent event history. Actuators are fired by reflex rules in response to sensor conditions.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/actuators'
```

Response: HTTP 200

```json
{
  "actuators": [
    {
      "current_state": false,
      "duty": null,
      "fire_count": 0,
      "kind": "relay",
      "last_fired_us": 0,
      "name": "fragility-cutoff"
    },
    {
      "current_state": false,
      "duty": null,
      "fire_count": 0,
      "kind": "relay",
      "last_fired_us": 0,
      "name": "alarm"
    },
    {
      "current_state": false,
      "duty": 0.0,
      "fire_count": 0,
      "kind": "pwm",
      "last_fired_us": 0,
      "name": "indicator-brightness"
    }
  ],
  "count": 3
}
```

### GET /api/v1/sensor/reflex/rules

**Reflex arc rules: sensor-to-actuator mappings**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.reflex_rules_get` (auth class `paired`)

Returns the reflex arc rules that map sensor conditions to actuator actions. Rules have triggers (threshold, drift, fragility), actions (fire, release, PWM), cooldown periods, and priority ordering. Safety-first: fragility checks run before boundary analysis.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/reflex/rules'
```

Response: HTTP 200

```json
{
  "count": 3,
  "rules": [
    {
      "action_type": "relay",
      "actuator_name": "alarm",
      "cooldown_ms": 5000,
      "duty": null,
      "enabled": true,
      "fire_count": 0,
      "last_fired_us": 0,
      "name": "fragility_alarm",
      "threshold": 0.3,
      "trigger_type": "fragility"
    },
    {
      "action_type": "relay",
      "actuator_name": "fragility-cutoff",
      "cooldown_ms": 10000,
      "duty": null,
      "enabled": true,
      "fire_count": 0,
      "last_fired_us": 0,
      "name": "drift_cutoff",
      "threshold": 1.0,
      "trigger_type": "drift"
    },
    {
      "action_type": "pwm",
      "actuator_name": "indicator-brightness",
      "cooldown_ms": 1000,
      "duty": 0.800000011920929,
      "enabled": true,
      "fire_count": 0,
      "last_fired_us": 0,
      "name": "hd_anomaly_indicator",
      "threshold": 200.0,
      "trigger_type": "hd_distance"
    }
  ]
}
```

### GET /api/v1/sensor/coprocessor/status

**Hyperdimensional coprocessor state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.coprocessor_status` (auth class `paired`)

Returns the HD gate coprocessor status: 1024-bit hyperdimensional hash baseline, popcount-based anomaly threshold, and gate pass/fail statistics. The HD gate screens sensor embeddings before they reach the main store.

**Finding:** `connected: false`: no ESP32 is attached. `/sensor/config` shows the expected device is `/dev/ttyACM0` at 115200 baud and that the coprocessor is disabled.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/coprocessor/status'
```

Response: HTTP 200

```json
{
  "connected": false,
  "device": "",
  "error": null,
  "frames_dropped": 0,
  "frames_received": 0,
  "last_frame_us": 0
}
```

### GET /api/v1/sensor/gpio/pins

**GPIO pin layout and assignments**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.sensor.gpio_pins` (auth class `paired`)

Returns the GPIO pin map: which pins are assigned to sensors (input) vs actuators (output), their current direction, pull-up/down state, and driver association.

**Finding:** The relays are assigned to GPIO 17 and GPIO 27. The User Guide's hardware table assigns GPIO 17 to the status LED and GPIO 27 to the factory-reset button. These two statements conflict.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/gpio/pins'
```

Response: HTTP 200

```json
{
  "actuator_pins": [
    {
      "active_high": true,
      "name": "fragility-cutoff",
      "pin": 17,
      "type": "relay"
    },
    {
      "active_high": true,
      "name": "alarm",
      "pin": 27,
      "type": "relay"
    }
  ],
  "sensor_pins": [
    {
      "debounce_ms": 50,
      "edge": "both",
      "invert": false,
      "name": "reed-switch",
      "pin": 5
    },
    {
      "debounce_ms": 200,
      "edge": "rising",
      "invert": false,
      "name": "pir-motion",
      "pin": 6
    },
    {
      "debounce_ms": 10,
      "edge": "both",
      "invert": false,
      "name": "vibration",
      "pin": 13
    }
  ],
  "total_gpio_pins": 5
}
```

### GET /api/v1/sensor/latest/{name}

**Latest reading from a named sensor**

- Documented in: User Guide
- Auth: not stated

**Request:** Path parameter `name`: sensor name.

**Finding:** Only `synthetic` resolves. The names from `/sensor/list` (`pir-motion`, `reed-switch`, `env-sensor`) return 404.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/latest/pir-motion'
```

Response: HTTP 404

```json
{
  "error": "sensor 'pir-motion' not found"
}
```

### GET /api/v1/sensor/config

**Full sensor subsystem configuration**

- Documented in: User Guide
- Auth: MCP tool `seed.sensor.config` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/config'
```

Response: HTTP 200

```json
{"actuators": {"pwm": [{"channel": 0, "default_duty": 0.0, "frequency_hz": 1000, "name": "indicator-brightness"}], "relays": [{"active_high": true, "default_state": false, "name": "fragility-cutoff", "pin": 17}, {"active_high": true, "default_state": false, "name": "alarm", "pin": 27}]}, "anti_spoofing": {"action": "warn", "enabled": true, "min_entropy_bits": 0.5, "streak_threshold": 3}, "coprocessor": {"baud_rate": 115200, "device": "/dev/ttyACM0", "enabled": false, "expected_channels": 0}, "enabled": true, "features": {"basic": true, "cross_channel": false, "spectral": false, "temporal": true}, "gpio_sensors": [{"debounce_ms": 50, "edge": "both", "invert": false, "name": "reed-switch", "pin": 5}, {"debounce_ms": 200, "edge": "rising", "invert": false, "name": "pir-motion", "pin": 6}, {"debounce_ms": 10, "edge": "both", "invert": false, "name": "vibration", "pin": 13}], "hd_gate_threshold": 128, "hd_hash_bits": 1024, "i2c_sensors": [{"address": "0x48", "bus": 1, "channels": [{"ch": 0, "name": "current-sense", "offset": 0.0, "physical_max": 5.0, "physical_min": -5.0, "scale": 0.0001875, "unit": "A"}, {"ch": 1, "name": "voltage-monitor", "offset": 0.0, "physical_max": 5.0, "physical_min": 0.0, "scale": 0.0001875, "unit": "V"}, {"ch": 2, "name": "light-level", "offset": 0.0, "physical_max": 10000.0, "physical_min": 0.0, "scale": 0.0001875, "unit": "lux"}, {"ch": 3, "name": "soil-moisture", "offset": 0.0, "physical_max": 100.0, "physical_min": 0.0, "scale": 0.0001875, "unit": "%
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api2/_api_v1_sensor_config.body`.

### GET /api/v1/sensor/coprocessor/latest

**Latest coprocessor reading**

- Documented in: User Guide
- Auth: MCP tool `seed.sensor.coprocessor_latest` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sensor/coprocessor/latest'
```

Response: HTTP 200

```json
{
  "channel_count": 0,
  "channels": [],
  "frame_index": 0,
  "note": "no coprocessor frame received yet",
  "timestamp_us": 0,
  "window_ms": 0
}
```

### PUT /api/v1/sensor/embedding/config

**Update embedding config**

- Documented in: User Guide
- Auth: MCP tool `seed.sensor.embedding_config_set` (auth class `privileged`)

**Request:** JSON body. The guide's example: `{"drivers":[{"type":"bme280","bus":1,"address":"0x76"}]}`.

**Not called.** Rewrites the sensor pipeline configuration; a partial body could drop the configured drivers.

### PUT /api/v1/sensor/reflex/rules

**Update reflex rules**

- Documented in: User Guide
- Auth: MCP tool `seed.sensor.reflex_rules_set` (auth class `privileged`)

**Request:** JSON body with reflex rules. See the rule structure in the User Guide (How-To: Configure Reflex Rules).

**Not called.** Rewrites the reflex rules that drive the GPIO outputs.

### POST /api/v1/sensor/actuator/fire/{n}

**Fire actuator N**

- Documented in: User Guide
- Auth: not stated

**Not called.** Drives a GPIO output. One configured relay is on GPIO 27, which the hardware table lists as the factory-reset button line.

## Temporal Coherence

*Explorer heading: Temporal Coherence (ADR-042) - Phase detection and structural stability*

### GET /api/v1/coherence/profile

**Current temporal coherence profile**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.coherence.profile` (auth class `paired`)

Returns the temporal coherence score (0.0=incoherent, 1.0=perfectly coherent), computed from time-slice similarity across the kNN graph. Includes slice count, profile age, and cold-start status (partial profile from 3+ slices, full at 60).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/coherence/profile'
```

Response: HTTP 200

```json
{
  "coherence_trend": 0.0,
  "compute_ms": 0,
  "epoch_range": [
    3633,
    3651
  ],
  "fragility_profile": [],
  "global_rupture": null,
  "is_partial": true,
  "mono_timestamps_us": [],
  "pending_boundaries": [],
  "phase_boundaries": [],
  "slice_count": 60,
  "slice_indices": [],
  "temporal_coherence": 1.0,
  "wall_timestamps_us": []
}
```

### GET /api/v1/coherence/profile/history

**Last 10 temporal profiles (ring buffer)**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.coherence.history` (auth class `paired`)

Returns the profile history ring buffer (max 10 entries). Each entry has a coherence score and timestamp, enabling trend analysis. Profiles are recomputed every 5 time slices (configurable).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/coherence/profile/history'
```

Response: HTTP 200

```json
{"count": 10, "max_history": 10, "profiles": [{"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 15, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 20, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 25, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 30, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 35, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "phase_boundary_count": 0, "slice_count": 40, "temporal_coherence": 1.0}, {"coherence_trend": 0.0, "compute_ms": 0, "epoch_range": [3633, 3643], "global_rupture": null, "is_partial": true, "pending_boundary_count": 0, "p
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/coherence_profile_history.body`.

### GET /api/v1/coherence/phases

**Detected phase boundaries with persistence**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.coherence.phases` (auth class `paired`)

Returns detected phase boundaries in the temporal profile. Boundaries must persist across N consecutive recomputes to be reported (prevents false positives). Each boundary includes its time index, magnitude, and persistence count.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/coherence/phases'
```

Response: HTTP 200

```json
{
  "count": 0,
  "epoch_range": [
    3633,
    3651
  ],
  "phase_boundaries": [],
  "temporal_coherence": 1.0
}
```

### GET /api/v1/coherence/orphans

**Vectors with no kNN connections**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.coherence.orphans` (auth class `paired`)

Lists vectors that have no connections in the kNN graph (orphans). These vectors are structurally isolated and may indicate data quality issues or the need for compaction.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/coherence/orphans'
```

Response: HTTP 200

```json
{"count": 1753, "orphan_ids": [10302729586686596762, 7540844832768980995, 5174041243913606634, 13369986027244042128, 5120262281838740485, 15652949499162880814, 8683074343181903052, 9675220735995603636, 6998590425375275828, 655095237669157696, 5964054029187507798, 247719551442631501, 13740058040112516508, 6197540522808037020, 15441307385178777565, 13884397112134665272, 1680541339119746596, 8779597298335002000, 16766211170937704211, 11131613818637761845, 12234788047451802710, 8969122991302091216, 11904946557148569675, 16796562936053908416, 14093940642151845162, 15361947464765854482, 7493377103672862314, 14788634898636158982, 10881700744589363993, 9473937737685017973, 3149621745226815170, 11029788547833799293, 10157691266814033302, 17299950117270211219, 750101366475561636, 45000, 45001, 45002, 45003, 45004, 45005, 45006, 45007, 45008, 45009, 45010, 45011, 45012, 45013, 45014, 45015, 45016, 45017, 45018, 45019, 45020, 45021, 45022, 45023, 45024, 45025, 45026, 45027, 45028, 45029, 45030, 45031, 45032, 45033, 45034, 45035, 45036, 45037, 45038, 45039, 45040, 45041, 45042, 45043, 45044, 45045, 45046, 45047, 45048, 45049, 45050, 45051, 45052, 45053, 45054, 45055, 45056, 45057, 45058, 45059, 45060, 45061, 45062, 45063, 45064, 45065, 45066, 45067, 45068, 45069, 45070, 45071, 45072, 45073, 45074, 45075, 45076, 45077, 45078, 45079, 45080, 45081, 45082, 45083, 45084, 45085, 45086, 45087, 45088, 45089, 45090, 45091, 45092, 45093, 45094, 45095, 45096, 45097, 45098, 45099, 1128279474662198076
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/coherence_orphans.body`.

### PUT /api/v1/coherence/config

**Update temporal coherence parameters**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.coherence.config` (auth class `privileged`)

Updates the coherence subsystem config. slices_per_recompute controls how often the profile is rebuilt (lower = more responsive, higher = more stable).

**Request:** JSON body with any of the coherence fields. The explorer names `slices_per_recompute`; the response shows the full field set (`alpha`, `sim_gate`, `max_slices`, `slice_mode`, `recompute_threshold`, ...). An empty object is accepted and returns the current config.

Example body from the explorer:

```json
{"slices_per_recompute":5}
```

**Finding:** The response field is `recompute_threshold`; whether `slices_per_recompute` (the explorer's field name) maps to it was not verified because the value sent equalled the current one.

**Captured on this device:**

Request (current value re-sent):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/coherence/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"slices_per_recompute": 5}'
```

Response: HTTP 200

```json
{
  "alpha": 0.5,
  "cold_start_min_slices": 3,
  "enabled": true,
  "epochs_per_slice": 10,
  "k_temporal": 4,
  "max_hot_nodes": 2000,
  "max_slices": 60,
  "persistence_threshold": 2,
  "phase_confidence_threshold": 2.0,
  "recompute_threshold": 5,
  "sim_gate": 0.30000001192092896,
  "slice_mode": "fixed_window",
  "slice_window_ms": 1000,
  "tau": 3.0,
  "updated": true
}
```

Request (empty body - shows accepted fields?):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/coherence/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{}'
```

Response: HTTP 200

```json
{
  "alpha": 0.5,
  "cold_start_min_slices": 3,
  "enabled": true,
  "epochs_per_slice": 10,
  "k_temporal": 4,
  "max_hot_nodes": 2000,
  "max_slices": 60,
  "persistence_threshold": 2,
  "phase_confidence_threshold": 2.0,
  "recompute_threshold": 5,
  "sim_gate": 0.30000001192092896,
  "slice_mode": "fixed_window",
  "slice_window_ms": 1000,
  "tau": 3.0,
  "updated": true
}
```

## Thermal / Overclock

*Explorer heading: Thermal / Overclock (ADR-043) - DVFS governor with demand-aware frequency scaling*

### GET /api/v1/thermal/state

**SoC temperature, thermal zone, CPU frequency**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.state` (auth class `paired`)

Returns real-time thermal state: SoC temperature (millidegrees on Linux, simulated on other platforms), thermal zone (Cool/Warm/Hot/Critical), current CPU frequency in MHz, temperature derivative (heating/cooling rate), and firmware throttle flags.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/state'
```

Response: HTTP 200

```json
{
  "d_temp": -9.677841186523438,
  "freq_mhz": 600,
  "peak_temp_mdeg": 45000,
  "temp_c": 38.62799835205078,
  "temp_mdeg": 38628,
  "throttle_flags": 0,
  "time_to_next_zone_s": null,
  "undervolt_count": 0,
  "zone": "Cool"
}
```

### GET /api/v1/thermal/governor

**Governor decision: demand level, target, ceiling**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.governor` (auth class `paired`)

Returns the governor's last decision: current demand level (Idle/Background/Boost/TurboBurst/QueryActive), target frequency step, thermal ceiling, and whether a turbo burst is active. The governor runs at 1 Hz and makes 5-step decisions: firmware veto, thermal ceiling, predictive preemption, demand target, turbo management.

**Finding:** `steps_mhz` is `[600, 700, 800, 900, 1000]` with `max_stable_mhz: 1000`. The User Guide and explorer describe four steps `[600, 1000, 1200, 1300]`.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/governor'
```

Response: HTTP 200

```json
{
  "current_freq_mhz": 600,
  "current_step": 0,
  "demand_level": "Idle",
  "max_stable_mhz": 1000,
  "max_step": 4,
  "steps_mhz": [
    600,
    700,
    800,
    900,
    1000
  ],
  "thermal_zone": "Cool",
  "tick_count": 1943,
  "turbo_active": true,
  "turbo_cooldown": false
}
```

### GET /api/v1/thermal/telemetry

**Per-tick telemetry ring buffer**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.telemetry` (auth class `paired`)

Returns the last N governor ticks with full state at each tick: temperature, zone, frequency, demand level, and decision reason. Useful for diagnosing thermal behavior and frequency transitions over time.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/telemetry'
```

Response: HTTP 200

```json
{"buffer_size": 1944, "tick_count": 1944, "ticks": [{"d_temp": 154.62551879882812, "demand_level": "Idle", "freq_mhz": 600, "freq_step": 0, "temp_mdeg": 39166, "throttle_flags": 0, "tick": 1944, "turbo_active": true, "zone": "Cool"}, {"d_temp": -9.677841186523438, "demand_level": "Idle", "freq_mhz": 600, "freq_step": 0, "temp_mdeg": 38628, "throttle_flags": 0, "tick": 1943, "turbo_active": true, "zone": "Cool"}, {"d_temp": -244.3969268798828, "demand_level": "Idle", "freq_mhz": 600, "freq_step": 0, "temp_mdeg": 38090, "throttle_flags": 0, "tick": 1942, "turbo_active": true, "zone": "Cool"}, {"d_temp": -118.56703186035156, "demand_level": "Idle", "freq_mhz": 600, "freq_step": 0, "temp_mdeg": 38628, "throttle_flags": 0, "tick": 1941, "turbo_active": true, "zone": "Cool"}, {"d_temp": 61.18996047973633, "demand_level": "TurboBurst", "freq_mhz": 1000, "freq_step": 4, "temp_mdeg": 39166, "throttle_flags": 0, "tick": 1940, "turbo_active": true, "zone": "Cool"}, {"d_temp": 87.41423034667969, "demand_level": "TurboBurst", "freq_mhz": 1000, "freq_step": 4, "temp_mdeg": 39166, "throttle_flags": 0, "tick": 1939, "turbo_active": true, "zone": "Cool"}, {"d_temp": -105.6939697265625, "demand_level": "TurboBurst", "freq_mhz": 1000, "freq_step": 4, "temp_mdeg": 38628, "throttle_flags": 0, "tick": 1938, "turbo_active": true, "zone": "Cool"}, {"d_temp": 79.58006286621094, "demand_level": "TurboBurst", "freq_mhz": 1000, "freq_step": 4, "temp_mdeg": 39166, "throttle_flags": 0, "tick": 1937, "turb
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/thermal_telemetry.body`.

### GET /api/v1/thermal/silicon-profile

**Per-chip stability test results**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.silicon_profile` (auth class `paired`)

Returns the silicon characterization profile: for each frequency step [600, 1000, 1200, 1300 MHz], the number of test runs, pass/fail results, and the maximum stable frequency for this specific chip. Characterization runs 10x boundary analysis at each step and compares SHA-256 hashes.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/silicon-profile'
```

Response: HTTP 200

```json
{
  "hint": "POST /api/v1/thermal/characterize to run silicon characterization",
  "status": "not characterized"
}
```

### GET /api/v1/thermal/accuracy

**Boosted vs baseline accuracy comparison**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.accuracy` (auth class `paired`)

Compares boundary analysis results at stock frequency vs boosted frequency. If mismatch exceeds 1%, recommends downgrading max frequency. Tracks baseline and boosted min-cut values in rolling windows.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/accuracy'
```

Response: HTTP 200

```json
{
  "comparisons": 0,
  "mismatch_rate": 0.0,
  "mismatches": 0,
  "recommend_downgrade": false
}
```

### GET /api/v1/thermal/dvfs-profile

**Learned DVFS voltage/stability profile**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.dvfs_profile` (auth class `paired`)

Returns the learned DVFS profile: voltage map per frequency step, recommended over-voltage settings, stable boot count, and whether the profile suggests voltage reduction is safe. Persisted to /var/lib/cognitum/dvfs-profile.json.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/dvfs-profile'
```

Response: HTTP 200

```json
{
  "current_over_voltage": 4,
  "recommended_over_voltage": null,
  "stability_threshold": 10,
  "stable_boots": 0,
  "voltage_map": [
    [
      600,
      -4
    ],
    [
      700,
      -2
    ],
    [
      800,
      0
    ],
    [
      900,
      2
    ],
    [
      1000,
      4
    ]
  ]
}
```

### GET /api/v1/thermal/turbo

**Turbo burst scheduler: active/cooldown/ready**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.turbo` (auth class `paired`)

Returns the turbo burst scheduler state: whether a burst is active, remaining ticks, cooldown status, and queued work items. Turbo bursts temporarily overclock for intensive operations (kNN rebuild, characterization) with automatic cooldown.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/turbo'
```

Response: HTTP 200

```json
{
  "burst_active": true,
  "burst_ticks_remaining": 105,
  "bursts_completed": 2,
  "cooldown_ticks_remaining": 0,
  "ready": false,
  "total_turbo_seconds": 255.0
}
```

### GET /api/v1/thermal/coherence

**Frequency-phase correlation analysis**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.coherence` (auth class `paired`)

Returns the temporal-overclock coherence analysis: permutation test results checking whether CPU frequency changes correlate with phase boundary detection artifacts. Helps distinguish real phase transitions from overclock-induced noise.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/coherence'
```

Response: HTTP 200

```json
{
  "artifacts_suspected": false,
  "coincidences": 0,
  "expected_coincidences": 0.0,
  "freq_change_count": 18,
  "p_value": 1.0,
  "phase_boundary_count": 0,
  "slice_count": 120
}
```

### GET /api/v1/thermal/config

**Current governor configuration**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.config_get` (auth class `paired`)

Returns all governor config parameters: tick interval (ms), thermal EMA alpha, cool holdoff (seconds), max turbo duration (ticks), cooldown duration (ticks), demand holdoff thresholds, and hysteresis settings.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/config'
```

Response: HTTP 200

```json
{
  "characterize_on_first_boot": true,
  "cool_holdoff_secs": 5.0,
  "cooldown_ticks": 30,
  "demand_holdoff_ticks": 3,
  "enable_turbo_burst": true,
  "max_turbo_duration_ticks": 120,
  "telemetry_capacity": 3600,
  "temporal_coherence_capacity": 120,
  "thermal_alpha": 0.30000001192092896,
  "tick_ms": 1000,
  "track_accuracy": true,
  "undervolt_downgrade_threshold": 3
}
```

### GET /api/v1/thermal/stats

**Session statistics: zone/freq distribution**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.thermal.stats` (auth class `paired`)

Cumulative session statistics: time spent in each thermal zone, frequency step distribution, total transitions, peak/min temperatures, turbo burst count and total turbo ticks. Resets on restart.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/thermal/stats'
```

Response: HTTP 200

```json
{
  "accuracy": {
    "comparisons": 0,
    "mismatch_rate": 0.0,
    "mismatches": 0
  },
  "coherence": {
    "artifacts_suspected": false,
    "p_value": 1.0
  },
  "freq_transitions": 328,
  "frequency_steps": [
    {
      "mhz": 600,
      "ticks": 820
    },
    {
      "mhz": 700,
      "ticks": 60
    },
    {
      "mhz": 800,
      "ticks": 999
    },
    {
      "mhz": 900,
      "ticks": 0
    },
    {
      "mhz": 1000,
      "ticks": 65
    }
  ],
  "min_temp_mdeg": 30020,
  "peak_temp_mdeg": 39166,
  "total_ticks": 1944,
  "turbo_bursts": 2,
  "turbo_seconds": 255.0,
  "undervolt_events": 0,
  "uptime_secs": 1944,
  "zones": {
    "cool": 1944,
    "critical": 0,
    "hot": 0,
    "warm": 0
  }
}
```

### POST /api/v1/thermal/characterize

**Run silicon characterization test suite**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.thermal.characterize` (auth class `privileged`)

Triggers a full silicon characterization: runs 10x boundary analysis at each of the 4 frequency steps [600, 1000, 1200, 1300 MHz], comparing SHA-256 partition hashes to determine the maximum stable overclock for this specific chip. Takes ~30s. Results are persisted.

**Not called.** Runs the CPU at each frequency step for ~30 s and persists the result; changes the governor's frequency cap.

### POST /api/v1/thermal/boost

**Request a manual turbo burst**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.thermal.boost` (auth class `privileged`)

Requests a manual turbo burst for the specified number of ticks (1 tick = 1 second). The governor will boost to max stable frequency if thermal conditions allow. Automatically enters cooldown afterward. Max burst: 120 ticks.

**Request:** JSON body. `ticks` (integer, 1 tick = 1 second, max 120).

Example body from the explorer:

```json
{"ticks":30}
```

**Finding:** During cooldown it returns 429. A request for 500 ticks was accepted and clamped to 120.

**Captured on this device:**

Request (5-second turbo burst request):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/thermal/boost \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ticks": 5}'
```

Response: HTTP 429

```json
{
  "boosted": false,
  "cooldown_remaining": 23,
  "reason": "turbo scheduler in cooldown"
}
```

Request (over max 120):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/thermal/boost \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"ticks": 500}'
```

Response: HTTP 200

```json
{
  "boosted": true,
  "burst_ticks": 120
}
```

### PUT /api/v1/thermal/config

**Update governor config parameters**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.thermal.config_set` (auth class `privileged`)

Updates governor configuration. Supports: tick_ms (governor tick interval), thermal_alpha (EMA smoothing), max_turbo_ticks, cooldown_ticks, and demand holdoff thresholds. Changes take effect on the next tick.

**Request:** JSON body with any governor fields, for example `tick_ms`, `thermal_alpha`, `cooldown_ticks`, `demand_holdoff_ticks`, `max_turbo_duration_ticks`.

Example body from the explorer:

```json
{"tick_ms":1000}
```

**Captured on this device:**

Request (current value re-sent):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/thermal/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"tick_ms": 1000}'
```

Response: HTTP 200

```json
{
  "config": {
    "characterize_on_first_boot": true,
    "cool_holdoff_secs": 5.0,
    "cooldown_ticks": 30,
    "demand_holdoff_ticks": 3,
    "enable_turbo_burst": true,
    "max_turbo_duration_ticks": 120,
    "telemetry_capacity": 3600,
    "temporal_coherence_capacity": 120,
    "thermal_alpha": 0.30000001192092896,
    "tick_ms": 1000,
    "track_accuracy": true,
    "undervolt_downgrade_threshold": 3
  },
  "updated": true
}
```

## Upgrade

*Explorer heading: Upgrade - Browser-mediated firmware updates*

### GET /api/v1/upgrade/status

**Current firmware version and build target**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.firmware.upgrade_status` (auth class `paired`)

Returns the running firmware version, build target (e.g. arm-unknown-linux-gnueabihf), binary path on disk, and whether browser-mediated upgrade is supported on this platform (Linux only).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/upgrade/status'
```

Response: HTTP 200

```json
{
  "binary_path": "unknown",
  "build_target": "arm-unknown-linux-gnueabihf",
  "firmware_version": "0.22.5",
  "upgrade_supported": true
}
```

### POST /api/v1/upgrade/apply

**Upload new binary to replace firmware**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.firmware.upgrade_apply` (auth class `dangerous`)

Accepts a raw binary upload (Content-Type: application/octet-stream, up to 16 MB). On Linux: validates ELF header, verifies Ed25519 signature if build key is provisioned, stages the binary at /var/lib/cognitum/staging/cognitum-agent.new, and triggers a transient root unit (cognitum-agent-swap-transient.service) via systemd-run that performs the atomic swap into /opt/cognitum/ outside the agent's ProtectSystem=strict sandbox, then restarts the service after 2 seconds.

**Request:** Raw binary body, `Content-Type: application/octet-stream`, up to 16 MB.

**Not called.** Replaces the running firmware binary and restarts the service.

### GET /api/v1/upgrade/check

**Check for available firmware updates**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.firmware.upgrade_check` (auth class `paired`)

Returns current firmware version, build target, network connectivity, build key status, auto-update config, and available OTA methods.

**Finding:** Shows the update manifest URL and that auto-update is enabled with a 6 hour interval. `network_available: true` was reported even though `/network/internet-check` says the device is offline.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/upgrade/check'
```

Response: HTTP 200

```json
{
  "auto_update": {
    "check_interval_secs": 21600,
    "enabled": true,
    "last_check_epoch": 0,
    "last_update_version": null
  },
  "build_key_configured": false,
  "build_target": "arm-unknown-linux-gnueabihf",
  "current_version": "0.22.5",
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "endpoints": {
    "apply_binary": "/api/v1/upgrade/apply",
    "apply_firmware": "/api/v1/firmware/update",
    "ota_check_now": "/api/v1/ota/check-now",
    "ota_config": "/api/v1/ota/config",
    "ota_log": "/api/v1/ota/log",
    "provision_build_key": "/api/v1/security/build-key"
  },
  "network_available": true,
  "ota_methods": {
    "binary": true,
    "signed_required": false,
    "squashfs_slot": true
  },
  "pending_update": false,
  "update_url": "https://storage.googleapis.com/cognitum-apps/firmware/latest.json",
  "update_url_configured": true
}
```

### GET /api/v1/ota/config

**Auto-update configuration**

- Documented in: API Explorer
- Auth: none

Returns OTA auto-update settings: enabled/disabled, check interval, update channel, last check time. POST to change settings (requires auth).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/ota/config'
```

Response: HTTP 200

```json
{
  "channel": "stable",
  "check_interval_secs": 21600,
  "enabled": true,
  "last_check_epoch": 0,
  "last_update_version": "",
  "update_url": "https://storage.googleapis.com/cognitum-apps/firmware/latest.json"
}
```

### POST /api/v1/ota/check-now

**Force an immediate auto-update check**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication)

Wakes the auto-update loop to fetch the GCS manifest, compare versions, and apply the update if newer. Returns 200 immediately; update runs asynchronously and will restart the service if applied. Requires enabled:true in OTA config.

**Not called.** Can download and apply a firmware update and restart the service.

### GET /api/v1/ota/log

**OTA update history**

- Documented in: API Explorer
- Auth: none

Returns the history of OTA updates applied to this device, including timestamps, versions, and SHA256 hashes.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/ota/log'
```

Response: HTTP 200

```json
{
  "entries": []
}
```

### POST /api/v1/ota/config

**Change auto-update settings (disable or adjust interval)**

- Documented in: User Guide
- Auth: not stated

**Request:** JSON body, for example `{"enabled": false}`. The guide says it can also adjust the check interval; the field name is not stated (the GET response calls it `check_interval_secs`).

**Captured on this device:**

Request (current value re-sent):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/ota/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"enabled": true}'
```

Response: HTTP 200

```json
{
  "channel": "stable",
  "check_interval_secs": 21600,
  "enabled": true,
  "status": "ok"
}
```

## Delta / Delivery

*Explorer heading: Delta / Delivery - Change stream and image export*

### GET /api/v1/delta/stream

**Recent change events (ingest/delete/compact)**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.delta.stream` (auth class `paired`)

Returns recent delta events: each ingest, delete, or compaction operation with timestamp, affected IDs, and epoch. Useful for building incremental sync clients that only fetch changes since a known epoch.

**Finding:** Returns a JSON snapshot, not a stream.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/delta/stream'
```

Response: HTTP 200

```json
{
  "changes_since_boundary": 9,
  "dead_space_ratio": 0.0,
  "deleted_vectors": 0,
  "epoch": 3651,
  "event_types": [
    "ingest",
    "delete",
    "compact",
    "witness",
    "tier-promote",
    "sync",
    "optimize"
  ],
  "file_size_bytes": 349683,
  "optimizations": 0,
  "total_vectors": 1753,
  "uptime_secs": 1955,
  "witness_chain_length": 1758,
  "witness_head": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9"
}
```

### GET /api/v1/delta/history

**Full delta history since boot**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.delta.history` (auth class `paired`)

Returns the complete delta history since the agent started. Each entry includes the operation type, affected vector count, epoch before and after, and wall-clock timestamp.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/delta/history'
```

Response: HTTP 200

```json
{
  "dead_space_ratio": 0.0,
  "deleted_vectors": 0,
  "epoch": 3651,
  "file_size_bytes": 349683,
  "optimizations": 0,
  "total_vectors": 1753,
  "witness_chain_length": 1758
}
```

### GET /api/v1/delivery/image

**Delivery image metadata for export**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.delivery.image` (auth class `paired`)

Returns metadata about the current store as a deliverable image: total vectors, dimension, file size, content hash, and epoch. Used by the delivery pipeline to package the store for distribution.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/delivery/image'
```

Response: HTTP 200

```json
{
  "exists": true,
  "filesystem": "FAT32",
  "label": "COGNITUM",
  "path": "/opt/cognitum/gadget.img",
  "read_only": true,
  "size_bytes": 33554432
}
```

## Profiles

### GET /api/v1/profiles

**Named optimization profiles**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.admin.profiles_list` (auth class `paired`)

Lists available optimization profiles. Profiles define different compaction strategies and kNN parameters for different workload types.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/profiles'
```

Response: HTTP 200

```json
{
  "active": "default",
  "count": 0,
  "profiles": []
}
```

### POST /api/v1/profiles

**Create a new profile**

- Documented in: User Guide
- Auth: MCP tool `seed.admin.profiles_create` (auth class `privileged`)

**Not called.** Creates a persistent profile and no delete endpoint is documented.

## Demo

*Explorer heading: Demo - Quick-start helpers*

### GET /api/v1/demo/coherence

**Quick coherence health check**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.admin.demo_coherence` (auth class `paired`)

Lightweight coherence check: returns a simple ratio of live vectors to total capacity, vector count, and a pass/fail health indicator. Faster than the full temporal profile.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/demo/coherence'
```

Response: HTTP 200

```json
{
  "coherence_score": 1.0,
  "epoch": 3651,
  "total_vectors": 1753,
  "witness_head": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9",
  "witness_integrity": true
}
```

### POST /api/v1/demo/ingest-sample

**Ingest 100 random sample vectors**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.admin.demo_ingest` (auth class `privileged`)

Generates and ingests 100 random vectors for testing. Useful for quickly populating the store to test queries, boundary analysis, and temporal coherence without writing a client.

**Finding:** Adds 100 **new** random vectors each time (IDs 3671000 to 3671099 in this run; an earlier run left 45000 to 45099). It does not overwrite the previous batch. No token needed.

**Captured on this device:**

Request (adds/overwrites 100 demo vectors):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/demo/ingest-sample
```

Response: HTTP 200

```json
{
  "dimension": 8,
  "ingested": 100,
  "new_epoch": 3662,
  "rejected": 0,
  "verified": false,
  "witness_head": "650b368d06954396f59066e1e743d84ad6aeef52e73188182575e5348d7fcac8"
}
```

## Cognitive Container

*Explorer heading: Cognitive Container - Spectral graph analysis with tamper-evident receipts*

### GET /api/v1/cognitive/status

**Epoch, tick count, SCS score, chain validity**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.cognitive.status` (auth class `paired`)

Returns the cognitive container's current state: epoch number, total ticks completed, latest spectral coherence score (SCS), and whether the receipt chain is valid. The container runs a cognitive tick every 30 seconds.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cognitive/status'
```

Response: HTTP 200

```json
{
  "chain_valid": {
    "chain_length": 65,
    "first_epoch": 0,
    "last_epoch": 64,
    "valid": true
  },
  "decision": "inconclusive",
  "epoch": 65,
  "latest_tick_us": 24,
  "spectral_scs": 0.0,
  "tick_count": 65
}
```

### GET /api/v1/cognitive/snapshot

**Full container snapshot (graph edges, evidence)**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.cognitive.snapshot` (auth class `paired`)

Returns a complete snapshot of the cognitive container: spectral graph edges, accumulated evidence vectors, current SCS scores, slab memory usage, and configuration. Useful for debugging and offline analysis.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cognitive/snapshot'
```

Response: HTTP 200

```json
{
  "config": {
    "instance_id": 14003073562225847151,
    "max_receipts": 1000,
    "slab_size": 524288
  },
  "epoch": 65,
  "evidence_accumulated": 0.0,
  "graph_edges": 0,
  "spectral_scs": 0.0
}
```

### GET /api/v1/cognitive/witness

**Latest cognitive receipt + chain verification**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.cognitive.witness` (auth class `paired`)

Returns the most recent cognitive receipt from the secondary witness chain (SipHash-2-4). Includes the receipt hash, parent hash, tick number, SCS at that tick, and chain verification status.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cognitive/witness'
```

Response: HTTP 200

```json
{
  "receipt": {
    "decision": "Inconclusive",
    "epoch": 64,
    "evidence_hash": "83aebde42a6e9c98e0a6632c493f25f647de568cb2804c337d36438dd33a13e7",
    "input_hash": "9f7cc1c777edc4d28ab86b0d3779d1e44b833e542fd6f2525a8d96cb98652e59",
    "mincut_hash": "83aebde42a6e9c98e0a6632c493f25f647de568cb2804c337d36438dd33a13e7",
    "prev_hash": "7702279be10dadd21798a8594b6e6f94184e4e081bdfc848d4a9349d61238aa9",
    "receipt_hash": "de3dce79e764c692e5db787f687ae7893aa8de72b3e7edac15ca8fc6b6b7c0c0",
    "spectral_scs": 0
  },
  "verification": {
    "chain_length": 65,
    "first_epoch": 0,
    "last_epoch": 64,
    "valid": true
  }
}
```

### GET /api/v1/cognitive/witness/chain

**All retained cognitive receipts**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.cognitive.witness_chain` (auth class `paired`)

Returns all retained cognitive receipts (up to max_receipts, default 1000). Each receipt links to the previous via SipHash-2-4, forming a tamper-evident chain independent of the RVF store's XOR/add chain.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cognitive/witness/chain'
```

Response: HTTP 200

```json
{"chain_length": 65, "receipts": [{"decision": "Inconclusive", "epoch": 0, "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000", "receipt_hash": "eb2ac69c1b1ed1ab22b1564b4a3a51c8f3a21c07ece590e4e5956ed4ac301c9d", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 1, "prev_hash": "eb2ac69c1b1ed1ab22b1564b4a3a51c8f3a21c07ece590e4e5956ed4ac301c9d", "receipt_hash": "6e4f34094c6745b48944e1e4e4915559ecc5f888c45350776d9abf3285f74412", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 2, "prev_hash": "6e4f34094c6745b48944e1e4e4915559ecc5f888c45350776d9abf3285f74412", "receipt_hash": "d0e813338f9c535e8ed9ed7e1e2d20db1897780a4a740c0eb9ed700f5ca99e4f", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 3, "prev_hash": "d0e813338f9c535e8ed9ed7e1e2d20db1897780a4a740c0eb9ed700f5ca99e4f", "receipt_hash": "73b45ff6c4586c0daf4f8c6e51ba1a6086600bb14b91db863239befab5531923", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 4, "prev_hash": "73b45ff6c4586c0daf4f8c6e51ba1a6086600bb14b91db863239befab5531923", "receipt_hash": "c937a229aab5b63fdc6f5b66cf1d9422714780635fb4f685220e3d83af18e5ba", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 5, "prev_hash": "c937a229aab5b63fdc6f5b66cf1d9422714780635fb4f685220e3d83af18e5ba", "receipt_hash": "385000288f92d9716ef1ed9b2948edafc73c769c667d0e38a63a966f8e4fa81f", "spectral_scs": 0}, {"decision": "Inconclusive", "epoch": 6, "prev_hash": "385000288f92d9716ef1ed9b2948edafc73c769c667d0e38a63a966
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api/cognitive_witness_chain.body`.

### POST /api/v1/cognitive/tick

**Force immediate cognitive tick**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.cognitive.tick` (auth class `privileged`)

Forces an immediate cognitive tick outside the normal 30-second schedule. Computes spectral coherence on the current kNN graph, accumulates evidence, and appends a new receipt to the cognitive witness chain. Useful for testing or after bulk operations.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/cognitive/tick \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "components_completed": 31,
  "decision": "inconclusive",
  "epoch": 75,
  "partial": false,
  "receipt_hash": "13370976f4493e33de4d9e3a14bb285c53e7df274fd34eccfeb92bbe8e6ab0fd",
  "tick_time_us": 32
}
```

### GET /api/v1/cognitive/config

**Current cognitive container configuration**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.cognitive.config_get` (auth class `paired`)

Returns the cognitive container's configuration: whether it is enabled, tick interval (in optimizer cycles), slab size in bytes, and maximum retained receipts.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cognitive/config'
```

Response: HTTP 200

```json
{
  "enabled": true,
  "max_receipts": 1000,
  "slab_size": 524288,
  "tick_every_n_cycles": 3,
  "total_ticks": 5000
}
```

### PUT /api/v1/cognitive/config

**Update cognitive container configuration**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.cognitive.config_set` (auth class `privileged`)

Updates the cognitive container configuration. Supports: enabled (bool), tick_every_n_cycles (how often to tick relative to the optimizer loop), slab_size (memory slab in bytes), and max_receipts (receipt chain cap).

**Request:** JSON body. All five fields are required on this firmware: `enabled` (bool), `tick_every_n_cycles` (int), `slab_size` (bytes), `max_receipts` (int), `total_ticks` (int).

Example body from the explorer:

```json
{"enabled":true,"tick_every_n_cycles":3,"slab_size":524288,"max_receipts":1000}
```

**Finding:** The explorer's example body omits `total_ticks` and is rejected with 400.

**Captured on this device:**

Request (current values re-sent):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/cognitive/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"enabled": true, "tick_every_n_cycles": 3, "slab_size": 524288, "max_receipts": 1000}'
```

Response: HTTP 400

```json
{
  "error": "invalid config: missing field `total_ticks` at line 1 column 86"
}
```

Request (current values incl. total_ticks):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/cognitive/config \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"enabled": true, "tick_every_n_cycles": 3, "slab_size": 524288, "max_receipts": 1000, "total_ticks": 5000}'
```

Response: HTTP 200

```json
{
  "ok": true
}
```

## Import / Export

*Explorer heading: Import / Export - RVF file import and store export*

### POST /api/v1/store/import

**Import .rvf file from filesystem path**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.import` (auth class `privileged`)

Imports vectors from an .rvf file on the filesystem. The file must be placed on the Pi first (via SCP or USB drive). Validates dimension match (rejects with 409 on mismatch) and deduplicates by content hash. Returns imported/rejected counts.

**Request:** JSON body. `path`: absolute path of an `.rvf` file already on the Seed's filesystem.

Example body from the explorer:

```json
{"path":"/var/lib/cognitum/incoming/data.rvf"}
```

**Finding:** A path outside the allowlist returns 400 `invalid path`; a missing file returns 404.

**Captured on this device:**

Request (re-import own export (dedup expected)):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/tmp/claude-docs-export.rvf"}'
```

Response: HTTP 404

```json
{
  "error": "file not found: /tmp/claude-docs-export.rvf"
}
```

Request (missing file):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/tmp/does-not-exist.rvf"}'
```

Response: HTTP 404

```json
{
  "error": "file not found: /tmp/does-not-exist.rvf"
}
```

Request (path outside allowlist):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/etc/passwd"}'
```

Response: HTTP 400

```json
{
  "error": "invalid path: Operation not permitted (os error 1)"
}
```

Request (re-import own export):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/incoming/claude-docs-export.rvf"}'
```

Response: HTTP 404

```json
{
  "error": "file not found: /var/lib/cognitum/incoming/claude-docs-export.rvf"
}
```

### POST /api/v1/store/export

**Export current store as .rvf file**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.export` (auth class `paired`)

Exports the current vector store as a new .rvf file at the specified path. Only live (non-deleted) vectors are included. The exported file can be imported by another Cognitum Seed or used for backup.

**Request:** JSON body. `path`: absolute path on the Seed where the `.rvf` file should be written.

Example body from the explorer:

```json
{"path":"/tmp/export.rvf"}
```

**Finding:** Every path tried was rejected with `Operation not permitted`, including `/tmp/...` (the documented example), `/home/genesis/`, and several directories under `/var/lib/cognitum/`. Export by path did not work on this firmware over the API. `GET /store/sync` still returns all vectors as JSON.

**Captured on this device:**

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/tmp/claude-docs-export.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/incoming/claude-docs-export.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/home/genesis/claude-docs-export.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request:

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/claude-docs-export.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request (searching for an allowed export dir):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/exports/claude-docs.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request (searching for an allowed export dir):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/rvf-store/claude-docs-export.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request (searching for an allowed export dir):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "claude-docs.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: No such file or directory (os error 2)"
}
```

Request (searching for an allowed export dir):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"path": "/var/lib/cognitum/staging/claude-docs.rvf"}'
```

Response: HTTP 400

```json
{
  "error": "invalid export directory: Operation not permitted (os error 1)"
}
```

Request (no path):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{}'
```

Response: HTTP 400

```json
{
  "error": "invalid request: missing field `path` at line 1 column 2"
}
```

### GET /api/v1/store/import/formats

**Supported import formats and dimension info**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.import_formats` (auth class `paired`)

Returns the list of supported import formats (currently .rvf only), the store's current dimension, and total vector count. Use this to verify compatibility before importing.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/import/formats'
```

Response: HTTP 200

```json
{
  "current_dimension": 8,
  "current_epoch": 3651,
  "current_vectors": 1753,
  "formats": [
    "rvf"
  ],
  "notes": "Import via POST /store/import with {\"path\": \"/path/to/file.rvf\"}. Source dimension must match."
}
```

## Security

*Explorer heading: Security - SHA-256 witness, Ed25519 OTA, mTLS, rate limiting*

### GET /api/v1/security/status

**Auth method, protections, witness algorithm, build key**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.device.security` (auth class `paired`)

Returns comprehensive security status: authentication method (pairing/mTLS), witness hash algorithm (sha256), build key presence, rate limiter state, path validation, and boot integrity overview.

**Finding:** `auth_method` is `pairing_flag`. Rate limits: unpaired 2 req/s (burst 10), paired 20 req/s (burst 100), localhost 200 req/s (burst 1000). Body limit 64 KB (16 MB for OTA).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/security/status'
```

Response: HTTP 200

```json
{
  "auth_method": "pairing_flag",
  "boot_integrity": {
    "binary_ota": true,
    "dm_verity": "configured",
    "measured_boot": true,
    "rollback_support": true,
    "slot_ota": true
  },
  "build_key_configured": false,
  "firmware_build_key_present": false,
  "mtls_enabled": false,
  "paired": true,
  "pairing_window_open": false,
  "path_validation": "canonicalize_allowlist",
  "protections": {
    "firmware_signature_verification": true,
    "http_body_limit_bytes": 65536,
    "http_body_limit_ota_bytes": 16777216,
    "max_connections": 32,
    "private_key_exposure_guard": true,
    "rate_limiting": true,
    "sigterm_flush": true
  },
  "rate_limiter": {
    "blocked_clients": 0,
    "tiers": {
      "localhost": "200 req/s sustained, 1000 burst",
      "paired": "20 req/s sustained, 100 burst",
      "unpaired": "2 req/s sustained, 10 burst"
    },
    "tracked_clients": 1
  },
  "tls_enabled": true,
  "window_remaining_secs": 0,
  "witness_hash_algorithm": "sha256"
}
```

### GET /api/v1/security/build-key

**Build key configuration and public key hex**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.device.build_key` (auth class `paired`)

Returns whether a build key is configured and the hex-encoded public key. When configured, firmware updates require a valid Ed25519 signature matching this key.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/security/build-key'
```

Response: HTTP 200

```json
{
  "configured": false
}
```

### POST /api/v1/security/build-key

**Provision Ed25519 build key for OTA signing**

- Documented in: API Explorer
- Auth: write endpoint: bearer token **and** local (USB/localhost) access; MCP tool `seed.admin.build_key_provision` (auth class `dangerous`)

Provision the Ed25519 public key used to verify firmware signatures. Requires both bearer token auth AND localhost access (physical USB). Body: {"public_key_hex":"...64 hex chars..."}. Once set, all OTA updates must be signed with the matching private key.

**Request:** JSON body. `public_key_hex`: 64 hex characters (Ed25519 public key).

**Not called.** Permanent: once a build key is set, all OTA updates must be signed with it.

### GET /api/v1/firmware/status

**A/B slot info, boot count, rollback state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.firmware.status` (auth class `paired`)

Returns firmware slot layout (A/B), current active slot, boot count, and whether automatic rollback is available. Part of the sealed appliance (ADR-045) firmware management.

**Finding:** Slot B does not exist and `squashfs_ota` is false on this unit.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/firmware/status'
```

Response: HTTP 200

```json
{
  "active_slot": "a",
  "boot_cfg_format": "json",
  "boot_cfg_present": true,
  "boot_count": 0,
  "dm_verity": false,
  "dm_verity_configured": false,
  "firmware_version": "0.22.5",
  "inactive_slot": "b",
  "last_good_slot": "a",
  "max_boot_attempts": 3,
  "rollback_pending": false,
  "slot_a_device": "/dev/mmcblk0p2",
  "slot_a_exists": true,
  "slot_a_hash": "",
  "slot_a_verity_root": "",
  "slot_b_device": "/dev/mmcblk0p3",
  "slot_b_exists": false,
  "slot_b_hash": "",
  "slot_b_verity_root": "",
  "squashfs_ota": false
}
```

### POST /api/v1/firmware/update

**Ed25519-verified OTA firmware update**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.firmware.update` (auth class `dangerous`)

Upload new firmware binary with Ed25519 signature verification. Two modes: (1) detached signature via X-Signature header (hex-encoded), or (2) inline with X-Signed: true header where last 64 bytes are the signature. Writes to inactive slot and reboots.

**Request:** Raw firmware binary body. Signature either in the `X-Signature` header (hex) or appended as the last 64 bytes with `X-Signed: true`.

**Not called.** Writes firmware to the inactive slot and reboots.

### GET /api/v1/boot/measurements

**Measured boot hashes and integrity**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.firmware.boot_measurements` (auth class `paired`)

Returns SHA-256 measurements of boot components (kernel, rootfs, agent binary) for software-based measured boot. Allows verification that the running system matches expected hashes.

**Finding:** `rootfs_slot_a` is not measured (file not found) and `expected_hashes_available` is false, so the measured-boot chain cannot be checked against reference values on this unit.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/boot/measurements'
```

Response: HTTP 200

```json
{
  "chain_hash": "f10ac1db662a7eff5e38d1ff3249958acbdca7da1c9794bf00338a2157b65acc",
  "expected_hashes_available": false,
  "measured_at": 1778828208,
  "measurements": [
    {
      "component": "kernel",
      "hash": "133f48152c13a7c6fe5ec1f76fddea963f12fd8b24dd51cf19c1d89f56fa523e",
      "measured": true,
      "path": "/boot/firmware/kernel8.img",
      "size_bytes": 9678820
    },
    {
      "component": "rootfs_slot_a",
      "error": "open /opt/cognitum/rootfs-a.squashfs: No such file or directory (os error 2)",
      "hash": "",
      "measured": false,
      "path": "/opt/cognitum/rootfs-a.squashfs",
      "size_bytes": 0
    },
    {
      "component": "agent_binary",
      "hash": "61b504cd1b3c22cca85d9d510a0f3517d6704ba9e70c29f9f5f59b5b77c15b1b",
      "measured": true,
      "path": "/opt/cognitum/cognitum-agent",
      "size_bytes": 7015752
    }
  ],
  "tamper_detected": [],
  "virtual_mode": false
}
```

## Sync & Swarm

*Explorer heading: Sync & Swarm - Epoch-based delta sync and peer discovery*

### GET /api/v1/store/sync?since_epoch=N

**Delta pull — only changes since epoch N**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.store.sync_pull` (auth class `paired`)

Returns vectors added and IDs deleted since the given epoch. Omit since_epoch for a full sync (backward compatible). Response includes is_delta: true, vectors, deletions, and current_epoch.

**Request:** Query parameter `since_epoch` (integer). Omit it for a full sync.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/sync?since_epoch=3640'
```

Response: HTTP 200

```json
{
  "current_epoch": 3651,
  "deletions": [],
  "from_epoch": 3640,
  "is_delta": true,
  "vectors": [
    [
      9035264628458616844,
      [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    ],
    [
      18446744073709551615,
      [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    ]
  ],
  "witness_head": "38884f31127fecba55d3f7a3fc6460a6211e11204aa7faf18a8ed9f98b9251e9"
}
```

Request (find ids created by this test):

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/store/sync?since_epoch=3651'
```

Response: HTTP 200

```json
{
  "current_epoch": 3655,
  "deletions": [],
  "from_epoch": 3651,
  "is_delta": true,
  "vectors": [
    [
      990001,
      [
        0.10999999940395355,
        0.2199999988079071,
        0.33000001311302185,
        0.4399999976158142,
        0.550000011920929,
        0.6600000262260437,
        0.7699999809265137,
        0.8799999952316284
      ]
    ],
    [
      990002,
      [
        0.8999999761581421,
        0.800000011920929,
        0.699999988079071,
        0.6000000238418579,
        0.5,
        0.4000000059604645,
        0.30000001192092896,
        0.20000000298023224
      ]
    ],
    [
      2112017569995710505,
      [
        0.5,
        0.5,
        0.5,
        0.5,
        0.5,
        0.5,
        0.5,
        0.25
      ]
    ]
  ],
  "witness_head": "8b1a4e12affb66efb2e7f461138bf81e847f7682b009488baf1b4f7c6cbe1914"
}
```

### POST /api/v1/store/sync

**Delta push — ingest vectors and deletions from peer**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.store.sync_push` (auth class `privileged`)

Push vectors and deletions from a peer device. Accepts vectors, deletions, source_device_id, and source_epoch. Ingests via batch, applies deletions, records peer sync state.

**Request:** JSON body. `vectors` (array of `[id, [f32...]]`), `deletions` (array of IDs), `source_device_id` (string), `source_epoch` (integer).

Example body from the explorer:

```json
{"vectors":[],"deletions":[],"source_device_id":"peer-uuid","source_epoch":0}
```

**Finding:** An empty push still advanced the epoch and registered `docs-test` as a peer in `/sync/stats`.

**Captured on this device:**

Request (empty delta push):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/sync \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"vectors": [], "deletions": [], "source_device_id": "docs-test", "source_epoch": 0}'
```

Response: HTTP 200

```json
{
  "accepted": true,
  "deleted": 0,
  "epoch": 3657,
  "ingested": 0,
  "rejected": 0,
  "witness_head": "bf58622ec08f03a1b025b16d3d9ded36ed3319e99833f77d27d6d55efca0ee63"
}
```

### GET /api/v1/swarm/status

**Peer count, discovery state, current epoch**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.swarm.status` (auth class `paired`)

Returns the swarm status: device ID, number of known peers, whether discovery is active, current epoch, total vectors, and uptime.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/swarm/status'
```

Response: HTTP 200

```json
{
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "discovery_active": false,
  "epoch": 3651,
  "peer_count": 0,
  "total_vectors": 1753,
  "uptime_secs": 1955
}
```

### GET /api/v1/swarm/peers

**List known peers**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.swarm.peers.list` (auth class `paired`)

Returns all known peers with their addresses, last-seen timestamps, and sync state. Alias for /api/v1/peers.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/swarm/peers'
```

Response: HTTP 200

```json
{
  "count": 0,
  "discovery_active": false,
  "peers": []
}
```

### GET /api/v1/sync/delta

**ADR-040 delta pull: vectors/deletions since given epoch**

- Documented in: User Guide
- Auth: MCP tool `seed.delta.sync_pull` (auth class `paired`)

**Finding:** Unlike `/store/sync`, each vector is an object with `metadata` and `source_epoch` (398 KB for the full store).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sync/delta'
```

Response: HTTP 200

```json
{"source_device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682", "vectors": [{"id": 10302729586686596762, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=1,hash=eb2ac69c1b1ed1ab22b1564b4a3a51c8f3a21c07ece590e4e5956ed4ac301c9d"}}], "source_epoch": 3651}, {"id": 7540844832768980995, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=2,hash=6e4f34094c6745b48944e1e4e4915559ecc5f888c45350776d9abf3285f74412"}}], "source_epoch": 3651}, {"id": 5174041243913606634, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=3,hash=d0e813338f9c535e8ed9ed7e1e2d20db1897780a4a740c0eb9ed700f5ca99e4f"}}], "source_epoch": 3651}, {"id": 13369986027244042128, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=4,hash=73b45ff6c4586c0daf4f8c6e51ba1a6086600bb14b91db863239befab5531923"}}], "source_epoch": 3651}, {"id": 5120262281838740485, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=5,hash=c937a229aab5b63fdc6f5b66cf1d9422714780635fb4f685220e3d83af18e5ba"}}], "source_epoch": 3651}, {"id": 15652949499162880814, "vector": [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], "metadata": [{"field_id": 255, "value": {"String": "cognitive:epoch=6,hash=385000288f92d9716ef1ed9b2948e
```

*Shortened to 1,500 characters.* Full response: `docs/raw/api2/_api_v1_sync_delta.body`.

### POST /api/v1/sync/delta

**ADR-040 delta push: send vectors + deletions to peer**

- Documented in: User Guide
- Auth: MCP tool `seed.delta.sync_push` (auth class `privileged`)

**Request:** JSON body. `source_device_id` is required (from the error message); the guide describes it as vectors + deletions.

**Captured on this device:**

Request (empty body):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/sync/delta \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: missing field `source_device_id` at line 1 column 2"
}
```

### GET /api/v1/peers

**List known multi-seed peers with last-seen timestamps**

- Documented in: User Guide
- Auth: MCP tool `seed.swarm.peers.detail` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/peers'
```

Response: HTTP 200

```json
{
  "count": 0,
  "discovery_active": false,
  "peers": []
}
```

### POST /api/v1/peers/sync

**Push vector sync to a peer seed**

- Documented in: User Guide
- Auth: MCP tool `seed.swarm.peers.sync` (auth class `privileged`)

**Request:** JSON body. `device_id` is required (from the error message).

**Captured on this device:**

Request (empty body, no peers):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/peers/sync \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{}'
```

Response: HTTP 400

```json
{
  "error": "invalid JSON: missing field `device_id` at line 1 column 2"
}
```

### GET /api/v1/sync/stats

**Delta sync bandwidth metrics (vectors sent/received, bytes)**

- Documented in: User Guide
- Auth: MCP tool `seed.swarm.sync_stats` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sync/stats'
```

Response: HTTP 200

```json
{
  "estimated_bytes_saved": 337824,
  "peers": [],
  "total_peers": 0,
  "total_syncs": 4,
  "total_vectors_received": 0,
  "total_vectors_sent": 3519
}
```

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/sync/stats'
```

Response: HTTP 200

```json
{
  "estimated_bytes_saved": 337824,
  "peers": [
    {
      "device_id": "docs-test",
      "last_sync_time": 1778830426,
      "last_synced_epoch": 0
    }
  ],
  "total_peers": 1,
  "total_syncs": 4,
  "total_vectors_received": 0,
  "total_vectors_sent": 3519
}
```

### GET /api/v1/cluster/health

**Cluster status: peer count, sync age, discovery state**

- Documented in: User Guide
- Auth: MCP tool `seed.device.cluster_health` (auth class `paired`)

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/cluster/health'
```

Response: HTTP 200

```json
{
  "auto_sync_interval_secs": 60,
  "cluster_enabled": true,
  "discovery_active": false,
  "last_sync_attempt": 1778830248,
  "peer_count": 0,
  "peers": []
}
```

## WiFi

*Explorer heading: WiFi - Wireless network management*

### GET /api/v1/wifi/status

**WiFi connection state**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.wifi.status` (auth class `paired`)

Returns current WiFi connection status, SSID, signal strength, and IP address if connected.

**Finding:** The Seed is not connected to WiFi. Cog installation and firmware updates need it.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/wifi/status'
```

Response: HTTP 200

```json
{
  "connection": "",
  "interface": "wlan0",
  "saved_networks": [
    "Islander_Admin",
    "Islander_Guest"
  ],
  "state": "disconnected"
}
```

### GET /api/v1/wifi/scan

**Scan for available networks**

- Documented in: API Explorer
- Auth: none; MCP tool `seed.wifi.scan` (auth class `privileged`)

Scans for visible WiFi networks and returns SSIDs, signal strength, and security type. Returns empty list in virtual mode.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/wifi/scan'
```

Response: HTTP 200

```json
{
  "count": 9,
  "networks": [
    {
      "frequency": "2462 MHz",
      "security": "WPA2",
      "signal": 100,
      "ssid": "SENYARDS"
    },
    {
      "frequency": "2432 MHz",
      "security": "WPA2 WPA3",
      "signal": 65,
      "ssid": "TMOBILE-9F98"
    },
    {
      "frequency": "2412 MHz",
      "security": "WPA2",
      "signal": 64,
      "ssid": "Midtown"
    },
    {
      "frequency": "2412 MHz",
      "security": "WPA2",
      "signal": 62,
      "ssid": "Midtown-C"
    },
    {
      "frequency": "2412 MHz",
      "security": "WPA2",
      "signal": 60,
      "ssid": "SCION"
    },
    {
      "frequency": "2412 MHz",
      "security": "",
      "signal": 59,
      "ssid": "Midtown Guests"
    },
    {
      "frequency": "2412 MHz",
      "security": "WPA2 WPA3",
      "signal": 40,
      "ssid": "TMOBILE-4E8E"
    },
    {
      "frequency": "2412 MHz",
      "security": "WPA2",
      "signal": 32,
      "ssid": "SpectrumSetup-1F92"
    },
    {
      "frequency": "2437 MHz",
      "security": "WPA2",
      "signal": 27,
      "ssid": "Awesometown"
    }
  ]
}
```

### POST /api/v1/wifi/connect

**Connect to a WiFi network**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication); MCP tool `seed.wifi.connect` (auth class `dangerous`)

Connect to a WiFi network by SSID and password. Requires pairing. On success, the device will be reachable at cognitum.local via mDNS.

**Request:** JSON body. `ssid` (string), `password` (string).

Example body from the explorer:

```json
{"ssid":"MyNetwork","password":"secret"}
```

**Not called.** Needs your WiFi password and changes the device's network state.

### POST /api/v1/wifi/disconnect

**Forget/disconnect a saved WiFi network**

- Documented in: User Guide page script
- Auth: not stated

**Request:** JSON body. `ssid` (string), as sent by the User Guide page.

**Not called.** Would remove one of your saved networks.

## Mesh Overlay

*Explorer heading: Mesh Overlay - Secure peer-to-peer connectivity (ADR-084)*

### GET /api/v1/mesh/status

**Overlay status: registration, NAT type, connected peers**

- Documented in: API Explorer
- Auth: none

Returns mesh overlay status: registration state with control plane, overlay IP (100.64.x.x), public endpoint from STUN, NAT type classification, connected peer count, bytes sent/received, binary hash for attestation, and uptime.

**Finding:** `registration: Failed`; consistent with the device having no internet.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/mesh/status'
```

Response: HTTP 200

```json
{
  "enabled": true,
  "registration": "Failed",
  "overlay_ip": "100.107.34.160",
  "public_endpoint": null,
  "nat_type": null,
  "connected_peers": 0,
  "total_bytes_sent": 0,
  "total_bytes_received": 0,
  "uptime_secs": 1957,
  "binary_hash": "sha256:61b504cd1b3c22cca85d9d510a0f3517d6704ba9e70c29f9f5f59b5b77c15b1b",
  "attestation_status": "not_reported"
}
```

### GET /api/v1/mesh/peers

**List connected mesh peers with overlay IPs and state**

- Documented in: API Explorer
- Auth: none

Returns all mesh peers discovered via the control plane. Each peer includes device_id, hostname, overlay IP, connection state (IDLE/PROBING/DIRECT/RELAYED), latency, and bytes transferred. Peers are added from control plane heartbeat responses.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/mesh/peers'
```

Response: HTTP 200

```json
{
  "count": 0,
  "peers": []
}
```

### GET /api/v1/mesh/security

**Security config, feature flags, and all 7 disable methods**

- Documented in: API Explorer
- Auth: none

Shows mesh security posture: enabled state, remote access flag, 0-RTT setting, control plane connectivity, relay config, max peers, connected count, and all 7 methods to disable mesh (CLI flags, config file, runtime API, systemd).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/mesh/security'
```

Response: HTTP 200

```json
{
  "0rtt_enabled": false,
  "connected_peers": 0,
  "control_plane_connected": true,
  "disable_methods": {
    "cli_full_disable": "--no-mesh (disables all mesh networking)",
    "cli_local_only": "--mesh-local-only (LAN only, no cloud/relay)",
    "cli_no_remote": "--no-remote (disables remote shell/UI, keeps sync)",
    "config_file": "Set \"enabled\": false in /var/lib/cognitum/mesh-config.json",
    "permanent_remove": "rm /var/lib/cognitum/mesh-config.json && sudo systemctl restart cognitum-agent",
    "runtime_api": "POST /api/v1/mesh/disable (localhost only)",
    "systemd": "sudo systemctl stop cognitum-agent (stops everything)"
  },
  "max_peers": 20,
  "mesh_enabled": true,
  "relay_configured": true,
  "remote_access_enabled": true
}
```

### POST /api/v1/mesh/disable

**Disable mesh at runtime (localhost only)**

- Documented in: API Explorer
- Auth: none

Immediately disables the mesh overlay without restarting the agent. Only accessible from localhost (127.0.0.1) or USB (169.254.42.x). Re-enable with POST /api/v1/mesh/enable.

**Not called.** Changes networking state.

### POST /api/v1/mesh/enable

**Re-enable mesh at runtime (localhost only)**

- Documented in: User Guide
- Auth: not stated

**Not called.** Changes networking state.

### POST /api/v1/mesh/send

**Send message to a remote peer (target + payload)**

- Documented in: User Guide
- Auth: not stated

**Not called.** No peers to send to; sends data off-device.

### GET /api/v1/mesh/resolve/{name}

**Resolve peer hostname to overlay IP**

- Documented in: User Guide
- Auth: not stated

**Request:** Path parameter `name`: peer hostname.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/mesh/resolve/cognitum'
```

Response: HTTP 200

```json
{
  "name": "cognitum",
  "overlay_ip": null,
  "device_id": null,
  "resolved": false
}
```

## Cog Store

*Explorer heading: Cog Store - Application modules (88 cogs available) • Open Store →*

### GET /api/v1/apps

**List installed cogs with status and PID**

- Documented in: API Explorer
- Auth: none

Returns all installed cogs in /var/lib/cognitum/apps/. Each entry includes cog ID, installed status, running state, PID (if active), and binary path. Max 3 concurrent cogs enforced.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/apps'
```

Response: HTTP 200

```json
{
  "installed": [],
  "count": 0
}
```

### GET /api/v1/apps/available

**Browse 88 cogs from cloud registry**

- Documented in: API Explorer
- Auth: none

Fetches the live cog registry from storage.googleapis.com/cognitum-apps/app-registry.json. Returns 88 cogs across categories: health, security, industrial, smart home, AI/ML, trading. Each includes name, description, version, size, and difficulty. Requires internet (WiFi).

**Finding:** Needs internet; offline it returns `could not fetch registry`.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/apps/available'
```

Response: HTTP 200

```json
{
  "error": "could not fetch registry"
}
```

### POST /api/v1/apps/install

**Install a cog from cloud**

- Documented in: API Explorer
- Auth: write endpoint: bearer token (not enforced over USB, see Authentication)

Downloads and installs a cog binary from the cloud registry. Requires pairing. The cog is saved to /var/lib/cognitum/apps/{id}/ and can be started with POST /api/v1/apps/{id}/start.

**Request:** JSON body. `id`: cog ID from the registry, for example `"presence"`.

Example body from the explorer:

```json
{"id":"presence"}
```

**Finding:** With no internet the device returns 503 and names the host it needs (`storage.googleapis.com`). Nothing is installed.

**Captured on this device:**

Request (device has no internet):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/apps/install \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"id": "presence"}'
```

Response: HTTP 503

```json
{
  "error": "network error reaching storage.googleapis.com — check WiFi connection",
  "id": "presence",
  "binary": false,
  "reason": "DNS resolve storage.googleapis.com: failed to lookup address information: Temporary failure in name resolution"
}
```

### POST /api/v1/apps/{id}/start

**Start an installed cog**

- Documented in: Cog Store page script
- Auth: not stated

**Captured on this device:**

Request (not installed):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/apps/presence/start \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 404

```json
{
  "error": "cog 'presence' not installed"
}
```

### POST /api/v1/apps/{id}/stop

**Stop a running cog**

- Documented in: Cog Store page script
- Auth: not stated

**Finding:** Returns 200 `not_running` for a cog that is not installed.

**Captured on this device:**

Request (not installed):

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/apps/presence/stop \
  -H 'Authorization: Bearer $SEED_TOKEN'
```

Response: HTTP 200

```json
{
  "id": "presence",
  "status": "not_running"
}
```

### GET /api/v1/apps/{id}/config

**Read a cog's effective configuration**

- Documented in: Cog Store page script
- Auth: not stated

**Finding:** Returns the same default object for any ID, including IDs that do not exist.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/apps/presence/config'
```

Response: HTTP 200

```json
{
  "id": "presence",
  "interval": 10,
  "threshold": 2.5,
  "enabled": true
}
```

### PUT /api/v1/apps/{id}/config

**Write configuration values for a cog**

- Documented in: MCP tool seed.cogs.config_set
- Auth: not stated

**Not called.** No cog is installed; would write config for a cog that does not exist.

### GET /api/v1/apps/{id}/logs

**Recent stdout/stderr lines of a cog**

- Documented in: Cog Store page script
- Auth: not stated

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/apps/presence/logs'
```

Response: HTTP 200

```json
{
  "errors": [],
  "id": "presence",
  "output": []
}
```

### POST /api/v1/apps/{id}/console

**Run an allowed_commands entry on a cog**

- Documented in: MCP tool seed.cogs.console
- Auth: not stated

**Not called.** No cog is installed.

### DELETE /api/v1/apps/{id}

**Remove an installed cog**

- Documented in: Cog Store page script
- Auth: not stated

**Not called.** No cog is installed.

### GET /api/v1/csi/nodes

**List ESP32 CSI nodes connected to the Seed**

- Documented in: Cog Store page script (ESP32 wizard)
- Auth: not stated

**Finding:** Returns 404 on this firmware, although the Cog Store's ESP32 wizard polls it. It may only exist once a CSI source or cog is running; this could not be determined.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/csi/nodes'
```

Response: HTTP 404

```json
{
  "error": "not found"
}
```

## Network

### GET /api/v1/network/status

**Combined network state: setup AP, USB, WiFi, internet**

- Documented in: User Guide page script
- Auth: not stated

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/network/status'
```

Response: HTTP 200

```json
{
  "internet": false,
  "setup_wifi": {
    "active": false
  },
  "usb": {
    "connected": true,
    "ip": "169.254.42.1"
  },
  "wifi": {
    "connected": false,
    "ip": "",
    "ssid": ""
  }
}
```

### GET /api/v1/network/internet-check

**Test internet connectivity (DNS + HTTP)**

- Documented in: User Guide
- Auth: not stated

**Finding:** The device is offline (`reachable: false`).

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/network/internet-check'
```

Response: HTTP 200

```json
{
  "dns": false,
  "http": false,
  "latency_ms": null,
  "reachable": false
}
```

### GET /api/v1/network/setup-wifi/credentials

**SSID and password of the Setup WiFi access point**

- Documented in: User Guide
- Auth: not stated

**Finding:** 404 while the Setup access point is not active.

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/network/setup-wifi/credentials'
```

Response: HTTP 404

```json
{
  "error": "Setup WiFi not active and no cached credentials"
}
```

### POST /api/v1/network/setup-wifi/enable

**Start the Cognitum-Setup-XXXX access point**

- Documented in: User Guide
- Auth: not stated

**Not called.** Starts a WiFi access point on the device.

### POST /api/v1/network/setup-wifi/disable

**Stop the Setup access point**

- Documented in: User Guide page script
- Auth: not stated

**Not called.** Changes networking state.

### GET /api/v1/network/mesh/status

**Local WiFi mesh state: auto-mesh, password set, peers**

- Documented in: User Guide page script
- Auth: not stated

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/network/mesh/status'
```

Response: HTTP 200

```json
{
  "ap_active": false,
  "auto_mesh": false,
  "connected_to_seed": false,
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "has_mesh_password": false,
  "peer_count": 0,
  "peers": []
}
```

### GET /api/v1/network/mesh/discover

**Scan WiFi for nearby Seeds with Setup WiFi active**

- Documented in: User Guide page script
- Auth: not stated

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/network/mesh/discover'
```

Response: HTTP 200

```json
{
  "count": 0,
  "seeds": []
}
```

### POST /api/v1/network/mesh/join

**Join another Seed's mesh by SSID**

- Documented in: User Guide page script
- Auth: not stated

**Request:** JSON body. `ssid` (string), as sent by the User Guide page.

**Not called.** Changes networking state.

### POST /api/v1/network/mesh/auto

**Enable or disable auto-mesh**

- Documented in: User Guide page script
- Auth: not stated

**Request:** JSON body. `enabled` (bool), as sent by the User Guide page.

**Not called.** Changes networking state.

### POST /api/v1/network/mesh/password

**Set the fleet (mesh) password**

- Documented in: User Guide page script
- Auth: not stated

**Request:** JSON body. `password` (string), as sent by the User Guide page.

**Not called.** Sets a persistent fleet password.

## Framework

### GET /api/v1/framework/settings

**Framework defaults: sensor source, pairing window, auto-update**

- Documented in: Framework page
- Auth: not stated

**Captured on this device:**

Request:

```bash
curl -sk 'https://169.254.42.1:8443/api/v1/framework/settings'
```

Response: HTTP 200

```json
{
  "sensor_source": "auto",
  "pair_window": "5m",
  "auto_update": true,
  "esp32_udp_port": 5006
}
```

### PUT /api/v1/framework/settings

**Save framework defaults**

- Documented in: Framework page
- Auth: not stated

**Request:** JSON body. `sensor_source` (`auto`, `seed-stream` or `esp32-udp`), `pair_window`, `auto_update` (bool), `esp32_udp_port` (integer).

**Captured on this device:**

Request (current values re-sent):

```bash
curl -sk -X PUT https://169.254.42.1:8443/api/v1/framework/settings \
  -H 'Authorization: Bearer $SEED_TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{"sensor_source": "auto", "pair_window": "5m", "auto_update": true, "esp32_udp_port": 5006}'
```

Response: HTTP 200

```json
{
  "path": "/var/lib/cognitum/framework-settings.json",
  "saved": true
}
```

## Endpoints that were not called

Requests over USB run without authentication, so these would have taken effect immediately. They are documented above from the device's own text.

| Method | Path | Why it was not called |
|---|---|---|
| POST | `/api/v1/upgrade/apply` | Replaces the running firmware binary and restarts the service. |
| POST | `/api/v1/firmware/update` | Writes firmware to the inactive slot and reboots. |
| POST | `/api/v1/ota/check-now` | Can download and apply a firmware update and restart the service. |
| POST | `/api/v1/security/build-key` | Permanent: once a build key is set, all OTA updates must be signed with it. |
| POST | `/api/v1/thermal/characterize` | Runs the CPU at each frequency step for ~30 s and persists the result; changes the governor's frequency cap. |
| POST | `/api/v1/wifi/connect` | Needs your WiFi password and changes the device's network state. |
| POST | `/api/v1/wifi/disconnect` | Would remove one of your saved networks. |
| POST | `/api/v1/mesh/disable` | Changes networking state. |
| POST | `/api/v1/mesh/enable` | Changes networking state. |
| POST | `/api/v1/mesh/send` | No peers to send to; sends data off-device. |
| POST | `/api/v1/network/setup-wifi/enable` | Starts a WiFi access point on the device. |
| POST | `/api/v1/network/setup-wifi/disable` | Changes networking state. |
| POST | `/api/v1/network/mesh/join` | Changes networking state. |
| POST | `/api/v1/network/mesh/auto` | Changes networking state. |
| POST | `/api/v1/network/mesh/password` | Sets a persistent fleet password. |
| PUT | `/api/v1/sensor/embedding/config` | Rewrites the sensor pipeline configuration; a partial body could drop the configured drivers. |
| PUT | `/api/v1/sensor/reflex/rules` | Rewrites the reflex rules that drive the GPIO outputs. |
| POST | `/api/v1/sensor/actuator/fire/{n}` | Drives a GPIO output. One configured relay is on GPIO 27, which the hardware table lists as the factory-reset button line. |
| POST | `/api/v1/profiles` | Creates a persistent profile and no delete endpoint is documented. |
| PUT | `/api/v1/apps/{id}/config` | No cog is installed; would write config for a cog that does not exist. |
| POST | `/api/v1/apps/{id}/console` | No cog is installed. |
| DELETE | `/api/v1/apps/{id}` | No cog is installed. |

## Non-API pages served by the device

| Path | Content |
|---|---|
| `/` | API Explorer (99 endpoint cards with Send buttons). Unknown non-API paths also return this page. |
| `/guide` | User Guide, 207 KB. Converted to Markdown in `02-device-user-guide.md`. |
| `/framework` | Framework page: identity card, MCP connection helper, ESP32 firmware link, mesh and OTA status, WASM demos, settings. |
| `/store`, `/cogs` | Cog Store with the embedded 80-entry catalog and the ESP32 setup wizard. See `04-cog-store-and-esp32.md`. |
| `/mcp` | GET returns a JSON hint; POST is the MCP JSON-RPC endpoint. |
| `/static/wasm/rvlite.js`, `rvlite_bg.wasm`, `rulake_wasm.js`, `rulake_wasm_bg.wasm` | Browser WASM modules (vector DB and brute-force kNN with witnesses). |
| `/favicon.svg` | Icon. |
| `/health`, `/metrics`, `/api/v1`, `/api/v1/` | 404. |

`https://seed.cognitum.one/` serves a static copy of these same pages; its scripts redirect API calls to `http://169.254.42.1`.
