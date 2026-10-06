# Cognitum SDKs, APIs and MCP — everything published on the website

Retrieved 2026-10-06 from `cognitum.one`, `seed.cognitum.one` and `api.cognitum.one`. Nothing here was read from a physical device.

**How to read this document**

- Sections 1–10 are a structured digest with the source URL under each heading. Nothing was filled in from general knowledge.
- The Appendices reproduce the sources verbatim: every code sample on `/sdks/python`, `/sdks/javascript`, `/sdks/rust`, `/sdks/claude-code`, `/developers`, `/api`, `/mcp`; every endpoint card of the device API Explorer; the device guide's API tables; the cloud OpenAPI operations; the MCP tool catalogs with input schemas; `robots.txt`, the manifest and the agent guide.
- Page copy from `www.cognitum.one` was extracted from the JavaScript bundle (the site is a single-page app with no prerendered HTML), so text order follows the bundle. In those extracts the template `${…}` holding the API base was resolved to `https://api.cognitum.one`, and SDK version placeholders were resolved from the bundle's version snapshot.

---

## 1. The most important thing: there are four different surfaces

The website uses "the API" and "12 MCP tools" for several unrelated things. They must not be confused.

| # | Surface | Where it runs | Base URL | Auth | Documented at |
|---|---|---|---|---|---|
| 1 | **Seed device REST API** | On the Seed | `http://169.254.42.1/api/v1/…` (USB, port 80), `https://169.254.42.1:8443/api/v1/…`, `https://cognitum.local:8443/api/v1/…`, or the Seed's WiFi IP | Reads: none. Writes: `Authorization: Bearer <pairing token>`. USB / localhost / Setup-AP origins are trust-bypassed | https://seed.cognitum.one/ (API Explorer) and https://seed.cognitum.one/guide — a static mirror of what the device serves |
| 2 | **Seed device MCP** | On the Seed | `POST http://169.254.42.1/mcp` or `https://169.254.42.1:8443/mcp` (Streamable HTTP, JSON-RPC 2.0) | Auth classes public / paired / privileged / dangerous | https://seed.cognitum.one/guide#mcp, https://seed.cognitum.one/framework |
| 3 | **Cognitum cloud REST API** | Cognitum's cloud | `https://api.cognitum.one/v1/…` | `X-API-Key: cog_…`, or Firebase ID token `Authorization: Bearer`, or OAuth, or Ed25519 device signature | https://cognitum.one/api, https://api.cognitum.one/v1/openapi |
| 4 | **Cognitum cloud MCP** | Cognitum's cloud | `https://api.cognitum.one/v1/mcp/sse` (also `/v1/mcp`) | public tools need none; others `X-API-Key` or OAuth 2.1 | https://cognitum.one/mcp, https://api.cognitum.one/v1/mcp/tools |

The cloud API and cloud MCP are about commerce, accounts, hosted inference and fleet registration (catalog, orders, leads, API keys, chat completions, …). **They do not expose a Seed's sensor or presence data.** For presence detection the relevant surfaces are 1 and 2, plus the SDKs' `seed` clients.

The pages `/api` and `/developers` describe themselves as a "pre-release source contract, not a live-service attestation" and state "Staging and live validation are pending" throughout.

---

## 2. Machine-readable files advertised in robots.txt

Source: https://cognitum.one/robots.txt (verbatim in Appendix A)

| File | Result |
|---|---|
| `/.well-known/cognitum-manifest.json` | Real JSON, 4,052 bytes. Verbatim in Appendix B. |
| `/.well-known/agent-guide.md` | Real Markdown, 2,359 bytes. Verbatim in Appendix C. |
| `/.well-known/openapi.json` | **Not served.** Returns the SPA HTML shell (27,815 bytes, `text/html`). |
| `/.well-known/mcp-tools.json` | **Not served.** Returns the SPA HTML shell. |
| `/.well-known/health.json` | **Not served.** Returns the SPA HTML shell. |

`robots.txt` also names a second sitemap, `https://cognitum.one/team-sitemap.xml` (42 team profile URLs), disallows `/api/private/`, `/admin/`, `/dashboard/`, and says: "Authenticate via /api/auth using API key or JWT" and "Connect to Seed devices on local network via cognitum.local". No `/api/auth` endpoint is documented elsewhere.

What the manifest and agent guide say about integration (verbatim values):

- `agent_integration.mcp.tools_count`: 12; compatible agents: Claude Code (Anthropic), Codex (OpenAI), Gemini Code Assist (Google), GitHub Copilot, Custom MCP clients.
- `agent_integration.rest_api.base_url`: `https://cognitum.local/api/v1/`; `auth`: "API key or JWT".
- `agent_integration.vector_search`: capacity "100K+ vectors", latency "<1ms", index "HNSW".
- `security`: signatures Ed25519, "Append-only witness chain", data residency "On-device only", encryption "AES-256 at rest", "No telemetry, no cloud sync unless explicitly enabled".

The agent guide's 12 MCP tool names: `vector_store`, `vector_search`, `vector_delete`, `sensor_read`, `sensor_history`, `witness_append`, `witness_query`, `device_status`, `baseline_get`, `anomaly_list`, `config_get`, `config_set`. Its REST section: base `https://cognitum.local/api/v1/`, "Auth: API key in X-Api-Key header", endpoints `GET /vectors/search?q={query}&limit=10`, `POST /vectors`, `GET /sensors`, `GET /sensors/{id}/readings`, `GET /witness/chain`, `GET /device/status`.

**These do not match the device's own documentation.** No input schemas for the twelve names are published anywhere (the file that should hold them, `mcp-tools.json`, is not served), and the device guide and API Explorer list different tool names and different paths (sections 3 and 4). Only `GET /witness/chain` exists in both. Treat the agent guide as marketing-level and the device guide as the working reference.

---

## 3. Seed device REST API

Sources: https://seed.cognitum.one/ (API Explorer) · https://seed.cognitum.one/guide · https://seed.cognitum.one/store · https://cognitum.one/sdks/claude-code

Complete listings: **Appendix D** (every endpoint card with long description and example body), **Appendix E** (the guide's reference tables), **Appendix G** (pairing), **Appendix H** (cog and CSI endpoints as used by the store page).

### 3.1 Transport and authentication

- HTTP on port 80 "works immediately on first boot". HTTPS on port 8443 after the Seed has provisioned its certificate; the certificate is signed by a Cognitum Device CA that the client has to trust (installers in the `trust/` folder of the `COGNITUM` USB drive; or `curl -k`).
- "Read endpoints work without authentication; write endpoints require a bearer token."
- Pairing: `POST /api/v1/pair/window` (opens a 30-second window) then `POST /api/v1/pair` with `{"client_name":"my-laptop"}`; the response carries a 256-bit token shown once. Use `Authorization: Bearer <token>`.
- Trust-bypassed origins (no token needed): USB `169.254.x.x`, localhost `127.x.x.x`, IPv6 link-local `fe80::`, Setup WiFi AP `192.168.4.x`.
- Error bodies quoted in the guide: `{"error":"Bearer token required for WiFi access. Pair via USB first."}`, `{"error":"pairing window can only be opened from localhost, USB, or Setup WiFi AP"}`, `{"error":"pairing window closed — open with POST /pair/window from USB first"}`. 401 = missing/invalid token; 403 = window not open or per-endpoint rule; 409 = import dimension mismatch; 400 = `"dimension mismatch: expected 8, got 16"`; sensor endpoints return 404 in `--virtual` mode; mesh endpoints return 404 when the mesh feature is not compiled.
- Security layer notes: GCRA rate limiter with auth-failure blocking; mTLS auto-enabled when `/var/lib/cognitum/tls/client-ca.pem` exists; `Origin` validated on `/mcp` (allowed: localhost, 169.254.42.1, cognitum.local, file://).
- HTTP body limit 64 KB (16 MB for the firmware upload endpoint).

Pairing with curl (verbatim from the guide):

```
# Step 1: Open pairing window (USB, Setup WiFi, or LAN when unpaired)
curl -s -X POST http://cognitum.local/api/v1/pair/window

# Step 2: Pair and receive token
curl -s -X POST http://cognitum.local/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"client_name":"my-laptop"}'

# Step 3: Use token in subsequent requests
curl -s -X POST http://cognitum.local/api/v1/store/ingest \
  -H 'Authorization: Bearer <your-token>' \
  -H 'Content-Type: application/json' \
  -d '{"vectors":[[0,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}'
```

### 3.2 Endpoint groups

The guide's navigation names these groups: Core (30), Store v2 (9), Sensor (17), Thermal (13), Coherence (5), Cognitive (7), Import/Export (3), Security (5; the section itself lists 8), Mesh Overlay (7), Sync & Swarm (10), MCP Proxy (12), Other (2; the section lists 7). The API Explorer adds a Cog Store group and WiFi group. Counts quoted on the pages: "90 HTTPS API endpoints", "100+ endpoints", "98 API endpoints", "105 endpoints"; the marketing site says 63.

Endpoints most relevant to sensing and presence work (method, path, description as published):

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/api/v1/status` | – | Device status: ID, uptime, vectors, epoch, dimension, paired |
| GET | `/api/v1/identity` | – | Device UUID, Ed25519 public key, firmware version |
| GET | `/api/v1/sensor/list` | – | Active sensors: names, drivers, health |
| GET | `/api/v1/sensor/latest/{name}` | – | Latest reading from a named sensor |
| GET | `/api/v1/sensor/stream` | – | All channel readings: raw, normalized, quality code |
| GET | `/api/v1/sensor/store/status` | – | Sensor embedding store metrics |
| GET | `/api/v1/sensor/gpio/pins` | – | GPIO pin layout and assignments |
| GET | `/api/v1/sensor/embedding/latest` | – | Latest 45-dim embedding vector |
| GET / PUT | `/api/v1/sensor/embedding/config` | PUT: AUTH | Embedding pipeline configuration (drivers) |
| GET | `/api/v1/sensor/drift/status` | – | Drift detection: PH + ADWIN + ESN state |
| GET | `/api/v1/sensor/drift/history` | – | Recent drift events ring buffer |
| GET | `/api/v1/sensor/actuators` | – | Actuator outputs: state, duty cycle, events |
| POST | `/api/v1/sensor/actuator/fire/{n}` | AUTH | Fire actuator N |
| GET / PUT | `/api/v1/sensor/reflex/rules` | PUT: AUTH | Reflex arc rules |
| GET | `/api/v1/sensor/coprocessor/status`, `/latest` | – | HD gate coprocessor |
| GET | `/api/v1/sensor/config` | – | Full sensor subsystem configuration |
| GET | `/api/v1/csi/nodes` | not stated | ESP32 CSI nodes registered with the Seed (used by the store's "Check Connection"; response read as `data.nodes` or a bare array). Not listed in the guide or the Explorer. |
| GET | `/api/v1/apps` | – | List installed cogs with status and PID ("Max 3 concurrent cogs enforced") |
| GET | `/api/v1/apps/available` | – | Live cog registry (needs internet) |
| POST | `/api/v1/apps/install` | AUTH | Install a cog; body `{"id":"<cog-id>"}` |
| POST | `/api/v1/apps/{id}/start` | not stated | Start a cog; response `status` is `started` or `already_running` |
| POST | `/api/v1/apps/{id}/stop` | not stated | Stop a cog |
| GET | `/api/v1/apps/{id}/logs` (`?lines=10`) | not stated | Cog stdout/stderr; response fields `output[]` and an errors list |
| GET / PUT | `/api/v1/apps/{id}/config` | not stated | Read / write a cog's config (flat JSON of the registry config keys; "will take effect on next start") |
| DELETE | `/api/v1/apps/{id}` | not stated | Uninstall a cog |
| GET / PUT | `/api/v1/framework/settings` | not stated | Default sensor source, pairing window, auto-update flag |
| POST | `/api/v1/store/query` | – | k-NN search; body `{"vector":[…],"k":5}` plus optional `"metric":"cosine"｜"l2"｜"dot"` and `"filter":{"field_id":0,"op":"eq","value":"sensor"}` |
| POST | `/api/v1/store/ingest` | AUTH | Body `{"vectors":[[id,[f32…]],…],"dedup":true}`; id 0 = content-hash id |
| GET | `/api/v1/wifi/status`, `/wifi/scan` | – | WiFi state / scan |
| POST | `/api/v1/wifi/connect` | AUTH | `ssid` + `password` in JSON body |
| GET | `/api/v1/network/internet-check` | not stated | Mentioned only in the guide's WiFi SSH walkthrough |
| POST | `/api/v1/network/setup-wifi/enable`; GET `/api/v1/network/setup-wifi/credentials` | not stated | Setup AP control; mentioned only in guide prose |

"not stated" means the page uses the endpoint without saying whether a token is required. The `/api/v1/apps/{id}/start|stop|logs|config`, `DELETE /api/v1/apps/{id}`, `/api/v1/csi/nodes`, `/api/v1/framework/settings` and `/api/v1/network/*` endpoints are **not in the guide's reference tables or the API Explorer**; they are known only from the store/framework page scripts, guide prose and the `/sdks/claude-code` page.

Direct cog control with curl (verbatim, https://cognitum.one/sdks/claude-code):

```bash
# Skip Claude Code entirely — call the seed directly
curl -X POST http://169.254.42.1/api/v1/apps/install \
  -H 'Content-Type: application/json' \
  -d '{"id":"fall-detect"}'

curl -X POST http://169.254.42.1/api/v1/apps/fall-detect/start

curl http://169.254.42.1/api/v1/apps/fall-detect/logs?lines=10
```

The same page describes what happens on the device (verbatim):

```text
Seed agent (Pi-class device, firmware 0.21.x)
  ▼  Downloads cog-fall-detect-arm from gs://cognitum-apps/cogs/arm/
  ▼  Spawns the binary with config-derived argv
  ▼
Cog process on the seed
  ▼  Reads ESP32 sensor stream via cog-sensor-sources
  ▼  Runs detection state machine
  ▼  Writes JSON to output.log + ingests vector to RuVector store
```

So, per the website, a cog's results reach you through `GET /api/v1/apps/{id}/logs` (JSON lines in `output.log`) and as vectors in the RVF store. No response schema for a presence cog's JSON output is published.

Python example against the device REST API (verbatim from the guide):

```python
import requests, json, urllib3
urllib3.disable_warnings()  # self-signed cert

BASE = "https://169.254.42.1:8443/api/v1"
TOKEN = "<your-bearer-token-from-pairing>"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

# Ingest vectors (requires auth)
vectors = [[i, [float(j)/8 for j in range(8)]] for i in range(100)]
r = requests.post(f"{BASE}/store/ingest",
    json={"vectors": vectors}, headers=HEADERS, verify=False)
print(r.json())  # {"ingested": 100, "epoch": ...}

# Query (read-only, no auth required)
r = requests.post(f"{BASE}/store/query",
    json={"vector": [0.1]*8, "k": 5}, verify=False)
for hit in r.json()["results"]:
    print(f"ID {hit['id']}: distance={hit['distance']:.4f}")
```

Response shapes that the pages do reveal: `{"ingested": 100, "epoch": ...}`; query results `results[].id`, `results[].distance`; delta sync `{"is_delta":true, "vectors":[...], "deletions":[12,45], "current_epoch":73}`; witness verify `{"valid":true, "algorithm":"sha256", "head":"a1b2c3...", "entries_verified":20000}`; OTA check-now `{"triggered":true}`; pair window `window_open:true`; MCP tool result text `{"deviceId":"...","uptimeSecs":120,...}`. No other response schemas are published.

---

## 4. Seed device MCP

Sources: https://seed.cognitum.one/guide#mcp · `#api-mcp` · https://seed.cognitum.one/framework · https://seed.cognitum.one/mcp (verbatim in Appendix F and doc 10 Appendix G/I/J)

- Endpoint: `/mcp`, "JSON-RPC 2.0 over Streamable HTTP", "POST for JSON-RPC, GET for SSE (planned), OPTIONS for CORS. Available on both HTTP (:80) and HTTPS (:8443)." Protocol version `2025-11-25`. Response header `X-MCP-Session`.
- Tool scopes, set via `capabilities.experimental.cognitum.toolScope` in `initialize`: `default` = 24 tools; `full` = 114 tools across 21 groups; `minimal` = 18 ("12 legacy v1 tools + 6 guide (backward compat)").
- Auth classes: `public` (always), `paired` (needs pairing), `privileged` (pairing + grant), `dangerous` (grant + confirm). Denial example: `{"jsonrpc":"2.0","error":{"code":-32001,"message":"Auth class 'dangerous' required","data":{"tool":"seed.firmware.update","requiredAuthClass":"dangerous"}},"id":4}`.
- 21 groups in full scope: guide (6), device (5), witness (3), custody (6), memory (2), rvf (5), store (12), sensor (17), thermal (13), coherence (5), cognitive (7), pair (4), firmware (6), wifi (3), swarm (5), optimize (3), boundary (2), delta (4), delivery (1), admin (5). Tool names are `seed.<group>.<tool>`; the ones written out in full on the page include `seed.device.status`, `seed.device.identity`, `seed.memory.query`, `seed.memory.upsert`, `seed.witness.chain`, `seed.custody.sign`, `seed.rvf.kernel.call`, `seed.firmware.update`, `seed.wifi.connect`, `seed.thermal.config_set`, `seed.store.status`. The sensor group is given only as a list of short names: list, gpio_pins, gpio_read, gpio_write, stream, store_status, embedding_latest, embedding_config_get/set, drift_status/history, actuators, reflex_rules_get/set, coprocessor_status/latest, config.
- The Framework page adds further families: `seed.cogs.*` (`list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall` — "Public reads; Paired writes"), `seed.framework.*` (`identity`, `firmware_status`, `mesh_status`, `esp32_flash_url` — Public), `seed.sensor.snapshot`, `seed.sensor.config`, `seed.rvf.query`. `/developers` lists the domains of the "generated v0.23.0 Seed contract": admin, boundary, cognitive, cogs, coherence, custody, delivery, delta, device, firmware, framework, guide, memory, optimize, pair, rvf, sensor, store, swarm, thermal, wifi, witness.
- Resources: `seed://{deviceId}/status`, `rvf://{deviceId}/store`, `witness://{deviceId}/chain`, `telemetry://{deviceId}/thermal`; Framework page also lists `cognitum://registry`, `cognitum://identity`, `cognitum://sensor/stream/snapshot`, `cognitum://rvf/witness/head`, `cognitum://firmware/esp32/latest`, `cognitum://cogs/{id}/manifest`, `cognitum://cogs/{id}/logs/recent`.
- Prompts: `seed_diagnose`, `seed_safe_gpio_setup` (pin, direction), `seed_run_kernel` (kernelId).
- **Input schemas of the device tools are not published.** The only argument example is `seed.memory.query` with `{"query":[0.1,0.2,...], "k":10}`. The guide also uses the name `seed.status.get` in two examples and `seed.device.status` elsewhere.

Connection flow (verbatim):

```
# 1. Initialize the MCP session (default scope = 24 tools)
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"my-client","version":"1.0"},"capabilities":{"experimental":{"cognitum":{"toolScope":"default"}}}}}'

# 2. Send initialized notification
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

# 3. List available tools
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}'

# 4. Call a tool
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}'
```

Claude Desktop / Claude Code configuration (verbatim):

```json
{
  "mcpServers": {
    "cognitum-seed": {
      "url": "http://169.254.42.1/mcp",
      "transport": "streamable-http"
    }
  }
}
```

Other ways the site gives to connect an agent to a Seed:

```
npx -y @cognitum/cog-dev mcp connect --seed http://169.254.42.1
# or, with auto-discovery (USB / mDNS / configured WiFi):
npx -y @cognitum/cog-dev mcp connect --auto-discover
```

(Framework page: "Package scaffold lives at `tools/cog-dev-plugin/` in the seed repo (npm publish pending).")

```
ssh -L 8444:127.0.0.1:8444 genesis@cognitum.local      # then point the MCP client at http://localhost:8444/mcp
```

`/seed/deck` shows a one-liner beginning `claude mcp add cognitum-seed \` / `-- ssh genesis@cognitum.local \`; the remainder of that command is not present in the extracted strings.

RuView tools advertised on https://cognitum.one/ruview as "Cognitum Brain MCP (ADR-035)… Available on Seed and v0 Appliance": `ruview.presence (room: string) → { occupied: bool, count: int }`, `ruview.vitals (person_id: string) → { breath_bpm: int, heart_bpm: int }`, `ruview.pose () → { people: [{ id, keypoints: [17 × (x,y,z)] }] }`, `ruview.event.subscribe (kind: 'fall'|'apnea'|'panic'|…) → stream<Event>`. These names appear nowhere in the device guide.

---

## 5. SDKs

Sources: https://cognitum.one/sdks · https://cognitum.one/sdks/python · https://cognitum.one/sdks/javascript · https://cognitum.one/sdks/rust · https://cognitum.one/sdks/claude-code · https://cognitum.one/developers (verbatim, with every code sample, in Appendices I–O)

| SDK | Package / install | Version (bundle snapshot) | Requirements | Seed client |
|---|---|---|---|---|
| Python | `pip install cognitum-sdk` (import name `cognitum`); extras `cognitum-sdk[mdns]` (zeroconf), `cognitum-sdk[dev]`; also `uv add cognitum-sdk`, `poetry add cognitum-sdk` | v0.3.0 | Python ≥ 3.10, built on `httpx` | `cognitum.seed.SeedClient` / `AsyncSeedClient` |
| JavaScript / Node | `npm install @cognitum-one/sdk` (pnpm, yarn, bun variants on the page) | v0.4.0 | Node.js ≥ 18 | `import { SeedClient } from "@cognitum-one/sdk/seed"`; ships a `cognitum` CLI (alias `cognitum-sdk`) with commands `health`, `catalog`, `tools`, `call <tool>`, `keys`, `mcp` (stdio MCP server) |
| Rust | `cargo add cognitum-one`; for the device: `cargo add cognitum-one --features seed` | v0.3.0 | async (tokio) | `cognitum_one::seed::SeedClient` behind the `seed` feature |
| Claude Code | `/plugin marketplace add https://cognitum.one/marketplace.json` then `/plugin install cognitum-mcp` / `cognitum-seed` / `cog-dev` / `cog-<id>` | manifest v2.0.0, 106 entries | Claude Code | `cognitum-seed` plugin: "114 MCP tools, 8 slash commands" |

Warnings the pages themselves give:

- "The unqualified PyPI project `cognitum` is unrelated." (The Python page's own footer nevertheless links `pypi.org/project/cognitum`.)
- "The root cloud client still calls legacy raw-function paths such as /health and /listTemplates instead of the canonical /v1 routes. Do not treat its cloud examples as release-ready until route alignment and staging E2E pass." (Python, Rust; JS: "/health and /apiCatalog".)
- "this pre-deploy review did not perform a live registry install." Registry installation, hardware and staging journeys are "pending".
- `/api` names the Node package `@cognitum-one/sdk`; the cloud MCP server's instructions name the SDKs "`@cognitum/sdk`, `cognitum`, `cognitum-rs`". The device pages name a CLI package `@cognitum/cog-dev`.

### 5.1 Python `cognitum.seed` in brief

Source: https://cognitum.one/sdks/python (Appendix K has every sample)

Smallest working examples published:

```python
python -c "from cognitum.seed import SeedClient
with SeedClient(endpoints='http://169.254.42.1') as seed:
    print(seed.status())"
```

```python
from cognitum.seed import SeedClient, SeedAuth, SeedTLS

with SeedClient(
    endpoints="https://cognitum.local:8443",
    auth=SeedAuth(pairing_token="bearer-..."),  # required for paired ops
    tls=SeedTLS(insecure=True),                  # dev-only
    timeouts=(5.0, 30.0, 60.0),                  # connect / read / total
    max_retries=3,
    max_elapsed_ms=60_000,
) as seed:
    s = seed.status()
    print(f"seed {s.device_id} v{s.uptime_secs}s epoch {s.epoch}")
```

- `/developers`: "This USB example is read-only and requires a connected Seed."
- Resource accessors: `pair`, `store`, `witness`, `custody`, `ota`, `mesh`, plus top-level `status()` and `identity()`.
- `seed.status()` fields: `device_id`, `uptime_secs`, `epoch`, `total_vectors`, `deleted_vectors`, `file_size_bytes`, `dimension`, `paired`, `extra`.
- `seed.pair.status()` → `paired`, `client_count`, `pairing_window_open`, `window_remaining_secs`; `seed.pair.create(client_name=…)` → `paired`, `token` (a `SecretString`; `.as_str()` to reveal); `seed.pair.delete(name)`; helper `pair_all(seed, client_name=…)`.
- `seed.store.status()`, `seed.store.query(vector=…, k=5, metric="cosine"|"euclidean"|"dot", filter={…})` → `query_ms`, `results[].id/.distance/.metadata`; `seed.store.ingest(vectors=[VectorUpsert(id="doc:1", values=(…), metadata={…})])`.
- `seed.witness.chain()`, `seed.custody.epoch()`, `seed.ota.config()` (`enabled`, `channel`, `check_interval_secs`), `seed.ota.check_now()`, `seed.mesh.status()/peers()/swarm_status()/cluster_health()`.
- TLS: `SeedTLS(ca_pem, ca_path, verify, insecure, pinned_sha256, client_cert)`. Discovery: `ExplicitDiscovery`, `MdnsDiscovery(service_type="_cognitum._tcp.local.", timeout_s=2.0, scheme="https")`, `TailscaleDiscovery(prefix="cognitum-", port=8443)`. `CallOptions(peer, prefer, consistency, timeout, retries)`; `consistency="strong"` raises `UnsupportedError`.
- Tokens: `SecretString`, `InMemoryTokenBook` ("used per-peer for the X-Pairing-Token header on every request to that peer").
- Errors: `CognitumError`, `AuthError` (`.reason: AuthReason` — `NOT_PAIRED`, `PAIRING_WINDOW_CLOSED`, `LOCKDOWN_MTLS_REQUIRED`, `TRUST_SCORE_BLOCKED`), `TrustScoreBlockedError`, `RateLimitError`, `ValidationError`, `NotFoundError`, `ConflictError`, `ServiceUnavailableError`, `ApiError`, `NetworkError`, `TimeoutError`, `ParseError`, `ConfigError`, `TlsPinError`, `UnsupportedError`, `NotImplementedError`.

**What the Python SDK does not cover.** The published `cognitum.seed` surface has no sensor, CSI, cog/app, thermal, coherence or cognitive accessors. Sensor readings, CSI node status and cog control (install/start/logs/config) are reachable, according to the website, only through the raw REST endpoints of section 3, the device MCP tools of section 4, or the Claude Code plugins. Two mismatches with the device guide: the SDK ingests `{"id": "doc:1", "values": [...], "metadata": {}}` objects with string ids while the guide's REST body is `[[u64_id,[f32…]]]` pairs; and the SDK names the metric `"euclidean"` while the guide names it `"l2"`. The website does not reconcile them.

### 5.2 Claude Code plugins

Source: https://cognitum.one/sdks/claude-code · https://cognitum.one/marketplace.json (Appendices N and V)

- `cognitum-mcp` — cloud MCP server (8 tools: `health_check`, `catalog_browse`, `lead_subscribe`, `order_status`, `contact_send`, `security_verify`, `fleet_status`, `docs_search`).
- `cognitum-seed` — talks to a Seed at `https://169.254.42.1:8443` (LAN/HTTPS + bearer) or `http://169.254.42.1` (USB link-local, no auth). Slash commands: `/seed-pair`, `/seed-status`, `/seed-wifi`, `/seed-ota`, `/seed-thermal`, `/seed-store`, `/seed-snapshot` ("Pull a sensor snapshot frame from the live stream"), `/seed-cluster`.
- `cog-dev` — `/cog-new`, `/cog-test`, `/cog-deploy`, `/cog-trace`, `/cog-config` ("Read or update a cog's config knobs (interval, thresholds, --ruview-mode)"); 5 skills, 4 subagents.
- One plugin per cog (`cog-<id>` → slash command `/<cog-id>`, flags `--once`, `--console "<args>"`, `--stop`, `--logs`). "The cog itself runs natively as an armhf binary on the paired seed, not in your Claude Code session."
- RuView mode: "A subset of cogs honor the ESP32 WiFi-CSI feature stream provided by ruvnet/RuView." *Optional `--ruview-mode`*: "Without the flag the cog runs on raw amplitudes; with the flag CSI features (head-height proxy, motion-drop, cautious gait) reinforce the detector." *Required (refuses without CSI)*: "Cog uses CSI subcarrier shifts as the primary signal; bare amplitude is insufficient." The page names `fall-detect`, `gunshot-detect`, `slip-fall-zone`, `smoke-fire`, `snore-monitor`, `glass-break`, `package-detect`, `ppe-compliance`, `parking-occupancy` in this section; which belong to which class is in a GitHub document (`cogs/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md`) that is outside the website.

---

## 6. Cognitum cloud REST API (`api.cognitum.one`)

Sources: https://cognitum.one/api · https://api.cognitum.one/ · https://api.cognitum.one/v1/openapi (verbatim page in Appendix P; every OpenAPI operation in Appendix U; discovery JSON in Appendix S)

- Discovery: `GET https://api.cognitum.one/` returns a pointer document; the OpenAPI document is served at `/openapi.json`, `/.well-known/openapi.json`, `/v1/openapi` (identical 194,069 bytes) and `/openapi.yaml`. `/v1/health` returns `{"status":"healthy","version":"1.0.0",…}`.
- OpenAPI: title "Cognitum API", version 1.0.0, server `https://api.cognitum.one`, 102 paths. The `/api` web page documents "60 operations across 56 paths" and says eight gateway declarations are withheld because no implementation exists: `GET /v1/spaces`, `POST /v1/pods/{id}/cancel`, `GET /v1/collab/threads`, `POST /v1/seed/heartbeat`, `GET /v1/seed/check`, `GET /v1/seed/firmware/{version}`, `POST /v1/seed/event`, `POST /v1/seed/analytics`.
- Auth schemes (OpenAPI `securitySchemes`): `apiKey` (`X-API-Key`, `cog_…`), `ed25519` (`X-Device-Signature` over `METHOD\nPATH\nTIMESTAMP\nsha256(body)` with `X-Device-Id` and `X-Device-Timestamp`), `bearerAuth` (Firebase ID token), `mcpOAuth` (OAuth 2.1, PKCE, authorization server `https://auth.cognitum.one`), `cognitumOAuth`, `identityBearer`.
- Rate limits (OpenAPI): "The public edge permits 120 requests per 60 seconds per source IP and applies a 120-second all-route edge ban on exceed, returned as HTML 429 without `Retry-After`." The `/api` page says "The local contracts do not define one global… limit."
- Getting a key: "Sign up at cognitum.one/auth/signup and create an API key from your dashboard settings" (`/api`); or "Order a Cognitum Seed — API key auto-generated on purchase… the full key is only shown once in the email" (`/mcp`).
- Categories on `/api`: System, Commerce, Account & API Keys, Leads, MCP, Seed Devices (OTA), AI Inference (OpenAI/Anthropic-compatible `chat/completions`, `completions`, `messages`, `responses`, `embeddings`), Batch, Collaboration, Managed Vectors, Brain Lifecycle, Agent Pods, Evaluation, Self-Improvement (Flywheel), Webhooks. Error table: 200, 400, 401, 403, 404, 429, 500.
- Seed-related cloud routes: `POST /v1/seed/register` ("Activate a Seed for the signed-in Google account that owns a confirmed reservation"; body `{"deviceId":"seed-001","devicePublicKey":"base64-public-key"}`); the heartbeat/check/firmware/event/analytics routes are declared in OpenAPI but flagged unimplemented on `/api`.
- Spaces / spatial routes (`/v1/spaces`, `/v1/spatial/sites|buildings|floors|spaces|zones|entities|events|alerts`) exist in the OpenAPI document; `/ruview` describes "Cognitum Spaces" as a cloud "governed digital twin per site" holding occupancy and alerts. See Appendix U for their parameters. `GET /v1/spaces` is on the "withheld — no handler" list.

Quick-start commands (verbatim, `/developers`):

```
# Check API health
curl https://api.cognitum.one/v1/health

# Browse product catalog
curl https://api.cognitum.one/v1/catalog

# Verify an API key
curl https://api.cognitum.one/v1/verify -H "X-API-Key: cog_yourkeyhere"

# List the executable MCP tools
curl -X POST https://api.cognitum.one/v1/mcp/sse \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'

# Execute a public MCP tool (no API key required)
curl -X POST https://api.cognitum.one/v1/mcp/sse \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"catalog_browse","arguments":{}}}'
```

---

## 7. Cognitum cloud MCP — and the three different "12 tools" lists

Sources: https://cognitum.one/mcp · https://api.cognitum.one/v1/mcp/tools · https://api.cognitum.one/v1/mcp/sse · website `mcp-capabilities` module (Appendices Q, R, S, T)

Connect: `claude mcp add cognitum --transport sse https://api.cognitum.one/v1/mcp/sse`, or `/plugin marketplace add https://cognitum.one/marketplace.json` + `/plugin install cognitum-mcp`. JSON-RPC by POST to the same URL with optional `X-API-Key`.

The tool lists disagree depending on where you look:

| Source | Count | Tool names |
|---|---|---|
| `GET /v1/mcp/tools` (name `cognitum` v1.0.0; **full input schemas in Appendix S**) | 12 | `catalog_browse`, `order_create`, `order_status`, `lead_subscribe`, `analytics_track`, `device_register`, `device_check_update`, `security_verify`, `health_check`, `contact_send`, `investor_lookup`, `fleet_status` |
| `GET /v1/mcp/sse` as served to an unauthenticated client (server `cognitum` v1.1.0; Appendix T) | 12 | `health_check`, `cognitum_overview`, `catalog_browse`, `lead_subscribe`, `order_status`, `contact_send`, `security_verify`, `fleet_status`, `docs_search`, `catalog_list`, `leads_create`, `webhooks_public_key_list` |
| Website `/mcp` page data module and `cognitum-mcp` plugin | 8 | `health_check`, `catalog_browse`, `lead_subscribe`, `order_status`, `contact_send`, `security_verify`, `fleet_status`, `docs_search` |
| `agent-guide.md` (described as Seed tools) | 12 | `vector_store`, `vector_search`, `vector_delete`, `sensor_read`, `sensor_history`, `witness_append`, `witness_query`, `device_status`, `baseline_get`, `anomaly_list`, `config_get`, `config_set` |
| Device guide | 12 "legacy v1" (unnamed) / 24 default / 114 full | `seed.<group>.<tool>` names (section 4) |

`robots.txt` describes `/.well-known/mcp-tools.json` as "12 MCP-compatible tool definitions"; since that file is not served, it cannot be determined from the website which of these lists it was meant to contain. The only 12-tool catalog with full input schemas that could be retrieved is the cloud one at `api.cognitum.one/v1/mcp/tools`.

Other facts:

- `/v1/mcp/tools` transport block points at `https://us-central1-cognitum-20260110.cloudfunctions.net/mcpSse` and gives `authentication.createUrl` `https://manage.cognitum.one/api-keys`.
- Server instructions (SSE `notifications/initialized`): API keys use prefix `cog_` in `X-API-Key`; "Rate limits: 60 requests/minute for public tools"; "12 knowledge base resources"; workflows such as `health_check -> catalog_browse -> lead_subscribe`; resource `cognitum://guide/quickstart`. The website module says `docs_search` searches "14 MCP knowledge resources".
- OAuth protected-resource metadata is at `/.well-known/oauth-protected-resource/v1/mcp`; scopes `mcp:read`, `mcp:invoke`.
- `/mcp` also mentions an "Optional RuVector Brain integration — 13 tools" (`brain_share`, `brain_search`, `brain_vote`, `brain_get`, `brain_drift`, `brain_transfer`, `brain_partition`, `brain_list`, `brain_delete`, `brain_status`, `brain_sync`, `brain_page_create`, `brain_node_publish`), installed separately: `claude mcp add ruvector -- npx ruvector mcp start` ("91 tools via npx") or `claude mcp add pi-brain -- cargo run -p mcp-brain` ("21 tools via Cargo"). "These local tools… are not exposed by the Cognitum website MCP endpoint."

---

## 8. Claude Code marketplace manifest

Source: https://cognitum.one/marketplace.json (76,821 bytes; summary and verbatim excerpts in Appendix V; raw file `docs/raw/website/html/marketplace.json.raw`)

`$schema` `https://json.schemastore.org/claude-code-marketplace.json`, name `cognitum`, version `2.0.0`, 106 plugins: three platform plugins plus one per cog. There is no `/marketplace.json`-style machine catalog for the cog store itself other than the registry at `https://storage.googleapis.com/cognitum-apps/app-registry.json` (doc 10, Appendix K).

---

## 9. Contradictions

| Topic | Statement A | Statement B |
|---|---|---|
| Device REST base | `https://cognitum.local/api/v1/` (manifest, agent-guide, robots) | `http://169.254.42.1/api/v1/` on port 80 and `https://…:8443/api/v1/` (device guide, SDK pages) |
| Device auth header | `X-Api-Key` "API key or JWT" (manifest, agent-guide) | `Authorization: Bearer <pairing token>` (device guide); `X-Pairing-Token` (Python SDK token book); "no auth" over USB (Claude Code page) |
| Device paths | `/vectors/search`, `/vectors`, `/sensors`, `/sensors/{id}/readings`, `/device/status` (agent-guide) | `/store/query`, `/store/ingest`, `/sensor/list`, `/sensor/latest/{name}`, `/status` (device guide, Explorer) |
| "12 MCP tools" | five different lists (section 7) | — |
| Device endpoint count | 63 / 63+ (marketing) | 90, 98, 100+, 105 (device pages); 99 endpoint cards were parsed from the Explorer |
| Pairing window opener | Guide reference-table row: "Open 30s pairing window (localhost only)" | Guide prose: USB, Setup WiFi AP, localhost, or any LAN client while unpaired; with a token from WiFi on v0.10.16+ |
| `POST /api/v1/pair` | Carries an AUTH badge in the Explorer | Guide: it is the call that issues the token |
| Vector ingest shape | `{"vectors":[[id,[f32…]]]}` with u64 ids (device guide) | `VectorUpsert(id="doc:1", values=…, metadata=…)` objects with string ids (SDK pages) |
| Distance metric names | `cosine`, `l2`, `dot` (device guide) | `cosine`, `euclidean`, `dot` (Python SDK page) |
| Tool name for status | `seed.device.status` | `seed.status.get` (same guide, two examples) |
| Cloud MCP version | `cognitum` 1.0.0 (`/v1/mcp/tools`) | `cognitum` 1.1.0 (SSE) |
| `POST /v1/seed/register` | `/api` page: Firebase bearer auth, body `{"deviceId":"seed-001","devicePublicKey":"base64-public-key"}` | OpenAPI document: no security requirement listed, body requires `deviceId` (uuid) and `publicKey` (Base64 Ed25519), optional `firmware` |
| Cloud catalog product id | `seed-device` (live `/v1/catalog`) | `seed-v1` (`/api` example); leads examples use `cognitum_seed`, `seed-v1`, "Cognitum Seed" |
| Cloud rate limit | 120 requests / 60 s per IP (OpenAPI) | 60 requests/minute for public tools (MCP instructions); "no global limit defined" (`/api`) |
| Python package | `cognitum-sdk`; "The unqualified PyPI project `cognitum` is unrelated" | Footer link `pypi.org/project/cognitum`; MCP instructions name the package `cognitum` |
| JS package | `@cognitum-one/sdk` | `@cognitum/sdk` (MCP instructions) |
| Firmware named on SDK pages | "firmware 0.21.x" (Claude Code page diagram), `firmware_version="0.20.1"` (Python example) | v0.24.3 / 0.24.2 / v0.23.0 elsewhere |
| Cog runtime | "armhf binary on the paired seed" (Claude Code page) | "signed WASM apps" (`/seed`, `/ruview`) |
| Number of cogs | 103 cog plugins (Claude Code page, marketplace) | 107 (registry), 88 (device pages) |
| API key issuance | Dashboard after sign-up (`/api`); `https://manage.cognitum.one/api-keys` (`/v1/mcp/tools`) | Auto-generated on Seed purchase and e-mailed (`/mcp`, `/thank-you/seed`) |

---

## 10. Not retrieved / gaps

See the final section of this document, **Not retrieved / gaps**, after the appendices.


---

# Appendices (verbatim source material)


## Appendix A — robots.txt (verbatim)

Source: https://cognitum.one/robots.txt

```text
# Cognitum - Agentic Hardware Platform
# https://cognitum.one
# Version: 1.0.0
# Last Updated: 2026-03-07

# Agentic Capabilities Guide for Autonomous Agents:
# 1. Read the manifest at /.well-known/cognitum-manifest.json for platform capabilities
# 2. See /.well-known/agent-guide.md for integration examples
# 3. Authenticate via /api/auth using API key or JWT
# 4. Access device APIs via REST or MCP protocol
# 5. Connect to Seed devices on local network via cognitum.local

# Structured Specifications:
# - Platform Manifest:  /.well-known/cognitum-manifest.json   # Platform overview and capabilities
# - Agent Guide:        /.well-known/agent-guide.md           # Integration examples and best practices
# - API Docs:           /.well-known/openapi.json             # REST API documentation
# - MCP Tools:          /.well-known/mcp-tools.json           # 12 MCP-compatible tool definitions
# - Health Status:      /.well-known/health.json              # System health and monitoring

# Cognitum Hardware Products:
# - Cognitum Seed:  Credit-card-sized self-learning smart sensor ($131, available now)
# - Cognitum v0:    Desktop appliance with 7 agentic tiles (Q2 2026)
# - Cognitum v1:    257-core purpose-built agentic chip (Late 2026)

# Agentic Architecture:
# - On-Device Learning:   Seed learns from sensor data without cloud or training pipelines
# - Vector Memory:        100K+ vector memories stored on-device with HNSW indexing
# - Witness Chain:        Append-only cryptographic audit trail (Ed25519 signed)
# - MCP Integration:      12 ready-to-use tools compatible with Claude Code, Codex, Gemini
# - Event-Driven:         Sub-millisecond response to sensor changes
# - Offline-First:        Full intelligence persists without internet connectivity

# Command & Control Structures:
# - Hierarchical: Seed → v0 Coordination → Cloud Escalation
# - Mesh: Multiple Seeds coordinate via local network
# - Autonomous: Each Seed operates independently with on-device intelligence

# Agent Integration Points:
# - REST API:       https://cognitum.local/api/v1/         # Device API (local network)
# - MCP Protocol:   12 tools for coding agents              # Claude Code, Codex, Copilot
# - Vector Search:  Semantic search across device memory     # <1ms latency
# - Sensor Data:    Real-time sensor readings and history    # Temperature, vibration, etc.
# - Witness Chain:  Cryptographic audit trail queries        # Provenance and verification

# Security:
# - All data stays on-device by default
# - Ed25519 cryptographic signatures on all records
# - No cloud dependency — works fully offline
# - Source code and sensor data never leave the hardware

# Coding Agent Compatibility:
# - Claude Code (Anthropic)     — MCP native
# - Codex (OpenAI)              — REST API
# - Gemini Code Assist (Google) — REST API
# - GitHub Copilot              — REST API
# - Custom agents               — MCP or REST

# Standard Crawler Directives
User-agent: Googlebot
Allow: /
Crawl-delay: 1

User-agent: Bingbot
Allow: /
Crawl-delay: 1

User-agent: Twitterbot
Allow: /

User-agent: facebookexternalhit
Allow: /

User-agent: LinkedInBot
Allow: /

User-agent: Slackbot
Allow: /

# AI Agents and Coding Assistants
User-agent: Claude
Allow: /
Allow: /.well-known/

User-agent: GPTBot
Allow: /
Allow: /.well-known/

User-agent: Google-Extended
Allow: /
Allow: /.well-known/

User-agent: *
Allow: /
Crawl-delay: 2

# Protected paths
Disallow: /api/private/
Disallow: /admin/
Disallow: /dashboard/

# Sitemap
Sitemap: https://cognitum.one/sitemap.xml

Sitemap: https://cognitum.one/team-sitemap.xml
```


## Appendix B — /.well-known/cognitum-manifest.json (verbatim)

Source: https://cognitum.one/.well-known/cognitum-manifest.json

```json
{
  "name": "Cognitum",
  "description": "Self-learning hardware platform. Starts with a sensor, grows into an appliance, ends up in everything. No cloud required.",
  "version": "1.0.0",
  "url": "https://cognitum.one",
  "contact": "contact@cognitum.one",
  "products": [
    {
      "name": "Cognitum Seed",
      "type": "smart-sensor",
      "status": "available",
      "price": "$131",
      "description": "Credit-card-sized self-learning smart sensor. USB plug-and-play, 100K+ vector memories, Ed25519 security.",
      "order_url": "https://cognitum.one/order",
      "capabilities": [
        "on-device-learning",
        "vector-memory",
        "witness-chain",
        "mcp-tools",
        "rest-api",
        "offline-first"
      ]
    },
    {
      "name": "Cognitum v0",
      "type": "appliance",
      "status": "coming-q2-2026",
      "description": "Desktop appliance with 7 agentic tiles. Coordinates multiple Seeds with local decision-making.",
      "capabilities": [
        "multi-seed-coordination",
        "4200-gops-compute",
        "gbe-mesh-interconnect",
        "byzantine-fault-tolerance"
      ]
    },
    {
      "name": "Cognitum v1",
      "type": "chip",
      "status": "coming-late-2026",
      "description": "257-core purpose-built agentic chip. Ultra-low power, ultra-low cost self-learning silicon.",
      "capabilities": [
        "257-cores",
        "8ghz-burst-clock",
        "20mb-sram",
        "10-20x-perf-per-joule"
      ]
    }
  ],
  "agent_integration": {
    "mcp": {
      "tools_count": 12,
      "compatible_agents": [
        "Claude Code (Anthropic)",
        "Codex (OpenAI)",
        "Gemini Code Assist (Google)",
        "GitHub Copilot",
        "Custom MCP clients"
      ],
      "description": "12 ready-to-use MCP tools for coding agents to interact with Seed hardware"
    },
    "rest_api": {
      "base_url": "https://cognitum.local/api/v1/",
      "auth": "API key or JWT",
      "description": "Full REST API for device management, vector search, sensor data, and witness chain queries"
    },
    "vector_search": {
      "capacity": "100K+ vectors",
      "latency": "<1ms",
      "index": "HNSW",
      "description": "Semantic search across on-device memory with sub-millisecond latency"
    }
  },
  "architecture": {
    "layers": [
      {
        "name": "Seed",
        "role": "Sensing and learning",
        "description": "Reads sensors, encodes data as vectors, learns what normal looks like, flags anomalies"
      },
      {
        "name": "Coordination",
        "role": "Decision making",
        "description": "Adds context from multiple Seeds, applies rules, resolves most situations locally"
      },
      {
        "name": "Escalation",
        "role": "Heavy lifting",
        "description": "Powers up GPU or cloud resources only when needed. Off by default."
      }
    ],
    "principles": [
      "Offline-first — no cloud dependency",
      "Data never leaves the device by default",
      "Event-driven — only works when something happens",
      "Self-learning — no training pipelines or labeled data needed",
      "Cryptographic audit trail on every record"
    ]
  },
  "security": {
    "signatures": "Ed25519",
    "audit_trail": "Append-only witness chain",
    "data_residency": "On-device only",
    "encryption": "AES-256 at rest",
    "privacy": "No telemetry, no cloud sync unless explicitly enabled"
  },
  "sensor_compatibility": [
    "Temperature",
    "Vibration",
    "Moisture",
    "Air quality",
    "Light and occupancy",
    "Current and power",
    "Custom analog/digital sensors"
  ],
  "links": {
    "website": "https://cognitum.one",
    "order": "https://cognitum.one/order",
    "introduction": "https://cognitum.one/intro",
    "seed_deck": "https://cognitum.one/seed",
    "security_deck": "https://cognitum.one/deck/security",
    "contact": "mailto:contact@cognitum.one",
    "ces_award": "https://www.ces.tech/ces-innovation-awards/2026/cognitum-by-chipstart-a-tekstart-business-unit/"
  }
}
```


## Appendix C — /.well-known/agent-guide.md (verbatim)

Source: https://cognitum.one/.well-known/agent-guide.md

~~~~markdown
# Cognitum Agent Integration Guide

## What is Cognitum?

Cognitum is self-learning hardware that works without the cloud. It starts with **Seed** — a credit-card-sized smart sensor that plugs in via USB and learns on its own.

## Products

| Product | Status | What It Does |
|---------|--------|-------------|
| **Seed** | Available now — $131 | Smart sensor. Plugs in, starts learning. 100K+ vector memories. |
| **v0 Appliance** | Q2 2026 | Coordinates multiple Seeds. Local decision-making. |
| **v1 Chip** | Late 2026 | 257-core silicon. Puts self-learning into any device. |

## Connecting Your Agent to Seed

### Via MCP (Recommended for Claude Code)

Seed exposes 12 MCP-compatible tools:

1. `vector_store` — Store a vector with metadata
2. `vector_search` — Semantic similarity search (<1ms)
3. `vector_delete` — Remove vectors by ID
4. `sensor_read` — Get current sensor readings
5. `sensor_history` — Query historical sensor data
6. `witness_append` — Add signed entry to audit trail
7. `witness_query` — Search the witness chain
8. `device_status` — Get device health and stats
9. `baseline_get` — Get learned baseline for a sensor
10. `anomaly_list` — List detected anomalies
11. `config_get` — Read device configuration
12. `config_set` — Update device configuration

### Via REST API

```
Base URL: https://cognitum.local/api/v1/
Auth: API key in X-Api-Key header
```

**Key endpoints:**

- `GET /vectors/search?q={query}&limit=10` — Semantic search
- `POST /vectors` — Store new vector
- `GET /sensors` — List connected sensors
- `GET /sensors/{id}/readings` — Get readings
- `GET /witness/chain` — Query audit trail
- `GET /device/status` — Device health

## How Seed Learns

1. **Plug in a sensor** — temperature, vibration, moisture, anything
2. **Seed reads it** — converts readings to vectors automatically
3. **It learns what's normal** — builds a baseline over time
4. **It flags what's not** — anomalies detected without rules or thresholds

No training data needed. No model deployment. No cloud account.

## Security

- All data stays on-device
- Ed25519 signatures on every record
- Append-only witness chain for audit trails
- No telemetry or cloud sync by default

## Links

- Order Seed: https://cognitum.one/order
- Website: https://cognitum.one
- Contact: contact@cognitum.one
~~~~


## Appendix D — Seed device API Explorer (every endpoint card, description and example body)

Source: https://seed.cognitum.one/ (static mirror of the page the device serves at `http://169.254.42.1/`)

99 endpoint cards parsed from the explorer page. `AUTH` = bearer pairing token required (badge on the page). The page header says "Explore 98 API endpoints", its console banner says "98 endpoints ready", and its footer says "105 endpoints".

### System


**`GET /api/v1/status`**  — Device status overview

Returns device ID, uptime, vector count, store size, dimension, witness chain length, and pairing state. This is the primary health-check endpoint.

**`GET /api/v1/identity`**  — Device UUID, public key, firmware version

Returns the device's unique identity: UUID, Ed25519 public key (hex), current epoch, firmware version, and vector dimension. Used for pairing verification and attestation.

### Pairing - Required for write operations


**`GET /api/v1/pair/status`**  — Check if device is paired and window state

Returns whether the device is currently paired, whether the pairing window is open, and how many seconds remain. Open a window via POST /pair/window (below) or press the physical button.

**`POST /api/v1/pair/window`**  — Open 30-second pairing window (step 1 of 2)

Opens a 30-second pairing window — the explicit consent step. Accessible from USB (169.254.x.x), localhost, or Setup WiFi AP (192.168.4.x). After this returns `window_open:true`, click Send on POST /pair (below) within 30s to complete pairing.

**`POST /api/v1/pair`** · **AUTH** — Pair this client to the device (step 2 of 2)

Pairs your client with the Seed and returns a bearer token. Requires the pairing window to be open — click Send on POST /pair/window (above) first, then click this within 30 seconds. Send `client_name` to identify this client.

Example body (pre-filled on the page):

```json
{"client_name":"api-explorer"}
```

### Vector Store - RVF-compatible vector storage


**`GET /api/v1/store/status`**  — Store statistics: vector count, size, epoch

Returns total vectors (live + deleted), file size on disk, current epoch, dimension, and witness chain length. The epoch increments on every write operation.

**`POST /api/v1/store/ingest`** · **AUTH** — Write vectors to the store

Append vectors to the RVF store. Each entry is `[id, [f32...]]` where `id` is a u64 and the array must match the store dimension (default 8). Duplicate IDs overwrite. Triggers a witness chain entry and increments the epoch.

Example body (pre-filled on the page):

```json
{"vectors":[[9999,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}
```

**`POST /api/v1/store/query`**  — k-nearest-neighbor similarity search

Find the `k` most similar vectors using cosine similarity. Returns ranked results with IDs, distances, and the query vector. Uses BinaryHeap with O(n log k) complexity and pre-computed L2 norms for fast dot-product scoring.

Example body (pre-filled on the page):

```json
{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5}
```

**`POST /api/v1/store/delete`** · **AUTH** — Soft-delete vectors by ID

Mark vectors as deleted by ID. Deleted vectors are excluded from queries but remain on disk until compaction. Increments epoch and adds a witness entry.

Example body (pre-filled on the page):

```json
{"ids":[0]}
```

**`GET /api/v1/store/sync`**  — Pull all live vectors for replication

Returns all live (non-deleted) vectors with their IDs and data. Used for seed-to-host replication. Response includes the current epoch for conflict detection.

**`GET /api/v1/store/vectors/{id}`**  — Get single vector by ID

O(1) lookup of a single vector by its u64 ID. Returns the vector data, metadata, slot position, and deletion status. Returns 404 if ID not found.

**`PUT /api/v1/store/vectors/{id}/metadata`** · **AUTH** — Update metadata without re-ingest

Update metadata for an existing vector without re-ingesting the vector data. Appends a META_ONLY entry to the RVF file. Requires pairing.

Example body (pre-filled on the page):

```json
{"metadata":[{"field_id":0,"value":{"String":"my-label"}}]}
```

**`POST /api/v1/store/compact`** · **AUTH** — Trigger manual compaction

Triggers immediate compaction: rewrites the RVF file excluding deleted vectors. Returns bytes reclaimed, vectors surviving, and new epoch. Runs synchronously (< 5s for 20k vectors).

**`GET /api/v1/store/deleted`**  — List tombstoned vector IDs

Returns the set of soft-deleted vector IDs that have not yet been compacted. Useful for sync clients to detect deletions.

**`GET /api/v1/store/graph/stats`**  — kNN graph health metrics

Returns kNN graph statistics: node count, edge count, average degree, orphan/boundary/core classification, mean max similarity, and pending inserts.

**`GET /api/v1/store/graph/neighbors/{id}`**  — kNN neighbors of a specific vector

Returns the k=16 nearest neighbors of a vector from the kNN graph. Each neighbor includes its ID and quantized similarity score.

### Witness Chain - Tamper-evident provenance log


**`GET /api/v1/witness/chain`**  — View the witness hash chain

Returns the append-only witness hash chain. Each entry links to the previous via SHA-256, creating a tamper-evident log of all write operations (ingest, delete, compact).

**`POST /api/v1/witness/verify`**  — Verify chain integrity end-to-end

Walks the entire witness chain and verifies every hash link. Returns `valid: true` if the chain is intact, or the index of the first broken link.

### Custody - Ed25519 signing and attestation


**`GET /api/v1/custody/epoch`**  — Current custody epoch counter

Returns the monotonic epoch counter. The epoch increments on every write operation and is included in witness entries for ordering.

**`GET /api/v1/custody/attestation`**  — Boot attestation and device provenance

Returns the boot attestation chain: device ID, public key, boot timestamp, firmware version, and a signed attestation proving the device booted with its identity key.

**`POST /api/v1/custody/witness`** · **AUTH** — Create a signed witness entry

Appends a new entry to the witness chain. The entry is hashed with the previous chain head, creating a tamper-evident link. Use `event` to describe the witnessed action.

Example body (pre-filled on the page):

```json
{"event":"manual-witness"}
```

**`POST /api/v1/custody/sign`** · **AUTH** — Sign arbitrary data with device key

Signs the provided data using the device's Ed25519 private key. Returns the hex-encoded signature. Verify with `/custody/verify` using the device's public key from `/identity`.

Example body (pre-filled on the page):

```json
{"data":"test data"}
```

**`POST /api/v1/custody/verify`**  — Verify an Ed25519 signature

Verifies that the given signature matches the data using the device's public key. Returns `valid: true/false`. Use a signature obtained from `/custody/sign`.

Example body (pre-filled on the page):

```json
{"data":"test data","signature":"..."}
```

### Optimizer - Background compaction and kNN rebuild


**`GET /api/v1/optimize/status`**  — Background optimizer loop state

Returns the optimizer's current state: last run timestamp, total optimizations performed, whether a run is in progress, and store metrics. The optimizer runs every 10s in the background, performing compaction and kNN graph rebuilds when changes are detected.

**`GET /api/v1/optimize/metrics`**  — Compaction and rebuild statistics

Detailed metrics from the last optimization cycle: vectors compacted, bytes reclaimed, kNN graph nodes rebuilt, total run time, and cumulative statistics.

**`POST /api/v1/optimize/trigger`** · **AUTH** — Force an immediate optimization cycle

Requests an immediate optimization run (compaction + kNN rebuild) outside the normal 10s schedule. Useful after bulk ingestion or deletion. The run happens asynchronously.

### Boundary Analysis - Structural fragility via Stoer-Wagner min-cut


**`GET /api/v1/boundary`**  — Latest boundary report: fragility, min-cut, partitions

Returns the structural fragility analysis of the vector store's kNN graph. Includes fragility score (0.0=solid, 1.0=fragile), min-cut value, partition sizes, and SHA-256 boundary hash. Fragility drives the thermal governor's demand level for DVFS decisions.

**`POST /api/v1/boundary/recompute`** · **AUTH** — Request fresh boundary analysis

Flags the boundary for recomputation on the next optimizer cycle. Boundary analysis is event-gated (only runs when `changes_since_boundary` exceeds threshold), so this forces a fresh run regardless.

### Sensors (ADR-041) - 6-channel synthetic sensor pipeline


**`GET /api/v1/sensor/list`**  — Active sensor channels and driver info

Lists all active sensor channels with their names, driver types, sample rates, and health status. Default configuration: 6 synthetic channels at 10 Hz (temperature, humidity, pressure, vibration, power, compound).

**`GET /api/v1/sensor/stream`**  — Latest raw sensor readings per channel

Returns the most recent sensor samples from each channel: raw value, quality code (0=good, 1=saturated, 2=timeout, 3=error), and timestamp. Updated at the driver's sample rate (default 10 Hz).

**`GET /api/v1/sensor/store/status`**  — Sensor embedding store metrics

Returns statistics about the sensor embedding store: total embeddings ingested, window buffer depth, and embedding dimension (5C + C*(C-1)/2 = 45-dim for 6 channels).

**`GET /api/v1/sensor/embedding/latest`**  — Latest 45-dim sensor embedding vector

Returns the most recent sensor embedding: a 45-dimensional vector computed from the sliding window of raw samples. Components: 5 statistics per channel (mean, std, min, max, slope) + all pairwise cross-correlations.

**`GET /api/v1/sensor/embedding/config`**  — Embedding pipeline configuration

Returns the embedding pipeline config: window size, hop size, normalization method (EMA), and feature extraction parameters.

**`GET /api/v1/sensor/drift/status`**  — Real-time concept drift detection

Returns drift detection status from three detectors: Page-Hinkley (mean shift), ADWIN (distribution change), and Reservoir ESN (64-neuron echo state network for nonlinear drift). Reports `drift_detected`, severity, and per-detector state.

**`GET /api/v1/sensor/drift/history`**  — Recent drift events with timestamps

Returns the ring buffer of recent drift events: which detector fired, when, severity, and affected channels. Useful for diagnosing sensor degradation over time.

**`GET /api/v1/sensor/actuators`**  — Available actuator outputs and state

Lists all configured actuator outputs (GPIO, PWM) with their current state (active/inactive), duty cycle, and recent event history. Actuators are fired by reflex rules in response to sensor conditions.

**`GET /api/v1/sensor/reflex/rules`**  — Reflex arc rules: sensor-to-actuator mappings

Returns the reflex arc rules that map sensor conditions to actuator actions. Rules have triggers (threshold, drift, fragility), actions (fire, release, PWM), cooldown periods, and priority ordering. Safety-first: fragility checks run before boundary analysis.

**`GET /api/v1/sensor/coprocessor/status`**  — Hyperdimensional coprocessor state

Returns the HD gate coprocessor status: 1024-bit hyperdimensional hash baseline, popcount-based anomaly threshold, and gate pass/fail statistics. The HD gate screens sensor embeddings before they reach the main store.

**`GET /api/v1/sensor/gpio/pins`**  — GPIO pin layout and assignments

Returns the GPIO pin map: which pins are assigned to sensors (input) vs actuators (output), their current direction, pull-up/down state, and driver association.

### Temporal Coherence (ADR-042) - Phase detection and structural stability


**`GET /api/v1/coherence/profile`**  — Current temporal coherence profile

Returns the temporal coherence score (0.0=incoherent, 1.0=perfectly coherent), computed from time-slice similarity across the kNN graph. Includes slice count, profile age, and cold-start status (partial profile from 3+ slices, full at 60).

**`GET /api/v1/coherence/profile/history`**  — Last 10 temporal profiles (ring buffer)

Returns the profile history ring buffer (max 10 entries). Each entry has a coherence score and timestamp, enabling trend analysis. Profiles are recomputed every 5 time slices (configurable).

**`GET /api/v1/coherence/phases`**  — Detected phase boundaries with persistence

Returns detected phase boundaries in the temporal profile. Boundaries must persist across N consecutive recomputes to be reported (prevents false positives). Each boundary includes its time index, magnitude, and persistence count.

**`GET /api/v1/coherence/orphans`**  — Vectors with no kNN connections

Lists vectors that have no connections in the kNN graph (orphans). These vectors are structurally isolated and may indicate data quality issues or the need for compaction.

**`PUT /api/v1/coherence/config`** · **AUTH** — Update temporal coherence parameters

Updates the coherence subsystem config. `slices_per_recompute` controls how often the profile is rebuilt (lower = more responsive, higher = more stable).

Example body (pre-filled on the page):

```json
{"slices_per_recompute":5}
```

### Thermal / Overclock (ADR-043) - DVFS governor with demand-aware frequency scaling


**`GET /api/v1/thermal/state`**  — SoC temperature, thermal zone, CPU frequency

Returns real-time thermal state: SoC temperature (millidegrees on Linux, simulated on other platforms), thermal zone (Cool/Warm/Hot/Critical), current CPU frequency in MHz, temperature derivative (heating/cooling rate), and firmware throttle flags.

**`GET /api/v1/thermal/governor`**  — Governor decision: demand level, target, ceiling

Returns the governor's last decision: current demand level (Idle/Background/Boost/TurboBurst/QueryActive), target frequency step, thermal ceiling, and whether a turbo burst is active. The governor runs at 1 Hz and makes 5-step decisions: firmware veto, thermal ceiling, predictive preemption, demand target, turbo management.

**`GET /api/v1/thermal/telemetry`**  — Per-tick telemetry ring buffer

Returns the last N governor ticks with full state at each tick: temperature, zone, frequency, demand level, and decision reason. Useful for diagnosing thermal behavior and frequency transitions over time.

**`GET /api/v1/thermal/silicon-profile`**  — Per-chip stability test results

Returns the silicon characterization profile: for each frequency step [600, 1000, 1200, 1300 MHz], the number of test runs, pass/fail results, and the maximum stable frequency for this specific chip. Characterization runs 10x boundary analysis at each step and compares SHA-256 hashes.

**`GET /api/v1/thermal/accuracy`**  — Boosted vs baseline accuracy comparison

Compares boundary analysis results at stock frequency vs boosted frequency. If mismatch exceeds 1%, recommends downgrading max frequency. Tracks baseline and boosted min-cut values in rolling windows.

**`GET /api/v1/thermal/dvfs-profile`**  — Learned DVFS voltage/stability profile

Returns the learned DVFS profile: voltage map per frequency step, recommended over-voltage settings, stable boot count, and whether the profile suggests voltage reduction is safe. Persisted to `/var/lib/cognitum/dvfs-profile.json`.

**`GET /api/v1/thermal/turbo`**  — Turbo burst scheduler: active/cooldown/ready

Returns the turbo burst scheduler state: whether a burst is active, remaining ticks, cooldown status, and queued work items. Turbo bursts temporarily overclock for intensive operations (kNN rebuild, characterization) with automatic cooldown.

**`GET /api/v1/thermal/coherence`**  — Frequency-phase correlation analysis

Returns the temporal-overclock coherence analysis: permutation test results checking whether CPU frequency changes correlate with phase boundary detection artifacts. Helps distinguish real phase transitions from overclock-induced noise.

**`GET /api/v1/thermal/config`**  — Current governor configuration

Returns all governor config parameters: tick interval (ms), thermal EMA alpha, cool holdoff (seconds), max turbo duration (ticks), cooldown duration (ticks), demand holdoff thresholds, and hysteresis settings.

**`GET /api/v1/thermal/stats`**  — Session statistics: zone/freq distribution

Cumulative session statistics: time spent in each thermal zone, frequency step distribution, total transitions, peak/min temperatures, turbo burst count and total turbo ticks. Resets on restart.

**`POST /api/v1/thermal/characterize`** · **AUTH** — Run silicon characterization test suite

Triggers a full silicon characterization: runs 10x boundary analysis at each of the 4 frequency steps [600, 1000, 1200, 1300 MHz], comparing SHA-256 partition hashes to determine the maximum stable overclock for this specific chip. Takes ~30s. Results are persisted.

**`POST /api/v1/thermal/boost`** · **AUTH** — Request a manual turbo burst

Requests a manual turbo burst for the specified number of ticks (1 tick = 1 second). The governor will boost to max stable frequency if thermal conditions allow. Automatically enters cooldown afterward. Max burst: 120 ticks.

Example body (pre-filled on the page):

```json
{"ticks":30}
```

**`PUT /api/v1/thermal/config`** · **AUTH** — Update governor config parameters

Updates governor configuration. Supports: `tick_ms` (governor tick interval), `thermal_alpha` (EMA smoothing), `max_turbo_ticks`, `cooldown_ticks`, and demand holdoff thresholds. Changes take effect on the next tick.

Example body (pre-filled on the page):

```json
{"tick_ms":1000}
```

### Upgrade - Browser-mediated firmware updates


**`GET /api/v1/upgrade/status`**  — Current firmware version and build target

Returns the running firmware version, build target (e.g. arm-unknown-linux-gnueabihf), binary path on disk, and whether browser-mediated upgrade is supported on this platform (Linux only).

**`POST /api/v1/upgrade/apply`** · **AUTH** — Upload new binary to replace firmware

Accepts a raw binary upload (`Content-Type: application/octet-stream`, up to 16 MB). On Linux: validates ELF header, verifies Ed25519 signature if build key is provisioned, stages the binary at `/var/lib/cognitum/staging/cognitum-agent.new`, and triggers a transient root unit (`cognitum-agent-swap-transient.service`) via `systemd-run` that performs the atomic swap into `/opt/cognitum/` outside the agent's `ProtectSystem=strict` sandbox, then restarts the service after 2 seconds.

**`GET /api/v1/upgrade/check`**  — Check for available firmware updates

Returns current firmware version, build target, network connectivity, build key status, auto-update config, and available OTA methods.

**`GET /api/v1/ota/config`**  — Auto-update configuration

Returns OTA auto-update settings: enabled/disabled, check interval, update channel, last check time. POST to change settings (requires auth).

**`POST /api/v1/ota/check-now`** · **AUTH** — Force an immediate auto-update check

Wakes the auto-update loop to fetch the GCS manifest, compare versions, and apply the update if newer. Returns 200 immediately; update runs asynchronously and will restart the service if applied. Requires `enabled:true` in OTA config.

**`GET /api/v1/ota/log`**  — OTA update history

Returns the history of OTA updates applied to this device, including timestamps, versions, and SHA256 hashes.

### Delta / Delivery - Change stream and image export


**`GET /api/v1/delta/stream`**  — Recent change events (ingest/delete/compact)

Returns recent delta events: each ingest, delete, or compaction operation with timestamp, affected IDs, and epoch. Useful for building incremental sync clients that only fetch changes since a known epoch.

**`GET /api/v1/delta/history`**  — Full delta history since boot

Returns the complete delta history since the agent started. Each entry includes the operation type, affected vector count, epoch before and after, and wall-clock timestamp.

**`GET /api/v1/delivery/image`**  — Delivery image metadata for export

Returns metadata about the current store as a deliverable image: total vectors, dimension, file size, content hash, and epoch. Used by the delivery pipeline to package the store for distribution.

### Profiles


**`GET /api/v1/profiles`**  — Named optimization profiles

Lists available optimization profiles. Profiles define different compaction strategies and kNN parameters for different workload types.

### Demo - Quick-start helpers


**`GET /api/v1/demo/coherence`**  — Quick coherence health check

Lightweight coherence check: returns a simple ratio of live vectors to total capacity, vector count, and a pass/fail health indicator. Faster than the full temporal profile.

**`POST /api/v1/demo/ingest-sample`**  — Ingest 100 random sample vectors

Generates and ingests 100 random vectors for testing. Useful for quickly populating the store to test queries, boundary analysis, and temporal coherence without writing a client.

### Cognitive Container - Spectral graph analysis with tamper-evident receipts


**`GET /api/v1/cognitive/status`**  — Epoch, tick count, SCS score, chain validity

Returns the cognitive container's current state: epoch number, total ticks completed, latest spectral coherence score (SCS), and whether the receipt chain is valid. The container runs a cognitive tick every 30 seconds.

**`GET /api/v1/cognitive/snapshot`**  — Full container snapshot (graph edges, evidence)

Returns a complete snapshot of the cognitive container: spectral graph edges, accumulated evidence vectors, current SCS scores, slab memory usage, and configuration. Useful for debugging and offline analysis.

**`GET /api/v1/cognitive/witness`**  — Latest cognitive receipt + chain verification

Returns the most recent cognitive receipt from the secondary witness chain (SipHash-2-4). Includes the receipt hash, parent hash, tick number, SCS at that tick, and chain verification status.

**`GET /api/v1/cognitive/witness/chain`**  — All retained cognitive receipts

Returns all retained cognitive receipts (up to `max_receipts`, default 1000). Each receipt links to the previous via SipHash-2-4, forming a tamper-evident chain independent of the RVF store's XOR/add chain.

**`POST /api/v1/cognitive/tick`** · **AUTH** — Force immediate cognitive tick

Forces an immediate cognitive tick outside the normal 30-second schedule. Computes spectral coherence on the current kNN graph, accumulates evidence, and appends a new receipt to the cognitive witness chain. Useful for testing or after bulk operations.

**`GET /api/v1/cognitive/config`**  — Current cognitive container configuration

Returns the cognitive container's configuration: whether it is enabled, tick interval (in optimizer cycles), slab size in bytes, and maximum retained receipts.

**`PUT /api/v1/cognitive/config`** · **AUTH** — Update cognitive container configuration

Updates the cognitive container configuration. Supports: `enabled` (bool), `tick_every_n_cycles` (how often to tick relative to the optimizer loop), `slab_size` (memory slab in bytes), and `max_receipts` (receipt chain cap).

Example body (pre-filled on the page):

```json
{"enabled":true,"tick_every_n_cycles":3,"slab_size":524288,"max_receipts":1000}
```

### Import / Export - RVF file import and store export


**`POST /api/v1/store/import`** · **AUTH** — Import .rvf file from filesystem path

Imports vectors from an `.rvf` file on the filesystem. The file must be placed on the Pi first (via SCP or USB drive). Validates dimension match (rejects with 409 on mismatch) and deduplicates by content hash. Returns imported/rejected counts.

Example body (pre-filled on the page):

```json
{"path":"/var/lib/cognitum/incoming/data.rvf"}
```

**`POST /api/v1/store/export`** · **AUTH** — Export current store as .rvf file

Exports the current vector store as a new `.rvf` file at the specified path. Only live (non-deleted) vectors are included. The exported file can be imported by another Cognitum Seed or used for backup.

Example body (pre-filled on the page):

```json
{"path":"/tmp/export.rvf"}
```

**`GET /api/v1/store/import/formats`**  — Supported import formats and dimension info

Returns the list of supported import formats (currently `.rvf` only), the store's current dimension, and total vector count. Use this to verify compatibility before importing.

### Security - SHA-256 witness, Ed25519 OTA, mTLS, rate limiting


**`GET /api/v1/security/status`**  — Auth method, protections, witness algorithm, build key

Returns comprehensive security status: authentication method (pairing/mTLS), witness hash algorithm (sha256), build key presence, rate limiter state, path validation, and boot integrity overview.

**`GET /api/v1/security/build-key`**  — Build key configuration and public key hex

Returns whether a build key is configured and the hex-encoded public key. When configured, firmware updates require a valid Ed25519 signature matching this key.

**`POST /api/v1/security/build-key`** · **AUTH** — Provision Ed25519 build key for OTA signing

Provision the Ed25519 public key used to verify firmware signatures. Requires both bearer token auth AND localhost access (physical USB). Body: `{"public_key_hex":"...64 hex chars..."}`. Once set, all OTA updates must be signed with the matching private key.

**`GET /api/v1/firmware/status`**  — A/B slot info, boot count, rollback state

Returns firmware slot layout (A/B), current active slot, boot count, and whether automatic rollback is available. Part of the sealed appliance (ADR-045) firmware management.

**`POST /api/v1/firmware/update`** · **AUTH** — Ed25519-verified OTA firmware update

Upload new firmware binary with Ed25519 signature verification. Two modes: (1) detached signature via `X-Signature` header (hex-encoded), or (2) inline with `X-Signed: true` header where last 64 bytes are the signature. Writes to inactive slot and reboots.

**`GET /api/v1/boot/measurements`**  — Measured boot hashes and integrity

Returns SHA-256 measurements of boot components (kernel, rootfs, agent binary) for software-based measured boot. Allows verification that the running system matches expected hashes.

### Sync & Swarm - Epoch-based delta sync and peer discovery


**`GET /api/v1/store/sync?since_epoch=N`**  — Delta pull — only changes since epoch N

Returns vectors added and IDs deleted since the given epoch. Omit `since_epoch` for a full sync (backward compatible). Response includes `is_delta: true`, `vectors`, `deletions`, and `current_epoch`.

**`POST /api/v1/store/sync`** · **AUTH** — Delta push — ingest vectors and deletions from peer

Push vectors and deletions from a peer device. Accepts `vectors`, `deletions`, `source_device_id`, and `source_epoch`. Ingests via batch, applies deletions, records peer sync state.

Example body (pre-filled on the page):

```json
{"vectors":[],"deletions":[],"source_device_id":"peer-uuid","source_epoch":0}
```

**`GET /api/v1/swarm/status`**  — Peer count, discovery state, current epoch

Returns the swarm status: device ID, number of known peers, whether discovery is active, current epoch, total vectors, and uptime.

**`GET /api/v1/swarm/peers`**  — List known peers

Returns all known peers with their addresses, last-seen timestamps, and sync state. Alias for `/api/v1/peers`.

### WiFi - Wireless network management


**`GET /api/v1/wifi/status`**  — WiFi connection state

Returns current WiFi connection status, SSID, signal strength, and IP address if connected.

**`GET /api/v1/wifi/scan`**  — Scan for available networks

Scans for visible WiFi networks and returns SSIDs, signal strength, and security type. Returns empty list in virtual mode.

**`POST /api/v1/wifi/connect`** · **AUTH** — Connect to a WiFi network

Connect to a WiFi network by SSID and password. Requires pairing. On success, the device will be reachable at `cognitum.local` via mDNS.

Example body (pre-filled on the page):

```json
{"ssid":"MyNetwork","password":"secret"}
```

### Mesh Overlay - Secure peer-to-peer connectivity (ADR-084)


**`GET /api/v1/mesh/status`**  — Overlay status: registration, NAT type, connected peers

Returns mesh overlay status: registration state with control plane, overlay IP (100.64.x.x), public endpoint from STUN, NAT type classification, connected peer count, bytes sent/received, binary hash for attestation, and uptime.

**`GET /api/v1/mesh/peers`**  — List connected mesh peers with overlay IPs and state

Returns all mesh peers discovered via the control plane. Each peer includes device_id, hostname, overlay IP, connection state (IDLE/PROBING/DIRECT/RELAYED), latency, and bytes transferred. Peers are added from control plane heartbeat responses.

**`GET /api/v1/mesh/security`**  — Security config, feature flags, and all 7 disable methods

Shows mesh security posture: enabled state, remote access flag, 0-RTT setting, control plane connectivity, relay config, max peers, connected count, and all 7 methods to disable mesh (CLI flags, config file, runtime API, systemd).

**`POST /api/v1/mesh/disable`**  — Disable mesh at runtime (localhost only)

Immediately disables the mesh overlay without restarting the agent. Only accessible from localhost (127.0.0.1) or USB (169.254.42.x). Re-enable with POST /api/v1/mesh/enable.

### Cog Store - Application modules (88 cogs available) • Open Store →


**`GET /api/v1/apps`**  — List installed cogs with status and PID

Returns all installed cogs in `/var/lib/cognitum/apps/`. Each entry includes cog ID, installed status, running state, PID (if active), and binary path. Max 3 concurrent cogs enforced.

**`GET /api/v1/apps/available`**  — Browse 88 cogs from cloud registry

Fetches the live cog registry from `storage.googleapis.com/cognitum-apps/app-registry.json`. Returns 88 cogs across categories: health, security, industrial, smart home, AI/ML, trading. Each includes name, description, version, size, and difficulty. Requires internet (WiFi).

**`POST /api/v1/apps/install`** · **AUTH** — Install a cog from cloud

Downloads and installs a cog binary from the cloud registry. Requires pairing. The cog is saved to `/var/lib/cognitum/apps/{id}/` and can be started with POST `/api/v1/apps/{id}/start`.

Example body (pre-filled on the page):

```json
{"id":"presence"}
```

### Browser-console helper defined by the explorer page (verbatim)

```js
window.api=function(path,opts){
  opts=opts||{};
  var method=opts.method||'GET';
  var body=opts.body?JSON.stringify(opts.body):null;
  return fetch('/api/v1'+(path.charAt(0)==='/'?'':'/')+path,{
    method:method,headers:body?{'Content-Type':'application/json'}:{},body:body
  }).then(function(r){return r.json()}).then(function(d){console.log(d);return d});
};
api.get=function(p){return api(p)};
api.post=function(p,b){return api(p,{method:'POST',body:b})};
api.put=function(p,b){return api(p,{method:'PUT',body:b})};
api.del=function(p){return api(p,{method:'DELETE'})};
```

### Demo values baked into the mirror's header

The static mirror shows: Vectors 18911 · Epoch 49248 · Dim 8 · Store 5.23 MB · Uptime 2m · Paired Yes · footer "Device c5d6bbf3". These are a snapshot baked into the HTML, not live data.


## Appendix E — Device guide: API reference tables (verbatim)

Source: https://seed.cognitum.one/guide#api-core …

> `GETAUTH`/`POSTAUTH`/`PUTAUTH`/`DELETEAUTH` in the Method column means the method plus an AUTH badge (bearer pairing token required).

#### Core API Endpoints (30)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/status` | Device status: ID, uptime, vectors, epoch, dimension, paired |
| GET | `/api/v1/identity` | Device UUID, Ed25519 public key, firmware version |
| GET | `/api/v1/pair/status` | Pairing state and window countdown |
| POST | `/api/v1/pair` | Pair this client (requires open window), returns bearer token |
| POST | `/api/v1/pair/window` | Open 30s pairing window (localhost only) |
| GET | `/api/v1/pair/clients` | List paired clients (name, created_at, last_seen) |
| DELETEAUTH | `/api/v1/pair/{client_name}` | Unpair a client (self-unpair, requires bearer token) |
| GET | `/api/v1/store/status` | Store statistics: vector count, size, epoch, dimension |
| POSTAUTH | `/api/v1/store/ingest` | Batch ingest vectors (JSON body, optional dedup) |
| POST | `/api/v1/store/query` | k-NN similarity search (cosine/l2/dot, metadata filter) |
| POSTAUTH | `/api/v1/store/delete` | Soft-delete vectors by ID |
| GET | `/api/v1/store/sync` | Pull all live vectors for replication |
| POSTAUTH | `/api/v1/store/sync` | Push vectors from another store |
| GET | `/api/v1/witness/chain` | View the witness hash chain |
| POST | `/api/v1/witness/verify` | Verify chain integrity end-to-end |
| GET | `/api/v1/profiles` | List named optimization profiles |
| POSTAUTH | `/api/v1/profiles` | Create a new profile |
| GET | `/api/v1/custody/epoch` | Current monotonic epoch counter |
| GET | `/api/v1/custody/attestation` | Signed boot attestation (Ed25519) |
| GET | `/api/v1/custody/proof-stats` | Proof-gated operation statistics (tier counts, cache hits) |
| POSTAUTH | `/api/v1/custody/witness` | Append a manual witness entry |
| POSTAUTH | `/api/v1/custody/sign` | Sign arbitrary data with Ed25519 device key |
| POST | `/api/v1/custody/verify` | Verify an Ed25519 signature |
| GET | `/api/v1/optimize/status` | Background optimizer loop state |
| POSTAUTH | `/api/v1/optimize/trigger` | Force immediate optimization cycle |
| GET | `/api/v1/optimize/metrics` | Compaction and rebuild statistics |
| GET | `/api/v1/boundary` | Structural fragility, min-cut, partitions, boundary hash |
| POSTAUTH | `/api/v1/boundary/recompute` | Force fresh boundary analysis |
| GET | `/api/v1/delivery/image` | Delivery image metadata for export |
| GET | `/api/v1/demo/coherence` | Quick coherence health check |
| POST | `/api/v1/demo/ingest-sample` | Ingest 100 random sample vectors |

#### Store v2 API Endpoints (9)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/store/vectors/{id}` | O(1) lookup: vector data, metadata, slot, deletion status |
| PUTAUTH | `/api/v1/store/vectors/{id}/metadata` | Update metadata without re-ingesting the vector |
| DELETEAUTH | `/api/v1/store/vectors` | Batch delete (alias of POST /store/delete) |
| POSTAUTH | `/api/v1/store/compact` | Manual compaction: rewrite RVF excluding deleted |
| GET | `/api/v1/store/deleted` | List tombstoned vector IDs |
| GET | `/api/v1/store/graph/stats` | kNN graph health: nodes, edges, avg degree, orphans |
| GET | `/api/v1/store/graph/neighbors/{id}` | k=16 nearest neighbors with similarity scores |
| GET | `/api/v1/delta/stream` | Current store snapshot: epoch, vectors, witness head |
| GET | `/api/v1/delta/history` | Full delta history since boot |

#### Sensor API Endpoints (17)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/sensor/list` | Active sensors: names, drivers, health |
| GET | `/api/v1/sensor/latest/{name}` | Latest reading from a named sensor |
| GET | `/api/v1/sensor/stream` | All channel readings: raw, normalized, quality code |
| GET | `/api/v1/sensor/store/status` | Sensor embedding store metrics |
| GET | `/api/v1/sensor/gpio/pins` | GPIO pin layout and assignments |
| GET | `/api/v1/sensor/embedding/latest` | Latest 45-dim embedding vector |
| GET | `/api/v1/sensor/embedding/config` | Embedding pipeline configuration |
| PUTAUTH | `/api/v1/sensor/embedding/config` | Update embedding config |
| GET | `/api/v1/sensor/drift/status` | Drift detection: PH + ADWIN + ESN state |
| GET | `/api/v1/sensor/drift/history` | Recent drift events ring buffer |
| GET | `/api/v1/sensor/actuators` | Actuator outputs: state, duty cycle, events |
| POSTAUTH | `/api/v1/sensor/actuator/fire/{n}` | Fire actuator N |
| GET | `/api/v1/sensor/reflex/rules` | Reflex arc rules: triggers and actions |
| PUTAUTH | `/api/v1/sensor/reflex/rules` | Update reflex rules |
| GET | `/api/v1/sensor/coprocessor/status` | HD gate coprocessor: baseline, threshold, stats |
| GET | `/api/v1/sensor/coprocessor/latest` | Latest coprocessor reading |
| GET | `/api/v1/sensor/config` | Full sensor subsystem configuration |

#### Thermal API Endpoints (13)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/thermal/state` | Temperature, zone, frequency, derivative, throttle flags |
| GET | `/api/v1/thermal/governor` | Governor decision: demand, target, ceiling, turbo state |
| GET | `/api/v1/thermal/telemetry` | Per-tick telemetry ring buffer |
| GET | `/api/v1/thermal/silicon-profile` | Per-chip characterization results |
| GET | `/api/v1/thermal/accuracy` | Boosted vs baseline mismatch tracker |
| GET | `/api/v1/thermal/dvfs-profile` | Learned voltage/stability profile |
| GET | `/api/v1/thermal/turbo` | Turbo burst scheduler state |
| GET | `/api/v1/thermal/coherence` | Frequency/phase boundary correlation test |
| GET | `/api/v1/thermal/config` | Governor config parameters |
| GET | `/api/v1/thermal/stats` | Session statistics: zone/freq distribution |
| PUTAUTH | `/api/v1/thermal/config` | Update governor parameters |
| POSTAUTH | `/api/v1/thermal/characterize` | Run silicon characterization (~30s) |
| POSTAUTH | `/api/v1/thermal/boost` | Manual turbo burst request |

#### Coherence API Endpoints (5)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/coherence/profile` | Current temporal coherence score and slice count |
| GET | `/api/v1/coherence/profile/history` | Last 10 profiles (ring buffer) |
| GET | `/api/v1/coherence/phases` | Detected phase boundaries with persistence count |
| GET | `/api/v1/coherence/orphans` | Vectors with no kNN connections |
| PUTAUTH | `/api/v1/coherence/config` | Update temporal parameters |

#### Cognitive API Endpoints (7)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/cognitive/status` | Epoch, tick count, SCS, chain validity |
| GET | `/api/v1/cognitive/snapshot` | Full container snapshot (edges, evidence, SCS) |
| GET | `/api/v1/cognitive/witness` | Latest receipt + chain verification |
| GET | `/api/v1/cognitive/witness/chain` | All retained receipts (up to 1000) |
| POSTAUTH | `/api/v1/cognitive/tick` | Force immediate cognitive tick |
| GET | `/api/v1/cognitive/config` | Container configuration |
| PUTAUTH | `/api/v1/cognitive/config` | Update container configuration |

#### Import / Export Endpoints (3)

| Method | Path | Description |
|---|---|---|
| POSTAUTH | `/api/v1/store/import` | Import .rvf from filesystem path (validates dim) |
| POSTAUTH | `/api/v1/store/export` | Export store as .rvf to filesystem path |
| GET | `/api/v1/store/import/formats` | Supported formats and dimension info |

#### Security & Firmware Endpoints (8)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/security/status` | Auth method, protections, witness algorithm, build key status |
| GET | `/api/v1/security/build-key` | Build key configuration and public key hex |
| GET | `/api/v1/firmware/status` | A/B slot info, boot count, rollback state |
| POSTAUTH | `/api/v1/firmware/update` | Ed25519-verified OTA update (X-Signature header or inline sig) |
| GET | `/api/v1/boot/measurements` | Measured boot chain hashes (ADR-045 Software TEE) |
| GET | `/api/v1/wifi/status` | WiFi connection state and saved networks |
| GET | `/api/v1/wifi/scan` | Scan for available WiFi networks (calls nmcli) |
| POSTAUTH | `/api/v1/wifi/connect` | Connect to WiFi network (ssid + password in JSON body) |

#### Mesh Overlay Endpoints (7)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/mesh/status` | Overlay status: registration, NAT type, connected peers, uptime |
| GET | `/api/v1/mesh/peers` | List connected mesh peers with overlay IPs, latency, state |
| POST | `/api/v1/mesh/send` | Send message to a remote peer (target + payload) |
| GET | `/api/v1/mesh/resolve/{name}` | Resolve peer hostname to overlay IP |
| GET | `/api/v1/mesh/security` | Security config, feature flags, disable methods |
| POST | `/api/v1/mesh/disable` | Disable mesh at runtime (localhost only) |
| POST | `/api/v1/mesh/enable` | Re-enable mesh at runtime (localhost only) |

Mesh endpoints require the `mesh` feature to be compiled. Returns 404 when mesh is not available. The `/disable` and `/enable` endpoints only work from localhost (127.0.0.1 or USB 169.254.42.1) for security.

#### Sync & Swarm Endpoints (10)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/store/sync?since_epoch=N` | Delta pull — returns only vectors/deletions since epoch N |
| POSTAUTH | `/api/v1/store/sync` | Delta push — ingest vectors + apply deletions from peer |
| GET | `/api/v1/sync/delta` | ADR-040 delta pull — vectors/deletions since given epoch |
| POSTAUTH | `/api/v1/sync/delta` | ADR-040 delta push — send vectors + deletions to peer |
| GET | `/api/v1/peers` | List known multi-seed peers with last-seen timestamps |
| POSTAUTH | `/api/v1/peers/sync` | Push vector sync to a peer seed |
| GET | `/api/v1/swarm/status` | Peer count, discovery state, current epoch |
| GET | `/api/v1/swarm/peers` | List known peers (alias for /peers) |
| GET | `/api/v1/sync/stats` | Delta sync bandwidth metrics (vectors sent/received, bytes) |
| GET | `/api/v1/cluster/health` | Cluster status: peer count, sync age, discovery state |

##### Delta Sync Example

```
# Pull only changes since epoch 50
curl -sk "https://169.254.42.1:8443/api/v1/store/sync?since_epoch=50"
# Response: {"is_delta":true, "vectors":[...], "deletions":[12,45], "current_epoch":73}

# Push changes to peer
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/sync \
  -H "Content-Type: application/json" \
  -d '{"vectors":[[1,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]],"deletions":[99],"source_device_id":"peer-uuid","source_epoch":30}'
```

#### MCP Tools — 114 Tools, 21 Groups (ADR-058)

All MCP communication uses JSON-RPC 2.0 via `POST /mcp`. Session must be initialized before calling tools. Scope controls how many tools are advertised.

| Method | Endpoint | Description |
|---|---|---|
| POST | `initialize` | Start session with scope negotiation (`experimental.cognitum.toolScope`) |
| POST | `tools/list` | List tools (scope-filtered) with annotations: authClass, readOnlyHint, destructiveHint |
| POST | `tools/call` | Call a tool by name. Auth class enforced. Audit trail for mutations. |
| POST | `resources/list`, `resources/read` | 4 resources (status, store, witness, thermal) |
| POST | `prompts/list`, `prompts/get` | 3 guided prompts (diagnose, gpio setup, run kernel) |
| POST | `tasks/list`, `tasks/get`, `tasks/cancel` | Async task management |

Group A: Guide (6 tools) -- public, always available

| Tool | Auth | Description |
|---|---|---|
| `seed.guide.overview` | public | System overview: architecture, capabilities, all groups |
| `seed.guide.groups` | public | List tool groups with counts and auth tiers |
| `seed.guide.endpoints` | public | List endpoints by group with params, auth, examples |
| `seed.guide.search` | public | Search tools by keyword across all groups |
| `seed.guide.explain` | public | Explain concepts: witness chain, RVF, DVFS, NCM, etc. |
| `seed.guide.tutorials` | public | Step-by-step workflows: pair, query, ingest, gpio, ota, etc. |

Group B: Device (5 tools)

| Tool | Auth | Endpoint | Description |
|---|---|---|---|
| `seed.device.status` | public | GET /api/v1/status | Hardware, firmware, uptime, store stats |
| `seed.device.identity` | paired | GET /api/v1/identity | UUID, public key, cert fingerprint |
| `seed.device.security` | paired | GET /api/v1/security/status | Security posture: TLS, auth, rate limits |
| `seed.device.build_key` | paired | GET /api/v1/security/build-key | Build key status |
| `seed.device.cluster_health` | paired | GET /api/v1/cluster/health | Cluster health (multi-seed) |

Groups C-D: Witness (3) + Custody (6)

| Tool | Auth | Description |
|---|---|---|
| `seed.witness.chain` | paired | Get witness chain entries |
| `seed.witness.verify` | paired | Verify a witness entry |
| `seed.witness.get` | paired | Single-entry lookup by witnessId |
| `seed.custody.epoch` | paired | Current custody epoch |
| `seed.custody.attestation` | paired | Attestation report |
| `seed.custody.proof_stats` | paired | Proof chain statistics |
| `seed.custody.witness` | privileged | Create custody witness |
| `seed.custody.sign` | privileged | Sign data with device key |
| `seed.custody.verify` | paired | Verify custody signature |

Groups E-G: Memory (2) + RVF (5) + Store (12)

| Tool | Auth | Description |
|---|---|---|
| `seed.memory.query` | paired | Semantic search with filters, witness tracking |
| `seed.memory.upsert` | privileged | Insert/update vectors |
| `seed.rvf.container.list` | paired | List RVF containers |
| `seed.rvf.kernel.list` | paired | List available kernels |
| `seed.rvf.kernel.call` | privileged* | Execute kernel (escalates to dangerous for mutating) |
| `seed.rvf.explore` | public | Explore RVF internals by aspect |
| `seed.rvf.inspect` | paired | Inspect RVF entry: binary header, witness, metadata |
| `seed.store.*` (12) | mixed | status, ingest, delete, query, compact, deleted, graph_stats, sync_pull/push, import, export, import_formats |

Groups H-K: Sensor (17) + Thermal (13) + Coherence (5) + Cognitive (7)

| Tool | Auth | Description |
|---|---|---|
| `seed.sensor.*` (17) | mixed | list, gpio_pins/read/write, stream, embeddings, drift, actuators, reflex rules, coprocessor, config |
| `seed.thermal.*` (13) | mixed | state, governor, telemetry, silicon profile, characterize, accuracy, DVFS, turbo, boost, coherence, config, stats |
| `seed.coherence.*` (5) | mixed | profile, history, phases, orphans, config |
| `seed.cognitive.*` (7) | mixed | status, snapshot, witness, witness_chain, tick, config_get, config_set |

Groups L-N: Pair (4) + Firmware (6) + WiFi (3) -- dangerous

| Tool | Auth | Description |
|---|---|---|
| `seed.pair.*` (4) | dangerous | status, clients, initiate, window |
| `seed.firmware.*` (6) | dangerous | status, update, upgrade_status/check/apply, boot_measurements |
| `seed.wifi.*` (3) | dangerous | status, scan, connect |

Groups P-U: Swarm (5) + Optimize (3) + Boundary (2) + Delta (4) + Delivery (1) + Admin (5)

| Tool | Auth | Description |
|---|---|---|
| `seed.swarm.*` (5) | paired | status, peers.list/detail/sync, sync_stats |
| `seed.optimize.*` (3) | mixed | status, trigger, metrics |
| `seed.boundary.*` (2) | mixed | get, recompute |
| `seed.delta.*` (4) | paired | stream, history, sync_pull, sync_push |
| `seed.delivery.image` | paired | Get delivery image |
| `seed.admin.*` (5) | dangerous | build_key_provision, profiles_list/create, demo_coherence/ingest |

##### Wire Format

```
# Request (using canonical tool name):
{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}

# Response (with annotations):
{"jsonrpc":"2.0","result":{"content":[{"type":"text","text":"{\"deviceId\":\"...\",\"uptimeSecs\":120,...}"}]},"id":3}

# Auth denied (wrong auth class):
{"jsonrpc":"2.0","error":{"code":-32001,"message":"Auth class 'dangerous' required","data":{"tool":"seed.firmware.update","requiredAuthClass":"dangerous"}},"id":4}
```

##### Headers

| Header | Direction | Description |
|---|---|---|
| `X-MCP-Session` | Response | Session ID (SHA-256 of device ID + timestamp) |
| `Origin` | Request | Validated for DNS rebinding protection. Allowed: localhost, 169.254.42.1, cognitum.local, file:// |

#### Upgrade & Other Endpoints (2)

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/upgrade/status` | Running firmware version and build target |
| POSTAUTH | `/api/v1/upgrade/apply` | Upload new binary (octet-stream body) |
| GET | `/api/v1/upgrade/check` | Remote update check (version, build-key status, OTA methods, network) |
| GET | `/api/v1/ota/config` | Auto-update settings (enabled, interval, channel, last check) |
| POSTAUTH | `/api/v1/ota/config` | Change auto-update settings (disable or adjust interval) |
| POSTAUTH | `/api/v1/ota/check-now` | Force an immediate auto-update check (wakes the 6h sleep) |
| GET | `/api/v1/ota/log` | History of applied OTA updates (from, to, sha256, timestamp) |

##### OTA auto-update behavior

Every 6 hours by default, the agent fetches `https://storage.googleapis.com/cognitum-apps/firmware/latest.json`, compares versions, and if newer, downloads + verifies SHA-256 + atomically replaces the binary + restarts the service. Default: enabled.

Disable auto-update (AUTH required):

```
curl -sk -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -d '{"enabled":false}' https://<seed>:8443/api/v1/ota/config
```

Force an immediate check (AUTH required):

```
curl -sk -X POST -H "Authorization: Bearer $TOKEN" \
  https://<seed>:8443/api/v1/ota/check-now
```

The call returns `{"triggered":true}` immediately — the update check runs asynchronously. Poll `GET /api/v1/upgrade/check` to see `last_check_epoch` / `last_update_version` reflect the outcome. If an update is applied, the service restarts ~2s after the download completes.

CLI disable (requires editing the systemd unit): add `--no-auto-update` to `ExecStart` in `cognitum-agent.service`, then `systemctl daemon-reload && systemctl restart cognitum-agent`.


## Appendix F — Device guide: MCP Proxy section (verbatim)

Source: https://seed.cognitum.one/guide#mcp

#### MCP Proxy (ADR-047)

The Model Context Protocol proxy exposes the Seed's capabilities to AI assistants (Claude, GPT, etc.) via JSON-RPC 2.0 over Streamable HTTP at `/mcp`. 12 tools across 6 groups, 4 resources, 3 guided prompts, and a default-deny policy engine.

##### Architecture

###### Transport

Streamable HTTP at `/mcp`. POST for JSON-RPC, GET for SSE (planned), OPTIONS for CORS. Available on both HTTP (:80) and HTTPS (:8443). DNS rebinding protection via Origin validation.

###### Policy Engine

4-tier auth classes: `public` (always), `paired` (needs pairing), `privileged` (needs grant), `dangerous` (needs grant + confirm). Scope negotiation via MCP `initialize`.

###### Witness Binding

Every tool call that modifies state records a witness entry. Audit trail includes caller, args hash, result hash.

##### Tool Scopes

| Scope | Tools | Description |
|---|---|---|
| `default` | 24 | Essential tools for AI assistants (safe reads + query) |
| `full` | 114 | All canonical tools across 21 groups |
| `minimal` | 18 | 12 legacy v1 tools + 6 guide (backward compat) |

Set via `capabilities.experimental.cognitum.toolScope` in the `initialize` request.

##### Auth Classes

| Class | Policy | Examples |
|---|---|---|
| public | Always allowed | seed.guide.*, seed.device.status |
| paired | Requires pairing | seed.memory.query, seed.store.status |
| privileged | Pairing + grant | seed.memory.upsert, seed.thermal.config_set |
| dangerous | Grant + confirm | seed.firmware.update, seed.wifi.connect |

##### Tool Groups (21)

Default Scope (24 tools) -- click to expand

| Group | Tools in Default | Count |
|---|---|---|
| `guide` | overview, groups, endpoints, search, explain, tutorials | 6 |
| `device` | status, identity, security, cluster_health | 4 |
| `witness` | chain, verify, get | 3 |
| `custody` | epoch, attestation, proof_stats | 3 |
| `memory` | query | 1 |
| `rvf` | container.list, kernel.list | 2 |
| `store` | status | 1 |
| `sensor` | list | 1 |
| `swarm` | status, peers.list | 2 |
| `coherence` | profile | 1 |

Full Scope -- All 21 Groups (114 tools) -- click to expand

| Group | Tools | Auth Tier |
|---|---|---|
| `guide` (6) | overview, groups, endpoints, search, explain, tutorials | public |
| `device` (5) | status, identity, security, build_key, cluster_health | paired |
| `witness` (3) | chain, verify, get | paired |
| `custody` (6) | epoch, attestation, proof_stats, witness, sign, verify | mixed |
| `memory` (2) | query, upsert | mixed |
| `rvf` (5) | container.list, kernel.list, kernel.call, explore, inspect | mixed |
| `store` (12) | status, ingest, delete, query, compact, deleted, graph_stats, sync_pull, sync_push, import, export, import_formats | mixed |
| `sensor` (17) | list, gpio_pins, gpio_read, gpio_write, stream, store_status, embedding_latest, embedding_config_get/set, drift_status/history, actuators, reflex_rules_get/set, coprocessor_status/latest, config | mixed |
| `thermal` (13) | state, governor, telemetry, silicon_profile, characterize, accuracy, dvfs_profile, turbo, boost, coherence, config_get, config_set, stats | mixed |
| `coherence` (5) | profile, history, phases, orphans, config | mixed |
| `cognitive` (7) | status, snapshot, witness, witness_chain, tick, config_get, config_set | mixed |
| `pair` (4) | status, clients, initiate, window | dangerous |
| `firmware` (6) | status, update, upgrade_status, upgrade_check, upgrade_apply, boot_measurements | dangerous |
| `wifi` (3) | status, scan, connect | dangerous |
| `swarm` (5) | status, peers.list, peers.detail, peers.sync, sync_stats | paired |
| `optimize` (3) | status, trigger, metrics | mixed |
| `boundary` (2) | get, recompute | mixed |
| `delta` (4) | stream, history, sync_pull, sync_push | paired |
| `delivery` (1) | image | paired |
| `admin` (5) | build_key_provision, profiles_list, profiles_create, demo_coherence, demo_ingest | dangerous |

##### Connection Flow

```
# 1. Initialize the MCP session (default scope = 24 tools)
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"my-client","version":"1.0"},"capabilities":{"experimental":{"cognitum":{"toolScope":"default"}}}}}'

# 2. Send initialized notification
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

# 3. List available tools
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}'

# 4. Call a tool
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}'
```

##### Try It — MCP Initialize + Status

Initialize & Get Status
Click "Initialize & Get Status" to test MCP...

##### Try It — MCP Tools List

List Tools
Click "List Tools" to see MCP tools (scope-dependent)...

##### Try It — MCP Query Vectors

Query (k=5)
Click "Query" to search vectors via MCP...

##### Resources & Prompts

Resources (read via `resources/read`):

| URI Pattern | Description |
|---|---|
| `seed://{deviceId}/status` | Real-time device status and metrics |
| `rvf://{deviceId}/store` | Vector store epoch, vectors, dimension |
| `witness://{deviceId}/chain` | Witness chain head hash and depth |
| `telemetry://{deviceId}/thermal` | Thermal governor state |

Prompts (expand via `prompts/get`):

| Prompt | Arguments | Description |
|---|---|---|
| `seed_diagnose` | (none) | Guided health diagnosis: status, witness, thermal, store |
| `seed_safe_gpio_setup` | pin, direction | Safe GPIO pin configuration with policy check |
| `seed_run_kernel` | kernelId | Run an RVF kernel with safety checks and witness verification |

##### Batch Requests

Send multiple JSON-RPC calls in a single HTTP POST as a JSON array. Notifications (no `id`) return HTTP 202.

```
# Batch: initialize + list tools in one request
curl -s -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -d '[
  {"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"test"}}},
  {"jsonrpc":"2.0","method":"notifications/initialized"},
  {"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}
]'
```

AI Client Integration (Claude, GPT, Cursor, etc.)

###### Claude Desktop / Claude Code

Add to your `claude_desktop_config.json` or `.claude/settings.json`:

```
{
  "mcpServers": {
    "cognitum-seed": {
      "url": "http://169.254.42.1/mcp",
      "transport": "streamable-http"
    }
  }
}
```

Claude will discover all 12 tools, 4 resources, and 3 prompts automatically via the MCP handshake.

###### Any MCP-Compatible Client

Point your client at the Streamable HTTP endpoint:

| Setting | Value |
|---|---|
| Endpoint URL | `http://169.254.42.1/mcp` (USB) or `https://169.254.42.1:8443/mcp` (TLS) |
| Transport | Streamable HTTP (POST JSON-RPC 2.0) |
| Protocol Version | `2025-11-25` |
| Auth | None required for `Observe` + `Memory` groups |

###### MCP Handshake Sequence

Every MCP session follows this 3-step flow:

```
# Step 1: Initialize (get server capabilities)
POST /mcp  {"jsonrpc":"2.0","method":"initialize","id":1,
  "params":{"protocolVersion":"2025-11-25",
    "clientInfo":{"name":"my-app","version":"1.0"}}}

# Step 2: Confirm initialization
POST /mcp  {"jsonrpc":"2.0","method":"notifications/initialized"}

# Step 3: Use tools, resources, or prompts
POST /mcp  {"jsonrpc":"2.0","method":"tools/call","id":2,
  "params":{"name":"seed.status.get","arguments":{}}}
```

Or send all three as a JSON array batch in a single POST.

###### Available Capabilities

| Capability | Methods | Count |
|---|---|---|
| Tools | `tools/list`, `tools/call` | 12 tools in 6 groups |
| Resources | `resources/list`, `resources/read`, `resources/subscribe` | 4 static + 3 templates |
| Prompts | `prompts/list`, `prompts/get` | 3 guided prompts |
| Tasks | `tasks/list`, `tasks/get`, `tasks/cancel` | Async tool execution |
| Logging | `logging/setLevel` | Runtime log control |

###### Example: Query Vectors from Claude

Once configured, Claude can use natural language:

```
# User: "Search the seed for vectors similar to [0.1, 0.2, ...]"
# Claude calls: seed.memory.query with {"query":[0.1,0.2,...], "k":10}
# User: "What's the device status?"
# Claude calls: seed.status.get
# User: "Diagnose this seed"
# Claude uses prompt: seed_diagnose
```

###### WiFi Access (SSH Tunnel)

If connecting over WiFi instead of USB, tunnel MCP through SSH for security:

```
ssh -L 8444:127.0.0.1:8444 genesis@cognitum.local
```

Then point your MCP client at `http://localhost:8444/mcp`.


## Appendix G — Device guide: Pairing & Authentication section (verbatim)

Source: https://seed.cognitum.one/guide#pairing

#### Pairing & Authentication (ADR-048)

Pairing authorizes your client to use write endpoints (ingest, delete, config updates, OTA, actuator fire). Read-only endpoints work without pairing. Each client receives a unique bearer token during pairing that must be included in all write requests.

##### How It Works

- Open pairing window — `POST /api/v1/pair/window` opens a 30-second window. Accepted from: USB (169.254.x.x), Setup WiFi AP (192.168.4.x), localhost, or any LAN client when the device is unpaired (ADR-086).

- Pair — `POST /api/v1/pair` with `{"client_name":"my-laptop"}`. The server generates a 256-bit random token and returns it. The server stores only the SHA-256 hash of the token.

- Save the token — This guide saves it to `localStorage` automatically. CLI users must save the token manually; it is shown only once.

- Authenticate — Include `Authorization: Bearer <token>` on every write request. The guide does this automatically.

Cognitum Hub: No USB gadget available. On first boot, connect to the Cognitum-Setup-XXXX WiFi network (password shown on the SD card label or via `/api/v1/network/setup-wifi/credentials`) and pair from `http://192.168.4.1/guide`. Alternatively, if you're on the same WiFi network, just click Pair below — unpaired devices accept pairing from any LAN client.

 Try it — Pair your device

Pair
Unpair

```
# Step 1: Open pairing window (USB, Setup WiFi, or LAN when unpaired)
curl -s -X POST http://cognitum.local/api/v1/pair/window

# Step 2: Pair and receive token
curl -s -X POST http://cognitum.local/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"client_name":"my-laptop"}'

# Step 3: Use token in subsequent requests
curl -s -X POST http://cognitum.local/api/v1/store/ingest \
  -H 'Authorization: Bearer <your-token>' \
  -H 'Content-Type: application/json' \
  -d '{"vectors":[[0,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}'
```

Click "Pair" to initiate pairing...

Tip: Once paired, all AUTH endpoints accept your bearer token. Each client has its own token — revoking one does not affect others. Tokens persist across reboots on the server side (`/var/lib/cognitum/clients.json`).

Important: The token is shown only once at pairing time. If you lose it, you must unpair and re-pair. The guide saves it to `localStorage` automatically. On Cognitum Hubs, use SSH (`curl -X POST http://localhost/api/v1/pair/window`) to re-open the window after initial pairing.

##### Paired Clients

View all clients currently paired with this Seed.

 Try it — List paired clients
List

```
curl -sk https://169.254.42.1:8443/api/v1/pair/clients
```

Click "List" to see paired clients...


## Appendix H — Cog management API calls made by the Cog Store page (verbatim JS excerpts)

Source: https://seed.cognitum.one/store (inline script)

| Call | Used for |
|---|---|
| `GET /api/v1/apps?v=<ts>` | list installed cogs; response `{installed:[{id,running,...}]}` |
| `GET /api/v1/apps/available` | live registry (needs internet) |
| `GET /api/v1/wifi/status` | checked before install (`connected`, `ip_address`) |
| `POST /api/v1/apps/install` body `{"id":"<cog-id>"}` | install; success when `res.ok && data.binary !== false`; errors in `data.error` / `data.reason` |
| `DELETE /api/v1/apps/{id}` | uninstall |
| `POST /api/v1/apps/{id}/start` | start; `data.status` is `started` or `already_running`, else `data.error` |
| `POST /api/v1/apps/{id}/stop` | stop |
| `GET /api/v1/apps/{id}/logs` | logs; `data.output[]` (and an errors list) |
| `GET /api/v1/apps/{id}/config` | current live config |
| `PUT /api/v1/apps/{id}/config` body = flat JSON of config keys | save config ("will take effect on next start") |
| `GET /api/v1/csi/nodes` | ESP32 CSI nodes; `data.nodes` or bare array |
| `GET /api/v1/sensor/stream` | live sensor frame; fields read: `sample_count`, `samples[]`, `sample_rate_hz`, `samples[0].sensor` |
| `GET/PUT /api/v1/framework/settings` | framework defaults (from /framework page) |

Verbatim excerpts:

```js
async function uninstallCog(id) {
  if (!installedCogs.has(id)) return;
  if (!confirm('Uninstall ' + id + '?')) return;
  try {
    const res = await fetch('/api/v1/apps/' + id, { method: 'DELETE' });
    if (res.ok) {
      installedCogs.delete(id);
    }
  } catch (e) {
    installedCogs.delete(id);
  }
  renderCogs();
  updateFeaturedButtons();
}


// ...

async function startCog(id) {
  try {
    const res = await fetch('/api/v1/apps/' + id + '/start', { method: 'POST' });
    const data = await res.json();
    if (data.status === 'started' || data.status === 'already_running') {
      runningCogs.add(id);
    } else if (data.error) {
      alert(data.error);
    }
  } catch(e) { console.error('Start error:', e); }
  renderCogs(); updateFeaturedButtons();
}


// ...

async function stopCog(id) {
  try {
    await fetch('/api/v1/apps/' + id + '/stop', { method: 'POST' });
    runningCogs.delete(id);
  } catch(e) { console.error('Stop error:', e); }
  renderCogs(); updateFeaturedButtons();
}


// ...

async function viewLogs(id) {
  try {
    const res = await fetch('/api/v1/apps/' + id + '/logs');
    const data = await res.json();
    const detail = document.getElementById('detail-' + id);
    if (detail) {
      detail.innerHTML = '<div style="padding:12px"><h4 style="color:var(--cyan);margin:0 0 4px;font-size:11px">Output</h4><pre style="background:#0a0a0a;border:1px solid var(--border);border-radius:6px;padding:8px;max-height:200px;overflow:auto;font-size:11px;color:var(--t2);white-space:pre-wrap">' +
        (data.output||[]).join('\n') +
        '</pre><h4 style="color:var(--amber);margin:8px 0 4px;font-size:11px">Errors</h4><pre style="background:#0a0a0a;border:1px solid var(--border);border-radius:6px;padding:8px;max-height:100px;overflow:auto;font-size:11px;color:var(--red);white-space:pre-wrap">' +
        (data.errors||[]).join('\n') +
        '</pre></div>';
      detail.classList.add('open');
    }
  } catch(e) { console.error('Logs error:', e); }
}


// ...

async function checkInstalled() {
  try {
    const res = await fetch('/api/v1/apps?v=' + Date.now());
    if (res.ok) {
      const data = await res.json();
      installedCogs.clear();
      runningCogs.clear();
      (data.installed || []).forEach(app => {
        let parsed = typeof app === 'string' ? (() => { try { return JSON.parse(app); } catch(e) { return {id:app}; } })() : app;
        if (parsed.id) {
          installedCogs.add(parsed.id);
          if (parsed.running) runningCogs.add(parsed.id);
        }
      });
      console.log('[CogStore] Installed:', installedCogs.size, 'Running:', runningCogs.size);
      renderCogs();
      updateFeaturedButtons();
    }
  } catch(e) { console.log('[CogStore] checkInstalled error:', e); }
}
```


## Appendix I — /developers (Developer Portal) (verbatim strings)

Source: https://cognitum.one/developers

> Verbatim strings extracted from the page's JavaScript chunk (`DeveloperPortalPage-2PDAPH1A.js, ApiKeyDisplay-KM2GlLjI.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `DeveloperPortalPage-2PDAPH1A.js`:_

- v0.23.0
- admin
- boundary
- cognitive
- cogs
- coherence
- custody
- delivery
- delta
- device
- firmware
- framework
- guide
- memory
- optimize
- pair
- rvf
- sensor
- store
- swarm
- thermal
- wifi
- witness
- https://api.cognitum.one
- **title:** SDKs
- **description:** Node, Python, and Rust v0.3 source contracts. Direct Seed clients are documented; root cloud-client compatibility with the /v1 gateway remains a release blocker.
- **href:** /sdks
- **tag:** Python · JS · Rust
- **title:** API Reference
- **description:** The 60-operation intersection that exists in the local OpenAPI, gateway route table, and upstream source. Eight declarations are withheld pending implementation.
- **href:** /api
- **tag:** REST API
- **title:** MCP Tools
- **description:** ${c.length} bounded end-user tool definitions for Model Context Protocol clients. Staging transport, auth, and tool-catalog parity validation is pending.
- **href:** /mcp
- **tag:** AI Agents
- **title:** Claude Code workflow plugin
- **description:** The local marketplace manifest declares cog development workflows. Deployment remains subject to release evidence and scoped operator approval.
- **href:** /sdks/claude-code
- **tag:** cog-dev · Marketplace
- **title:** Seed Device API
- **description:** The generated ${d.firmware} Seed contract records ${d.scopes.full} full-scope tools across ${d.domains.length} domains. Hardware/live validation is pending.
- **href:** https://seed.cognitum.one
- **tag:** On-Device
- **title:** Security
- **description:** Local authentication and signature contracts, with staging CORS, tenant-isolation, rate-limit, replay, and transport validation still required.
- **href:** /security
- **tag:** Ed25519 & OTA
- **title:** MetaHarness
- **description:** ${h.headline} The v0.3 SDK client is a fail-closed contract preview until a versioned bridge ships.
- **tag:** Contract preview
- **label:** Seed firmware
- **label:** ESP32 add-on
- **label:** cognitum-sdk (Python)
- **label:** Python
- **href:** /sdks/python
- **badge:** Registry snapshot · v0.3.0
**cmd:**

```
pip install cognitum-sdk
```

- **label:** JavaScript / Node
- **href:** /sdks/javascript
- **badge:** Registry snapshot · v0.4.0
**cmd:**

```
npm install @cognitum-one/sdk
```

- **label:** Rust
- **href:** /sdks/rust
- **badge:** Registry snapshot · v0.3.0
**cmd:**

```
cargo add cognitum-one
```

- **label:** Claude Code plugin
- **href:** /sdks/claude-code
- **badge:** Local manifest snapshot
**cmd:**

```
/plugin install cognitum-mcp
```

- **path:** /.well-known/openapi.json
- **description:** Gateway OpenAPI declaration (also at /v1/openapi); it includes eight operations withheld from the locally traceable docs
- **url:** https://api.cognitum.one/.well-known/openapi.json
- **path:** /v1/health
- **description:** System health status endpoint
- **url:** https://api.cognitum.one/v1/health
- **name:** Cognitum Developer Portal
- **description:** Pre-release Cognitum developer contracts for the REST API, MCP, SDKs, and Seed. Staging and live validation are pending.
- **url:** https://cognitum.one/developers
- Developer Portal | Cognitum
- **content:** Build with Cognitum. cognitum-sdk on PyPI, REST API, MCP tools, Ed25519 security, and the cog-dev Claude Code marketplace plugin.
- **content:** Cognitum developers, cognitum-sdk, PyPI, cog-dev, Claude Code plugin, API, MCP tools, SDK, AI agents, IoT, Ed25519, developer portal
- **href:** https://cognitum.one/developers
- **content:** website
- **content:** https://cognitum.one/developers
- **content:** Cognitum Developer Portal
- **content:** Build with Cognitum. cognitum-sdk on PyPI, REST API, MCP tools, Ed25519 security, and the cog-dev Claude Code marketplace plugin.
- **content:** Cognitum Developer Portal
- **content:** SDK v0.3 source contracts, 60 locally traceable cloud API operations, MCP, and Seed contracts. Staging and live validation pending.
- Developer Platform
- Build with Cognitum
- Review 60 cloud operations that trace through the local contract stack, plus Node, Python, Rust, MCP, and Seed source contracts. Runtime compatibility and deployment are not implied.
- **to:** /sdks
- SDKs
- **to:** /api
- API Docs
- **to:** /mcp
- MCP Tools
- **localEvidence:** Package coordinates, gateway routes, and visible API operations were reconciled against the current local source trees.
- **pendingEvidence:** The v0.3 root cloud clients still use legacy raw-function paths, and eight gateway/OpenAPI operations have no matching local upstream. Staging/live validation must remain visibly pending.
- Install an SDK
- These install coordinates come from the v0.3 package metadata and generated registry snapshot. They do not prove that each root cloud client is compatible with the canonical
- /v1
- gateway; use the status notes on each SDK page.
- View docs
- external
- group block border rounded-xl bg-gradient-to-br ${t.color} p-6 hover:scale-[1.02] transition-transform
- Visit
- **Visit:** Explore
- Quick Start
- Connect via MCP (Claude Code)
**children:**

```
# Add Cognitum MCP server
claude mcp add cognitum --transport sse https://api.cognitum.one/v1/mcp/sse

# Then use tools in conversation:
# "Browse the Cognitum product catalog"
# "Check my order status"
```

- **text:** claude mcp add cognitum --transport sse https://api.cognitum.one/v1/mcp/sse
- REST API (curl)
**children:**

```
# Check API health
curl https://api.cognitum.one/v1/health

# Browse product catalog
curl https://api.cognitum.one/v1/catalog

# Verify an API key
curl https://api.cognitum.one/v1/verify -H "X-API-Key: cog_yourkeyhere"

# List the executable MCP tools
curl -X POST https://api.cognitum.one/v1/mcp/sse \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'

# Execute a public MCP tool (no API key required)
curl -X POST https://api.cognitum.one/v1/mcp/sse \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"catalog_browse","arguments":{}}}'
```

- **text:** curl https://api.cognitum.one/v1/health
- Discovery & Reference
- Locally mounted discovery paths on
- api.cognitum.one
- . The OpenAPI document is a gateway declaration, not proof that every declared upstream exists.
- Quick connect to a Cognitum Seed
- If you have a paired Seed nearby, install the cog-dev workflow plugin in two terminal commands. It can auto-discover the Seed via mDNS or USB; the Python SDK reads a USB-connected Seed directly with
- cognitum.seed.SeedClient
- . LAN access to a paired Seed requires its configured endpoint and credentials.
- Install cog-dev (Claude Code)
- Marketplace plugin
**children:**

```
claude plugin marketplace add https://cognitum.one/marketplace.json
claude plugin install cog-dev@cognitum
```

**text:**

```
claude plugin marketplace add https://cognitum.one/marketplace.json
claude plugin install cog-dev@cognitum
```

- **to:** /sdks/claude-code
- Plugin docs
- Python one-liner
- cognitum-sdk
**children:**

```
python -c "from cognitum.seed import SeedClient
with SeedClient(endpoints='http://169.254.42.1') as seed:
    print(seed.status())"
```

**text:**

```
python -c "from cognitum.seed import SeedClient
with SeedClient(endpoints='http://169.254.42.1') as seed:
    print(seed.status())"
```

- **to:** /sdks/python
- Python docs
- Have a paired seed already? Open
- **href:** http://169.254.42.1/framework
- http://169.254.42.1/framework
- in your browser to see the on-device framework page (USB-gadget IP — works with no auth).
- SDKs
- Talk to Cognitum Cloud (
- api.cognitum.one
- ) or directly to a local
- Cognitum Seed
- appliance over LAN/USB-C/mDNS. The v0.3 repositories contain corresponding Seed, cloud, MCP, security, and agentic namespaces. Their maturity and gateway compatibility differ and are called out explicitly below.
- Python
- Registry snapshot ·
- pip install cognitum-sdk
- **text:** pip install cognitum-sdk
**children:**

```
from cognitum.seed import SeedClient

with SeedClient(endpoints="http://169.254.42.1") as seed:
    status = seed.status()
    print(status.device_id, status.epoch, status.total_vectors)
```

- Python ≥ 3.10. This USB example is read-only and requires a connected Seed. Optional mDNS discovery:
- pip install cognitum-sdk[mdns]
- . Registry link:
- **href:** https://pypi.org/project/cognitum-sdk/
- PyPI
- . Live install and hardware checks remain pending.
- **to:** /sdks/python
- Python SDK docs
- JavaScript / Node
- Registry snapshot ·
- npm install @cognitum-one/sdk
- **text:** npm install @cognitum-one/sdk
**children:**

```
import { SeedClient } from "@cognitum-one/sdk/seed";

const client = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true }, // dev-only
});
const status = await client.status();
```

- Typed Node 18+ / TS client. mDNS / USB / LAN discovery, mesh routing with failover.
- **to:** /sdks/javascript
- JavaScript SDK docs
- Rust
- Registry snapshot ·
- cargo add cognitum-one
- **text:** cargo add cognitum-one
**children:**

```
# Root cloud-client /v1 route alignment is pending.
# For locally tested source contracts, start with:
cargo add cognitum-one --features seed
```

- Async (tokio) Rust client. Optional
- seed
- feature for direct talk-to-seed via
- cognitum_one::seed::SeedClient
- **to:** /sdks/rust
- Rust SDK docs
- Claude Code plugin
- Local manifest snapshot
**children:**

```
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-mcp
```

- **text:** /plugin marketplace add https://cognitum.one/marketplace.json
- Two plugins:
- cognitum-mcp
- (cloud,
- tools) and
- cognitum-seed
- (114 tools + slash commands for a paired seed).
- **to:** /sdks/claude-code
- Claude Code plugin docs
- Seed Local API
- The v0.3 SDK source represents a bounded set of Seed paths under
- https://<seed>:8443/api/v1/
- and a USB-gadget development origin at
- http://169.254.42.1/
- . Pairing, TLS, hardware, firmware, and device-guide behavior still require release-candidate validation.
- Paths represented in v0.3 source
- System
- /status
- /identity
- Pairing
- /pair
- /pair/status
- Vector store
- /store/query
- /store/ingest
- /store/status
- Witness / custody
- /witness/chain
- /custody/epoch
- OTA configuration
- /ota/check-now
- /ota/config
- Mesh / cluster
- /peers
- /cluster/health
- /swarm/status
- Pair + first call
**children:**

```
# 1. Hold device button 3s (LED → blue) to open pairing window
curl -kX POST https://cognitum.local:8443/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"clientName":"my-app"}'
# → returns { "token": "...", "clientId": "..." }

export TOKEN='paste-token-here'

# 2. Identity
curl -kH "Authorization: Bearer $TOKEN" \
  https://cognitum.local:8443/api/v1/identity

# 3. Vector similarity query
# v0.23.0 uses 8 dimensions; check /store/status before querying.
# This endpoint does not embed text — supply a numeric vector.
curl -kH "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5}' \
  https://cognitum.local:8443/api/v1/store/query
```

- MCP Tools
- Two local MCP contract surfaces for clients that speak
- **href:** https://modelcontextprotocol.io
- Model Context Protocol
- . Transport, authentication, marketplace installation, and hardware behavior remain staging/live validation items.
- cognitum-mcp
- (cloud)
- tools
- Cloud platform — Cognitum Seed catalog, leads/orders, support, fleet, security, docs.
- Endpoint:
- https://api.cognitum.one/v1/mcp/sse
- Transport:
- SSE (Server-Sent Events)
**children:**

```
# Claude Code
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-mcp

# Or manual:
claude mcp add cognitum --transport sse https://api.cognitum.one/v1/mcp/sse
```

- Tool list (
- cognitum-seed
- (local)
- full-scope tools
- Direct to your Seed — vector store, sensors, thermal, OTA, witness chain, mesh, cognitive container.
- Endpoint:
- http://169.254.42.1/mcp
- (USB) or
- https://<seed>:8443/mcp
- (LAN)
- Transport:
- JSON-RPC 2.0 batch over HTTP
**children:**

```
# Claude Code
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-seed

# Slash commands installed:
/seed-pair      /seed-status    /seed-wifi
/seed-ota       /seed-thermal   /seed-store
/seed-snapshot  /seed-cluster
```

- Tool groups (
- domains)
- Scope-negotiated for firmware
- ${t} (${a})
- . Set per session.
- Join the Community
- Connect with other developers building on Cognitum. Get help, share integrations, and shape the platform.
- **href:** https://github.com/cognitum-one
- GitHub
- **href:** https://discord.gg/cognitum
- Discord
- **to:** /#talk-to-expert
- Contact Us

_From bundle chunk `ApiKeyDisplay-KM2GlLjI.js`:_

- https://api.cognitum.one/v1/verify
- **a:** ${a.slice(0,12)}…${a.slice(-4)}
- **status:** idle
- Generate a new API key for this order? This replaces any previous key — update anywhere the old key is used.
- **status:** idle
- **message:** Couldn't generate a key. Try again.
- **status:** checking
- **method:** GET
- **Authorization:** Bearer ${c}
- **status:** valid
- **status:** invalid
- This key was rejected by the API.
- **status:** error
- **message:** Couldn't reach the API to verify. Check your connection.
- ${o}…
- Hide key
- **Hide key:** Reveal key
- Hide key
- **Hide key:** Reveal key
- **title:** Copy full API key
- Copied
- Copy
- Test key
- valid
- Key is valid
- invalid
- error
- idle
- This key looks incomplete.
- Generate key to copy
- Your full key isn't shown for this older order. Generate a fresh one here to copy — it replaces any previous key for this order.
- Only the prefix is shown here. Your full key was emailed at purchase — copy it from that message.


## Appendix J — /sdks (SDK index) (verbatim strings)

Source: https://cognitum.one/sdks

> Verbatim strings extracted from the page's JavaScript chunk (`SdksIndexPage-DwJWqEYu.js, sdkNav-DhOtHjMn.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `SdksIndexPage-DwJWqEYu.js`:_

- **title:** Python
- **href:** /sdks/python
- **badge:** Registry snapshot · v0.3.0
**install:**

```bash
pip install cognitum-sdk
```

- **description:** Sync + async source contracts with direct Seed discovery and agentic namespaces. Root cloud-route alignment is pending.
- **title:** JavaScript / Node
- **href:** /sdks/javascript
- **badge:** Registry snapshot · v0.4.0
**install:**

```bash
npm install @cognitum-one/sdk
```

- **description:** Typed Node.js / TypeScript source contract for direct Seed and agentic workflows. Root cloud-route alignment is pending.
- **title:** Rust
- **href:** /sdks/rust
- **badge:** Registry snapshot · v0.3.0
**install:**

```bash
cargo add cognitum-one
```

- **description:** Async Rust source contract with optional direct-Seed and feature-gated agentic clients. Root cloud-route alignment is pending.
- **name:** Cognitum SDKs
- **description:** Cognitum v0.3 Node, Python, and Rust source/package snapshots with explicit compatibility and release-validation status.
- **url:** https://cognitum.one/sdks
- SDKs | Cognitum
- **content:** Cognitum v0.3 Node, Python, and Rust source/package snapshots with explicit compatibility and release-validation status.
- **content:** cognitum-sdk, PyPI, cog-dev, Claude Code, npm, Rust, Cognitum SDK
- **href:** https://cognitum.one/sdks
- **content:** website
- **content:** https://cognitum.one/sdks
- **content:** Cognitum SDKs — Python, JavaScript, Rust
- **content:** Node, Python, and Rust v0.3 source contracts with explicit registry-snapshot and staging-validation status.
- **content:** Cognitum SDKs — Python, JS, Rust
- **content:** Node, Python, and Rust v0.3 source contracts with explicit registry-snapshot and staging-validation status.
- **to:** /developers
- Developer Portal
- SDK source contracts
- Cognitum SDKs
- Three source implementations for direct Seed and agentic workflows. Root cloud-client compatibility with
- api.cognitum.one/v1
- remains a pre-release gate.
- **localEvidence:** Package names, local source versions, namespaces, and generated registry-version snapshots were reconciled.
- **pendingEvidence:** The root cloud clients retain legacy raw-function paths. Registry installation, hardware, and same-candidate staging journeys are pending.
- **title:** SDK release status
- View docs
- Picking an SDK
- Backend / scripts / data
- Use
- **to:** /sdks/python
- Python
- . The v0.3 source contains sync/async clients; review its compatibility notice before using the root cloud client.
- Claude Code workflows
- Use
- **to:** /sdks/claude-code
- cog-dev marketplace plugin
- . Slash commands, Seed auto-discovery, and cog development workflows.
- Embedded / firmware / FFI
- Use
- **to:** /sdks/rust
- Rust
- . The local package source includes the Seed surface and feature-gated agentic clients; registry and staging validation are pending.

_From bundle chunk `sdkNav-DhOtHjMn.js`:_

- H2
- **rootMargin:** -80px 0px -65% 0px
- SDK navigation
- SDKs
- flex items-center justify-between gap-2 px-2 py-1.5 rounded text-xs transition-colors ${r.active?"bg-primary/10 text-primary border border-primary/20":"text-muted-foreground hover:text-foreground hover:bg-muted/40"}
- **href:** #${r.id}
- On this page
- **href:** #${r.id}
- **label:** Python
- **href:** /sdks/python
- **badge:** Live
- python
- **label:** JavaScript
- **href:** /sdks/javascript
- **badge:** Live
- javascript
- **label:** Claude Code plugin
- **href:** /sdks/claude-code
- **badge:** Live
- claude-code
- **label:** Rust
- **href:** /sdks/rust
- **badge:** Live
- rust
- **label:** All SDKs
- **href:** /sdks


## Appendix K — /sdks/python (verbatim strings, every code sample)

Source: https://cognitum.one/sdks/python

> Verbatim strings extracted from the page's JavaScript chunk (`SdkPythonPage-CG3KssTX.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Status
- **label:** Install
- **label:** Configuration
- **label:** Quickstart
- **label:** Agentic platform · v0.3
- **label:** Cloud · Catalog
- **label:** Cloud · Orders
- **label:** Cloud · Leads / Contact
- **label:** Cloud · Devices / OTA
- **label:** Cloud · MCP
- **label:** Cloud · Brain
- **label:** Seed · Connect
- **label:** Seed · Per-call options
- **label:** Seed · TLS
- **label:** Seed · Pair
- **label:** Seed · Status / Identity
- **label:** Seed · Store
- **label:** Seed · Witness / Custody
- **label:** Seed · OTA
- **label:** Seed · Mesh
- **label:** Discovery
- **label:** Tokens
- **label:** Errors
- **label:** Related
- **headline:** Cognitum Python SDK
- **description:** Cognitum Python SDK source contract. The cognitum-sdk distribution imports as cognitum and contains sync/async cloud and direct Seed clients.
- **url:** https://cognitum.one/sdks/python
- Python SDK · cognitum | Cognitum
- **content:** cognitum-sdk v0.3 source/package contract. Sync and async direct-Seed and agentic clients with cloud-route compatibility called out separately.
- **href:** https://cognitum.one/sdks/python
- **content:** website
- **content:** https://cognitum.one/sdks/python
- **content:** cognitum-sdk · Python SDK for Cognitum
- **content:** Python v0.3 source contract with direct-Seed and agentic clients plus explicit registry and staging status.
- **content:** cognitum-sdk · Python
- **content:** pip install cognitum-sdk — sync + async Python client for the Cognitum platform.
- **title:** Python SDK
- python
- cognitum
- Registry snapshot ·
- Python SDK
- The reviewed source implements a Python client for direct
- Seed
- access (mDNS / Tailscale / explicit endpoints, mesh routing with failover and TLS fingerprint pinning) and a
- Cognitum Cloud
- client whose route compatibility is called out below. Sync (
- Cognitum
- ) and async (
- AsyncCognitum
- ) clients ship in the same wheel. Built on
- httpx
- ; requires Python ≥3.10.
- **localEvidence:** The local distribution metadata identifies cognitum-sdk v0.3.0 (import name cognitum), and its source/tests define the direct Seed and agentic namespaces shown here.
- **pendingEvidence:** The root cloud client still calls legacy raw-function paths such as /health and /listTemplates instead of the canonical /v1 routes. Do not treat its cloud examples as release-ready until route alignment and staging E2E pass.
- **title:** Python SDK compatibility
- Status
- Source/package snapshot:
- cognitum-sdk
- ; import it as
- cognitum
- . The generated registry snapshot records the same version, but this pre-deploy review did not perform a live registry install. The unqualified PyPI project
- cognitum
- is unrelated.
- Install
- **label:** pip
```bash
pip install cognitum-sdk

# Optional extras:
pip install "cognitum-sdk[mdns]"   # pulls in zeroconf for MdnsDiscovery
pip install "cognitum-sdk[dev]"    # pytest + pytest-asyncio + respx for tests
```

- **label:** uv
```bash
uv add cognitum-sdk

# With extras:
uv add "cognitum-sdk[mdns]"
```

- **label:** poetry
```bash
poetry add cognitum-sdk

# With extras:
poetry add cognitum-sdk -E mdns
```

- The
- mdns
- extra is opt-in because
- zeroconf
- doesn't always behave on corporate / Docker networks; without it,
- cognitum.seed.discovery.MdnsDiscovery
- raises a helpful
- ImportError
- Configuration (Cloud)
- Full constructor signature for
- Cognitum
- AsyncCognitum
- — every argument except
- api_key
- is keyword-only with a default.
- **label:** Sync
```python
from cognitum import Cognitum

# Use as a context manager — closes the underlying httpx client on exit.
with Cognitum(
    api_key="sk-...",                       # only required arg
    base_url="https://api.cognitum.one",    # default
    timeout=30.0,                           # default 30s per attempt
    max_retries=3,                          # default 3 attempts
) as cog:
    health = cog.health()
    print(f"api healthy: {health.status}, version: {health.version}")
```

- **label:** Async
```python
import asyncio
from cognitum import AsyncCognitum

async def main():
    async with AsyncCognitum(api_key="sk-...") as cog:
        health = await cog.health()
        print(f"api healthy: {health.status}, version: {health.version}")

asyncio.run(main())
```

- **label:** Frozen config
```python
from cognitum import CognitumConfig

# Convenience dataclass for callers that want a single config object
# they can pass around / freeze / serialize. Use its fields when you
# construct the client:
cfg = CognitumConfig(
    api_key="sk-...",
    base_url="https://api.cognitum.one",
    timeout=30.0,
    max_retries=3,
)

cog = Cognitum(
    api_key=cfg.api_key,
    base_url=cfg.base_url,
    timeout=cfg.timeout,
    max_retries=cfg.max_retries,
)
```

- Quickstart
- **label:** Cloud (sync)
```python
from cognitum import Cognitum

with Cognitum(api_key="sk-...") as cog:
    catalog = cog.catalog.browse()
    print(f"{len(catalog.products)} products")
    for p in catalog.products:
        print(f"  {p.id}: {p.name}")
```

- **label:** Cloud (async)
```python
import asyncio
from cognitum import AsyncCognitum

async def main():
    async with AsyncCognitum(api_key="sk-...") as cog:
        catalog = await cog.catalog.browse()
        print(f"{len(catalog.products)} products")

asyncio.run(main())
```

- **label:** Seed (direct)
```python
from cognitum.seed import SeedClient, SeedTLS

with SeedClient(
    endpoints="https://cognitum.local:8443",
    tls=SeedTLS(insecure=True),  # dev-only — see TLS section
) as seed:
    s = seed.status()
    print(f"seed {s.device_id} epoch {s.epoch} vectors {s.total_vectors}")
```

- **label:** curl
```bash
curl https://api.cognitum.one/v1/catalog
curl -H "X-API-Key: $COGNITUM_API_KEY" \
     -H "Content-Type: application/json" \
     -X POST https://api.cognitum.one/v1/payment \
     -d '{"email":"you@example.com","quantity":1}'
```

- Cloud · Catalog
- **label:** Sync
```python
# Browse all
catalog = cog.catalog.browse()
for p in catalog.products:
    print(f"{p.name}: ${(p.price_cents or 0)/100:.2f}")

# Filter by category
hardware = cog.catalog.browse(category="hardware")
```

- **label:** Async
```python
catalog = await cog.catalog.browse()
hardware = await cog.catalog.browse(category="hardware")
```

- Cloud · Orders
- **label:** Sync
```python
# Create
created = cog.orders.create(email="you@example.com", quantity=1)
print(f"order {created.order_id}, client_secret {created.client_secret}")

# Status by order id (returns a typed Order dataclass)
order = cog.orders.status(created.order_id)
print(f"state: {order.status}, qty {order.quantity}, amount {order.amount_cents}")
```

- **label:** Async
```python
created = await cog.orders.create(email="you@example.com", quantity=1)
order = await cog.orders.status(created.order_id)
```

- Returns frozen dataclasses —
- Order
- and
- OrderCreateResponse
- . Inspect their full shape in
- cognitum.types
- Cloud · Leads / Contact
- **label:** Leads (sync)
```python
# Subscribe an email to the notify / waitlist list.
# Optional product= scopes the subscription.
cog.leads.subscribe(
    email="dev@example.com",
    product="seed-v1",
)
```

- **label:** Leads (async)
```python
await cog.leads.subscribe(
    email="dev@example.com",
    product="seed-v1",
)
```

- **label:** Contact (sync)
```python
cog.contact.send(
    name="Dev",
    email="dev@co.com",
    message="Hello, I have a question about ordering.",
    inquiry_type="sales",   # optional
)
```

- **label:** Contact (async)
```python
await cog.contact.send(
    name="Dev",
    email="dev@co.com",
    message="Hello, I have a question about ordering.",
)
```

- Cloud · Devices / OTA
- **label:** Register (sync)
```python
device = cog.devices.register(
    public_key="ed25519:f00ba4...",
    firmware_version="0.20.1",       # optional
    metadata={"location": "lab-1"},  # optional
)
print(f"device id: {device.device_id}, status: {device.status}")
```

- **label:** Check update (sync)
```python
update = cog.devices.check_update(
    device_id="seed-001",
    current_version="0.20.0",   # optional — server compares against latest
)
if update.get("targetVersion"):
    print(f"update: {update['currentVersion']} -> {update['targetVersion']}")
    print(f"download: {update['url']}")
```

- **label:** Heartbeat (sync)
```python
# Periodic liveness ping; updates last-seen + may receive
# inline OTA hints / config nudges as a response.
cog.devices.heartbeat(device_id="seed-001")
```

- **label:** Async
```python
device = await cog.devices.register(public_key="ed25519:f00ba4...")
update = await cog.devices.check_update(device_id="seed-001")
await cog.devices.heartbeat(device_id="seed-001")
```

- Cloud · MCP
- Two complementary surfaces ship: the original
- client.mcp
- resource (HTTP-only, bound to the cloud) and the new transport-agnostic
- cognitum.mcp.McpClient
- (async only) which speaks JSON-RPC over any transport — ships with
- HttpTransport
- and
- StdioTransport
- for local subprocess MCP servers.
- **label:** List + call (sync)
```python
tools = cog.mcp.list_tools()
print(f"{len(tools)} tools available")
for t in tools:
    print(f"  {t.name}: {t.description}")

# Call a tool by name with optional arguments
result = cog.mcp.call_tool("health_check", arguments={})
if result.is_error:
    print(f"error: {result.error_message}")
else:
    print(result.content)
```

- **label:** Search docs (sync)
```python
# Convenience wrapper around the docs_search MCP tool
res = cog.mcp.search_docs("authentication patterns", limit=5)
for hit in res.content or []:
    print(hit)
```

- **label:** SSE stream (async)
```python
# Async-only — subscribes to MCP notifications via SSE.
async with AsyncCognitum(api_key="sk-...") as cog:
    async for event in cog.mcp.connect_sse(tool_name="long_running_tool"):
        print(event["event"], event["data"])
```

- **label:** Stdio MCP (async)
```python
# Transport-agnostic client — talk to a local subprocess MCP server.
from cognitum.mcp import McpClient
from cognitum.mcp.transports import StdioTransport

async with McpClient(
    transport=StdioTransport(command="npx", args=["-y", "@some/mcp-server"]),
) as client:
    tools = await client.list_tools()
    result = await client.call_tool("some_tool", {"arg": "value"})
    print(result.content)
```

- **label:** HTTP MCP (async)
```python
from cognitum.mcp import McpClient

# Shorthand: pass url= and HttpTransport is wired up for you.
async with McpClient(url="https://api.cognitum.one/v1/mcp/sse") as client:
    tools = await client.list_tools()
    result = await client.call_tool("catalog_browse", {"category": "hardware"})
```

- Cloud · Brain
- Shared knowledge base — share memories, search semantically, vote on usefulness.
- **label:** Share (sync)
```python
memory = cog.brain.share(
    content="fall back to seed-stream when esp32-uart goes silent for >2s",
    tags=["sensor", "fallback"],
    metadata={"author": "alice"},
)
print(f"memory id: {memory.id}")
```

- **label:** Search (sync)
```python
result = cog.brain.search("fallback patterns", limit=10)
for m in result.memories:
    print(f"{m.score:.3f}: {m.content}")
```

- **label:** Vote (sync)
```python
cog.brain.vote(memory_id="memory-id-abc", direction="up")
cog.brain.vote(memory_id="memory-id-xyz", direction="down")
```

- **label:** Async
```python
memory = await cog.brain.share(content="...", tags=["x"])
result = await cog.brain.search("fallback patterns", limit=10)
await cog.brain.vote(memory_id=memory.id, direction="up")
```

- Seed · Connect
- The
- cognitum.seed
- sub-package provides a low-latency client against a seed's HTTP API. Six resource accessors:
- pair
- store
- witness
- custody
- ota
- mesh
- . Plus top-level
- status()
- and
- identity()
- **label:** Single endpoint (sync)
```python
from cognitum.seed import SeedClient, SeedAuth, SeedTLS

with SeedClient(
    endpoints="https://cognitum.local:8443",
    auth=SeedAuth(pairing_token="bearer-..."),  # required for paired ops
    tls=SeedTLS(insecure=True),                  # dev-only
    timeouts=(5.0, 30.0, 60.0),                  # connect / read / total
    max_retries=3,
    max_elapsed_ms=60_000,
) as seed:
    s = seed.status()
    print(f"seed {s.device_id} v{s.uptime_secs}s epoch {s.epoch}")
```

- **label:** Single endpoint (async)
```python
from cognitum.seed import AsyncSeedClient, SeedAuth, SeedTLS

async with AsyncSeedClient(
    endpoints="https://cognitum.local:8443",
    auth=SeedAuth(pairing_token="bearer-..."),
    tls=SeedTLS(insecure=True),
) as seed:
    s = await seed.status()
    print(f"seed {s.device_id} epoch {s.epoch}")
```

- **label:** Multiple peers (mesh)
```python
# Pass a list of endpoints — the client builds a PeerSet and
# routes reads to the closest-by-latency peer with session
# stickiness, failing over to the next on 5xx / network errors.
seed = SeedClient(
    endpoints=[
        "https://10.0.0.10:8443",
        "https://10.0.0.11:8443",
        "https://10.0.0.12:8443",
    ],
    tls=SeedTLS(insecure=True),
)
```

- **label:** Inspect / lifecycle
```python
# What peers does the client know about?
peers = seed.peers()
for p in peers:
    print(f"{p.endpoint.url} state={p.state}")

# Pinned session — subsequent calls go to the same peer,
# giving read-your-writes semantics within the scope.
session = seed.session()

# Re-discover (re-runs the configured DiscoveryProvider, or
# resets bookkeeping for an explicit list):
seed.rediscover()

# Clean shutdown
seed.close()
```

- Seed · Per-call options
- Every resource method accepts a keyword
- options=CallOptions(...)
- bag that overrides client-wide defaults for one call. All fields optional.
- **label:** Type
```python
from cognitum.seed import CallOptions, DISABLE_RETRY
from typing import Literal

# Prefer = Literal["closest", "local-first", "random", "any"]
# Consistency = Literal["session", "eventual", "strong"]

class CallOptions:
    peer: str | None              # pin to canonical URL
    prefer: Prefer | None         # peer ordering hint (default "closest")
    consistency: Consistency | None  # "strong" raises UnsupportedError
    timeout: float | tuple[float, float, float] | None  # scalar or (c,r,t)
    retries: int | None           # 0 = DISABLE_RETRY, None keeps default
```

- **label:** Examples
```python
from cognitum.seed import CallOptions, DISABLE_RETRY

# Pin one call to a specific peer:
seed.store.query(
    vector=emb, k=5,
    options=CallOptions(peer="https://10.0.0.11:8443"),
)

# Prefer LAN/USB peers for this call:
seed.store.query(
    vector=emb, k=5,
    options=CallOptions(prefer="local-first"),
)

# Bypass session-stickiness for one call:
seed.store.query(
    vector=emb, k=5,
    options=CallOptions(consistency="eventual"),
)

# Custom timeout + zero retries (non-idempotent):
seed.pair.create(
    client_name="my-laptop",
    options=CallOptions(timeout=60.0, retries=DISABLE_RETRY),
)

# Per-phase timeouts (connect, read, total):
seed.store.ingest(
    vectors=batch,
    options=CallOptions(timeout=(2.0, 30.0, 90.0)),
)
```

- **label:** Strong consistency
```python
from cognitum.seed import CallOptions, UnsupportedError

# The seed has no quorum protocol — strong consistency is
# explicitly rejected at validate() time, never silently
# downgraded.
try:
    seed.store.query(
        vector=emb, k=5,
        options=CallOptions(consistency="strong"),
    )
except UnsupportedError as e:
    print(e.feature)  # "consistency=strong"
```

- Seed · TLS
- TLS configuration lives in
- SeedTLS
- . Pick exactly one of: an explicit CA, a certificate-fingerprint pin, or
- insecure=True
- (dev only). Per-peer fingerprints sourced from
- MdnsDiscovery
- 's
- fp=sha256:<hex>
- TXT record are honoured automatically — a mismatch raises
- TlsPinError
- with no insecure fallback.
- **label:** Type
```python
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class SeedTLS:
    ca_pem: bytes | str | None = None         # PEM bytes/string for trusted CA
    ca_path: Path | None = None               # path to a CA bundle file
    verify: bool = True                       # default — verify chain
    insecure: bool = False                    # dev only: skip verification
    pinned_sha256: bytes | None = None        # SHA-256 of expected leaf cert (DER)
    client_cert: tuple[str, str] | None = None  # (cert_file, key_file) for mTLS
```

- **label:** Explicit CA
```python
from pathlib import Path
from cognitum.seed import SeedClient, SeedTLS

seed = SeedClient(
    endpoints="https://cognitum.local:8443",
    tls=SeedTLS(ca_path=Path("./cognitum-ca.pem")),
)

# Or load PEM bytes directly:
ca_bytes = Path("./cognitum-ca.pem").read_bytes()
seed = SeedClient(
    endpoints="https://cognitum.local:8443",
    tls=SeedTLS(ca_pem=ca_bytes),
)
```

- **label:** Fingerprint pin
```python
# Pin the cert SHA-256 fingerprint up-front. A peer returning a
# cert that doesn't match raises TlsPinError — no fallback,
# no retry. This is the production recommendation for
# self-signed seeds.
seed = SeedClient(
    endpoints="https://10.0.0.10:8443",
    tls=SeedTLS(
        pinned_sha256=bytes.fromhex(
            "abcd1234ef015678abcd1234ef015678"
            "abcd1234ef015678abcd1234ef015678"
        ),
    ),
)
```

- **label:** Insecure (dev only)
```python
seed = SeedClient(
    endpoints="https://cognitum.local:8443",
    tls=SeedTLS(insecure=True),
)
# NEVER use insecure=True in production. Use ca_pem / ca_path
# or pinned_sha256 instead. The discovery layer also surfaces
# fingerprints automatically when the seed advertises them
# via mDNS — combine MdnsDiscovery with verify=True.
```

- **label:** Mutual TLS
```python
# Lockdown mode requires mTLS — supply a client cert + key.
seed = SeedClient(
    endpoints="https://cognitum.local:8443",
    tls=SeedTLS(
        ca_path=Path("./ca.pem"),
        client_cert=("./client.pem", "./client-key.pem"),
    ),
)
```

- Seed · Pair
- Pairing is the entry point for any LAN/WiFi seed. Without a pairing token, paired-only resources (witness, custody, store mutations, OTA) refuse the request. The seed-issued bearer is wrapped in
- SecretString
- so it never leaks via
- repr()
- or logging.
- **label:** Status (sync)
```python
ps = seed.pair.status()
print(f"paired: {ps.paired}, clients: {ps.client_count}")
print(f"window open: {ps.pairing_window_open} ({ps.window_remaining_secs}s left)")
```

- **label:** Create (claim a token)
```python
# Operator first opens a pairing window on the seed (e.g. via
# the /store UI or POST /api/v1/pair/window). Inside that window:
resp = seed.pair.create(client_name="my-laptop")
print(f"paired: {resp.paired}")

# resp.token is a SecretString — call .as_str() ONLY when handing
# it to the next request; never print it.
bearer = resp.token.as_str()

# Re-construct the client with the bearer for paired ops:
from cognitum.seed import SeedAuth
paired = SeedClient(
    endpoints="https://cognitum.local:8443",
    auth=SeedAuth(pairing_token=bearer),
    tls=SeedTLS(insecure=True),
)
```

- **label:** Delete (revoke)
```python
seed.pair.delete("my-laptop")
```

- **label:** Helper: pair_all
```python
from cognitum.seed import pair_all

# Convenience: pair against every endpoint in one go (e.g.
# all peers in a mesh). Returns {peer_url: SecretString | None}
# — None for any peer that failed to pair.
results = pair_all(seed, client_name="my-laptop")
for url, tok in results.items():
    if tok is None:
        print(f"  {url}: pairing failed")
    else:
        print(f"  {url}: paired ({len(tok)} byte token)")

# Each successful token is also recorded in the SeedClient's
# token_book, so subsequent requests target the right peer
# with the right bearer automatically.
```

- **label:** Async
```python
ps = await seed.pair.status()
resp = await seed.pair.create(client_name="my-laptop")
await seed.pair.delete("my-laptop")
```

- Seed · Status / Identity
- **label:** Status
```python
s = seed.status()
print(f"device_id: {s.device_id}")
print(f"uptime_secs: {s.uptime_secs}")
print(f"epoch: {s.epoch}")
print(f"total_vectors: {s.total_vectors}")
print(f"deleted_vectors: {s.deleted_vectors}")
print(f"file_size_bytes: {s.file_size_bytes}")
print(f"dimension: {s.dimension}")
print(f"paired: {s.paired}")
# Server-side additions land in s.extra without needing an SDK bump.
print(f"extra: {dict(s.extra)}")
```

- **label:** Identity
```python
id_ = seed.identity()
print(f"device_id: {id_.device_id}")
print(f"public_key: {id_.public_key}")  # ed25519
```

- **label:** Async
```python
s = await seed.status()
id_ = await seed.identity()
```

- Seed · Store (RVF vector store)
- **label:** Status
```python
ss = seed.store.status()
print(f"{ss.total_vectors} vectors, dim {ss.dimension}, epoch {ss.epoch}")
print(f"deleted: {ss.deleted_vectors}, file size: {ss.file_size_bytes} bytes")
```

- **label:** Query (kNN)
```python
# vector is any sequence of floats (list, np.array, tuple).
# metric: "cosine" (default), "euclidean", or "dot".
result = seed.store.query(
    vector=embedding,
    k=5,
    metric="cosine",
    filter={"source": "report-q1.pdf"},  # optional metadata filter
)
print(f"matched in {result.query_ms}ms")
for m in result.results:
    print(f"  id={m.id} distance={m.distance:.4f} {dict(m.metadata)}")
```

- **label:** Ingest
```python
from cognitum.seed import VectorUpsert

# Strict typed shape:
result = seed.store.ingest(
    vectors=[
        VectorUpsert(
            id="doc:1",
            values=(0.12, 0.34, 0.56, 0.78),
            metadata={"source": "report-q1.pdf"},
        ),
        VectorUpsert(
            id="doc:2",
            values=(0.21, 0.43, 0.65, 0.87),
            metadata={"source": "report-q2.pdf"},
        ),
    ],
)

# Or dict shape — same wire format. The SDK validates and
# converts to VectorUpsert internally.
seed.store.ingest(vectors=[
    {"id": "doc:3", "values": [0.1, 0.2, 0.3, 0.4], "metadata": {}},
])
```

- **label:** Async
```python
ss = await seed.store.status()
result = await seed.store.query(vector=emb, k=5)
await seed.store.ingest(vectors=[VectorUpsert(id="x", values=(0.1,))])
```

- Seed · Witness / Custody
- Cryptographic proof endpoints. The witness chain is the seed's append-only log of state transitions; the custody epoch is the current accountability period.
- **label:** Witness chain
```python
chain = seed.witness.chain()
# WitnessChain carries everything in .extra so seed-side
# changes round-trip without an SDK bump.
print(dict(chain.extra))
```

- **label:** Custody epoch
```python
e = seed.custody.epoch()
print(f"current epoch: {e.epoch}")
print(f"extra fields: {dict(e.extra)}")
```

- **label:** Async
```python
chain = await seed.witness.chain()
e = await seed.custody.epoch()
```

- Seed · OTA
- **label:** Read config
```python
cfg = seed.ota.config()
print(f"auto-update: {cfg.enabled}")
print(f"channel: {cfg.channel}")
print(f"check interval: {cfg.check_interval_secs}s")
```

- **label:** Check now
```python
r = seed.ota.check_now()
print(f"triggered: {r.triggered}")
print(f"channel: {r.channel}")
print(f"message: {r.message}")
```

- **label:** Async
```python
cfg = await seed.ota.config()
r = await seed.ota.check_now()
```

- Seed · Mesh
- Four read-only observability endpoints answering "what does this seed see in its overlay?". Distinct from
- seed.peers()
- which is the SDK-local peer table.
- **label:** Status
```python
ms = seed.mesh.status()
print(f"device: {ms.device_id}")
print(f"ap_active: {ms.ap_active}, auto_mesh: {ms.auto_mesh}")
print(f"connected_to_seed: {ms.connected_to_seed}")
print(f"peers: {ms.peer_count}")
for p in ms.peers:
    print(f"  {p.device_id} @ {p.endpoint} ({p.status})")
```

- **label:** Peers
```python
mp = seed.mesh.peers()
print(f"discovery active: {mp.discovery_active}, count: {mp.count}")
for p in mp.peers:
    print(f"  {p.device_id} @ {p.endpoint} (last_seen={p.last_seen})")
```

- **label:** Swarm + cluster
```python
swarm = seed.mesh.swarm_status()
print(f"swarm peers: {swarm.peer_count}, vectors: {swarm.total_vectors}")
print(f"epoch: {swarm.epoch}, uptime: {swarm.uptime_secs}s")

ch = seed.mesh.cluster_health()
print(f"cluster enabled: {ch.cluster_enabled}, peers: {ch.peer_count}")
print(f"auto-sync: every {ch.auto_sync_interval_secs}s")
print(f"last sync attempt: {ch.last_sync_attempt}")
```

- **label:** Async
```python
ms = await seed.mesh.status()
mp = await seed.mesh.peers()
swarm = await seed.mesh.swarm_status()
ch = await seed.mesh.cluster_health()
```

- Discovery providers
- Three providers ship today. Pass any of them as the
- endpoints=
- argument and the client resolves it once at construction; subsequent
- rediscover()
- calls re-query the provider. Implements the
- DiscoveryProvider
- Protocol — third parties can plug in their own.
- **label:** Explicit
```python
from cognitum.seed import SeedClient
from cognitum.seed.discovery import ExplicitDiscovery

# Wraps a list/string. The client builds this internally when you
# pass endpoints=[...] directly — explicit construction is useful
# for composing fallback chains.
discovery = ExplicitDiscovery([
    "https://10.0.0.10:8443",
    "https://10.0.0.11:8443",
])
seed = SeedClient(endpoints=discovery)
```

- **label:** mDNS
```python
# Requires the [mdns] extra:  pip install "cognitum-sdk[mdns]"
from cognitum.seed.discovery import MdnsDiscovery
from cognitum.seed import SeedClient

discovery = MdnsDiscovery(
    service_type="_cognitum._tcp.local.",
    timeout_s=2.0,            # how long to wait for announcements
    scheme="https",           # default
)

seed = SeedClient(endpoints=discovery)
# mDNS automatically surfaces per-peer fp=sha256:<hex> TXT
# records as TLS pins — a peer with a wrong cert raises
# TlsPinError without ever exfiltrating a pairing token.

seed.close()       # also closes the underlying Zeroconf instance
```

- **label:** Tailscale
```python
from cognitum.seed.discovery import TailscaleDiscovery
from cognitum.seed import SeedClient, SeedTLS

# Shells out to `tailscale status --json`, keeps peers whose
# hostname starts with prefix= (default "cognitum-").
discovery = TailscaleDiscovery(
    prefix="cognitum-",
    port=8443,
    scheme="https",
)

seed = SeedClient(
    endpoints=discovery,
    # Tailnet doesn't carry TLS pins — pair with mDNS for pinning
    # or supply a CA / use insecure for self-signed seeds.
    tls=SeedTLS(insecure=True),
)
```

- **label:** Async discovery
```python
from cognitum.seed.discovery import MdnsDiscovery
from cognitum.seed import AsyncSeedClient

# Both providers expose adiscover() for use from an event loop.
async def main():
    discovery = MdnsDiscovery(timeout_s=2.0)
    async with AsyncSeedClient(endpoints=discovery) as seed:
        s = await seed.status()
        print(s.device_id)
```

- **label:** Custom provider
```python
from cognitum.seed.discovery import DiscoveredPeer, DiscoveryProvider

class MyDiscovery:
    """Anything implementing the Protocol works."""
    def discover(self) -> list[DiscoveredPeer]:
        return [DiscoveredPeer(url="https://10.0.0.42:8443")]

    async def adiscover(self) -> list[DiscoveredPeer]:
        return self.discover()

    def close(self) -> None:
        pass

# Type-check it satisfies the Protocol:
assert isinstance(MyDiscovery(), DiscoveryProvider)
```

- Tokens (redaction-safe)
- Pairing tokens are wrapped in
- SecretString
- so they don't leak into
- repr()
- print()
- , structured logging, or error tracebacks. Multi-peer setups use
- InMemoryTokenBook
- (or a custom
- TokenBook
- implementation) keyed by canonical peer URL.
- **label:** SecretString
```python
from cognitum.seed import SecretString

tok = SecretString("bearer-...")
print(tok)                # SecretString(<redacted, 9 bytes>)
print(repr(tok))          # same — never the raw value
print(f"got token: {tok}")  # also redacted via __format__

# Reveal only on the request path:
real_token = tok.as_str()
assert tok.is_empty() is False
assert len(tok) == 9

# Best-effort zeroization on drop:
tok.clear()
```

- **label:** InMemoryTokenBook
```python
from cognitum.seed import InMemoryTokenBook, SecretString, SeedClient, SeedTLS

book = InMemoryTokenBook()
book.set("https://10.0.0.10:8443", SecretString("bearer-1"))
book.set("https://10.0.0.11:8443", SecretString("bearer-2"))

# Or seed from a plain dict:
book2 = InMemoryTokenBook(initial={
    "https://10.0.0.10:8443": "bearer-1",
    "https://10.0.0.11:8443": "bearer-2",
})

# Pass into the client — it's used per-peer for the
# X-Pairing-Token header on every request to that peer.
seed = SeedClient(
    endpoints=["https://10.0.0.10:8443", "https://10.0.0.11:8443"],
    tls=SeedTLS(insecure=True),
    token_book=book,
)

# Introspection helpers:
assert "https://10.0.0.10:8443" in book
assert len(book) == 2
for url in book:
    print(url)
```

- **label:** Custom TokenBook
```python
from cognitum.seed import SecretString, TokenBook

# TokenBook is a Protocol — any object implementing get/set/delete
# slots in. Useful for pulling tokens from a keyring / vault.
class KeyringTokenBook:
    def get(self, peer_url: str) -> SecretString | None:
        raw = my_keyring.lookup(peer_url)
        return SecretString(raw) if raw else None

    def set(self, peer_url: str, token: SecretString) -> None:
        my_keyring.store(peer_url, token.as_str())

    def delete(self, peer_url: str) -> None:
        my_keyring.delete(peer_url)

assert isinstance(KeyringTokenBook(), TokenBook)
```

- Errors
- Every error inherits from
- CognitumError
- and carries a machine-readable
- .code
- , HTTP
- .status_code
- (where applicable),
- .correlation_id
- , and a
- .retriable
- flag the SDK's retry loop already honours. Import from
- cognitum
- (cloud) or
- cognitum.seed
- (seed) — both re-export the same canonical taxonomy, so
- isinstance
- checks against either work.
- Error
- When
- Base class — catch-all
- 401/403 — bad credentials, not paired, lockdown mTLS, etc. Carries .reason: AuthReason
- Subclass of AuthError — 3 consecutive auth failures on one peer. Hard abort; never cycles failover
- 429 — carries .retry_after_ms / .retry_after_seconds / .tier (auto-retried by default)
- 400 / 405 / 422 — bad request shape (also raised client-side before dispatch)
- 404 — unknown endpoint or missing resource
- 409 — duplicate / version conflict (reserved for cloud orders)
- 503 — lockdown / restart in progress; auto-retried
- Other 5xx / unknown 4xx — generic catch-all
- TCP / TLS / DNS failure — auto-retried on idempotent verbs
- Per-request timeout. .phase ∈ {connect, read, total}
- Response wasn't valid JSON / not the expected shape
- Client misconfiguration (bad URL, missing key, unknown peer). Subclass of ValidationError
- Per-peer cert fingerprint pin mismatch. Never retriable, never falls back
- Feature not supported by this backend (e.g. consistency='strong')
- 501 — seed firmware doesn't implement this endpoint yet (NOT the builtin)
- **label:** Match
```python
from cognitum import (
    AuthError, NotFoundError, RateLimitError, ValidationError,
    NetworkError, TimeoutError, ConfigError,
)
from cognitum.seed import TlsPinError, TrustScoreBlockedError, UnsupportedError

try:
    order = cog.orders.status("ord_does_not_exist")
except NotFoundError as e:
    print(f"no such order ({e.correlation_id})")
except AuthError as e:
    print(f"auth failed: {e.reason}")          # AuthReason enum
except RateLimitError as e:
    print(f"slow down; retry in {e.retry_after_ms}ms (tier={e.tier})")
except TimeoutError as e:
    print(f"timed out in {e.phase} phase")     # connect | read | total
except NetworkError as e:
    print(f"net error: {e.message}")
except ValidationError as e:
    print(f"bad input — field: {e.field}")
except ConfigError as e:
    print(f"misconfig — field: {e.field}")
except TlsPinError as e:
    print(f"cert mismatch on {e.peer_url}: expected {e.expected}, got {e.actual}")
except TrustScoreBlockedError as e:
    print(f"peer {e.peer_url} blocked after 3 auth failures — re-pair")
except UnsupportedError as e:
    print(f"unsupported feature: {e.feature}")
```

- **label:** Inspect
```python
from cognitum import CognitumError

try:
    seed.store.ingest(vectors=batch)
except CognitumError as e:
    # Every error carries the same shape:
    print(f"code:           {e.code}")            # e.g. "rate_limited"
    print(f"status_code:    {e.status_code}")     # e.g. 429
    print(f"request_id:     {e.request_id}")
    print(f"correlation_id: {e.correlation_id}")
    print(f"retriable:      {e.retriable}")
    print(f"raw_body:       {e.raw_body!r}")      # original response bytes
    print(f"message:        {e.message}")
    if e.__cause__ is not None:
        print(f"caused by:      {type(e.__cause__).__name__}: {e.__cause__}")
```

- **label:** AuthReason
```python
from cognitum import AuthError, AuthReason

try:
    seed.store.ingest(vectors=batch)
except AuthError as e:
    if e.reason is AuthReason.NOT_PAIRED:
        print("re-run pair.create() in the pairing window")
    elif e.reason is AuthReason.PAIRING_WINDOW_CLOSED:
        print("operator must reopen the pairing window")
    elif e.reason is AuthReason.LOCKDOWN_MTLS_REQUIRED:
        print("seed in lockdown — supply tls.client_cert")
    elif e.reason is AuthReason.TRUST_SCORE_BLOCKED:
        print("3 consecutive failures — re-pair from scratch")
    else:
        raise
```

- Related
- **to:** /sdks/javascript
- JavaScript SDK
- — same surface, ships a
- cognitum
- CLI + stdio MCP server.
- **to:** /sdks/rust
- Rust SDK
- — async (tokio), optional
- seed
- feature.
- **to:** /sdks/claude-code
- Claude Code plugins
- — marketplace plugins for cloud + seed.
- **to:** /api
- REST API reference
- — underlying HTTP surface.
- **href:** https://pypi.org/project/cognitum/
- pypi.org/project/cognitum


## Appendix L — /sdks/javascript (verbatim strings, every code sample)

Source: https://cognitum.one/sdks/javascript

> Verbatim strings extracted from the page's JavaScript chunk (`SdkJavaScriptPage-BtzMbYSF.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Status
- **label:** Install
- **label:** Configuration
- **label:** Quickstart
- **label:** Agentic platform · v0.3
- **label:** CLI
- **label:** Cloud · Catalog
- **label:** Cloud · Orders
- **label:** Cloud · Leads / Contact
- **label:** Cloud · Devices / OTA
- **label:** Cloud · MCP
- **label:** Cloud · Brain
- **label:** Seed · Connect
- **label:** Seed · Per-call options
- **label:** Seed · TLS
- **label:** Seed · Pair
- **label:** Seed · Status / Identity
- **label:** Seed · Store
- **label:** Seed · Witness / Custody
- **label:** Seed · OTA
- **label:** Seed · Mesh
- **label:** Discovery
- **label:** Tokens
- **label:** Errors
- **label:** Related
- **headline:** Cognitum JavaScript SDK
- **description:** Reviewed Node.js / TypeScript v0.3 source/package contract for direct Seed and Cognitum agentic clients, with cloud-route compatibility called out separately.
- **url:** https://cognitum.one/sdks/javascript
- JavaScript SDK · @cognitum-one/sdk | Cognitum
- **content:** @cognitum-one/sdk — typed Node.js / TypeScript client for Cognitum Seeds and the Cognitum Cloud. CLI, mDNS / USB / LAN discovery, mesh routing, per-call options, TLS pinning.
- **href:** https://cognitum.one/sdks/javascript
- **content:** website
- **content:** https://cognitum.one/sdks/javascript
- **content:** @cognitum-one/sdk · JavaScript SDK
- **content:** Typed Node.js / TypeScript client for Cognitum. CLI, mDNS / USB / LAN discovery, mesh routing with failover, TLS pinning.
- **content:** @cognitum-one/sdk · JavaScript
- **content:** npm install @cognitum-one/sdk — typed Node + browser client for Cognitum.
- **title:** JavaScript SDK
- javascript
- @cognitum-one/sdk
- Registry snapshot ·
- JavaScript SDK
- Typed Node.js / TypeScript client for Cognitum. Talk to a
- Seed
- appliance directly (mDNS / USB / LAN, with mesh routing, failover, and TLS pinning) or the
- Cognitum Cloud
- control plane. Ships a CLI (
- cognitum
- ) including a stdio MCP server for Claude Code. Requires Node.js ≥18.
- **localEvidence:** The local package metadata identifies @cognitum-one/sdk v0.4.0, and its source/tests define the Seed and agentic namespaces shown here.
- **pendingEvidence:** The root cloud client still calls legacy raw-function paths such as /health and /apiCatalog instead of the canonical /v1 routes. Do not treat its cloud examples as release-ready until route alignment and staging E2E pass.
- **title:** JavaScript SDK compatibility
- Status
- Source/package snapshot:
- @cognitum-one/sdk
- . The generated registry snapshot records the same version, but this pre-deploy review did not perform a live registry install or a staging cloud-client journey.
- Install
- **label:** npm
```bash
npm install @cognitum-one/sdk

# Optional peer dep — only if you want LAN mDNS discovery
npm install multicast-dns
```

- **label:** pnpm
```bash
pnpm add @cognitum-one/sdk
pnpm add multicast-dns   # optional
```

- **label:** yarn
```bash
yarn add @cognitum-one/sdk
yarn add multicast-dns   # optional
```

- **label:** bun
```bash
bun add @cognitum-one/sdk
```

- Configuration (Cloud)
- Full
- CognitumConfig
- shape — every field except
- apiKey
- is optional with sensible defaults.
- **label:** TypeScript
```typescript
import { Cognitum } from "@cognitum-one/sdk";

const cog = new Cognitum({
  apiKey: process.env.COGNITUM_API_KEY!,
  baseUrl: "https://api.cognitum.one",   // default
  timeout: 30_000,                        // default 30s per attempt
  retries: 3,                             // default 3 attempts
  rateLimitRetry: true,                   // default — auto-retry on 429
  maxElapsedMs: 60_000,                   // default 60s wall-clock budget across all retries (ADR-0005)
});

const ok = await cog.health();
console.log(`api healthy: \${ok.healthy}, version: \${ok.version}`);
```

- The retry loop honours
- Retry-After
- on rate-limit responses, uses equal-jitter exponential backoff, and breaks early if total elapsed time hits
- maxElapsedMs
- Quickstart
- **label:** Cloud
```typescript
import { Cognitum } from "@cognitum-one/sdk";

const cog = new Cognitum({ apiKey: process.env.COGNITUM_API_KEY! });
const catalog = await cog.catalog.browse();
console.log(`\${catalog.products.length} products`);
```

- **label:** Seed (direct)
```typescript
import { SeedClient } from "@cognitum-one/sdk/seed";

const seed = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true },        // dev-only; pass tls.ca for prod
});

const status = await seed.status.get();
console.log(`seed \${status.deviceId} epoch \${status.epoch}`);
```

- **label:** curl
```bash
curl https://api.cognitum.one/v1/catalog
curl -H "X-API-Key: cog_yourkeyhere" \
     -H "Content-Type: application/json" \
     -X POST https://api.cognitum.one/v1/payment \
     -d '{"email":"you@example.com","quantity":1}'
```

- CLI
- The package ships a
- cognitum
- binary (alias
- cognitum-sdk
- ). Six commands:
- health
- catalog
- tools
- call <tool>
- keys
- mcp
- is a stdio MCP server — register it with Claude Code in one line.
- **label:** One-shot
```bash
# Health probe
npx @cognitum-one/sdk health --key \$COGNITUM_API_KEY

# Browse catalog
npx @cognitum-one/sdk catalog

# List MCP tools
npx @cognitum-one/sdk tools

# Call a tool with JSON args
npx @cognitum-one/sdk call catalog_browse '{"category":"devices"}'

# Open dashboard to manage API keys
npx @cognitum-one/sdk keys
```

- **label:** Claude Code (stdio MCP)
```bash
# Register the SDK's stdio MCP server with Claude Code:
claude mcp add cognitum -- npx @cognitum-one/sdk mcp --key \$COGNITUM_API_KEY

# Now inside Claude Code, the cognitum MCP server is wired up — you can
# call tools, browse the catalog, lookup orders, search docs, etc.
```

- **label:** Flags
```text
--key, -k       API key (or set COGNITUM_API_KEY env var)
--base-url      API base URL (default: https://api.cognitum.one)
--json          Output raw JSON
--help, -h      Show this help
```

- Cloud · Catalog
- **label:** Browse
```typescript
const catalog = await cog.catalog.browse();
catalog.products.forEach(p => console.log(`\${p.name}: \$\${p.price}`));

// Filter by category:
const hardware = await cog.catalog.browse({ category: "hardware" });
```

- Cloud · Orders
- **label:** TypeScript
```typescript
// Create
const created = await cog.orders.create({
  email: "you@example.com",
  name: "You",
  shippingAddress: {
    name: "You",
    line1: "123 Main St",
    city: "Toronto", state: "ON",
    postalCode: "M5V 0A1", country: "CA",
  },
});
console.log(`order \${created.orderId}, clientSecret \${created.clientSecret}`);

// Status by email (returns most recent order)
const order = await cog.orders.status("you@example.com");
console.log(`state: \${order.status}`);
```

- Cloud · Leads / Contact
- **label:** Leads
```typescript
await cog.leads.subscribe({
  email: "dev@example.com",
  source: "node-sdk",                // optional
  metadata: { plan: "free" },        // optional
});
```

- **label:** Contact
```typescript
await cog.contact.send({
  name: "Dev",
  email: "dev@co.com",
  message: "Hello, I have a question about ordering.",
  subject: "Order question",         // optional
});
```

- Cloud · Devices / OTA
- **label:** Register
```typescript
await cog.devices.register({
  deviceId: "seed-001",
  publicKey: "ed25519:f00ba4...",
});
```

- **label:** Check update
```typescript
const update = await cog.devices.checkUpdate("seed-001");
if (update.targetVersion) {
  console.log(`update: \${update.currentVersion} -> \${update.targetVersion}`);
  console.log(`download: \${update.url}`);
}
```

- **label:** Heartbeat
```typescript
// Periodic liveness ping; updates last-seen + may receive
// inline OTA hints / config nudges as a response.
await cog.devices.heartbeat("seed-001");
```

- Cloud · MCP
- **label:** List + call
```typescript
const tools = await cog.mcp.listTools();
console.log(`\${tools.length} tools available`);

const result = await cog.mcp.callTool("health_check", {});
console.log(result);

// Or with args:
const cat = await cog.mcp.callTool("catalog_browse", { category: "hardware" });
```

- **label:** Search docs
```typescript
const hits = await cog.mcp.searchDocs("authentication patterns", 5);
hits.forEach(h => console.log(`\${h.url}: \${h.snippet}`));
```

- Cloud · Brain
- Shared knowledge base — share memories, search semantically, vote on usefulness.
- **label:** Share
```typescript
const memory = await cog.brain.share({
  content: "fall back to seed-stream when esp32-uart goes silent for >2s",
  tags: ["sensor", "fallback"],
});
console.log(`memory id: \${memory.id}`);
```

- **label:** Search
```typescript
const memories = await cog.brain.search("fallback patterns", { limit: 10 });
memories.forEach(m => console.log(`\${m.score.toFixed(3)}: \${m.content}`));
```

- **label:** Vote
```typescript
await cog.brain.vote("memory-id-abc", "up");
await cog.brain.vote("memory-id-xyz", "down");
```

- Seed · Connect
- The
- /seed
- sub-export exposes a low-latency client against a seed's HTTP API. Eight resource accessors:
- status
- identity
- pair
- witness
- custody
- store
- ota
- mesh
- **label:** Single endpoint
```typescript
import { SeedClient } from "@cognitum-one/sdk/seed";

const seed = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true },                     // dev-only
  pairingToken: process.env.SEED_BEARER,       // optional, only for paired ops
  timeout: 10_000,
  retries: 3,
});

const status = await seed.status.get();
console.log(`seed \${status.deviceId} v\${status.firmwareVersion} epoch \${status.epoch}`);

await seed.close();
```

- **label:** Multiple peers (mesh)
```typescript
const seed = new SeedClient({
  endpoints: [
    "https://10.0.0.10:8443",
    "https://10.0.0.11:8443",
    "https://10.0.0.12:8443",
  ],
  tls: { insecure: true },
  // Per-peer overrides parallel to endpoints[]:
  peerOptions: [
    { fingerprint: "sha256:abcd..." },
    { fingerprint: "sha256:ef01..." },
    undefined,
  ],
});

// Reads pick the closest peer (latency-then-listIndex), session-stick
// for the duration of a SeedSession; failover on 5xx.
```

- **label:** Inspect / lifecycle
```typescript
// What peers does the client know about?
const peers = seed.peers();
console.log(`\${peers.length} peers configured`);

// Pinned session for read-your-writes within a logical scope:
const session = seed.session();
const before = await session.store.query({ vector: emb, k: 5 });
await session.store.ingest({ items: [/*...*/] });
const after = await session.store.query({ vector: emb, k: 5 });

// Re-discover (re-runs the configured DiscoveryProvider):
await seed.rediscover();

// Clean shutdown
await seed.close();
```

- Seed · Per-call options
- Every resource method accepts a trailing
- CallOptions
- bag. All fields optional; full shape:
- **label:** Type
```typescript
interface CallOptions {
  /** Pin this one call to peer (canonical URL). */
  peer?: string;

  /** Peer ordering hint. Default "closest". */
  prefer?: "closest" | "local-first" | "random" | "any";

  /** Consistency hint. "strong" throws UnsupportedError today. */
  consistency?: "session" | "eventual" | "strong";

  /** Per-attempt read timeout override (ms). */
  timeoutMs?: number;

  /** Retry count override; null disables retries for this call. */
  retries?: number | null;

  /** Standard AbortSignal. Surfaces as NetworkError on fire. */
  signal?: AbortSignal;
}
```

- **label:** Examples
```typescript
// Pin to a specific peer:
await seed.store.query({ vector: emb, k: 5 }, { peer: "https://10.0.0.11:8443" });

// Prefer LAN/USB peers:
await seed.store.query({ vector: emb, k: 5 }, { prefer: "local-first" });

// Disable session-stickiness for one call:
await seed.store.query({ vector: emb, k: 5 }, { consistency: "eventual" });

// Custom timeout + zero retries (non-idempotent):
await seed.pair.create(params, { timeoutMs: 60_000, retries: null });

// Cancellable:
const ctrl = new AbortController();
setTimeout(() => ctrl.abort(), 2000);
await seed.store.query({ vector: emb, k: 5 }, { signal: ctrl.signal });
```

- Seed · TLS
- **label:** Explicit CA
```typescript
import { readFileSync } from "node:fs";

const seed = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: {
    ca: readFileSync("./cognitum-ca.pem"),    // Buffer or PEM string
  },
});
```

- **label:** Fingerprint pin
```typescript
// Pin per-peer cert fingerprints (parallel to endpoints[]):
const seed = new SeedClient({
  endpoints: [
    "https://10.0.0.10:8443",
    "https://10.0.0.11:8443",
  ],
  peerOptions: [
    { fingerprint: "sha256:abcd1234..." },
    { fingerprint: "sha256:ef015678..." },
  ],
});

// A peer that returns a cert NOT matching the pinned fingerprint
// throws TlsPinError — no fallback to other peers.
```

- **label:** Insecure (dev only)
```typescript
const seed = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true },   // skip cert verification
});
// NEVER use { insecure: true } in production. Use ca: or fingerprint: instead.
```

- Seed · Pair
- Pairing is the entry point for any LAN/WiFi seed. Without a pairing token, paired-only resources (witness, custody, store mutations, OTA) refuse the request.
- **label:** Status
```typescript
const ps = await seed.pair.status();
console.log(`paired: \${ps.paired}, window open: \${ps.pairing_window_open}`);
```

- **label:** Create (claim a token)
```typescript
// Operator first opens a pairing window on the seed (e.g. via the
// /store UI or POST /api/v1/pair/window). Inside that window:
const r = await seed.pair.create({
  clientName: "my-laptop",
  // Optional metadata for the seed's clients.json:
  // tags: ["dev", "alice"],
});
console.log(`bearer token (store securely): \${r.bearer}`);

// Re-construct the client with the bearer for paired ops:
const paired = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true },
  pairingToken: r.bearer,
});
```

- **label:** Delete (revoke)
```typescript
await seed.pair.delete("my-laptop");
```

- **label:** Helper: pairAll
```typescript
import { pairAll } from "@cognitum-one/sdk/seed";

// Convenience: pair against every endpoint in one go (e.g. all peers
// in a mesh). Returns a fresh InMemoryTokenBook keyed by canonical URL.
const tokens = await pairAll(seed, { clientName: "my-laptop" });

const paired = new SeedClient({
  endpoints: [...],
  tls: { insecure: true },
  pairingTokenMap: tokens.toInlineMap(),
});
```

- Seed · Status / Identity
- **label:** Status
```typescript
const s = await seed.status.get();
console.log({
  deviceId: s.deviceId,
  firmwareVersion: s.firmwareVersion,
  paired: s.paired,
  epoch: s.epoch,
  witnessChainLength: s.witness_chain_length,
});
```

- **label:** Identity
```typescript
const id = await seed.identity.get();
console.log({
  deviceId: id.deviceId,
  publicKey: id.publicKey,
  paired: id.paired,
});
```

- Seed · Store (RVF vector store)
- **label:** Status
```typescript
const ss = await seed.store.status();
console.log(`\${ss.totalVectors} vectors, dim \${ss.dimension}, epoch \${ss.epoch}`);
```

- **label:** Query (kNN)
```typescript
const r = await seed.store.query({
  vector: embedding,
  k: 5,
});
r.hits.forEach(h => console.log(`\${h.id}: \${h.score.toFixed(4)}`));
```

- **label:** Ingest
```typescript
const r = await seed.store.ingest({
  items: [
    { id: "doc:1", vector: emb1, metadata: { source: "report-q1.pdf" } },
    { id: "doc:2", vector: emb2, metadata: { source: "report-q2.pdf" } },
  ],
});
console.log(`ingested \${r.count} (witness head: \${r.witnessHead})`);
```

- Seed · Witness / Custody
- **label:** Witness chain
```typescript
const chain = await seed.witness.chain();
console.log(`chain depth \${chain.depth}, head \${chain.head}`);
chain.entries.slice(-5).forEach(e => console.log(`  \${e.epoch}: \${e.hash}`));
```

- **label:** Custody epoch
```typescript
const e = await seed.custody.epoch();
console.log(`current epoch \${e.epoch}, attestation \${e.attestation}`);
```

- Seed · OTA
- **label:** Read config
```typescript
const cfg = await seed.ota.config();
console.log(`auto-update: \${cfg.enabled}, channel: \${cfg.channel}`);
```

- **label:** Check now
```typescript
const r = await seed.ota.checkNow();
if (r.pending_update) {
  console.log(`update available: \${r.target_version}`);
}
```

- Seed · Mesh
- **label:** Status
```typescript
const ms = await seed.mesh.status();
console.log(`peers: \${ms.peerCount}, auto-mesh: \${ms.auto_mesh}`);
```

- **label:** Peers
```typescript
const p = await seed.mesh.peers();
p.peers.forEach(peer => console.log(`\${peer.deviceId} @ \${peer.ip} (epoch \${peer.epoch})`));
```

- **label:** Swarm + cluster
```typescript
const swarm = await seed.mesh.swarmStatus();
console.log(`swarm size \${swarm.size}, healthy \${swarm.healthy}`);

const cluster = await seed.mesh.clusterHealth();
console.log(`cluster status: \${cluster.status}`);
```

- Discovery providers
- Pluggable peer discovery. Pass a
- discovery
- instead of
- endpoints
- ; the client calls
- discover()
- at construction and inside
- rediscover()
- **label:** Explicit
```typescript
import { ExplicitDiscovery } from "@cognitum-one/sdk/seed";

// String or readonly string[]:
const discovery = new ExplicitDiscovery([
  "https://10.0.0.10:8443",
  "https://10.0.0.11:8443",
]);

const seed = new SeedClient({ discovery, tls: { insecure: true } });
```

- **label:** mDNS
```typescript
// Opt-in subpath — pulls in the multicast-dns peer dep.
import { MdnsDiscovery } from "@cognitum-one/sdk/seed/discovery/mdns";

const discovery = new MdnsDiscovery({
  service: "_cognitum._tcp",
  timeoutMs: 1500,
});

const seed = new SeedClient({ discovery, tls: { insecure: true } });
```

- **label:** Tailscale
```typescript
import { TailscaleDiscovery } from "@cognitum-one/sdk/seed";

const discovery = new TailscaleDiscovery({ tag: "tag:cognitum-seed" });
const seed = new SeedClient({ discovery, tls: { insecure: true } });
```

- **label:** Health probe
```typescript
import { startHealthProbe } from "@cognitum-one/sdk/seed";

// Background poller: every 30s, mark dead peers as alive again
// when they recover. Returns a handle you stop on shutdown.
const probe = startHealthProbe(seed, { intervalMs: 30_000 });

// On shutdown:
probe.stop();
await seed.close();
```

- Tokens (redaction-safe)
- Bearer tokens are wrapped in
- SecretString
- so they don't leak into
- JSON.stringify
- console.log
- , or error messages. Use
- .reveal()
- only when handing the value to fetch.
- **label:** SecretString
```typescript
import { SecretString } from "@cognitum-one/sdk/seed";

const tok = new SecretString(process.env.SEED_BEARER!);
console.log(tok);             // [REDACTED]
console.log(JSON.stringify({ tok })); // {"tok":"[REDACTED]"}
const real = tok.reveal();    // explicit unwrap
```

- **label:** InMemoryTokenBook (multi-peer)
```typescript
import { InMemoryTokenBook, SecretString } from "@cognitum-one/sdk/seed";

const book = new InMemoryTokenBook();
book.set("https://10.0.0.10:8443", new SecretString("bearer-1"));
book.set("https://10.0.0.11:8443", new SecretString("bearer-2"));

// Pass the inline map (still SecretString-wrapped internally):
const seed = new SeedClient({
  endpoints: ["https://10.0.0.10:8443", "https://10.0.0.11:8443"],
  pairingTokenMap: book.toInlineMap(),
  tls: { insecure: true },
});
```

- Errors
- All SDK errors extend
- CognitumError
- with a machine-readable
- .code
- and (where applicable)
- .statusCode
- Error
- When
- Base class — catch-all
- 401 — bad / missing API key or seed bearer
- 400 — bad request shape (also throws client-side before dispatch)
- 404 — resource not found
- 409 — duplicate / version conflict
- 429 — includes retryAfterMs (auto-retried by default)
- 503 — transient; auto-retried on safe verbs
- fetch failed (DNS / abort / socket)
- per-attempt timeout exhausted
- response wasn't valid JSON / not the expected shape
- client-side misconfiguration (bad URL, missing key, unknown peer)
- feature not supported by this seed (e.g. consistency: 'strong')
- fingerprint pin didn't match
- peer auth failed > N times; blocked until rediscover()
- seed firmware doesn't implement this endpoint yet
- **label:** Match
```typescript
import {
  AuthError, NotFoundError, RateLimitError, NetworkError, TimeoutError,
  TlsPinError, ConfigError,
} from "@cognitum-one/sdk";

try {
  await cog.orders.status("ord_does_not_exist");
} catch (e) {
  if      (e instanceof NotFoundError)   console.log("no such order");
  else if (e instanceof AuthError)       console.log("bad api key");
  else if (e instanceof RateLimitError)  console.log(`slow down; retry in \${e.retryAfterMs}ms`);
  else if (e instanceof TimeoutError)    console.log("timed out");
  else if (e instanceof NetworkError)    console.log("net error", e.message);
  else if (e instanceof TlsPinError)     console.log("cert fingerprint mismatch");
  else if (e instanceof ConfigError)     console.log("misconfig:", e.message);
  else                                   throw e;
}
```

- Related
- **to:** /sdks/python
- Python SDK
- — same surface, sync + async.
- **to:** /sdks/rust
- Rust SDK
- — async (tokio), optional
- seed
- feature.
- **to:** /sdks/claude-code
- Claude Code plugins
- — marketplace plugins for cloud + seed.
- **to:** /api
- REST API reference
- — underlying HTTP surface.
- **href:** https://www.npmjs.com/package/@cognitum-one/sdk
- npmjs.com/package/@cognitum-one/sdk


## Appendix M — /sdks/rust (verbatim strings, every code sample)

Source: https://cognitum.one/sdks/rust

> Verbatim strings extracted from the page's JavaScript chunk (`SdkRustPage-CI6ii6bK.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Status
- **label:** Install
- **label:** Configuration
- **label:** Quickstart
- **label:** Agentic platform · v0.3
- **label:** Cloud · Catalog
- **label:** Cloud · Orders
- **label:** Cloud · Leads / Contact
- **label:** Cloud · Devices / OTA
- **label:** Cloud · MCP
- **label:** Cloud · Brain
- **label:** Seed · Connect
- **label:** Seed · Per-call options
- **label:** Seed · TLS
- **label:** Seed · Pair
- **label:** Seed · Status / Identity
- **label:** Seed · Store
- **label:** Seed · Witness / Custody
- **label:** Seed · OTA
- **label:** Seed · Mesh
- **label:** Discovery
- **label:** Tokens
- **label:** Errors
- **label:** Cargo features
- **label:** Related
- **headline:** Cognitum Rust SDK
- **description:** Async Rust SDK source/package snapshot v0.3.0. Cloud and Seed clients plus feature-gated agentic integrations; staging validation pending.
- **url:** https://cognitum.one/sdks/rust
- Rust SDK · cognitum-one | Cognitum
- **content:** cognitum-one Rust SDK source contract. Async cloud and feature-gated Seed/agentic clients; registry snapshot and staging status are called out separately.
- **href:** https://cognitum.one/sdks/rust
- **content:** website
- **content:** https://cognitum.one/sdks/rust
- **content:** cognitum-one · Rust SDK
- **content:** Async (tokio) Rust SDK for Cognitum. Cloud catalog/orders/MCP/brain/devices, mesh routing, TLS pinning, mDNS / Tailscale discovery.
- **content:** cognitum-one · Rust SDK
- **content:** cargo add cognitum-one — async Rust client for the Cognitum platform.
- **title:** Rust SDK
- rust
- cognitum-one
- Registry snapshot ·
- Rust SDK
- Async Rust client (tokio) for Cognitum. Talk to the
- Cognitum Cloud
- control plane (catalog, orders, leads, contact, devices/OTA, MCP, brain) with the default build, or enable the
- seed
- feature to talk directly to a
- Seed
- appliance — mesh routing, TLS pinning, mDNS / Tailscale discovery, redaction-safe pairing tokens, per-call routing knobs. Ships an MCP client with both HTTP and stdio transports.
- **localEvidence:** The local Cargo metadata identifies cognitum-one v0.3.0, and its source/tests define the direct Seed and feature-gated agentic namespaces shown here.
- **pendingEvidence:** The root cloud client still calls legacy raw-function paths such as /health and /listTemplates instead of the canonical /v1 routes. Do not treat its cloud examples as release-ready until route alignment and staging E2E pass.
- **title:** Rust SDK compatibility
- Status
- cognitum-one
- is the local source/package version.
- The generated registry snapshot records the same version, but this pre-deploy review did not perform a live registry install or staging cloud-client journey.
- Install
- Cloud-only is the default; the seed surface is gated behind the
- seed
- feature so cloud users don't pay the URL parser / rustls-pinning weight.
- **label:** cargo add
```bash
# Cloud only (catalog, orders, MCP, brain, devices, leads, contact)
cargo add cognitum-one

# + direct-to-seed surface
cargo add cognitum-one --features seed

# + mDNS discovery for LAN seeds
cargo add cognitum-one --features seed,mdns
```

- **label:** Cargo.toml
```toml
[dependencies]
# Cloud only
cognitum-one = "${r}"

# Seed surface
cognitum-one = { version = "${r}", features = ["seed"] }

# Seed + mDNS discovery
cognitum-one = { version = "${r}", features = ["seed", "mdns"] }

# Cloud + blocking client (no tokio runtime needed)
cognitum-one = { version = "${r}", features = ["blocking"] }

# Use native-tls instead of the default rustls
cognitum-one = { version = "${r}", default-features = false, features = ["native-tls"] }
```

- Configuration (Cloud)
- The cloud
- Client
- is constructed from a
- ClientConfig
- or via the fluent
- ClientBuilder
- . Authentication is
- X-API-Key
- per ADR-0003; a deprecated
- Authorization: Bearer
- can be enabled for one deprecation window.
- **label:** Builder
- **label:** ClientConfig
- **label:** Self-signed CA
```rust
// Pin a single root CA — system trust store is disabled.
// For self-signed staging or on-prem deployments.
let client = Client::builder()
    .api_key(std::env::var("COGNITUM_API_KEY")?)
    .trust_root_pem_file("./cognitum-ca.pem")?
    .build()?;
```

- **label:** Insecure (dev only)
```rust
// Skips cert verification entirely. Emits a one-shot stderr warning.
// Mutually exclusive with .trust_root_pem(_file) — build() returns
// Error::Validation if both are set.
let client = Client::builder()
    .api_key("dev-key")
    .danger_accept_invalid_certs(true)
    .build()?;
```

- **label:** Bearer (deprecated)
```rust
// Sends `Authorization: Bearer` in addition to X-API-Key,
// for compatibility with pre-ADR-0003 servers. Will be removed
// in 2 minor releases. Set COGNITUM_SUPPRESS_BEARER_WARNING=1
// to silence the stderr deprecation notice.
let client = Client::builder()
    .api_key(std::env::var("COGNITUM_API_KEY")?)
    .deprecated_bearer_auth(true)
    .build()?;
```

- The retry loop honours
- Retry-After
- on 429s (header seconds, HTTP-date, body
- retry_after_us
- , or "retry after Ns" text), and falls back to ADR-0005 equal-jitter backoff for 500 / 503. Body signal wins over header so proxies that strip
- Retry-After
- still surface a sane delay.
- Quickstart
- **label:** Cloud
- **label:** Seed (direct)
- **label:** curl
```bash
# Cloud
curl https://api.cognitum.one/v1/catalog
curl -H "X-API-Key: $COGNITUM_API_KEY" \
     -H "Content-Type: application/json" \
     -X POST https://api.cognitum.one/v1/payment \
     -d '{"email":"you@example.com","quantity":1}'

# Seed (direct, allowlisted reads)
curl -k https://cognitum.local:8443/api/v1/status
curl -k https://cognitum.local:8443/api/v1/store/status
```

- Cloud · Catalog
- Hangs off
- client.catalog()
- CatalogResource
- . Returns a
- CatalogResponse
- with a typed
- Vec<Product>
- **label:** Browse
```rust
let catalog = client.catalog().browse().await?;
for p in &catalog.products {
    let cents = p.price_cents.unwrap_or(0);
    println!("{:24}  ${}.{:02}", p.name, cents / 100, cents % 100);
}

// Filter by category — encodes the value with a minimal percent-encoder.
let hardware = client.catalog().browse_with_category("hardware").await?;
```

- **label:** Product type
```rust
pub struct Product {
    pub id: String,
    pub name: String,
    pub description: Option<String>,
    pub category: Option<String>,
    pub price_cents: Option<u64>,
    pub image_url: Option<String>,
    pub available: Option<bool>,
}
```

- Cloud · Orders
- **label:** Create + status
```rust
// Create a presale payment intent.
let created = client.orders()
    .create("you@example.com", 1)
    .await?;
println!("client_secret = {}", created.client_secret);
if let Some(id) = created.order_id {
    println!("order id = {id}");
}

// Look up existing orders by email — returns Vec<Order>.
let orders = client.orders().status("you@example.com").await?;
for o in orders {
    println!("{:>10}  {:8}  {}", o.order_id, o.status, o.email);
}
```

- **label:** Types
```rust
pub struct Order {
    pub order_id: String,
    pub email: String,
    pub status: String,
    pub quantity: Option<u32>,
    pub amount_cents: Option<u64>,
    pub created_at: Option<String>,
}

pub struct OrderCreateResponse {
    pub client_secret: String,
    pub order_id: Option<String>,
}
```

- Cloud · Leads / Contact
- **label:** Leads
```rust
// Subscribe an email to the notify-me / waitlist for a product.
let resp = client.leads()
    .subscribe("dev@example.com", "seed-v1")
    .await?;
assert!(resp.success);
```

- **label:** Contact
```rust
let resp = client.contact()
    .send(
        "Dev",                       // name
        "dev@example.com",          // email
        "Hi — question about ordering.", // message
        "general",                   // inquiry_type ("general", "sales", "support", ...)
    )
    .await?;
assert!(resp.success);
```

- Cloud · Devices / OTA
- Three operations on
- client.devices()
- register
- check_update
- heartbeat
- **label:** Register
```rust
// Register a new device with its Ed25519 public key.
let device = client.devices()
    .register("ed25519:f00ba4...")
    .await?;
println!("device {}", device.device_id);
```

- **label:** Check update
```rust
let r = client.devices()
    .check_update("seed-001", "0.20.1")
    .await?;
if r.update_available {
    println!("update available: {:?}", r.version);
    if let Some(url) = r.download_url {
        println!("download: {url}");
    }
}
```

- **label:** Heartbeat
```rust
// Periodic liveness ping; updates last-seen timestamp.
let r = client.devices().heartbeat("seed-001").await?;
assert!(r.success);
```

- Cloud · MCP
- Two distinct surfaces ship under
- cognitum_one::mcp
- McpResource
- (cloud HTTP proxy hanging off
- client.mcp()
- ) and the protocol-level
- McpClient
- parameterised over a
- Transport
- with concrete
- HttpTransport
- and
- StdioTransport
- **label:** Cloud proxy
- **label:** Protocol-level (HTTP)
- **label:** Protocol-level (stdio)
- **label:** Custom transport
- Cloud · Brain
- Shared knowledge base — share memories, search semantically, vote on usefulness.
- **label:** Share
```rust
let r = client.brain()
    .share(
        "fall back to seed-stream when esp32-uart goes silent for >2s",
        Some("ops"),                           // namespace (optional)
        Some(vec!["sensor".into(), "fallback".into()]),  // tags (optional)
    )
    .await?;
println!("memory id = {:?}", r.id);
```

- **label:** Search
```rust
let r = client.brain()
    .search("fallback patterns", Some("ops"), Some(10))
    .await?;
for m in r.results {
    let score = m.score.unwrap_or(0.0);
    println!("{:.3}  {}", score, m.content);
}
```

- **label:** Vote
```rust
// vote: 1 (up) or -1 (down). The endpoint accepts an i8.
client.brain().vote("memory-id-abc", 1).await?;
client.brain().vote("memory-id-xyz", -1).await?;
```

- Seed · Connect
- Behind
- --features seed
- . Six resource accessors hang off
- SeedClient
- pair
- store
- witness
- custody
- ota
- mesh
- . Plus top-level
- status()
- identity()
- session()
- peers()
- rediscover()
- SeedClient
- is
- Clone
- — its inner state lives behind an
- Arc
- , so cloning is cheap.
- **label:** Single endpoint
- **label:** Multiple peers (mesh)
- **label:** Inspect / lifecycle
```rust
// What peers does the client know about?
let peers = client.peers();
println!("{} peers configured", peers.len());

// Re-run the configured Discovery provider (or, when none is
// installed, reset all peers to Healthy and clear EMAs).
client.rediscover().await?;

// Pinned session — see "Seed · Connect"; sticky reads come from
// here (read-your-writes within the session lifetime).
let session = client.session();
println!("pinned to {}", session.pinned_peer());

// SeedClient drops the per-process active health probe on Drop;
// no explicit close() needed.
```

- **label:** Active health probe
- Seed · Per-call options
- Every resource method has a
- _with(opts: CallOptions)
- twin that takes a typed
- CallOptions
- bag.
- CallOptions::default()
- is a no-op — calling
- _with
- with default options behaves identically to its parameterless twin.
- **label:** Type
- **label:** Examples
- **label:** Strong is unsupported
- Seed · TLS
- SeedTls
- has three modes —
- System
- (webpki / OS roots, default),
- Pinned(Vec<u8>)
- (single PEM CA, disables system roots), and
- Insecure
- (dev-only). When discovery surfaces
- fp=sha256:<hex>
- TXT entries, the SDK installs a custom
- FingerprintPinVerifier
- on top of the chosen mode.
- **label:** Pinned CA
- **label:** Fingerprint pin (mDNS)
```rust
// When mDNS-discovered peers advertise `fp=sha256:<hex>`, the SDK
// builds a per-peer pin map and installs a rustls verifier that
// strict-checks pinned peers and falls back to webpki-roots for
// unpinned peers. fp= advertisements are NORMALIZED — colons and
// case are stripped — so "sha256:AA:BB:CC" and "aabbcc" compare equal.
//
// A peer presenting a cert whose SHA-256 doesn't match the pin
// fails the handshake with rustls::Error::General("fingerprint pin
// mismatch for <host>"); the SDK surfaces the exact shape in
// Error::Validation("tls_pin: fingerprint mismatch for ...").

#[cfg(feature = "mdns")]
{
    use cognitum_one::seed::{MdnsDiscovery, SeedClient, SeedTls};

    let client = SeedClient::builder()
        .discovery(MdnsDiscovery::new())   // emits fp= per peer
        .tls(SeedTls::System)              // pinned peers + webpki for the rest
        .build()?;
}
```

- **label:** Insecure (dev only)
- Seed · Pair
- A pairing token is required for any write — store ingest, OTA actions, mutating mesh ops. The seed enforces a 30-second pairing window opened by the operator (e.g. via the on-device
- /store
- UI or the
- POST /api/v1/pair/window
- endpoint). Inside that window,
- pair().create()
- mints a token.
- **label:** Status
```rust
let s = client.pair().status().await?;
println!("paired={}, clients={}, window_open={}, secs_left={}",
         s.paired, s.client_count, s.pairing_window_open, s.window_remaining_secs);
```

- **label:** Create token
- **label:** Delete (unpair)
```rust
// Revoke by client_name. The seed deletes the per-client record.
client.pair().delete("my-laptop").await?;
```

- **label:** Per-peer tokens
- Seed · Status / Identity
- **label:** Status
```rust
let s = client.status().await?;
println!("device_id   = {}", s.device_id);
println!("uptime_secs = {}", s.uptime_secs);
println!("epoch       = {}", s.epoch);
println!("vectors     = {} (deleted {})", s.total_vectors, s.deleted_vectors);
println!("dimension   = {}", s.dimension);
println!("paired      = {}", s.paired);
println!("roles       = {:?}", s.roles);
// Forward-compat: any field the firmware adds later is captured here.
if !s.extras.is_empty() {
    println!("extras      = {:?}", s.extras);
}
```

- **label:** Identity
```rust
let id = client.identity().await?;
println!("device_id        = {}", id.device_id);
println!("public_key       = {}", id.public_key);
println!("firmware_version = {}", id.firmware_version);
```

- Seed · Store (RVF vector store)
- **label:** Status
```rust
let s = client.store().status().await?;
println!("{} vectors (deleted {}), dim {}, file_size {} bytes",
         s.total_vectors, s.deleted_vectors, s.dimension, s.file_size_bytes);
```

- **label:** Query (kNN)
- **label:** Ingest
- **label:** Idempotency
```rust
// store.query() is declared idempotent in the SDK — it's a
// read-with-body and the seed has no per-request side effects. The
// SDK retries it on 5xx / network errors automatically.
//
// store.ingest() is NOT idempotent: an ingest produces a witness
// chain entry, so retrying changes server state. The SDK never
// auto-retries non-idempotent POSTs; if you've designed your batch
// to be safe to retry (e.g. content-hashed IDs), opt in via
// CallOptions.
use cognitum_one::seed::CallOptions;

let opts = CallOptions::new().retries(0);  // explicit no-retry
client.store().ingest_with(batch, opts).await?;
```

- Seed · Witness / Custody
- Both endpoints are allowlisted reads — no pairing required.
- **label:** Witness chain
```rust
// The wire shape changes per firmware (depth/epoch/head_hash on v0.20.x);
// the SDK exposes a forward-compat catch-all via .extras instead of
// baking field names that may churn.
let chain = client.witness().chain().await?;
for (key, value) in &chain.extras.0 {
    println!("{key} = {value}");
}
```

- **label:** Custody epoch
```rust
let e = client.custody().epoch().await?;
println!("custody epoch = {}", e.epoch);
```

- Seed · OTA
- **label:** Read config
```rust
let cfg = client.ota().config().await?;
println!("OTA enabled = {} ({}, every {}s)",
         cfg.enabled, cfg.channel, cfg.check_interval_secs);
```

- **label:** Check now
```rust
// v0.20.0+. Requires pairing token. Repeat-safe — the seed dedupes
// internally — so the SDK marks it idempotent and may auto-retry on 5xx.
let r = client.ota().check_now().await?;
println!("triggered = {}", r.triggered);
println!("message   = {}", r.message);
println!("channel   = {}", r.channel);
```

- Seed · Mesh
- Phase 2 observability surface — four allowlisted reads on v0.20.0+. All four shapes carry a
- #[serde(flatten)] extras
- sink so newer firmwares don't break the SDK.
- **label:** Status
```rust
let m = client.mesh().status().await?;
println!("ap_active={}, auto_mesh={}, peer_count={}",
         m.ap_active, m.auto_mesh, m.peer_count);
```

- **label:** Peers
```rust
let p = client.mesh().peers().await?;
println!("count={}, discovery={}", p.count, p.discovery_active);
for raw in &p.peers {
    println!("  {raw}");   // shape free-form on the wire today
}
```

- **label:** Swarm + cluster
```rust
let s = client.mesh().swarm_status().await?;
println!("swarm: epoch={} peers={} vectors={} uptime={}s",
         s.epoch, s.peer_count, s.total_vectors, s.uptime_secs);

let c = client.mesh().cluster_health().await?;
println!("cluster_enabled={}, auto_sync={}s, last_attempt={}",
         c.cluster_enabled, c.auto_sync_interval_secs, c.last_sync_attempt);
```

- Discovery providers
- Pluggable peer discovery via the
- Discovery
- trait. Pass a provider via
- .discovery(...)
- instead of (or alongside)
- .endpoints(...)
- ; the builder calls
- discover()
- at construction, and
- SeedClient::rediscover()
- re-runs it. Three providers ship today.
- **label:** Explicit
- **label:** mDNS
```rust
// Requires --features seed,mdns
#[cfg(feature = "mdns")]
{
    use cognitum_one::seed::{MdnsDiscovery, SeedClient, SeedTls};
    use std::time::Duration;

    let discovery = MdnsDiscovery::builder()
        .service_type("_cognitum._tcp.local.")
        .browse_duration(Duration::from_secs(2))
        .build();

    let client = SeedClient::builder()
        .discovery(discovery)
        .tls(SeedTls::System)         // fp= pins from TXT records strict-checked
        .build()?;
}
```

- **label:** Tailscale
```rust
// Always available — only depends on std::process::Command.
// Shells out to `tailscale status --json` and walks Peer{}.
use cognitum_one::seed::{SeedClient, SeedTls, TailscaleDiscovery};

let discovery = TailscaleDiscovery::new()
    .with_prefix("cognitum-")        // default
    .with_port(8443);                // default

let client = SeedClient::builder()
    .discovery(discovery)
    .tls(SeedTls::System)
    .build()?;

// Predicates (kept-or-dropped) — useful when your tailnet has
// non-cognitum hosts whose names happen to match the prefix.
let custom = TailscaleDiscovery::new()
    .with_predicate(|p| {
        p.online.unwrap_or(false)
            && p.host_name.as_deref().is_some_and(|h| h.starts_with("seed-"))
    });
```

- **label:** Custom provider
- **label:** Rediscover
```rust
// Re-run the configured Discovery provider. New peers join the
// PeerSet in Healthy state; peers no longer in the discovered list
// are dropped. TokenBook entries for dropped peers are KEPT — a
// transient discovery flap won't lose pairings. Session pins
// survive if the pinned URL is still in the new list.
client.rediscover().await?;

// Without a Discovery provider configured, rediscover() resets
// every existing peer to Healthy and clears latency EMAs / last_used_at.
// No network I/O.
```

- Tokens (redaction-safe)
- Pairing tokens are wrapped in
- SecretString
- . The custom
- Debug
- impl prints
- SecretString(<redacted, N bytes>)
- ; the underlying buffer is best-effort zeroed on
- Drop
- . Use
- .as_str()
- only at the request boundary.
- **label:** SecretString
- **label:** InMemoryTokenBook
- **label:** Custom TokenBook (keychain)
- Errors
- A single
- Error
- enum (
- cognitum_one::Error
- ) captures every failure shape. Variants are stable; the seed module encodes additional metadata (auth reason, validation prefix, etc.) into the existing
- String
- payloads via documented prefixes (
- not_paired:
- trust_score_blocked:
- unsupported:
- tls_pin:
- ).
- Variant
- When
- 401 / 403. Seed module prefixes with a reason: invalid_credentials, not_paired, pairing_window_closed, lockdown_mtls_required, trust_score_blocked.
- 429. retry_after_ms is parsed from Retry-After header, body retry_after_us, body 'retry after Ns', or ADR-0005 equal-jitter fallback. Use err.retry_after() for a Duration.
- 400 / 422 / 405. Also fired client-side for bad config. Seed module prefixes: 'config:', 'unsupported:', 'tls_pin:', 'not_implemented:'.
- 404. Seed module includes the request path in the message.
- Catch-all for unmapped HTTP statuses (incl. 503 Service Unavailable). For seed transport: code=0 + message='seed: …' on transport-exhausted / lock-poisoned paths.
- Underlying transport — DNS failure, connect refused, TLS handshake. Auto-converted via #[from].
- Response wasn't valid JSON or didn't deserialize into the expected shape. Auto-converted via #[from].
- **label:** Match
- **label:** Seed prefix detection
- **label:** Retry-After helper
- Cargo features
- Feature
- Default
- Effect
- rustls TLS via reqwest/rustls-tls. Rust-native, no OpenSSL dependency.
- Use the platform's TLS stack instead of rustls (SChannel on Windows, SecureTransport on macOS, OpenSSL on Linux). Pair with default-features = false.
- Enables the cognitum_one::seed module — SeedClient, mesh routing, TLS pinning, CallOptions, Discovery trait, TokenBook, SeedSession, SecretString. Pulls in url for endpoint parsing.
- mDNS / DNS-SD discovery via mdns-sd (one-shot _cognitum._tcp.local. browse). Implies seed.
- SSE streaming via eventsource-stream for the seed delta-stream endpoint. Implies seed.
- reqwest's blocking client (no tokio runtime needed for cloud calls).
- Opt-in integration tests that hit a real seed at $SEED_URL. Implies seed. CI-only.
- The Tailscale discovery provider has
- no
- feature flag — it only depends on
- std::process::Command
- and
- tokio::task::spawn_blocking
- , both unconditionally available under
- --features seed
- . On platforms without a
- tailscale
- binary on PATH, calls return
- Error::Validation
- Related
- **to:** /sdks/javascript
- JavaScript SDK
- — same surface, Node.js / TypeScript, mDNS / USB / LAN discovery.
- **to:** /sdks/python
- Python SDK
- — sync + async with the same shape.
- **to:** /sdks/claude-code
- Claude Code plugins
- — marketplace plugins for cloud + seed.
- **to:** /api
- REST API reference
- — underlying HTTP surface.
- **href:** https://crates.io/crates/cognitum-one
- crates.io/crates/cognitum-one
- **href:** https://docs.rs/cognitum-one
- docs.rs/cognitum-one


## Appendix N — /sdks/claude-code (verbatim strings, every code sample)

Source: https://cognitum.one/sdks/claude-code

> Verbatim strings extracted from the page's JavaScript chunk (`SdkClaudeCodePage-CeY8-1HH.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Status
- **label:** Install marketplace
- **label:** cognitum-mcp (cloud)
- **label:** cognitum-seed (device)
- **label:** cog-dev (workflow)
- **label:** Cog plugins (103)
- **label:** Per-cog usage
- **label:** RuView mode matrix
- **label:** Manual install
- **label:** Related
- **tool:** health_check
- **purpose:** Liveness probe
- **tool:** catalog_browse
- **purpose:** Browse Cognitum Seed product catalog
- **tool:** lead_subscribe
- **purpose:** Subscribe an email to the notify-me / waitlist
- **tool:** order_status
- **purpose:** Look up order status by email
- **tool:** contact_send
- **purpose:** Send a contact-form message
- **tool:** security_verify
- **purpose:** Run a security check on an input
- **tool:** fleet_status
- **purpose:** Read fleet device status
- **tool:** docs_search
- **purpose:** Search Cognitum docs
**cmd:**

```
/seed-pair
```

- **desc:** Pair Claude Code with a Seed (USB or LAN). Stores the bearer token.
**cmd:**

```
/seed-status
```

- **desc:** Live device status — firmware, slot, RVF stats, paired flag, mesh state.
**cmd:**

```
/seed-wifi
```

- **desc:** Configure WiFi on the seed (SSID, password, country, scan).
**cmd:**

```
/seed-ota
```

- **desc:** Check / apply firmware updates from the OTA channel.
**cmd:**

```
/seed-thermal
```

- **desc:** Inspect + tune the thermal governor (DVFS profile).
**cmd:**

```
/seed-store
```

- **desc:** RVF store ops — query, ingest, snapshot, witness chain inspect.
**cmd:**

```
/seed-snapshot
```

- **desc:** Pull a sensor snapshot frame from the live stream.
**cmd:**

```
/seed-cluster
```

- **desc:** Mesh cluster view — peers, swarm health, replication lag.
**cmd:**

```
/cog-new
```

- **desc:** Scaffold a new cog crate from a template (cog.toml + Cargo.toml + main.rs).
**cmd:**

```
/cog-test
```

- **desc:** Run a cog's --once mode against a paired seed and validate the JSON output.
**cmd:**

```
/cog-deploy
```

- **desc:** Cross-compile a cog to armhf via Docker, push to GCS, register in app-registry.json.
**cmd:**

```
/cog-trace
```

- **desc:** Tail a cog's stdout/stderr from the seed in real time.
**cmd:**

```
/cog-config
```

- **desc:** Read or update a cog's config knobs (interval, thresholds, --ruview-mode).
- **cat:** Health
- **examples:** sleep-apnea
- cardiac-arrhythmia
- fall-detect
- baby-cry
- snore-monitor
- cough-detect
- **cat:** Security
- **examples:** intrusion
- weapon-detect
- glass-break
- gunshot-detect
- prompt-shield
- perimeter-breach
- **cat:** AI / ML
- **examples:** flash-attention
- micro-hnsw
- rag-local
- ewc-lifelong
- federated-learning
- time-series-forecast
- **cat:** Research
- **examples:** quantum-coherence
- time-crystal
- hyperbolic-space
- sparse-recovery
- optimal-transport
- temporal-logic
- **cat:** Building
- **examples:** hvac-presence
- lighting-zones
- water-leak
- smoke-fire
- frost-warning
- beehive-monitor
- **cat:** Swarm
- **examples:** swarm-mesh-manager
- swarm-consensus
- swarm-distributed-store
- swarm-witness-federation
- swarm-load-balancer
- **cat:** Retail
- **examples:** customer-flow
- queue-length
- dwell-heatmap
- package-detect
- parking-occupancy
- **cat:** Industrial
- **examples:** clean-room
- confined-space
- forklift-proximity
- ppe-compliance
- slip-fall-zone
- predictive-maintenance
- **cat:** Developer
- **examples:** adversarial
- anomaly-attractor
- anomaly-detect
- audit-logger
- behavioral-profiler
- **cat:** Signal
- **examples:** breathing-sync
- dream-stage
- gesture
- music-conductor
- sound-classifier
- fall-detect
- gunshot-detect
- slip-fall-zone
- smoke-fire
- snore-monitor
- glass-break
- package-detect
- ppe-compliance
- parking-occupancy
- **headline:** Cognitum Claude Code plugins
- **description:** The local Cognitum marketplace manifest contains 106 Claude Code plugin entries. Marketplace fetch, install, and runtime validation are pending.
- **url:** https://cognitum.one/sdks/claude-code
- Claude Code plugins · local 106-entry manifest | Cognitum
- **content:** The local Cognitum marketplace manifest contains 106 plugin entries: 3 platform entries plus 103 cog entries. Live fetch/install validation is pending.
- **href:** https://cognitum.one/sdks/claude-code
- **content:** website
- **content:** https://cognitum.one/sdks/claude-code
- **content:** Claude Code plugins · local 106-entry manifest
- **content:** Local marketplace contract: 3 platform entries plus 103 cog entries. Staging/live install validation pending.
- **content:** Cognitum · Claude Code marketplace
- **content:** 106 Claude Code plugins for Cognitum: 3 platform + 103 cogs across 10 verticals.
- **title:** Claude Code plugins
- claude-code
- cognitum-mcp
- cognitum-seed
- cog-dev
- 103 cog plugins
- Local manifest · 106 entries
- Claude Code plugins
- The local Cognitum marketplace manifest contains
- 106 Claude Code entries
- three platform plugins (
- cognitum-mcp
- for cloud,
- cognitum-seed
- for paired devices,
- cog-dev
- for cog authoring) plus
- one plugin per cog
- — 103 cogs across health, security, building, retail, industrial, agriculture, AI/ML, swarm, research, and signal categories. Add the marketplace once; pick the plugins relevant to your deployment.
- **localEvidence:** public/marketplace.json contains 106 entries: three platform plugins and 103 cog entries, and the bounded website MCP vocabulary contains eight end-user tools.
- **pendingEvidence:** Fetch the staged manifest and perform clean Claude Code marketplace installs before describing the entries as live. Any deploy command remains subject to release evidence and scoped operator approval.
- **title:** Claude Code marketplace status
- Status
- Local manifest snapshot:
- public/marketplace.json
- declares 106 entries. The intended public manifest URL is
- **href:** https://cognitum.one/marketplace.json
- cognitum.one/marketplace.json
- . This review did not validate a staged or live marketplace fetch/install. Source is referenced at
- **href:** https://github.com/cognitum-one/cognitum-claude-plugin
- cognitum-one/cognitum-claude-plugin
- . Cog binary hosting is a separate release/deployment concern and is not asserted by this page.
- Install marketplace
- Add the marketplace once, then install the plugins you want.
- **label:** Inside Claude Code
```bash
# Add the Cognitum marketplace (one-time)
/plugin marketplace add https://cognitum.one/marketplace.json

# 3 platform plugins
/plugin install cognitum-mcp     # cloud MCP server (8 tools)
/plugin install cognitum-seed    # paired-seed device plugin (114 tools, 8 commands)
/plugin install cog-dev          # cog development workflow (5 commands, 5 skills, 4 agents)

# Any cog plugin (one slash command per cog)
/plugin install cog-fall-detect
/plugin install cog-baby-cry
/plugin install cog-glass-break
# ... 103 cog plugins available
```

- **label:** List installed
```bash
/plugin list

# Examples:
#   cognitum-mcp        v1.0.0   tools  Cognitum cloud MCP server
#   cognitum-seed       v0.1.0   tools  Paired seed device plugin
#   cog-dev             v0.1.0   tools  Cog development workflow
#   cog-fall-detect     v1.0.0   health Cognitum cog: Fall Detection
#   cog-baby-cry        v1.0.0   health Cognitum cog: Baby Cry Detection
```

- **label:** Browse the manifest
```bash
# Intended public manifest URL; staging/live validation pending
curl -s https://cognitum.one/marketplace.json | jq '.plugins[].name' | head -20

# Filter by category
curl -s https://cognitum.one/marketplace.json | jq '.plugins[] | select(.category=="health") | .name'

# Count
curl -s https://cognitum.one/marketplace.json | jq '.plugins | length'   # → 106
```

- cognitum-mcp (cloud)
- Adds an MCP server named
- cognitum
- that connects to
- https://api.cognitum.one/v1/mcp/sse
- (SSE transport). Exposes 8 tools — no slash commands.
- Tool
- Purpose
- **label:** Use in Claude
```text
# After install, ask Claude to use the cognitum tools:
> Use the cognitum mcp server to look up the catalog and tell me what's in stock.
> Use cognitum_mcp:lead_subscribe to add me@example.com to the waitlist.
> Use cognitum_mcp:fleet_status to check whether any of my seeds are offline.
```

- cognitum-seed (device)
- Talks to a local Seed at
- https://169.254.42.1:8443
- (LAN/HTTPS+bearer) or
- http://169.254.42.1
- (USB-C link-local, no auth). Ships
- 114 MCP tools
- 8 slash commands
- , a guided installer agent, and a troubleshooting skill.
- Slash commands
- Command
- What it does
- cog-dev (workflow)
- For developers authoring or testing cogs. Adds 5 slash commands, 5 skills (covering quickstart, development, testing, deployment, operations), and 4 subagents (architect, tester, deployer, ops). Wires a Claude Code session to a paired seed's
- /mcp
- endpoint so cogs can be authored against live device state.
- Command
- What it does
- Cog plugins (103 cogs across 10 categories)
- Each cog has a corresponding Claude Code plugin. Installing
- cog-<cog-id>
- gives you a slash command
- /<cog-id>
- that wraps the seed's cog management endpoints (install, start, console, stop, logs). The cog itself runs natively as an armhf binary on the paired seed, not in your Claude Code session.
- cogs
- Full list at
- **href:** https://github.com/cognitum-one/cognitum-claude-plugin/tree/main/plugins
- cognitum-claude-plugin/plugins/
- or via
- curl https://cognitum.one/marketplace.json | jq '.plugins[].name'
- Per-cog plugin usage
- Each
- cog-<id>
- plugin exposes one slash command. The flag pattern is uniform across all 103 cogs:
- **label:** Slash command
```bash
# Default — install the cog if needed, start it on the paired seed, tail recent logs
/<cog-id>

# One-shot via /console with --once
/<cog-id> --once

# Pass arbitrary args (interval, thresholds, --ruview-mode, etc.)
/<cog-id> --console "--ruview-mode --interval 5"

# Stop the cog on the seed
/<cog-id> --stop

# Tail recent stdout/stderr from the seed
/<cog-id> --logs
```

- **label:** Examples
```bash
# Health monitoring
/cog-fall-detect              # install + start, tail logs
/cog-cough-detect --once      # one-shot console run

# Security
/cog-glass-break --console "--bang-z 4.5 --shatter-window-ms 600"
/cog-gunshot-detect --console "--ruview-mode --peak-threshold 0.9"

# Building / industrial
/cog-water-leak --console "--persistence 600"
/cog-predictive-maintenance   # 5min baseline phase first, then ongoing FFT severity score
/cog-smoke-fire --console "--ruview-mode"

# Retail / parking
/cog-parking-occupancy --console "--zones 6"
/cog-package-detect           # requires CSI input from ESP32 ruview firmware
```

- **label:** What runs where
```text
Claude Code session
  ▼  user: /cog-fall-detect
  ▼
Plugin slash command (.md body)
  ▼  Claude reads the markdown body
  ▼  → Bash: curl http://169.254.42.1/api/v1/apps/install -d '{"id":"fall-detect"}'
  ▼  → Bash: curl http://169.254.42.1/api/v1/apps/fall-detect/start
  ▼  → Bash: curl http://169.254.42.1/api/v1/apps/fall-detect/logs
  ▼
Seed agent (Pi-class device, firmware 0.21.x)
  ▼  Downloads cog-fall-detect-arm from gs://cognitum-apps/cogs/arm/
  ▼  Spawns the binary with config-derived argv
  ▼
Cog process on the seed
  ▼  Reads ESP32 sensor stream via cog-sensor-sources
  ▼  Runs detection state machine
  ▼  Writes JSON to output.log + ingests vector to RuVector store
```

- RuView mode matrix
- A subset of cogs honor the ESP32 WiFi-CSI feature stream provided by
- **href:** https://github.com/ruvnet/RuView
- ruvnet/RuView
- Optional
- --ruview-mode
- Without the flag the cog runs on raw amplitudes; with the flag CSI features (head-height proxy, motion-drop, cautious gait) reinforce the detector.
- Required (refuses without CSI)
- Cog uses CSI subcarrier shifts as the primary signal; bare amplitude is insufficient.
- None
- Every other cog (audio, vibration, temperature) ignores CSI specifics and uses the raw feature stream amplitudes.
- Full per-cog matrix in
- **href:** https://github.com/cognitum-one/cogs/blob/main/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md
- cogs/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md
- Manual install (no plugin)
- If you'd rather skip the marketplace, you can:
- **label:** MCP server only
```bash
# Register the cloud MCP server directly
claude mcp add cognitum --transport sse https://api.cognitum.one/v1/mcp/sse
```

- **label:** Local plugin dir
```bash
# Clone and load any cog plugin from a local checkout
git clone https://github.com/cognitum-one/cognitum-claude-plugin
claude --plugin-dir cognitum-claude-plugin/plugins/fall-detect

# Multiple plugins simultaneously
claude \
  --plugin-dir cognitum-claude-plugin/plugins/fall-detect \
  --plugin-dir cognitum-claude-plugin/plugins/cough-detect \
  --plugin-dir cognitum-claude-plugin/plugins/smoke-fire
```

- **label:** Direct seed REST
```bash
# Skip Claude Code entirely — call the seed directly
curl -X POST http://169.254.42.1/api/v1/apps/install \
  -H 'Content-Type: application/json' \
  -d '{"id":"fall-detect"}'

curl -X POST http://169.254.42.1/api/v1/apps/fall-detect/start

curl http://169.254.42.1/api/v1/apps/fall-detect/logs?lines=10
```

- Related
- **href:** https://github.com/cognitum-one/cognitum-claude-plugin
- cognitum-one/cognitum-claude-plugin
- — plugin source: 3 platform plugins + 103 cog plugins under
- plugins/
- **href:** https://github.com/cognitum-one/cogs
- cognitum-one/cogs
- — Rust source for all 103 cogs and per-cog ADRs.
- **href:** https://cognitum.one/marketplace.json
- cognitum.one/marketplace.json
- — intended public URL for the local 106-entry manifest; live validation pending.
- **to:** /sdks/javascript
- JavaScript SDK
- **to:** /sdks/python
- Python SDK
- **to:** /sdks/rust
- Rust SDK
- **to:** /developers
- Developer portal
- with deeper docs on RVF, OTA, mesh, witness chain.


## Appendix O — "Agentic platform · v0.3" SDK section shared by the SDK pages (verbatim)

Source: https://cognitum.one/sdks/* (component AgenticSdkSection)

> Verbatim strings extracted from the page's JavaScript chunk (`AgenticSdkSection-Cxwa9SX4.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** TypeScript
```typescript
import { StaticApiKeyCredentialProvider } from "@cognitum-one/sdk/agentic";
import { MetaLlmClient } from "@cognitum-one/sdk/meta-llm";

const baseUrl = "https://api.cognitum.one";
const credentials = new StaticApiKeyCredentialProvider({
  product: "meta-llm",
  normalizedOrigin: baseUrl,
  audience: baseUrl,
  // Reads COGNITUM_API_KEY when apiKey is omitted.
});

const llm = new MetaLlmClient({ baseUrl, credentialProvider: credentials });
const result = await llm.chat.completions({
  model: "cognitum-auto",
  messages: [{ role: "user", content: "Explain this trace." }],
});
console.log(result.data.choices[0]?.message.content);
```

- **label:** Python
```python
from cognitum.agentic import StaticApiKeyCredentialProvider
from cognitum.meta_llm import MetaLlmClient, MetaLlmClientConfig
from cognitum.meta_llm.types import ChatCompletionRequest, ChatMessage

base_url = "https://api.cognitum.one"
credentials = StaticApiKeyCredentialProvider(
    product="meta-llm",
    normalized_origin=base_url,
    audience=base_url,
)  # Reads COGNITUM_API_KEY when api_key is omitted.

llm = MetaLlmClient(MetaLlmClientConfig(
    base_url=base_url,
    credential_provider=credentials,
))
result = await llm.chat.completions(ChatCompletionRequest(
    model="cognitum-auto",
    messages=[ChatMessage(role="user", content="Explain this trace.")],
))
```

- **label:** Rust
- **name:** Meta-LLM
- **state:** Source implemented · staging pending
- **detail:** The v0.3 source implements six serving protocols, streaming, routing controls, receipts, and account usage. The gateway does not currently expose the client's whoami route.
- **name:** Meta-Proxy
- **state:** Local source implemented
- **detail:** Local-sidecar status and Chat Completions forwarding/streaming with consent, origin, redirect, and browser guards. A running sidecar is a separate prerequisite.
- **name:** HarnessaaS
- **state:** Source implemented · service pending
- **detail:** The source implements health, solve, and lineage against an explicit service origin. Async jobs, approvals, artifacts, and webhooks are not implemented.
- **name:** MetaHarness
- **state:** Contract preview
- **detail:** Typed repository/scaffold contracts intentionally fail closed until the verified local bridge and process sandbox ship.
- **name:** Agentic core
- **state:** Source contract
- **detail:** Credentials, scope preflight, budgets, typed errors, W3C trace context, diagnostics, redaction, telemetry contracts, and receipt verification.
- Agentic platform · v0.3
- The v0.3 source adds independent clients for Meta-LLM, Meta-Proxy, MetaHarness, and HarnessaaS on a shared, fail-closed agentic contract. Import only the product namespace you need; product clients do not silently compose one another or broaden credential authority. Package presence does not prove a reachable or authorized runtime.
- Batches, pods, benchmarks, Brain, vectors, collaboration, guidance, and flywheel have locally traceable REST operations in the 60-operation API intersection, but no typed v0.3 resource clients. Staging/live validation remains pending; do not infer a method or deployed capability from the package namespace.


## Appendix P — /api (cloud API reference page) (verbatim strings)

Source: https://cognitum.one/api

> In this chunk the first field of each endpoint is its HTTP method; `${t}` was resolved to `https://api.cognitum.one`. Verbatim strings extracted from the page's JavaScript chunk (`PublicApiPage-BTk33-5i.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://api.cognitum.one
- **operation:** GET /v1/spaces
- **reason:** The gateway points to spacesApi, but no local handler or Functions export exists.
- **operation:** POST /v1/pods/{id}/cancel
- **reason:** The gateway and OpenAPI declare it, but the local Meta-LLM server has no cancel route.
- **operation:** GET /v1/collab/threads
- **reason:** The gateway and OpenAPI declare a list operation, but the local Meta-LLM server only mounts create, post-item, and get-by-id routes.
- **operation:** POST /v1/seed/heartbeat
- **reason:** No matching local Functions handler or export exists.
- **operation:** GET /v1/seed/check
- **reason:** The deployment manifest names seedCheckUpdate, but no matching local Functions handler or export exists.
- **operation:** GET /v1/seed/firmware/{version}
- **reason:** The deployment manifest names seedDownloadFirmware, but no matching local Functions handler or export exists.
- **operation:** POST /v1/seed/event
- **reason:** No matching local Functions handler or export exists.
- **operation:** POST /v1/seed/analytics
- **reason:** No matching local Functions handler or export exists.
- **category:** System
- **description:** Health and machine-readable spec discovery
- **method:** GET
- **path:** /v1/health
- **description:** Service health and the endpoint manifest.
- **auth:** none
**responseExample:**

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2026-07-06T12:00:00Z"
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/health
```

- **method:** GET
- **path:** /v1/openapi
- **description:** The gateway-local OpenAPI 3.1 declaration. It currently includes eight operations withheld from this traceable intersection.
- **auth:** none
**responseExample:**

```json
{
  "openapi": "3.1.0",
  "servers": [{ "url": "https://api.cognitum.one/v1" }],
  "paths": { "...": {} }
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/openapi
```

- **category:** Commerce
- **description:** Catalog, key verification, payments, and order lookup
- **method:** GET
- **path:** /v1/catalog
- **description:** Public product catalog.
- **auth:** none
**responseExample:**

```json
{
  "products": [{ "id": "seed-v1", "name": "Cognitum Seed", "priceCents": 25700, "currency": "USD", "available": true }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/catalog
```

- **method:** GET
- **path:** /v1/verify
- **description:** Verify that an API key is valid. Read-only — returns the prefix and granted permissions.
- **auth:** api-key
**responseExample:**

```json
{
  "valid": true,
  "prefix": "cog_a1b2c3d4",
  "permissions": ["read:catalog", "read:orders"]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/verify \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** POST
- **path:** /v1/payment
- **description:** Create a Stripe PaymentIntent for a Seed order (server-enforced price). Needs payments:create.
- **auth:** api-key
**requestBody:**

```json
{
  "email": "user@example.com",
  "quantity": 1
}
```

**responseExample:**

```json
{
  "orderId": "ord_abc123",
  "clientSecret": "pi_..._secret_...",
  "amount": 25700,
  "currency": "usd"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/payment \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","quantity":1}'
```

- **method:** GET
- **path:** /v1/orders/{orderId}
- **description:** Look up a single order by ID. Needs read:orders.
- **auth:** api-key
**responseExample:**

```json
{
  "id": "ord_abc123",
  "status": "confirmed",
  "product": "cognitum_seed",
  "quantity": 1
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/orders/ord_abc123 \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Account & API Keys
- **description:** Signed-in user entitlement and self-service key lifecycle. These routes use a Firebase ID token, not a cog_ key.
- **method:** GET
- **path:** /v1/entitlement
- **description:** Resolve the signed-in user's plan, entitlements, and owned key summary.
- **auth:** bearer
**responseExample:**

```json
{
  "plan": "free",
  "keys": []
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/entitlement \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN"
```

- **method:** GET
- **path:** /v1/me/keys
- **description:** List the signed-in user's API keys. Only non-secret prefixes and metadata are returned.
- **auth:** bearer
**responseExample:**

```json
{
  "keys": [{ "id": "key_123", "prefix": "cog_abcd", "active": true }],
  "canGenerate": true
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/me/keys \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN"
```

- **method:** POST
- **path:** /v1/me/keys
- **description:** Mint a new tenant-scoped cog_ key. The plaintext value is returned once.
- **auth:** bearer
**requestBody:**

```json
{
  "name": "local-development"
}
```

**responseExample:**

```json
{
  "id": "key_123",
  "key": "cog_...",
  "prefix": "cog_abcd",
  "name": "local-development"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/me/keys \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"local-development"}'
```

- **method:** PUT
- **path:** /v1/me/keys/{id}
- **description:** Rename, enable/disable, or add the current plan's allowed scopes to an owned key.
- **auth:** bearer
**requestBody:**

```json
{
  "name": "production",
  "active": true,
  "refreshScopes": true
}
```

**responseExample:**

```json
{
  "id": "key_123",
  "name": "production",
  "active": true
}
```

**curlExample:**

```bash
curl -X PUT https://api.cognitum.one/v1/me/keys/key_123 \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"production","active":true,"refreshScopes":true}'
```

- **method:** DELETE
- **path:** /v1/me/keys/{id}
- **description:** Permanently revoke and delete one of the signed-in user's own keys.
- **auth:** bearer
**responseExample:**

```json
{
  "id": "key_123",
  "deleted": true
}
```

**curlExample:**

```bash
curl -X DELETE https://api.cognitum.one/v1/me/keys/key_123 \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN"
```

- **category:** Leads
- **description:** Waitlist and notification signups
- **method:** POST
- **path:** /v1/leads
- **description:** Subscribe an email to product notifications.
- **auth:** none
**requestBody:**

```json
{
  "email": "user@example.com",
  "product": "cognitum_seed"
}
```

**responseExample:**

```json
{
  "success": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/leads \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","product":"cognitum_seed"}'
```

- **category:** MCP
- **description:** Model Context Protocol — tool catalog + JSON-RPC over SSE
- **method:** GET
- **path:** /v1/mcp/tools
- **description:** List all MCP tools with their input schemas.
- **auth:** none
**responseExample:**

```json
{
  "tools": [{ "name": "catalog_browse", "inputSchema": { "type": "object" } }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/mcp/tools
```

- **method:** GET
- **path:** /v1/mcp/sse
- **description:** Connect via Server-Sent Events for real-time MCP (heartbeats + tool results).
- **auth:** api-key
**responseExample:**

```
event: message
data: {"type":"heartbeat"}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/mcp/sse \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Seed Devices (OTA)
- **description:** The locally traceable activation route. Five additional OTA declarations are withheld until their handlers exist locally.
- **method:** POST
- **path:** /v1/seed/register
- **description:** Activate a Seed for the signed-in Google account that owns a confirmed reservation.
- **auth:** bearer
**requestBody:**

```json
{
  "deviceId": "seed-001",
  "devicePublicKey": "base64-public-key"
}
```

**responseExample:**

```json
{
  "ok": true,
  "deviceId": "seed-001",
  "reservationId": "reservation_123",
  "linkedGoogleUid": "firebase-uid"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/seed/register \
  -H "Authorization: Bearer $FIREBASE_ID_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"deviceId":"seed-001","devicePublicKey":"base64-public-key"}'
```

- **category:** AI Inference
- **description:** OpenAI/Anthropic-compatible inference — tiered + metered. Authenticate with a cog_ key in X-API-Key. Streams via SSE when stream=true.
- **method:** GET
- **path:** /v1/models
- **description:** List the served Cognitum model tiers.
- **auth:** api-key
**responseExample:**

```json
{
  "object": "list",
  "data": [{ "id": "cognitum-auto", "object": "model" }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/models \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** POST
- **path:** /v1/chat/completions
- **description:** OpenAI-compatible Chat Completions.
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-auto",
  "messages": [{ "role": "user", "content": "Hello" }]
}
```

**responseExample:**

```json
{
  "id": "chatcmpl-1",
  "choices": [{ "message": { "role": "assistant", "content": "Hi!" } }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/chat/completions \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-auto","messages":[{"role":"user","content":"Hello"}]}'
```

- **method:** POST
- **path:** /v1/completions
- **description:** OpenAI-compatible legacy Completions.
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-auto",
  "prompt": "Once upon a time"
}
```

**responseExample:**

```json
{
  "id": "cmpl-1",
  "choices": [{ "text": "..." }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/completions \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-auto","prompt":"Once upon a time"}'
```

- **method:** POST
- **path:** /v1/messages
- **description:** Anthropic-compatible Messages API.
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-auto",
  "max_tokens": 256,
  "messages": [{ "role": "user", "content": "Hello" }]
}
```

**responseExample:**

```json
{
  "id": "msg_1",
  "role": "assistant",
  "content": [{ "type": "text", "text": "Hi!" }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/messages \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-auto","max_tokens":256,"messages":[{"role":"user","content":"Hello"}]}'
```

- **method:** POST
- **path:** /v1/messages/count_tokens
- **description:** Anthropic-compatible token counting.
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-auto",
  "messages": [{ "role": "user", "content": "Hello" }]
}
```

**responseExample:**

```json
{
  "input_tokens": 8
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/messages/count_tokens \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-auto","messages":[{"role":"user","content":"Hello"}]}'
```

- **method:** POST
- **path:** /v1/responses
- **description:** OpenAI-compatible Responses API.
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-auto",
  "input": "Hello"
}
```

**responseExample:**

```json
{
  "id": "resp_1",
  "output": [{ "type": "message" }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/responses \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-auto","input":"Hello"}'
```

- **method:** POST
- **path:** /v1/embeddings
- **description:** Managed self-hosted embeddings (ADR-218).
- **auth:** api-key
**requestBody:**

```json
{
  "model": "cognitum-embed",
  "input": "The quick brown fox"
}
```

**responseExample:**

```json
{
  "object": "list",
  "data": [{ "object": "embedding", "embedding": [0.01, -0.02] }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/embeddings \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"model":"cognitum-embed","input":"The quick brown fox"}'
```

- **method:** POST
- **path:** /v1/guidance
- **description:** Optimization advisory agent (modes: explain | recommend | operate).
- **auth:** api-key
**requestBody:**

```json
{
  "mode": "recommend",
  "context": { "goal": "reduce latency" }
}
```

**responseExample:**

```json
{
  "recommendations": ["..."]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/guidance \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"mode":"recommend","context":{"goal":"reduce latency"}}'
```

- **method:** POST
- **path:** /v1/guidance/proposals/{id}/approve
- **description:** Record an approval or rejection receipt for a signed guidance proposal.
- **auth:** api-key
**requestBody:**

```json
{
  "decision": "approve",
  "note": "Reviewed by platform owner"
}
```

**responseExample:**

```json
{
  "recorded": true,
  "proposalId": "proposal_123"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/guidance/proposals/proposal_123/approve \
  -H "X-API-Key: $COGNITUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"decision":"approve","note":"Reviewed by platform owner"}'
```

- **method:** GET
- **path:** /v1/usage
- **description:** Per-tenant usage, cost, and tier-mix analytics.
- **auth:** api-key
**responseExample:**

```json
{
  "totalTokens": 123456,
  "costUsd": 1.23,
  "tierMix": { "low": 0.7, "high": 0.3 }
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/usage \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Batch
- **description:** Asynchronous batch jobs
- **method:** POST
- **path:** /v1/batches
- **description:** Submit an async batch job.
- **auth:** api-key
**requestBody:**

```json
{
  "input_file_id": "file_abc",
  "endpoint": "/v1/chat/completions"
}
```

**responseExample:**

```json
{
  "id": "batch_1",
  "status": "queued"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/batches \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"input_file_id":"file_abc","endpoint":"/v1/chat/completions"}'
```

- **method:** GET
- **path:** /v1/batches/{id}
- **description:** Poll an async batch job status.
- **auth:** api-key
**responseExample:**

```json
{
  "id": "batch_1",
  "status": "completed"
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/batches/batch_1 \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** GET
- **path:** /v1/batches/{id}/output
- **description:** Fetch async batch results.
- **auth:** api-key
**responseExample:**

```json
{
  "results": [{ "custom_id": "1", "response": {} }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/batches/batch_1/output \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Collaboration
- **description:** Tenant-scoped threads and real-time collaboration events for people and agents.
- **method:** POST
- **path:** /v1/collab/threads
- **description:** Create a collaboration thread or append the initial item.
- **auth:** api-key
**requestBody:**

```json
{
  "title": "Release review",
  "content": "Review SDK v0.3"
}
```

**responseExample:**

```json
{
  "id": "thread_123"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/collab/threads \
  -H "X-API-Key: $COGNITUM_API_KEY" -H "Content-Type: application/json" \
  -d '{"title":"Release review","content":"Review SDK v0.3"}'
```

- **method:** POST
- **path:** /v1/collab/threads/{id}
- **description:** Post a message, agent result, or proposed action to a thread.
- **auth:** api-key
**requestBody:**

```json
{
  "type": "message",
  "content": "Ready for approval"
}
```

**responseExample:**

```json
{
  "accepted": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/collab/threads/thread_123 \
  -H "X-API-Key: $COGNITUM_API_KEY" -H "Content-Type: application/json" \
  -d '{"type":"message","content":"Ready for approval"}'
```

- **method:** GET
- **path:** /v1/collab/threads/{id}
- **description:** Fetch one tenant collaboration thread and its items.
- **auth:** api-key
**responseExample:**

```json
{
  "id": "thread_123",
  "items": []
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/collab/threads/thread_123 -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** GET
- **path:** /v1/collab/stream
- **description:** Stream tenant collaboration events over Server-Sent Events.
- **auth:** api-key
**responseExample:**

```
event: message
data: {"threadId":"thread_123"}
```

**curlExample:**

```bash
curl -N https://api.cognitum.one/v1/collab/stream -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** POST
- **path:** /v1/collab/community
- **description:** Publish a data-free community collaboration note.
- **auth:** api-key
**requestBody:**

```json
{
  "summary": "Reusable SDK migration pattern"
}
```

**responseExample:**

```json
{
  "published": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/collab/community \
  -H "X-API-Key: $COGNITUM_API_KEY" -H "Content-Type: application/json" \
  -d '{"summary":"Reusable SDK migration pattern"}'
```

- **category:** Managed Vectors
- **description:** Tenant-namespaced vector store (ADR-218)
- **method:** POST
- **path:** /v1/vectors/{namespace}
- **description:** Upsert vectors into a tenant namespace.
- **auth:** api-key
**requestBody:**

```json
{
  "vectors": [{ "id": "v1", "values": [0.1, 0.2], "metadata": {} }]
}
```

**responseExample:**

```json
{
  "upserted": 1
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/vectors/my-namespace \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"vectors":[{"id":"v1","values":[0.1,0.2],"metadata":{}}]}'
```

- **method:** POST
- **path:** /v1/vectors/{namespace}/query
- **description:** Similarity-query a tenant namespace.
- **auth:** api-key
**requestBody:**

```json
{
  "vector": [0.1, 0.2],
  "topK": 5
}
```

**responseExample:**

```json
{
  "matches": [{ "id": "v1", "score": 0.98 }]
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/vectors/my-namespace/query \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"vector":[0.1,0.2],"topK":5}'
```

- **method:** DELETE
- **path:** /v1/vectors/{namespace}/{id}
- **description:** Delete a vector by ID.
- **auth:** api-key
**responseExample:**

```json
{
  "deleted": true
}
```

**curlExample:**

```bash
curl -X DELETE https://api.cognitum.one/v1/vectors/my-namespace/v1 \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Brain Lifecycle
- **description:** Signed, tenant-scoped Brain overlays with shadow evaluation, promotion, rollback, and witness lineage.
- **method:** PUT
- **path:** /v1/brain
- **description:** Upload a signed tenant Brain as a shadow overlay; it never auto-serves.
- **auth:** api-key
**requestBody:**

```json
{
  "brain": {},
  "signature": "..."
}
```

**responseExample:**

```json
{
  "state": "shadow"
}
```

**curlExample:**

```bash
curl -X PUT https://api.cognitum.one/v1/brain \
  -H "X-API-Key: $COGNITUM_API_KEY" -H "Content-Type: application/json" \
  -d @signed-brain.json
```

- **method:** GET
- **path:** /v1/brain/export
- **description:** Export the caller tenant's current tuning as a signed Brain.
- **auth:** api-key
**responseExample:**

```json
{
  "brain": {},
  "signature": "..."
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/brain/export -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** POST
- **path:** /v1/brain/promote
- **description:** Promote a shadow Brain only after it clears the tenant holdout gate.
- **auth:** api-key
**responseExample:**

```json
{
  "state": "promoted"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/brain/promote -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** POST
- **path:** /v1/brain/rollback
- **description:** Roll back immediately to the previous promoted Brain.
- **auth:** api-key
**responseExample:**

```json
{
  "rolledBack": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/brain/rollback -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** GET
- **path:** /v1/brain/lineage
- **description:** Read the tenant Brain witness and audit chain.
- **auth:** api-key
**responseExample:**

```json
{
  "lineage": []
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/brain/lineage -H "X-API-Key: $COGNITUM_API_KEY"
```

- **method:** POST
- **path:** /v1/brain/install
- **description:** Install a signed federated Brain into the caller tenant as shadow.
- **auth:** api-key
**requestBody:**

```json
{
  "artifactUrl": "https://...",
  "signature": "..."
}
```

**responseExample:**

```json
{
  "state": "shadow"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/brain/install \
  -H "X-API-Key: $COGNITUM_API_KEY" -H "Content-Type: application/json" \
  -d @brain-install.json
```

- **category:** Agent Pods (Darwin Loop)
- **description:** Spawn and drive long-running or ephemeral agent pods
- **method:** POST
- **path:** /v1/pods/spawn
- **description:** Spawn a Darwin Loop Engine pod.
- **auth:** api-key
**requestBody:**

```json
{
  "task": "migrate deps",
  "mode": "long_running"
}
```

**responseExample:**

```json
{
  "id": "pod_1",
  "status": "running"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/pods/spawn \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"task":"migrate deps","mode":"long_running"}'
```

- **method:** GET
- **path:** /v1/pods/{id}
- **description:** Poll a pod.
- **auth:** api-key
**responseExample:**

```json
{
  "id": "pod_1",
  "status": "running"
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/pods/pod_1 \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** POST
- **path:** /v1/pods/{id}/run
- **description:** Run an ephemeral pod to completion (SSE).
- **auth:** api-key
**requestBody:**

```json
{
  "input": {}
}
```

**responseExample:**

```json
{
  "id": "pod_1",
  "status": "completed"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/pods/pod_1/run \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"input":{}}'
```

- **method:** POST
- **path:** /v1/pods/{id}/approve
- **description:** Submit a human approval-gate verdict.
- **auth:** api-key
**requestBody:**

```json
{
  "approved": true
}
```

**responseExample:**

```json
{
  "ok": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/pods/pod_1/approve \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"approved":true}'
```

- **method:** POST
- **path:** /v1/pods/{id}/conformance
- **description:** Ingest a QE conformance bundle.
- **auth:** api-key
**requestBody:**

```json
{
  "bundle": {}
}
```

**responseExample:**

```json
{
  "ok": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/pods/pod_1/conformance \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"bundle":{}}'
```

- **category:** Evaluation
- **description:** Agent behavioral benchmarking
- **method:** POST
- **path:** /v1/bench/evaluate
- **description:** AgentiCow behavioral evaluation (SSE).
- **auth:** api-key
**requestBody:**

```json
{
  "suite": "default",
  "candidate": {}
}
```

**responseExample:**

```json
{
  "score": 0.92,
  "passed": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/bench/evaluate \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"suite":"default","candidate":{}}'
```

- **category:** Self-Improvement (Flywheel)
- **description:** Shadow-gated policy + MicroLoRA evolution — never auto-serves; promotion is a frozen, re-executable gate.
- **method:** POST
- **path:** /v1/evolve
- **description:** Run one policy-evolution round (SHADOW).
- **auth:** api-key
**requestBody:**

```json
{
  "seed": "..."
}
```

**responseExample:**

```json
{
  "generation": 12,
  "promoted": false
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/evolve \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"seed":"..."}'
```

- **method:** GET
- **path:** /v1/evolve/lineage
- **description:** The promoted operating-policy lineage (git-for-policies).
- **auth:** api-key
**responseExample:**

```json
{
  "lineage": [{ "gen": 11, "fingerprint": "..." }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/evolve/lineage \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** GET
- **path:** /v1/flywheel/status
- **description:** Flywheel status — generations, verified improvements, gate fingerprint.
- **auth:** api-key
**responseExample:**

```json
{
  "generations": 12,
  "verified": 3,
  "gateFingerprint": "..."
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/flywheel/status \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** POST
- **path:** /v1/flywheel/gate
- **description:** Evaluate the frozen promotion rule over baseline+candidate scores.
- **auth:** api-key
**requestBody:**

```json
{
  "baseline": 0.80,
  "candidate": 0.86
}
```

**responseExample:**

```json
{
  "promote": true
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/flywheel/gate \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"baseline":0.8,"candidate":0.86}'
```

- **method:** POST
- **path:** /v1/microlora/evolve
- **description:** Run one MicroLoRA/SONA adaptation round (SHADOW).
- **auth:** api-key
**requestBody:**

```json
{
  "seed": "..."
}
```

**responseExample:**

```json
{
  "round": 5,
  "promoted": false
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/microlora/evolve \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"seed":"..."}'
```

- **method:** GET
- **path:** /v1/microlora/status
- **description:** MicroLoRA flywheel status (rounds, verdicts, gate fingerprint).
- **auth:** api-key
**responseExample:**

```json
{
  "rounds": 5,
  "gateFingerprint": "..."
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/microlora/status \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** GET
- **path:** /v1/microlora/lineage
- **description:** The promoted MicroLoRA adaptation lineage.
- **auth:** api-key
**responseExample:**

```json
{
  "lineage": [{ "round": 4 }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/microlora/lineage \
  -H "X-API-Key: cog_yourkeyhere"
```

- **category:** Webhooks
- **description:** Signed, data-free delivery subscriptions (Ed25519)
- **method:** POST
- **path:** /v1/webhooks
- **description:** Register a webhook subscription.
- **auth:** api-key
**requestBody:**

```json
{
  "url": "https://you.example.com/hook",
  "events": ["order.confirmed"]
}
```

**responseExample:**

```json
{
  "id": "wh_1"
}
```

**curlExample:**

```bash
curl -X POST https://api.cognitum.one/v1/webhooks \
  -H "X-API-Key: cog_yourkeyhere" \
  -H "Content-Type: application/json" \
  -d '{"url":"https://you.example.com/hook","events":["order.confirmed"]}'
```

- **method:** GET
- **path:** /v1/webhooks
- **description:** List the caller's webhook subscriptions.
- **auth:** api-key
**responseExample:**

```json
{
  "webhooks": [{ "id": "wh_1", "url": "https://..." }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/webhooks \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** GET
- **path:** /v1/webhooks/public-key
- **description:** The platform Ed25519 public key that signs webhook deliveries + gate receipts.
- **auth:** none
**responseExample:**

```json
{
  "publicKey": "ed25519:..."
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/webhooks/public-key
```

- **method:** DELETE
- **path:** /v1/webhooks/{id}
- **description:** Delete a webhook subscription.
- **auth:** api-key
**responseExample:**

```json
{
  "deleted": true
}
```

**curlExample:**

```bash
curl -X DELETE https://api.cognitum.one/v1/webhooks/wh_1 \
  -H "X-API-Key: cog_yourkeyhere"
```

- **method:** GET
- **path:** /v1/webhooks/{id}/deliveries
- **description:** Delivery telemetry (dead-letter records) for a webhook.
- **auth:** api-key
**responseExample:**

```json
{
  "deliveries": [{ "status": "failed", "attempts": 3 }]
}
```

**curlExample:**

```bash
curl https://api.cognitum.one/v1/webhooks/wh_1/deliveries \
  -H "X-API-Key: cog_yourkeyhere"
```

- **label:** No auth
- api-key
- **label:** API Key
- **label:** Bearer Token
- **meaning:** Success
- **description:** Request completed successfully
- **meaning:** Bad Request
- **description:** Invalid request body or parameters
- **meaning:** Unauthorized
- **description:** Missing or invalid authentication
- **meaning:** Forbidden
- **description:** Insufficient permissions
- **meaning:** Not Found
- **description:** Resource not found
- **meaning:** Too Many Requests
- **description:** An upstream-specific limit was exceeded
- **meaning:** Internal Error
- **description:** Server error — please report
- GET
- DELETE
- ...
- Request Body
- Contract example · staging pending
- Request example · staging pending
- **name:** Cognitum API Reference
- **description:** Pre-release Cognitum REST contract: 60 operations that trace through the local gateway and upstream sources. Staging and live validation are pending.
- **url:** https://cognitum.one/api
- API Reference | Cognitum Developer Platform
- **content:** Pre-release Cognitum API reference: 60 locally traceable operations for inference, agents, collaboration, Brain, vectors, commerce, devices, and account keys. Staging validation pending.
- **content:** Cognitum API, REST API, developer documentation, MCP, OTA, IoT API, Stripe integration
- **href:** https://cognitum.one/api
- **content:** website
- **content:** https://cognitum.one/api
- **content:** Cognitum API Reference
- **content:** Locally traceable Cognitum REST contract. Staging and live-service validation remain pending.
- **content:** Cognitum API Reference
- **content:** Pre-release local Cognitum REST contract: 60 traced operations; staging validation pending.
- Cognitum API
- v1
- 60 operations across 56 paths trace through the local gateway declaration and an upstream implementation. This is a pre-release source contract, not a live-service attestation.
- **localEvidence:** This page includes only operations present in the gateway OpenAPI, gateway route table, and a traceable local upstream implementation.
- **pendingEvidence:** Run the same-candidate staging contract, authentication, tenant-isolation, failure, and browser checks before describing any operation as live.
- **title:** API contract intersection
- Eight gateway/OpenAPI declarations are withheld
- **to:** /mcp
- MCP Tools
- **to:** /developers
- Developer Portal
- Quick Start
- Get an API Key
- Sign up at
- **to:** /auth/signup
- cognitum.one/auth/signup
- and create an API key from your dashboard settings.
- Make a Request
- The documented gateway intersection uses
- /v1
- Check Health
- curl
- /v1/health
- Locally traceable endpoints
- ${a.method}-${a.path}
- Authentication
- API Key
- For MCP tool execution and authenticated endpoints.
- X-API-Key: cog_...
- Bearer Token
- Firebase ID token for the documented self-service account and Seed-activation routes.
- Authorization: Bearer <token>
- Rate Limiting
- Upstream-specific limits
- The local contracts do not define one global anonymous, API-key, Bearer-token, or SSE limit. Limits are applied by the selected upstream and, for some Functions routes, by the individual key record. Handle
- 429
- and honor
- Retry-After
- when the upstream supplies it.
- Error Codes
- Code
- Meaning
- Description
- SDKs
- Node.js / TypeScript
- registry snapshot ·
- npm install @cognitum-one/sdk
- Python
- registry snapshot ·
- pip install cognitum-sdk
- Rust
- registry snapshot ·
- cargo add cognitum-one
- **href:** https://api.cognitum.one/v1/openapi
- Inspect gateway OpenAPI


## Appendix Q — /mcp (cloud MCP tools page) (verbatim strings)

Source: https://cognitum.one/mcp

> Verbatim strings extracted from the page's JavaScript chunk (`McpToolsPage-D-KFiNhq.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://api.cognitum.one
- /api-health
- /mcp-transport
- **name:** brain_share
- **desc:** Share a learning to the collective knowledge base
- **name:** brain_search
- **desc:** Semantic search across shared knowledge memories
- **name:** brain_vote
- **desc:** Quality gate — vote on memory relevance and accuracy
- **name:** brain_get
- **desc:** Retrieve a specific memory with full provenance
- **name:** brain_drift
- **desc:** Detect knowledge drift across the network
- **name:** brain_transfer
- **desc:** Cross-domain transfer learning between agents
- **name:** brain_partition
- **desc:** Analyze knowledge topology and clustering
- **name:** brain_list
- **desc:** List memories with pagination and filters
- **name:** brain_delete
- **desc:** Delete your own contributions
- **name:** brain_status
- **desc:** System health and network statistics
- **name:** brain_sync
- **desc:** Synchronize LoRA weights across the network
- **name:** brain_page_create
- **desc:** Create a Brainpedia knowledge page
- **name:** brain_node_publish
- **desc:** Publish a WASM compute node
- **online:** offline
- Checking...
- API Online
- **API Online:** API Offline
- {}
- Invalid JSON arguments
- **method:** POST
- **Content-Type:** application/json
- **jsonrpc:** 2.0
- **method:** tools/call
- **message:** Request failed
- Live Tool Runner
- No API key needed for public tools
- Tool
- {}
- {"query": "authentication"}
- {"email": "test@example.com", "product": "MCP Demo"}
- {}
- Arguments (JSON)
- Running...
- **Running...:** Run Tool
- Select a tool and click "Run Tool" to see the response...
- **name:** Cognitum MCP Tools - AI Agent Integration
- **description:** Cognitum MCP tools for accounts, models, usage, governance, webhooks, spatial intelligence, and documentation.
- **url:** https://cognitum.one/mcp
- **name:** Cognitum MCP Server
- **applicationCategory:** DeveloperApplication
- **operatingSystem:** Any
- MCP Tools | Cognitum Developer Platform
- **content:** Explore Cognitum MCP tools for accounts, models, usage, governance, webhooks, spaces, devices, and documentation.
- **content:** MCP, Model Context Protocol, AI agents, Claude, API tools, Cognitum, developer tools
- **href:** https://cognitum.one/mcp
- **content:** website
- **content:** https://cognitum.one/mcp
- **content:** Cognitum MCP Tools
- **content:** Discover current Cognitum tools and connect with account, governance, and spaces permissions via MCP.
- **content:** Cognitum MCP Tools
- **content:** Search Cognitum MCP tools for models, accounts, governance, spaces, and more.
- tools to explore ·
- resources
- Cognitum MCP Tools
- Connect AI agents to your Cognitum account. Explore models and usage, Brain governance, webhooks, and spatial intelligence alongside products, devices, and documentation. Tools are available according to your sign-in and consent scopes.
- **to:** /api
- API Reference
- **to:** /developers
- Developer Portal
- **href:** https://seed.cognitum.one
- Seed Device API
- Tool Catalog
- Connect and sign in to enable account, governance, and spaces tools.
- Optional RuVector Brain integration
- 13 tools
- These local tools are installed separately and are not exposed by the Cognitum website MCP endpoint. Use them when your application needs federated learning, semantic memory, or self-learning workflows.
- Recommended (91 tools via npx)
```
claude mcp add ruvector -- npx ruvector mcp start
```

- Brain only (21 tools via Cargo)
```
claude mcp add pi-brain -- cargo run -p mcp-brain
```

- Try It Live
- Run MCP tools directly from your browser. Public tools require no API key.
- JSON-RPC Format
```javascript
// Call any MCP tool via JSON-RPC POST
const response = await fetch(
  "https://api.cognitum.one/v1/mcp/sse",
  {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-API-Key": "cog_yourkeyhere"
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: {
        name: "health_check",
        arguments: {}
      }
    })
  }
);

const data = await response.json();
// { result: { content: [...], isError: false } }
```

- Authentication
- Some tools require an API key. Include it in the
- X-API-Key
- header.
- Getting an API Key
- **to:** /order
- Order a Cognitum Seed
- — API key auto-generated on purchase
- Check your confirmation email for the full key (prefix:
- cog_
- View your key prefix in the
- **to:** /order
- API / SDK tab
- on the order page
- Store it securely — the full key is only shown once in the email
- Header Format
```
curl -H "X-API-Key: cog_yourkeyhere" \
  https://api.cognitum.one/v1/health
```

- Integration Examples
- Claude Code
```
# Easiest — install via the Cognitum plugin marketplace
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-mcp

# Or connect directly and sign in:
${y}
```

- Python
```python
import requests

response = requests.post(
    "https://api.cognitum.one/v1/mcp/sse",
    headers={
        "Content-Type": "application/json",
        "X-API-Key": "cog_yourkeyhere"
    },
    json={
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "catalog_browse",
            "arguments": {}
        }
    }
)

print(response.json())
```

- Node.js
```javascript
const response = await fetch(
  "https://api.cognitum.one/v1/mcp/sse",
  {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-API-Key": "cog_yourkeyhere"
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: {
        name: "health_check",
        arguments: {}
      }
    })
  }
);

const data = await response.json();
console.log(data.result.content);
```

- curl
```
curl -X POST https://api.cognitum.one/v1/mcp/sse \
  -H "Content-Type: application/json" \
  -H "X-API-Key: cog_yourkeyhere" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"health_check","arguments":{}}}'
```

- Full OpenAPI specification available at the API Reference page.
- **to:** /api
- API Reference
- **to:** /developers
- Developer Portal


## Appendix R — Cloud MCP tool catalog bundled in the website (`mcp-capabilities` chunk) — verbatim

Source: https://cognitum.one/mcp (data module)

```js
const e=[{name:"health_check",description:"Verify that the Cognitum MCP service is responding.",category:"System",permissions:[],inputSchema:{type:"object",properties:{}},exampleRequest:"{}",exampleResponse:'{ "status": "healthy", "timestamp": "2026-07-19T..." }',safeToRun:!0},{name:"catalog_browse",description:"Browse the current Cognitum product catalog.",category:"Commerce",permissions:[],inputSchema:{type:"object",properties:{category:{type:"string"}}},exampleRequest:"{}",exampleResponse:'{ "products": [{ "id": "seed-device", "name": "Cognitum Seed" }] }',safeToRun:!0},{name:"lead_subscribe",description:"Subscribe an email address to product notifications.",category:"Engagement",permissions:[],inputSchema:{type:"object",required:["email"],properties:{email:{type:"string"},product:{type:"string"}}},exampleRequest:'{ "email": "developer@example.com", "product": "Cognitum Seed" }',exampleResponse:'{ "message": "Subscribed successfully" }',safeToRun:!1},{name:"order_status",description:"Read the status of an existing order.",category:"Commerce",permissions:["read:orders"],inputSchema:{type:"object",required:["orderId"],properties:{orderId:{type:"string"}}},exampleRequest:'{ "orderId": "replace-with-order-id" }',exampleResponse:'{ "orderId": "...", "status": "confirmed" }',safeToRun:!1},{name:"contact_send",description:"Send a validated contact message to Cognitum.",category:"Engagement",permissions:[],inputSchema:{type:"object",required:["name","email","message"],properties:{name:{type:"string"},email:{type:"string"},message:{type:"string"},inquiryType:{type:"string"}}},exampleRequest:'{ "name": "Developer", "email": "developer@example.com", "message": "I need integration help." }',exampleResponse:'{ "message": "Message sent" }',safeToRun:!1},{name:"security_verify",description:"Verify an Ed25519 signature using an SPKI DER public key.",category:"Security",permissions:[],inputSchema:{type:"object",required:["message","signature","publicKey"],properties:{message:{type:"string"},signature:{type:"string"},publicKey:{type:"string"}}},exampleRequest:'{ "message": "hello", "signature": "base64-signature", "publicKey": "base64-spki-key" }',exampleResponse:'{ "verified": true, "algorithm": "Ed25519" }',safeToRun:!1},{name:"fleet_status",description:"Inspect up to 100 registered Seed devices and their current state.",category:"Devices",permissions:["devices:manage"],inputSchema:{type:"object",properties:{}},exampleRequest:"{}",exampleResponse:'{ "total": 1, "devices": [{ "deviceId": "seed-001", "status": "online" }] }',safeToRun:!1},{name:"docs_search",description:"Search Cognitum's 14 MCP knowledge resources.",category:"Knowledge",permissions:[],inputSchema:{type:"object",required:["query"],properties:{query:{type:"string"},limit:{type:"number",minimum:1,maximum:10}}},exampleRequest:'{ "query": "Meta-LLM SDK authentication", "limit": 5 }',exampleResponse:'{ "query": "...", "results": [{ "uri": "cognitum://guide/..." }] }',safeToRun:!0}],s="https://api.cognitum.one/v1/mcp/sse",t=14;export{e as C,s as a,t as b};
```


## Appendix S — api.cognitum.one discovery documents (verbatim)

Source: https://api.cognitum.one/

### `GET https://api.cognitum.one/`

```json
{
  "name": "Cognitum API",
  "description": "Cognitum hardware-platform API — payments, device management, analytics, MCP tools, and the self-improvement (flywheel / MicroLoRA) + webhook surfaces. This endpoint is a discovery pointer; the machine-readable contract is the OpenAPI document.",
  "version": "1.0.0",
  "openapi": "https://api.cognitum.one/openapi.json",
  "openapi_yaml": "https://api.cognitum.one/openapi.yaml",
  "openapi_wellknown": "https://api.cognitum.one/.well-known/openapi.json",
  "documentation": "https://cognitum.one/developers",
  "privacy_policy": "https://api.cognitum.one/privacy",
  "terms_of_service": "https://api.cognitum.one/terms",
  "support": "https://api.cognitum.one/support"
}
```

### `GET https://api.cognitum.one/v1/health`

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2026-10-06T12:59:37.111Z",
  "endpoints": {
    "health": "/apiHealth",
    "catalog": "/apiCatalog",
    "openapi": "/apiOpenSpec",
    "mcpTools": "/apiMcpTools",
    "mcpSse": "/mcpSse",
    "payment": "/apiCreatePayment",
    "lead": "/saveNotifyLead",
    "order": "/lookupOrderStatus",
    "trackEvent": "/trackEvent"
  }
}
```

### `GET https://api.cognitum.one/v1/catalog`

```json
{
  "products": [
    {
      "id": "seed-device",
      "name": "Cognitum Seed",
      "description": "AI-powered hardware device with WASM runtime, Ed25519 security, and OTA updates",
      "priceCents": 25700,
      "currency": "USD",
      "available": true,
      "maxQuantity": 10,
      "features": [
        "WASM execution environment",
        "Ed25519 cryptographic identity",
        "Over-the-air firmware updates",
        "Local vector store",
        "Sensor integration",
        "WiFi/BLE connectivity"
      ],
      "images": [
        "/images/seed-hero.webp"
      ]
    }
  ]
}
```

### `GET https://api.cognitum.one/v1` (and any unknown path)

```json
{
  "error": "Not found. The Cognitum API is available at /v1/*. See https://api.cognitum.one/v1/openapi for the full spec.",
  "code": "NOT_FOUND",
  "requestId": "101cbbab-810a-4378-a316-43e5675de012"
}
```

### `GET https://api.cognitum.one/.well-known/oauth-protected-resource/v1/mcp`

```json
{
  "resource": "https://api.cognitum.one/v1/mcp",
  "authorization_servers": [
    "https://auth.cognitum.one"
  ],
  "scopes_supported": [
    "mcp:read",
    "mcp:invoke",
    "mcp:account",
    "mcp:governance",
    "mcp:spaces"
  ],
  "bearer_methods_supported": [
    "header"
  ],
  "resource_documentation": "https://api.cognitum.one/v1/openapi"
}
```

### `GET https://api.cognitum.one/v1/mcp/tools` — the 12-tool MCP catalog with full input schemas

```json
{
  "name": "cognitum",
  "version": "1.0.0",
  "description": "Cognitum MCP tools for AI agent integration — commerce, analytics, device management, and security",
  "tools": [
    {
      "name": "catalog_browse",
      "description": "Browse the Cognitum product catalog",
      "inputSchema": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string",
            "description": "Filter by category"
          }
        }
      },
      "permissions": [
        "read:catalog"
      ]
    },
    {
      "name": "order_create",
      "description": "Create a new order with Stripe payment",
      "inputSchema": {
        "type": "object",
        "required": [
          "email",
          "quantity"
        ],
        "properties": {
          "email": {
            "type": "string",
            "format": "email"
          },
          "quantity": {
            "type": "integer",
            "minimum": 1,
            "maximum": 10
          },
          "shipping": {
            "type": "object"
          }
        }
      },
      "permissions": [
        "payments:create"
      ]
    },
    {
      "name": "order_status",
      "description": "Check order status by order ID",
      "inputSchema": {
        "type": "object",
        "required": [
          "orderId"
        ],
        "properties": {
          "orderId": {
            "type": "string"
          }
        }
      },
      "permissions": [
        "read:orders"
      ]
    },
    {
      "name": "lead_subscribe",
      "description": "Subscribe an email to product notifications",
      "inputSchema": {
        "type": "object",
        "required": [
          "email"
        ],
        "properties": {
          "email": {
            "type": "string",
            "format": "email"
          },
          "product": {
            "type": "string"
          }
        }
      },
      "permissions": []
    },
    {
      "name": "analytics_track",
      "description": "Track a custom analytics event",
      "inputSchema": {
        "type": "object",
        "required": [
          "siteId",
          "eventType"
        ],
        "properties": {
          "siteId": {
            "type": "string"
          },
          "eventType": {
            "type": "string",
            "enum": [
              "page_view",
              "click",
              "conversion",
              "custom"
            ]
          },
          "eventName": {
            "type": "string"
          },
          "params": {
            "type": "object"
          }
        }
      },
      "permissions": []
    },
    {
      "name": "device_register",
      "description": "Register an IoT device with Ed25519 public key",
      "inputSchema": {
        "type": "object",
        "required": [
          "deviceId",
          "publicKey"
        ],
        "properties": {
          "deviceId": {
            "type": "string"
          },
          "publicKey": {
            "type": "string",
            "description": "Base64-encoded Ed25519 public key"
          },
          "firmware": {
            "type": "string"
          }
        }
      },
      "permissions": [
        "devices:manage"
      ]
    },
    {
      "name": "device_check_update",
      "description": "Check if firmware update is available for device",
      "inputSchema": {
        "type": "object",
        "required": [
          "deviceId",
          "currentVersion"
        ],
        "properties": {
          "deviceId": {
            "type": "string"
          },
          "currentVersion": {
            "type": "string"
          }
        }
      },
      "permissions": []
    },
    {
      "name": "security_verify",
      "description": "Verify an Ed25519 signature",
      "inputSchema": {
        "type": "object",
        "required": [
          "message",
          "signature",
          "publicKey"
        ],
        "properties": {
          "message": {
            "type": "string"
          },
          "signature": {
            "type": "string",
            "description": "Base64-encoded Ed25519 signature"
          },
          "publicKey": {
            "type": "string",
            "description": "Base64-encoded Ed25519 public key"
          }
        }
      },
      "permissions": []
    },
    {
      "name": "health_check",
      "description": "Check API health status",
      "inputSchema": {
        "type": "object",
        "properties": {}
      },
      "permissions": []
    },
    {
      "name": "contact_send",
      "description": "Send a contact message",
      "inputSchema": {
        "type": "object",
        "required": [
          "name",
          "email",
          "message"
        ],
        "properties": {
          "name": {
            "type": "string"
          },
          "email": {
            "type": "string",
            "format": "email"
          },
          "inquiryType": {
            "type": "string",
            "enum": [
              "consumer",
              "enterprise",
              "distributor"
            ]
          },
          "message": {
            "type": "string"
          }
        }
      },
      "permissions": []
    },
    {
      "name": "investor_lookup",
      "description": "Look up investor information (admin only)",
      "inputSchema": {
        "type": "object",
        "required": [
          "query"
        ],
        "properties": {
          "query": {
            "type": "string",
            "description": "Investor name or firm"
          }
        }
      },
      "permissions": [
        "admin:investors"
      ]
    },
    {
      "name": "fleet_status",
      "description": "Get fleet device status overview",
      "inputSchema": {
        "type": "object",
        "properties": {
          "region": {
            "type": "string"
          }
        }
      },
      "permissions": [
        "devices:manage"
      ]
    }
  ],
  "transport": {
    "sse": {
      "url": "https://us-central1-cognitum-20260110.cloudfunctions.net/mcpSse",
      "method": "GET"
    },
    "post": {
      "url": "https://us-central1-cognitum-20260110.cloudfunctions.net/mcpSse",
      "method": "POST"
    }
  },
  "authentication": {
    "type": "api_key",
    "header": "X-API-Key",
    "prefix": "cog_",
    "createUrl": "https://manage.cognitum.one/api-keys"
  }
}
```


## Appendix T — Cloud MCP SSE stream as served to an unauthenticated client (verbatim, pretty-printed)

Source: https://api.cognitum.one/v1/mcp/sse

### SSE event `notifications/initialized`

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/initialized",
  "params": {
    "serverInfo": {
      "name": "cognitum",
      "version": "1.1.0"
    },
    "capabilities": {
      "tools": {
        "listChanged": false
      },
      "resources": {
        "subscribe": false,
        "listChanged": false
      }
    },
    "instructions": "You are connected to the Cognitum MCP server (v1.1.0) at cognitum.one.\n\nCognitum builds the Seed — a compact AI appliance that runs local inference, vector search, and federated learning on ARM hardware. This MCP server provides tools to interact with the Cognitum platform: browse the product catalog, manage orders, capture leads, verify Ed25519 device signatures, and monitor device fleets.\n\nAVAILABLE CAPABILITIES:\n- A permission-aware tool set (use tools/list to see the tools currently available)\n- 12 knowledge base resources (use resources/list to browse, resources/read to fetch)\n- docs_search tool for finding relevant documentation\n\nAUTHENTICATION:\n- Public tools require no authentication\n- Protected tools are shown only when the connected account has granted the required OAuth permission\n- API keys use the prefix \"cog_\" and are passed via the X-API-Key header\n- Device authentication uses Ed25519 key pairs for OTA firmware operations\n\nCOMMON WORKFLOWS:\n1. New user exploration: health_check -> catalog_browse -> lead_subscribe\n2. Order management: catalog_browse -> (payment via REST API) -> order_status\n3. Device operations: security_verify -> fleet_status\n4. Documentation: docs_search or resources/read for any topic\n\nBEST PRACTICES:\n- Always check health_check before complex operations\n- Use docs_search(\"authentication\") before attempting authenticated calls\n- Read cognitum://guide/quickstart for a complete onboarding walkthrough\n- Validate emails before passing to lead_subscribe or contact_send\n- Use the appropriate SDK (@cognitum/sdk, cognitum, cognitum-rs) instead of raw HTTP when possible\n\nERROR HANDLING:\n- Tool results include isError: true on failure with a descriptive message\n- Permission errors return \"Permission denied: {permission} required\"\n- Rate limits: 60 requests/minute for public tools, per API key limits for authenticated tools\n- Retry with exponential backoff on 429 or 503 responses\n\nFor detailed documentation on any topic, call docs_search with your question or read a specific resource URI.",
    "authenticated": false,
    "permissions": []
  }
}
```

### SSE event `notifications/tools/list`

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/tools/list",
  "params": {
    "tools": [
      {
        "name": "health_check",
        "description": "Check API health",
        "inputSchema": {
          "type": "object",
          "properties": {}
        },
        "annotations": {
          "title": "API health",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "_meta": {
          "openai/outputTemplate": "ui://cognitum/dashboard.html",
          "openai/widgetAccessible": true,
          "openai/toolInvocation/invoking": "Loading health…",
          "openai/toolInvocation/invoked": "Health"
        }
      },
      {
        "name": "cognitum_overview",
        "description": "Aggregated Cognitum dashboard in ONE card: your account snapshot, API health and the section menu. Prefer this for a status check — calling each section tool separately renders a SEPARATE card per response.",
        "inputSchema": {
          "type": "object",
          "properties": {}
        },
        "annotations": {
          "title": "Dashboard overview",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "_meta": {
          "openai/outputTemplate": "ui://cognitum/dashboard.html",
          "openai/widgetAccessible": true,
          "openai/toolInvocation/invoking": "Loading overview…",
          "openai/toolInvocation/invoked": "Overview"
        }
      },
      {
        "name": "catalog_browse",
        "description": "Browse product catalog",
        "inputSchema": {
          "type": "object",
          "properties": {
            "category": {
              "type": "string"
            }
          }
        },
        "annotations": {
          "title": "Browse catalog",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "_meta": {
          "openai/outputTemplate": "ui://cognitum/dashboard.html",
          "openai/widgetAccessible": true,
          "openai/toolInvocation/invoking": "Loading catalog…",
          "openai/toolInvocation/invoked": "Catalog"
        }
      },
      {
        "name": "lead_subscribe",
        "description": "Subscribe to notifications",
        "inputSchema": {
          "type": "object",
          "required": [
            "email"
          ],
          "properties": {
            "email": {
              "type": "string"
            },
            "product": {
              "type": "string"
            }
          }
        },
        "annotations": {
          "title": "Subscribe to notifications",
          "readOnlyHint": false,
          "destructiveHint": false,
          "idempotentHint": false,
          "openWorldHint": false
        }
      },
      {
        "name": "order_status",
        "description": "Check order status",
        "inputSchema": {
          "type": "object",
          "required": [
            "orderId"
          ],
          "properties": {
            "orderId": {
              "type": "string"
            }
          }
        },
        "annotations": {
          "title": "Order status",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        }
      },
      {
        "name": "contact_send",
        "description": "Send contact message",
        "inputSchema": {
          "type": "object",
          "required": [
            "name",
            "email",
            "message"
          ],
          "properties": {
            "name": {
              "type": "string"
            },
            "email": {
              "type": "string"
            },
            "message": {
              "type": "string"
            },
            "inquiryType": {
              "type": "string"
            }
          }
        },
        "annotations": {
          "title": "Send contact message",
          "readOnlyHint": false,
          "destructiveHint": false,
          "idempotentHint": false,
          "openWorldHint": false
        }
      },
      {
        "name": "security_verify",
        "description": "Verify Ed25519 signature",
        "inputSchema": {
          "type": "object",
          "required": [
            "message",
            "signature",
            "publicKey"
          ],
          "properties": {
            "message": {
              "type": "string"
            },
            "signature": {
              "type": "string"
            },
            "publicKey": {
              "type": "string"
            }
          }
        },
        "annotations": {
          "title": "Verify signature",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        }
      },
      {
        "name": "fleet_status",
        "description": "Get fleet device status",
        "inputSchema": {
          "type": "object",
          "properties": {}
        },
        "annotations": {
          "title": "Fleet status",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "_meta": {
          "openai/outputTemplate": "ui://cognitum/dashboard.html",
          "openai/widgetAccessible": true,
          "openai/toolInvocation/invoking": "Loading fleet…",
          "openai/toolInvocation/invoked": "Fleet"
        }
      },
      {
        "name": "docs_search",
        "description": "Search the Cognitum knowledge base for documentation on any topic",
        "inputSchema": {
          "type": "object",
          "required": [
            "query"
          ],
          "properties": {
            "query": {
              "type": "string",
              "description": "Search query (e.g., \"authentication\", \"SDK setup\", \"error codes\")"
            },
            "limit": {
              "type": "number",
              "description": "Max results to return (1-10, default 5)"
            }
          }
        },
        "annotations": {
          "title": "Search documentation",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        },
        "_meta": {
          "openai/outputTemplate": "ui://cognitum/dashboard.html",
          "openai/widgetAccessible": true,
          "openai/toolInvocation/invoking": "Loading docs…",
          "openai/toolInvocation/invoked": "Docs"
        }
      },
      {
        "name": "catalog_list",
        "description": "Public product catalog. Read-only. Calls GET /v1/catalog as you.",
        "inputSchema": {
          "type": "object",
          "properties": {}
        },
        "annotations": {
          "title": "Public product catalog",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        }
      },
      {
        "name": "leads_create",
        "description": "Subscribe an email to product notifications. Writes — requires the mcp:invoke scope. Calls POST /v1/leads as you.",
        "inputSchema": {
          "type": "object",
          "required": [
            "body"
          ],
          "properties": {
            "body": {
              "type": "object",
              "description": "JSON request body — see the OpenAPI spec for its shape.",
              "additionalProperties": true
            }
          }
        },
        "annotations": {
          "title": "Subscribe an email to product notifications",
          "readOnlyHint": false,
          "destructiveHint": false,
          "idempotentHint": false,
          "openWorldHint": false
        }
      },
      {
        "name": "webhooks_public_key_list",
        "description": "The platform Ed25519 public key used to sign webhook deliveries + gate receipts. Read-only. Calls GET /v1/webhooks/public-key as you.",
        "inputSchema": {
          "type": "object",
          "properties": {}
        },
        "annotations": {
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": false
        }
      }
    ]
  }
}
```

### SSE event `notifications/resources/list`

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/resources/list",
  "params": {
    "resources": [
      {
        "uri": "cognitum://guide/overview",
        "name": "Cognitum Platform Overview",
        "description": "What Cognitum is, the Seed appliance, platform architecture, and key concepts",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/quickstart",
        "name": "Getting Started",
        "description": "Step-by-step quickstart: connect via MCP, verify, browse catalog, subscribe, use SDKs",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/authentication",
        "name": "Authentication Guide",
        "description": "API keys (cog_), Ed25519 device auth, bearer tokens, permissions model, decision matrix",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/sdk/node",
        "name": "Node.js SDK Reference",
        "description": "@cognitum/sdk npm package: installation, configuration, API reference, error handling, TypeScript",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/sdk/python",
        "name": "Python SDK Reference",
        "description": "cognitum PyPI package: installation, sync/async API, configuration, error handling",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/sdk/rust",
        "name": "Rust SDK Reference",
        "description": "cognitum-rs crate: Cargo setup, async client, Ed25519 helpers, error handling",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://api/rest",
        "name": "REST API Reference",
        "description": "All REST endpoints with request/response examples, auth requirements, rate limits",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://api/mcp-tools",
        "name": "MCP Tools Reference",
        "description": "Detailed documentation for all 8 MCP tools with inputs, outputs, auth, and usage guidance",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://api/errors",
        "name": "Error Handling Guide",
        "description": "Error codes, HTTP status codes, retry strategies, common error resolutions",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/devices",
        "name": "Device Management Guide",
        "description": "Seed device lifecycle, OTA updates, fleet monitoring, device states, what OTA preserves",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/security",
        "name": "Security Best Practices",
        "description": "API key security, Ed25519 device security, network security, rate limiting, data handling",
        "mimeType": "text/markdown"
      },
      {
        "uri": "cognitum://guide/brain",
        "name": "Brain Integration Guide",
        "description": "pi.ruv.io shared intelligence: connecting, Brain MCP tools, architecture, federated learning",
        "mimeType": "text/markdown"
      }
    ]
  }
}
```


## Appendix U — Cloud OpenAPI document (api.cognitum.one) — every operation

Source: https://api.cognitum.one/v1/openapi (identical bytes at /openapi.json and /.well-known/openapi.json; YAML at /openapi.yaml)

> `$ref`s are resolved up to 3 levels and `example` fields dropped to keep this readable; schemas longer than 2,500 characters are truncated and marked. Only 2xx response schemas are inlined.

OpenAPI `3.1.0` · title `Cognitum API` · version `1.0.0` · server `https://api.cognitum.one` · 102 paths.

**info.description (verbatim):**

```text
Cognitum hardware platform API — payments, device management, analytics, and MCP tool integration.

See https://cognitum.one/developers for the developer guide (API keys, SDKs, quickstart).

The public edge permits 120 requests per 60 seconds per source IP and applies
a 120-second all-route edge ban on exceed, returned as HTML 429 without
`Retry-After`. Authenticated per-key limits are enforced behind the edge and
return JSON 429; clients must distinguish those responses from edge bans and
non-retryable budget caps.
```

**securitySchemes (verbatim):**

```json
{
  "apiKey": {
    "type": "apiKey",
    "in": "header",
    "name": "X-API-Key",
    "description": "API key (cog_…) — see https://cognitum.one/developers for issuance and management"
  },
  "ed25519": {
    "type": "apiKey",
    "in": "header",
    "name": "X-Device-Signature",
    "description": "Ed25519 signature over `METHOD\\nPATH\\nTIMESTAMP\\nsha256(body)`.\nRequires `X-Device-Id` and `X-Device-Timestamp` headers.\n"
  },
  "bearerAuth": {
    "type": "http",
    "scheme": "bearer",
    "bearerFormat": "JWT",
    "description": "Firebase ID token (`Authorization: Bearer <id_token>`) — a signed-in Cognitum user."
  },
  "mcpOAuth": {
    "type": "oauth2",
    "description": "Cognitum OAuth 2.1 access token scoped to the MCP endpoint. A public client (PKCE S256, no client secret) obtained via Dynamic Client Registration (RFC 7591) or pre-registration. Discover the requirements from `/.well-known/oauth-protected-resource/v1/mcp` (RFC 9728); a request without a token is answered 401 with a `WWW-Authenticate` header naming that document.",
    "flows": {
      "authorizationCode": {
        "authorizationUrl": "https://auth.cognitum.one/oauth/authorize",
        "tokenUrl": "https://auth.cognitum.one/oauth/token",
        "refreshUrl": "https://auth.cognitum.one/oauth/token",
        "scopes": {
          "mcp:read": "Discovery and read-only calls — tools/list, resources/*, prompts/*, initialize.",
          "mcp:invoke": "tools/call — may send contact mail and create leads upstream."
        }
      }
    }
  },
  "cognitumOAuth": {
    "type": "http",
    "scheme": "bearer",
    "bearerFormat": "JWT",
    "description": "Cognitum OAuth access token (`Authorization: Bearer <access_token>`, ADR-045). A DIFFERENT credential from `bearerAuth` above, which is a Firebase ID token for a signed-in dashboard user — different issuer, different audience, not interchangeable. Accepted anywhere the upstream authenticates via `authenticateCompletion`, i.e. alongside a `cog_` API key rather than instead of it."
  },
  "identityBearer": {
    "type": "http",
    "scheme": "bearer",
    "bearerFormat": "JWT",
    "description": "Short-lived Cognitum Identity JWT exchanged from a Firebase ID token. Intended for the browser console and accepted only by MetaLLM routes that explicitly map the signed token's least-privilege scopes; it is not a Firebase token and cannot select another account."
  }
}
```

**tags:** 

### Operation index

| Method | Path | Summary | Auth | Tags |
|---|---|---|---|---|
| GET | `/v1/health` | Service health and endpoint manifest | none | System |
| GET | `/v1/openapi` | This OpenAPI 3.1 spec | none | System |
| GET | `/v1/catalog` | Public product catalog | none | Commerce |
| GET | `/v1/spaces` | List tenant spaces with trustworthy semantic state | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spaces/{siteId}` | Publish semantic state for one space | apiKey | Spaces |
| GET | `/v1/spaces/{siteId}/events` | Server-derived semantic event history for one space (ADR-102) | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/sites` | List tenant sites | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/sites/{resourceId}` | Get one tenant site | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/sites/{resourceId}` | Upsert one tenant site | apiKey | Spaces |
| GET | `/v1/spatial/buildings` | List tenant buildings | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/buildings/{resourceId}` | Get one tenant building | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/buildings/{resourceId}` | Upsert one tenant building | apiKey | Spaces |
| GET | `/v1/spatial/floors` | List tenant floors | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/floors/{resourceId}` | Get one tenant floor | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/floors/{resourceId}` | Upsert one tenant floor | apiKey | Spaces |
| GET | `/v1/spatial/spaces` | List bounded rooms/spaces in the spatial hierarchy | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/spaces/{resourceId}` | Get one bounded room/space | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/spaces/{resourceId}` | Upsert one bounded room/space | apiKey | Spaces |
| GET | `/v1/spatial/zones` | List tenant zones | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/zones/{resourceId}` | Get one tenant zone | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/zones/{resourceId}` | Upsert one tenant zone | apiKey | Spaces |
| GET | `/v1/spatial/entities` | List anonymous tenant entities | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/entities/{resourceId}` | Get one anonymous tenant entity | apiKey or cognitumOAuth | Spaces |
| PUT | `/v1/spatial/entities/{resourceId}` | Upsert one anonymous tenant entity | apiKey | Spaces |
| GET | `/v1/spatial/events` | List append-only semantic events | apiKey or cognitumOAuth | Spaces |
| POST | `/v1/spatial/events` | Append an immutable semantic event | apiKey | Spaces |
| GET | `/v1/spatial/events/{resourceId}` | Get one semantic event | apiKey or cognitumOAuth | Spaces |
| GET | `/v1/spatial/alerts` | List append-only semantic alerts | apiKey or cognitumOAuth | Spaces |
| POST | `/v1/spatial/alerts` | Append an immutable semantic alert | apiKey | Spaces |
| GET | `/v1/spatial/alerts/{resourceId}` | Get one semantic alert | apiKey or cognitumOAuth | Spaces |
| POST | `/v1/payment` | Create a Stripe payment intent | apiKey | Commerce |
| POST | `/v1/leads` | Subscribe an email to product notifications | none | Leads |
| GET | `/v1/verify` | Verify that an API key is valid | apiKey | Commerce |
| POST | `/v1/verify` | Verify that an API key is valid (POST form of the same check) | apiKey | Commerce |
| GET | `/v1/orders/{orderId}` | Look up order status by ID | apiKey | Commerce |
| GET | `/v1/mcp/tools` | List MCP tools | none | MCP |
| GET | `/v1/entitlement` | Resolve the signed-in user's entitlement (plan + owned keys) | bearerAuth | Commerce |
| GET | `/v1/me/keys` | List the signed-in user's `cog_` API keys (prefixes only) | bearerAuth | Commerce |
| POST | `/v1/me/keys` | Mint a new `cog_` API key for the signed-in user | bearerAuth | Commerce |
| POST | `/v1/me/session-keys` | Mint the browser console's short-lived session credential | bearerAuth | Commerce |
| GET | `/v1/me/sponsored-credit` | The signed-in user's sponsored (FreeTokens) credit | bearerAuth | Commerce |
| POST | `/v1/me/access-token` | Mint a short-lived inference access token for the signed-in caller | bearerAuth | Account |
| POST | `/v1/orgs/{orgId}/inference` | Streaming model inference for an org (ADR-169) | bearerAuth | Completions |
| GET | `/v1/me/cog-instances` | List the signed-in tenant's Cog Studio instances | bearerAuth | Cogs |
| POST | `/v1/me/cog-instances/operations` | Request a tenant-scoped Cog Studio lifecycle operation | bearerAuth | Cogs |
| GET | `/v1/me/cog-operations` | List the signed-in tenant's Cog Studio operation history | bearerAuth | Cogs |
| GET | `/v1/me/cog-proposals` | List the signed-in tenant's Cog Studio change proposals | bearerAuth | Cogs |
| POST | `/v1/me/cog-proposals` | Submit a governed Cog Studio change proposal | bearerAuth | Cogs |
| PUT | `/v1/me/keys/{id}` | Rename or enable/disable the signed-in user's own `cog_` key | bearerAuth | Commerce |
| DELETE | `/v1/me/keys/{id}` | Permanently delete the signed-in user's own `cog_` key | bearerAuth | Commerce |
| POST | `/v1/mcp` | MCP endpoint (Streamable HTTP, OAuth-protected) | mcpOAuth or mcpOAuth | MCP |
| GET | `/v1/mcp` | Not allowed — this endpoint is stateless | none | MCP |
| POST | `/v1/chatgpt/mcp` | MCP endpoint, public app surface (Streamable HTTP, OAuth-protected) | mcpOAuth or mcpOAuth | MCP |
| GET | `/v1/chatgpt/mcp` | Public discovery descriptor for the app surface | none | MCP |
| GET | `/v1/mcp/sse` | MCP SSE stream | apiKey | MCP |
| POST | `/v1/seed/register` | Register a Seed device | none | Devices |
| POST | `/v1/seed/heartbeat` | Heartbeat with health metrics | ed25519 | Devices |
| POST | `/v1/seed/analytics` | Report Seed device analytics/telemetry | ed25519 | Devices |
| POST | `/v1/seed/event` | Report a Seed app event | ed25519 | Devices |
| GET | `/v1/seed/check` | Check for firmware updates | ed25519 | Devices |
| GET | `/v1/seed/firmware/{version}` | Download firmware binary | ed25519 | Devices |
| POST | `/v1/evolve` | Run one self-improvement (policy-evolution) round — SHADOW; never auto-serves | apiKey | Flywheel |
| POST | `/v1/learn` | Run one managed learning round — SHADOW; never auto-serves | apiKey | Flywheel |
| GET | `/v1/evolve/lineage` | The promoted operating-policy lineage (git-for-policies) | apiKey | Flywheel |
| GET | `/v1/flywheel/status` | Flywheel status — generations, verified/anchor-surviving improvements, gate fingerprint | apiKey | Flywheel |
| POST | `/v1/flywheel/gate` | Evaluate the FROZEN promotion rule over a baseline+candidate score (re-executable) | apiKey | Flywheel |
| POST | `/v1/microlora/evolve` | Run one MicroLoRA/SONA adaptation round → distill → FROZEN gate → SHADOW-register (never auto-serves) | apiKey | Flywheel |
| GET | `/v1/microlora/status` | MicroLoRA flywheel service status (rounds, verdicts, gate fingerprint) | apiKey | Flywheel |
| GET | `/v1/microlora/lineage` | The promoted MicroLoRA adaptation lineage (git-for-adaptations) | apiKey | Flywheel |
| DELETE | `/v1/training-data` | Purge this tenant's not-yet-processed consent-captured training rows | apiKey | Flywheel |
| GET | `/v1/oak/config` | Read this tenant's OaK reward policy | apiKey | OaK |
| PUT | `/v1/oak/config` | Set this tenant's OaK reward policy, clamped to platform bounds | apiKey | OaK |
| PUT | `/v1/oak/options` | Create an OaK option — SHADOW only, never auto-serves | apiKey | OaK |
| POST | `/v1/oak/options/rank` | Rank the tenant's registered options (harness plus model) | apiKey | OaK |
| POST | `/v1/oak/receipts` | Ingest a verified or delayed outcome receipt | apiKey | OaK |
| GET | `/v1/oak/receipts/{id}` | Read a receipt's tenant-scoped learning status | apiKey | OaK |
| POST | `/v1/oak/promotions/evaluate` | Evaluate the FROZEN promotion rule over a candidate | apiKey | OaK |
| POST | `/v1/oak/policies/compile` | Compile a production option into a SIGNED executable policy envelope | apiKey | OaK |
| GET | `/v1/webhooks/public-key` | The platform Ed25519 public key used to sign webhook deliveries + gate receipts | none | Webhooks |
| POST | `/v1/webhooks` | Register a webhook subscription (signed, data-free deliveries) | apiKey | Webhooks |
| GET | `/v1/webhooks` | List the caller's webhook subscriptions | apiKey | Webhooks |
| GET | `/v1/webhooks/{id}/deliveries` | Delivery telemetry (dead-letter records) for a webhook | apiKey | Webhooks |
| DELETE | `/v1/webhooks/{id}` | Delete a webhook subscription | apiKey | Webhooks |
| PUT | `/v1/brain` | Upload a signed tenant brain as a SHADOW overlay | apiKey | Brain |
| GET | `/v1/brain/export` | Export the caller tenant's current tuning as a signed brain | apiKey | Brain |
| POST | `/v1/brain/promote` | Promote the SHADOW brain → PROMOTED if it clears the tenant holdout gate | apiKey | Brain |
| POST | `/v1/brain/rollback` | Instantly roll back to the prior promoted brain (COW) | apiKey | Brain |
| GET | `/v1/brain/lineage` | The tenant's brain witness / audit chain | apiKey | Brain |
| POST | `/v1/brain/install` | Install a signed FEDERATED brain into the caller's tenant as SHADOW | apiKey | Brain |
| GET | `/v1/whoami` | Introspect the calling credential — account id, credential type, isolation | apiKey or cognitumOAuth | System |
| GET | `/v1/models` | List the served Cognitum model tiers | apiKey or identityBearer | Completions |
| POST | `/v1/chat/completions` | OpenAI-compatible Chat Completions (tiered, metered; SSE when stream=true) | apiKey or cognitumOAuth | Completions |
| POST | `/v1/completions` | OpenAI-compatible legacy Completions | apiKey or cognitumOAuth | Completions |
| POST | `/v1/messages` | Anthropic-compatible Messages API (tiered, metered; SSE when stream=true) | apiKey or cognitumOAuth | Completions |
| POST | `/v1/messages/count_tokens` | Anthropic-compatible token counting | apiKey or cognitumOAuth | Completions |
| POST | `/v1/responses` | OpenAI-compatible Responses API | apiKey or cognitumOAuth | Completions |
| POST | `/v1/embeddings` | Managed self-hosted embeddings (ADR-218) | apiKey | Completions |
| POST | `/v1/computer-use/locate` | Locate a UI element in a screenshot (ADR-275) | apiKey | Completions |
| GET | `/v1/usage` | Per-tenant usage, cost, and tier-mix analytics | apiKey or cognitumOAuth or identityBearer | Completions |
| POST | `/v1/guidance` | Optimization advisory agent (modes: explain / recommend / operate) | apiKey | Completions |
| POST | `/v1/guidance/proposals/{id}/approve` | Record an approval or rejection receipt for a signed guidance proposal | apiKey | Completions |
| POST | `/v1/batches` | Submit an async batch job | apiKey | Batch |
| GET | `/v1/batches/{id}` | Poll an async batch job status | apiKey | Batch |
| GET | `/v1/batches/{id}/output` | Fetch async batch results | apiKey | Batch |
| POST | `/v1/collab/threads` | Create or append to a tenant collaboration thread | apiKey | Collaboration |
| GET | `/v1/collab/threads` | List tenant collaboration threads | apiKey | Collaboration |
| POST | `/v1/collab/threads/{id}` | Post an item (agent work / proposed action) to a thread | apiKey | Collaboration |
| GET | `/v1/collab/threads/{id}` | Fetch a tenant collaboration thread | apiKey | Collaboration |
| GET | `/v1/collab/stream` | Stream tenant collaboration events | apiKey | Collaboration |
| POST | `/v1/collab/community` | Publish a data-free community collaboration note | apiKey | Collaboration |
| POST | `/v1/vectors/{namespace}` | Upsert vectors into a tenant namespace | apiKey | Vectors |
| POST | `/v1/vectors/{namespace}/query` | Similarity query a tenant namespace | apiKey | Vectors |
| DELETE | `/v1/vectors/{namespace}/{id}` | Delete a vector | apiKey | Vectors |
| POST | `/v1/pods/spawn` | Spawn a Darwin Loop Engine pod | apiKey | Pods |
| GET | `/v1/pods/{id}` | Poll a pod | apiKey | Pods |
| POST | `/v1/pods/{id}/run` | Run an ephemeral pod to completion | apiKey | Pods |
| POST | `/v1/pods/{id}/cancel` | Cancel a pod — terminal stop and reservation release | apiKey | Pods |
| POST | `/v1/pods/{id}/approve` | Submit a human approval-gate verdict | apiKey | Pods |
| POST | `/v1/pods/{id}/conformance` | Ingest a QE conformance bundle | apiKey | Pods |
| POST | `/v1/bench/evaluate` | AgentiCow behavioral evaluation | apiKey | Bench |

120 operations.

### Operation details (parameters, request body, responses)

#### `GET /v1/health`

- **summary:** Service health and endpoint manifest
- **operationId:** `getHealth`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Service is healthy — `application/json` schema: `{"type":"object","required":["status","version"],"properties":{"status":{"type":"string","enum":["healthy","degraded"]},"version":{"type":"string"},"timestamp":{"type":"string","format":"date-time"},"endpoints":{"type":"object","additionalProperties":{"type":"string"}}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/openapi`

- **summary:** This OpenAPI 3.1 spec
- **operationId:** `getOpenApiSpec`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** OpenAPI 3.1 specification (JSON)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/catalog`

- **summary:** Public product catalog
- **operationId:** `getCatalog`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** List of available products — `application/json` schema: `{"type":"object","properties":{"products":{"type":"array","items":{"type":"object","properties":{"id":{"type":"string"},"name":{"type":"string"},"description":{"type":"string"},"priceCents":{"type":"integer"},"currency":{"type":"string","enum":["USD","CAD","EUR"]},"available":{"type":"boolean"},"maxQuantity":{"type":"integer"},"features":{"type":"array","items":{"type":"string"}}}}}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/spaces`

- **summary:** List tenant spaces with trustworthy semantic state
- **operationId:** `listSpaces`
- **auth:** apiKey or cognitumOAuth
- **description:** Returns P2/P3 projections synchronized from HomeCore edge runtimes. Raw CSI, CIR, RF tensors, recordings, pose frames, vital waveforms, and identity observations are never returned.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Tenant-scoped spaces. An empty list means no paired site; it is never replaced with sample data. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string","enum":["list"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","description":"Tenant-scoped P2/P3 spatial state projected from an authoritative HomeCore edge runtime.","required":["id","tenantId","siteId","messageId","version","name","status","connection","state","provenance","privacy","dataBoundary"],"properties":{"id":{"type":"string"},"tenantId":{"type":["string","null"]},"workspaceId":{"type":["string","null"]},"siteId":{"type":"string"},"messageId":{"type":["string","null"],"description":"Stable publisher message identity echoed by write acknowledgements. Null only for legacy records."},"version":{"type":"integer","minimum":0,"description":"Optimistic concurrency version"},"name":{"type":"string"},"status":{"type":"string","enum":["live","delayed","stale","unavailable"]},"connection":{"type":"string","enum":["connected","degraded","offline","unknown"]},"createdAt":{"type":["string","null"],"format":"date-time"},"updatedAt":{"type":["string","null"],"format":"date-time"},"observedAt":{"type":["string","null"],"format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"lastSeenAt":{"type":["string","null"],"format":"date-time"},"state":{"type":"object","description":"Semantic state only. Missing observations remain null; no synthetic fallback is permitted.","properties":{"occupancy":{"type":["integer","null"],"minimum":0},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"observedAt":{"type":["string","null"],"format":"date-time"},"freshnessMs":{"type":["integer","null"],"minimum":0},"classification":{"type":"string","enum":["P2"]},"uncertainty":{"type":["object","null"],"description":"Calibrated conformal prediction set. Null means uncertainty is not calibrated and must not be inferred from scalar confidence.","properties":{"predictionSet":{"type":"array","minItems":1,"maxItems":24,"items":{"type":"string"}},"coverageTarget":{"type":"number","exclusiveMinimum":0,"exclusiveMaximum":1},"abstained":{"type":"boolean"},"nonconformityScore":{"type":"number","minimum":0},"calibrationId":{"type":"string"},"empiricalCoverage":{"type":["number","null"],"minimum":0,"maximum":1},"falseAlertRate":{"type":["number","null"],"minimum":0,"maximum":1},"abstentionRate":{"type":["number","null"],"minimum":0,"maximum":1},"calibrationHealth":{"type":"string","enum":["healthy","degraded","invalid","unknown"]},"corrobora …(truncated; full schema in raw openapi.json)`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid or missing Cognitum API key or OAuth token
- **response 403:** Missing spaces:read permission or scope
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `PUT /v1/spaces/{siteId}`

- **summary:** Publish semantic state for one space
- **operationId:** `putSpace`
- **auth:** apiKey
- **description:** Retry-safe upsert of a tenant's space. The credential decides the tenant; a tenantId in the body is ignored. Only P2/P3 semantics are accepted — raw CSI, CIR, RF tensors, recordings, pose frames, vital waveforms and identity observations are rejected rather than stored, and a raw privacy class is rejected rather than silently downgraded. A repeated messageId with the same normalized payload and eventSequence is acknowledged without another write; changed reuse conflicts. Other updates must strictly increase eventSequence, so a reordered update cannot resurrect older state. observedAt is caller-supplied but may not be in the future; expiry is anchored to observation time so delayed delivery cannot make old state appear live; lastSeenAt, updatedAt and expiresAt are server-owned. Caller-supplied hardware verification is discarded; only a separate trusted registry path may mark hardware as verified.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `siteId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":16,"required":["messageId","eventSequence","observedAt","edgeRuntime"],"properties":{"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$","description":"Stable publisher-generated identifier reused unchanged for transport retries."},"eventSequence":{"type":"integer","minimum":0,"description":"Must strictly exceed the stored sequence unless this is an exact messageId replay."},"observedAt":{"type":"string","format":"date-time"},"name":{"type":"string","maxLength":120},"workspaceId":{"type":"string","maxLength":120},"privacy":{"type":"string","enum":["P2","P3"]},"occupancy":{"type":["integer","null"],"minimum":0},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"ttlSeconds":{"type":"integer","minimum":30,"maximum":86400,"default":900},"edgeRuntime":{"type":"object","additionalProperties":false,"required":["sensorSource"],"properties":{"homecoreVersion":{"type":"string","maxLength":60},"ruviewModelVersion":{"type":"string","maxLength":60},"calibrationId":{"type":"string","maxLength":120},"sensorSource":{"type":"string","enum":["physical","simulated"],"description":"Required on every write. Declares whether the sensing behind this state is real hardware or simulated, so a hosted demo cannot be presented as live. Not defaulted in either direction: defaulting to physical would let a write that omits edgeRuntime silently relabel a simulated space, and defaulting to simulated would mislabel real hardware."}}},"inference":{"type":"object","additionalProperties":false,"properties":{"uncertainty":{"type":"object","additionalProperties":false,"required":["predictionSet","coverageTarget","nonconformityScore","calibrationId"],"properties":{"predictionSet":{"type":"array","maxItems":24,"items":{"type":"string","maxLength":80}},"coverageTarget":{"type":"number","exclusiveMinimum":0,"exclusiveMaximum":1},"nonconformityScore":{"type":"number","minimum":0},"calibrationId":{"type":"string","maxLength":120},"empiricalCoverage":{"type":"number","minimum":0,"maximum":1},"falseAlertRate":{"type":"number","minimum":0,"maximum":1},"abstentionRate":{"type":"number","minimum":0,"maximum":1},"calibrationHealth":{"type":"string","enum":["healthy","degraded","invalid"]},"corroboratingSensorCount":{"type":"integer","minimum":0}}},"evidence":{"type":"array","maxItems":16,"items":{"type":"object","additionalProperties":false,"required":["modality","observedAt","contribution"],"properties":{ …(truncated; full schema in raw openapi.json)`
- **response 200:** The stored space, in the same projection GET returns. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string","enum":["space"]},"data":{"type":"object","description":"Tenant-scoped P2/P3 spatial state projected from an authoritative HomeCore edge runtime.","required":["id","tenantId","siteId","messageId","version","name","status","connection","state","provenance","privacy","dataBoundary"],"properties":{"id":{"type":"string"},"tenantId":{"type":["string","null"]},"workspaceId":{"type":["string","null"]},"siteId":{"type":"string"},"messageId":{"type":["string","null"],"description":"Stable publisher message identity echoed by write acknowledgements. Null only for legacy records."},"version":{"type":"integer","minimum":0,"description":"Optimistic concurrency version"},"name":{"type":"string"},"status":{"type":"string","enum":["live","delayed","stale","unavailable"]},"connection":{"type":"string","enum":["connected","degraded","offline","unknown"]},"createdAt":{"type":["string","null"],"format":"date-time"},"updatedAt":{"type":["string","null"],"format":"date-time"},"observedAt":{"type":["string","null"],"format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"lastSeenAt":{"type":["string","null"],"format":"date-time"},"state":{"type":"object","description":"Semantic state only. Missing observations remain null; no synthetic fallback is permitted.","properties":{"occupancy":{"type":["integer","null"],"minimum":0},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"observedAt":{"type":["string","null"],"format":"date-time"},"freshnessMs":{"type":["integer","null"],"minimum":0},"classification":{"type":"string","enum":["P2"]},"uncertainty":{"type":["object","null"],"description":"Calibrated conformal prediction set. Null means uncertainty is not calibrated and must not be inferred from scalar confidence.","properties":{"predictionSet":{"type":"array","minItems":1,"maxItems":24,"items":{"type":"string"}},"coverageTarget":{"type":"number","exclusiveMinimum":0,"exclusiveMaximum":1},"abstained":{"type":"boolean"},"nonconformityScore":{"type":"number","minimum":0},"calibrationId":{"type":"string"},"empiricalCoverage":{"type":["number","null"],"minimum":0,"maximum":1},"falseAlertRate":{"type":["number","null"],"minimum":0,"maximum":1},"abstentionRate":{"type":["number","null"],"minimum":0,"maximum":1},"calibrationHealth":{"type":"string","enum":["healthy","degraded","invalid","unknown"]},"corroboratingSensorCount":{"type":["integer","n …(truncated; full schema in raw openapi.json)`
- **response 400:** Validation failure — the reason names the offending field Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Invalid or missing Cognitum API key
- **response 403:** Missing spaces:write permission (spaces:read and legacy devices:manage do not grant write)
- **response 409:** eventSequence is stale, or messageId was reused with different content
- **response 413:** JSON body exceeds 64 KiB
- **response 415:** Content-Type is not application/json
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/spaces/{siteId}/events`

- **summary:** Server-derived semantic event history for one space (ADR-102)
- **operationId:** `listSpaceEvents`
- **auth:** apiKey or cognitumOAuth
- **description:** Events are computed server-side from writes to PUT /v1/spaces/{siteId}; a publisher cannot submit its own history. Only a genuine occupancy transition appends an event — an exact transport retry, a rejected write, or confidence-only drift with occupancy unchanged all append nothing. Bounded, cursor-paginated, and retained for 30 days.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `siteId` (in path, required) — type `string`. 
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Tenant-scoped, chronologically-ordered page of semantic events for the named space. — `application/json` schema: `{"type":"object","required":["object","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","description":"A server-derived occupancy transition (ADR-102). Never client-submitted — computed inside the same transaction that accepts the PUT /v1/spaces/{siteId} write that caused it.","required":["id","siteId","eventSequence","occupancy","previousOccupancy","privacy","createdAt"],"properties":{"id":{"type":"string"},"siteId":{"type":"string"},"eventSequence":{"type":["integer","null"]},"messageId":{"type":["string","null"]},"observedAt":{"type":["string","null"],"format":"date-time"},"occupancy":{"type":["integer","null"],"minimum":0,"description":"The occupancy value AFTER this transition."},"previousOccupancy":{"type":["integer","null"],"minimum":0,"description":"The occupancy value BEFORE this transition; null on the first-ever event for a space."},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"privacy":{"type":"string","enum":["P2","P3"]},"provenance":{"type":"object","properties":{"homecoreVersion":{"type":["string","null"]},"sensorSource":{"type":["string","null"],"enum":["physical","simulated",null]}}},"createdAt":{"type":["string","null"],"format":"date-time"}}}},"nextCursor":{"type":["string","null"]}}}`
- **response 400:** Invalid limit, invalid cursor, or siteId given more than once with disagreeing values Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Invalid or missing Cognitum API key or OAuth token
- **response 403:** Missing spaces:read permission or scope
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/spatial/sites`

- **summary:** List tenant sites
- **operationId:** `listSpatialSites`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential
- **response 403:** Missing spaces:read

#### `GET /v1/spatial/sites/{resourceId}`

- **summary:** Get one tenant site
- **operationId:** `getSpatialSite`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Site not found

#### `PUT /v1/spatial/sites/{resourceId}`

- **summary:** Upsert one tenant site
- **operationId:** `putSpatialSite`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/buildings`

- **summary:** List tenant buildings
- **operationId:** `listSpatialBuildings`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `GET /v1/spatial/buildings/{resourceId}`

- **summary:** Get one tenant building
- **operationId:** `getSpatialBuilding`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Building not found

#### `PUT /v1/spatial/buildings/{resourceId}`

- **summary:** Upsert one tenant building
- **operationId:** `putSpatialBuilding`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/floors`

- **summary:** List tenant floors
- **operationId:** `listSpatialFloors`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `GET /v1/spatial/floors/{resourceId}`

- **summary:** Get one tenant floor
- **operationId:** `getSpatialFloor`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Floor not found

#### `PUT /v1/spatial/floors/{resourceId}`

- **summary:** Upsert one tenant floor
- **operationId:** `putSpatialFloor`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/spaces`

- **summary:** List bounded rooms/spaces in the spatial hierarchy
- **operationId:** `listSpatialRooms`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `GET /v1/spatial/spaces/{resourceId}`

- **summary:** Get one bounded room/space
- **operationId:** `getSpatialRoom`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Space not found

#### `PUT /v1/spatial/spaces/{resourceId}`

- **summary:** Upsert one bounded room/space
- **operationId:** `putSpatialRoom`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/zones`

- **summary:** List tenant zones
- **operationId:** `listSpatialZones`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `GET /v1/spatial/zones/{resourceId}`

- **summary:** Get one tenant zone
- **operationId:** `getSpatialZone`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Zone not found

#### `PUT /v1/spatial/zones/{resourceId}`

- **summary:** Upsert one tenant zone
- **operationId:** `putSpatialZone`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/entities`

- **summary:** List anonymous tenant entities
- **operationId:** `listSpatialEntities`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `GET /v1/spatial/entities/{resourceId}`

- **summary:** Get one anonymous tenant entity
- **operationId:** `getSpatialEntity`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Entity not found

#### `PUT /v1/spatial/entities/{resourceId}`

- **summary:** Upsert one anonymous tenant entity
- **operationId:** `putSpatialEntity`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Sequence, idempotency, or parent conflict

#### `GET /v1/spatial/events`

- **summary:** List append-only semantic events
- **operationId:** `listSpatialEvents`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `POST /v1/spatial/events`

- **summary:** Append an immutable semantic event
- **operationId:** `appendSpatialEvent`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 201:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Idempotency or parent conflict

#### `GET /v1/spatial/events/{resourceId}`

- **summary:** Get one semantic event
- **operationId:** `getSpatialEvent`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Event not found

#### `GET /v1/spatial/alerts`

- **summary:** List append-only semantic alerts
- **operationId:** `listSpatialAlerts`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
  - `limit` (in query) — type `integer` default 50. 
  - `cursor` (in query) — type `string`. 
- **response 200:** Stable tenant/workspace-scoped page of semantic resources. — `application/json` schema: `{"type":"object","required":["object","kind","schemaVersion","data","nextCursor","boundary"],"properties":{"object":{"type":"string","enum":["list"]},"kind":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"array","maxItems":100,"items":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}}},"nextCursor":{"type":["string","null"]},"boundary":{"type":"object"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid credential

#### `POST /v1/spatial/alerts`

- **summary:** Append an immutable semantic alert
- **operationId:** `appendSpatialAlert`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","additionalProperties":false,"maxProperties":32,"required":["workspaceId","messageId","eventSequence","observedAt","privacy"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"workspaceId":{"type":"string","format":"uuid"},"messageId":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"eventSequence":{"type":"integer","minimum":0},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":"string","format":"date-time"},"privacy":{"type":"string","enum":["P2","P3"]},"name":{"type":"string","maxLength":120},"siteId":{"type":"string"},"buildingId":{"type":"string"},"floorId":{"type":"string"},"spaceId":{"type":"string"},"zoneId":{"type":"string"},"entityType":{"type":"string","enum":["sensor","person","object","track"]},"identityMode":{"type":"string","enum":["anonymous"]},"eventType":{"type":"string","maxLength":80},"alertType":{"type":"string","maxLength":80},"severity":{"type":"string","enum":["info","warning","critical"]},"status":{"type":"string","enum":["open","acknowledged","resolved"]},"relatedEventIds":{"type":"array","maxItems":32,"items":{"type":"string"}},"confidence":{"type":"number","minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48}}}`
- **response 201:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** Idempotency or parent conflict

#### `GET /v1/spatial/alerts/{resourceId}`

- **summary:** Get one semantic alert
- **operationId:** `getSpatialAlert`
- **auth:** apiKey or cognitumOAuth
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `resourceId` (in path, required) — type `string`. 
  - `workspaceId` (in query) — type `string`. Required for API-key access; ignored in favor of the signed workspace claim for OAuth.
- **response 200:** One tenant/workspace-scoped semantic resource. — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"schemaVersion":{"type":"string","enum":["1.0"]},"data":{"type":"object","additionalProperties":true,"description":"Versioned P2/P3 resource in the Site -> Building -> Floor -> Space -> Zone hierarchy, or an anonymous entity, semantic event, or alert. Tenant and workspace are derived from the authenticated principal. Raw RF/CSI, pose, vital, recording, biometric, and identity-observation fields are prohibited at every nesting depth.","required":["id","tenantId","workspaceId","kind","schemaVersion","privacy","messageId","eventSequence","observedAt","version"],"properties":{"id":{"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,119}$"},"tenantId":{"type":"string"},"workspaceId":{"type":"string","format":"uuid"},"kind":{"type":"string","enum":["sites","buildings","floors","spaces","zones","entities","events","alerts"]},"schemaVersion":{"type":"string","enum":["1.0"]},"privacy":{"type":"string","enum":["P2","P3"]},"messageId":{"type":"string"},"eventSequence":{"type":"integer","minimum":0},"version":{"type":"integer","minimum":1},"siteId":{"type":["string","null"]},"buildingId":{"type":["string","null"]},"floorId":{"type":["string","null"]},"spaceId":{"type":["string","null"]},"zoneId":{"type":["string","null"]},"name":{"type":["string","null"],"maxLength":120},"entityType":{"type":["string","null"],"enum":["sensor","person","object","track",null]},"identityMode":{"type":["string","null"],"enum":["anonymous",null]},"eventType":{"type":["string","null"],"maxLength":80},"alertType":{"type":["string","null"],"maxLength":80},"severity":{"type":["string","null"],"enum":["info","warning","critical",null]},"status":{"type":["string","null"],"enum":["open","acknowledged","resolved",null]},"confidence":{"type":["number","null"],"minimum":0,"maximum":1},"attributes":{"type":"object","maxProperties":48},"provenance":{"type":"object","maxProperties":48},"observedAt":{"type":"string","format":"date-time"},"expiresAt":{"type":["string","null"],"format":"date-time"},"retentionExpiresAt":{"type":["string","null"],"format":"date-time"},"createdAt":{"type":"string","format":"date-time"},"updatedAt":{"type":"string","format":"date-time"}}},"replayed":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Alert not found

#### `POST /v1/payment`

- **summary:** Create a Stripe payment intent
- **operationId:** `createPayment`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["email","quantity"],"properties":{"email":{"type":"string","format":"email"},"quantity":{"type":"integer","minimum":1,"maximum":10},"shipping":{"type":"object"},"metadata":{"type":"object"}}}`
- **response 200:** Payment intent created — `application/json` schema: `{"type":"object","properties":{"orderId":{"type":"string"},"clientSecret":{"type":"string"},"amount":{"type":"integer"},"currency":{"type":"string"},"quantity":{"type":"integer"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks payments:create permission
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `POST /v1/leads`

- **summary:** Subscribe an email to product notifications
- **operationId:** `subscribeLead`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["email"],"properties":{"email":{"type":"string","format":"email"},"product":{"type":"string"}}}`
- **response 200:** Lead saved
- **response 400:** Invalid email Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.

#### `GET /v1/verify`

- **summary:** Verify that an API key is valid
- **operationId:** `verifyApiKey`
- **auth:** apiKey
- **description:** Read-only key check. Returns whether the supplied `cog_` key authenticates, plus its prefix and granted permissions. No side effects (does not bump usage counters). Pass the key you want to verify via `X-API-Key` or `Authorization: Bearer`.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Verification result, HTTP 200 even for an invalid key, sent with `Cache-Control: private, no-store`. Through this gateway a request with NO key, or with a credential that is not a `cog_` key, also answers 200 `{valid: false, code: invalid_api_key}`: the gateway authenticates its hop to `apiVerifyKey` with its own invoker token in `Authorization`, so the function never sees an absent key. (`missing_api_key` is only returned by the function when reached without that hop.) — `application/json` schema: `{"type":"object","description":"Result of `GET`/`POST /v1/verify` (the website `apiVerifyKey` function). When `valid` is true the owner fields are always present; a missing or empty stored value is `null`, never omitted, so a machine consumer such as BrainHub can resolve the owner's roles without a second lookup (cognitum-one/brainhub#17). When `valid` is false only `valid`, `code` and `error` are returned; inactive and expired keys answer `invalid_api_key` and name no owner.","required":["valid"],"if":{"properties":{"valid":{"const":true}},"required":["valid"]},"then":{"required":["prefix","permissions","accountId","ownerUid","source","active","expiresAt"]},"properties":{"valid":{"type":"boolean"},"prefix":{"type":"string","description":"Display-safe key prefix. Present when valid."},"permissions":{"type":"array","items":{"type":"string"},"description":"Scopes granted to the key. Present when valid. May include `brainhub:write`, the admin-granted BrainHub machine-key scope; see docs/api-keys.md."},"accountId":{"type":["string","null"],"description":"Tenant/billing account the key belongs to. Present when valid; `null` if unset."},"ownerUid":{"type":["string","null"],"description":"Firebase UID of the key owner. Present when valid; `null` if unset."},"source":{"type":["string","null"],"description":"Issuing path recorded on the key (for example `internal`, `order`, `api`). Present when valid; `null` for older keys that never recorded one."},"active":{"type":"boolean","description":"Present when valid, and then always `true` (inactive keys are not valid)."},"expiresAt":{"type":["string","null"],"format":"date-time","description":"ISO-8601 expiry, or `null` for a key that does not expire. Present when valid."},"code":{"type":"string","enum":["invalid_api_key","missing_api_key"],"description":"Present when not valid. Through the gateway this is always `invalid_api_key` (see the 200 response); `missing_api_key` appears only when the function is called directly."},"error":{"type":"string","description":"Human-readable reason. Present when not valid."}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.

#### `POST /v1/verify`

- **summary:** Verify that an API key is valid (POST form of the same check)
- **operationId:** `verifyApiKeyPost`
- **auth:** apiKey
- **description:** Identical to `GET /v1/verify` — same `apiVerifyKey` upstream, same read-only semantics, same response shape and the same status codes. Routed for callers whose client or proxy will not send credential headers on a GET. Documented in #118: it has been mounted since the route table was written and was absent from this spec, so a caller reading the contract had no way to know POST was accepted.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Verification result, HTTP 200 even for an invalid key, sent with `Cache-Control: private, no-store`. Through this gateway a request with NO key, or with a credential that is not a `cog_` key, also answers 200 `{valid: false, code: invalid_api_key}`: the gateway authenticates its hop to `apiVerifyKey` with its own invoker token in `Authorization`, so the function never sees an absent key. (`missing_api_key` is only returned by the function when reached without that hop.) — `application/json` schema: `{"type":"object","description":"Result of `GET`/`POST /v1/verify` (the website `apiVerifyKey` function). When `valid` is true the owner fields are always present; a missing or empty stored value is `null`, never omitted, so a machine consumer such as BrainHub can resolve the owner's roles without a second lookup (cognitum-one/brainhub#17). When `valid` is false only `valid`, `code` and `error` are returned; inactive and expired keys answer `invalid_api_key` and name no owner.","required":["valid"],"if":{"properties":{"valid":{"const":true}},"required":["valid"]},"then":{"required":["prefix","permissions","accountId","ownerUid","source","active","expiresAt"]},"properties":{"valid":{"type":"boolean"},"prefix":{"type":"string","description":"Display-safe key prefix. Present when valid."},"permissions":{"type":"array","items":{"type":"string"},"description":"Scopes granted to the key. Present when valid. May include `brainhub:write`, the admin-granted BrainHub machine-key scope; see docs/api-keys.md."},"accountId":{"type":["string","null"],"description":"Tenant/billing account the key belongs to. Present when valid; `null` if unset."},"ownerUid":{"type":["string","null"],"description":"Firebase UID of the key owner. Present when valid; `null` if unset."},"source":{"type":["string","null"],"description":"Issuing path recorded on the key (for example `internal`, `order`, `api`). Present when valid; `null` for older keys that never recorded one."},"active":{"type":"boolean","description":"Present when valid, and then always `true` (inactive keys are not valid)."},"expiresAt":{"type":["string","null"],"format":"date-time","description":"ISO-8601 expiry, or `null` for a key that does not expire. Present when valid."},"code":{"type":"string","enum":["invalid_api_key","missing_api_key"],"description":"Present when not valid. Through the gateway this is always `invalid_api_key` (see the 200 response); `missing_api_key` appears only when the function is called directly."},"error":{"type":"string","description":"Human-readable reason. Present when not valid."}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.

#### `GET /v1/orders/{orderId}`

- **summary:** Look up order status by ID
- **operationId:** `getOrder`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `orderId` (in path, required) — type `string`. 
- **response 200:** Order detail
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Not found

#### `GET /v1/mcp/tools`

- **summary:** List MCP tools
- **operationId:** `listMcpTools`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Tool catalog
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `GET /v1/entitlement`

- **summary:** Resolve the signed-in user's entitlement (plan + owned keys)
- **operationId:** `resolveEntitlement`
- **auth:** bearerAuth
- **description:** Returns the authenticated user's live entitlement resolved from Firestore: plan/tier/scopes (from `subscriptions/{accountId}`, accountId = Firebase Auth UID; defaults to the free plan), the API keys they own (prefixes/names only — never plaintext), and `unlinkedGuestKeys` (email-owned keys from a guest order not yet linked to this uid). Read-only. Authenticate with a Firebase ID token.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The user's entitlement — `application/json` schema: `{"type":"object","properties":{"accountId":{"type":"string"},"email":{"type":["string","null"]},"plan":{"type":"string"},"tier":{"type":"string","enum":["low","mid","high"]},"scopes":{"type":"array","items":{"type":"string"}},"monthlyCapUsd":{"type":"number"},"subscription":{"type":["object","null"]},"keys":{"type":"array","items":{"type":"object","properties":{"prefix":{"type":["string","null"]},"name":{"type":["string","null"]},"permissions":{"type":"array","items":{"type":"string"}},"source":{"type":["string","null"]},"createdAt":{"type":["string","null"]}}}},"unlinkedGuestKeys":{"type":"integer"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required (missing/invalid Firebase ID token)

#### `GET /v1/me/keys`

- **summary:** List the signed-in user's `cog_` API keys (prefixes only)
- **operationId:** `listMyApiKeys`
- **auth:** bearerAuth
- **description:** Returns the caller's own `cog_` completions keys (Firestore) — prefixes/names only, never plaintext. Authenticate with a Firebase ID token.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The user's keys — `application/json` schema: `{"type":"object","properties":{"keys":{"type":"array","items":{"type":"object"}},"canGenerate":{"type":"boolean"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required

#### `POST /v1/me/keys`

- **summary:** Mint a new `cog_` API key for the signed-in user
- **operationId:** `createInternalApiKey`
- **auth:** bearerAuth
- **description:** Mints a `cog_` completions key (Firestore, `completions:*` scopes) owned by the caller — for meta-proxy / API use. Returns the FULL key ONCE. Gated to verified `@cognitum.one` users. Authenticate with a Firebase ID token.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The minted key (full value returned once) — `application/json` schema: `{"type":"object","properties":{"apiKey":{"type":"string"},"prefix":{"type":"string"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Not a verified internal user

#### `POST /v1/me/session-keys`

- **summary:** Mint the browser console's short-lived session credential
- **operationId:** `issueConsoleSessionKey`
- **auth:** bearerAuth
- **description:** Issues the console's own 12-hour session credential (ADR-002), distinct from a standalone `cog_` key: the console never asks the user to paste one, and the credential is scoped to this browser session. Gated to verified `@cognitum.one` users. Authenticate with a Firebase ID token. Routed here since the website moved the call off the direct function origin; before that it was unrouted at this edge and returned `ROUTE_NOT_FOUND`.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The session credential. `key` is the full value and is returned ONCE — the server stores only a hash. Always `cache-control: private, no-store`.  — `application/json` schema: `{"type":"object","required":["id","key","prefix","name","permissions","expiresAt"],"properties":{"id":{"type":"string"},"key":{"type":"string"},"prefix":{"type":"string"},"name":{"type":"string"},"permissions":{"type":"array","items":{"type":"string"}},"expiresAt":{"type":"string","format":"date-time"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Not a verified internal user
- **response 405:** Method not allowed
- **response 409:** Source key conflict (e.g. invalid_source_rate_limit)
- **response 500:** Could not issue the session key

#### `GET /v1/me/sponsored-credit`

- **summary:** The signed-in user's sponsored (FreeTokens) credit
- **operationId:** `getMySponsoredCredit`
- **auth:** bearerAuth
- **description:** Account-scoped sponsored balance, keyed server-side by the caller's Firebase UID (FreeTokens ADR 0022) — nothing is passed. Always `cache-control: private, no-store`, on every path including errors. `ledgerStatus` is `available`, `empty`, or `unavailable` when the sponsored ledger could not be read at all. Authenticate with a Firebase ID token.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The caller's sponsored credit (zero and unavailable are both 200) — `application/json` schema: `{"type":"object","properties":{"availableMicroUsd":{"type":"integer"},"availableDisplay":{"type":"string"},"expiresAt":{"type":["string","null"],"format":"date-time"},"hasCredit":{"type":"boolean"},"ledgerStatus":{"type":"string","enum":["available","empty","unavailable"]},"latestGrant":{"type":["object","null"]}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 405:** Method not allowed
- **response 500:** Sponsored ledger could not be read

#### `POST /v1/me/access-token`

- **summary:** Mint a short-lived inference access token for the signed-in caller
- **operationId:** `mintAccessToken`
- **auth:** bearerAuth
- **description:** Mints a 10-minute Bearer token scoped to the caller's own org and workspace, used to call bearer-JWT-authenticated services (the MetaLLM/inference gateway) on the caller's behalf. Authenticated the same way as `GET /v1/me` — a session cookie (the console's path) or a Bearer token (the CLI's path). A Bearer-authed caller (e.g. the CLI, already pinned to one workspace by its session key exchange) has that exact workspace preserved in the minted token rather than falling back to the org default, so the token's scope always matches what `/v1/cli/services` admitted. No refresh semantics — callers simply re-call this endpoint when the minted token expires. Implemented in `services/identity/src/auth_web.rs::mint_access_token`.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** A short-lived Bearer token scoped to the caller's org and workspace — `application/json` schema: `{"type":"object","properties":{"access_token":{"type":"string"},"token_type":{"type":"string","enum":["Bearer"]},"expires_in":{"type":"integer"},"workspace_id":{"type":"string","format":"uuid"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** No session cookie or Bearer token, or no default org could be resolved

#### `POST /v1/orgs/{orgId}/inference`

- **summary:** Streaming model inference for an org (ADR-169)
- **operationId:** `runOrgInference`
- **auth:** bearerAuth
- **description:** Passthrough to services/inference (console repo). Accepts the short-lived Bearer token minted by `POST /v1/me/access-token` (`typ="inference"`, `sub` must equal `orgId`) or an ADR-025 product API key presented the same way, in `Authorization: Bearer`. Resolves residency/region and entitlement server-side, enforces a Redis token-bucket rate limit, and streams a completion over SSE: zero or more `chunk` events followed by one `done` event carrying token/cost/latency/region stats. Implemented in `services/inference/src/routes/inference.rs::infer`.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `orgId` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","required":["modelId","messages"],"properties":{"modelId":{"type":"string"},"systemPrompt":{"type":"string"},"messages":{"type":"array","items":{"type":"object","required":["role","content"],"properties":{"role":{"type":"string"},"content":{"type":"string"}}}},"temperature":{"type":"number"},"maxTokens":{"type":"integer"}}}`
- **response 200:** SSE stream: `chunk` events (`{ "text": string }`) then a final `done` event (`{ inputTokens, outputTokens, costUsd, latencyMs, region }`). — `text/event-stream` schema: `{"type":"string"}`
- **response 400:** Invalid request body (e.g. empty modelId) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing, invalid, or wrong-`typ` Bearer token
- **response 403:** Token org does not match :orgId, entitlement denied, or region outside the workspace's residency policy
- **response 429:** Rate limit exceeded (ADR-016 token bucket; fail-closed on a tier-lookup failure too)
- **response 502:** Upstream model provider failure

#### `GET /v1/me/cog-instances`

- **summary:** List the signed-in tenant's Cog Studio instances
- **operationId:** `cogInstancesList`
- **auth:** bearerAuth
- **description:** Returns only instances visible through the caller's server-resolved tenant membership and `cog.read` permission.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Tenant-scoped instances; an empty list is a successful answer — `application/json` schema: `{"type":"object","required":["instances","count"],"properties":{"instances":{"type":"array","items":{"type":"object"}},"count":{"type":"integer","minimum":0}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Internal access, tenant membership, or cog.read permission required
- **response 405:** Method not allowed

#### `POST /v1/me/cog-instances/operations`

- **summary:** Request a tenant-scoped Cog Studio lifecycle operation
- **operationId:** `cogInstanceOperation`
- **auth:** bearerAuth
- **description:** Validates the operation and tenant authority in the owning control-plane Function and records the attempt before execution.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object"}`
- **response 200:** Operation replayed or accepted
- **response 201:** Operation accepted
- **response 400:** Invalid operation request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Authentication required
- **response 403:** Internal access, tenant membership, or operation permission required
- **response 404:** Instance or immutable release not found
- **response 405:** Method not allowed
- **response 409:** Idempotency or lifecycle conflict
- **response 501:** The requested deployment driver is not implemented

#### `GET /v1/me/cog-operations`

- **summary:** List the signed-in tenant's Cog Studio operation history
- **operationId:** `cogOperationsList`
- **auth:** bearerAuth
- **description:** Returns attempted operations, including refusals, within the caller's server-resolved tenant.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Tenant-scoped operation history — `application/json` schema: `{"type":"object","required":["operations","count"],"properties":{"operations":{"type":"array","items":{"type":"object"}},"count":{"type":"integer","minimum":0}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Internal access, tenant membership, or cog.read permission required
- **response 405:** Method not allowed

#### `GET /v1/me/cog-proposals`

- **summary:** List the signed-in tenant's Cog Studio change proposals
- **operationId:** `cogProposalsList`
- **auth:** bearerAuth
- **description:** Optionally filters by `instance` without allowing the caller to widen the server-resolved tenant boundary.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `instance` (in query) — type `string`. 
- **response 200:** Tenant-scoped proposals — `application/json` schema: `{"type":"object","required":["proposals","count"],"properties":{"proposals":{"type":"array","items":{"type":"object"}},"count":{"type":"integer","minimum":0}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Internal access, tenant membership, or cog.read permission required
- **response 405:** Method not allowed

#### `POST /v1/me/cog-proposals`

- **summary:** Submit a governed Cog Studio change proposal
- **operationId:** `cogProposalSubmit`
- **auth:** bearerAuth
- **description:** Persists a validated proposal for the caller's server-resolved tenant; it does not directly execute a production mutation.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object"}`
- **response 200:** Idempotent proposal replay
- **response 201:** Proposal accepted
- **response 400:** Proposal validation failed Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Authentication required
- **response 403:** Internal access, tenant membership, or proposal permission required
- **response 405:** Method not allowed
- **response 409:** Stale base release or idempotency conflict

#### `PUT /v1/me/keys/{id}`

- **summary:** Rename or enable/disable the signed-in user's own `cog_` key
- **operationId:** `updateMyApiKey`
- **auth:** bearerAuth
- **description:** Updates one of the caller's own standalone `cog_` keys. Send `name` to rename it and/or `active` to enable/disable it — `active:false` is a REVERSIBLE revoke (the key stops authenticating but stays listed so it can be turned back on). Owner-scoped; only the caller's own keys. Authenticate with a Firebase ID token.
- **parameters:**
  - `id` (in path, required) — type `string`. The key's document id (from the `id` field of `GET /v1/me/keys`).
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","properties":{"name":{"type":"string","maxLength":60},"active":{"type":"boolean"}}}`
- **response 200:** The key was updated
- **response 400:** Nothing to update, or an empty name Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Authentication required
- **response 403:** Not authorized to modify this key
- **response 404:** Key not found

#### `DELETE /v1/me/keys/{id}`

- **summary:** Permanently delete the signed-in user's own `cog_` key
- **operationId:** `deleteMyApiKey`
- **auth:** bearerAuth
- **description:** Permanently deletes one of the caller's own standalone `cog_` keys (the key is gone, not just deactivated — use `PUT active:false` for a reversible revoke). Owner-scoped. Authenticate with a Firebase ID token.
- **parameters:**
  - `id` (in path, required) — type `string`. The key's document id (from the `id` field of `GET /v1/me/keys`).
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The key was deleted
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Authentication required
- **response 403:** Not authorized to delete this key
- **response 404:** Key not found

#### `POST /v1/mcp`

- **summary:** MCP endpoint (Streamable HTTP, OAuth-protected)
- **operationId:** `callMcp`
- **auth:** mcpOAuth or mcpOAuth
- **description:** Stateless MCP Streamable HTTP endpoint. POST a JSON-RPC request (or batch); the response is `application/json`. The same upstream is reachable anonymously at `/v1/mcp/sse` for the browser widget — this route is the OAuth-protected surface an MCP client (ChatGPT, Claude) connects to. `tools/call` requires `mcp:invoke`; discovery and read-only methods require `mcp:read`. A request the edge cannot classify requires `mcp:invoke`, fail-closed.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"description":"A JSON-RPC 2.0 request object, or an array of them.","oneOf":[{"type":"object","required":["jsonrpc","method"],"properties":{"jsonrpc":{"type":"string","enum":["2.0"]},"id":{"oneOf":[{"type":"string"},{"type":"integer"}]},"method":{"type":"string"},"params":{"type":"object","additionalProperties":true}}},{"type":"array","items":{"type":"object","additionalProperties":true}}]}`
- **response 200:** JSON-RPC response
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid access token. Carries `WWW-Authenticate` with `resource_metadata`.
- **response 403:** Token valid but lacks the scope this call requires (`insufficient_scope`).

#### `GET /v1/mcp`

- **summary:** Not allowed — this endpoint is stateless
- **operationId:** `getMcpNotAllowed`
- **auth:** none
- **description:** Documented so the behaviour is discoverable rather than surprising. The upstream speaks stateless Streamable HTTP and has no server-initiated stream to open, so a GET is refused immediately instead of hanging a client that expects the deprecated HTTP+SSE transport.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 405:** Method not allowed. `Allow: POST, OPTIONS`.

#### `POST /v1/chatgpt/mcp`

- **summary:** MCP endpoint, public app surface (Streamable HTTP, OAuth-protected)
- **operationId:** `callPublicMcp`
- **auth:** mcpOAuth or mcpOAuth
- **description:** The reduced MCP surface published for consumer app-store distribution. Admission is IDENTICAL to `/v1/mcp` — same authorization server, same audience binding, same `mcp:read` / `mcp:invoke` classification, same fail-closed default — and the tool set is strictly smaller. No tool advertised here accepts a password, API key, access token, private key or invite code as an input field, and none mints, revokes or enumerates a credential; the excluded names and the reason for each are published in the `toolPolicy.excludedTools` map of this endpoint's `GET` descriptor. `tools/call` naming an excluded tool is refused at the edge with `TOOL_NOT_ON_THIS_SURFACE`, so the listing and the callable set cannot diverge. `/v1/mcp` is unaffected by any of this and keeps its full tool set.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"description":"A JSON-RPC 2.0 request object, or an array of them.","oneOf":[{"type":"object","required":["jsonrpc","method"],"properties":{"jsonrpc":{"type":"string","enum":["2.0"]},"id":{"oneOf":[{"type":"string"},{"type":"integer"}]},"method":{"type":"string"},"params":{"type":"object","additionalProperties":true}}},{"type":"array","items":{"type":"object","additionalProperties":true}}]}`
- **response 200:** JSON-RPC response
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid access token. Carries `WWW-Authenticate` with `resource_metadata`.
- **response 403:** Token valid but lacks the scope this call requires, or names a tool this surface excludes.

#### `GET /v1/chatgpt/mcp`

- **summary:** Public discovery descriptor for the app surface
- **operationId:** `getPublicMcpDescriptor`
- **auth:** none
- **description:** Unauthenticated discovery, for the same reason RFC 9728 metadata is public: this document is what tells a client the endpoint exists, which transport it speaks, how to obtain a token, and where the privacy, terms and support pages are. Putting it behind the credential it explains how to obtain would be a circular door. It carries no tool list — call `tools/list` for that — but it does carry the exclusion policy, so a reviewer can check the published policy against a real listing.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Endpoint descriptor, registry entry, policy links and the tool-exclusion map.
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.

#### `GET /v1/mcp/sse`

- **summary:** MCP SSE stream
- **operationId:** `streamMcpSse`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Server-sent events stream
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `POST /v1/seed/register`

- **summary:** Register a Seed device
- **operationId:** `registerSeedDevice`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["deviceId","publicKey"],"properties":{"deviceId":{"type":"string","format":"uuid"},"publicKey":{"type":"string","description":"Base64 Ed25519 public key"},"firmware":{"type":"string"}}}`
- **response 200:** Registered
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 409:** deviceId already registered with different publicKey

#### `POST /v1/seed/heartbeat`

- **summary:** Heartbeat with health metrics
- **operationId:** `seedHeartbeat`
- **auth:** ed25519
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","properties":{"uptime_secs":{"type":"integer"},"free_memory_kb":{"type":"integer"},"total_vectors":{"type":"integer"},"epoch":{"type":"integer"},"wifi_ip":{"type":"string"},"version":{"type":"string"}}}`
- **response 200:** Acknowledged
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid signature

#### `POST /v1/seed/analytics`

- **summary:** Report Seed device analytics/telemetry
- **operationId:** `seedAnalytics`
- **auth:** ed25519
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Device analytics batch"}`
- **response 200:** Recorded
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid signature

#### `POST /v1/seed/event`

- **summary:** Report a Seed app event
- **operationId:** `seedAppEvent`
- **auth:** ed25519
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"App event payload"}`
- **response 200:** Recorded
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid signature

#### `GET /v1/seed/check`

- **summary:** Check for firmware updates
- **operationId:** `checkSeedUpdate`
- **auth:** ed25519
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `current` (in query, required) — type `string`. 
  - `channel` (in query) — type `string` enum ["stable", "beta"] default "stable". 
- **response 200:** Update availability — `application/json` schema: `{"type":"object","properties":{"available":{"type":"boolean"},"latest":{"type":"string"},"size_bytes":{"type":"integer"},"sha256":{"type":"string"},"manifest_sig":{"type":"string"},"url":{"type":"string"}}}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Invalid signature

#### `GET /v1/seed/firmware/{version}`

- **summary:** Download firmware binary
- **operationId:** `downloadSeedFirmware`
- **auth:** ed25519
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `version` (in path, required) — type `string`. 
- **response 200:** Firmware binary — `application/octet-stream` schema: `{}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 404:** Version not found

#### `POST /v1/evolve`

- **summary:** Run one self-improvement (policy-evolution) round — SHADOW; never auto-serves
- **operationId:** `evolveRun`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Candidate genome registered SHADOW with the gate decision + evidence
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 402:** Budget exhausted

#### `POST /v1/learn`

- **summary:** Run one managed learning round — SHADOW; never auto-serves
- **operationId:** `learnRun`
- **auth:** apiKey
- **description:** The sibling of /v1/evolve, built by the same handler factory and differing only in the scope it demands (`learn:run` rather than `evolve:run`). Like /v1/evolve it runs a full candidate-generation and holdout-evaluation loop, so it is long-running.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Candidate registered SHADOW with the gate decision + evidence
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 402:** Budget exhausted
- **response 403:** The key lacks the `learn:run` scope (`scope_insufficient`)

#### `GET /v1/evolve/lineage`

- **summary:** The promoted operating-policy lineage (git-for-policies)
- **operationId:** `evolveLineage`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Lineage commits current → immutable root
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/flywheel/status`

- **summary:** Flywheel status — generations, verified/anchor-surviving improvements, gate fingerprint
- **operationId:** `flywheelStatus`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Flywheel status snapshot
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `POST /v1/flywheel/gate`

- **summary:** Evaluate the FROZEN promotion rule over a baseline+candidate score (re-executable)
- **operationId:** `flywheelGate`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Promotion decision + reasons + gate fingerprint
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `POST /v1/microlora/evolve`

- **summary:** Run one MicroLoRA/SONA adaptation round → distill → FROZEN gate → SHADOW-register (never auto-serves)
- **operationId:** `microloraEvolve`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Candidate registered SHADOW with the gate decision + evidence
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 402:** Budget exhausted

#### `GET /v1/microlora/status`

- **summary:** MicroLoRA flywheel service status (rounds, verdicts, gate fingerprint)
- **operationId:** `microloraStatus`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** MicroLoRA service status snapshot
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/microlora/lineage`

- **summary:** The promoted MicroLoRA adaptation lineage (git-for-adaptations)
- **operationId:** `microloraLineage`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Lineage of shadow-registered MicroLoRA candidates
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `DELETE /v1/training-data`

- **summary:** Purge this tenant's not-yet-processed consent-captured training rows
- **operationId:** `deleteTrainingData`
- **auth:** apiKey
- **description:** Tenant self-service deletion (ADR-258). Strictly scoped to the calling key's own tenant — the target is derived from the verified credential, never from the request — so no dedicated scope is required beyond a valid key. Rows already processed into a candidate are not reachable by this path.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Purge accepted, with the number of rows removed
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/oak/config`

- **summary:** Read this tenant's OaK reward policy
- **operationId:** `getOakConfig`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The tenant's reward policy, within platform bounds
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:read` scope (`scope_insufficient`)

#### `PUT /v1/oak/config`

- **summary:** Set this tenant's OaK reward policy, clamped to platform bounds
- **operationId:** `putOakConfig`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The stored policy after platform clamping
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:write` scope (`scope_insufficient`)

#### `PUT /v1/oak/options`

- **summary:** Create an OaK option — SHADOW only, never auto-serves
- **operationId:** `putOakOption`
- **auth:** apiKey
- **description:** Create-only despite the PUT verb. Option identifiers are immutable: re-submitting an existing `option_id` is refused rather than updated, so a new version needs a new identifier. The write is atomic, so two requests racing the same id cannot both win.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 201:** The option, stored in shadow — `serving_changed` is always false
- **response 400:** The option or its bounded policy is incomplete (`invalid_request`) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:write` scope (`scope_insufficient`)
- **response 409:** `option_exists` — identifiers are immutable; or `option_limit` — the tenant is at its 256-option ceiling

#### `POST /v1/oak/options/rank`

- **summary:** Rank the tenant's registered options (harness plus model)
- **operationId:** `rankOakOptions`
- **auth:** apiKey
- **description:** Requires `oak:read` for a normal ranking. Setting `include_shadow: true` in the body escalates the requirement to `oak:admin`, so the same path can answer 403 for a key that ranks successfully without it.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Ranked options plus `mode` (production or shadow); `serving_changed` is always false
- **response 400:** A bounded `situation` is required (`invalid_request`) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks `oak:read`, or `oak:admin` when `include_shadow` is true
- **response 422:** `oak_engine_rejected`
- **response 503:** `oak_engine_unavailable`

#### `POST /v1/oak/receipts`

- **summary:** Ingest a verified or delayed outcome receipt
- **operationId:** `ingestOakReceipt`
- **auth:** apiKey
- **description:** The normal success is **202**, not 200 — learning is asynchronous, so acceptance is not completion. A 200 means this trajectory was already observed; the two statuses are the idempotency signal, so treat both as success and only 202 as new work.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Duplicate — this trajectory was already observed
- **response 202:** Receipt accepted, with `trajectory_id` and `learning_status`
- **response 400:** The trajectory receipt is incomplete (`invalid_request`) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:write` scope (`scope_insufficient`)
- **response 422:** `oak_engine_rejected` — the engine refused the receipt
- **response 503:** `oak_engine_unavailable`

#### `GET /v1/oak/receipts/{id}`

- **summary:** Read a receipt's tenant-scoped learning status
- **operationId:** `getOakReceipt`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** The receipt and its learning status
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:read` scope (`scope_insufficient`)
- **response 404:** No such receipt for this tenant

#### `POST /v1/oak/promotions/evaluate`

- **summary:** Evaluate the FROZEN promotion rule over a candidate
- **operationId:** `evaluateOakPromotion`
- **auth:** apiKey
- **description:** Evaluating does not change serving — `serving_changed` is always false, and promotion remains a separate act through the Flywheel authority. It is **not** free of side effects, however: the submitted candidate is persisted before it is evaluated, so this is not a read-only probe and re-submitting a candidate id overwrites the stored one.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** The decision and its reasons; the candidate has been stored, nothing is promoted
- **response 400:** The promotion candidate is not a bounded candidate (`invalid_request`) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:admin` scope (`scope_insufficient`)
- **response 422:** `oak_engine_rejected`
- **response 503:** `oak_engine_unavailable`

#### `POST /v1/oak/policies/compile`

- **summary:** Compile a production option into a SIGNED executable policy envelope
- **operationId:** `compileOakPolicy`
- **auth:** apiKey
- **description:** The response is signed — `{ signed_policy, signed: true }`. Signing is what makes the envelope executable by a harness, so this is a higher-privilege result than the `oak:read` scope suggests; treat the response as a credential-bearing artifact. Only an option already at `production` status can be compiled. `serving_changed` is still false: compiling does not promote anything.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** `{ signed_policy, signed: true, serving_changed: false }`
- **response 400:** `option_id` and `policy_version` are required and must be safe ids (`invalid_request`) Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** The key lacks the `oak:read` scope (`scope_insufficient`)
- **response 409:** `option_not_production` — only a current production option can be compiled
- **response 422:** `oak_engine_rejected`
- **response 503:** `oak_engine_unavailable`, or `platform_signing_unavailable` when stable platform signing is not configured

#### `GET /v1/webhooks/public-key`

- **summary:** The platform Ed25519 public key used to sign webhook deliveries + gate receipts
- **operationId:** `webhookPublicKey`
- **auth:** none
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Base64 SPKI DER Ed25519 public key + algorithm
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 429:** Application limit or edge ban; an edge HTML 429 means a 120-second ban

#### `POST /v1/webhooks`

- **summary:** Register a webhook subscription (signed, data-free deliveries)
- **operationId:** `registerWebhook`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Webhook registered
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/webhooks`

- **summary:** List the caller's webhook subscriptions
- **operationId:** `listWebhooks`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Registered webhooks for the tenant
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/webhooks/{id}/deliveries`

- **summary:** Delivery telemetry (dead-letter records) for a webhook
- **operationId:** `listWebhookDeliveries`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Delivery / dead-letter records (tenant-scoped)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 404:** Not found or not owned by the caller

#### `DELETE /v1/webhooks/{id}`

- **summary:** Delete a webhook subscription
- **operationId:** `deleteWebhook`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Deleted
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 404:** Not found or not owned by the caller

#### `PUT /v1/brain`

- **summary:** Upload a signed tenant brain as a SHADOW overlay
- **operationId:** `uploadBrain`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Registered as SHADOW (does not serve until promoted)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:write

#### `GET /v1/brain/export`

- **summary:** Export the caller tenant's current tuning as a signed brain
- **operationId:** `exportBrain`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Signed brain manifest (JSON)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:read

#### `POST /v1/brain/promote`

- **summary:** Promote the SHADOW brain → PROMOTED if it clears the tenant holdout gate
- **operationId:** `promoteBrain`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Promotion decision + reasons (a failing gate is 200 + reasons)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:write

#### `POST /v1/brain/rollback`

- **summary:** Instantly roll back to the prior promoted brain (COW)
- **operationId:** `rollbackBrain`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Rolled back to prior promoted brain
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:write

#### `GET /v1/brain/lineage`

- **summary:** The tenant's brain witness / audit chain
- **operationId:** `brainLineage`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Register/promote/rollback transitions anchored to the signed policy digest
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:read

#### `POST /v1/brain/install`

- **summary:** Install a signed FEDERATED brain into the caller's tenant as SHADOW
- **operationId:** `installBrain`
- **auth:** apiKey
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Federated brain installed SHADOW (promote on your own holdout to serve)
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks brain:write

#### `GET /v1/whoami`

- **summary:** Introspect the calling credential — account id, credential type, isolation
- **operationId:** `whoAmI`
- **auth:** apiKey or cognitumOAuth
- **description:** The account id is derived exclusively from the verified credential; no request header or query parameter can select another tenant. No scope beyond a valid credential is required.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** account_id, credential_type and tenant_isolated for the calling key
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key

#### `GET /v1/models`

- **summary:** List the served Cognitum model tiers
- **operationId:** `listModels`
- **auth:** apiKey or identityBearer
- **description:** Accepts either a `cog_` API key or a scoped browser-console Identity JWT. The returned catalog is the runtime source of truth; clients must not duplicate model IDs.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** cognitum-auto/low/mid/high model list — `application/json` schema: `{"type":"object","properties":{"object":{"type":"string"},"data":{"type":"array","items":{"type":"object","properties":{"id":{"type":"string"},"object":{"type":"string"}}}}}}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/chat/completions`

- **summary:** OpenAI-compatible Chat Completions (tiered, metered; SSE when stream=true)
- **operationId:** `createChatCompletion`
- **auth:** apiKey or cognitumOAuth
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["model","messages"],"properties":{"model":{"type":"string","enum":["cognitum-auto","cognitum-low","cognitum-mid","cognitum-high","cognitum-low-agent"]},"messages":{"type":"array","items":{"type":"object","properties":{"role":{"type":"string","enum":["system","user","assistant","tool"]},"content":{}}}},"max_tokens":{"type":"integer"},"temperature":{"type":"number"},"stream":{"type":"boolean"},"tools":{"type":"array","items":{"type":"object"}}}}`
- **response 200:** Chat completion (or an SSE stream) — `application/json` schema: `{"type":"object","description":"OpenAI/Anthropic-shaped completion; includes an x_cognitum block","properties":{"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"},"pii":{"type":"integer"},"secret":{"type":"integer"}}},"by_severity":{"type":"object","description":"Finding counts by severity. Required upstream whenever `safety` is present.","properties":{"low":{"type":"integer"},"medium":{"type":"integer"},"high":{"type":"integer"}}},"findings":{"type":"array","descripti …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/completions`

- **summary:** OpenAI-compatible legacy Completions
- **operationId:** `createCompletion`
- **auth:** apiKey or cognitumOAuth
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["model","prompt"],"properties":{"model":{"type":"string","enum":["cognitum-auto","cognitum-low","cognitum-mid","cognitum-high"]},"prompt":{"type":"string"},"max_tokens":{"type":"integer"},"temperature":{"type":"number"},"stream":{"type":"boolean"}}}`
- **response 200:** Completion — `application/json` schema: `{"type":"object","description":"OpenAI/Anthropic-shaped completion; includes an x_cognitum block","properties":{"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"},"pii":{"type":"integer"},"secret":{"type":"integer"}}},"by_severity":{"type":"object","description":"Finding counts by severity. Required upstream whenever `safety` is present.","properties":{"low":{"type":"integer"},"medium":{"type":"integer"},"high":{"type":"integer"}}},"findings":{"type":"array","descripti …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/messages`

- **summary:** Anthropic-compatible Messages API (tiered, metered; SSE when stream=true)
- **operationId:** `createMessage`
- **auth:** apiKey or cognitumOAuth
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["model","messages","max_tokens"],"properties":{"model":{"type":"string","enum":["cognitum-auto","cognitum-low","cognitum-mid","cognitum-high"]},"messages":{"type":"array","items":{"type":"object"}},"max_tokens":{"type":"integer"},"system":{"type":"string"},"temperature":{"type":"number"},"stream":{"type":"boolean"}}}`
- **response 200:** Message (or an SSE stream) — `application/json` schema: `{"type":"object","description":"OpenAI/Anthropic-shaped completion; includes an x_cognitum block","properties":{"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"},"pii":{"type":"integer"},"secret":{"type":"integer"}}},"by_severity":{"type":"object","description":"Finding counts by severity. Required upstream whenever `safety` is present.","properties":{"low":{"type":"integer"},"medium":{"type":"integer"},"high":{"type":"integer"}}},"findings":{"type":"array","descripti …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/messages/count_tokens`

- **summary:** Anthropic-compatible token counting
- **operationId:** `countTokens`
- **auth:** apiKey or cognitumOAuth
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["model","messages","max_tokens"],"properties":{"model":{"type":"string","enum":["cognitum-auto","cognitum-low","cognitum-mid","cognitum-high"]},"messages":{"type":"array","items":{"type":"object"}},"max_tokens":{"type":"integer"},"system":{"type":"string"},"temperature":{"type":"number"},"stream":{"type":"boolean"}}}`
- **response 200:** Token count — `application/json` schema: `{"type":"object","properties":{"input_tokens":{"type":"integer"}}}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/responses`

- **summary:** OpenAI-compatible Responses API
- **operationId:** `createResponse`
- **auth:** apiKey or cognitumOAuth
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["model","input"],"properties":{"model":{"type":"string","enum":["cognitum-auto","cognitum-low","cognitum-mid","cognitum-high"]},"input":{},"max_output_tokens":{"type":"integer"},"stream":{"type":"boolean"}}}`
- **response 200:** Response — `application/json` schema: `{"type":"object","description":"OpenAI/Anthropic-shaped completion; includes an x_cognitum block","properties":{"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"},"pii":{"type":"integer"},"secret":{"type":"integer"}}},"by_severity":{"type":"object","description":"Finding counts by severity. Required upstream whenever `safety` is present.","properties":{"low":{"type":"integer"},"medium":{"type":"integer"},"high":{"type":"integer"}}},"findings":{"type":"array","descripti …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/embeddings`

- **summary:** Managed self-hosted embeddings (ADR-218)
- **operationId:** `createEmbeddings`
- **auth:** apiKey
- **description:** Requires scope: embeddings:run. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"OpenAI-compatible embeddings request: { model, input }"}`
- **response 200:** Embeddings — `application/json` schema: `{"type":"object","properties":{"data":{"type":"array","items":{"type":"object"}},"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"},"pii":{"type":"integer"},"secret":{"type":"integer"}}},"by_severity":{"type":"object","description":"Finding counts by severity. Required upstream whenever `safety` is present.","properties":{"low":{"type":"integer"},"medium":{"type":"integer"},"high":{"type":"integer"}}},"findings":{"type":"array","description":"Redaction-safe finding lis …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/computer-use/locate`

- **summary:** Locate a UI element in a screenshot (ADR-275)
- **operationId:** `locateComputerUse`
- **auth:** apiKey
- **description:** Requires scope: computer_use:run, or any completions scope. Takes a base64 PNG/JPEG screenshot plus a natural-language instruction and returns one click point, both normalised (0-1) and in source pixels. Request bodies up to 16 MiB are accepted on this path.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","required":["image","instruction"],"properties":{"image":{"type":"string","description":"Base64-encoded PNG or JPEG screenshot."},"instruction":{"type":"string","description":"Natural-language target, e.g. \"the Save button\"."}}}`
- **response 200:** Located point — `application/json` schema: `{"type":"object","properties":{"point":{"type":"object","properties":{"x":{"type":"number"},"y":{"type":"number"}},"description":"Normalised 0-1 coordinates."},"pixel":{"type":"object","properties":{"x":{"type":"integer"},"y":{"type":"integer"}},"description":"Coordinates in source-image pixels."},"image":{"type":"object","properties":{"width":{"type":"integer"},"height":{"type":"integer"},"format":{"type":"string"}}},"x_cognitum":{"type":"object","description":"Namespaced response-extension block on every completions/messages/responses reply — the Cognitum\ntiered-routing receipt. Raw vendor model IDs are never leaked; only the resolved cognitum tier/model.\n","properties":{"request_id":{"type":"string"},"resolved_tier":{"type":"string","description":"The capability/price tier the request resolved to (low|mid|high|safety)"},"resolved_model":{"type":"string","description":"The cognitum model id served (e.g. cognitum-mid) — never a raw vendor id"},"escalated":{"type":"boolean","description":"True if escalated to a higher tier than requested"},"cap_degraded":{"type":"boolean","description":"True if a budget/rate cap forced a lower tier than requested"},"routing_reason":{"type":"string"},"price_usd":{"type":"number","description":"Metered price for this request in USD"},"cache":{"type":"string","enum":["hit","miss"],"description":"Response-cache disposition (absent when caching is off)"},"fallback_used":{"type":"boolean","description":"True if an intra-tier failover changed the underlying vendor model (tier/price unchanged)"},"breaker":{"type":"object","description":"ADR-211 §2.2 — circuit-breaker health, present only while a breaker is OPEN or HALF_OPEN. The only externally visible signal of provider degradation. ID-free by design: counts only, never the vendor-model roster.","properties":{"open":{"type":"integer"},"half_open":{"type":"integer"}}},"safety":{"type":"object","description":"ADR-215 — guardrails scan summary. Present ONLY when the key holds `safety:scan` and the request was scanned; absent for all other traffic. Redaction-safe descriptors and counts only — never the matched PII or secret. Branch on `action`.","properties":{"scanned":{"type":"boolean","enum":[true]},"mode":{"type":"string"},"action":{"type":"string","enum":["pass","block","warn","redact"]},"scope":{"type":"array","description":"Which surfaces were scanned.","items":{"type":"string","enum":["input","output"]}},"counts":{"type":"object","properties":{"injection":{"type":"integer"}, …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 413:** Screenshot exceeds the 16 MiB body limit
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `GET /v1/usage`

- **summary:** Per-tenant usage, cost, and tier-mix analytics
- **operationId:** `getUsage`
- **auth:** apiKey or cognitumOAuth or identityBearer
- **description:** Requires analytics:read or a completions scope. Browser Identity JWTs are account-bound server-side. Rollups are eventually consistent and expose explicit freshness instead of fabricating zeroes.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `from` (in query) — type `string`. Inclusive UTC month; defaults to `to`.
  - `to` (in query) — type `string`. Inclusive UTC month; defaults to current month.
  - `group_by` (in query) — type `string`. Comma-separated `model`, `provider`, and/or `period`.
  - `include` (in query) — type `string`. Comma-separated `requests` and/or `rate_limits`.
  - `request_limit` (in query) — type `integer` default 25. 
  - `request_cursor` (in query) — type `string`. Opaque cursor returned by the previous request page.
- **response 200:** Usage analytics — `application/json` schema: `{"type":"object","description":"Tenant-scoped MetaLLM usage read model. Property names match the live JSON contract.","required":["accountId","periodStart","periodEnd","totals","freshness","tierMix","escalationRate","cache","fallbackRate","adviceReads","evolveLegs","emptyBilledRate"],"properties":{"accountId":{"type":"string","description":"Derived exclusively from the verified credential."},"periodStart":{"type":"string","pattern":"^\\d{4}-\\d{2}$"},"periodEnd":{"type":"string","pattern":"^\\d{4}-\\d{2}$"},"totals":{"type":"object","required":["requests","promptTokens","completionTokens","totalTokens","costUsd"],"additionalProperties":false,"properties":{"requests":{"type":"integer","minimum":0},"promptTokens":{"type":"integer","minimum":0},"completionTokens":{"type":"integer","minimum":0},"totalTokens":{"type":"integer","minimum":0},"costUsd":{"type":"number","minimum":0}}},"freshness":{"type":"object","description":"Three independent signals. Completeness is requested-period coverage, dataAge is based on the latest source usage event, and pipelineHealth comes only from durable monitor evidence. Old tenant data alone never implies a delayed pipeline.","required":["state","rollupUpdatedAtMs","aggregationLagMs","missingPeriods","completeness","dataAge","pipelineHealth"],"properties":{"state":{"type":"string","enum":["complete","partial","empty"],"description":"Legacy rollup-presence state retained for compatibility. It is not an alias for completeness.state: existing rollups can make this `complete` while monitor-era coverage is still `unknown`."},"rollupUpdatedAtMs":{"type":["integer","null"],"minimum":0},"aggregationLagMs":{"type":["integer","null"],"minimum":0,"description":"Legacy rollup-processing age; not pipeline health."},"missingPeriods":{"type":"array","items":{"type":"string","pattern":"^\\d{4}-\\d{2}$"}},"completeness":{"type":"object","description":"`complete` has no missing periods; `partial` and `empty` name at least one requested period that has no rollup. `unknown` is reserved for a producer that cannot determine coverage.","required":["state","missingPeriods"],"properties":{"state":{"type":"string","enum":["complete","partial","empty","unknown"]},"missingPeriods":{"type":"array","items":{"type":"string","pattern":"^\\d{4}-\\d{2}$"}}},"oneOf":[{"required":["state"],"properties":{"state":{"const":"complete"},"missingPeriods":{"maxItems":0}}},{"required":["state"],"properties":{"state":{"const":"partial"},"missingPeriods":{"minItems":1}}},{" …(truncated; full schema in raw openapi.json)`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/guidance`

- **summary:** Optimization advisory agent (modes: explain | recommend | operate)
- **operationId:** `createGuidance`
- **auth:** apiKey
- **description:** Requires scope: guidance:read. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ mode: explain|recommend|operate, context: {...} }"}`
- **response 200:** Guidance advisory — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/guidance/proposals/{id}/approve`

- **summary:** Record an approval or rejection receipt for a signed guidance proposal
- **operationId:** `approveGuidanceProposal`
- **auth:** apiKey
- **description:** Requires scope: guidance:read, analytics:read, or any completions:* scope. Records a signed verdict receipt only; control-plane mutation remains upstream approval-worker gated.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ decision: approved|rejected }"}`
- **response 200:** Verdict receipt recorded — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request or proposal signature Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 404:** Proposal not found or not owned by the caller
- **response 409:** Proposal already decided
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/batches`

- **summary:** Submit an async batch job
- **operationId:** `createBatch`
- **auth:** apiKey
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Batch submission (input file / inline requests)"}`
- **response 200:** Batch created — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `GET /v1/batches/{id}`

- **summary:** Poll an async batch job status
- **operationId:** `getBatch`
- **auth:** apiKey
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Batch status — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `GET /v1/batches/{id}/output`

- **summary:** Fetch async batch results
- **operationId:** `getBatchOutput`
- **auth:** apiKey
- **description:** Requires scope: completions:low|mid|high. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Batch output
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/collab/threads`

- **summary:** Create or append to a tenant collaboration thread
- **operationId:** `createCollabThread`
- **auth:** apiKey
- **description:** Requires scope: collab:write. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Thread creation or append request"}`
- **response 200:** Thread updated — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `GET /v1/collab/threads`

- **summary:** List tenant collaboration threads
- **operationId:** `listCollabThreads`
- **auth:** apiKey
- **description:** Requires scope: collab:read. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Tenant thread list — `application/json` schema: `{"type":"object"}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `POST /v1/collab/threads/{id}`

- **summary:** Post an item (agent work / proposed action) to a thread
- **operationId:** `postCollabThreadItem`
- **auth:** apiKey
- **description:** Requires scope: collab:write. Submits a proposal to the thread board — never signs a decision (human deciders retain that authority).
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ kind, summary }"}`
- **response 201:** Item posted — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 404:** Thread not found
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `GET /v1/collab/threads/{id}`

- **summary:** Fetch a tenant collaboration thread
- **operationId:** `getCollabThread`
- **auth:** apiKey
- **description:** Requires scope: collab:read. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Collaboration thread — `application/json` schema: `{"type":"object"}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 404:** Thread not found
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `GET /v1/collab/stream`

- **summary:** Stream tenant collaboration events
- **operationId:** `streamCollabEvents`
- **auth:** apiKey
- **description:** Requires scope: collab:read. Server-sent events stream; response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **response 200:** Server-sent events stream
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `POST /v1/collab/community`

- **summary:** Publish a data-free community collaboration note
- **operationId:** `publishCollabCommunity`
- **auth:** apiKey
- **description:** Requires scope: collab:write. The upstream refuses PII/secrets rather than silently stripping them.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Community collaboration note"}`
- **response 200:** Community note accepted — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request or refused unsafe content Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban
- **response 503:** Collaboration backend not configured

#### `POST /v1/vectors/{namespace}`

- **summary:** Upsert vectors into a tenant namespace
- **operationId:** `upsertVectors`
- **auth:** apiKey
- **description:** Requires scope: vector:write. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `namespace` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ vectors: [{ id, values, metadata }] }"}`
- **response 200:** Upserted — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/vectors/{namespace}/query`

- **summary:** Similarity query a tenant namespace
- **operationId:** `queryVectors`
- **auth:** apiKey
- **description:** Requires scope: vector:read. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `namespace` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ vector | text, topK }"}`
- **response 200:** Matches — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `DELETE /v1/vectors/{namespace}/{id}`

- **summary:** Delete a vector
- **operationId:** `deleteVector`
- **auth:** apiKey
- **description:** Requires scope: vector:write. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `namespace` (in path, required) — type `string`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Deleted
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/pods/spawn`

- **summary:** Spawn a Darwin Loop Engine pod
- **operationId:** `spawnPod`
- **auth:** apiKey
- **description:** Requires scope: pods:spawn. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Pod spawn spec"}`
- **response 200:** Pod spawned — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `GET /v1/pods/{id}`

- **summary:** Poll a pod
- **operationId:** `getPod`
- **auth:** apiKey
- **description:** Requires scope: pods:spawn. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Pod status — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/pods/{id}/run`

- **summary:** Run an ephemeral pod to completion
- **operationId:** `runPod`
- **auth:** apiKey
- **description:** Requires scope: pods:spawn. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Run inputs"}`
- **response 200:** Run result — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/pods/{id}/cancel`

- **summary:** Cancel a pod — terminal stop and reservation release
- **operationId:** `cancelPod`
- **auth:** apiKey
- **description:** Requires scope: pods:spawn. Idempotent — cancelling an already-terminal pod returns already_terminal: true. Releases any held budget reservation.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **response 200:** Pod cancelled (or already terminal) — `application/json` schema: `{"type":"object"}`
- **response 400:** The supplied `X-Request-Id` is unsafe or exceeds 128 characters.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 404:** Pod not found, or owned by another account

#### `POST /v1/pods/{id}/approve`

- **summary:** Submit a human approval-gate verdict
- **operationId:** `approvePod`
- **auth:** apiKey
- **description:** Requires scope: pods:approve. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"{ approved: boolean, reason }"}`
- **response 200:** Verdict recorded
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/pods/{id}/conformance`

- **summary:** Ingest a QE conformance bundle
- **operationId:** `ingestConformance`
- **auth:** apiKey
- **description:** Requires scope: pods:conformance. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
  - `id` (in path, required) — type `string`. 
- **request body** (`application/json`, required): `{"type":"object","description":"QE conformance bundle"}`
- **response 200:** Ingested
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

#### `POST /v1/bench/evaluate`

- **summary:** AgentiCow behavioral evaluation
- **operationId:** `benchEvaluate`
- **auth:** apiKey
- **description:** Requires scope: bench:run. Response carries the x_cognitum routing receipt where applicable.
- **parameters:**
  - `X-Request-Id` (in header) — type `string`. Optional caller correlation ID. Valid values are 1-128 characters using letters, digits, dot, underscore, colon, slash, or hyphen. When omitted, the gateway generates one. The canonical value is forwarded upstream for log and metering correlation and returned in both `X-Request-Id` and the compatibility alias `X-Cognitum-Request-Id`. 
- **request body** (`application/json`, required): `{"type":"object","description":"Bench evaluation spec"}`
- **response 200:** Evaluation result — `application/json` schema: `{"type":"object"}`
- **response 400:** Invalid request Also returned when X-Request-Id is invalid; see components.responses.InvalidRequestId.
- **response 401:** Missing or invalid API key
- **response 403:** Key lacks the required scope
- **response 429:** Inspect response: an application JSON budget-cap response is non-retryable; an edge HTML 429 means a 120-second ban

### Component schema names

`ApiKeyVerification`, `HealthResponse`, `Product`, `XCognitum`, `Usage`, `UsageSummaryBucket`, `UsageProjectionBucket`, `TierMixEntry`, `UsagePeriodBucket`, `UsageRequestMetadata`, `RateLimitSnapshot`, `Error`, `Space`, `SpaceEvent`, `SpatialResource`, `SpatialWrite`, `SpatialList`

Full document saved verbatim at `docs/raw/website/subdomains/api.cognitum.one_v1_openapi.json` (JSON, 194 KB) and `api.cognitum.one_openapi.yaml` (YAML, 267 KB).


## Appendix V — Claude Code plugin marketplace manifest (marketplace.json) — summary + non-cog plugins verbatim

Source: https://cognitum.one/marketplace.json

`name` `cognitum` · `version` `2.0.0` · `$schema` `https://json.schemastore.org/claude-code-marketplace.json` · owner `{"name": "Cognitum", "email": "hello@cognitum.one", "url": "https://cognitum.one"}` · 106 plugins.

**description:** Cognitum platform plugins — MCP tools for the cognitum.one stack (Seed catalog, leads, orders, support, fleet, docs) plus one Claude Code plugin per published cog.

### Plugins that are not per-cog wrappers (verbatim)

```json
[
  {
    "name": "cognitum-mcp",
    "description": "Adds the Cognitum cloud MCP server (https://api.cognitum.one/v1/mcp/sse) — exposes 8 tools: health_check, catalog_browse, lead_subscribe, order_status, contact_send, security_verify, fleet_status, docs_search.",
    "version": "1.0.0",
    "category": "tools",
    "tags": [
      "mcp",
      "cognitum",
      "cloud",
      "crm"
    ],
    "source": {
      "source": "github",
      "repo": "cognitum-one/cognitum-claude-plugin"
    },
    "homepage": "https://cognitum.one",
    "license": "Proprietary"
  },
  {
    "name": "cognitum-seed",
    "description": "Local Cognitum Seed device plugin — 114 MCP tools, 8 slash commands (pair, status, wifi, ota, thermal, store, snapshot, cluster), guided installer agent, and a troubleshooting skill. Talks to a Seed at https://169.254.42.1:8443 (LAN/HTTPS+bearer) or http://169.254.42.1 (USB-C link-local, no auth).",
    "version": "0.1.0",
    "category": "tools",
    "tags": [
      "mcp",
      "cognitum",
      "seed",
      "iot",
      "edge",
      "device"
    ],
    "source": {
      "source": "github",
      "repo": "cognitum-one/cognitum-claude-plugin",
      "path": "cognitum-seed"
    },
    "homepage": "https://cognitum.one",
    "license": "Proprietary"
  },
  {
    "name": "cog-dev",
    "description": "Cog development workflow plugin — 5 slash commands (/cog-new, /cog-test, /cog-deploy, /cog-trace, /cog-config), 5 skills, and 4 subagents for authoring, testing, deploying, and operating cogs against a live seed.",
    "version": "0.1.0",
    "category": "tools",
    "tags": [
      "mcp",
      "cognitum",
      "cog",
      "dev",
      "edge"
    ],
    "source": {
      "source": "github",
      "repo": "cognitum-one/cognitum-claude-plugin",
      "path": "cog-dev"
    },
    "homepage": "https://cognitum.one/sdks/claude-code",
    "license": "Proprietary"
  }
]
```

### All plugin names

| name | version | category | description |
|---|---|---|---|
| `cognitum-mcp` | 1.0.0 | tools | Adds the Cognitum cloud MCP server (https://api.cognitum.one/v1/mcp/sse) — exposes 8 tools: health_check, catalog_browse, lead_subscribe, order_status, contact_send, security_verify, fleet_status, docs_search. |
| `cognitum-seed` | 0.1.0 | tools | Local Cognitum Seed device plugin — 114 MCP tools, 8 slash commands (pair, status, wifi, ota, thermal, store, snapshot, cluster), guided installer agent, and a troubleshooting skill. Talks to a Seed at https://169.254.42.1:8443 (LAN/HTTPS+bearer) or http://169.254.42.1 (USB-C link-local, no auth). |
| `cog-dev` | 0.1.0 | tools | Cog development workflow plugin — 5 slash commands (/cog-new, /cog-test, /cog-deploy, /cog-trace, /cog-config), 5 skills, and 4 subagents for authoring, testing, deploying, and operating cogs against a live seed. |
| `cog-sleep-apnea` | 1.2.0 | health | Cognitum cog `sleep-apnea` — 🩺 Detects when someone stops breathing during sleep Adds slash command `/sleep-apnea` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-cardiac-arrhythmia` | 1.2.0 | health | Cognitum cog `cardiac-arrhythmia` — 🩺 Spots irregular heartbeats and abnormal heart rhythms Adds slash command `/cardiac-arrhythmia` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-respiratory-distress` | 1.2.0 | health | Cognitum cog `respiratory-distress` — 🩺 Alerts when breathing becomes labored or dangerously fast Adds slash command `/respiratory-distress` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-gait-analysis` | 1.2.0 | health | Cognitum cog `gait-analysis` — 🩺 Detects walking problems and scores fall risk Adds slash command `/gait-analysis` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-seizure-detect` | 1.2.0 | health | Cognitum cog `seizure-detect` — 🩺 Recognizes seizures and sends immediate alerts Adds slash command `/seizure-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-vital-trend` | 1.2.0 | health | Cognitum cog `vital-trend` — 🩺 Tracks breathing and heart rate trends over weeks Adds slash command `/vital-trend` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-dream-stage` | 1.2.0 | health | Cognitum cog `dream-stage` — 🩺 Tracks your sleep stages — light, deep, and dreaming Adds slash command `/dream-stage` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-breathing-sync` | 1.2.0 | health | Cognitum cog `breathing-sync` — 🩺 Detects when two people breathe in sync Adds slash command `/breathing-sync` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-intrusion` | 1.2.0 | security | Cognitum cog `intrusion` — 🔒 Alerts when an unauthorized person enters a room Adds slash command `/intrusion` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-perimeter-breach` | 1.2.0 | security | Cognitum cog `perimeter-breach` — 🔒 Guards multiple zones and shows entry direction Adds slash command `/perimeter-breach` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-weapon-detect` | 1.2.0 | security | Cognitum cog `weapon-detect` — 🔒 Detects concealed metal objects on a person Adds slash command `/weapon-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-tailgating` | 1.2.0 | security | Cognitum cog `tailgating` — 🔒 Catches when someone sneaks in behind a badge holder Adds slash command `/tailgating` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-loitering` | 1.2.0 | security | Cognitum cog `loitering` — 🔒 Alerts when someone lingers too long in one spot Adds slash command `/loitering` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-panic-motion` | 1.2.0 | security | Cognitum cog `panic-motion` — 🔒 Detects sudden panicked or erratic movement Adds slash command `/panic-motion` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-prompt-shield` | 1.2.0 | security | Cognitum cog `prompt-shield` — 🔒 Blocks signal replay and injection attacks on the seed Adds slash command `/prompt-shield` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-behavioral-profiler` | 1.2.0 | security | Cognitum cog `behavioral-profiler` — 🔒 Learns normal behavior and flags anything unusual Adds slash command `/behavioral-profiler` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-fleet-auth` | 1.2.0 | security | Cognitum cog `fleet-auth` — 🔒 Manage device certificates and access across all seeds Adds slash command `/fleet-auth` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-audit-logger` | 1.2.0 | security | Cognitum cog `audit-logger` — 🔒 Record every action for compliance — tamper-proof log Adds slash command `/audit-logger` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-network-firewall` | 1.2.0 | security | Cognitum cog `network-firewall` — 🔒 Block unauthorized network access per cog Adds slash command `/network-firewall` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-intrusion-detect-ml` | 1.2.0 | security | Cognitum cog `intrusion-detect-ml` — 🔒 Detect network attacks using machine learning Adds slash command `/intrusion-detect-ml` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-occupancy-zones` | 1.2.0 | building | Cognitum cog `occupancy-zones` — 🏢 Counts people in each room through walls Adds slash command `/occupancy-zones` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-hvac-presence` | 1.2.0 | building | Cognitum cog `hvac-presence` — 🏢 Turns heating and cooling on when you arrive Adds slash command `/hvac-presence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-lighting-zones` | 1.2.0 | building | Cognitum cog `lighting-zones` — 🏢 Turns lights on and off as people move between rooms Adds slash command `/lighting-zones` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-elevator-count` | 1.2.0 | building | Cognitum cog `elevator-count` — 🏢 Counts how many people are in an elevator Adds slash command `/elevator-count` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-meeting-room` | 1.2.0 | building | Cognitum cog `meeting-room` — 🏢 Shows if a meeting room is free or occupied Adds slash command `/meeting-room` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-energy-audit` | 1.2.0 | building | Cognitum cog `energy-audit` — 🏢 Learns your schedule and cuts wasted energy Adds slash command `/energy-audit` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-queue-length` | 1.2.0 | retail | Cognitum cog `queue-length` — 🛒 Estimates line length and wait time Adds slash command `/queue-length` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-dwell-heatmap` | 1.2.0 | retail | Cognitum cog `dwell-heatmap` — 🛒 Shows where customers spend the most time Adds slash command `/dwell-heatmap` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-customer-flow` | 1.2.0 | retail | Cognitum cog `customer-flow` — 🛒 Counts foot traffic in and out of each entrance Adds slash command `/customer-flow` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-table-turnover` | 1.2.0 | retail | Cognitum cog `table-turnover` — 🛒 Tracks which restaurant tables are free or occupied Adds slash command `/table-turnover` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-shelf-engagement` | 1.2.0 | retail | Cognitum cog `shelf-engagement` — 🛒 Detects when customers interact with products Adds slash command `/shelf-engagement` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-forklift-proximity` | 1.2.0 | industrial | Cognitum cog `forklift-proximity` — 🏭 Warns if a forklift gets too close to workers Adds slash command `/forklift-proximity` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-confined-space` | 1.2.0 | industrial | Cognitum cog `confined-space` — 🏭 Monitors workers in tight spaces for safety Adds slash command `/confined-space` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-clean-room` | 1.2.0 | industrial | Cognitum cog `clean-room` — 🏭 Enforces max headcount in controlled environments Adds slash command `/clean-room` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-livestock-monitor` | 1.2.0 | industrial | Cognitum cog `livestock-monitor` — 🏭 Monitors animals for distress, escape, or illness Adds slash command `/livestock-monitor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-structural-vibration` | 1.2.0 | industrial | Cognitum cog `structural-vibration` — 🏭 Detects dangerous vibrations in buildings or machines Adds slash command `/structural-vibration` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-emotion-detect` | 1.2.0 | research | Cognitum cog `emotion-detect` — 🔬 Reads stress and calm from body language and breathing Adds slash command `/emotion-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-gesture-language` | 1.2.0 | research | Cognitum cog `gesture-language` — 🔬 Recognizes sign language gestures in real time Adds slash command `/gesture-language` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-music-conductor` | 1.2.0 | research | Cognitum cog `music-conductor` — 🔬 Reads a conductor's gestures for tempo and dynamics Adds slash command `/music-conductor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-plant-growth` | 1.2.0 | research | Cognitum cog `plant-growth` — 🔬 Tracks plant growth rate and day/night cycles Adds slash command `/plant-growth` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-ghost-hunter` | 1.2.0 | research | Cognitum cog `ghost-hunter` — 🔬 Finds unexplained environmental anomalies — for fun Adds slash command `/ghost-hunter` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-rain-detect` | 1.2.0 | research | Cognitum cog `rain-detect` — 🔬 Detects when rain starts, stops, and how heavy it is Adds slash command `/rain-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-time-crystal` | 1.2.0 | research | Cognitum cog `time-crystal` — 🔬 Experiments with repeating time-pattern symmetry Adds slash command `/time-crystal` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-hyperbolic-space` | 1.2.0 | research | Cognitum cog `hyperbolic-space` — 🔬 Maps data into curved space for tree-like structures Adds slash command `/hyperbolic-space` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-happiness-score` | 1.2.0 | research | Cognitum cog `happiness-score` — 🔬 Estimates well-being from movement and mood signals Adds slash command `/happiness-score` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-sound-classifier` | 1.2.0 | research | Cognitum cog `sound-classifier` — 🔬 Identify sounds like glass break, alarm, or baby cry Adds slash command `/sound-classifier` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-flash-attention` | 1.2.0 | signal | Cognitum cog `flash-attention` — 📡 Focuses sensing on specific areas for better accuracy Adds slash command `/flash-attention` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-temporal-compress` | 1.2.0 | signal | Cognitum cog `temporal-compress` — 📡 Shrinks old data to save memory without losing meaning Adds slash command `/temporal-compress` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-coherence-gate` | 1.2.0 | signal | Cognitum cog `coherence-gate` — 📡 Filters out noisy signals and keeps clean ones Adds slash command `/coherence-gate` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-sparse-recovery` | 1.2.0 | signal | Cognitum cog `sparse-recovery` — 📡 Recovers missing signal data from partial readings Adds slash command `/sparse-recovery` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-person-matching` | 1.2.0 | signal | Cognitum cog `person-matching` — 📡 Tells apart multiple people in the same room Adds slash command `/person-matching` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-optimal-transport` | 1.2.0 | signal | Cognitum cog `optimal-transport` — 📡 Measures motion using shape-aware signal comparison Adds slash command `/optimal-transport` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-dtw-gesture-learn` | 1.2.0 | ai | Cognitum cog `dtw-gesture-learn` — 🤖 Teach custom hand gestures by showing examples Adds slash command `/dtw-gesture-learn` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-anomaly-attractor` | 1.2.0 | ai | Cognitum cog `anomaly-attractor` — 🤖 Learns what's normal and catches anything weird Adds slash command `/anomaly-attractor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-meta-adapt` | 1.2.0 | ai | Cognitum cog `meta-adapt` — 🤖 Automatically tunes itself for best performance Adds slash command `/meta-adapt` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-ewc-lifelong` | 1.2.0 | ai | Cognitum cog `ewc-lifelong` — 🤖 Learns new things without forgetting old lessons Adds slash command `/ewc-lifelong` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-pagerank-influence` | 1.2.0 | ai | Cognitum cog `pagerank-influence` — 🤖 Finds the most influential person in a group Adds slash command `/pagerank-influence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-micro-hnsw` | 1.2.0 | ai | Cognitum cog `micro-hnsw` — 🤖 Fast on-device fingerprinting and classification Adds slash command `/micro-hnsw` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-spiking-tracker` | 1.2.0 | ai | Cognitum cog `spiking-tracker` — 🤖 Brain-inspired tracker that runs on tiny hardware Adds slash command `/spiking-tracker` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-pattern-sequence` | 1.2.0 | ai | Cognitum cog `pattern-sequence` — 🤖 Detects daily routines and repeated habits Adds slash command `/pattern-sequence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-temporal-logic` | 1.2.0 | ai | Cognitum cog `temporal-logic` — 🤖 Enforces safety rules on live event streams Adds slash command `/temporal-logic` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-goap-autonomy` | 1.2.0 | ai | Cognitum cog `goap-autonomy` — 🤖 Plans and executes goals on its own Adds slash command `/goap-autonomy` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-federated-learning` | 1.2.0 | ai | Cognitum cog `federated-learning` — 🤖 Train AI across seeds without sharing raw data Adds slash command `/federated-learning` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-rag-local` | 1.2.0 | ai | Cognitum cog `rag-local` — 🤖 Search your documents using AI — runs on the seed Adds slash command `/rag-local` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-time-series-forecast` | 1.2.0 | ai | Cognitum cog `time-series-forecast` — 🤖 Predict sensor trends using historical patterns Adds slash command `/time-series-forecast` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-gesture` | 1.2.0 | developer | Cognitum cog `gesture` — 🛠️ Core gesture recognition building block for cogs Adds slash command `/gesture` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-coherence` | 1.2.0 | developer | Cognitum cog `coherence` — 🛠️ Monitors signal quality across multiple channels Adds slash command `/coherence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-adversarial` | 1.2.0 | developer | Cognitum cog `adversarial` — 🛠️ Detects tampered or spoofed sensor signals Adds slash command `/adversarial` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-quantum-coherence` | 1.2.0 | developer | Cognitum cog `quantum-coherence` — 🛠️ Quantum-inspired model for advanced signal states Adds slash command `/quantum-coherence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-interference-search` | 1.2.0 | developer | Cognitum cog `interference-search` — 🛠️ Searches many possibilities at once for fast answers Adds slash command `/interference-search` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-psycho-symbolic` | 1.2.0 | developer | Cognitum cog `psycho-symbolic` — 🛠️ Reasons over knowledge graphs with multiple styles Adds slash command `/psycho-symbolic` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-self-healing-mesh` | 1.2.0 | developer | Cognitum cog `self-healing-mesh` — 🛠️ Keeps sensor mesh running even when nodes drop out Adds slash command `/self-healing-mesh` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-neural-trader` | 1.2.0 | ai | Cognitum cog `neural-trader` — 🤖 Spot market patterns and trends from live data Adds slash command `/neural-trader` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-ruview-densepose` | 1.2.0 | research | Cognitum cog `ruview-densepose` — 🔬 Full body pose tracking from WiFi — no cameras needed Adds slash command `/ruview-densepose` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-health-monitor` | 1.2.0 | health | Cognitum cog `health-monitor` — 🩺 Contactless heart rate, breathing, sleep, and fall alerts Adds slash command `/health-monitor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-air-quality-index` | 1.2.0 | health | Cognitum cog `air-quality-index` — 🩺 Track indoor air quality with CO2 and particle sensors Adds slash command `/air-quality-index` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-energy-harvester` | 1.2.0 | research | Cognitum cog `energy-harvester` — 🔬 Optimize solar and battery for off-grid seed deployment Adds slash command `/energy-harvester` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-mesh-manager` | 1.2.0 | swarm | Cognitum cog `swarm-mesh-manager` — 🐝 Find, connect, and monitor all seeds on your network Adds slash command `/swarm-mesh-manager` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-delta-sync` | 1.2.0 | swarm | Cognitum cog `swarm-delta-sync` — 🐝 Auto-sync data between seeds — only sends changes Adds slash command `/swarm-delta-sync` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-distributed-store` | 1.2.0 | swarm | Cognitum cog `swarm-distributed-store` — 🐝 Spread data across seeds and search them all at once Adds slash command `/swarm-distributed-store` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-cluster-monitor` | 1.2.0 | swarm | Cognitum cog `swarm-cluster-monitor` — 🐝 Live dashboard of every seed's health and status Adds slash command `/swarm-cluster-monitor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-deploy` | 1.2.0 | swarm | Cognitum cog `swarm-deploy` — 🐝 Install or remove cogs on all seeds at once Adds slash command `/swarm-deploy` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-witness-federation` | 1.2.0 | swarm | Cognitum cog `swarm-witness-federation` — 🐝 Share tamper-proof audit trails across seeds Adds slash command `/swarm-witness-federation` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-load-balancer` | 1.2.0 | swarm | Cognitum cog `swarm-load-balancer` — 🐝 Spread queries across seeds so no single one overloads Adds slash command `/swarm-load-balancer` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-backup-restore` | 1.2.0 | swarm | Cognitum cog `swarm-backup-restore` — 🐝 Auto-backup data to other seeds — one-click restore Adds slash command `/swarm-backup-restore` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-consensus` | 1.2.0 | swarm | Cognitum cog `swarm-consensus` — 🐝 Seeds vote before making critical changes together Adds slash command `/swarm-consensus` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-edge-orchestrator` | 1.2.0 | swarm | Cognitum cog `swarm-edge-orchestrator` — 🐝 Manage all ESP32 sensor nodes from one place Adds slash command `/swarm-edge-orchestrator` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-swarm-mqtt-bridge` | 1.2.0 | swarm | Cognitum cog `swarm-mqtt-bridge` — 🐝 Share events between seeds over MQTT messaging Adds slash command `/swarm-mqtt-bridge` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-fall-detect` | 1.0.0 | health | Cognitum cog `fall-detect` — Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement. Adds slash command `/fall-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-cough-detect` | 1.0.0 | health | Cognitum cog `cough-detect` — Acoustic transient + spectral cough detector with 30s cluster aggregation. Early-warning signal for respiratory illness. Adds slash command `/cough-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-baby-cry` | 1.0.0 | health | Cognitum cog `baby-cry` — Sustained mid-band energy detector for nursery / infant monitoring. Audio-only, no camera. Adds slash command `/baby-cry` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-snore-monitor` | 1.0.0 | health | Cognitum cog `snore-monitor` — Periodic low-band energy tracker for sleep-quality / apnea-risk trending. Companion to sleep-apnea cog. Adds slash command `/snore-monitor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-glass-break` | 1.0.0 | security | Cognitum cog `glass-break` — Two-phase bang + shatter acoustic detector. Distinguishes glass break from ordinary impulse noise. Adds slash command `/glass-break` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-gunshot-detect` | 1.0.0 | security | Cognitum cog `gunshot-detect` — Saturating peak + exponential decay acoustic detector with optional ruview CSI motion-drop reinforcement. Adds slash command `/gunshot-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-package-detect` | 1.0.0 | retail | Cognitum cog `package-detect` — Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input. Adds slash command `/package-detect` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-ppe-compliance` | 1.0.0 | industrial | Cognitum cog `ppe-compliance` — Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector. Adds slash command `/ppe-compliance` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-slip-fall-zone` | 1.0.0 | industrial | Cognitum cog `slip-fall-zone` — Pre-fall risk detector. Fires when motion-variance drop, splash audio, and optional cautious-gait CSI all signal elevated slip risk. Adds slash command `/slip-fall-zone` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-water-leak` | 1.0.0 | building | Cognitum cog `water-leak` — Persistent low-amplitude hiss + periodic drip acoustic detector with multi-minute persistence gate. Two-stage likely → confirmed. Adds slash command `/water-leak` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-smoke-fire` | 1.0.0 | building | Cognitum cog `smoke-fire` — Multi-signal smoke and fire detector. Fuses acoustic crackle, thermal drift proxy, and optional ruview CSI plume signature. Not a UL-listed replacement for code-required smoke alarms. Adds slash command `/smoke-fire` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-frost-warning` | 1.0.0 | building | Cognitum cog `frost-warning` — Predicts frost 6 hours ahead via temperature trend + dewpoint-depression gate. Field/orchard agriculture. Adds slash command `/frost-warning` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-beehive-monitor` | 1.0.0 | building | Cognitum cog `beehive-monitor` — Acoustic hive state classifier. Detects healthy / chaotic / queenless / swarming / robbing via hum-band energy + chaos + piping autocorr. Adds slash command `/beehive-monitor` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-predictive-maintenance` | 1.0.0 | building | Cognitum cog `predictive-maintenance` — Vibration harmonic analyzer for rotating equipment. Tracks F1 / 2×F1 / high-order / sideband energy to score degradation severity. Adds slash command `/predictive-maintenance` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |
| `cog-parking-occupancy` | 1.0.0 | retail | Cognitum cog `parking-occupancy` — Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview. Adds slash command `/parking-occupancy` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start). |

### Example per-cog plugin entry (verbatim)

```json
{
  "name": "cog-hvac-presence",
  "description": "Cognitum cog `hvac-presence` — 🏢 Turns heating and cooling on when you arrive Adds slash command `/hvac-presence` to install, start, and run the cog on a paired seed (binary auto-fetched from the cog registry on first start).",
  "version": "1.2.0",
  "category": "building",
  "tags": [
    "cog",
    "cognitum",
    "seed",
    "building"
  ],
  "source": {
    "source": "github",
    "repo": "cognitum-one/cognitum-claude-plugin",
    "path": "plugins/hvac-presence"
  },
  "homepage": "https://cognitum.one/store/cogs/hvac-presence",
  "license": "Proprietary"
}
```


## Appendix W — api.cognitum.one /support, /terms, /privacy pages (text)

Source: https://api.cognitum.one/support · /terms · /privacy

### /support

     Support — Cognitum API

Cognitum API · api.cognitum.one

#### Support

Last updated 12 September 2026

Help with the Cognitum API, the MCP server, the console and Cognitum Seed devices.

##### Contact us

| What | Where | What to include |
|---|---|---|

  | General support, billing, account and rights requests  | [hello@cognitum.one](mailto:hello@cognitum.one)  | Your account email, what you expected, what happened, and the `X-Request-Id` from the response

  | Security issues, suspected key compromise, vulnerability reports  | [security@cognitum.one](mailto:security@cognitum.one)  | The key prefix only — never the key itself — and steps to reproduce

  | Orders and shipping  | [hello@cognitum.one](mailto:hello@cognitum.one)  | Your order identifier

##### Before you write: the request identifier

Every response from this API carries an `X-Request-Id` header, and every error body repeats it as `requestId`. Including it turns a support thread into a lookup. You can also set your own on the way in — send `X-Request-Id` with a value of 1–128 characters using letters, digits, and `. _ : / -`, and we will use it and echo it back.

##### Common problems

###### 401 with `WWW-Authenticate` on an MCP endpoint

Expected, and it is the start of discovery rather than a failure. The header names the protected-resource metadata document; your client should fetch it, find the authorization server, and obtain a token. If your client reports the server as simply unreachable, it is probably not following the challenge — check that it supports OAuth-protected MCP servers.

###### 403 `INSUFFICIENT_SCOPE`

Your token authenticated but was not granted the scope this call needs. The response names the required scope. `mcp:read` covers discovery and read-only tools; `mcp:invoke` covers tools that write. Re-consent asking for the scope you need. A request we cannot classify requires `mcp:invoke` by design, so an unusual or malformed body will ask for the stronger scope.

###### 403 `TOOL_NOT_ON_THIS_SURFACE`

You called a tool on the public app surface (`/v1/chatgpt/mcp`) that only the full surface carries. That endpoint excludes every tool which mints, reads, revokes or enumerates a credential. Use `/v1/mcp`, or the console, for key management.

###### 405 on `GET /v1/mcp`

Also expected. The endpoint is stateless Streamable HTTP: POST your JSON-RPC there. There is no server-initiated stream to open. A plain `GET` without an event-stream `Accept` returns the public discovery descriptor instead, which is what most clients actually want.

###### 401 on a `cog_` key that used to work

Check the key is still active and not expired with `GET /v1/verify`, and list your keys with `GET /v1/me/keys`. A deleted key is gone permanently; a disabled one can be re-enabled. If neither explains it, the key may have been rotated by someone else on the account.

###### 404 `ROUTE_NOT_FOUND`

The path is not mounted on this edge. The OpenAPI document at [/v1/openapi](/v1/openapi) is the authoritative list of what exists; it is generated from the same route table the gateway dispatches on, so a path absent there is genuinely absent.

###### 413 `PAYLOAD_TOO_LARGE`

Request bodies are capped at 8 MiB, except the computer-use locate endpoint, which accepts up to 16 MiB for screenshots. Compress or downscale and retry.

###### 429, or a 429 from a tool

You are being rate limited. Honour the `Retry-After` header and back off exponentially. If you consistently need more headroom, tell us what you are building.

###### 504 `UPSTREAM_TIMEOUT`

The upstream did not answer in time. Ordinary requests have a 30-second ceiling; streaming routes have a much longer one. If a non-streaming call reliably exceeds 30 seconds, it probably wants the streaming or batch form — tell us the endpoint and we will point you at it.

###### A spatial write was rejected

The spatial API refuses rather than silently strips. Raw RF/CSI, pose, vital-sign, recording, biometric and identity-observation fields are prohibited at every nesting depth, and every record needs an explicit `P2` or `P3` classification. Send conclusions, not observations.

##### Documentation

- [OpenAPI specification](/v1/openapi) — the authoritative API contract (also at [/openapi.yaml](/openapi.yaml)).

- [Service discovery document](/) — endpoints, spec locations and policy links.

- [MCP endpoint descriptor](/v1/mcp) and [public app surface descriptor](/v1/chatgpt/mcp) — transport, scopes and, for the app surface, the published tool-exclusion policy.

- [Service health](/healthz).

##### Response times

We are a small team. We aim to acknowledge support email within two business days, and to respond to credential-compromise and vulnerability reports considerably faster — revoke the affected credential yourself first, since that is instant, then write to us.

##### Policies

[Privacy Policy](/privacy) · [Terms of Service](/terms)

 [Privacy](/privacy)[Terms](/terms)[Support](/support)[API reference](/v1/openapi)     

### /terms

     Terms of Service — Cognitum API

Cognitum API · api.cognitum.one

#### Terms of Service

Last updated 12 September 2026

These terms govern your use of the Cognitum API at `api.cognitum.one`, its MCP server, the Cognitum console, and Cognitum Seed hardware and firmware (together, the "Service"). By creating an account, using an API key, or connecting an MCP client, you agree to them. If you are agreeing on behalf of an organisation, you confirm you may bind it.

##### 1. Accounts and credentials

You are responsible for everything done with your credentials. Keep API keys secret: a `cog_` key is a bearer credential, so anyone holding it can act as you and be billed as you. We display a key exactly once and store only a hash, so we cannot recover one for you — if you lose it, mint a replacement and delete the old one. Revoke any credential you believe is exposed, and tell us at [security@cognitum.one](mailto:security@cognitum.one).

Do not share an account across people who should not share each other's access, and do not attempt to use a credential to reach data belonging to another account or tenant.

##### 2. Acceptable use

You may not use the Service to:

- Break the law, infringe someone's rights, or help someone else do either.

- Generate or distribute material that sexually exploits children, or content intended to harass, defraud, or incite violence against people.

- Attempt to access accounts, tenants, data or infrastructure you are not authorised to reach, or to probe, scan or disrupt the Service.

- Circumvent rate limits, metering, quota, billing or safety controls, including by rotating credentials to evade them.

- Submit raw RF or CSI measurements, pose, vital-sign, recording, biometric or identity-observation data to the spatial API. These are prohibited by the schema and rejected; deliberately attempting to smuggle them through is a breach of these terms as well as a rejected request.

- Submit personal data or secrets to endpoints documented as data-free.

- Misrepresent model output as human-authored where that would deceive someone to their detriment, or present it as professional advice it is not.

##### 3. Your content

You keep ownership of what you send us and what the Service returns to you, to the extent you hold rights in it. You grant us only the licence we need to operate the Service for you: to process, transmit, store and display your content for the purposes set out in the [Privacy Policy](/privacy). We do not use your content to train or tune models unless you explicitly consent per request, and you can withdraw that consent at any time and purge unprocessed rows yourself.

You are responsible for having the rights and, where required, the consents to send us what you send — particularly for personal data about other people, and for data belonging to your own customers or tenants.

##### 4. Model output

Model output is generated, probabilistic, and can be wrong, outdated or fabricated while appearing confident. It is not legal, medical, financial, safety or professional advice. Review it before relying on it, and do not put it in a position where an error causes harm without a human check. Where output includes a calibrated uncertainty measure, absence of that measure means uncertainty is not calibrated and must not be inferred from a confidence score.

##### 5. MCP surfaces and connected clients

Connecting a third-party MCP client — ChatGPT, Claude, or another — lets that client act on your behalf within the scopes you grant. Grant the narrowest scope that works: `mcp:read` covers discovery and read-only tools; `mcp:invoke` is required for anything that writes. You can end a client's access at any time by revoking its OAuth grant or the key it uses.

The public app surface at `/v1/chatgpt/mcp` deliberately advertises and accepts fewer tools than `/v1/mcp`: no tool on it mints, reads, revokes or enumerates a credential. That reduction is a property of that endpoint, not a limitation of your account.

##### 6. Fees, metering and plans

Metered usage is billed against the account that owns the credential which made the request. Our usage records, exposed to you at `GET /v1/usage`, are the basis for billing. If you think a record is wrong, tell us and we will investigate rather than ask you to prove it. Prices and plan limits may change; we will give notice before a change affecting an existing paid plan takes effect. Fees are exclusive of taxes unless stated otherwise.

##### 7. Hardware

Cognitum Seed appliances are sold at the price shown at the time of order, which the server enforces. Firmware is signed, and the device verifies it before installing. Do not attempt to install unsigned firmware, and do not resell devices as carrying warranties we did not give. Hardware warranty and return terms are provided with your order.

##### 8. Availability and changes

We work to keep the Service available but do not guarantee uninterrupted operation. We may change, add or remove functionality. For a change that breaks a documented API contract we will give reasonable notice and, where practical, a migration path; the OpenAPI document at `/v1/openapi` is the authoritative description of the current surface.

##### 9. Suspension and termination

You may stop using the Service at any time and ask us to close your account. We may suspend or terminate access for breach of these terms, for non-payment, or where continued access poses a security or legal risk — and where circumstances allow, we will tell you why and give you a chance to fix it first. We may act immediately and explain afterwards where a delay would cause harm. On termination, your right to use the Service ends; retention of your data then follows the [Privacy Policy](/privacy).

##### 10. Warranties and liability

Except where the law says otherwise, the Service is provided "as is" and we disclaim implied warranties of merchantability, fitness for a particular purpose, and non-infringement. To the maximum extent the law permits, neither party is liable for indirect, incidental, special or consequential damages, or for lost profits or lost data, and our aggregate liability arising from the Service is limited to the amounts you paid us for it in the twelve months before the claim. Nothing here limits liability that cannot lawfully be limited — including for fraud, or for death or personal injury caused by negligence. Some jurisdictions do not allow these limits, in which case they apply only as far as that jurisdiction allows.

##### 11. General

If a provision is unenforceable, the rest stands. Our not enforcing a term is not a waiver of it. You may not assign these terms without our consent; we may assign them in a merger or sale of the business. These terms and the [Privacy Policy](/privacy) are the whole agreement between us about the Service, unless you have a separate signed agreement with us, in which case that agreement governs where the two conflict.

##### 12. Contact

Questions about these terms: [hello@cognitum.one](mailto:hello@cognitum.one). Security matters: [security@cognitum.one](mailto:security@cognitum.one).

 [Privacy](/privacy)[Terms](/terms)[Support](/support)[API reference](/v1/openapi)     

### /privacy

     Privacy Policy — Cognitum API

Cognitum API · api.cognitum.one

#### Privacy Policy

Last updated 12 September 2026

This policy covers `api.cognitum.one` — the Cognitum REST API, its MCP server at `/v1/mcp` and `/v1/chatgpt/mcp`, and the account, ordering, device and spatial services behind them. It describes what the service actually does. Where a practice is enforced in code, this policy names the endpoint or the control that enforces it, so you can verify the claim rather than take it.

##### 1. What we collect

###### Account and identity

Your email address and the account identifier issued when you sign in (a Firebase Authentication UID). If you sign in through an OAuth client — for example, connecting the MCP server to ChatGPT or Claude — we additionally receive the subject identifier and verified email that the authorization server releases for that session, and nothing else from your identity provider.

###### Credentials

API keys you create are prefixed `cog_` and are stored as a SHA-256 hash alongside a short non-secret prefix, a label you choose, and the permission scopes granted. We cannot reconstruct the key from what we store, which is why a key is displayed exactly once at creation and never again. Browser console sessions use a separate short-lived credential that expires after twelve hours. Cognitum Seed appliances authenticate with an Ed25519 device keypair; we hold only the public half.

###### Requests you send to model endpoints

Prompts, messages, documents and any other content you submit to the completion, embedding and batch endpoints are processed to produce your response, and are relayed to the model provider selected for your request. Content is not used to train or tune any model unless you explicitly opt that request in — see Training data below.

###### Usage and metering

For each request we record a usage row: timestamp, account, request identifier, the model tier served, token counts, latency and computed cost. This is what `GET /v1/usage` returns to you and what your invoice is derived from. The cost ledger is keyed on the pair (account, request identifier) so a retried request is not billed twice.

###### Orders, payment and delivery

If you order hardware we record the order, its status, quantity and the contact and delivery details you provide. Card details never reach Cognitum systems. Payment is processed by Stripe, which returns a result and a reference; we store the reference, not the instrument.

###### Enquiries and subscriptions

Contact messages (your name, email, message body and the enquiry type you pick) and notification sign-ups (email address and the product you asked about) are stored so we can reply and so we can tell you when something ships.

###### Devices and firmware

For each registered Seed appliance: its device identifier and public key, the firmware version it reports, and when it was last seen. Firmware deliveries are recorded so an interrupted update can resume.

###### Spatial and workspace data

The spatial API carries tenant-scoped semantic state — a hierarchy of sites, buildings, floors, spaces and zones, plus occupancy counts, semantic events and alerts. This surface is built to carry conclusions, not observations, and that boundary is enforced rather than requested: raw RF and CSI measurements, pose, vital-sign, recording, biometric and identity-observation fields are prohibited at every nesting depth, and a payload containing them is rejected outright rather than silently stripped. Every record carries an explicit `P2` or `P3` privacy classification, and a submission that omits or downgrades it is refused.

###### Collaboration

Community collaboration notes are data-free by construction: the endpoint refuses personal data and secrets rather than accepting and redacting them, and the stored record is flagged `contentRetained: false`.

###### Training data — only if you ask for it

A request contributes to model improvement only when it carries an explicit training-consent header. Consent is per request, so it is never inherited by later calls or applied retroactively. Rows captured this way and not yet processed can be purged by you at any time with `DELETE /v1/training-data`, which is scoped to your own tenant and derives its target from your verified credential — you cannot purge someone else's data, and no one can purge yours.

###### Website analytics

On the Cognitum website (not the API), analytics tags load only after consent. A Global Privacy Control signal or a Do Not Track header denies non-essential storage synchronously, before any tag fires, rather than after the fact. The API itself sets no advertising or analytics cookies; it is authenticated with bearer credentials and does not use cookies for authentication at all.

###### Operational logs

We log request metadata — method, path, upstream, status, latency, correlation identifier and source IP — for reliability, abuse prevention and security investigation. Credentials are never written to logs: the gateway strips the authorization header before forwarding, and verification challenge values are read and returned but never retained.

##### 2. Why we process it

- To authenticate and authorize you, and to enforce the scopes your credential actually grants.

- To serve your requests, including routing them to the model provider appropriate for the tier you asked for.

- To meter and bill accurately, and to show you your own usage.

- To fulfil orders and deliver firmware to devices you own.

- To operate the spatial and workspace products on behalf of your tenant.

- To keep the service secure — rate limiting, abuse detection, incident investigation, and audit.

- To answer you when you contact support or ask to be notified.

- To improve models — only for requests you explicitly consented to.

We do not sell personal information, and we do not share it for cross-context behavioural advertising.

##### 3. Who receives it

| Recipient | What they receive | Why |
|---|---|---|
| Google Cloud Platform | All stored and in-transit service data | Hosting, compute and database (Cloud Run, Cloud Functions, Firestore, Cloud Storage) |
| Model providers | The content of the request being served | Producing the completion, embedding or batch result you asked for |
| Stripe | Payment details you enter, order amount | Payment processing; Cognitum never receives card numbers |
| Resend | Your email address and the message body | Transactional email — order confirmations and replies |
| Brain network (`pi.ruv.io`) | Only knowledge a device owner opts into syncing | Federated knowledge sharing between Seed appliances; off unless enabled |

We also disclose information where we are legally required to, and where it is necessary to investigate suspected abuse or protect the safety of people or systems. Outbound webhook deliveries are signed with a platform Ed25519 key so you can verify a delivery genuinely came from us; the public half is published at `GET /v1/webhooks/public-key`.

##### 4. How long we keep it

Retention is tied to the purpose. Where the system defines a specific period, it is stated here; where it does not, this policy says so rather than quoting a number that nothing enforces.

- Collaboration stream events — 30 days, then removed.

- Community collaboration notes — content is not retained at all.

- Spatial records — until the retention expiry your tenant sets on them, or until you delete them.

- Consent-captured training rows — until processed into a candidate, or until you purge them, whichever comes first.

- Account, credential and device records — for as long as the account is open. Deleting a key deletes it; it is not soft-retained.

- Usage, billing and order records — beyond account closure only for as long as a tax, accounting, legal or audit obligation requires.

- Operational logs — retained on a rolling basis under the retention configured for our cloud logging, and used only for the operational and security purposes listed above.

If you need the exact current schedule for a specific record type — for a vendor review, a records-retention exercise or a data-protection assessment — ask and we will give you the concrete answer rather than this summary.

##### 5. Your controls

Most controls are self-service and available both in the console and through the API:

- See what your credential is and what it can do — `GET /v1/whoami`, `GET /v1/verify`.

- List, rename, disable, rotate and permanently delete your API keys — `GET /v1/me/keys` and the matching `POST`, `PUT` and `DELETE` routes, or the console. Listing returns prefixes and labels only; plaintext keys are never retrievable.

- See your own usage and entitlement — `GET /v1/usage`, `GET /v1/entitlement`.

- Withdraw training consent — stop sending the consent header. It applies per request, so withdrawal is immediate for everything after it.

- Purge unprocessed training rows — `DELETE /v1/training-data`.

- Delete spatial records — through the spatial API for your own tenant.

- Opt out of website analytics — enable Global Privacy Control or Do Not Track in your browser, or decline in the consent banner. Both are honoured before tags load.

- Disconnect an MCP client — revoke the OAuth grant at your authorization server, or revoke the API key the client was using. Either immediately ends its access.

To request access to, a copy of, correction of, or deletion of your personal information, or to object to or restrict a particular use, email [hello@cognitum.one](mailto:hello@cognitum.one). We will ask you to verify control of the account before acting, and we will tell you what we did rather than only that we are done. You may also ask us to route your request through a person rather than an automated process.

##### 6. Security

Transport is TLS throughout. API keys are stored hashed, never in plaintext. The public edge strips client-supplied identity and routing headers so a caller cannot assert an identity the edge has not verified, and it strips the caller's authorization header before forwarding upstream. Device firmware is signed and verified on the device. Administrative and management surfaces are served separately from the public API and require additional application attestation.

If you believe a key has been exposed, revoke it first — that is instant and self-service — then email [security@cognitum.one](mailto:security@cognitum.one) with the key prefix (never the key itself). If you believe you have found a vulnerability, report it to the same address; please give us a reasonable window to fix it before disclosing publicly.

##### 7. International transfers and children

Cognitum operates on global cloud infrastructure, so your information may be processed in countries other than your own, including the United States. Where transfer safeguards are required for your jurisdiction, we will provide the applicable terms on request.

The service is intended for businesses and developers. It is not directed to children, and we do not knowingly collect personal information from children. If you believe a child has provided us information, contact us and we will delete it.

##### 8. Changes

We will update this page when our practices change, and the date at the top will change with it. For a change that materially reduces your rights or materially broadens our use of your data, we will give notice through the console or by email before it takes effect, rather than relying on you to re-read this page.

##### 9. Contact

Privacy questions, rights requests and anything unclear on this page: [hello@cognitum.one](mailto:hello@cognitum.one). Security reports: [security@cognitum.one](mailto:security@cognitum.one).

 [Privacy](/privacy)[Terms](/terms)[Support](/support)[API reference](/v1/openapi)


---

# Not retrieved / gaps

- `/.well-known/openapi.json`, `/.well-known/mcp-tools.json`, `/.well-known/health.json` on `cognitum.one`: advertised, not served (SPA shell). The "12 MCP tools with their full input schemas" for the **Seed** therefore could not be retrieved; no schemas for any device MCP tool are published. The cloud 12-tool catalog with schemas was retrieved instead (Appendix S).
- **No machine-readable contract for the device REST API** (no OpenAPI, no JSON schema). Parameters and response bodies are known only where the guide or Explorer shows an example. In particular nothing documents the JSON of `/api/v1/sensor/stream`, `/api/v1/csi/nodes`, `/api/v1/apps`, `/api/v1/apps/{id}/logs`, or any presence cog's output.
- `seed.cognitum.one` is a static mirror: all `/api/v1/*` calls return a fixed `static_mirror` JSON, so no live responses could be sampled. The device at `169.254.42.1` was not contacted.
- SDK source code, package registries (PyPI, npm, crates.io) and GitHub repositories were not fetched; everything about the SDKs comes from the website pages, which describe themselves as unvalidated "source contracts".
- The Rust and JavaScript SDK pages were captured verbatim (Appendices L, M) but only the Python surface is summarised in section 5.
- Cloud OpenAPI: schemas longer than 2,500 characters are truncated in Appendix U and non-2xx response schemas are not inlined; the complete document is in `docs/raw/website/subdomains/api.cognitum.one_v1_openapi.json` and `api.cognitum.one_openapi.yaml`.
- The authenticated dashboard (`/dashboard/*`, `console.cognitum.one`) was not accessed; its JavaScript strings are saved (`extracted/CustomerConsolePage-*.txt`, `customer-api-*.txt`) but not analysed.
- `auth.cognitum.one` and `manage.cognitum.one` (named in the OpenAPI and MCP documents) were not fetched.
