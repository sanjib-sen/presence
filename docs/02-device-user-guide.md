# Cognitum Seed: the device's own documentation

This file reproduces, converted to Markdown, the documentation that ships **on the device itself**. Nothing here was rewritten: code samples, tables and wording are the vendor's. Interactive widgets ("Run", "Get", "Pair" buttons and live status cards) appear as their label text only.

| Part | Source | Captured |
|---|---|---|
| 1. User Guide | `http://169.254.42.1/guide` (207 KB) | 2026-10-06, firmware 0.22.5 |
| 2. Framework page | `http://169.254.42.1/framework` | same |
| 3. `COGNITUM` USB drive | `/Volumes/COGNITUM` (README.txt, STATUS.txt, launchers, trust installer) | same |
| 4. Older guide on the USB drive | `/Volumes/COGNITUM/guide.html` (171 KB) | heading-level differences listed |

Where this guide disagrees with what the device actually does, see `01-device-rest-api-reference.md` (section "Where the documentation and this firmware disagree").

---

# Part 1. User Guide (served at /guide)

## Welcome

Cognitum Seed is a portable edge intelligence appliance. It provides an on-device vector store in RVF binary format, real-time sensor processing with drift detection, thermal-aware DVFS management, cryptographic custody with Ed25519 signing, and a cognitive container for spectral graph analysis — all accessible through 90 HTTPS API endpoints with per-client bearer token authentication.

—

### Live Vectors

In the RVF store

—

### Epoch

Witness chain entries

—

### Uptime

Since last boot

—

### Temperature

SoC thermal zone

#### Live Device Status

Device ID—

Dimension—

Store Size—

Paired—

Frequency—

Coherence—

Drift—

Thermal Zone—

## Framework

The seed exposes its capabilities as a **browser-addressable MCP surface** and a curated **Cog Store**. You build your own applications on top using Claude or Claude Code — the seed itself stays focused on the substrate.

Open the Framework page for the live identity card, MCP connection helper, ESP32 firmware download, mesh + OTA status, and embedded WASM persistence (rvlite + rulake) demos.

### What's there

- **Identity** — this seed's `device_id`, firmware version, paired flag, public key. Apps should partition client-side state by `device_id`.
- **MCP connection** — copy the URL (`POST /mcp`) into your Claude / Claude Code session via `claude mcp add`. The Test connection button issues a `tools/list` and reports the count of cog and framework tools.
- **Claude Code plugin** — slash commands, skills, and subagents for the cog dev/test/deploy/ops loop. Source lives at `tools/cog-dev-plugin/` in the seed repo. (npm package coming soon — install via `git clone` + the manual `claude mcp add` recipe below until then.)
- **ESP32 firmware** — current Cognitum-pinned distribution URL (also reachable from the Cog Store wizard).
- **Mesh + OTA status** — auto-mesh state, peer count, password set; firmware slot, version, boot count.
- **Persistence (WASM)** — **rvlite** (SQL/SPARQL/Cypher vector DB, IndexedDB-backed) and **rulake** (exact brute-force kNN + SHAKE-256 bundle witnesses). Both served from `/static/wasm/`; user-built UIs `import` them directly.
- **Settings** — default sensor source for new cogs, pairing window, auto-update flag. Persisted via `GET/PUT /api/v1/framework/settings`.

### MCP tool families on the seed

- `seed.cogs.*` — `list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall` (Public reads; Paired writes)
- `seed.framework.*` — `identity`, `firmware_status`, `mesh_status`, `esp32_flash_url` (Public)
- `seed.sensor.snapshot`, `seed.sensor.config` — sensor stream + pipeline config (Paired)
- `seed.rvf.query` — kNN over the on-device RVF store (Paired)

### Resources (`cognitum://` URI scheme)

- `cognitum://registry` — full 88-cog catalog
- `cognitum://identity` — device UUID, key, paired flag
- `cognitum://sensor/stream/snapshot` — latest sensor frame
- `cognitum://rvf/witness/head` — current witness chain head + length
- `cognitum://firmware/esp32/latest` — ESP32 firmware metadata + URL
- `cognitum://cogs/{id}/manifest` and `cognitum://cogs/{id}/logs/recent` — per-cog manifest and recent logs

### Quick connect

```bash
# Pair the seed first (Pairing section below), then:
claude mcp add cognitum-seed --transport http \
  --header "Authorization: Bearer <token>" \
  http://169.254.42.1/mcp
claude mcp list
```

Or open /framework and click **Test connection** — the page issues a real `tools/list` against this seed and shows the count. (A bundled `npx` wrapper is in development; until it's published the manual recipe above is the canonical path.)

## Quick Start

Get up and running with your Cognitum Seed.

1. **Plug in via USB data port** (not the power port). Three interfaces appear: a `COGNITUM` USB drive, a USB Ethernet adapter, and mDNS at `cognitum.local`.
2. **Open the guide** at `http://169.254.42.1/guide` (HTTP — works immediately on first boot).
3. **Pair your client** to unlock write endpoints. Go to the Pairing section and click “Pair”. This issues a bearer token and saves it to your browser.
4. **Connect WiFi** — enter your SSID and password in the WiFi Setup section. Once connected, the seed automatically provisions a CA-signed TLS certificate (~2 minutes).
5. **Install the trust certificate** (one-time per computer). Open the `COGNITUM` USB drive → `trust/` folder → run the installer for your OS:
   - Windows: double-click `install-trust.bat`
   - macOS: double-click `install-trust.command`
   - Linux: `bash install-trust.sh`
6. **Reboot the seed** (unplug/replug USB). HTTPS is now active — open `https://169.254.42.1:8443/guide` with no browser warnings.
7. **Ingest sample data** to test the store. Click POST `/api/v1/demo/ingest-sample` — this adds 100 random 8-dim vectors. Then try a k-NN query with POST `/api/v1/store/query`.
8. **Explore endpoints** — 100+ endpoints cover vectors, sensors, thermal governor, temporal coherence, cognitive container, custody, and more. Read endpoints work without authentication; write endpoints require a bearer token.

Try it — Ingest 100 sample vectors
Run

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/demo/ingest-sample
```

Click "Run" to ingest 100 sample vectors...

## Connect to Your Seed

The Seed provides three connection methods. USB is primary (no network config required); WiFi is secondary for wireless access.

### USB Connection (recommended)

Plug the Seed into your computer via the **USB data port** (not the power-only port). Three interfaces appear:

| Interface | What You See | Use |
| --- | --- | --- |
| USB Drive | `COGNITUM` FAT32 drive | This guide + launchers |
| USB Ethernet | Network adapter (RNDIS / ECM) | API, SSH, SFTP at `169.254.42.1` |
| mDNS | `cognitum.local` | Friendly hostname for SSH and API |

Try it — Check device status
Run

```bash
curl -sk https://169.254.42.1:8443/api/v1/status
```

Click "Run" to test connectivity...

### SSH Access

```bash
# Via USB
ssh genesis@169.254.42.1

# Via mDNS
ssh genesis@cognitum.local

# Via WiFi (if configured)
ssh genesis@192.168.1.x
```

### Cross-Platform Compatibility

| OS | USB Ethernet | USB Drive | mDNS |
| --- | --- | --- | --- |
| Windows 10/11 | RNDIS (built-in) | Auto-detected | Built-in |
| macOS | CDC-ECM (built-in) | Auto-detected | Bonjour |
| Linux | CDC-ECM (built-in) | Auto-detected | avahi-daemon |

## Pairing & Authentication (ADR-048)

Pairing authorizes your client to use write endpoints (ingest, delete, config updates, OTA, actuator fire). Read-only endpoints work without pairing. Each client receives a unique **bearer token** during pairing that must be included in all write requests.

### How It Works

1. **Open pairing window** — `POST /api/v1/pair/window` opens a 30-second window. Accepted from: USB (169.254.x.x), Setup WiFi AP (192.168.4.x), localhost, or any LAN client when the device is unpaired (ADR-086).
2. **Pair** — `POST /api/v1/pair` with `{"client_name":"my-laptop"}`. The server generates a 256-bit random token and returns it. The server stores only the SHA-256 hash of the token.
3. **Save the token** — This guide saves it to `localStorage` automatically. CLI users must save the token manually; it is shown only once.
4. **Authenticate** — Include `Authorization: Bearer <token>` on every write request. The guide does this automatically.

**Cognitum Hub:** No USB gadget available. On first boot, connect to the **Cognitum-Setup-XXXX** WiFi network (password shown on the SD card label or via `/api/v1/network/setup-wifi/credentials`) and pair from `http://192.168.4.1/guide`. Alternatively, if you're on the same WiFi network, just click Pair below — unpaired devices accept pairing from any LAN client.

Try it — Pair your device

Pair
Unpair

```bash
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

**Tip:** Once paired, all AUTH endpoints accept your bearer token. Each client has its own token — revoking one does not affect others. Tokens persist across reboots on the server side (`/var/lib/cognitum/clients.json`).

**Important:** The token is shown only once at pairing time. If you lose it, you must unpair and re-pair. The guide saves it to `localStorage` automatically. On Cognitum Hubs, use SSH (`curl -X POST http://localhost/api/v1/pair/window`) to re-open the window after initial pairing.

### Paired Clients

View all clients currently paired with this Seed.

Try it — List paired clients
List

```bash
curl -sk https://169.254.42.1:8443/api/v1/pair/clients
```

Click "List" to see paired clients...

## RVF Binary Format

The Seed stores all vectors in **RVF** (RuVector Format), a compact append-only binary format designed for embedded devices. RVF files are binary-compatible with the parent `ruvector` workspace — you can generate `.rvf` files on your workstation and import them into the Seed, or export the Seed's store for analysis on your computer.

### File Structure

An RVF file is a sequential log of entries. Each entry has a fixed-size header followed by variable-length data:

| Field | Size | Description |
| --- | --- | --- |
| Entry type | 1 byte | `0x01` = vector, `0x02` = delete, `0x03` = witness, `0x04` = metadata-only |
| Vector ID | 8 bytes | u64, content-addressed via SHA-256 truncation |
| Dimension | 2 bytes | u16, number of f32 components (e.g. 8) |
| Vector data | dim \* 4 bytes | f32 components in little-endian |
| Metadata | variable | Optional key-value pairs (field\_id + typed value) |

### Key Properties

- **Append-only** — deletions are tombstones, not erasures. The file grows monotonically until compaction.
- **Content-addressed IDs** — vector IDs are derived from SHA-256 of the vector data (truncated to u64). Duplicate vectors get the same ID automatically.
- **Witness entries** — every write appends a witness entry with a SHA-256 hash linking to the previous entry, forming a tamper-evident chain.
- **Compaction** — `POST /api/v1/store/compact` rewrites the file excluding deleted vectors, reclaiming disk space.
- **Pre-computed norms** — L2 norms are cached per vector to accelerate cosine similarity queries (dot product + 1 division instead of 2 square roots per candidate).

### Storage Budget

| Vectors | Dimension | File Size | RSS Memory |
| --- | --- | --- | --- |
| 1,000 | 8 | ~40 KB | ~3 MB |
| 20,000 | 8 | ~700 KB | ~7.5 MB |
| 100,000 | 8 | ~3.5 MB | ~35 MB |
| 20,000 | 128 | ~10 MB | ~50 MB |

The Seed has 512 MB RAM. Keep total vectors \* dimension \* 4 bytes under ~100 MB to leave room for the sensor pipeline, kNN graph, and cognitive container.

## Vector Store

The store holds vectors in RVF format with content-addressed IDs. It supports k-nearest-neighbor queries using cosine similarity, batch ingest with deduplication, soft-delete with compaction, and a kNN graph for structural analysis.

#### Query

85 ms

k=10, 20k vectors on Pi (TLS)

#### Ingest

84 ms

100 vectors per batch

#### Startup

<1 s

20k vector replay from disk

### k-NN Query

Query returns the `k` most similar vectors by cosine similarity. Uses a BinaryHeap with O(n log k) complexity and early distance pruning. Supports multiple distance metrics via the `metric` field: `cosine` (default), `l2`, or `dot`.

Try it — k-NN query
Query

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5}'

# With metadata filter and metric
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -d '{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5,"metric":"l2","filter":{"field_id":0,"op":"eq","value":"sensor"}}'
```

Click "Query" to search...

### kNN Graph

The optimizer loop rebuilds a k=16 nearest-neighbor graph every 10 seconds (when changes are detected). The graph drives boundary analysis (Stoer-Wagner min-cut) which produces a fragility score from 0.0 (solid) to 1.0 (fragile). Fragility directly controls the thermal governor's demand level.

Try it — Boundary analysis
Get

Click "Get" to fetch boundary report...

## Witness Chain

Every write operation (ingest, delete, compact) appends a tamper-evident entry to the witness chain. Each entry contains a SHA-256 hash that links to the previous entry, forming a cryptographic audit trail. If any historical entry is modified, the chain verification fails at the tampered link.

### What Gets Witnessed

| Operation | Witness Entry Contains |
| --- | --- |
| Ingest | Vector IDs added, epoch, timestamp |
| Delete | Vector IDs removed, epoch |
| Compact | Bytes reclaimed, vectors surviving |
| Manual witness | Custom event string |

Try it — Verify chain integrity
Verify

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Click "Verify" to check chain integrity...

## Custody & Ed25519 Signing

Each Seed has a unique Ed25519 keypair derived from its device ID. The private key never leaves the device. You can sign arbitrary data and verify signatures, enabling cryptographic proof that data originated from a specific Seed.

### Signing Workflow

1. **Sign data** with `POST /api/v1/custody/sign` — returns hex-encoded Ed25519 signature + public key.
2. **Verify** with `POST /api/v1/custody/verify` — pass the data, signature, and optionally a public key. Uses the device's own key if omitted.
3. **Attestation** with `GET /api/v1/custody/attestation` — returns a signed attestation proving the device booted with its identity, including epoch, vector count, and witness head.

Try it — Sign and verify
Sign

```bash
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/sign \
  -H 'Content-Type: application/json' -d '{"data":"hello world"}'
```

Click "Sign" to sign data...

## MCP Proxy (ADR-047)

The **Model Context Protocol** proxy exposes the Seed's capabilities to AI assistants (Claude, GPT, etc.) via JSON-RPC 2.0 over Streamable HTTP at `/mcp`. 12 tools across 6 groups, 4 resources, 3 guided prompts, and a default-deny policy engine.

### Architecture

#### Transport

Streamable HTTP at `/mcp`. POST for JSON-RPC, GET for SSE (planned), OPTIONS for CORS. Available on both HTTP (:80) and HTTPS (:8443). DNS rebinding protection via Origin validation.

#### Policy Engine

4-tier auth classes: `public` (always), `paired` (needs pairing), `privileged` (needs grant), `dangerous` (needs grant + confirm). Scope negotiation via MCP `initialize`.

#### Witness Binding

Every tool call that modifies state records a witness entry. Audit trail includes caller, args hash, result hash.

### Tool Scopes

| Scope | Tools | Description |
| --- | --- | --- |
| `default` | 24 | Essential tools for AI assistants (safe reads + query) |
| `full` | 114 | All canonical tools across 21 groups |
| `minimal` | 18 | 12 legacy v1 tools + 6 guide (backward compat) |

Set via `capabilities.experimental.cognitum.toolScope` in the `initialize` request.

### Auth Classes

| Class | Policy | Examples |
| --- | --- | --- |
| public | Always allowed | seed.guide.\*, seed.device.status |
| paired | Requires pairing | seed.memory.query, seed.store.status |
| privileged | Pairing + grant | seed.memory.upsert, seed.thermal.config\_set |
| dangerous | Grant + confirm | seed.firmware.update, seed.wifi.connect |

### Tool Groups (21)

Default Scope (24 tools) -- click to expand

| Group | Tools in Default | Count |
| --- | --- | --- |
| `guide` | overview, groups, endpoints, search, explain, tutorials | 6 |
| `device` | status, identity, security, cluster\_health | 4 |
| `witness` | chain, verify, get | 3 |
| `custody` | epoch, attestation, proof\_stats | 3 |
| `memory` | query | 1 |
| `rvf` | container.list, kernel.list | 2 |
| `store` | status | 1 |
| `sensor` | list | 1 |
| `swarm` | status, peers.list | 2 |
| `coherence` | profile | 1 |

Full Scope -- All 21 Groups (114 tools) -- click to expand

| Group | Tools | Auth Tier |
| --- | --- | --- |
| `guide` (6) | overview, groups, endpoints, search, explain, tutorials | public |
| `device` (5) | status, identity, security, build\_key, cluster\_health | paired |
| `witness` (3) | chain, verify, get | paired |
| `custody` (6) | epoch, attestation, proof\_stats, witness, sign, verify | mixed |
| `memory` (2) | query, upsert | mixed |
| `rvf` (5) | container.list, kernel.list, kernel.call, explore, inspect | mixed |
| `store` (12) | status, ingest, delete, query, compact, deleted, graph\_stats, sync\_pull, sync\_push, import, export, import\_formats | mixed |
| `sensor` (17) | list, gpio\_pins, gpio\_read, gpio\_write, stream, store\_status, embedding\_latest, embedding\_config\_get/set, drift\_status/history, actuators, reflex\_rules\_get/set, coprocessor\_status/latest, config | mixed |
| `thermal` (13) | state, governor, telemetry, silicon\_profile, characterize, accuracy, dvfs\_profile, turbo, boost, coherence, config\_get, config\_set, stats | mixed |
| `coherence` (5) | profile, history, phases, orphans, config | mixed |
| `cognitive` (7) | status, snapshot, witness, witness\_chain, tick, config\_get, config\_set | mixed |
| `pair` (4) | status, clients, initiate, window | dangerous |
| `firmware` (6) | status, update, upgrade\_status, upgrade\_check, upgrade\_apply, boot\_measurements | dangerous |
| `wifi` (3) | status, scan, connect | dangerous |
| `swarm` (5) | status, peers.list, peers.detail, peers.sync, sync\_stats | paired |
| `optimize` (3) | status, trigger, metrics | mixed |
| `boundary` (2) | get, recompute | mixed |
| `delta` (4) | stream, history, sync\_pull, sync\_push | paired |
| `delivery` (1) | image | paired |
| `admin` (5) | build\_key\_provision, profiles\_list, profiles\_create, demo\_coherence, demo\_ingest | dangerous |

### Connection Flow

```bash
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

### Try It — MCP Initialize + Status

Initialize & Get Status

Click "Initialize & Get Status" to test MCP...

### Try It — MCP Tools List

List Tools

Click "List Tools" to see MCP tools (scope-dependent)...

### Try It — MCP Query Vectors

Query (k=5)

Click "Query" to search vectors via MCP...

### Resources & Prompts

**Resources** (read via `resources/read`):

| URI Pattern | Description |
| --- | --- |
| `seed://{deviceId}/status` | Real-time device status and metrics |
| `rvf://{deviceId}/store` | Vector store epoch, vectors, dimension |
| `witness://{deviceId}/chain` | Witness chain head hash and depth |
| `telemetry://{deviceId}/thermal` | Thermal governor state |

**Prompts** (expand via `prompts/get`):

| Prompt | Arguments | Description |
| --- | --- | --- |
| `seed_diagnose` | (none) | Guided health diagnosis: status, witness, thermal, store |
| `seed_safe_gpio_setup` | pin, direction | Safe GPIO pin configuration with policy check |
| `seed_run_kernel` | kernelId | Run an RVF kernel with safety checks and witness verification |

### Batch Requests

Send multiple JSON-RPC calls in a single HTTP POST as a JSON array. Notifications (no `id`) return HTTP 202.

```bash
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

#### Claude Desktop / Claude Code

Add to your `claude_desktop_config.json` or `.claude/settings.json`:

```bash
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

#### Any MCP-Compatible Client

Point your client at the Streamable HTTP endpoint:

| Setting | Value |
| --- | --- |
| Endpoint URL | `http://169.254.42.1/mcp` (USB) or `https://169.254.42.1:8443/mcp` (TLS) |
| Transport | Streamable HTTP (POST JSON-RPC 2.0) |
| Protocol Version | `2025-11-25` |
| Auth | None required for `Observe` + `Memory` groups |

#### MCP Handshake Sequence

Every MCP session follows this 3-step flow:

```bash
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

#### Available Capabilities

| Capability | Methods | Count |
| --- | --- | --- |
| Tools | `tools/list`, `tools/call` | 12 tools in 6 groups |
| Resources | `resources/list`, `resources/read`, `resources/subscribe` | 4 static + 3 templates |
| Prompts | `prompts/list`, `prompts/get` | 3 guided prompts |
| Tasks | `tasks/list`, `tasks/get`, `tasks/cancel` | Async tool execution |
| Logging | `logging/setLevel` | Runtime log control |

#### Example: Query Vectors from Claude

Once configured, Claude can use natural language:

```bash
# User: "Search the seed for vectors similar to [0.1, 0.2, ...]"
# Claude calls: seed.memory.query with {"query":[0.1,0.2,...], "k":10}
# User: "What's the device status?"
# Claude calls: seed.status.get
# User: "Diagnose this seed"
# Claude uses prompt: seed_diagnose
```

#### WiFi Access (SSH Tunnel)

If connecting over WiFi instead of USB, tunnel MCP through SSH for security:

```bash
ssh -L 8444:127.0.0.1:8444 genesis@cognitum.local
```

Then point your MCP client at `http://localhost:8444/mcp`.

## Sensor Subsystem (ADR-041)

The sensor loop samples 6 channels at 10 Hz, producing 45-dimensional embeddings. The pipeline flows: **raw samples** → **sliding window** → **feature extraction** (5 stats per channel + pairwise cross-correlations) → **HD gate** (1024-bit hyperdimensional hash for anomaly screening) → **drift detection** (Page-Hinkley + ADWIN + Reservoir ESN) → **reflex arc** (sensor-to-actuator rules).

### Embedding Dimensions

For C channels, the embedding has 5C + C\*(C-1)/2 dimensions:

| Component | Count (6 channels) | Description |
| --- | --- | --- |
| Mean | 6 | Average value per channel |
| Std Dev | 6 | Variability per channel |
| Min | 6 | Minimum in window |
| Max | 6 | Maximum in window |
| Slope | 6 | Trend direction per channel |
| Cross-correlations | 15 | All C\*(C-1)/2 pairwise correlations |
| **Total** | **45** |  |

### Drift Detection

Three independent detectors run simultaneously. An alarm fires when any detector triggers:

| Detector | What It Detects | Speed |
| --- | --- | --- |
| Page-Hinkley | Mean shift (gradual) | Slow, stable |
| ADWIN | Distribution change | Adaptive window |
| Reservoir ESN | Nonlinear drift (64 neurons) | Fast, sensitive |

Try it — Live sensor readings
Get

Click "Get" to fetch sensor readings...

### Available Drivers

| Driver | Channels | Interface | Notes |
| --- | --- | --- | --- |
| `synthetic` | 6 virtual | Software | Default, always available, sine + noise |
| `bme280` | Temp, humidity, pressure | I2C (0x76/0x77) | Requires physical sensor on GPIO 2/3 |
| `i2c_adc` | 4 analog | I2C | ADS1115 or similar ADC |
| `spi_adc` | 8 analog | SPI | MCP3008 or similar |
| `gpio_digital` | N digital pins | GPIO | Reed switch, button, PIR |
| `uart_coprocessor` | Variable | UART | External MCU forwarding data |

## Thermal Governor (ADR-043)

A 1 Hz DVFS governor manages CPU frequency across 4 steps based on SoC temperature, workload demand, and per-chip silicon characterization. The governor runs a 5-step decision pipeline every tick:

1. **Firmware veto** — check for hardware throttle flags
2. **Thermal ceiling** — cap frequency based on temperature zone
3. **Predictive preemption** — if temperature derivative is rising fast, step down early
4. **Demand target** — set frequency based on workload (fragility score, query rate)
5. **Turbo management** — burst scheduler with cooldown

### Thermal Zones

| Zone | Range | Governor Action |
| --- | --- | --- |
| Cool | < 55°C | Normal operation, all frequencies allowed |
| Warm | 55–70°C | Caution, step down if temperature rising fast |
| Hot | 70–78°C | Capped at stock (1000 MHz), no boost |
| Critical | ≥ 78°C | Emergency drop to 600 MHz |

Zones use 3°C hysteresis to prevent oscillation at boundaries.

### Frequency Steps

| Step | Frequency | Demand Level |
| --- | --- | --- |
| 0 | 600 MHz | Idle — no active queries or ingestion |
| 1 | 1000 MHz | Background — optimizer running, light load |
| 2 | 1200 MHz | Boost — active queries or boundary analysis |
| 3 | 1300 MHz | TurboBurst — time-limited, kNN rebuild or characterization |

Try it — Thermal state
Get

Click "Get" to read thermal...

## Temporal Coherence (ADR-042)

Temporal coherence tracks the structural stability of the vector store over time. Every 10 seconds, the optimizer collects a **time slice** — a snapshot of the kNN graph's similarity structure. Coherence is computed by comparing adjacent slices: a score of 1.0 means the structure is perfectly stable; 0.0 means complete restructuring between slices.

### Phase Boundaries

A **phase boundary** marks a structural regime change — the point where the vector store's topology shifted significantly (e.g., a burst of new data changed cluster structure). Boundaries must persist across N consecutive recomputes to be reported, preventing false positives from transient noise.

### Interpreting Scores

| Score Range | Meaning |
| --- | --- |
| 0.95 – 1.00 | Highly stable — no structural changes |
| 0.80 – 0.95 | Normal operation — minor drift from new data |
| 0.50 – 0.80 | Active restructuring — significant data changes |
| < 0.50 | Major regime change — topology has fundamentally shifted |

Try it — Coherence profile
Get

Click "Get" to fetch profile...

## Cognitive Container

The cognitive container runs spectral graph analysis on the kNN graph every 30 seconds. Each tick computes a **Spectral Coherence Score (SCS)** — a measure of graph connectivity via eigenvalue analysis. It accumulates evidence over time and appends tamper-evident receipts to a secondary witness chain independent of the RVF store's chain.

### Dual Witness Chains

|  | RVF Store Chain | Cognitive Chain |
| --- | --- | --- |
| Hash | SHA-256 (XOR/add) | SipHash-2-4 |
| Trigger | Every write operation | Every 30s cognitive tick |
| Contents | Vector IDs, epoch | SCS score, evidence, graph edges |
| Bridge | Sentinel metadata entries cross-reference receipt hashes between chains | |

### Memory Budget

The container uses a 512 KB memory slab (reduced from the default 4 MB for the Seed's 512 MB RAM). Max retained receipts: 1000. Both are configurable via `PUT /api/v1/cognitive/config`.

Try it — Cognitive status
Get

Click "Get" to fetch cognitive status...

## Import / Export

Import `.rvf` files from the filesystem (placed via SCP or USB) or export the current store. Import validates dimension match (rejects with 409 on mismatch) and deduplicates by content hash. The Seed's 64 KB HTTP body limit means large files must be placed on the filesystem first, then imported by path.

Try it — Supported formats
Get

Click "Get" to check formats...

## How-To: Ingest Vectors

Ingest vectors via the JSON API or by importing `.rvf` files.

### API Ingest (small batches)

Send vectors as `[id, [f32...]]` pairs. The array length must match the store dimension (default 8). IDs are u64; use 0 for auto-generated content-hash IDs.

```bash
# Single vector
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Content-Type: application/json' \
  -d '{"vectors":[[1,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}'

# Batch of 3 vectors with content-hash dedup
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -d '{"vectors":[[0,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]],[0,[0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2]],[0,[0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]]],"dedup":true}'
```

### File Import (large datasets)

```bash
# 1. Copy .rvf file to the Seed
scp my-data.rvf genesis@169.254.42.1:~/

# 2. Import via API (reads from filesystem)
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -d '{"path":"/home/genesis/my-data.rvf"}'

# 3. Check result
curl -sk https://169.254.42.1:8443/api/v1/store/status
```

### Python Client Example

```bash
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

## How-To: Change Vector Dimension

The store dimension is set by the first ingested vector and cannot be changed without resetting the store. All subsequent vectors must match this dimension.

### Setting the Dimension

1. **Fresh store** — the first ingest sets the dimension. If you ingest an 8-dim vector, the store is 8-dim forever (until reset).
2. **Dimension mismatch** — if you ingest a vector with the wrong dimension, you get a `400` error: `"dimension mismatch: expected 8, got 16"`.
3. **Import mismatch** — importing an `.rvf` file with a different dimension returns `409 Conflict`.

### Resetting to a New Dimension

```bash
# 1. SSH into the Seed
ssh genesis@169.254.42.1

# 2. Stop the agent
sudo systemctl stop cognitum-agent

# 3. Remove the store file (WARNING: deletes all vectors)
sudo rm /var/lib/cognitum/rvf-store/*.rvf

# 4. Restart
sudo systemctl start cognitum-agent

# 5. Ingest with your new dimension (e.g., 128-dim)
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -d '{"vectors":[[1,[0.1,0.2,...128 values...]]]}'
```

**Note:** Changing dimension also changes the sensor embedding dimension formula. The sensor subsystem always produces 5C + C\*(C-1)/2 dimensions (45 for 6 channels). If your store dimension doesn't match the sensor embedding dimension, sensor embeddings won't be stored.

## How-To: Add Real Sensors

The default configuration uses 6 synthetic (software) channels. To add real hardware sensors, wire them to the Seed's GPIO header and update the sensor configuration.

### Example: BME280 (Temperature + Humidity + Pressure)

1. **Wire the sensor** to the I2C bus: VCC → 3.3V (pin 1), GND → GND (pin 6), SDA → GPIO 2 (pin 3), SCL → GPIO 3 (pin 5).
2. **Enable I2C** on the Pi: `sudo raspi-config` → Interface Options → I2C → Enable.
3. **Verify detection**: `i2cdetect -y 1` should show the BME280 at address `0x76` or `0x77`.
4. **Update sensor config** via the API (requires pairing):

   ```bash
   curl -sk -X PUT https://169.254.42.1:8443/api/v1/sensor/embedding/config \
     -H 'Content-Type: application/json' \
     -d '{"drivers":[{"type":"bme280","bus":1,"address":"0x76"}]}'
   ```
5. **Verify readings**: `GET /api/v1/sensor/stream` should show real temperature, humidity, and pressure values instead of synthetic sine waves.

### Example: GPIO Digital (Reed Switch / PIR)

1. **Wire**: connect the switch between a GPIO pin (e.g., GPIO 17, pin 11) and GND. The internal pull-up provides the high state.
2. **Configure**: add a `gpio_digital` driver entry with the pin number.
3. **Read**: `GET /api/v1/sensor/gpio/pins` shows pin states.

**Tip:** Adding more channels changes the embedding dimension. With 9 channels (6 synthetic + 3 BME280), the embedding becomes 5\*9 + 9\*8/2 = 81 dimensions. Make sure your store dimension accommodates this if you're storing sensor embeddings.

## How-To: Configure Reflex Rules

Reflex rules define automatic sensor-to-actuator responses. When a trigger condition is met, the reflex arc fires the specified actuator action. Rules have priorities and cooldown periods to prevent rapid-fire toggling.

### Rule Structure

```bash
{
  "name": "high-temp-alert",
  "trigger": {
    "type": "threshold",        // threshold | drift | fragility
    "channel": "temperature",
    "op": "gt",                  // gt | lt | eq
    "value": 60.0
  },
  "action": {
    "type": "fire",             // fire | release | pwm
    "actuator": 0
  },
  "cooldown_ms": 5000,
  "priority": 1                  // lower = higher priority
}
```

### Trigger Types

| Type | Fires When |
| --- | --- |
| `threshold` | A sensor channel exceeds or drops below a value |
| `drift` | Any drift detector fires (PH, ADWIN, or ESN) |
| `fragility` | kNN graph fragility exceeds a threshold (0.0–1.0) |

Update rules via `PUT /api/v1/sensor/reflex/rules` (requires pairing). Safety-first: fragility checks run before boundary analysis to prevent cascading failures.

## How-To: Silicon Characterization

Each Pi chip is slightly different. Silicon characterization tests your specific chip to find its maximum stable overclock frequency.

1. **Trigger characterization**: `POST /api/v1/thermal/characterize` (requires pairing). This takes ~30 seconds.
2. The test runs boundary analysis 10 times at each frequency step [600, 1000, 1200, 1300 MHz] and compares SHA-256 hashes of the partition results.
3. If all 10 runs produce identical hashes at a frequency, that step is marked **stable**.
4. The governor's max frequency is automatically capped at the highest stable step.
5. **View results**: `GET /api/v1/thermal/silicon-profile` shows pass/fail per step.

Try it — View silicon profile
Get

Click "Get" to view silicon profile...

## How-To: Export & Backup

### Export via API

```bash
# Export store to a file on the Seed
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -d '{"path":"/tmp/backup.rvf"}'

# Download it to your computer
scp genesis@169.254.42.1:/tmp/backup.rvf ./backup.rvf
```

### Full Sync (all live vectors)

```bash
# Pull all vectors as JSON
curl -sk https://169.254.42.1:8443/api/v1/store/sync > vectors.json
```

### SD Card Image

```bash
# On the Pi: zero free space for better compression
sudo dd if=/dev/zero of=/tmp/zero bs=4M 2>/dev/null; sudo rm /tmp/zero

# On your computer: image the SD card
# (replace sdX with your SD card device)
sudo dd if=/dev/sdX bs=4M status=progress | gzip > cognitum-backup.img.gz
```

## File Transfer

Upload RVF vector files or download the current store. The Seed accepts uploads up to 64 KB via HTTP; for larger files, use the SCP workflow below.

Upload Vectors

Download Store

SCP Helper

### Ingest Vectors via JSON

Paste vector data as JSON arrays. Each vector is `[id, [f32...]]`. Use `0` for auto-generated content-hash IDs.

Vector Data (JSON)

Array of [id, [components...]]. Dimension must match the store.

Options

 Content-hash deduplication

Ingest
Load Sample (100 vectors)

### Download Store as JSON

Export all live vectors from the store as a JSON file for backup or transfer to another Seed.

Download Vectors
Export as RVF (on device)

Export RVF Path (on-device filesystem)

The RVF file will be saved on the Seed. Download it later via SCP.

### SCP Commands for Large Files

For files larger than 64 KB, copy them to the Seed via SCP and then import via the API.

Your file path

Seed address

Remote path

Generated commands:

```bash
# 1. Copy file to Seed
scp my-data.rvf genesis@169.254.42.1:/home/genesis/

# 2. Import via API
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H 'Content-Type: application/json' \
  -d '{"path":"/home/genesis/my-data.rvf"}'

# 3. Verify
curl -sk https://169.254.42.1:8443/api/v1/store/status
```

Update Commands

## Store Operations

Query, inspect, and manage the vector store directly from this page.

Query

Lookup

Delete

Maintenance

### k-NN Similarity Search

Query Vector (comma-separated floats)

k (neighbors)

Metric

Cosine
L2 (Euclidean)
Dot Product

Search

### Vector Lookup by ID

Vector ID (u64)

Lookup
Get Neighbors

### Delete Vectors

Vector IDs (comma-separated)

Soft-delete: vectors are tombstoned, not erased. Use compaction to reclaim space.

Delete Vectors

### Store Maintenance

#### Compact Store

Rewrite RVF excluding deleted vectors. Reclaims disk space.

#### Store Status

Vector count, epoch, dimension, file size.

#### Graph Health

kNN graph: nodes, edges, orphans, avg degree.

#### View Deleted

List tombstoned vector IDs.

## Configuration

View and update device configuration. Write operations require pairing.

#### Thermal Governor

Click to load

Max Frequency Step0=600, 1=1000, 2=1200, 3=1300 MHz

Demand Holdoff (ticks)Ticks before allowing freq change

Turbo Max Duration (s)

Turbo Cooldown (s)

Reload
Save

#### Temporal Coherence

Click to load

Smoothing AlphaEMA weight (0=slow, 1=instant)

Similarity GateMin similarity for edge

Max SlicesTime window size

Slice Mode
Time-basedEpoch-based

Reload
Save

#### Cognitive Container

Click to load

Tick Interval (cycles)1 cycle = 10s optimizer interval

Slab Size (KB)Memory budget for container

Max ReceiptsRetained witness receipts

Enabled
YesNo

Reload
Save

#### Sensor Pipeline

Click to load

Current sensor configuration (read-only view). Use `PUT /api/v1/sensor/embedding/config` for updates.

Click header to load...

Reload

## Device Management

Monitor and control device operations. Destructive actions require pairing and confirmation.

### Quick Actions

#### Device Status

ID, uptime, vectors, epoch, paired state

#### Identity

UUID, Ed25519 public key, firmware version

#### Security Status

Auth, protections, boot integrity

#### Firmware Slots

A/B slot info, boot count, rollback state

### Optimization

#### Optimizer Status

Loop state, cycle count, last run

#### Force Optimize

Trigger immediate optimization cycle

#### Recompute Boundary

Force fresh Stoer-Wagner min-cut analysis

#### Force Cognitive Tick

Immediate spectral analysis + receipt

### Thermal & Characterization

#### Thermal State

Temperature, zone, frequency, throttle flags

#### Session Stats

Zone/freq distribution, transitions, peak temp

#### Silicon Characterize

Test each freq step for stability (~30s)

#### Turbo Burst

Request temporary turbo boost

### Witness & Custody

#### Witness Chain

View the tamper-evident hash chain

#### Verify Chain

End-to-end integrity check

#### Boot Attestation

Signed proof of device identity

#### Firmware Version

Running version and build target

## Core API Endpoints (30)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/status` | Device status: ID, uptime, vectors, epoch, dimension, paired |
| GET | `/api/v1/identity` | Device UUID, Ed25519 public key, firmware version |
| GET | `/api/v1/pair/status` | Pairing state and window countdown |
| POST | `/api/v1/pair` | Pair this client (requires open window), returns bearer token |
| POST | `/api/v1/pair/window` | Open 30s pairing window (localhost only) |
| GET | `/api/v1/pair/clients` | List paired clients (name, created\_at, last\_seen) |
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

## Store v2 API Endpoints (9)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/store/vectors/{id}` | O(1) lookup: vector data, metadata, slot, deletion status |
| PUTAUTH | `/api/v1/store/vectors/{id}/metadata` | Update metadata without re-ingesting the vector |
| DELETEAUTH | `/api/v1/store/vectors` | Batch delete (alias of POST /store/delete) |
| POSTAUTH | `/api/v1/store/compact` | Manual compaction: rewrite RVF excluding deleted |
| GET | `/api/v1/store/deleted` | List tombstoned vector IDs |
| GET | `/api/v1/store/graph/stats` | kNN graph health: nodes, edges, avg degree, orphans |
| GET | `/api/v1/store/graph/neighbors/{id}` | k=16 nearest neighbors with similarity scores |
| GET | `/api/v1/delta/stream` | Current store snapshot: epoch, vectors, witness head |
| GET | `/api/v1/delta/history` | Full delta history since boot |

## Sensor API Endpoints (17)

| Method | Path | Description |
| --- | --- | --- |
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

## Thermal API Endpoints (13)

| Method | Path | Description |
| --- | --- | --- |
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

## Coherence API Endpoints (5)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/coherence/profile` | Current temporal coherence score and slice count |
| GET | `/api/v1/coherence/profile/history` | Last 10 profiles (ring buffer) |
| GET | `/api/v1/coherence/phases` | Detected phase boundaries with persistence count |
| GET | `/api/v1/coherence/orphans` | Vectors with no kNN connections |
| PUTAUTH | `/api/v1/coherence/config` | Update temporal parameters |

## Cognitive API Endpoints (7)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/cognitive/status` | Epoch, tick count, SCS, chain validity |
| GET | `/api/v1/cognitive/snapshot` | Full container snapshot (edges, evidence, SCS) |
| GET | `/api/v1/cognitive/witness` | Latest receipt + chain verification |
| GET | `/api/v1/cognitive/witness/chain` | All retained receipts (up to 1000) |
| POSTAUTH | `/api/v1/cognitive/tick` | Force immediate cognitive tick |
| GET | `/api/v1/cognitive/config` | Container configuration |
| PUTAUTH | `/api/v1/cognitive/config` | Update container configuration |

## Import / Export Endpoints (3)

| Method | Path | Description |
| --- | --- | --- |
| POSTAUTH | `/api/v1/store/import` | Import .rvf from filesystem path (validates dim) |
| POSTAUTH | `/api/v1/store/export` | Export store as .rvf to filesystem path |
| GET | `/api/v1/store/import/formats` | Supported formats and dimension info |

## Security & Firmware Endpoints (8)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/security/status` | Auth method, protections, witness algorithm, build key status |
| GET | `/api/v1/security/build-key` | Build key configuration and public key hex |
| GET | `/api/v1/firmware/status` | A/B slot info, boot count, rollback state |
| POSTAUTH | `/api/v1/firmware/update` | Ed25519-verified OTA update (X-Signature header or inline sig) |
| GET | `/api/v1/boot/measurements` | Measured boot chain hashes (ADR-045 Software TEE) |
| GET | `/api/v1/wifi/status` | WiFi connection state and saved networks |
| GET | `/api/v1/wifi/scan` | Scan for available WiFi networks (calls nmcli) |
| POSTAUTH | `/api/v1/wifi/connect` | Connect to WiFi network (ssid + password in JSON body) |

## Mesh Overlay Endpoints (7)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/mesh/status` | Overlay status: registration, NAT type, connected peers, uptime |
| GET | `/api/v1/mesh/peers` | List connected mesh peers with overlay IPs, latency, state |
| POST | `/api/v1/mesh/send` | Send message to a remote peer (target + payload) |
| GET | `/api/v1/mesh/resolve/{name}` | Resolve peer hostname to overlay IP |
| GET | `/api/v1/mesh/security` | Security config, feature flags, disable methods |
| POST | `/api/v1/mesh/disable` | Disable mesh at runtime (localhost only) |
| POST | `/api/v1/mesh/enable` | Re-enable mesh at runtime (localhost only) |

Mesh endpoints require the `mesh` feature to be compiled. Returns 404 when mesh is not available. The `/disable` and `/enable` endpoints only work from localhost (127.0.0.1 or USB 169.254.42.1) for security.

## Sync & Swarm Endpoints (10)

| Method | Path | Description |
| --- | --- | --- |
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

### Delta Sync Example

```bash
# Pull only changes since epoch 50
curl -sk "https://169.254.42.1:8443/api/v1/store/sync?since_epoch=50"
# Response: {"is_delta":true, "vectors":[...], "deletions":[12,45], "current_epoch":73}

# Push changes to peer
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/sync \
  -H "Content-Type: application/json" \
  -d '{"vectors":[[1,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]],"deletions":[99],"source_device_id":"peer-uuid","source_epoch":30}'
```

## MCP Tools — 114 Tools, 21 Groups (ADR-058)

All MCP communication uses JSON-RPC 2.0 via `POST /mcp`. Session must be initialized before calling tools. Scope controls how many tools are advertised.

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `initialize` | Start session with scope negotiation (`experimental.cognitum.toolScope`) |
| POST | `tools/list` | List tools (scope-filtered) with annotations: authClass, readOnlyHint, destructiveHint |
| POST | `tools/call` | Call a tool by name. Auth class enforced. Audit trail for mutations. |
| POST | `resources/list`, `resources/read` | 4 resources (status, store, witness, thermal) |
| POST | `prompts/list`, `prompts/get` | 3 guided prompts (diagnose, gpio setup, run kernel) |
| POST | `tasks/list`, `tasks/get`, `tasks/cancel` | Async task management |

Group A: Guide (6 tools) -- public, always available

| Tool | Auth | Description |
| --- | --- | --- |
| `seed.guide.overview` | public | System overview: architecture, capabilities, all groups |
| `seed.guide.groups` | public | List tool groups with counts and auth tiers |
| `seed.guide.endpoints` | public | List endpoints by group with params, auth, examples |
| `seed.guide.search` | public | Search tools by keyword across all groups |
| `seed.guide.explain` | public | Explain concepts: witness chain, RVF, DVFS, NCM, etc. |
| `seed.guide.tutorials` | public | Step-by-step workflows: pair, query, ingest, gpio, ota, etc. |

Group B: Device (5 tools)

| Tool | Auth | Endpoint | Description |
| --- | --- | --- | --- |
| `seed.device.status` | public | GET /api/v1/status | Hardware, firmware, uptime, store stats |
| `seed.device.identity` | paired | GET /api/v1/identity | UUID, public key, cert fingerprint |
| `seed.device.security` | paired | GET /api/v1/security/status | Security posture: TLS, auth, rate limits |
| `seed.device.build_key` | paired | GET /api/v1/security/build-key | Build key status |
| `seed.device.cluster_health` | paired | GET /api/v1/cluster/health | Cluster health (multi-seed) |

Groups C-D: Witness (3) + Custody (6)

| Tool | Auth | Description |
| --- | --- | --- |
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
| --- | --- | --- |
| `seed.memory.query` | paired | Semantic search with filters, witness tracking |
| `seed.memory.upsert` | privileged | Insert/update vectors |
| `seed.rvf.container.list` | paired | List RVF containers |
| `seed.rvf.kernel.list` | paired | List available kernels |
| `seed.rvf.kernel.call` | privileged\* | Execute kernel (escalates to dangerous for mutating) |
| `seed.rvf.explore` | public | Explore RVF internals by aspect |
| `seed.rvf.inspect` | paired | Inspect RVF entry: binary header, witness, metadata |
| `seed.store.*` (12) | mixed | status, ingest, delete, query, compact, deleted, graph\_stats, sync\_pull/push, import, export, import\_formats |

Groups H-K: Sensor (17) + Thermal (13) + Coherence (5) + Cognitive (7)

| Tool | Auth | Description |
| --- | --- | --- |
| `seed.sensor.*` (17) | mixed | list, gpio\_pins/read/write, stream, embeddings, drift, actuators, reflex rules, coprocessor, config |
| `seed.thermal.*` (13) | mixed | state, governor, telemetry, silicon profile, characterize, accuracy, DVFS, turbo, boost, coherence, config, stats |
| `seed.coherence.*` (5) | mixed | profile, history, phases, orphans, config |
| `seed.cognitive.*` (7) | mixed | status, snapshot, witness, witness\_chain, tick, config\_get, config\_set |

Groups L-N: Pair (4) + Firmware (6) + WiFi (3) -- dangerous

| Tool | Auth | Description |
| --- | --- | --- |
| `seed.pair.*` (4) | dangerous | status, clients, initiate, window |
| `seed.firmware.*` (6) | dangerous | status, update, upgrade\_status/check/apply, boot\_measurements |
| `seed.wifi.*` (3) | dangerous | status, scan, connect |

Groups P-U: Swarm (5) + Optimize (3) + Boundary (2) + Delta (4) + Delivery (1) + Admin (5)

| Tool | Auth | Description |
| --- | --- | --- |
| `seed.swarm.*` (5) | paired | status, peers.list/detail/sync, sync\_stats |
| `seed.optimize.*` (3) | mixed | status, trigger, metrics |
| `seed.boundary.*` (2) | mixed | get, recompute |
| `seed.delta.*` (4) | paired | stream, history, sync\_pull, sync\_push |
| `seed.delivery.image` | paired | Get delivery image |
| `seed.admin.*` (5) | dangerous | build\_key\_provision, profiles\_list/create, demo\_coherence/ingest |

### Wire Format

```bash
# Request (using canonical tool name):
{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}

# Response (with annotations):
{"jsonrpc":"2.0","result":{"content":[{"type":"text","text":"{\"deviceId\":\"...\",\"uptimeSecs\":120,...}"}]},"id":3}

# Auth denied (wrong auth class):
{"jsonrpc":"2.0","error":{"code":-32001,"message":"Auth class 'dangerous' required","data":{"tool":"seed.firmware.update","requiredAuthClass":"dangerous"}},"id":4}
```

### Headers

| Header | Direction | Description |
| --- | --- | --- |
| `Mcp-Session-Id` | Response | Session ID per MCP Streamable HTTP spec (SHA-256 of device ID + timestamp). Clients MUST echo this back on subsequent requests. |
| `X-MCP-Session` | Response | Legacy alias of `Mcp-Session-Id`; emitted alongside it through v0.21.x and removed in v0.22. |
| `Origin` | Request | Validated for DNS rebinding protection. Allowed: localhost, 169.254.42.1, cognitum.local, file:// |

## Upgrade & Other Endpoints (2)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/api/v1/upgrade/status` | Running firmware version and build target |
| POSTAUTH | `/api/v1/upgrade/apply` | Upload new binary (octet-stream body) |
| GET | `/api/v1/upgrade/check` | Remote update check (version, build-key status, OTA methods, network) |
| GET | `/api/v1/ota/config` | Auto-update settings (enabled, interval, channel, last check) |
| POSTAUTH | `/api/v1/ota/config` | Change auto-update settings (disable or adjust interval) |
| POSTAUTH | `/api/v1/ota/check-now` | Force an immediate auto-update check (wakes the 6h sleep) |
| GET | `/api/v1/ota/log` | History of applied OTA updates (from, to, sha256, timestamp) |

### OTA auto-update behavior

Every 6 hours by default, the agent fetches `https://storage.googleapis.com/cognitum-apps/firmware/latest.json`, compares versions, and if newer, downloads + verifies SHA-256 + atomically replaces the binary + restarts the service. Default: **enabled**.

**Disable auto-update** (AUTH required):

```bash
curl -sk -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -d '{"enabled":false}' https://<seed>:8443/api/v1/ota/config
```

**Force an immediate check** (AUTH required):

```bash
curl -sk -X POST -H "Authorization: Bearer $TOKEN" \
  https://<seed>:8443/api/v1/ota/check-now
```

The call returns `{"triggered":true}` immediately — the update check runs asynchronously. Poll `GET /api/v1/upgrade/check` to see `last_check_epoch` / `last_update_version` reflect the outcome. If an update is applied, the service restarts ~2s after the download completes.

**CLI disable** (requires editing the systemd unit): add `--no-auto-update` to `ExecStart` in `cognitum-agent.service`, then `systemctl daemon-reload && systemctl restart cognitum-agent`.

## Hardware

| Component | Specification |
| --- | --- |
| SoC | Quad-core Cortex-A53 @ 1 GHz (overclockable to 1.3 GHz) |
| RAM | 512 MB LPDDR2 |
| WiFi | 2.4 GHz 802.11b/g/n |
| Bluetooth | BLE 4.2 |
| USB | 1x Micro-USB OTG (data), 1x Micro-USB (power only) |
| GPIO | 40-pin header (I2C, SPI, UART) |
| Storage | microSD (16-32 GB recommended) |

### GPIO Pin Assignments

| Pin | GPIO | Function |
| --- | --- | --- |
| 3, 5 | 2, 3 | I2C SDA/SCL (sensor expansion) |
| 8, 10 | 14, 15 | UART TX/RX (serial console / coprocessor) |
| 11 | 17 | Status LED (heartbeat) |
| 13 | 27 | Factory reset button (hold 10s) |
| 19, 21, 23, 24 | 10, 9, 11, 8 | SPI (sensor expansion) |

### Performance Benchmarks (20k vectors, dim=8)

| Metric | Value |
| --- | --- |
| Binary size | 2.27 MB (stripped ARM ELF) |
| RSS memory | 7.5 MB (20k vectors + sensor + temporal) |
| API response (avg) | 54 ms (TLS) |
| k-NN query (k=10) | 85 ms |
| Ingest 100 vectors | 84 ms |
| kNN graph rebuild (20k, k=16) | 72 s (batched, API stays responsive) |
| Startup (20k replay) | < 1 s |

## Security

| Layer | Mechanism |
| --- | --- |
| Transport | TLS 1.2+ with CA-signed ECDSA P-256 certificate (install trust cert from USB drive for zero warnings); mTLS auto-enabled when client CA exists |
| Authentication | Pairing token (persistent across reboots) + GCRA rate limiter with auth-failure blocking |
| Signing | Ed25519 device key (ring library, no OpenSSL) |
| Witness chain | SHA-256 cryptographic hash chain (backward-compatible with legacy XOR/add) |
| OTA firmware | Ed25519 signature verification — detached (`X-Signature` header) or inline (`X-Signed: true`) |
| Build key | Auto-loaded from `/var/lib/cognitum/tls/build-key.pub` or `./build-key.pub` |
| Root filesystem | Squashfs (structurally immutable) |
| Process isolation | systemd hardening (NoNewPrivileges, ProtectSystem) + seccomp-BPF syscall filter |
| Path validation | Canonicalize + allowlist prevents directory traversal |
| Sleep prevention | 5-layer USB keep-alive (kernel, gadget, watchdog, keepalive, masked sleep) |
| Anomaly detection | HD Gate + drift detection + temporal fingerprint |
| Sync | Epoch-based delta sync — only changed vectors/deletions transferred |

### Witness Chain Verification

Every store mutation (ingest, delete, compact, metadata update) appends a **SHA-256** witness hash: `SHA-256(prev_hash || entry_data)`. The chain is tamper-evident — flipping any byte in any entry breaks all subsequent hashes.

```bash
# Verify the full witness chain
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
# {"valid":true, "algorithm":"sha256", "head":"a1b2c3...", "entries_verified":20000}
```

### OTA Firmware Verification

When a build key is configured, firmware updates require a valid Ed25519 signature. Two modes are supported:

```bash
# Mode 1: Detached signature (X-Signature header, hex-encoded)
curl -sk -X POST https://169.254.42.1:8443/api/v1/firmware/update \
  -H "X-Signature: a1b2c3d4..." \
  --data-binary @cognitum-agent

# Mode 2: Inline signature (last 64 bytes of body)
cat cognitum-agent signature.bin | \
curl -sk -X POST https://169.254.42.1:8443/api/v1/firmware/update \
  -H "X-Signed: true" \
  --data-binary @-
```

### mTLS Auto-Enable

If a client CA certificate exists at the well-known path, mTLS is automatically enabled in optional mode. No flag needed.

```bash
# Production: /var/lib/cognitum/tls/client-ca.pem
# Virtual:    ./client-ca.pem

# Check mTLS status
curl -sk https://169.254.42.1:8443/api/v1/security/status | jq .mtls_active
```

### Mesh Overlay Networking (ADR-084)

The mesh overlay enables secure peer-to-peer connectivity between seeds across the internet. It uses QUIC tunnels with mutual TLS (mTLS) authentication via the existing CA infrastructure.

| Feature | What It Does | Risk Level |
| --- | --- | --- |
| Peer-to-peer tunnels | Encrypted sync between remote seeds | Low — mTLS + ChaCha20 |
| NAT traversal | Connects seeds behind firewalls | Low — STUN + hole-punch |
| Relay fallback | Routes through GCP when direct fails | Medium — GCP sees metadata |
| Remote shell access | Browser-to-seed terminal via gateway | **High — disable if not needed** |
| Control plane | Peer discovery and ACLs via GCP | Medium — cloud dependency |

#### How to Disable Mesh Features

Multiple methods for defense-in-depth. Use whichever fits your security posture:

```bash
# ── Method 1: Disable ALL mesh networking ──
# Add --no-mesh to the systemd service:
sudo sed -i 's|ExecStart=/opt/cognitum/cognitum-agent|ExecStart=/opt/cognitum/cognitum-agent --no-mesh|' \
  /etc/systemd/system/cognitum-agent.service
sudo systemctl daemon-reload && sudo systemctl restart cognitum-agent

# ── Method 2: Disable remote access only (keep mesh sync) ──
# Seed still syncs with peers but rejects shell/UI proxy requests
sudo sed -i 's|ExecStart=/opt/cognitum/cognitum-agent|ExecStart=/opt/cognitum/cognitum-agent --no-remote|' \
  /etc/systemd/system/cognitum-agent.service
sudo systemctl daemon-reload && sudo systemctl restart cognitum-agent

# ── Method 3: LAN-only mesh (no cloud, no relay) ──
# Peers discovered via mDNS only, encrypted tunnels, no GCP contact
sudo sed -i 's|ExecStart=/opt/cognitum/cognitum-agent|ExecStart=/opt/cognitum/cognitum-agent --mesh-local-only|' \
  /etc/systemd/system/cognitum-agent.service
sudo systemctl daemon-reload && sudo systemctl restart cognitum-agent

# ── Method 4: Disable via config file ──
echo '{"enabled": false}' | sudo tee /var/lib/cognitum/mesh-config.json
sudo systemctl restart cognitum-agent

# ── Method 5: Disable at runtime (no restart needed) ──
curl -sk -X POST http://169.254.42.1/api/v1/mesh/disable
# Re-enable: curl -sk -X POST http://169.254.42.1/api/v1/mesh/enable

# ── Method 6: Remove mesh config permanently ──
sudo rm /var/lib/cognitum/mesh-config.json
sudo systemctl restart cognitum-agent

# ── Check current mesh security status ──
curl -sk http://169.254.42.1/api/v1/mesh/security | jq .
```

#### Recommended Security Configurations

| Deployment | Recommendation | Flags |
| --- | --- | --- |
| Air-gapped / classified | Disable all mesh | `--no-mesh` |
| Isolated network / lab | LAN-only mesh | `--mesh-local-only` |
| Home / office | Full mesh, no remote shell | `--no-remote` |
| Managed fleet | Full mesh + remote access | (default) |

## Getting Files Onto the Seed

The USB drive (`COGNITUM`) is **read-only**. Use these methods to transfer files:

### SCP (Secure Copy)

```bash
# Over USB
scp myfile.rvf genesis@169.254.42.1:~/

# Over WiFi
scp myfile.rvf genesis@cognitum.local:~/
```

### Typical Import Workflow

```bash
# 1. Copy .rvf file to the Seed
scp data.rvf genesis@169.254.42.1:~/

# 2. Import via API
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H "Content-Type: application/json" \
  -d '{"path": "/home/genesis/data.rvf"}'

# 3. Verify
curl -sk https://169.254.42.1:8443/api/v1/store/status
```

**Tip:** Write endpoints require a bearer token. Pair first to receive a token. For curl, add `-H 'Authorization: Bearer <token>'`.

## WiFi Setup

Configure WiFi to access the Seed wirelessly from any device on your network.

### Browser Setup (when connected via USB)

Scan for Networks

| Network | Signal | Security |  |
| --- | --- | --- | --- |

Connect

### SSH Setup (Advanced)

For advanced users who prefer the command line. Connect via USB first, then configure WiFi over SSH.

```bash
# 1. SSH into the Seed via USB
ssh genesis@169.254.42.1
# Default password: cognitum

# 2. Scan for available WiFi networks
sudo nmcli device wifi list

# 3. Connect to your home WiFi
sudo nmcli device wifi connect "YourNetwork" password "YourPassword"

# 4. Verify connection and note the WiFi IP
ip -4 addr show wlan0 | grep inet
# Example output: inet 192.168.1.62/24 ...

# 5. Test internet connectivity
curl -sk https://localhost:8443/api/v1/network/internet-check

# 6. (Optional) Add a second WiFi network
sudo nmcli device wifi connect "Office-WiFi" password "officepass"
# The Seed auto-connects to whichever network is available

# 7. Manage saved networks
nmcli connection show                                    # List all
sudo nmcli connection delete "Office-WiFi"              # Remove one

# 8. Enable the Setup WiFi AP (for wireless-only access)
curl -sk -X POST https://localhost:8443/api/v1/network/setup-wifi/enable
# Other devices can now connect to Cognitum-Setup-XXXX
```

### Manage Saved Networks

Refresh Status

WiFi credentials persist across firmware updates (stored on the data partition). The Seed does not bridge USB and WiFi traffic (network isolation).

## Network Overview

Refresh Status

**Setup WiFi**
Inactive

Not running

Enable
Disable
Show Password

--

--

Open http://192.168.4.1/guide

**Home WiFi**
Disconnected

Not connected

**USB**
Disconnected

Cable not detected

**Internet**
Offline

No internet access

**Nearby Seeds**
0 seeds

Scanning for Cognitum seeds nearby...

Seeds with Setup WiFi active appear here. Join them to form a **mesh swarm** — connected seeds share vectors and witness chains via delta sync. Set a fleet password so seeds auto-join each other.

| Seed | Signal |  |
| --- | --- | --- |

Not in a mesh

Scan for Seeds
Disable Auto-Mesh
Set Mesh Password

Save

## Firmware Updates

The Seed uses A/B slot partitioning. Updates write to the inactive slot. If the API doesn't respond within 30 seconds after reboot, the boot guard rolls back automatically after 3 failed attempts.

### Quick Deploy (binary only)

```bash
# Stop, copy, restart
ssh genesis@cognitum.local "sudo systemctl stop cognitum-agent"
scp cognitum-agent genesis@cognitum.local:~/
ssh genesis@cognitum.local \
  "sudo cp ~/cognitum-agent /opt/cognitum/cognitum-agent && \
   sudo chmod 755 /opt/cognitum/cognitum-agent && \
   sudo systemctl start cognitum-agent"
```

### Partition Layout

| Partition | Type | Size | Purpose |
| --- | --- | --- | --- |
| p1 (boot) | FAT32 | 128 MB | Kernel, DTB, boot config |
| p2 (slot-a) | squashfs | 300 MB | Root filesystem |
| p3 (slot-b) | squashfs | 300 MB | OTA alternate root |
| p4 (data) | ext4 | Remaining | Vectors, keys, configs, logs |

## Troubleshooting

### `{"error":"Bearer token required for WiFi access. Pair via USB first."}`

You hit a write or auth-required endpoint from a WiFi origin (not USB) without a valid bearer token in `localStorage`. Three ways to fix, easiest first:

1. **Use USB instead.** Load the guide at `http://169.254.42.1/guide`. USB (169.254.x.x), localhost (127.x.x.x), IPv6 link-local (fe80::), and Setup WiFi AP (192.168.4.x) are trust-bypassed — no token required.
2. **Paste an existing token into this origin's localStorage.** Open DevTools → Console and run:

   ```bash
   localStorage.setItem('cognitum_token','<your-token>'); location.reload();
   ```

   Important: `localStorage` is partitioned by browser origin (scheme+host+port). A token pasted on `https://cognitum.local:8443` is *invisible* from a `http://192.168.1.106` tab — you'll need to paste once per origin you use, even if they all point to the same seed. This is a browser security rule, not a seed policy.
3. **Pair this origin fresh.** Scroll to the Pairing section and click Pair. On v0.10.16+ a valid existing token (on any trusted path) authorizes opening a new pair window from WiFi, so one click handles both steps.

### `{"error":"pairing window can only be opened from localhost, USB, or Setup WiFi AP"}`

Returned by `POST /api/v1/pair/window` when the device is already paired and the request comes from a plain LAN IP without a token. Fix:

- **v0.10.16+:** attach your existing Bearer token to the request. A paired client is allowed to open a window to pair additional clients.
- **Pre-v0.10.16 or no token:** SSH in and open the window from localhost:

  ```bash
  ssh genesis@<seed> 'curl -s -X POST http://127.0.0.1/api/v1/pair/window'
  # then click Pair in the guide within 30s
  ```
- **First-boot only:** while the device is still unpaired, any LAN client can open the window (ADR-086). Once paired, that relaxation is revoked.

### `{"error":"pairing window closed — open with POST /pair/window from USB first"}`

You called `POST /api/v1/pair` outside the 30-second window. The window must be opened first (see the error above). After it's open, call `/pair` within 30s. The guide's Pair button chains both calls automatically.

### Different seeds = different tokens (not interchangeable)

Each seed keeps its own `clients.json`. A token minted on seed A *will not authenticate* requests to seed B — you'll get a `401` even with the token attached. If you manage multiple seeds, expect to pair once per seed and keep their tokens separate. The seed's device\_id is visible on `GET /api/v1/identity` — use it to tell them apart.

### Browser shows "Not Secure" on `https://cognitum.local:8443`

The device TLS cert is signed by a self-signed **Cognitum Device CA**. Windows/macOS don't trust that CA by default, so browsers block the page. One-time install:

- **Windows (admin):**

  ```bash
  Import-Certificate -FilePath 'cognitum-local-ca.crt' `
    -CertStoreLocation 'Cert:\LocalMachine\Root'
  ```

  or: double-click the `.crt` → Install Certificate → Local Machine → Trusted Root Certification Authorities.
- **macOS:** double-click → Keychain Access → System → set "Always Trust".
- **Source:** the CA cert lives on the seed at `/var/lib/cognitum/tls/ca.pem` — you can fetch it via `ssh genesis@<seed> 'cat /var/lib/cognitum/tls/ca.pem' > cognitum-local-ca.crt`.
- **curl:** `-k` / `--insecure` skips the check entirely (safe on your own LAN, not recommended in scripts).

### `cognitum.local` resolves to the wrong seed

mDNS is a broadcast protocol — if multiple seeds on the same LAN advertise `cognitum.local`, the first to answer wins. To pin a specific seed, add to your OS hosts file:

```bash
# Windows: C:\Windows\System32\drivers\etc\hosts
# macOS/Linux: /etc/hosts
192.168.1.106   cognitum.local
```

Or use the per-device hostname from the cert SAN: `https://<device-id-short>.device.cognitum.one:8443` (visible in `GET /api/v1/identity`).

### Guide's "Run" button hits a different URL than the curl example

The Run button calls `fetch(BASE + path)` where `BASE` is the origin the guide was loaded from (dynamically chosen when you Connect). The curl snippet shown in the `<pre>` block is just a copy-paste reference — it's often hard-coded to `169.254.42.1:8443` even when the Run button is firing against a different origin. If Run fails with 401 but your curl works, check the top-bar URL bar and make sure the guide is connected to the origin you expect.

### Device not detected via USB

Use the **USB data port** (not power-only). Check for the `COGNITUM` drive. If USB Ethernet doesn't appear, SSH via WiFi and check: `cat /sys/kernel/config/usb_gadget/cognitum/UDC` (should show `3f980000.usb`).

### OTA via `/api/v1/upgrade/apply` returns `failed to write binary: Read-only file system`

**Fixed in v0.21.1** (issue #102). On v0.21.1 and later, the handler stages the binary at `/var/lib/cognitum/staging/cognitum-agent.new` (which is in `ReadWritePaths`) and triggers a transient root unit (`cognitum-agent-swap-transient.service`) via `systemd-run` to perform the atomic swap into `/opt/cognitum/` outside the agent's `ProtectSystem=strict` sandbox. No workaround needed.

If you see this error, the seed is on v0.21.0 or earlier. Either upgrade to v0.21.1+ (the OTA timer at `/api/v1/ota/check-now` still works on the older firmware because it runs as root outside the sandbox), or use the SCP+sudo workaround:

```bash
scp cognitum-agent-vX.Y.Z-arm genesis@<seed>:/tmp/
ssh genesis@<seed> '
  sudo systemctl stop cognitum-agent
  sudo cp /opt/cognitum/cognitum-agent /opt/cognitum/cognitum-agent.prev.bak
  sudo cp /tmp/cognitum-agent-vX.Y.Z-arm /opt/cognitum/cognitum-agent
  sudo chmod 755 /opt/cognitum/cognitum-agent
  sudo systemctl start cognitum-agent
'
```

### 401 Unauthorized / 403 Forbidden on write endpoints

**401**: Missing or invalid bearer token. Go to Pairing and pair your client, or paste an existing token into `localStorage` (see top of this section). For CLI, include `-H 'Authorization: Bearer <token>'`.

**403**: The pairing window is not open, or the request was rejected by a per-endpoint security rule (e.g. `/pair/window` on a paired device without a token). Check the error body for specifics.

### TLS certificate warning (short version)

Install the Cognitum CA certificate (see dedicated section above). After installing, all Cognitum devices are trusted automatically with no browser warnings. For curl on Windows, add `--ssl-no-revoke` if needed.

### 409 on import

The `.rvf` file has a different vector dimension than the store. Check with `GET /api/v1/store/import/formats`. To change dimension, see How-To: Change Dimension.

### Sensor endpoints return 404

Sensor endpoints require the optimizer loop to be running. In `--virtual` mode (localhost dev), only core + thermal endpoints are available. Deploy to Pi or run without `--virtual`.

### Device goes to sleep

Check that `g_ether` is not loaded: `lsmod | grep g_ether`. If loaded, blacklist it and reboot.

### Recovery

Hold the factory reset button (GPIO 27) for 10+ seconds to wipe data and regenerate identity. Or use the Cognitum mesh overlay for remote access.


---

# Part 2. Framework page (served at /framework)

Values shown as `…` are filled in by the page's script at load time from `/api/v1/identity`, `/api/v1/firmware/status`, `/api/v1/network/mesh/status` and `/api/v1/framework/settings`.

## Framework

Configuration surface for this seed. The seed exposes capabilities through MCP and the Cog Store; build your own applications against them with Claude or Claude Code.

Identity

### This seed

Stable identity. Apps you build should partition client-side state by `device_id`.

device\_id

…

firmware

…

paired

…

public\_key

`…`

MCP connection

### Browser-addressable endpoint

Paste this URL into your Claude / Claude Code session via `claude mcp add` — every cog management, sensor, and registry operation is exposed as an MCP tool here.

`…`
Copy

Test connection
not tested

Workflow tooling

### Claude Code plugin

Slash commands, skills, and subagents for the cog dev/test/deploy/ops loop. Wires this seed's MCP into your Claude / Claude Code session.

`claude mcp add cognitum-seed --transport http --header "Authorization: Bearer <token>" http://169.254.42.1/mcp`
Copy

Pair the seed first to mint a bearer token. Source for the bundled plugin lives at `tools/cog-dev-plugin/` in the seed repo; the `npx` wrapper is in development and not yet published — use the manual `claude mcp add` recipe above until then.

### ESP32 firmware

Cognitum-pinned distribution. Flash via the Cog Store wizard or direct download.

version

…

download

…

Status

### Mesh overlay

Cross-seed peer connectivity.

auto\_mesh

…

peers

…

password set

…

### Firmware OTA

Slot, version, boot count.

version

…

active slot

…

boot count

…

Persistence

### Embedded WASM (rvlite + rulake)

**rvlite**: SQL/SPARQL/Cypher vector DB with IndexedDB persistence. **rulake**: exact brute-force kNN + SHAKE-256 bundle witnesses. Both served from `/static/wasm/` on this seed — no CDN, no external deps.

rvlite demo
not loaded
rulake demo
not loaded

User-built UIs `import { RvLite } from '/static/wasm/rvlite.js'` + `import init, { searchBruteForceL2, computeWitness } from '/static/wasm/rulake_wasm.js'` for persistence + provable bundles.

Settings

### Framework defaults

Applied to user-built apps. Persisted on save.

Default sensor source

auto (probe UDP, fall back to seed-stream)
seed-stream (always loopback)
esp32-udp (port 5006)

Pairing window

Auto-update

enabled
disabled

Save

Cognitum Seed · … · API · Guide · Cog Store


---

# Part 3. Files on the COGNITUM USB drive

The drive is a read-only 16 MB FAT32 volume (the device reports the backing image as `/opt/cognitum/gadget.img`, 33,554,432 bytes, label `COGNITUM`).

| File | Size | Purpose |
|---|---|---|
| `README.txt` | 2851 | Overview and quick start |
| `STATUS.txt` | 1642 | Device identity and hardware details |
| `guide.html` | 170660 | Offline copy of the guide |
| `open.html` | 8634 | Quick launcher page |
| `launch.command / launch.sh / launch.bat` | 165 / 215 / 123 | Open guide.html on macOS / Linux / Windows |
| `autorun.inf` | 73 | Windows autorun entry pointing at launch.bat |
| `trust/cognitum-ca.crt, cognitum-ca.pem` | 1001 each | The device's local CA certificate |
| `trust/install-trust.command / .sh / .bat` | 185 / 2627 / 1103 | Install the CA into the OS trust store |

## README.txt

```text
Cognitum Seed
=============
A hardware root of trust for AI — identity, memory, and provenance
in a device that fits in your pocket.

Quick Start
-----------
  1. Plug the Cognitum Seed into your computer via USB-C
  2. Open the interactive guide:
       Windows:  Double-click launch.bat (or open guide.html)
       macOS:    Double-click launch.command
       Linux:    Run ./launch.sh
  3. Or go directly to: https://169.254.42.1:8443/guide

What Is This?
-------------
This USB drive is a read-only window into your Cognitum Seed device.
The Seed is the canonical source of truth — it holds your device
identity, witness chains, vector memory, and cryptographic keys.

Your computer connects to the Seed over USB Ethernet. The Seed
exposes a REST API and an MCP (Model Context Protocol) server that
AI tools like Claude can connect to directly.

Connecting AI Tools (MCP)
-------------------------
  Endpoint:   https://169.254.42.1:8443/mcp
  Protocol:   JSON-RPC 2.0 (MCP 2025-03-26)
  Tools:      114 tools across 21 groups
  Scopes:     minimal (18), default (24), full (114)

  See guide.html for Claude Desktop integration steps.

API Access
----------
  HTTPS:      https://169.254.42.1:8443/api/v1/status
  HTTP:       http://169.254.42.1/api/v1/status (USB only)
  SSH:        ssh genesis@169.254.42.1
  mDNS:       https://cognitum-cfe3.local:8443

  105+ REST endpoints covering identity, memory, sensors,
  witness chains, custody, firmware, and more.

Device: 7935e77c-d7dc-4a68-8dad-60cc8eae4682
Hostname: cognitum-cfe3

WiFi Setup (Optional)
---------------------
Connect your Cognitum Seed to WiFi for automatic updates
and remote access from anywhere on your network.

  Open the interactive guide for WiFi setup:
    https://169.254.42.1:8443/guide

  Or from a terminal (advanced):
    ssh genesis@169.254.42.1
    sudo nmcli device wifi connect "YOUR_NETWORK" password "YOUR_PASSWORD"

  Once connected, the Seed checks for updates automatically.

Automatic Updates
-----------------
When connected to the internet, the Cognitum Seed receives
secure firmware updates automatically from the Cognitum cloud.

  - Updates are cryptographically signed and verified
  - Your identity, keys, and data are never modified
  - No action required — updates happen in the background

  More info: https://cognitum.one/docs/updates

Files on This Drive
-------------------
  guide.html       Interactive guide with live API testing
  open.html        Quick launcher page
  STATUS.txt       Device identity and hardware details
  launch.bat       Windows launcher
  launch.sh        Linux launcher
  launch.command   macOS launcher
  README.txt       This file

Learn More
----------
  Website:    https://cognitum.one
  Docs:       https://cognitum.one/docs
  Source:     https://github.com/ruvnet/optimizer

Powered by Cognitum One
```

## STATUS.txt

```text
Cognitum Seed — Ready
=====================

Identity
  Device ID:      7935e77c-d7dc-4a68-8dad-60cc8eae4682
  Hostname:       cognitum-cfe3.local
  CPU Serial:     000000000215cfe3
  Public Key:     -----BEGIN PUBLIC KEY-----
  TLS Fingerprint: E4:DD:E4:CC:2E:FA:65:DF:13:5A:BC:34:55:A5:91:AC:D7:AF:8A:23:7F:45:73:37:9F:00:7E:47:A9:3C:12:AA

Network
  USB Ethernet:   https://169.254.42.1:8443
  HTTP (USB):     http://169.254.42.1/guide
  WiFi IP:        none
  mDNS:           cognitum-cfe3.local

Hardware
  CPU:            ARMv7 Processor rev 4 (v7l)
  Architecture:   armv7l
  Memory:         474 MB
  Storage:        4.2G (32%) of 14G
  Kernel:         6.12.47+rpt-rpi-v7

Software
  Agent:          unknown
  MCP Tools:      114 (21 groups, 3 scopes)
  API Endpoints:  98+
  Provisioned:    2026-05-14 15:12:53 UTC

Quick Start
  1. Open guide:  http://169.254.42.1/guide
  2. API status:  curl -sk https://169.254.42.1:8443/api/v1/status
  3. SSH access:  ssh genesis@169.254.42.1
  4. MCP connect: See guide.html for Claude Desktop integration

MCP (Model Context Protocol)
  Endpoint:       https://169.254.42.1:8443/mcp
  Protocol:       JSON-RPC 2.0 (MCP 2025-03-26)
  Transport:      HTTP POST (batch JSON-RPC arrays)
  Scopes:         minimal (18), default (24), full (114 tools)
  Documentation:  https://cognitum.one/docs/mcp

Security
  - TLS enabled on port 8443 (self-signed, pin via fingerprint above)
  - HTTP on port 80 (USB interface only, no WiFi exposure)
  - Bearer token auth required over WiFi (ADR-048)
  - USB interface is implicitly trusted (ADR-057)

---
Cognitum Seed by rUv and Roger
https://cognitum.one
```

Notes on STATUS.txt for this unit: the architecture is reported as `armv7l` with a 32-bit kernel (`6.12.47+rpt-rpi-v7`), memory 474 MB, storage 14 GB with 4.2 GB used, and the agent version reads `unknown` (the API reports firmware 0.22.5). It states the MCP protocol version as 2025-03-26, while the device's `/mcp` endpoint reports 2025-11-25.

## trust/install-trust.sh

```bash
#!/bin/bash
# Cognitum Seed — Trust Certificate Installer (macOS / Linux)
#
# Installs the Cognitum CA certificate so browsers trust your
# Cognitum Seed device without security warnings.
#
# One-time setup. After installing, all Cognitum devices are trusted.

set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
CA_CERT="$DIR/cognitum-ca.pem"

echo ""
echo "  Cognitum Seed — Trust Certificate Installer"
echo "  ============================================"
echo ""
echo "  This installs the Cognitum CA certificate so your browser"
echo "  trusts your Cognitum Seed device without security warnings."
echo ""
echo "  The certificate is name-constrained and can ONLY sign"
echo "  certificates for Cognitum devices (169.254.x.x and .local)."
echo ""

if [[ ! -f "$CA_CERT" ]]; then
    echo "  ERROR: cognitum-ca.pem not found in $DIR"
    exit 1
fi

# Detect OS
if [[ "$(uname)" == "Darwin" ]]; then
    echo "  Detected: macOS"
    echo "  Installing to System Keychain (requires password)..."
    echo ""
    # Remove any existing Cognitum Device Local CA certs to prevent duplicates
    # macOS security tool fails to re-apply trust settings when multiple certs
    # with the same CN exist in the keychain.
    while sudo security find-certificate -Z -c "Cognitum Device Local CA" /Library/Keychains/System.keychain 2>/dev/null | grep -q "SHA-1 hash"; do
        OLD_SHA1=$(sudo security find-certificate -Z -c "Cognitum Device Local CA" /Library/Keychains/System.keychain 2>/dev/null | awk '/SHA-1 hash:/ {print $3; exit}')
        [ -z "$OLD_SHA1" ] && break
        sudo security delete-certificate -Z "$OLD_SHA1" /Library/Keychains/System.keychain 2>/dev/null || break
    done

    sudo security add-trusted-cert -d -r trustRoot -p ssl -p basic \
        -k /Library/Keychains/System.keychain "$CA_CERT"
    echo ""
    echo "  [OK] Cognitum CA installed to macOS System Keychain."
    echo ""
    echo "  NOTE: If you use Firefox, also import in:"
    echo "    Firefox → Settings → Privacy & Security → Certificates → View → Import"
    echo "    Or set security.enterprise_roots.enabled = true in about:config"
else
    echo "  Detected: Linux"
    echo "  Installing to system CA store (requires sudo)..."
    echo ""
    sudo cp "$CA_CERT" /usr/local/share/ca-certificates/cognitum-ca.crt
    sudo update-ca-certificates
    echo ""
    echo "  [OK] Cognitum CA installed to system certificate store."
fi

echo ""
echo "  You can now access your Cognitum Seed at:"
echo "    https://169.254.42.1:8443"
echo "    https://cognitum.local:8443"
echo ""
echo "  No more browser warnings!"
echo ""
```

## launch.sh

```bash
#!/bin/bash
# Cognitum Seed — Open guide
DIR="$(cd "$(dirname "$0")" && pwd)"
xdg-open "${DIR}/guide.html" 2>/dev/null || \
    open "${DIR}/guide.html" 2>/dev/null || \
    echo "Open guide.html in your browser"
```


---

# Part 4. How the USB-drive guide differs from the live guide

The copy on the USB drive is an older static build. Compared by section headings:

**Headings only in the live guide (22):**

- Framework
- Mesh Overlay Endpoints (7)
- Network Overview
- Quick Start
- Browser shows "Not Secure" on `https://cognitum.local:8443`
- Different seeds = different tokens (not interchangeable)
- Guide's "Run" button hits a different URL than the curl example
- MCP tool families on the seed
- Mesh Overlay Networking (ADR-084)
- OTA auto-update behavior
- OTA via `/api/v1/upgrade/apply` returns `failed to write binary: Read-only file system`
- Quick connect
- Resources (`cognitum://` URI scheme)
- SSH Setup (Advanced)
- TLS certificate warning (short version)
- What's there
- `cognitum.local` resolves to the wrong seed
- `{"error":"Bearer token required for WiFi access. Pair via USB first."}`
- `{"error":"pairing window can only be opened from localhost, USB, or Setup WiFi AP"}`
- `{"error":"pairing window closed — open with POST /pair/window from USB first"}`
- How to Disable Mesh Features
- Recommended Security Configurations

**Headings only in the USB-drive guide (3):**

- Quick Start (First 5 Minutes)
- SSH Setup
- TLS certificate warning
