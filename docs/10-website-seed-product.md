# Cognitum Seed — everything the Cognitum website publishes about the product

Retrieved 2026-10-06 from `cognitum.one`, `seed.cognitum.one`, `api.cognitum.one` and the Google Cloud Storage bucket those pages link to. Nothing here was read from a physical device.

**How to read this document**

- Sections 1–17 are a structured digest. Every statement is followed by the page it came from. Nothing was filled in from general knowledge; where the website is silent, the text says so.
- The Appendices at the end reproduce the source pages verbatim (page copy, the complete on-device User Guide, the Cog Store, the full cog registry, the cog demo dashboards). If the digest and an appendix ever disagree, the appendix is the source.
- Raw files are under `docs/raw/website/` (see section 17 for the map).

**How the content was obtained.** `www.cognitum.one` is a JavaScript single-page app: every route returns the same 27,815-byte HTML shell with no prerendered copy. Page text was therefore extracted from the route's lazily loaded JavaScript chunk (string literals and JSX text). Consequences: (a) text order follows the bundle (data arrays first, then rendered copy), not the visual layout; (b) numbers that the page injects from variables at render time are not in the strings — the pricing constants were resolved from the shared `pricing` module (Seed `257`, after-launch `399`, v0 Appliance `991`, v0 list `1091`). `seed.cognitum.one` by contrast serves real static HTML and was converted to text directly.

---

## 1. What the Seed is

Sources: https://cognitum.one/seed · https://cognitum.one/seed/deck · https://cognitum.one/.well-known/cognitum-manifest.json · https://seed.cognitum.one/guide · https://seed.cognitum.one/store

The website describes the same device in several different ways, depending on the page:

| Page | Description (verbatim) |
|---|---|
| `/seed` hero | "Your first self-learning sensor. Plug it in. It learns. No cloud account. No subscription." / "Credit-card-sized. Boots into your laptop over USB, joins your WiFi, and pairs with other Seeds in a mesh. Swap small signed apps (we call them cogs) in and out — fall detection, cold-chain watch, motor vibration, soil moisture — and it learns each one from your own data." |
| `/seed` JSON-LD | "Credit-card-sized self-learning smart sensor. Plug in USB, it starts learning. 100K+ on-device vector memories, runs offline, no cloud needed." Category "AI Sensor Hardware". |
| `/seed/deck` | "Self-Learning Smart Sensors — Real-time self-learning sensors powered by the Cognitum Agentic OS." "Not a Database — A Sensor That Thinks". |
| Site-wide JSON-LD in the HTML shell | "AI-powered hardware device with WASM runtime, Ed25519 cryptographic identity, OTA firmware updates, on-device vector store, and MCP protocol integration. Build with Rust, Node.js, and Python SDKs." Category "AI Agent Hardware". |
| Manifest | type `smart-sensor`: "Credit-card-sized self-learning smart sensor. USB plug-and-play, 100K+ vector memories, Ed25519 security." |
| On-device User Guide (mirror) | "Cognitum Seed is a portable edge intelligence appliance. It provides an on-device vector store in RVF binary format, real-time sensor processing with drift detection, thermal-aware DVFS management, cryptographic custody with Ed25519 signing, and a cognitive container for spectral graph analysis — all accessible through 90 HTTPS API endpoints with per-client bearer token authentication." |
| Cog Store demo modal (mirror) | "A Cognitum Seed is a small headless appliance (Pi Zero 2 W class) that runs the Cognitum agent, hosts cogs, and exposes them over a local HTTP API and WiFi mesh." |
| Cloud MCP server instructions (`api.cognitum.one/v1/mcp/sse`) | "Cognitum builds the Seed — a compact AI appliance that runs local inference, vector search, and federated learning on ARM hardware." |
| `/order` product card | "Credit-card-sized vector intelligence" — "Plug-and-play USB device · 100K+ vectors, <30ms search · Full Agentic OS built in · RuView Wi-Fi sensing + ESP32 fleet integration · Ed25519 tamper-proof security & signed OTA updates". |

The phrase "Raspberry Pi Zero 2 W" does not appear on the marketing pages. The hardware is identified only indirectly: "Pi Zero 2 W class" (store demo modal), `hardware_requirement: "pi-zero-2w"` on three registry cogs, and "Pi"/`raspi-config` in the User Guide.

The "four things, in a loop, on the device" (`/seed`): **Reads what's happening** → **Learns what's normal** → **Keeps an honest record** → **Flags what's off**. The deck expands this to six steps: Sense, Encode, Store, Detect, Adapt, Alert (Appendix B).

---

## 2. Price, availability, shipping, warranty

Sources: https://cognitum.one/seed · https://cognitum.one/order · https://cognitum.one/intro · https://cognitum.one/ruview · https://cognitum.one/thank-you/seed · https://api.cognitum.one/v1/catalog · https://cognitum.one/robots.txt · manifest · agent-guide · HTML shell JSON-LD

| Item | Value | Where |
|---|---|---|
| Current price | **$257** "Founding Member pricing", "limited time only" | `/seed`, `/order` (page title "Cognitum Seed — Order Now $257"), `/intro` ("Available Now — $257"), `/ruview` hardware tiers ("$257 · presale"), shared `pricing` module (`S=257`) |
| Price after launch | **$399** ("After launch the Seed returns to $399") | `/seed`, `/order`, `pricing` module (`a=399`) |
| Server-enforced price | `priceCents: 25700`, `currency: USD`, `available: true`, `maxQuantity: 10` | `GET https://api.cognitum.one/v1/catalog` (product id `seed-device`) |
| **Conflicting price** | **$131** | `robots.txt` ("$131, available now"), `cognitum-manifest.json` (`"price": "$131"`), `agent-guide.md` ("Available now — $131"), site-wide Product JSON-LD in the HTML shell (`"price": "131.00"`) |
| Availability wording | "available" / "Available now" (manifest, robots, `/intro`); `https://schema.org/PreOrder` (JSON-LD on `/seed` and in the shell); "presale" (`/ruview`); "Founding Member orders open" (`/order`) | as listed |
| Shipping | "Your Seed typically ships about 2 weeks from today" (`/thank-you/seed`); "Ships in launch order" (`/order`); v0 bundle: "a Cognitum Seed ships within 2 weeks" | as listed |
| Order tracking stages | Paid → Assembled → Shipped → Activated (`/thank-you/seed`); Confirmed → Manufacturing → Shipped → Delivered (`/order`) | as listed |
| Refund | "Fully refundable until shipping. Secured by Stripe." (`/order`); "30-day money-back guarantee" (`/seed/deck`) | as listed |
| Warranty | "Standard 1-year hardware warranty. For longer SLAs or fleet support, talk to us at support@cognitum.one." | `/seed` FAQ |
| Subscription | None: "No account, no telemetry, no monthly fees" (`/seed` FAQ); "no monthly fees, ever" (`/seed/deck`) | as listed |
| Updates | "Free OTA updates for life" / "Free signed OTA updates for life" | `/order`, `/intro` |
| Account | Checkout works as guest, but "A Google account is required later when you activate your Seed." | `/order` |
| API key | "Your API key is ready — We sent the full key in your confirmation email… Base URL: https://api.cognitum.one" (this is the *cloud* API key, prefix `cog_`) | `/thank-you/seed`, `/mcp` |
| Shipping countries offered in checkout | Canada, United States, United Kingdom, Australia, New Zealand, Germany, France, Netherlands, Belgium, Austria, Switzerland, Denmark, Sweden, Norway, Finland, Ireland, Portugal, Poland, Czech Republic, Hungary, Romania, Greece, Bulgaria, Slovakia, Croatia, Slovenia, Lithuania, Latvia, Estonia, Luxembourg, Cyprus, South Korea, Singapore, Hong Kong, Taiwan, Israel, Mexico | `/order` (Appendix D) |
| Founding Member perks | Priority access to v0 Appliance · Free OTA software updates for life · Founding Member status & badge · Private community & early beta programs · Hardware-backed security — no cloud required · Instant AI inference at the edge, sub-30ms | `/order` |

---

## 3. What's in the box

Three pages give three slightly different lists.

`/seed` — "What's in the box" (Source: https://cognitum.one/seed):

- Cognitum Seed hardware device
- Full Agentic OS pre-installed
- 100K+ vector storage capacity
- 63 REST endpoints + 12 MCP tools
- Browser dashboard built in
- Developer SDK & documentation
- Priority access to the v0 Appliance
- 1-year hardware warranty

`/seed/deck` (Source: https://cognitum.one/seed/deck): the same list except "63+ API endpoints & 12 MCP tools" and "30-day money-back guarantee" in place of the warranty line.

`/intro` — "What's Included" (Source: https://cognitum.one/intro):

- Cognitum Seed smart sensor
- USB-C power & data cable
- 100K+ vector memory on-device
- Self-learning firmware
- REST API access
- Quickstart guide

The website does **not** list an SD card, a case, any external sensor, or an ESP32 as included. (The User Guide's hardware table lists "microSD (16-32 GB recommended)" as storage and mentions a password "shown on the SD card label" for Hub variants, which implies a card is present, but no page states it as a box item.)

---

## 4. Hardware specifications

### 4.1 Marketing figures

Sources: https://cognitum.one/seed ("Specs at a glance") · https://cognitum.one/seed/deck ("Inside The Device")

| Spec | Value | Page |
|---|---|---|
| Processor | "4 Cores — Quad-core ARM running at 1 GHz — enough to search 100K vectors" | deck |
| Memory | 512 MB | deck |
| Power | "<1.5W — Runs from any USB port — no wall adapter, no battery needed"; `/intro`: "under 1.5W" | deck, intro |
| Size | 65×30 mm, "Smaller than a credit card" | deck |
| Weight | "10 grams — lighter than two coins" | deck |
| Temperature | "Runs cool at 44°C under full load" | deck |
| Storage | "16 GB storage, expandable via MicroSD" | deck |
| Radios | "Wi-Fi + Bluetooth built in" | deck |
| Software | "a single ultra-efficient program written in Rust… Boots in under 2 seconds"; "100% Rust — Single 3 MB binary. No Python, no Node.js, no Java." | deck |
| Vector memory | "100K+ embeddings on-device" | seed |
| Search | "<30 ms p95 nearest-neighbour" | seed |
| Batch add | "84ms — Import 100 new memories" | deck |
| Footprint | "8.9 MB — The entire engine fits in less memory than a photo" | deck |
| Cogs | "Swappable — small signed WASM apps"; "Each cog is a small, signed app (30 KB) that runs on-device. Swap them in and out without flashing firmware." | seed |
| Mesh | "WiFi — Seeds talk to Seeds, no hub" | seed |
| Updates | "Ed25519 OTA — signed, automatic" | seed |
| Connection | "USB or WiFi — boots on either" | seed |
| APIs | "63 REST + MCP — agent-ready out of the box" | seed |
| Security | "TLS 1.3 — every connection, every time" | seed |

### 4.2 Figures from the on-device User Guide

Source: https://seed.cognitum.one/guide#hardware (Appendix G)

| Component | Specification |
|---|---|
| SoC | Quad-core Cortex-A53 @ 1 GHz (overclockable to 1.3 GHz) |
| RAM | 512 MB LPDDR2 |
| WiFi | 2.4 GHz 802.11b/g/n |
| Bluetooth | BLE 4.2 |
| USB | 1x Micro-USB OTG (data), 1x Micro-USB (power only) |
| GPIO | 40-pin header (I2C, SPI, UART) |
| Storage | microSD (16-32 GB recommended) |

GPIO pin assignments:

| Pin | GPIO | Function |
|---|---|---|
| 3, 5 | 2, 3 | I2C SDA/SCL (sensor expansion) |
| 8, 10 | 14, 15 | UART TX/RX (serial console / coprocessor) |
| 11 | 17 | Status LED (heartbeat) |
| 13 | 27 | Factory reset button (hold 10s) |
| 19, 21, 23, 24 | 10, 9, 11, 8 | SPI (sensor expansion) |

Performance benchmarks (20k vectors, dim=8):

| Metric | Value |
|---|---|
| Binary size | 2.27 MB (stripped ARM ELF) |
| RSS memory | 7.5 MB (20k vectors + sensor + temporal) |
| API response (avg) | 54 ms (TLS) |
| k-NN query (k=10) | 85 ms |
| Ingest 100 vectors | 84 ms |
| kNN graph rebuild (20k, k=16) | 72 s (batched, API stays responsive) |
| Startup (20k replay) | < 1 s |

Storage budget (RVF store):

| Vectors | Dimension | File size | RSS memory |
|---|---|---|---|
| 1,000 | 8 | ~40 KB | ~3 MB |
| 20,000 | 8 | ~700 KB | ~7.5 MB |
| 100,000 | 8 | ~3.5 MB | ~35 MB |
| 20,000 | 128 | ~10 MB | ~50 MB |

"The Seed has 512 MB RAM. Keep total vectors * dimension * 4 bytes under ~100 MB to leave room for the sensor pipeline, kNN graph, and cognitive container."

Partition layout: p1 boot FAT32 128 MB (kernel, DTB, boot config) · p2 slot-a squashfs 300 MB (root filesystem) · p3 slot-b squashfs 300 MB (OTA alternate root) · p4 data ext4, remaining (vectors, keys, configs, logs).

Thermal governor frequency steps: 600 MHz (idle) · 1000 MHz (background) · 1200 MHz (boost) · 1300 MHz (TurboBurst). Thermal zones: Cool < 55 °C · Warm 55–70 °C · Hot 70–78 °C (capped at 1000 MHz) · Critical ≥ 78 °C (emergency drop to 600 MHz); 3 °C hysteresis.

---

## 5. Sensors: what is built in and what you attach

Sources: https://cognitum.one/seed · https://cognitum.one/seed/deck · manifest · https://seed.cognitum.one/guide#sensors and `#howto-sensors`

**What the marketing says.** "Wire any sensor — temperature, vibration, current, humidity, motion." FAQ: "What sensors can I attach? Anything that exposes data over a USB serial, I²C, SPI, or GPIO interface. The Seed is sensor-agnostic — it learns whatever signal you wire to it." The deck: "Seed works with the sensors you already have. No configuration, no training data, no cloud account. Connect a sensor and Seed figures out the rest." Manifest `sensor_compatibility`: Temperature, Vibration, Moisture, Air quality, Light and occupancy, Current and power, Custom analog/digital sensors.

**What the User Guide says.** No page states that the Seed ships with any physical sensor on board. The guide says: "The default configuration uses 6 synthetic (software) channels. To add real hardware sensors, wire them to the Seed's GPIO header and update the sensor configuration." The API Explorer labels the sensor section "Sensors (ADR-041) - 6-channel synthetic sensor pipeline".

Sensor pipeline (verbatim): "The sensor loop samples 6 channels at 10 Hz, producing 45-dimensional embeddings. The pipeline flows: raw samples → sliding window → feature extraction (5 stats per channel + pairwise cross-correlations) → HD gate (1024-bit hyperdimensional hash for anomaly screening) → drift detection (Page-Hinkley + ADWIN + Reservoir ESN) → reflex arc (sensor-to-actuator rules)."

Embedding size for C channels is 5C + C(C−1)/2 (mean, std dev, min, max, slope per channel, plus all pairwise cross-correlations): 45 for 6 channels, 81 for 9 channels.

Available drivers:

| Driver | Channels | Interface | Notes |
|---|---|---|---|
| `synthetic` | 6 virtual | Software | Default, always available, sine + noise |
| `bme280` | Temp, humidity, pressure | I2C (0x76/0x77) | Requires physical sensor on GPIO 2/3 |
| `i2c_adc` | 4 analog | I2C | ADS1115 or similar ADC |
| `spi_adc` | 8 analog | SPI | MCP3008 or similar |
| `gpio_digital` | N digital pins | GPIO | Reed switch, button, PIR |
| `uart_coprocessor` | Variable | UART | External MCU forwarding data |

Drift detectors (an alarm fires when any one triggers): Page-Hinkley (mean shift, slow/stable), ADWIN (distribution change, adaptive window), Reservoir ESN (nonlinear drift, 64 neurons, fast/sensitive).

Wiring examples in the guide: BME280 on I2C (VCC → 3.3V pin 1, GND → pin 6, SDA → GPIO 2 pin 3, SCL → GPIO 3 pin 5; enable I2C with `raspi-config`; verify with `i2cdetect -y 1`; then `PUT /api/v1/sensor/embedding/config` with `{"drivers":[{"type":"bme280","bus":1,"address":"0x76"}]}`), and a GPIO digital input such as a reed switch or PIR on GPIO 17. Reflex rules (`threshold`, `drift`, `fragility` triggers → `fire`/`release`/`pwm` actuator actions) are configured with `PUT /api/v1/sensor/reflex/rules`. Full text in Appendix G.

**WiFi sensing is a separate input path.** The Wi-Fi CSI (channel state information) used by the presence, occupancy, vitals and pose cogs does not come from the six-channel sensor loop above. It comes from one or more external **ESP32-S3** boards running Cognitum's CSI firmware. See section 10.

---

## 6. Setup and onboarding

### 6.1 Marketing version — "Three steps. Thirty seconds."

Source: https://cognitum.one/seed/deck

1. **Plug in USB** — "Connect the Seed to any USB port on your computer. It powers on automatically and starts booting." (No drivers needed on Windows 11, macOS 12+, or Linux.)
2. **Wait 30 seconds** — "The Seed boots, generates a unique cryptographic identity, and starts its API server. A flash drive called COGNITUM appears with a guide." (Your device identity is created once and never changes.)
3. **Start building** — "Open your browser to the built-in dashboard, connect your AI agents via MCP, or start making API calls."

"Works with": Windows 11, macOS 12+, Ubuntu / Debian, Chrome, Firefox, Safari, Claude Desktop, Any MCP agent. `/seed`: "Up and learning in under 5 minutes".

### 6.2 User Guide version — Quick Start

Source: https://seed.cognitum.one/guide#quickstart

1. Plug in via the **USB data port (not the power port)**. Three interfaces appear: a `COGNITUM` USB drive, a USB Ethernet adapter, and mDNS at `cognitum.local`.
2. Open the guide at `http://169.254.42.1/guide` (HTTP — works immediately on first boot).
3. Pair your client to unlock write endpoints (Pairing section → "Pair"). This issues a bearer token and saves it to the browser.
4. Connect WiFi — enter SSID and password in the WiFi Setup section. "Once connected, the seed automatically provisions a CA-signed TLS certificate (~2 minutes)."
5. Install the trust certificate (one-time per computer): open the `COGNITUM` USB drive → `trust/` folder → run `install-trust.bat` (Windows), `install-trust.command` (macOS) or `bash install-trust.sh` (Linux).
6. Reboot the seed (unplug/replug USB). HTTPS is now active — open `https://169.254.42.1:8443/guide` with no browser warnings.
7. Ingest sample data: `POST /api/v1/demo/ingest-sample` adds 100 random 8-dim vectors; then try `POST /api/v1/store/query`.
8. Explore endpoints — "100+ endpoints… Read endpoints work without authentication; write endpoints require a bearer token."

### 6.3 Pairing

Source: https://seed.cognitum.one/guide#pairing (verbatim in Appendix G; API detail in doc 11)

- `POST /api/v1/pair/window` opens a **30-second** window. Accepted from USB (169.254.x.x), the Setup WiFi AP (192.168.4.x), localhost, or any LAN client while the device is still unpaired.
- `POST /api/v1/pair` with `{"client_name":"my-laptop"}` returns a 256-bit random token; the device stores only its SHA-256 hash (`/var/lib/cognitum/clients.json`).
- The token is shown **once**. Send it as `Authorization: Bearer <token>` on every write request. Each client has its own token; tokens from one Seed do not work on another.
- USB (169.254.x.x), localhost, IPv6 link-local and the Setup WiFi AP are "trust-bypassed — no token required".
- The API Explorer also mentions "or press the physical button" as a way to open a pairing window; the guide documents only one button (GPIO 27, factory reset, hold 10 s).

---

## 7. Connection methods

Sources: https://cognitum.one/seed ("Three ways to connect") · https://seed.cognitum.one/guide#connect, `#wifi-setup`, `#network-overview`

Marketing (`/seed`):

- **USB** — "Plug in. It powers on, boots in 30 seconds, and appears at cognitum.local in your browser. No drivers needed on Windows 11, macOS 12+, or Linux."
- **Wi-Fi** — "Once joined to your network, the Seed is discoverable on the LAN over mDNS — no port-forwarding, no cloud relay, no account."
- **Headless** — "Drop into a sensor mount, power from any USB port. Manage from another machine on the network, or pair it to a v0 Appliance for fleet rollouts."

User Guide:

| Interface | What you see | Use |
|---|---|---|
| USB Drive | `COGNITUM` FAT32 drive (read-only) | The guide + launchers + `trust/` installers |
| USB Ethernet | Network adapter (RNDIS on Windows 10/11, CDC-ECM on macOS/Linux) | API, SSH, SFTP at `169.254.42.1` |
| mDNS | `cognitum.local` (Bonjour / avahi-daemon / built in on Windows) | Friendly hostname for SSH and API |

Addresses and ports that appear on the site:

| Address | Meaning |
|---|---|
| `http://169.254.42.1/` (port 80) | API Explorer over USB; `/guide`, `/store`, `/framework`, `/mcp`, `/api/v1/…` |
| `https://169.254.42.1:8443/` | Same, over TLS (after the trust cert is installed) |
| `https://cognitum.local:8443/` | mDNS name used by the SDK examples |
| `http://192.168.4.1/guide` | Guide via the Seed's own Setup WiFi AP (`Cognitum-Setup-XXXX`) |
| `192.168.1.x:8443` | Placeholder in the guide's "Connect" box for the WiFi address |
| `https://<device-id-short>.device.cognitum.one:8443` | Per-device hostname from the certificate SAN, shown in `GET /api/v1/identity` |
| `http://localhost:8444/mcp` | MCP via SSH tunnel (`ssh -L 8444:127.0.0.1:8444 genesis@cognitum.local`) |
| UDP `5006` | ESP32 CSI packets (`esp32-udp (port 5006)` in Framework settings; the `presence-field` cog "Owns UDP 5006") |

SSH: `ssh genesis@169.254.42.1` / `genesis@cognitum.local` / `genesis@192.168.1.x`. The WiFi section's SSH walkthrough carries the comment "Default password: cognitum".

WiFi setup: from the browser (scan, pick network, password) or over SSH with `nmcli`. "WiFi credentials persist across firmware updates (stored on the data partition). The Seed does not bridge USB and WiFi traffic (network isolation)." Multiple networks can be saved. A Setup WiFi AP can be enabled with `POST /api/v1/network/setup-wifi/enable`. If several Seeds share a LAN, `cognitum.local` resolves to whichever answers first; pin one in the hosts file or use the per-device hostname.

---

## 8. On-device software features

Source: https://seed.cognitum.one/guide (Appendix G); API detail in doc 11.

- **Vector store (RVF).** Append-only binary log; content-addressed u64 IDs (SHA-256 truncation); k-NN with `cosine` (default), `l2` or `dot`; soft delete with tombstones and compaction; pre-computed L2 norms. The store dimension is set by the first ingested vector (default examples use 8) and cannot change without wiping the store. HTTP body limit 64 KB — larger datasets go by SCP + `POST /api/v1/store/import`.
- **kNN graph and boundary analysis.** k=16 graph rebuilt every 10 s when changes are detected; Stoer-Wagner min-cut yields a fragility score 0.0 (solid) – 1.0 (fragile).
- **Witness chain.** Every ingest/delete/compact (and manual witness) appends `SHA-256(prev_hash || entry_data)`; `POST /api/v1/witness/verify` checks the whole chain.
- **Custody.** Per-device Ed25519 keypair; sign, verify, and signed boot attestation.
- **Sensor subsystem.** Section 5.
- **Thermal governor.** 1 Hz DVFS, four frequency steps, silicon characterization.
- **Temporal coherence.** Time slices every 10 s; score 1.0 = perfectly stable, < 0.50 = major regime change.
- **Cognitive container.** Spectral graph analysis every 30 s (Spectral Coherence Score), second witness chain (SipHash-2-4), 512 KB slab, up to 1000 receipts.
- **MCP proxy.** JSON-RPC 2.0 over Streamable HTTP at `/mcp` (doc 11).
- **Cogs.** Installable apps; "Max 3 concurrent cogs enforced" (API Explorer). Section 9.
- **Mesh / swarm.** Delta sync between Seeds; optional internet mesh overlay over QUIC with mTLS, STUN hole-punching, GCP relay fallback and a GCP control plane; six documented ways to disable it (`--no-mesh`, `--no-remote`, `--mesh-local-only`, config file, runtime API, removing the config).
- **OTA.** A/B slots; "Every 6 hours by default, the agent fetches `https://storage.googleapis.com/cognitum-apps/firmware/latest.json`… Default: enabled." Disable with `POST /api/v1/ota/config {"enabled":false}` or `--no-auto-update`. Boot guard rolls back after 3 failed attempts.
- **Framework page.** Identity card, MCP connection helper, ESP32 firmware link, mesh + OTA status, embedded WASM persistence (`rvlite`, `rulake`) for user-built browser UIs (Appendix I).

Security table (guide): TLS 1.2+ with CA-signed ECDSA P-256 certificate; pairing token + GCRA rate limiter; Ed25519 device key; SHA-256 witness chain; Ed25519-verified OTA; squashfs root; systemd hardening + seccomp-BPF; path canonicalization; "5-layer USB keep-alive"; HD Gate + drift detection; epoch-based delta sync. Recovery: "Hold the factory reset button (GPIO 27) for 10+ seconds to wipe data and regenerate identity."

Marketing security copy (`/seed`): "Encrypted everything" (TLS 1.3), "Tamper-proof history", "Pair-to-trust" ("Only devices you've personally approved can talk to your Seed. Like Bluetooth pairing — but with Ed25519 identity, not a 4-digit PIN."). The deck lists "Six layers of protection" (Appendix B).

---

## 9. Cogs and the Cog Store

Sources: https://cognitum.one/seed · https://seed.cognitum.one/store · https://storage.googleapis.com/cognitum-apps/app-registry.json · https://cognitum.one/marketplace

- Marketing: "Cogs — small apps that ship with it. Each cog is a small, signed app (30 KB) that runs on-device. Swap them in and out without flashing firmware." Six examples on `/seed`: Fall detection, Sleep apnea screen, Cold-chain watch, Queue length, Vibration health, Soil moisture.
- The store on the device is at `/store`. Categories in the store UI: Health & Medical, Security & Safety, Smart Building, Retail & Hospitality, Industrial, Research & Exotic, Signal Intelligence, AI & Learning, Developer Tools, Swarm, Networking (and `presence` in the registry).
- The live registry (version 2.3.2, updated 2026-07-31) lists **107 cogs**: health 14, security 14, building 11, retail 7, industrial 7, research 12, signal 6, ai 16, developer 7, swarm 11, network 1, presence 1. Every cog, with its full config schema, is tabulated in Appendix K.
- Cog binaries are downloaded from `https://storage.googleapis.com/cognitum-apps/cogs/arm`; registry entries carry `sha256` and `binary_size` (388,016–471,156 bytes for all but three: `cloud-inference` is 3,653,472 bytes; `cognitive-pipeline` and `tailscale` carry no `binary_size`). The separate `size_kb` field ranges from 3 to 3548 and does not match `binary_size` for most cogs (e.g. `hvac-presence`: `size_kb` 3, `binary_size` 396,368).
- Installing needs internet: "Check WiFi before attempting install — cogs download from cloud"; the store shows "WiFi required to install cogs. Connect to WiFi first". Installing, starting, stopping, configuring and uninstalling need pairing. Config changes "apply on next start of this cog".
- Installed cogs live in `/var/lib/cognitum/apps/{id}/`.
- Featured cogs in the store: RuView WiFi DensePose, Neural Trader, Health Monitor.
- Each cog also has a demo dashboard at `/cogs/ui/{id}`; 79 of the 107 exist on the mirror (Appendix M).
- How a cog runs, per https://cognitum.one/sdks/claude-code: the Seed agent "Downloads cog-fall-detect-arm from gs://cognitum-apps/cogs/arm/", "Spawns the binary with config-derived argv"; the cog process "Reads ESP32 sensor stream via cog-sensor-sources", "Runs detection state machine", "Writes JSON to output.log + ingests vector to RuVector store". "The cog itself runs natively as an armhf binary on the paired seed". Cogs have a `--once` mode that prints JSON output, and registry config keys map to CLI flags (for example `--thresh`, `--quorum`, `--interval`).
- The same page says a subset of cogs accept `--ruview-mode` (CSI features reinforce the detector) and some are "Required (refuses without CSI)".
- `/marketplace` states about the cog catalogue: "None currently passes both deployment gates: a verified signed release and an approved application blueprint. Deploy is unavailable; the live demos remain available." (doc 12, section 9).

---

## 10. Presence detection: what the website actually claims and requires

This is the section that matters for a presence-detection project. It pulls together statements from several pages; each is cited.

### 10.1 The sensing chain

1. **The radio front end is an ESP32-S3, not the Seed's own WiFi.** Cog Store → "ESP32 Hardware Setup" wizard (https://seed.cognitum.one/store): "You'll need an ESP32-S3 dev board with USB-C (the dev kit DevKitC-1 N8R8 or similar). Single chip — no breakouts required." "What this firmware does: the ESP32 runs in WiFi promiscuous mode and ships every CSI (channel state info) frame it sees over UART (115200 baud) to the host (this seed). The seed then forwards them as the sensor stream consumed by 88 DSP cogs." No page claims the Seed's built-in 2.4 GHz radio captures CSI.
2. **Tested boards:** "ESP32-S3-DevKitC-1, ESP32-S3-WROOM-1. Other S3 variants should work; non-S3 ESP32 boards do not — they lack the IRAM headroom needed by the v0.6.3 firmware." Troubleshooting: "Board boot-loops. Wrong chip — confirm ESP32-S3, not original ESP32 / S2 / C3. The v0.6.3 firmware is S3-only."
3. **Firmware:** `cognitum-esp32s3-v0.6.3.bin` (846 KB) at `https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin`; a 4 MB-flash build `cognitum-esp32s3-4mb-v0.6.3.bin`; "Source: ruvnet/RuView v0.6.3-esp32, mirrored under Cognitum branding". Release note: "SPI flash cache crash fixed… MGMT-only promiscuous filter, 50 Hz callback rate gate, and esptool v5 compatibility for `provision.py`. Validated as 3000 callbacks / 0 crashes during a 4-min soak." (The website bundle's version snapshot names a newer `esp32Addon: "v0.8.8-esp32"`; no download link for that version was found.)
4. **Flashing:** `esptool --chip esp32s3 --port <PORT> --baud 460800 write_flash 0x0 cognitum-esp32s3-v0.6.3.bin` (per-OS variants and a browser flasher are in Appendix H). Expected output: "`Hash of data verified.` followed by `Hard resetting via RTS pin...`".
5. **Connecting the ESP32 to the Seed:** "Connect it to a USB port on the seed (or pipe over the network with `esp32-uart-to-udp-bridge.py` for development)." Dev bridge from a laptop: `python scripts/esp32-uart-to-udp-bridge.py --port COM3 --seed 169.254.42.1`. Framework settings offer three sensor sources: "auto (probe UDP, fall back to seed-stream)", "seed-stream (always loopback)", "esp32-udp (port 5006)". The site does not say how the ESP32 physically attaches to a Seed whose only data port is the Micro-USB OTG port already used for the host computer.
6. **Verifying:** the wizard's "Check Connection" probes `GET /api/v1/csi/nodes` (registered ESP32s) and `GET /api/v1/sensor/stream`. "0 nodes detected. The ESP32 is not connected to the seed." "Frames detected, no cog data. Install a cog from the catalog (e.g. `presence`, `sleep-apnea`) and start it."
7. **Install and start a presence cog** from the store (needs WiFi/internet and pairing), or directly over REST. The website's only verbatim example uses `fall-detect` (https://cognitum.one/sdks/claude-code):

   ```bash
   curl -X POST http://169.254.42.1/api/v1/apps/install \
     -H 'Content-Type: application/json' \
     -d '{"id":"fall-detect"}'

   curl -X POST http://169.254.42.1/api/v1/apps/fall-detect/start

   curl http://169.254.42.1/api/v1/apps/fall-detect/logs?lines=10
   ```

   Substituting a presence cog id such as `presence-field` follows the same pattern but is not shown anywhere on the website.
8. **Read results.** Per the same page a cog "Writes JSON to output.log + ingests vector to RuVector store"; logs are read with `GET /api/v1/apps/{id}/logs` and config with `GET/PUT /api/v1/apps/{id}/config`. The JSON fields a presence cog emits are not documented.

### 10.2 Presence-related cogs in the registry

Source: https://storage.googleapis.com/cognitum-apps/app-registry.json (full entries in Appendix K)

| Cog id | Version | Category | Registry description | Config keys (default) |
|---|---|---|---|---|
| `presence-field` | 0.1.1 | presence | "Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Owns UDP 5006 and relays vitals/feature packets to a loopback port so vitals cogs coexist." `csi_packet_types: ["raw"]` | `thresh` (4.0, range 1–100), `quorum` (1, 1–8), `modes` (8, 1–32), `hold` (5 s, 1–120), `interval` (1 s, 1–60) |
| `hvac-presence` | 1.2.0 | building | "Turns heating and cooling on when you arrive" | `interval` (10 s) |
| `occupancy-zones` | 1.2.0 | building | "Counts people in each room through walls" | `interval` (5 s) |
| `meeting-room` | 1.2.0 | building | "Shows if a meeting room is free or occupied" | `interval` (10 s) |
| `lighting-zones` | 1.2.0 | building | "Turns lights on and off as people move between rooms" | `interval` |
| `elevator-count` | 1.2.0 | building | "Counts how many people are in an elevator" | `interval` (5 s) |
| `clean-room` | 1.2.0 | industrial | "Enforces max headcount in controlled environments" | `interval` (3 s), `max_occupancy` (4) |
| `intrusion` | 1.2.0 | security | "Alerts when an unauthorized person enters a room" | `interval` (3 s), `arm_after` (60 s baseline learning), `detection_threshold` (3.0 z-score), `trigger_count` (2) |
| `loitering`, `tailgating`, `perimeter-breach` | 1.2.0 | security | see Appendix K | see Appendix K |
| `person-matching` | 1.2.0 | signal | "Tells apart multiple people in the same room" | `interval` (10 s), `max_people` (5) |
| `parking-occupancy` | 1.0.0 | retail | "Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift… Requires ruview." | `interval`, `zones` (4), `threshold` (0.4) |
| `package-detect` | 1.0.0 | retail | "Sustained CSI-shift detector… Requires ESP32 CSI ruview input." | `interval`, `persistence`, `shift_z` |
| `ruview-densepose` | 1.2.2 | research | "Full body pose tracking from WiFi — no cameras needed" `csi_packet_types: ["feature"]` | `interval` (1 s) |
| `health-monitor` | 1.2.4 | health | "Contactless heart rate, breathing, sleep, and fall alerts" `csi_packet_types: ["vitals"]` | `interval` |

`presence-field` parameter descriptions (verbatim):

- `thresh` — "Residual energy multiple over the empty-room floor required to declare a person present. On-seed testing read lower than the 4.0 default, so this is tunable per site."
- `quorum` — "Number of nodes whose residual must exceed the threshold to declare presence (multi-node fusion). 1 = any node; 2+ = robust medical-grade N-of-M gate that rejects a single through-wall node."
- `modes` — "Number of top environmental eigenmodes projected out of the signal, per node."
- `hold` — "Seconds to keep presence latched true after the last detection."
- `interval` — "Seconds between presence evaluations."

`presence-field` has no demo UI page on the mirror and no marketing copy anywhere on `cognitum.one`; the registry entry is the only documentation the website offers for it. Its event names, output format, calibration procedure and how long the empty-room baseline takes are not published.

The store's embedded cog list (79 distinct ids; it does not include `presence-field` or 27 other registry cogs) gives more detail for the older cogs, for example `hvac-presence`: "Integrates with HVAC systems to optimize heating/cooling based on presence detection with arrival and departure prediction."; events `presence_changed`, `arrival_predicted`, `departure_predicted`, `hvac_signal`; hardware "ESP32-S3"; input "CSI presence". `occupancy-zones` appears **twice** in that list with different data: once as "Occupancy Zones" v2.1.0 (events `zone_occupancy`, `total_count`, `utilization_pct`; input "CSI presence") and once as "Occupancy" v1.8.0 (events `occupancy_count`, `room_state`, `confidence`; input "CSI presence, motion"); its demo UI documents the second set (`occupancy_count` integer per zone, `room_state` enum empty | occupied | active | crowded, `confidence` float 0.0–1.0, "Publish threshold: 0.60"). See Appendices L and M.

The `hvac-presence` demo dashboard (https://seed.cognitum.one/cogs/ui/hvac-presence) exposes these detection settings: CSI sample rate 100 Hz, 52 active subcarriers, sensitivity 6 ("Lower = fewer false positives"), smoothing window 3 s, idle timeout 120 s ("Time to confirm vacancy"), minimum confidence 78 %, `presence_changed` "Emit on any belief change > 20%", "Publish events to RVF". The registry schema for the same cog exposes only `interval`. Whether the dashboard settings exist on a real device is not established by the website.

### 10.3 Marketing claims about presence (RuView)

Source: https://cognitum.one/ruview (verbatim in doc 12, Appendix 2)

- "RuView turns ordinary WiFi into a real-time sensing fabric — pose, breathing, heart rate, and room occupancy from radio signals alone."
- Hardware tiers: **ESP32-S3 Node, $9 per sensor** ("Single-node presence detection · Contactless breathing + heart rate · Basic pose on the node closest to the person · Simulation mode for development — no hardware needed", status "available"); **Cognitum Seed, $257 presale** ("Stores learned room fingerprints locally (HNSW-indexed) · Signs RVF models with Ed25519 hardware keys · Bridges RuView into the Cognitum MCP fabric · OTA firmware updates via the existing Cognitum pipeline"); **v0 Appliance, $991** ("Dedicated RuView hub for 3–6 ESP32-S3 nodes…").
- "A single sensor tells you a room is occupied. A RuView mesh tells you where each person is standing…" "3-6 nodes cooperate to triangulate through walls."
- "Sensor nodes sample Channel State Information at 20 Hz across 56-192 subcarriers per link."
- "SONA + micro-LoRA adapts to a new space continuously… Move furniture, open a wall, and the model recovers in under half a minute." Stat: "Room Adaptation <30 seconds".
- Performance tiles: Pipeline Throughput 54,000 frames/sec · Vital Signs Processing 11,665 frames/sec · **Presence Latency 0.012 ms** · Rust vs Python v1 810× faster · Edge Model Size 55 KB.
- "RuView detects survivors through 30 cm of concrete and maintains presence accuracy behind furniture and drywall." "3-5+ people per access point."
- Stated caveats: "Benchmarks cite upstream reference hardware (ESP32-S3 mesh, MediaPipe ground truth). Field accuracy varies with RF environment". "Numbers from upstream RuView benchmarks (1,463 passing Rust tests, zero mocks)." "What RuView is not for: Identity / face recognition · High-speed motion capture (> 10 m/s) · Outdoor open-field tracking with no reflectors · Evidence-grade forensic video." Health modules are "developer-preview".
- MCP tool advertised on `/ruview`: `ruview.presence (room: string) → { occupied: bool, count: int }` — "Is anyone in the room? How many?" (also `ruview.vitals`, `ruview.pose`, `ruview.event.subscribe`), exposed through "Cognitum Brain MCP (ADR-035)… Available on Seed and v0 Appliance." These tool names do not appear in the device guide's MCP tool list.
- RuView stand-alone (Docker `ruvnet/wifi-densepose:latest`): `GET /api/v1/sensing/latest`, `/api/v1/vital-signs`, `/api/v1/pose/current`, `/api/v1/info`, WebSocket `ws://localhost:3001/ws/sensing` with `{ pose, vitals, presence }`. This is the RuView container's API on port 3000, not the Seed's API.

Other pages: `/order` — "New: RuView Wi-Fi sensing (camera-free presence & pose) and ESP32 fleet pairing — your Seed coordinates a swarm of low-cost edge devices out of the box." `/seed` use case "Front-door & access" — "A Seed at the entry learns the rhythm of when people come and go… without a camera or facial recognition." `/seed` cog example "Queue length — Counts people in front of a Seed over time, surfaces dwell."

**No presence-detection accuracy figure is published anywhere on the site** (no true/false-positive rate, range in metres, or number of rooms per node). The only accuracy number is the pose figure "92.9% PCK@20" (camera-supervised training, MediaPipe ground truth), repeated on `/ruview`, `/intro` and the `/learn` articles.

---

## 11. Use cases named for the Seed

Source: https://cognitum.one/seed ("Where it fits") and https://cognitum.one/seed/deck

- Cold-chain & HVAC — temperature swing in a fridge truck, cold room or server rack.
- Motor & pump watch — vibration signature; bearing wear or imbalance "weeks before failure".
- Greenhouse & soil — soil moisture, leaf wetness, air temperature; Seeds mesh over WiFi.
- Front-door & access — rhythm of comings and goings, no camera.
- Deck sensor table: Temperature (HVAC, cold chain, server rooms), Vibration (motors, bearings, pumps), Moisture (basements, greenhouses, warehouses), Air Quality (offices, factories, clean rooms), Light & Occupancy (retail, offices, parking), Current & Power (machines, panels, appliances).
- Deck "What people use it for" (vector memory): remember AI conversations, find documents by meaning, personal knowledge base, long-term agent memory, search notes/code/research, keep embeddings off the cloud.
- The site's embedded "Seed RAG demo" corpus lists further use-case blurbs (warehouse presence sensing, retail foot-traffic analytics, factory vibration anomaly detection, smart-home gesture recognition, …) — Appendix F.

---

## 12. Limits stated on the website

- 512 MB RAM; keep vectors × dimension × 4 bytes under ~100 MB (guide).
- Store dimension fixed by the first vector; changing it means deleting the store file (guide). If the store dimension does not match the sensor embedding dimension, "sensor embeddings won't be stored".
- 64 KB HTTP body limit; `POST /api/v1/upgrade/apply` accepts up to 16 MB (guide, API Explorer).
- Max 3 concurrent cogs (API Explorer).
- Cog install needs internet over WiFi (store, API Explorer).
- kNN graph rebuild for 20k vectors takes 72 s (guide).
- SDK: "The seed has no quorum protocol — strong consistency is explicitly rejected" (`/sdks/python`).
- CSI firmware is ESP32-S3 only (store wizard).
- "Sensor endpoints require the optimizer loop to be running. In `--virtual` mode (localhost dev), only core + thermal endpoints are available." (guide troubleshooting)
- Mesh relay: "Routes through GCP when direct fails — Medium — GCP sees metadata"; "Remote shell access — High — disable if not needed" (guide).
- `smoke-fire` cog: "Not a UL-listed replacement for code-required smoke alarms." Health modules are developer-preview; regulated clinical uses "require validation beyond what ships in the stock repo" (`/ruview`).

---

## 13. FAQ (verbatim)

Source: https://cognitum.one/seed ("Frequently asked.")

- **Do I need a cloud account or subscription?** No. The Seed runs entirely on-device. No account, no telemetry, no monthly fees. You can air-gap it if you want.
- **How much can it remember?** 100,000+ vector embeddings on-device — enough to capture months of sensor history at typical sample rates.
- **What sensors can I attach?** Anything that exposes data over a USB serial, I²C, SPI, or GPIO interface. The Seed is sensor-agnostic — it learns whatever signal you wire to it.
- **Can I write my own agents?** Yes. The REST API exposes 63+ endpoints and the MCP gateway exposes 12 tools usable from Claude, GPT, or any MCP-compatible agent runtime.
- **What's the warranty?** Standard 1-year hardware warranty. For longer SLAs or fleet support, talk to us at support@cognitum.one.
- **Can I cluster Seeds together?** Yes — pair a v0 Appliance as the central core and your Seeds become a coordinated fleet with federated vector search and OTA updates.

The device guide's Troubleshooting section (pairing errors, TLS warnings, mDNS collisions, OTA read-only error, 401/403, 409 on import, sensor 404s, USB not detected, sleep, recovery) is reproduced in Appendix G. There is no `/faq` or `/support` page on `cognitum.one` (both return the 404 route).

---

## 14. Comparisons

### 14.1 Seed vs. cloud sensor

Source: https://cognitum.one/seed

| Question | Seed | Cloud sensor |
|---|---|---|
| Where inference runs | On the device — <30 ms | Round-trip to a data center |
| What it costs to run | One-time hardware purchase | $5–15 per device per month |
| What happens offline | Keeps working — local storage + inference | Stops working |
| Who sees your data | Only you | The vendor + their cloud provider |

### 14.2 Cloud vector DBs vs smart sensors vs Seed

Source: https://cognitum.one/seed/deck

| Feature | Cloud Vector DBs | Smart Sensors (AWS IoT, Azure) | Cognitum Seed |
|---|---|---|---|
| Data location | Vendor cloud | Gateway / cloud | On your device |
| Learning | Cloud ML pipeline | Cloud ML / rules | On-device, real-time |
| Works offline? | (boolean cells — values not recoverable from the bundle) | | |
| Latency | 50-200 ms | 10-100 ms | <30 ms on-device |
| Monthly cost | $25-500/mo | $5-15/device/mo | $0 — one-time $257 |
| Per-device at scale | Same $/device | $2-5/device/mo | $0 after purchase |
| Audit trail | Vendor logs | Partial | Cryptographic witness |
| Privacy | Read their policy | Data leaves device | Never leaves device |
| Vendor lock-in | High | Moderate | None — copy the SD card |

### 14.3 Seed vs v0 Appliance vs v1 chip

Sources: manifest · agent-guide · robots.txt · https://cognitum.one/intro · https://cognitum.one/appliance · https://cognitum.one/order · https://cognitum.one/ruview

| | Seed | v0 Appliance | v1 |
|---|---|---|---|
| Form | Credit-card-sized smart sensor | Manifest/intro: "Desktop appliance with 7 agentic tiles". `/appliance`: "RuVector, RuView and RuFlo in one box", "Rack it and forget it" | "257-core purpose-built agentic chip" |
| Status | Available / pre-order (section 2) | Manifest: `coming-q2-2026`. `/appliance`: pre-sale, "1 of 1,000 · Numbered Limited Edition", ships 6–8 weeks, bundle includes a Seed shipped within 2 weeks | Manifest: `coming-late-2026` |
| Price | $257 (→ $399); $131 in machine-readable files | $991 pre-sale, $1,091 regular | not published |
| Role | "Sensing and learning" | "Coordinates multiple Seeds with local decision-making"; "Central core — orchestrates Seeds + ESP32 sensors on your LAN"; "Dedicated RuView hub for 3–6 ESP32-S3 nodes" | "Puts self-learning into any device" |
| Stated capabilities | on-device-learning, vector-memory, witness-chain, mcp-tools, rest-api, offline-first | multi-seed-coordination, 4200-gops-compute, gbe-mesh-interconnect, byzantine-fault-tolerance; intro: "4,200 GOPS · Under 15W" | 257-cores, 8ghz-burst-clock, 20mb-sram, 10-20x-perf-per-joule |

Architecture layers (manifest): Seed = "Sensing and learning"; Coordination = "Decision making"; Escalation = "Heavy lifting… Powers up GPU or cloud resources only when needed. Off by default." Detail on the v0 Appliance and decks is in doc 12.

---

## 15. Versions seen

| Thing | Version | Source |
|---|---|---|
| Seed firmware (website bundle snapshot) | `v0.24.3` | `firmware-versions.generated` chunk |
| Seed firmware (OTA pointer) | `0.24.2`, channel `stable`, released 2026-07-31T18:32:09Z, size 9,048,000 bytes | `firmware/latest.json` (Appendix N) |
| Seed firmware (developer portal "generated Seed contract") | `v0.23.0` | `/developers` |
| Firmware versions named in guide troubleshooting | v0.10.16+ (token may open pair window from WiFi), v0.21.1 (OTA read-only fix) | guide |
| ESP32 CSI firmware | `v0.6.3` (store wizard download) vs `v0.8.8-esp32` (bundle snapshot `esp32Addon`) | store, bundle |
| Cog registry | `2.3.2` (live, 2026-07-31) vs `2.3.1` (embedded in mirror store page, 2026-07-17) | registry, store |
| MCP protocol version | `2025-11-25` | guide |
| SDKs | Python `cognitum-sdk` v0.3.0, JS `@cognitum-one/sdk` v0.4.0, Rust `cognitum-one` v0.3.0 | bundle snapshot (doc 11) |

---

## 16. Contradictions found on the website

| Topic | Statement A | Statement B |
|---|---|---|
| Price | $257 Founding Member / $399 after launch (`/seed`, `/order`, `/intro`, `/ruview`, API catalog 25700 cents) | $131 (`robots.txt`, manifest, agent-guide, site-wide JSON-LD) |
| Availability | "available now" (manifest, robots, intro) | schema.org `PreOrder` (JSON-LD), "presale" (`/ruview`), ships in about 2 weeks |
| Number of REST endpoints | 63 / "63+" (`/seed`, deck) | "90 HTTPS API endpoints" and "100+ endpoints" (guide), "98 API endpoints" and "105 endpoints" (API Explorer header vs footer); the guide's own section headings add up differently again (e.g. "Security & Firmware Endpoints (8)" under a nav link labelled "Security (5)"; "Upgrade & Other Endpoints (2)" lists 7 rows) |
| MCP tools | "12 MCP tools" (site, guide client-integration box: "12 tools in 6 groups") | guide scopes: `default` 24, `full` 114 tools in 21 groups, `minimal` 18 ("12 legacy v1 tools + 6 guide"); the Framework page adds `seed.cogs.*` / `seed.framework.*` families |
| REST base URL / auth | `https://cognitum.local/api/v1/` with `X-Api-Key` header (manifest, agent-guide, robots) | `http://169.254.42.1/api/v1/` and `https://169.254.42.1:8443` / `https://cognitum.local:8443` with `Authorization: Bearer <pairing token>` (guide); Python SDK page says the token book supplies an `X-Pairing-Token` header |
| Endpoints in agent-guide | `GET /vectors/search?q=`, `POST /vectors`, `GET /sensors`, `GET /sensors/{id}/readings`, `GET /device/status` | None of these paths exists in the device guide or API Explorer, which use `/store/query`, `/store/ingest`, `/sensor/list`, `/sensor/latest/{name}`, `/status` |
| TLS | "TLS 1.3 — every connection, every time" (`/seed`) | "TLS 1.2+"; plain HTTP on port 80 "works immediately on first boot"; USB/localhost need no token (guide) |
| Search latency | "<30 ms p95" (`/seed`); "<1ms" (manifest, robots) | 85 ms for k=10 over 20k vectors with TLS; 54 ms average API response (guide) |
| Boot time | "boots in 30 seconds" (`/seed`), "Wait 30 seconds" (deck step 2) | "Boots in under 2 seconds" (deck, "Inside The Device") |
| Binary / footprint | "Single 3 MB binary", "8.9 MB footprint" (deck) | 2.27 MB binary, 7.5 MB RSS (guide); OTA image `size` 9,048,000 bytes (`latest.json`) |
| USB connector | "USB-C power & data cable" (`/intro`); "LAN/USB-C/mDNS" (`/developers`) | "1x Micro-USB OTG (data), 1x Micro-USB (power only)" (guide hardware table) |
| Storage | "16 GB storage, expandable via MicroSD" (deck) | "microSD (16-32 GB recommended)" (guide) |
| Warranty / returns | 1-year hardware warranty (`/seed`) | 30-day money-back guarantee (deck); "Fully refundable until shipping" (`/order`) |
| Number of cogs | "Cog Store (88 Apps)", "88 cogs available" (guide, explorer, wizard) | store mirror shows "Showing 66 cogs"; registry holds 107; `/ruview` says "60+ modules" |
| Cog size / runtime | "small signed WASM apps", "30 KB" (`/seed`); "5-30 KB Ed25519-signed WASM binary that runs directly on an ESP32-S3" (`/ruview`) | registry `binary_base_url` is `.../cogs/arm` with ~396–471 KB binaries and `size_kb` values from 3 to 3548 |
| Built-in sensing | "Plug in USB, it starts learning" | default sensor pipeline is 6 synthetic channels (guide) |
| CSI sampling | 20 Hz, 56–192 subcarriers (`/ruview`) | 100 Hz, 52 subcarriers HT20 (cog demo UIs); "50 Hz callback rate gate" (ESP32 firmware note) |
| Presence cog id | Install example `{"id":"presence"}` (API Explorer); "e.g. `presence`, `sleep-apnea`" (wizard) | registry has no cog with id `presence`; it has `presence-field` and `hvac-presence` |
| Cog versions | `hvac-presence` v1.4.0, 16 KB (demo UI) | v1.2.0, `size_kb` 3 (registry) |
| Pairing window | 30 seconds (guide, explorer) | Framework settings field "Pairing window" pre-filled `5m` |
| Seed firmware version | v0.24.3 (bundle) | 0.24.2 (`latest.json`); v0.23.0 (developer portal) |
| v0 Appliance purchase limit | "Numbered edition · 1 per customer" (`/order`) | "up to 5 units per customer" (`/learn` article) |

---

## 17. Not retrieved / gaps

See the final section of this document, **Not retrieved / gaps**, after the appendices. In short: three advertised `.well-known` JSON files are not served; the device API has no published schema; `seed.cognitum.one` is a static mirror with no live data; `presence-field` has no documentation beyond its registry entry; no presence accuracy or range figure exists anywhere on the site.


---

# Appendices (verbatim source material)


## Appendix A — /seed product page (verbatim strings)

Source: https://cognitum.one/seed

> Verbatim strings extracted from the page's JavaScript chunk (`SeedPage-DG3xUXBm.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Vector memory
- **value:** 100K+
- **sub:** embeddings on-device
- **label:** Search
- **value:** <30 ms
- **sub:** p95 nearest-neighbour
- **label:** Cogs
- **value:** Swappable
- **sub:** small signed WASM apps
- **label:** Mesh
- **value:** WiFi
- **sub:** Seeds talk to Seeds, no hub
- **label:** Updates
- **value:** Ed25519 OTA
- **sub:** signed, automatic
- **label:** Connection
- **value:** USB or WiFi
- **sub:** boots on either
- **label:** APIs
- **value:** 63 REST + MCP
- **sub:** agent-ready out of the box
- **label:** Security
- **value:** TLS 1.3
- **sub:** every connection, every time
- **title:** Reads what's happening
- **body:** Wire any sensor — temperature, vibration, current, humidity, motion. The Seed turns the raw signal into something it can reason about.
- **title:** Learns what's normal
- **body:** Encodes every reading as a vector and clusters similar events together. After a few days, it knows your environment — no rules to write.
- **title:** Keeps an honest record
- **body:** Every reading appended to a cryptographic chain. If anyone tampers with the history, the chain breaks and the next sync shows it.
- **title:** Flags what's off
- **body:** When new readings drift away from the learned baseline, it fires an alert in milliseconds — locally, with no cloud round-trip.
- **title:** Cold-chain & HVAC
- **body:** Slip a Seed into the fridge truck, the cold room, or the server-room rack. It learns the normal temperature swing and pings you the moment the compressor starts to drift — hours before the alarm threshold trips.
- **title:** Motor & pump watch
- **body:** Strap a Seed to a pump or conveyor motor. It picks up the vibration signature, learns what healthy sounds like, and catches bearing wear or imbalance weeks before failure. No threshold tuning.
- **title:** Greenhouse & soil
- **body:** Drop Seeds across rows for soil moisture, leaf wetness, and air temperature. They mesh together over WiFi and surface plant-stress patterns without anyone wiring up a server rack in the shed.
- **title:** Front-door & access
- **body:** A Seed at the entry learns the rhythm of when people come and go. It catches the first abnormal walk-in pattern, the unexpected midnight visit — without a camera or facial recognition.
- **label:** Fall detection
- **desc:** Wearable / floor-mount Seed catches a fall pattern in the accelerometer.
- **label:** Sleep apnea screen
- **desc:** Overnight Seed at the bedside flags breathing-pattern anomalies.
- **label:** Cold-chain watch
- **desc:** Temperature + door-open events; alerts on excursions.
- **label:** Queue length
- **desc:** Counts people in front of a Seed over time, surfaces dwell.
- **label:** Vibration health
- **desc:** Motor-side Seed scores bearing wear from vibration spectrum.
- **label:** Soil moisture
- **desc:** Field Seed clusters dry vs healthy plots over the season.
- **title:** USB
- **body:** Plug in. It powers on, boots in 30 seconds, and appears at cognitum.local in your browser. No drivers needed on Windows 11, macOS 12+, or Linux.
- **title:** Wi-Fi
- **body:** Once joined to your network, the Seed is discoverable on the LAN over mDNS — no port-forwarding, no cloud relay, no account.
- **title:** Headless
- **body:** Drop into a sensor mount, power from any USB port. Manage from another machine on the network, or pair it to a v0 Appliance for fleet rollouts.
- **title:** Encrypted everything
- **body:** Every connection uses TLS 1.3 — the same encryption your bank uses. Nobody can eavesdrop on what your Seed reads or stores.
- **title:** Tamper-proof history
- **body:** Every write extends a cryptographic chain. If someone changes old data, the chain breaks — and you'll see it immediately.
- **title:** Pair-to-trust
- **body:** Only devices you've personally approved can talk to your Seed. Like Bluetooth pairing — but with Ed25519 identity, not a 4-digit PIN.
- **label:** Where inference runs
- **seed:** On the device — <30 ms
- **cloud:** Round-trip to a data center
- **label:** What it costs to run
- **seed:** One-time hardware purchase
- **cloud:** $5–15 per device per month
- **label:** What happens offline
- **seed:** Keeps working — local storage + inference
- **cloud:** Stops working
- **label:** Who sees your data
- **seed:** Only you
- **cloud:** The vendor + their cloud provider
- **q:** Do I need a cloud account or subscription?
- **a:** No. The Seed runs entirely on-device. No account, no telemetry, no monthly fees. You can air-gap it if you want.
- **q:** How much can it remember?
- **a:** 100,000+ vector embeddings on-device — enough to capture months of sensor history at typical sample rates.
- **q:** What sensors can I attach?
- **a:** Anything that exposes data over a USB serial, I²C, SPI, or GPIO interface. The Seed is sensor-agnostic — it learns whatever signal you wire to it.
- **q:** Can I write my own agents?
- **a:** Yes. The REST API exposes 63+ endpoints and the MCP gateway exposes 12 tools usable from Claude, GPT, or any MCP-compatible agent runtime.
- **q:** What's the warranty?
- **a:** Standard 1-year hardware warranty. For longer SLAs or fleet support, talk to us at support@cognitum.one.
- **q:** Can I cluster Seeds together?
- **a:** Yes — pair a v0 Appliance as the central core and your Seeds become a coordinated fleet with federated vector search and OTA updates.
- **name:** Cognitum Seed
- **description:** Credit-card-sized self-learning smart sensor. Plug in USB, it starts learning. 100K+ on-device vector memories, runs offline, no cloud needed.
- **name:** Cognitum
- **category:** AI Sensor Hardware
- **priceCurrency:** USD
- **availability:** https://schema.org/PreOrder
- **url:** https://cognitum.one/order
- Cognitum Seed — Self-Learning Smart Sensor | $257
- **content:** Cognitum Seed: credit-card-sized self-learning smart sensor. Plug in USB, it learns. 100K+ on-device vector memories, sub-30ms search, runs offline. $257.
- **content:** cognitum seed, smart sensor, self-learning sensor, edge AI, on-device vector memory, USB sensor, offline AI, IoT intelligence
- **href:** https://cognitum.one/seed
- **content:** product
- **content:** https://cognitum.one/seed
- **content:** Cognitum Seed — Self-Learning Smart Sensor · $257
- **content:** Credit-card-sized device that turns any USB port into a self-learning AI node. 100K+ vector memories, sub-30ms search, no cloud, no subscription. $257 Founding Member pricing.
- **content:** Cognitum Seed · $257
- **content:** Plug it in. It learns. Credit-card-sized self-learning sensor — 100K+ vector memories, sub-30ms inference, no cloud. $257 Founding Member.
- Cognitum Seed
- Save $
- · Founding Member
- Your first
- self-learning sensor.
- Plug it in. It learns. No cloud account. No subscription.
- Credit-card-sized. Boots into your laptop over USB, joins your WiFi, and pairs with other Seeds in a mesh. Swap small signed apps (we call them
- cogs
- ) in and out — fall detection, cold-chain watch, motor vibration, soil moisture — and it learns each one from your own data.
- **to:** /order
- Order Seed — $
- **href:** #what-it-does
- See what it does
- ($
- after launch)
- Ships ready-to-run
- 1-year warranty
- **alt:** Cognitum Seed — credit-card-sized self-learning sensor
- Four things, in a loop, on the device.
- No model to train. No threshold to tune. The Seed learns the baseline from your data and flags drift in real time.
- Specs at a glance.
- Built for sensors, not data centers.
- Where it fits.
- Anywhere a signal needs to be understood faster than a round-trip to the cloud.
- Founding Member pricing is
- limited time only
- . After launch the Seed returns to $
- **to:** /order
- Lock in $
- — save $
- Cogs — small apps that ship with it.
- Each cog is a small, signed app (
- 30 KB) that runs on-device. Swap them in and out without flashing firmware.
- Three ways to connect.
- Up and learning in under 5 minutes — pick what fits.
- Your data, your hardware, your keys.
- Encryption isn't a feature toggle — it's the only mode the Seed runs in.
- Seed vs. cloud sensor.
- The same questions, two different answers.
- Seed
- Cloud sensor
- What's in the box.
- Founding Member pricing — $
- after launch).
- Cognitum Seed hardware device
- Full Agentic OS pre-installed
- 100K+ vector storage capacity
- 63 REST endpoints + 12 MCP tools
- Browser dashboard built in
- Developer SDK & documentation
- Priority access to the v0 Appliance
- 1-year hardware warranty
- **to:** /order
- Order Seed — $
- Frequently asked.
- Plug it in. It learns. That's it.
- Order your first Seed today. Pair it to a v0 Appliance later to coordinate a fleet — your data never leaves your network.
- **to:** /order
- Order Seed — $
- **to:** /appliance
- Explore the v0 Appliance
- **productName:** Cognitum Seed — Founding Member
- **price:** $257
- **strike:** $399
- **hint:** Save $${p} · limited time
- **href:** /order
- **cta:** Buy Seed


## Appendix B — /seed/deck slide deck (verbatim strings)

Source: https://cognitum.one/seed/deck

> Verbatim strings extracted from the page's JavaScript chunk (`SeedDeckPage-C0cRCqor.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum
- Cognitum
- Seed
- Self-Learning Smart Sensors
- Real-time self-learning sensors powered by the Cognitum Agentic OS.
- Plug in. It learns. No cloud needed.
- $257
- $399
- Founding Member · Save $
- **href:** /order
- Buy a Seed — $
- **label:** Sense
- **desc:** Reads the physical world — temperature, vibration, current, humidity
- **label:** Encode
- **desc:** Converts readings into vectors that capture meaning, not just numbers
- **label:** Store
- **desc:** Appends to a tamper-proof log with cryptographic witness chains
- **label:** Detect
- **desc:** Fires when new readings diverge from the learned baseline
- **label:** Adapt
- **desc:** Evolves the baseline — distinguishes seasonal drift from anomalies
- **label:** Alert
- **desc:** Identifies topological changes in the sensor manifold
- Not a Database — A Sensor That Thinks
- Sense → Encode → Store →
- Learn
- Seed continuously reads the physical world, converts measurements into vectors, and learns what "normal" looks like — all on-device, in real time. No training phase. No labeled data. No model deployment pipeline. Plug in a sensor and it starts learning from the first reading.
- Example: Attach a vibration sensor to a motor bearing. Within hours, Seed has a vector map of normal operation. When wear changes the signature, drift detection fires before failure.
- **name:** Temperature
- **example:** HVAC, cold chain, server rooms
- **what:** Learns normal ranges, catches drift before alarms
- **name:** Vibration
- **example:** Motors, bearings, pumps
- **what:** Detects wear patterns weeks before failure
- **name:** Moisture
- **example:** Basements, greenhouses, warehouses
- **what:** Spots leaks and humidity changes early
- **name:** Air Quality
- **example:** Offices, factories, clean rooms
- **what:** Tracks CO2, particulates, and VOCs over time
- **name:** Light & Occupancy
- **example:** Retail, offices, parking
- **what:** Learns traffic patterns and flags anomalies
- **name:** Current & Power
- **example:** Machines, panels, appliances
- **what:** Profiles energy use — finds waste and faults
- **label:** Plug in a sensor
- **label:** Seed starts reading
- **label:** It learns what's normal
- **label:** It tells you what's not
- Your Sensors, Smarter
- Plug In Any Sensor.
- It Learns.
- Seed works with the sensors you already have. No configuration, no training data, no cloud account. Connect a sensor and Seed figures out the rest.
- **layer:** Silicon
- **component:** Cognitum Seed
- **layer:** Protocol
- **component:** RVF Format
- **layer:** Sync
- **component:** Delta Sync
- **layer:** Compute
- **component:** RuVector WASM
- **layer:** Agent
- **component:** MCP Integration
- **layer:** Trust
- **component:** Witness + Custody
- The Stack
- Cognitum
- Agentic OS
- Seed is the hardware foundation of a full stack. Each layer works independently — together, a fleet of Seeds becomes a distributed nervous system.
- **val:** 4 Cores
- **label:** Processor
- **desc:** Quad-core ARM running at 1 GHz — enough to search 100K vectors
- **val:** 512 MB
- **label:** Memory
- **desc:** Holds your entire vector database plus the operating system
- **val:** <1.5W
- **label:** Power
- **desc:** Runs from any USB port — no wall adapter, no battery needed
- **val:** 65×30mm
- **label:** Size
- **desc:** Smaller than a credit card — fits in your palm or a drawer
- **label:** Wi-Fi + Bluetooth built in
- **label:** 10 grams — lighter than two coins
- **label:** Runs cool at 44°C under full load
- **label:** 16 GB storage, expandable via MicroSD
- Inside The Device
- Tiny device.
- Real computer.
- Four processor cores, Wi-Fi, Bluetooth — running a single ultra-efficient program written in Rust. No operating system bloat. Boots in under 2 seconds.
- **val:** 100K+
- **label:** Memories
- **desc:** Store over a hundred thousand pieces of knowledge
- **val:** <30ms
- **label:** Search
- **desc:** Find similar items faster than you can blink
- **val:** 84ms
- **label:** Batch Add
- **desc:** Import 100 new memories in under a tenth of a second
- **val:** 8.9 MB
- **label:** Footprint
- **desc:** The entire engine fits in less memory than a photo
- Remember every conversation your AI has had
- Find documents by meaning, not just keywords
- Build a personal knowledge base that grows over time
- Give AI agents long-term memory that persists
- Search across notes, code, or research instantly
- Keep sensitive embeddings off the cloud entirely
- What It Does
- Search by
- meaning
- , not keywords
- Traditional search finds exact words. Seed finds things that are
- similar
- — like how your brain connects related ideas. Ask "things like this" and get instant answers.
- What people use it for
- **title:** Encrypted Everything
- **desc:** Every connection uses TLS 1.3 — the same encryption your bank uses. Nobody can eavesdrop on your data.
- **title:** Device Pairing
- **desc:** Only devices you've personally approved can access your Seed. Like pairing a Bluetooth speaker — but more secure.
- **title:** Tamper-Proof History
- **desc:** Every write creates a cryptographic chain. If someone changes old data, the chain breaks and you'll know immediately.
- **title:** Unique Identity
- **desc:** Your Seed has its own cryptographic fingerprint — generated once, stored on-device, and never shared with anyone.
- **title:** Locked-Down Software
- **desc:** The software can only do exactly what it needs — nothing more. Even if someone found a bug, there's almost nothing to exploit.
- **title:** Safe Updates
- **desc:** Updates install on a backup slot. If anything goes wrong, your Seed automatically rolls back to the last working version.
- Security
- Six layers of
- protection
- Your data doesn't leave the device. But even on the device, it's protected by six independent security layers — from encrypted connections to tamper-proof storage.
- **title:** USB — Instant Connection
- **desc:** Plug into any computer. It shows up as a network adapter and a small flash drive with a getting-started guide. No drivers on Windows, Mac, or Linux.
- **how:** Plug in USB cable
- **title:** Auto-Discovery
- **desc:** Your Seed announces itself on the network as 'cognitum.local'. Any device on the same network can find it automatically — no IP addresses to remember.
- **how:** Open cognitum.local in browser
- **title:** Wi-Fi — Go Wireless
- **desc:** Connect the Seed to your Wi-Fi network and access it from any device — your phone, tablet, or another computer. The USB cable becomes optional.
- **how:** Join your home network
- **title:** Browser Dashboard
- **desc:** Open your browser and get a full management interface — search your vectors, explore the witness chain, manage pairings, and monitor the device in real time.
- **how:** Visit /guide in browser
- Connectivity
- Four ways to
- connect
- USB gets you started in seconds. Wi-Fi gives you wireless freedom. Every method works out of the box with zero configuration.
- **label:** 63+ API Endpoints
- **desc:** Control everything via simple web requests — store data, search, verify, manage
- **label:** 12 MCP Tools
- **desc:** Connect to Claude, GPT, or any MCP-compatible AI with one command
- **label:** 100% Rust
- **desc:** Single 3 MB binary. No Python, no Node.js, no Java. Fast and reliable.
- **label:** Works With Any Language
- **desc:** If your code can make web requests, it can talk to Seed. Python, JavaScript, Go, anything.
- **name:** Store & Search
- **desc:** Add data, find similar items, manage your collection
- **name:** Security & Identity
- **desc:** Verify integrity, manage device keys, check audit trails
- **name:** Device Management
- **desc:** Monitor health, configure settings, update firmware
- **name:** AI Integration
- **desc:** MCP server, agent tools, embedding pipelines
- For Developers
- Build anything.
- Ship fast.
- Full REST API over HTTPS. Native MCP support for AI agents. If you can write a web request, you can use Seed. No SDK required — but we include one anyway.
- API at a Glance
- Connect Your AI in One Line
- Give Claude (or any MCP agent) direct access to your Seed:
- claude mcp add cognitum-seed \
- -- ssh genesis@cognitum.local \
- That's it. Your AI can now store memories, search knowledge, and verify data integrity — all on your private device.
- **feature:** Data location
- **cloud:** Vendor cloud
- **smart:** Gateway / cloud
- **seed:** On your device
- **feature:** Learning
- **cloud:** Cloud ML pipeline
- **smart:** Cloud ML / rules
- **seed:** On-device, real-time
- **feature:** Works offline?
- **feature:** Latency
- **cloud:** 50-200 ms
- **smart:** 10-100 ms
- **seed:** <30 ms on-device
- **feature:** Monthly cost
- **cloud:** $25-500/mo
- **smart:** $5-15/device/mo
- **seed:** $0 — one-time $257
- **feature:** Per-device at scale
- **cloud:** Same $/device
- **smart:** $2-5/device/mo
- **seed:** $0 after purchase
- **feature:** Audit trail
- **cloud:** Vendor logs
- **smart:** Partial
- **seed:** Cryptographic witness
- **feature:** Privacy
- **cloud:** Read their policy
- **smart:** Data leaves device
- **seed:** Never leaves device
- **feature:** Vendor lock-in
- **cloud:** High
- **smart:** Moderate
- **seed:** None — copy the SD card
- What Makes It Different
- Cloud vs Smart Sensors vs
- Seed
- Cloud databases rent you access. Smart sensors still phone home. Seed learns on-device with zero recurring cost.
- Cloud Vector DBs
- Smart Sensors
- AWS IoT, Azure
- Cognitum Seed
- **title:** Plug in USB
- **desc:** Connect the Seed to any USB port on your computer. It powers on automatically and starts booting.
- **detail:** No drivers needed on Windows 11, macOS 12+, or Linux
- **title:** Wait 30 seconds
- **desc:** The Seed boots, generates a unique cryptographic identity, and starts its API server. A flash drive called COGNITUM appears with a guide.
- **detail:** Your device identity is created once and never changes
- **title:** Start building
- **desc:** Open your browser to the built-in dashboard, connect your AI agents via MCP, or start making API calls. Everything works immediately.
- **detail:** Browser, REST API, or MCP — choose how you want to connect
- Windows 11
- macOS 12+
- Ubuntu / Debian
- Chrome
- Firefox
- Safari
- Claude Desktop
- Any MCP agent
- Getting Started
- Three steps.
- Thirty seconds.
- No accounts to create. No software to download. No cloud to configure. Just plug it in and start.
- Works with:
- Cognitum Seed hardware device
- Full Agentic OS pre-installed
- 100K+ vector storage capacity
- 63+ API endpoints & 12 MCP tools
- Priority access to v0 Appliance
- Developer SDK & documentation
- Browser dashboard built in
- 30-day money-back guarantee
- Order Now
- Get Your
- Cognitum Seed
- Own your AI memory. One device, one price, no subscriptions. Everything you need to start building with private vector intelligence.
- % · Save $
- $257
- $399
- Founding Member pricing — no monthly fees, ever
- **href:** /order
- Order Cognitum Seed — $257
- Secure checkout via Stripe — cognitum.one/order
- Cognitum Seed — Self-Learning Smart Sensor | $257
- **content:** Cognitum Seed: credit-card-sized self-learning smart sensor. Plug in USB, it starts learning. 100K+ vector memories, works offline, no cloud needed. $257.
- **content:** cognitum seed, smart sensor, self-learning, edge AI, vector memory, USB sensor, IoT, offline intelligence
- **href:** https://cognitum.one/seed/deck
- **content:** website
- **content:** https://cognitum.one/seed/deck
- **content:** Cognitum Seed — Slide Deck · $257
- **content:** Cognitum Seed slide deck — credit-card-sized self-learning smart sensor. Plug in USB, it starts learning. 100K+ vector memories, no cloud.
- **content:** Cognitum Seed — Deck · $257
- **content:** Slide deck for the Cognitum Seed self-learning smart sensor.
- **pdfFilename:** cognitum-seed.pdf


## Appendix C — Seed section of the home-page architecture modal

Source: https://cognitum.one/

> Verbatim strings extracted from the page's JavaScript chunk (`ArchitectureModal-C6hMs0V8.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Plug in any sensor
- **desc:** Temperature, vibration, moisture, air quality — it works with what you have
- **label:** Learns on its own
- **desc:** Builds a picture of normal from the first reading — no training data needed
- **label:** Tamper-proof memory
- **desc:** Every record is cryptographically signed and can't be changed after the fact
- **label:** No cloud required
- **desc:** Everything stays on-device. No subscriptions, no internet dependency
- **label:** Plug in USB
- **label:** Seed reads sensors
- **label:** Learns what's normal
- **label:** Flags what's not
- Available Now — $
- Cognitum Seed
- A credit-card-sized smart sensor that plugs in via USB and starts learning immediately. No setup, no app, no cloud account.
- How It Works
- **value:** 100K+
- **label:** vector memories
- **value:** <1.5W
- **label:** power draw
- **value:** <30ms
- **label:** search time
- **label:** Coordinates Seeds + sensors
- **desc:** Combines signals from across the fleet to make smarter decisions
- **label:** Three runtimes in one box
- **desc:** RuVector (private memory) + RuView (spatial sensing) + RuFlo (agents) pre-installed
- **label:** Air-gapped or distributed
- **desc:** Runs entirely on your LAN, or clustered across sites with HMAC-signed federation
- **label:** Resilient by design
- **desc:** Leader/follower failover keeps the fleet running even if individual nodes drop
- Seed owners get first access
- Cognitum v0 Appliance
- A desktop appliance that sits between your Seeds and the cloud. Most decisions happen here — locally, in real time, without sending data anywhere.
- Decision Flow
- Seeds sense
- v0 decides
- Cloud if needed
- Most situations never leave this layer.
- **value:** 4,200
- **label:** GOPS compute
- **value:** <15W
- **label:** power draw
- **label:** agentic tiles
- seed
- **aria-describedby:** architecture-description
- Cognitum Architecture
- Explore the Cognitum product architecture — Seed and v0 Appliance
- How Cognitum Works
- Sensor → Appliance → Everywhere
- **value:** seed
- Seed
- **value:** v0
- v0 Appliance
- **value:** seed
- **value:** v0
- **to:** /order
- Order Seed — $


## Appendix D — /order page (Seed + v0 checkout) (verbatim strings)

Source: https://cognitum.one/order

> Where a line ends in `$` or `save $`, the page inserts a pricing constant at render time: Seed $257 (Founding Member) / $399 after launch; v0 Appliance $991 pre-sale / $1,091 list. Verbatim strings extracted from the page's JavaScript chunk (`V0PresalePage-C2dhhlU8.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- authentication
- completion
- **system:** api_server
- network
- unexpected
- **authentication:** api_auth
- **validation:** api_rejected
- **decline:** card_declined
- **incomplete:** requires_action
- processing
- **category:** system
```
api_server
```

- **category:** system
```
rate_limited
```

- **category:** authentication
```
api_auth
```

- **category:** validation
```
api_rejected
```

- auth/user-token-expired
- auth/invalid-user-token
- auth/user-disabled
- auth/requires-recent-login
- **category:** authentication
```
api_auth
```

- **category:** authentication
```
authentication_failed
```

- **category:** decline
```
card_declined
```

- **category:** validation
```
card_input
```

- auth/network-request-failed
- **category:** system
```
network
```

- **category:** system
```
stripe_api
```

- **category:** system
```
unexpected
```

- **category:** incomplete
- processing
- **processing:** not_completed
- seed
- v0
- /api/track
- **method:** POST
- **Content-Type:** application/json
- **siteId:** cognitum-main
- /order
- /auth/login
- https://cognitum.one/cf
```
CA
```

- **name:** Canada
```
US
```

- **name:** United States
```
GB
```

- **name:** United Kingdom
```
AU
```

- **name:** Australia
```
NZ
```

- **name:** New Zealand
```
DE
```

- **name:** Germany
```
FR
```

- **name:** France
```
NL
```

- **name:** Netherlands
```
BE
```

- **name:** Belgium
```
AT
```

- **name:** Austria
```
CH
```

- **name:** Switzerland
```
DK
```

- **name:** Denmark
```
SE
```

- **name:** Sweden
```
NO
```

- **name:** Norway
```
FI
```

- **name:** Finland
```
IE
```

- **name:** Ireland
```
IT
```

- **name:** Italy
```
ES
```

- **name:** Spain
```
PT
```

- **name:** Portugal
```
PL
```

- **name:** Poland
```
CZ
```

- **name:** Czech Republic
```
HU
```

- **name:** Hungary
```
RO
```

- **name:** Romania
```
GR
```

- **name:** Greece
```
BG
```

- **name:** Bulgaria
```
SK
```

- **name:** Slovakia
```
HR
```

- **name:** Croatia
```
SI
```

- **name:** Slovenia
```
LT
```

- **name:** Lithuania
```
LV
```

- **name:** Latvia
```
EE
```

- **name:** Estonia
```
LU
```

- **name:** Luxembourg
```
MT
```

- **name:** Malta
```
CY
```

- **name:** Cyprus
```
IN
```

- **name:** India
```
JP
```

- **name:** Japan
```
KR
```

- **name:** South Korea
```
SG
```

- **name:** Singapore
```
HK
```

- **name:** Hong Kong
```
TW
```

- **name:** Taiwan
```
IL
```

- **name:** Israel
```
MX
```

- **name:** Mexico
- AT
- BE
- BG
- HR
- CY
- CZ
- DK
- EE
- FI
- FR
- DE
- GR
- HU
- IE
- IT
- LV
- LT
- LU
- MT
- NL
- PL
- PT
- RO
- SK
- SI
- ES
- SE
- **country:** US
- CA
- Province
- US
- AU
- State
- JP
- Prefecture
- **Prefecture:** State / Region
- US
- ZIP Code
- IN
- PIN Code
- **PIN Code:** Postal Code
- CA
- ON
- US
- CA
- AU
- NSW
- JP
- Tokyo
- IN
- Maharashtra
- CA
- M5V 1A1
- US
- 94105
- GB
- SW1A 1AA
- DE
- AT
- 10115
- FR
- 75001
- JP
- 100-0001
- IN
- 400001
- **400001:** 00000
- mousedown
- **name:** Select country
- **placeholder:** Search countries...
- No countries found
- **name:** Cognitum Seed
- **tagline:** Credit-card-sized vector intelligence
- **features:** Plug-and-play USB device
- 100K+ vectors, <30ms search
- Full Agentic OS built in
- RuView Wi-Fi sensing + ESP32 fleet integration
- Ed25519 tamper-proof security & signed OTA updates
- **name:** v0 Appliance — Limited Edition
- **tagline:** RuVector + RuView + RuFlo in one box · includes a Seed
- **features:** Numbered limited edition (1 of 1,000)
- Bundle: a Cognitum Seed ships within 2 weeks
- Appliance follows in 6–8 weeks
- Central core for your Seeds + sensors
- **label:** Confirmed
- **desc:** Payment received
- **label:** Manufacturing
- **desc:** Building your unit
- **label:** Shipped
- **desc:** On the way
- **label:** Delivered
- **desc:** At your door
- ::placeholder
- Enter your full card details to continue.
- authentication
- **Content-Type:** application/json
- ${U}/createPresalePaymentIntent
- **method:** POST
- Failed to create payment. Please try again.
- **category:** system
```
response_shape
```

- Failed to create payment. Please try again.
- **category:** system
```
card_element_missing
```

- Card element not found
- **phone:** ${n.phoneCountryCode}${n.phone.replace(/^0+/,"")}
- Payment failed
- succeeded
- completion
- **status:** confirmed
- **currency:** usd
- seed
- **seed:** v0
- seed
- **seed:** v0
- **message:** An unexpected error occurred
- Card Details
- ${y} × ${w==="cognitum_v0_appliance"?"v0 Appliance":"Cognitum Seed"}
- v0 Appliance
- **v0 Appliance:** Cognitum Seed
- Processing...
- Order Now — $
- Test mode — no real charges. Use Stripe test card numbers.
- Fully refundable until shipping. Secured by Stripe. Your card details never touch our servers.
- product
- v0
- from
- seed
- appliance
- /seed
- seed
- **seed:** appliance
- order
- contact
- **phoneCountryCode:** +1
- **country:** US
- personal
- v0
- **v0:** seed
- v0
- v0 Appliance
- **v0 Appliance:** Cognitum Seed
- contact
- shipping
- Google sign-in failed:
- contact
- Invalid email
- Required
- shipping
- google
- **google:** guest
- ${U}/linkGoogleAccount
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${s}
- Link failed
- Link Google account failed:
- business
- Required
- Invalid email
- Required
- Enter a valid phone number
- Phone number is required
- Required
- business
- Required for business orders
- Required for shipments to the EU
- Required
- payment
- v0
- **cognitum_v0_appliance:** cognitum_seed
- v0
- **cognitum_v0_appliance:** cognitum_seed
- v0
- **v0:** seed
- confirmed
- ${U}/lookupOrderStatus
- **Authorization:** Bearer ${s}
- Lookup failed
- usd
- +1
- **phoneCountryCode:** +1
- personal
- Lookup failed:
- Please sign in first.
- ${U}/rotateOrderApiKey
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${s}
- Generation failed (HTTP ${i.status})
- @cognitum.one
- ${U}/listMyApiKeys
- **Authorization:** Bearer ${s}
- ${U}/createInternalApiKey
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${t}
- Generation failed (HTTP ${s.status})
- Internal key
- **message:** Couldn't generate a key.
- v0
- **cognitum_v0_appliance:** cognitum_seed
- billing_${t}
- Reserve the Cognitum v0 Appliance — $991 Limited Edition | Cognitum.One
- Cognitum Seed — Order Now $257 | Self-Learning Smart Sensor
- **content:** Reserve the Cognitum v0 Appliance — numbered Limited Edition at $991 (regular $1091). RuVector, RuView and RuFlo in one box, the private core for your Seeds and sensors. Get your Seed today; your Appliance ships in 6–8 weeks.
- **content:** Cognitum Seed — order now for $257 (Founding Member pricing, $399 after launch). Credit-card-sized self-learning sensor — plug in USB, it starts learning. 100K+ vector memories, no cloud, no subscription.
- **content:** cognitum seed, smart sensor, self-learning sensor, edge AI, vector memory, USB sensor, offline AI, IoT sensor, buy cognitum
- **href:** https://cognitum.one/order
- Testnet Mode — Orders use Stripe test keys. No real charges will be made.
- Cognitum Seed
- Founding Member orders open
- Limited Edition · Numbered — $991 ($1091 list)
- Founding Member pricing — $257 ($399 after launch)
- seed
- Pair your Seed with
- a v0 Appliance.
- Reserve your
- numbered v0 Appliance.
- Your first self-learning sensor.
- Plug it in. It learns.
- seed
- You already know what a Seed can do. The
- v0 Appliance
- is the private core that turns one Seed into a fleet — RuVector + RuView + RuFlo in one box, on your network.
- The Cognitum v0 Appliance — RuVector, RuView and RuFlo in one box. The private, always-on core for your
- Seeds and sensors
- . Single-site air-gapped, or clustered across many.
- A credit-card-sized device that turns any USB port into a self-learning AI node —
- 100K+ vector memories
- , sub-30ms inference, no cloud, no subscription.
- save $
- % · save $
- v0
- **v0:** seed
- order
- reserve-section
- Buy v0 Appliance — $
- Buy a Seed — $
- specs
- reserve-section
- See full specs
- Ships in launch order
- Stripe-secured checkout
- Free OTA updates for life
- New:
- RuView Wi-Fi sensing (camera-free presence & pose) and ESP32 fleet pairing — your Seed coordinates a swarm of low-cost edge devices out of the box.
- / 1,000 units
- Bundle:
- a Cognitum Seed ships within
- so you can start learning on day one. Your numbered Appliance — RuVector + RuView + RuFlo in one box — follows in
- Seed owners get first access to the v0 Appliance and all future software releases — before anyone else.
- **text:** Priority access to v0 Appliance
- **text:** Free OTA software updates for life
- **text:** Founding Member status & badge
- **text:** Private community & early beta programs
- **text:** Hardware-backed security — no cloud required
- **text:** Instant AI inference at the edge, sub-30ms
- **val:** 100K+
- **label:** Vectors Stored
- **val:** <30ms
- **label:** Search Latency
- **val:** 63+
- **label:** API Endpoints
- **val:** USB
- **label:** Plug & Play
- Sign out
- Get started with the v0 Appliance
- **Get started with the v0 Appliance:** Lock in Founding Member pricing
- Pre-order a single unit at the pre-sale price, or talk to us about a fleet rollout.
- Order your Cognitum Seed today for
- instead of
- . Seed owners ship first and get first access to the v0 Appliance and every future software update — free, signed, over the air, for life.
- Save $
- % off · limited time offer
- v0 Appliance
- RuVector + RuView + RuFlo in one box
- Numbered edition · 1 per customer ·
- Numbered
- Bundle:
- a Cognitum Seed ships within
- ; your numbered Appliance follows in
- Central core for your Seeds + sensors
- Private vector memory on your LAN
- Air-gapped or clustered across sites
- Browser console + MCP — auto-discovery
- v0
- order
- reserve-section
- Claim Discount
- order
- v0
- Limited Edition · Numbered
- Founding Member
- Waitlist
- v0
- Save $
- v0
- Limited Edition · Numbered — 1 of 1000
- Founding Member — limited time offer
- Price TBA
- default
- order
- reserve-section
- Go to Checkout
- Choose Seed
- You're already on the list — we'll keep you posted.
- We'll notify you!
- ${U}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **placeholder:** your@email.com
- Notify Me When Available
- **label:** Order
- **label:** My Orders
- **label:** Specs
- **label:** API
- order
- Contact
- Shipping
- Payment
- Confirmed
- contact
- shipping
- payment
- confirmed
- contact
- Your contact info
- We'll use this to send your order confirmation. No account required.
- Email
- **placeholder:** you@example.com
- Full name
- **placeholder:** Jane Smith
- Continue to shipping
- or
- Signing in...
- **Signing in...:** Continue with Google
- Sign in to autofill, or skip — your reservation is email-tracked either way. A Google account is required later when you activate your Seed.
- shipping
- Shipping Details
- Where should we ship your v0 Appliance?
- Is this order for personal use or business use?
- personal
- business
- personal
- Personal use
- **Personal use:** Business use
- business
- Company Name
- **placeholder:** Acme Corp
- Business / VAT Number
- (optional)
- e.g. DE123456789
- **e.g. DE123456789:** Optional outside the EU
- Required for shipments to the EU.
- fullName
- Full Name
- John Doe
- email
- Email
- john@example.com
- email
- Phone
- **value:** +1
- +1
- **value:** +44
- +44
- **value:** +61
- +61
- **value:** +64
- +64
- **value:** +49
- +49
- **value:** +33
- +33
- **value:** +31
- +31
- **value:** +32
- +32
- **value:** +43
- +43
- **value:** +41
- +41
- **value:** +45
- +45
- **value:** +46
- +46
- **value:** +47
- +47
- **value:** +358
- +358
- **value:** +353
- +353
- **value:** +39
- +39
- **value:** +34
- +34
- **value:** +351
- +351
- **value:** +48
- +48
- **value:** +420
- +420
- **value:** +81
- +81
- **value:** +82
- +82
- **value:** +65
- +65
- **value:** +852
- +852
- **value:** +886
- +886
- **value:** +972
- +972
- **value:** +52
- +52
- **placeholder:** (555) 123-4567
- addressLine1
- Address Line 1
- 123 Main St
- addressLine2
- Address Line 2 (optional)
- Apt 4B
- city
- City
- San Francisco
- state
- postalCode
- Country
- Billing address same as shipping
- Used to authorize your card with Stripe. Uncheck if your card's billing address is different.
- fullName
- Name on Card / Bill To
- John Doe
- addressLine1
- Address Line 1
- 123 Main St
- addressLine2
- Address Line 2 (optional)
- Apt 4B
- city
- City
- San Francisco
- state
- postalCode
- Country
- Quantity
- .00
- × $
- Use a different account
- Continue to Payment
- payment
- Payment
- ${N} × ${ze} — $${P*N}
- ${ze} — $${P}
- × ${N}
- .00
- Unit price
- .00 each
- Total due today
- .00
- Shipping to
- v0
- **cognitum_v0_appliance:** cognitum_seed
- Payment system not configured
- Stripe is not yet connected. Set
- VITE_STRIPE_PUBLISHABLE_KEY
- in your environment to enable payments. Your shipping details have been saved.
- shipping
- Back to shipping
- confirmed
- Order Confirmed
- Your Cognitum Seed order is confirmed. We'll email you updates at
- the address on your order
- Link a Google account?
- Optional — when your Seed ships, you'll need a Google account to activate it. Link it now to save a step later.
- Linking...
- **Linking...:** Link Google
- Not now
- Google account linked. We'll use it for device activation.
- Order ID
- Amount paid
- .00
- (${k.quantity} Seeds)
- Status
- Confirmed
- Estimated ship
- Ships to
- shipping
- Order Another Seed
- status
- Track Orders
- **to:** /os
- Learn More About Agentic OS
- order
- status
- My Orders
- Showing orders for ${n.email}
- Look up your orders by email
- order
- Order Another
- **placeholder:** your@email.com
- Look Up
- Loading your orders...
- No orders found.
- order
- Order Your First Seed
- shipped
- delivered
- cancelled
- Cognitum Seed
- cancelled
- pending
- Amount
- .00
- (${t.quantity}×)
- Ship Status
- Founding Member queue
- Ordered
- Ships To
- Full Address
- Edit Shipping Address
- Full Name
- Address Line 1
- Address Line 2
- City
- Phone *
- Country
- ${U}/updateOrderShipping
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${l}
- Save
- Cancel
- Cancel this order?
- Your payment will be refunded to the original card. This cannot be undone.
- ${U}/cancelOrder
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${l}
- Yes, Cancel & Refund
- Keep Order
- **phoneCountryCode:** +1
- **country:** US
- Edit Address
- Cancel Order
- status
- specs
- Cognitum Seed vs Cloud Vector DBs
- Feature
- Cloud
- Seed
- **m:** Data ownership
- **cloud:** Theirs
- **seed:** Yours
- **m:** Monthly cost
- **cloud:** $20–200/mo
- **seed:** $0 (one-time)
- **m:** Internet required
- **cloud:** Always
- **seed:** Never
- **m:** Setup time
- **cloud:** Minutes–hours
- **seed:** 30 seconds
- **m:** Search latency
- **cloud:** 50–200ms
- **seed:** <30ms
- **m:** Telemetry
- **cloud:** Yes
- **seed:** None
- **m:** Tamper-proof audit
- **cloud:** No
- **seed:** Ed25519 signed
- Cognitum Seed Specifications
- **cat:** Hardware
- **items:** 4× ARM Cortex-A53 @ 1 GHz
- 512 MB LPDDR2 memory
- 16 GB MicroSD (expandable)
- 65 × 30 × 5 mm — smaller than a credit card
- **cat:** Vector Engine
- **items:** 100,000+ vectors (tested at 20K)
- <30ms search with LSH acceleration
- Cosine, L2, and dot product metrics
- 100 vectors ingested in 84ms (batch)
- **cat:** Security
- **items:** TLS 1.3 on every connection
- Ed25519 device identity keypair
- SHA-256 witness chain — every write signed
- seccomp-bpf sandbox, measured boot
- **cat:** Connectivity
- **items:** USB plug-and-play (Mac, Windows, Linux)
- Wi-Fi 802.11 b/g/n + Bluetooth 4.2
- mDNS auto-discovery (cognitum.local)
- Browser dashboard for live monitoring
- **cat:** Software
- **items:** Full Cognitum Agentic OS
- 63+ REST API endpoints
- 12 MCP tools built in
- 100% Rust — 3 MB binary, <2s cold boot
- **cat:** Power & Design
- **items:** <1.5W — runs from any USB port
- No fan, no external power
- 0–50°C operating temperature
- 10g weight (board only)
- order
- Buy a Seed — $
- specs
- api
- Your API Keys
- API keys are automatically generated with your Seed order
- Loading your API keys...
- Signed in as staff — generate a key without an order.
- Generate API key
- **meta:** ${a.name} · ${a.createdAt?new Date(a.createdAt).toLocaleDateString():"—"}
- Disabled
- Active
- **meta:** Order #${a.id.slice(0,8)} · ${a.createdAt instanceof Date?a.createdAt.toLocaleDateString():"—"}
- Disabled
- cancelled
- Revoked
- **Revoked:** Active
- No keys yet — use
- Generate API key
- above.
- No API keys found
- API keys are generated automatically when your order is confirmed.
- order
- Order a Seed to Get Started
- Sign in to view your API keys
- Sign In with Google
- SDK Quick Start
- Install the SDK for your language
**cmd:**

```
npm install @cognitum-one/sdk
```

**cmd:**

```
pip install cognitum-sdk
```

**cmd:**

```
cargo add cognitum-one
```

- **title:** Copy ${t.lang} install command
- Usage Example
**children:**

```
import { SeedClient } from '@cognitum-one/sdk/seed';

const client = new SeedClient({
  endpoints: 'https://cognitum.local:8443',
  tls: { insecure: true }, // dev-only
});

// Read device status
const status = await client.status();

// Semantic search over the local vector store
const result = await client.store.query({
  vector: embedding,
  top_k: 5,
});
```

- Full API Documentation
- OpenAPI 3.1 spec with all endpoints
- https://api.cognitum.one/v1/openapi
- _blank
- View Spec
- order
- Buy a Seed — $
- api
- Frequently Asked Questions
- **q:** What is Cognitum Seed?
- **a:** Cognitum Seed is a credit-card-sized device that runs the full Cognitum Agentic OS. Plug it into any USB port and you get 100K+ vector storage, <30ms similarity search, Ed25519 tamper-proof security, 63+ API endpoints, and 12 MCP tools — no cloud, no subscriptions.
- **q:** Is my purchase refundable?
- **a:** Cognitum Seed comes with a 30-day money-back guarantee. Contact support@cognitum.one to request a refund.
- **q:** How does it work?
- **a:** Plug the Seed into any USB port. It appears as a network adapter and flash drive. Open your browser to the built-in dashboard and start using vector search, the REST API, or MCP tools immediately. No drivers, no install, no accounts needed.
- **q:** When will the v0 Appliance be available?
- **a:** Seed owners get first access to the v0 Appliance — you'll be at the front of the line for the v0 Appliance and all future software releases. We'll email you with manufacturing milestones as we hit them; exact dates are announced when production timelines are confirmed.
- **q:** Can I order more than one Seed?
- **a:** Yes. Each order requires a separate purchase. Sign in and complete the order form again for additional units.
- **q:** How do I check my order status?
- **a:** Use the 'Check Status' tab on this page and enter the email address you used when ordering. You can also check your Stripe receipt for payment confirmation.
- Start Building with
- Cognitum
- Today
- Cognitum Seed for
- Agentic OS, developer tools, and priority access to upcoming hardware.
- order
- Buy a Seed — $
- **to:** /os
- Learn About Agentic OS


## Appendix E — /thank-you/seed (post-purchase page)

Source: https://cognitum.one/thank-you/seed

> Verbatim strings extracted from the page's JavaScript chunk (`ThankYouSeedPage-CuSBpVl0.js, ThankYouScaffold-Csc28N66.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `ThankYouSeedPage-CuSBpVl0.js`:_

- **label:** Paid
- **label:** Assembled
- **label:** Shipped
- **label:** Activated
- shipped
- delivered
- **sku:** seed
- **successPresentation:** immediate
- **pageTitle:** Thanks — your Cognitum Seed is reserved | Cognitum.One
- **pageDescription:** Your Cognitum Seed is reserved. Ships in about 2 weeks. Here's what to do while you wait.
- Thank you. Your Seed is reserved.
- We'll send updates to your confirmation email. Your Seed typically ships
- about 2 weeks
- from today.
- Your API key is ready
- We sent the full key in your confirmation email. Save it somewhere safe. For your security we only expose its prefix here and cannot recover the full key from this reusable link.
- Base URL:
- https://api.cognitum.one
- While you wait
- Start exploring the software stack your Seed will run.
- **href:** /ruview
- Try RuView in your browser →
- Camera-free Wi-Fi sensing demo, runs locally in the browser.
- **href:** /sdks
- Read the SDK docs →
- Python, JavaScript, Rust — start writing against the API with your key.
- **href:** /seed
- Review what your Seed can do →
- Long-form product page — features, specs, the why.

_From bundle chunk `ThankYouScaffold-Csc28N66.js`:_

- https://cognitum.one/cf
- animated
- This link is missing an order ID or access token.
- ${y}/getReservationPublic?order=${encodeURIComponent(m)}&t=${encodeURIComponent(x)}
- Lookup failed (HTTP ${r.status})
- **message:** Lookup failed
- secondary
- ${y}/linkGoogleAccount
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${r}
- Link failed
- Link Google account failed:
- secondary
- a[href]
- href
- /ruview
- **/ruview:** try_ruview
- /sdks
- **/sdks:** read_sdk_docs
- /seed
- **/seed:** review_seed
- /appliance
- **/appliance:** read_architecture
- /ruvector
- **/ruvector:** preview_ruvector
- a[href]
- resource_${Math.max(1,U.indexOf(r)+1)}
- **content:** noindex,nofollow
- **talkToExpertHref:** /#talk-to-expert
- Looking up your order…
- We couldn't load this order
- Try the link from your confirmation email, or reach out to orders@cognitum.one.
- **to:** /order
- Back to checkout
- immediate
- Order details
- Order ID
- Amount paid
- .00
- Status
- Quantity
- Ships to
- Link a Google account?
- Optional — when your
- v0
- Appliance
- **Appliance:** Seed
- ships, you'll need a Google account to activate it. Linking now saves a step later.
- Linking…
- **Linking…:** Link Google
- Not now
- Google account linked. We'll use it for device activation.
- **href:** mailto:orders@cognitum.one
- support
- Email orders@cognitum.one


## Appendix F — "Seed RAG demo" search corpus embedded in the site

Source: https://cognitum.one/ (component SeedRagDemo)

> Verbatim strings extracted from the page's JavaScript chunk (`SeedRagDemo-4LV6bc4n.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **category:** use-case
- **title:** Warehouse presence sensing
- **snippet:** Detect forklifts, pickers, and pallets across a warehouse floor using Wi-Fi CSI — no cameras, no privacy issues.
- **link:** /seed#warehouse
- **category:** use-case
- **title:** Retail foot-traffic analytics
- **snippet:** Count visitors, measure dwell time per aisle, and learn shopper patterns locally — no images leave the device.
- **link:** /seed#retail
- **category:** use-case
- **title:** Factory vibration anomaly detection
- **snippet:** Plug into any USB-equipped machine, learn its normal signature in minutes, alert on drift before failure.
- **link:** /seed#factory
- **category:** use-case
- **title:** Smart-home gesture recognition
- **snippet:** Wi-Fi sensing detects gestures and presence through walls — turn lights on, raise alarms, no cameras.
- **link:** /seed#smart-home
- **category:** use-case
- **title:** In-store kiosk engagement
- **snippet:** Detect which product the shopper is looking at and personalize the kiosk content — fully offline.
- **link:** /seed#kiosk
- **category:** use-case
- **title:** Indoor air-quality monitoring
- **snippet:** Plug Seed into a CO₂ / VOC sensor over USB, it learns the room's baseline, alerts on excursions.
- **link:** /seed#air
- **category:** use-case
- **title:** Agricultural soil & micro-climate
- **snippet:** Daisy-chain ESP32 soil probes to a Seed gateway — it learns crop-specific patterns over the season.
- **link:** /seed#agriculture
- **category:** use-case
- **title:** Fleet vehicle telemetry
- **snippet:** Plug into the OBD-II port, learn driver behavior + engine signature offline, sync when in range.
- **link:** /seed#fleet
- **category:** use-case
- **title:** Elder-care presence & fall detection
- **snippet:** Wi-Fi sensing detects falls and inactivity at home without wearables or cameras — privacy by design.
- **link:** /seed#eldercare
- **category:** use-case
- **title:** Office occupancy & room booking
- **snippet:** Real-time room occupancy without cameras, integrates with calendar systems to free up no-show rooms.
- **link:** /seed#office
- **category:** use-case
- **title:** Conference & venue flow
- **snippet:** Track foot-traffic flow between booths and sessions, on-device — no badge tracking required.
- **link:** /seed#venue
- **category:** use-case
- **title:** Cold-chain monitoring
- **snippet:** Plug into refrigeration sensors, learn the unit's thermal cycle, alert before food spoils.
- **link:** /seed#coldchain
- **category:** use-case
- **title:** Construction-site safety
- **snippet:** Detect workers near heavy equipment via Wi-Fi sensing, audible alert when proximity is unsafe.
- **link:** /seed#construction
- **category:** use-case
- **title:** Edge RFID processing
- **snippet:** Process RFID reads at the edge — Seed learns inventory patterns and only syncs anomalies upstream.
- **link:** /seed#rfid
- **category:** use-case
- **title:** Pet monitoring at home
- **snippet:** Detect pet activity, location, and behavior changes via Wi-Fi sensing — no cameras needed.
- **link:** /seed#pets
- **category:** use-case
- **title:** Gym equipment usage
- **snippet:** Per-machine usage stats from a single Seed gateway, no per-machine retrofit needed.
- **link:** /seed#gym
- **category:** use-case
- **title:** HVAC right-sizing
- **snippet:** Learn occupancy patterns per zone, drive HVAC schedules from real usage instead of static timers.
- **link:** /seed#hvac
- **category:** use-case
- **title:** Museum & exhibit analytics
- **snippet:** Anonymous dwell-time per exhibit, no cameras, fully GDPR-compliant.
- **link:** /seed#museum
- **category:** use-case
- **title:** Classroom engagement
- **snippet:** Attendance + engagement signals from Wi-Fi sensing, no student data ever uploaded.
- **link:** /seed#classroom
- **category:** use-case
- **title:** Parking-lot occupancy
- **snippet:** Per-stall occupancy without per-stall hardware — one Seed gateway covers a small lot.
- **link:** /seed#parking
- **category:** use-case
- **title:** Pharma-lab equipment audit
- **snippet:** Plug Seed into instrument USB ports, immutable witness log of every reading — Ed25519 signed.
- **link:** /seed#pharma
- **category:** use-case
- **title:** Restaurant table turnover
- **snippet:** Live table-turn time and host-stand wait predictions, all locally.
- **link:** /seed#restaurant
- **category:** use-case
- **title:** Hotel housekeeping efficiency
- **snippet:** Per-room occupancy signals route housekeeping in real time — no key-card-based hacks.
- **link:** /seed#hotel
- **category:** use-case
- **title:** Building energy audit
- **snippet:** Plug Seed into a sub-meter, learn baseline consumption, surface peak-demand offenders.
- **link:** /seed#energy
- **category:** spec
- **title:** 100K+ vector memories
- **snippet:** Each Seed indexes over 100,000 64-dim vectors locally — enough to remember a year of warehouse activity.
- **category:** spec
- **title:** Sub-30ms vector search
- **snippet:** HNSW-indexed nearest-neighbor search returns the top-K matches in under 30 milliseconds.
- **category:** spec
- **title:** Plug-and-play USB
- **snippet:** No installer, no drivers. Plug Seed into any USB-A port and it boots its own Agentic OS.
- **category:** spec
- **title:** RuView Wi-Fi sensing
- **snippet:** Camera-free presence and pose sensing — Seed runs the RuView model on the device, no cloud roundtrip.
- **link:** /security
- **category:** spec
- **title:** ESP32 fleet pairing
- **snippet:** Pair a swarm of low-cost ESP32 devices with one Seed gateway — they federate sensing and inherit security.
- **category:** spec
- **title:** Ed25519 tamper-proof security
- **snippet:** Every reading and every OTA update is Ed25519-signed. Tampered devices fail signature verification at boot.
- **link:** /security
- **category:** spec
- **title:** No cloud required
- **snippet:** Seed runs the full Agentic OS, vector DB, and inference locally. Internet is optional for sync only.
- **category:** spec
- **title:** MCP server built-in
- **snippet:** Every Seed exposes a Model Context Protocol server — point Claude, Cursor, or any MCP client at it.
- **link:** /mcp-tools
- **category:** spec
- **title:** 63+ API endpoints
- **snippet:** Full REST + GraphQL + MCP surface for memory, agents, sensing, security, and OTA — all local.
- **link:** /api
- **category:** spec
- **title:** Agentic OS
- **snippet:** The Seed runs Cognitum Agentic OS — agents, memory, sensing, and security in one image.
- **link:** /agentic-os
- **category:** spec
- **title:** Under 1.5W idle
- **snippet:** Event-driven runtime — milliwatt idle, ramps to <1.5W under load. Bus-powered over USB.
- **category:** spec
- **title:** Fully offline operation
- **snippet:** Vector memory, agent reasoning, sensing — all on-device. No internet required to use the product.
- **category:** spec
- **title:** Signed OTA updates for life
- **snippet:** Free over-the-air updates, signed and verifiable. Founding Members get OTA for the life of the device.
- **category:** spec
- **title:** CES Innovation Awards honoree
- **snippet:** Cognitum is a CES 2026 Innovation Awards honoree for AI on-device computing.
- **category:** spec
- **title:** Witnessed memory log
- **snippet:** Every learning event is signed and chained — an immutable witness log auditors can verify.
- **category:** spec
- **title:** Credit-card-sized hardware
- **snippet:** Seed fits in a wallet. Anodized aluminum case, USB-A connector, status LED, recessed reset.
- **category:** sdk
- **title:** Python SDK
- **snippet:** pip install cognitum-sdk — first-class Python SDK with async support and type stubs.
- **link:** /sdks/python
- **category:** sdk
- **title:** Node / TypeScript SDK
- **snippet:** npm i @cognitum/sdk — first-class TypeScript types, Promise-based, works in Bun and Deno.
- **link:** /sdks/javascript
- **category:** sdk
- **title:** Rust SDK
- **snippet:** cargo add cognitum — async Rust SDK with zero-copy bindings to the Seed's native runtime.
- **link:** /sdks/rust
- **category:** sdk
- **title:** Claude Code integration
- **snippet:** Cognitum is a first-class MCP server in Claude Code — one command to connect your Seed.
- **link:** /sdks/claude-code
- **category:** how-it-works
- **title:** How the Seed learns
- **snippet:** Each sensor reading becomes a 64-dim vector, indexed in HNSW. The Seed clusters and predicts on-device.
- **category:** how-it-works
- **title:** No training step
- **snippet:** Seed adapts continuously — there's no separate train/deploy cycle. The first reading is also the first inference.
- **category:** how-it-works
- **title:** Wi-Fi CSI sensing
- **snippet:** Seed reads Wi-Fi Channel State Information to detect motion and pose without cameras.
- **category:** how-it-works
- **title:** Powered over USB
- **snippet:** Standard 5V USB power — works with any USB-A port, hub, or wall adapter.
- **category:** how-it-works
- **title:** Firmware lifecycle
- **snippet:** Signed firmware bundles delivered over OTA — Seed verifies signature, A/B partitions, atomic rollback.
- **category:** how-it-works
- **title:** Pair an ESP32 to a Seed
- **snippet:** Press-and-hold the pair button on each, scan the QR — they share a derived key, no manual setup.
- **category:** how-it-works
- **title:** Where your data lives
- **snippet:** On the Seed. Optionally synced to your own storage. Cognitum never has access to your sensor data.
- **category:** how-it-works
- **title:** Plug Seed into Claude
- **snippet:** Add the Seed's MCP URL to Claude Code — every memory becomes addressable from your chat.
- **link:** /mcp-tools
- **category:** how-it-works
- **title:** API keys
- **snippet:** Each Seed issues its own API keys — SHA-256 hashed, scoped, revocable from the device.
- **link:** /developers
- **category:** how-it-works
- **title:** Developer portal
- **snippet:** Live API explorer, SDK docs, code samples, and a sandbox Seed you can call without buying hardware.
- **link:** /developers
- **category:** how-it-works
- **title:** Public API surface
- **snippet:** Full REST + JSON-RPC surface, OpenAPI 3.1 spec published, MCP-compatible.
- **link:** /api
- **category:** how-it-works
- **title:** Getting started in 60 seconds
- **snippet:** Plug in. Open the developer portal. Run a 3-line example. Done.
- **category:** shopping
- **title:** Founding-Member price — $257
- **snippet:** Founding Members pay $257. After launch the price returns to $399. Same hardware, same software.
- **category:** shopping
- **title:** Shipping & launch order
- **snippet:** All Founding-Member orders ship in launch order — confirmed orders ship to 40+ countries as units complete the first production run.
- **category:** shopping
- **snippet:** Try a Seed for 30 days. Send it back for any reason and we refund the full purchase price.
- **category:** shopping
- **title:** 2-year hardware warranty
- **snippet:** Defects covered for 24 months from delivery. Free repair or replacement.
- **category:** shopping
- **title:** Countries we ship to
- **snippet:** Canada, US, UK, all EU member states, Australia, NZ, India, Japan, Korea, Singapore, HK, Taiwan, Israel, Mexico — and more.
- **category:** shopping
- **title:** Order more than one
- **snippet:** You can reserve up to 10 Seeds per order. For fleet orders (100+), contact us via the order page.
- **category:** shopping
- **title:** Stripe-secured checkout
- **snippet:** Checkout runs on Stripe — your card never touches our servers. PCI-compliant by design.
- **category:** shopping
- **title:** Free OTA updates for life
- **snippet:** Founding Members get every software update over the air, free, for the life of the device.
- use-case
- **use-case:** Use case
- **spec:** Spec
- **sdk:** SDK
- how-it-works
- **how-it-works:** How it works
- **shopping:** Shopping
- use-case
- how-it-works
- **category:** Healthcare
- **query:** elderly fall detection
- **category:** Industrial
- **query:** factory vibration anomaly
- **category:** Agentic
- **query:** plug seed into claude
- **category:** Healthcare
- **query:** hospital room occupancy
- **category:** Industrial
- **query:** warehouse forklift tracking
- **category:** Smart Home
- **query:** smart-home gesture recognition
- **category:** Agentic
- **query:** agent memory at the edge
- **category:** Retail
- **query:** retail foot-traffic analytics
- **category:** Industrial
- **query:** cold-chain monitoring
- **category:** Healthcare
- **query:** pharma equipment audit
- **category:** Agriculture
- **query:** agricultural soil sensing
- **category:** Agentic
- **query:** mcp server local
- Healthcare
- Industrial
- Agentic
- Smart Home
- Retail
- Agriculture
- loading
- typing
- unsupported
- **reason:** wasm_unavailable
- unsupported
- ${i.title} ${i.snippet}
- ready
- [SeedRagDemo] warmup failed:
- **reason:** init_error
- unsupported
- ready
- typing
- holding
- gap
- typing
- ready
- unsupported
- Live demo unavailable in this browser — showing featured Seed capabilities instead.
- Try the search your Seed runs on-device
- ready
- ms
- vectors · scales to 100K+
- ready
- Ready ·
- vectors · scales to 100K+
- Warming up the model…
- Try:
- ready
- loading
- Warming up…
- ready
- Start typing to search 64 curated Seed entries — same engine, same speed, running entirely in this tab. No data leaves your browser.
- ready
- No close match — try a different phrase (e.g. "Wi-Fi sensing", "shipping").
- ready
- match
- Running entirely in your browser — no data leaves this device. Powered by
- ruvector


## Appendix G — Cognitum Seed User Guide (device guide, static mirror) — full text

Source: https://seed.cognitum.one/guide

> This is the guide the device itself serves at `http://169.254.42.1/guide`; seed.cognitum.one hosts a static copy ("static demo mirror"). Interactive widgets show `—` / `…` because the mirror has no backend. A slightly older copy is at https://storage.googleapis.com/cognitum-apps/guide.html (same text minus the Framework section).

Cognitum Seed - User Guide

 Cognitum Seed — User Guide

 [Framework](/framework) [Cog Store](/store) [API Explorer](/)
<input name=searchBox placeholder='Search guide...' value=None>
Pair  Not connected
<input name=baseInput placeholder='192.168.1.x:8443' value=None>
Connect

Getting Started
 [Welcome](#welcome) [Quick Start](#quickstart) [Connect](#connect) [Pairing](#pairing) [Framework (Build Your Own)](/framework) [Cog Store (88 Apps)](/store) [Framework Overview](#framework-overview)
Core Concepts
 [RVF Format](#rvf) [Vector Store](#vectors) [Witness Chain](#witness) [Custody & Signing](#custody)
Subsystems
 [MCP Proxy](#mcp) [Sensors](#sensors) [Thermal Governor](#thermal) [Temporal Coherence](#temporal) [Cognitive Container](#cognitive) [Import / Export](#import-export)
How-To Guides
 [Ingest Vectors](#howto-ingest) [Change Dimension](#howto-dimension) [Add Real Sensors](#howto-sensors) [Configure Reflex Rules](#howto-reflex) [Silicon Characterize](#howto-characterize) [Export & Backup](#howto-backup)
API Reference
 [Core (30)](#api-core) [Store v2 (9)](#api-store) [Sensor (17)](#api-sensor) [Thermal (13)](#api-thermal) [Coherence (5)](#api-coherence) [Cognitive (7)](#api-cognitive) [Import/Export (3)](#api-import) [Security (5)](#api-security) [Sync & Swarm (10)](#api-sync) [MCP Proxy (12)](#api-mcp) [Other (2)](#api-other)
Tools
 [File Transfer](#tools-transfer) [Store Operations](#tools-store) [Configuration](#tools-config) [Device Management](#tools-device)
Administration
 [Hardware](#hardware) [Security](#security) [File Transfer](#file-transfer) [WiFi Setup](#wifi-setup) [Network Overview](#network-overview) [Updates](#updates) [Troubleshooting](#troubleshoot)

#### Welcome

Cognitum Seed is a portable edge intelligence appliance. It provides an on-device vector store in RVF binary format, real-time sensor processing with drift detection, thermal-aware DVFS management, cryptographic custody with Ed25519 signing, and a cognitive container for spectral graph analysis — all accessible through 90 HTTPS API endpoints with per-client bearer token authentication.

—

##### Live Vectors

In the RVF store

—

##### Epoch

Witness chain entries

—

##### Uptime

Since last boot

—

##### Temperature

SoC thermal zone

###### Live Device Status

Device ID—

Dimension—

Store Size—

Paired—

Frequency—

Coherence—

Drift—

Thermal Zone—

#### Framework

The seed exposes its capabilities as a browser-addressable MCP surface and a curated Cog Store. You build your own applications on top using Claude or Claude Code — the seed itself stays focused on the substrate.

Open the [Framework page](/framework) for the live identity card, MCP connection helper, ESP32 firmware download, mesh + OTA status, and embedded WASM persistence (rvlite + rulake) demos.

##### What's there

- Identity — this seed's `device_id`, firmware version, paired flag, public key. Apps should partition client-side state by `device_id`.

- MCP connection — copy the URL (`POST /mcp`) into your Claude / Claude Code session via `claude mcp add`. The Test connection button issues a `tools/list` and reports the count of cog and framework tools.

- Claude Code plugin (`@cognitum/cog-dev`) — slash commands, skills, and subagents for the cog dev/test/deploy/ops loop. Scaffold lives at `tools/cog-dev-plugin/` in the seed repo.

- ESP32 firmware — current Cognitum-pinned distribution URL (also reachable from the Cog Store wizard).

- Mesh + OTA status — auto-mesh state, peer count, password set; firmware slot, version, boot count.

- Persistence (WASM) — rvlite (SQL/SPARQL/Cypher vector DB, IndexedDB-backed) and rulake (exact brute-force kNN + SHAKE-256 bundle witnesses). Both served from `/static/wasm/`; user-built UIs `import` them directly.

- Settings — default sensor source for new cogs, pairing window, auto-update flag. Persisted via `GET/PUT /api/v1/framework/settings`.

##### MCP tool families on the seed

- `seed.cogs.*` — `list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall` (Public reads; Paired writes)

- `seed.framework.*` — `identity`, `firmware_status`, `mesh_status`, `esp32_flash_url` (Public)

- `seed.sensor.snapshot`, `seed.sensor.config` — sensor stream + pipeline config (Paired)

- `seed.rvf.query` — kNN over the on-device RVF store (Paired)

##### Resources (`cognitum://` URI scheme)

- `cognitum://registry` — full 88-cog catalog

- `cognitum://identity` — device UUID, key, paired flag

- `cognitum://sensor/stream/snapshot` — latest sensor frame

- `cognitum://rvf/witness/head` — current witness chain head + length

- `cognitum://firmware/esp32/latest` — ESP32 firmware metadata + URL

- `cognitum://cogs/{id}/manifest` and `cognitum://cogs/{id}/logs/recent` — per-cog manifest and recent logs

##### Quick connect

```
npx -y @cognitum/cog-dev mcp connect --seed http://169.254.42.1
# or, with auto-discovery (USB / mDNS / configured WiFi):
npx -y @cognitum/cog-dev mcp connect --auto-discover
```

Wraps `claude mcp add` with seed auto-discovery and bundled MCP transport. Or open [/framework](/framework) and click Test connection — the page issues a real `tools/list` against this seed and shows the count.

#### Quick Start

Get up and running with your Cognitum Seed.

- Plug in via USB data port (not the power port). Three interfaces appear: a `COGNITUM` USB drive, a USB Ethernet adapter, and mDNS at `cognitum.local`.

- Open the guide at `http://169.254.42.1/guide` (HTTP — works immediately on first boot).

- Pair your client to unlock write endpoints. Go to the [Pairing](#pairing) section and click “Pair”. This issues a bearer token and saves it to your browser.

- Connect WiFi — enter your SSID and password in the [WiFi Setup](#wifi) section. Once connected, the seed automatically provisions a CA-signed TLS certificate (~2 minutes).

- Install the trust certificate (one-time per computer). Open the `COGNITUM` USB drive → `trust/` folder → run the installer for your OS:

- Windows: double-click `install-trust.bat`

- macOS: double-click `install-trust.command`

- Linux: `bash install-trust.sh`

- Reboot the seed (unplug/replug USB). HTTPS is now active — open `https://169.254.42.1:8443/guide` with no browser warnings.

- Ingest sample data to test the store. Click POST `/api/v1/demo/ingest-sample` — this adds 100 random 8-dim vectors. Then try a k-NN query with POST `/api/v1/store/query`.

- Explore endpoints — 100+ endpoints cover vectors, sensors, thermal governor, temporal coherence, cognitive container, custody, and more. Read endpoints work without authentication; write endpoints require a bearer token.

 Try it — Ingest 100 sample vectors
Run

```
curl -sk -X POST https://169.254.42.1:8443/api/v1/demo/ingest-sample
```

Click "Run" to ingest 100 sample vectors...

#### Connect to Your Seed

The Seed provides three connection methods. USB is primary (no network config required); WiFi is secondary for wireless access.

##### USB Connection (recommended)

Plug the Seed into your computer via the USB data port (not the power-only port). Three interfaces appear:

| Interface | What You See | Use |
|---|---|---|
| USB Drive | `COGNITUM` FAT32 drive | This guide + launchers |
| USB Ethernet | Network adapter (RNDIS / ECM) | API, SSH, SFTP at `169.254.42.1` |
| mDNS | `cognitum.local` | Friendly hostname for SSH and API |

 Try it — Check device status
Run

```
curl -sk https://169.254.42.1:8443/api/v1/status
```

Click "Run" to test connectivity...

##### SSH Access

```
# Via USB
ssh genesis@169.254.42.1

# Via mDNS
ssh genesis@cognitum.local

# Via WiFi (if configured)
ssh genesis@192.168.1.x
```

##### Cross-Platform Compatibility

| OS | USB Ethernet | USB Drive | mDNS |
|---|---|---|---|
| Windows 10/11 | RNDIS (built-in) | Auto-detected | Built-in |
| macOS | CDC-ECM (built-in) | Auto-detected | Bonjour |
| Linux | CDC-ECM (built-in) | Auto-detected | avahi-daemon |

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

#### RVF Binary Format

The Seed stores all vectors in RVF (RuVector Format), a compact append-only binary format designed for embedded devices. RVF files are binary-compatible with the parent `ruvector` workspace — you can generate `.rvf` files on your workstation and import them into the Seed, or export the Seed's store for analysis on your computer.

##### File Structure

An RVF file is a sequential log of entries. Each entry has a fixed-size header followed by variable-length data:

| Field | Size | Description |
|---|---|---|
| Entry type | 1 byte | `0x01` = vector, `0x02` = delete, `0x03` = witness, `0x04` = metadata-only |
| Vector ID | 8 bytes | u64, content-addressed via SHA-256 truncation |
| Dimension | 2 bytes | u16, number of f32 components (e.g. 8) |
| Vector data | dim * 4 bytes | f32 components in little-endian |
| Metadata | variable | Optional key-value pairs (field_id + typed value) |

##### Key Properties

- Append-only — deletions are tombstones, not erasures. The file grows monotonically until compaction.

- Content-addressed IDs — vector IDs are derived from SHA-256 of the vector data (truncated to u64). Duplicate vectors get the same ID automatically.

- Witness entries — every write appends a witness entry with a SHA-256 hash linking to the previous entry, forming a tamper-evident chain.

- Compaction — `POST /api/v1/store/compact` rewrites the file excluding deleted vectors, reclaiming disk space.

- Pre-computed norms — L2 norms are cached per vector to accelerate cosine similarity queries (dot product + 1 division instead of 2 square roots per candidate).

##### Storage Budget

| Vectors | Dimension | File Size | RSS Memory |
|---|---|---|---|
| 1,000 | 8 | ~40 KB | ~3 MB |
| 20,000 | 8 | ~700 KB | ~7.5 MB |
| 100,000 | 8 | ~3.5 MB | ~35 MB |
| 20,000 | 128 | ~10 MB | ~50 MB |

The Seed has 512 MB RAM. Keep total vectors * dimension * 4 bytes under ~100 MB to leave room for the sensor pipeline, kNN graph, and cognitive container.

#### Vector Store

The store holds vectors in RVF format with content-addressed IDs. It supports k-nearest-neighbor queries using cosine similarity, batch ingest with deduplication, soft-delete with compaction, and a kNN graph for structural analysis.

###### Query

85 ms

k=10, 20k vectors on Pi (TLS)

###### Ingest

84 ms

100 vectors per batch

###### Startup

<1 s

20k vector replay from disk

##### k-NN Query

Query returns the `k` most similar vectors by cosine similarity. Uses a BinaryHeap with O(n log k) complexity and early distance pruning. Supports multiple distance metrics via the `metric` field: `cosine` (default), `l2`, or `dot`.

 Try it — k-NN query
Query

```
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -H 'Content-Type: application/json' \
  -d '{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5}'

# With metadata filter and metric
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/query \
  -d '{"vector":[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8],"k":5,"metric":"l2","filter":{"field_id":0,"op":"eq","value":"sensor"}}'
```

Click "Query" to search...

##### kNN Graph

The optimizer loop rebuilds a k=16 nearest-neighbor graph every 10 seconds (when changes are detected). The graph drives boundary analysis (Stoer-Wagner min-cut) which produces a fragility score from 0.0 (solid) to 1.0 (fragile). Fragility directly controls the thermal governor's demand level.

 Try it — Boundary analysis
Get

Click "Get" to fetch boundary report...

#### Witness Chain

Every write operation (ingest, delete, compact) appends a tamper-evident entry to the witness chain. Each entry contains a SHA-256 hash that links to the previous entry, forming a cryptographic audit trail. If any historical entry is modified, the chain verification fails at the tampered link.

##### What Gets Witnessed

| Operation | Witness Entry Contains |
|---|---|
| Ingest | Vector IDs added, epoch, timestamp |
| Delete | Vector IDs removed, epoch |
| Compact | Bytes reclaimed, vectors surviving |
| Manual witness | Custom event string |

 Try it — Verify chain integrity
Verify

```
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
```

Click "Verify" to check chain integrity...

#### Custody & Ed25519 Signing

Each Seed has a unique Ed25519 keypair derived from its device ID. The private key never leaves the device. You can sign arbitrary data and verify signatures, enabling cryptographic proof that data originated from a specific Seed.

##### Signing Workflow

- Sign data with `POST /api/v1/custody/sign` — returns hex-encoded Ed25519 signature + public key.

- Verify with `POST /api/v1/custody/verify` — pass the data, signature, and optionally a public key. Uses the device's own key if omitted.

- Attestation with `GET /api/v1/custody/attestation` — returns a signed attestation proving the device booted with its identity, including epoch, vector count, and witness head.

 Try it — Sign and verify
Sign

```
curl -sk -X POST https://169.254.42.1:8443/api/v1/custody/sign \
  -H 'Content-Type: application/json' -d '{"data":"hello world"}'
```

Click "Sign" to sign data...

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

#### Sensor Subsystem (ADR-041)

The sensor loop samples 6 channels at 10 Hz, producing 45-dimensional embeddings. The pipeline flows: raw samples → sliding window → feature extraction (5 stats per channel + pairwise cross-correlations) → HD gate (1024-bit hyperdimensional hash for anomaly screening) → drift detection (Page-Hinkley + ADWIN + Reservoir ESN) → reflex arc (sensor-to-actuator rules).

##### Embedding Dimensions

For C channels, the embedding has 5C + C*(C-1)/2 dimensions:

| Component | Count (6 channels) | Description |
|---|---|---|
| Mean | 6 | Average value per channel |
| Std Dev | 6 | Variability per channel |
| Min | 6 | Minimum in window |
| Max | 6 | Maximum in window |
| Slope | 6 | Trend direction per channel |
| Cross-correlations | 15 | All C*(C-1)/2 pairwise correlations |
| Total | 45 \| |  |

##### Drift Detection

Three independent detectors run simultaneously. An alarm fires when any detector triggers:

| Detector | What It Detects | Speed |
|---|---|---|
| Page-Hinkley | Mean shift (gradual) | Slow, stable |
| ADWIN | Distribution change | Adaptive window |
| Reservoir ESN | Nonlinear drift (64 neurons) | Fast, sensitive |

 Try it — Live sensor readings
Get

Click "Get" to fetch sensor readings...

##### Available Drivers

| Driver | Channels | Interface | Notes |
|---|---|---|---|
| `synthetic` | 6 virtual | Software | Default, always available, sine + noise |
| `bme280` | Temp, humidity, pressure | I2C (0x76/0x77) | Requires physical sensor on GPIO 2/3 |
| `i2c_adc` | 4 analog | I2C | ADS1115 or similar ADC |
| `spi_adc` | 8 analog | SPI | MCP3008 or similar |
| `gpio_digital` | N digital pins | GPIO | Reed switch, button, PIR |
| `uart_coprocessor` | Variable | UART | External MCU forwarding data |

#### Thermal Governor (ADR-043)

A 1 Hz DVFS governor manages CPU frequency across 4 steps based on SoC temperature, workload demand, and per-chip silicon characterization. The governor runs a 5-step decision pipeline every tick:

- Firmware veto — check for hardware throttle flags

- Thermal ceiling — cap frequency based on temperature zone

- Predictive preemption — if temperature derivative is rising fast, step down early

- Demand target — set frequency based on workload (fragility score, query rate)

- Turbo management — burst scheduler with cooldown

##### Thermal Zones

| Zone | Range | Governor Action |
|---|---|---|
| Cool | < 55°C | Normal operation, all frequencies allowed |
| Warm | 55–70°C | Caution, step down if temperature rising fast |
| Hot | 70–78°C | Capped at stock (1000 MHz), no boost |
| Critical | ≥ 78°C | Emergency drop to 600 MHz |

Zones use 3°C hysteresis to prevent oscillation at boundaries.

##### Frequency Steps

| Step | Frequency | Demand Level |
|---|---|---|
| 0 | 600 MHz | Idle — no active queries or ingestion |
| 1 | 1000 MHz | Background — optimizer running, light load |
| 2 | 1200 MHz | Boost — active queries or boundary analysis |
| 3 | 1300 MHz | TurboBurst — time-limited, kNN rebuild or characterization |

 Try it — Thermal state
Get

Click "Get" to read thermal...

#### Temporal Coherence (ADR-042)

Temporal coherence tracks the structural stability of the vector store over time. Every 10 seconds, the optimizer collects a time slice — a snapshot of the kNN graph's similarity structure. Coherence is computed by comparing adjacent slices: a score of 1.0 means the structure is perfectly stable; 0.0 means complete restructuring between slices.

##### Phase Boundaries

A phase boundary marks a structural regime change — the point where the vector store's topology shifted significantly (e.g., a burst of new data changed cluster structure). Boundaries must persist across N consecutive recomputes to be reported, preventing false positives from transient noise.

##### Interpreting Scores

| Score Range | Meaning |
|---|---|
| 0.95 – 1.00 | Highly stable — no structural changes |
| 0.80 – 0.95 | Normal operation — minor drift from new data |
| 0.50 – 0.80 | Active restructuring — significant data changes |
| < 0.50 | Major regime change — topology has fundamentally shifted |

 Try it — Coherence profile
Get

Click "Get" to fetch profile...

#### Cognitive Container

The cognitive container runs spectral graph analysis on the kNN graph every 30 seconds. Each tick computes a Spectral Coherence Score (SCS) — a measure of graph connectivity via eigenvalue analysis. It accumulates evidence over time and appends tamper-evident receipts to a secondary witness chain independent of the RVF store's chain.

##### Dual Witness Chains

|  | RVF Store Chain | Cognitive Chain |
|---|---|---|
| Hash | SHA-256 (XOR/add) | SipHash-2-4 |
| Trigger | Every write operation | Every 30s cognitive tick |
| Contents | Vector IDs, epoch | SCS score, evidence, graph edges |
| Bridge | Sentinel metadata entries cross-reference receipt hashes between chains |  |

##### Memory Budget

The container uses a 512 KB memory slab (reduced from the default 4 MB for the Seed's 512 MB RAM). Max retained receipts: 1000. Both are configurable via `PUT /api/v1/cognitive/config`.

 Try it — Cognitive status
Get

Click "Get" to fetch cognitive status...

#### Import / Export

Import `.rvf` files from the filesystem (placed via SCP or USB) or export the current store. Import validates dimension match (rejects with 409 on mismatch) and deduplicates by content hash. The Seed's 64 KB HTTP body limit means large files must be placed on the filesystem first, then imported by path.

 Try it — Supported formats
Get

Click "Get" to check formats...

#### How-To: Ingest Vectors

Ingest vectors via the JSON API or by importing `.rvf` files.

##### API Ingest (small batches)

Send vectors as `[id, [f32...]]` pairs. The array length must match the store dimension (default 8). IDs are u64; use 0 for auto-generated content-hash IDs.

```
# Single vector
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -H 'Content-Type: application/json' \
  -d '{"vectors":[[1,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]]]}'

# Batch of 3 vectors with content-hash dedup
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest \
  -d '{"vectors":[[0,[0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8]],[0,[0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2]],[0,[0.5,0.5,0.5,0.5,0.5,0.5,0.5,0.5]]],"dedup":true}'
```

##### File Import (large datasets)

```
# 1. Copy .rvf file to the Seed
scp my-data.rvf genesis@169.254.42.1:~/

# 2. Import via API (reads from filesystem)
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -d '{"path":"/home/genesis/my-data.rvf"}'

# 3. Check result
curl -sk https://169.254.42.1:8443/api/v1/store/status
```

##### Python Client Example

```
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

#### How-To: Change Vector Dimension

The store dimension is set by the first ingested vector and cannot be changed without resetting the store. All subsequent vectors must match this dimension.

##### Setting the Dimension

- Fresh store — the first ingest sets the dimension. If you ingest an 8-dim vector, the store is 8-dim forever (until reset).

- Dimension mismatch — if you ingest a vector with the wrong dimension, you get a `400` error: `"dimension mismatch: expected 8, got 16"`.

- Import mismatch — importing an `.rvf` file with a different dimension returns `409 Conflict`.

##### Resetting to a New Dimension

```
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

Note: Changing dimension also changes the sensor embedding dimension formula. The sensor subsystem always produces 5C + C*(C-1)/2 dimensions (45 for 6 channels). If your store dimension doesn't match the sensor embedding dimension, sensor embeddings won't be stored.

#### How-To: Add Real Sensors

The default configuration uses 6 synthetic (software) channels. To add real hardware sensors, wire them to the Seed's GPIO header and update the sensor configuration.

##### Example: BME280 (Temperature + Humidity + Pressure)

- Wire the sensor to the I2C bus: VCC → 3.3V (pin 1), GND → GND (pin 6), SDA → GPIO 2 (pin 3), SCL → GPIO 3 (pin 5).

- Enable I2C on the Pi: `sudo raspi-config` → Interface Options → I2C → Enable.

- Verify detection: `i2cdetect -y 1` should show the BME280 at address `0x76` or `0x77`.

- Update sensor config via the API (requires pairing):
```
curl -sk -X PUT https://169.254.42.1:8443/api/v1/sensor/embedding/config \
  -H 'Content-Type: application/json' \
  -d '{"drivers":[{"type":"bme280","bus":1,"address":"0x76"}]}'
```

- Verify readings: `GET /api/v1/sensor/stream` should show real temperature, humidity, and pressure values instead of synthetic sine waves.

##### Example: GPIO Digital (Reed Switch / PIR)

- Wire: connect the switch between a GPIO pin (e.g., GPIO 17, pin 11) and GND. The internal pull-up provides the high state.

- Configure: add a `gpio_digital` driver entry with the pin number.

- Read: `GET /api/v1/sensor/gpio/pins` shows pin states.

Tip: Adding more channels changes the embedding dimension. With 9 channels (6 synthetic + 3 BME280), the embedding becomes 5*9 + 9*8/2 = 81 dimensions. Make sure your store dimension accommodates this if you're storing sensor embeddings.

#### How-To: Configure Reflex Rules

Reflex rules define automatic sensor-to-actuator responses. When a trigger condition is met, the reflex arc fires the specified actuator action. Rules have priorities and cooldown periods to prevent rapid-fire toggling.

##### Rule Structure

```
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

##### Trigger Types

| Type | Fires When |
|---|---|
| `threshold` | A sensor channel exceeds or drops below a value |
| `drift` | Any drift detector fires (PH, ADWIN, or ESN) |
| `fragility` | kNN graph fragility exceeds a threshold (0.0–1.0) |

Update rules via `PUT /api/v1/sensor/reflex/rules` (requires pairing). Safety-first: fragility checks run before boundary analysis to prevent cascading failures.

#### How-To: Silicon Characterization

Each Pi chip is slightly different. Silicon characterization tests your specific chip to find its maximum stable overclock frequency.

- Trigger characterization: `POST /api/v1/thermal/characterize` (requires pairing). This takes ~30 seconds.

- The test runs boundary analysis 10 times at each frequency step [600, 1000, 1200, 1300 MHz] and compares SHA-256 hashes of the partition results.

- If all 10 runs produce identical hashes at a frequency, that step is marked stable.

- The governor's max frequency is automatically capped at the highest stable step.

- View results: `GET /api/v1/thermal/silicon-profile` shows pass/fail per step.

 Try it — View silicon profile
Get

Click "Get" to view silicon profile...

#### How-To: Export & Backup

##### Export via API

```
# Export store to a file on the Seed
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/export \
  -d '{"path":"/tmp/backup.rvf"}'

# Download it to your computer
scp genesis@169.254.42.1:/tmp/backup.rvf ./backup.rvf
```

##### Full Sync (all live vectors)

```
# Pull all vectors as JSON
curl -sk https://169.254.42.1:8443/api/v1/store/sync > vectors.json
```

##### SD Card Image

```
# On the Pi: zero free space for better compression
sudo dd if=/dev/zero of=/tmp/zero bs=4M 2>/dev/null; sudo rm /tmp/zero

# On your computer: image the SD card
# (replace sdX with your SD card device)
sudo dd if=/dev/sdX bs=4M status=progress | gzip > cognitum-backup.img.gz
```

#### File Transfer

Upload RVF vector files or download the current store. The Seed accepts uploads up to 64 KB via HTTP; for larger files, use the SCP workflow below.

Upload Vectors

Download Store

SCP Helper

##### Ingest Vectors via JSON

Paste vector data as JSON arrays. Each vector is `[id, [f32...]]`. Use `0` for auto-generated content-hash IDs.

Vector Data (JSON)  Array of [id, [components...]]. Dimension must match the store.

Options

<input name=uploadDedup placeholder=None value=None> Content-hash deduplication

Ingest
Load Sample (100 vectors)

##### Download Store as JSON

Export all live vectors from the store as a JSON file for backup or transfer to another Seed.

Download Vectors
Export as RVF (on device)

Export RVF Path (on-device filesystem)
<input name=exportPath placeholder='/tmp/backup.rvf' value='/tmp/backup.rvf'> The RVF file will be saved on the Seed. Download it later via SCP.

##### SCP Commands for Large Files

For files larger than 64 KB, copy them to the Seed via SCP and then import via the API.

Your file path
<input name=scpLocalPath placeholder='path/to/my-data.rvf' value='my-data.rvf'>

Seed address
<input name=scpHost placeholder='169.254.42.1' value='169.254.42.1'>

Remote path
<input name=scpRemotePath placeholder='/home/genesis/' value='/home/genesis/'>

Generated commands:

```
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

#### Store Operations

Query, inspect, and manage the vector store directly from this page.

Query

Lookup

Delete

Maintenance

##### k-NN Similarity Search

Query Vector (comma-separated floats)
<input name=qVector placeholder='0.1, 0.2, ...' value='0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8'>

k (neighbors)
<input name=qK placeholder=None value='10'>

Metric
Cosine
L2 (Euclidean)
Dot Product

Search

##### Vector Lookup by ID

Vector ID (u64)
<input name=lookupId placeholder='12345678' value=None>

Lookup
Get Neighbors

##### Delete Vectors

Vector IDs (comma-separated)
<input name=deleteIds placeholder='123, 456, 789' value=None> Soft-delete: vectors are tombstoned, not erased. Use compaction to reclaim space.

Delete Vectors

##### Store Maintenance

###### Compact Store

Rewrite RVF excluding deleted vectors. Reclaims disk space.

###### Store Status

Vector count, epoch, dimension, file size.

###### Graph Health

kNN graph: nodes, edges, orphans, avg degree.

###### View Deleted

List tombstoned vector IDs.

#### Configuration

View and update device configuration. Write operations require pairing.

###### Thermal Governor
 Click to load

Max Frequency Step
<input name=cfgMaxStep placeholder=None value='3'>0=600, 1=1000, 2=1200, 3=1300 MHz

Demand Holdoff (ticks)
<input name=cfgHoldoff placeholder=None value='3'>Ticks before allowing freq change

Turbo Max Duration (s)
<input name=cfgTurboMax placeholder=None value='10'>

Turbo Cooldown (s)
<input name=cfgTurboCool placeholder=None value='30'>

Reload
Save

###### Temporal Coherence
 Click to load

Smoothing Alpha
<input name=cfgAlpha placeholder=None value='0.3'>EMA weight (0=slow, 1=instant)

Similarity Gate
<input name=cfgSimGate placeholder=None value='0.1'>Min similarity for edge

Max Slices
<input name=cfgMaxSlices placeholder=None value='60'>Time window size

Slice Mode
Time-based
Epoch-based

Reload
Save

###### Cognitive Container
 Click to load

Tick Interval (cycles)
<input name=cfgTickEvery placeholder=None value='3'>1 cycle = 10s optimizer interval

Slab Size (KB)
<input name=cfgSlab placeholder=None value='512'>Memory budget for container

Max Receipts
<input name=cfgMaxReceipts placeholder=None value='1000'>Retained witness receipts

Enabled
Yes
No

Reload
Save

###### Sensor Pipeline
 Click to load

Current sensor configuration (read-only view). Use `PUT /api/v1/sensor/embedding/config` for updates.

Click header to load...

Reload

#### Device Management

Monitor and control device operations. Destructive actions require pairing and confirmation.

##### Quick Actions

###### Device Status

ID, uptime, vectors, epoch, paired state

###### Identity

UUID, Ed25519 public key, firmware version

###### Security Status

Auth, protections, boot integrity

###### Firmware Slots

A/B slot info, boot count, rollback state

##### Optimization

###### Optimizer Status

Loop state, cycle count, last run

###### Force Optimize

Trigger immediate optimization cycle

###### Recompute Boundary

Force fresh Stoer-Wagner min-cut analysis

###### Force Cognitive Tick

Immediate spectral analysis + receipt

##### Thermal & Characterization

###### Thermal State

Temperature, zone, frequency, throttle flags

###### Session Stats

Zone/freq distribution, transitions, peak temp

###### Silicon Characterize

Test each freq step for stability (~30s)

###### Turbo Burst

Request temporary turbo boost

##### Witness & Custody

###### Witness Chain

View the tamper-evident hash chain

###### Verify Chain

End-to-end integrity check

###### Boot Attestation

Signed proof of device identity

###### Firmware Version

Running version and build target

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

#### Hardware

| Component | Specification |
|---|---|
| SoC | Quad-core Cortex-A53 @ 1 GHz (overclockable to 1.3 GHz) |
| RAM | 512 MB LPDDR2 |
| WiFi | 2.4 GHz 802.11b/g/n |
| Bluetooth | BLE 4.2 |
| USB | 1x Micro-USB OTG (data), 1x Micro-USB (power only) |
| GPIO | 40-pin header (I2C, SPI, UART) |
| Storage | microSD (16-32 GB recommended) |

##### GPIO Pin Assignments

| Pin | GPIO | Function |
|---|---|---|
| 3, 5 | 2, 3 | I2C SDA/SCL (sensor expansion) |
| 8, 10 | 14, 15 | UART TX/RX (serial console / coprocessor) |
| 11 | 17 | Status LED (heartbeat) |
| 13 | 27 | Factory reset button (hold 10s) |
| 19, 21, 23, 24 | 10, 9, 11, 8 | SPI (sensor expansion) |

##### Performance Benchmarks (20k vectors, dim=8)

| Metric | Value |
|---|---|
| Binary size | 2.27 MB (stripped ARM ELF) |
| RSS memory | 7.5 MB (20k vectors + sensor + temporal) |
| API response (avg) | 54 ms (TLS) |
| k-NN query (k=10) | 85 ms |
| Ingest 100 vectors | 84 ms |
| kNN graph rebuild (20k, k=16) | 72 s (batched, API stays responsive) |
| Startup (20k replay) | < 1 s |

#### Security

| Layer | Mechanism |
|---|---|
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

##### Witness Chain Verification

Every store mutation (ingest, delete, compact, metadata update) appends a SHA-256 witness hash: `SHA-256(prev_hash || entry_data)`. The chain is tamper-evident — flipping any byte in any entry breaks all subsequent hashes.

```
# Verify the full witness chain
curl -sk -X POST https://169.254.42.1:8443/api/v1/witness/verify
# {"valid":true, "algorithm":"sha256", "head":"a1b2c3...", "entries_verified":20000}
```

##### OTA Firmware Verification

When a build key is configured, firmware updates require a valid Ed25519 signature. Two modes are supported:

```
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

##### mTLS Auto-Enable

If a client CA certificate exists at the well-known path, mTLS is automatically enabled in optional mode. No flag needed.

```
# Production: /var/lib/cognitum/tls/client-ca.pem
# Virtual:    ./client-ca.pem

# Check mTLS status
curl -sk https://169.254.42.1:8443/api/v1/security/status | jq .mtls_active
```

##### Mesh Overlay Networking (ADR-084)

The mesh overlay enables secure peer-to-peer connectivity between seeds across the internet. It uses QUIC tunnels with mutual TLS (mTLS) authentication via the existing CA infrastructure.

| Feature | What It Does | Risk Level |
|---|---|---|
| Peer-to-peer tunnels | Encrypted sync between remote seeds | Low — mTLS + ChaCha20 |
| NAT traversal | Connects seeds behind firewalls | Low — STUN + hole-punch |
| Relay fallback | Routes through GCP when direct fails | Medium — GCP sees metadata |
| Remote shell access | Browser-to-seed terminal via gateway | High — disable if not needed |
| Control plane | Peer discovery and ACLs via GCP | Medium — cloud dependency |

###### How to Disable Mesh Features

Multiple methods for defense-in-depth. Use whichever fits your security posture:

```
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

###### Recommended Security Configurations

| Deployment | Recommendation | Flags |
|---|---|---|
| Air-gapped / classified | Disable all mesh | `--no-mesh` |
| Isolated network / lab | LAN-only mesh | `--mesh-local-only` |
| Home / office | Full mesh, no remote shell | `--no-remote` |
| Managed fleet | Full mesh + remote access | (default) |

#### Getting Files Onto the Seed

The USB drive (`COGNITUM`) is read-only. Use these methods to transfer files:

##### SCP (Secure Copy)

```
# Over USB
scp myfile.rvf genesis@169.254.42.1:~/

# Over WiFi
scp myfile.rvf genesis@cognitum.local:~/
```

##### Typical Import Workflow

```
# 1. Copy .rvf file to the Seed
scp data.rvf genesis@169.254.42.1:~/

# 2. Import via API
curl -sk -X POST https://169.254.42.1:8443/api/v1/store/import \
  -H "Content-Type: application/json" \
  -d '{"path": "/home/genesis/data.rvf"}'

# 3. Verify
curl -sk https://169.254.42.1:8443/api/v1/store/status
```

Tip: Write endpoints require a bearer token. [Pair first](#pairing) to receive a token. For curl, add `-H 'Authorization: Bearer <token>'`.

#### WiFi Setup

Configure WiFi to access the Seed wirelessly from any device on your network.

##### Browser Setup (when connected via USB)

Scan for Networks

| Network | Signal | Security \| |
|---|---|---|

<input name=wifiPassword placeholder='Password' value=None>
Connect

##### SSH Setup (Advanced)

For advanced users who prefer the command line. Connect via USB first, then configure WiFi over SSH.

```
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

##### Manage Saved Networks

Refresh Status

WiFi credentials persist across firmware updates (stored on the data partition). The Seed does not bridge USB and WiFi traffic (network isolation).

#### Network Overview

Refresh Status

 Setup WiFi Inactive

Not running

Enable
Disable
Show Password

--

--

Open [http://192.168.4.1/guide](http://192.168.4.1/guide)

 Home WiFi Disconnected

Not connected

 USB Disconnected

Cable not detected

 Internet Offline

No internet access

 Nearby Seeds 0 seeds

Scanning for Cognitum seeds nearby...

Seeds with Setup WiFi active appear here. Join them to form a mesh swarm — connected seeds share vectors and witness chains via delta sync. Set a fleet password so seeds auto-join each other.

| Seed | Signal \| |
|---|---|

Not in a mesh

Scan for Seeds
Disable Auto-Mesh
Set Mesh Password

<input name=noMeshPwInput placeholder='Fleet mesh password' value=None>
Save

#### Firmware Updates

The Seed uses A/B slot partitioning. Updates write to the inactive slot. If the API doesn't respond within 30 seconds after reboot, the boot guard rolls back automatically after 3 failed attempts.

##### Quick Deploy (binary only)

```
# Stop, copy, restart
ssh genesis@cognitum.local "sudo systemctl stop cognitum-agent"
scp cognitum-agent genesis@cognitum.local:~/
ssh genesis@cognitum.local \
  "sudo cp ~/cognitum-agent /opt/cognitum/cognitum-agent && \
   sudo chmod 755 /opt/cognitum/cognitum-agent && \
   sudo systemctl start cognitum-agent"
```

##### Partition Layout

| Partition | Type | Size | Purpose |
|---|---|---|---|
| p1 (boot) | FAT32 | 128 MB | Kernel, DTB, boot config |
| p2 (slot-a) | squashfs | 300 MB | Root filesystem |
| p3 (slot-b) | squashfs | 300 MB | OTA alternate root |
| p4 (data) | ext4 | Remaining | Vectors, keys, configs, logs |

#### Troubleshooting

##### `{"error":"Bearer token required for WiFi access. Pair via USB first."}`

You hit a write or auth-required endpoint from a WiFi origin (not USB) without a valid bearer token in `localStorage`. Three ways to fix, easiest first:

- Use USB instead. Load the guide at `http://169.254.42.1/guide`. USB (169.254.x.x), localhost (127.x.x.x), IPv6 link-local (fe80::), and Setup WiFi AP (192.168.4.x) are trust-bypassed — no token required.

- Paste an existing token into this origin's localStorage. Open DevTools → Console and run:
```
localStorage.setItem('cognitum_token','<your-token>'); location.reload();
```
 Important: `localStorage` is partitioned by browser origin (scheme+host+port). A token pasted on `https://cognitum.local:8443` is invisible from a `http://192.168.1.106` tab — you'll need to paste once per origin you use, even if they all point to the same seed. This is a browser security rule, not a seed policy.

- Pair this origin fresh. Scroll to the [Pairing section](#pairing) and click Pair. On v0.10.16+ a valid existing token (on any trusted path) authorizes opening a new pair window from WiFi, so one click handles both steps.

##### `{"error":"pairing window can only be opened from localhost, USB, or Setup WiFi AP"}`

Returned by `POST /api/v1/pair/window` when the device is already paired and the request comes from a plain LAN IP without a token. Fix:

- v0.10.16+: attach your existing Bearer token to the request. A paired client is allowed to open a window to pair additional clients.

- Pre-v0.10.16 or no token: SSH in and open the window from localhost:
```
ssh genesis@<seed> 'curl -s -X POST http://127.0.0.1/api/v1/pair/window'
# then click Pair in the guide within 30s
```

- First-boot only: while the device is still unpaired, any LAN client can open the window (ADR-086). Once paired, that relaxation is revoked.

##### `{"error":"pairing window closed — open with POST /pair/window from USB first"}`

You called `POST /api/v1/pair` outside the 30-second window. The window must be opened first (see the error above). After it's open, call `/pair` within 30s. The guide's Pair button chains both calls automatically.

##### Different seeds = different tokens (not interchangeable)

Each seed keeps its own `clients.json`. A token minted on seed A will not authenticate requests to seed B — you'll get a `401` even with the token attached. If you manage multiple seeds, expect to pair once per seed and keep their tokens separate. The seed's device_id is visible on `GET /api/v1/identity` — use it to tell them apart.

##### Browser shows "Not Secure" on `https://cognitum.local:8443`

The device TLS cert is signed by a self-signed Cognitum Device CA. Windows/macOS don't trust that CA by default, so browsers block the page. One-time install:

- Windows (admin):
```
Import-Certificate -FilePath 'cognitum-local-ca.crt' `
  -CertStoreLocation 'Cert:\LocalMachine\Root'
```
 or: double-click the `.crt` → Install Certificate → Local Machine → Trusted Root Certification Authorities.

- macOS: double-click → Keychain Access → System → set "Always Trust".

- Source: the CA cert lives on the seed at `/var/lib/cognitum/tls/ca.pem` — you can fetch it via `ssh genesis@<seed> 'cat /var/lib/cognitum/tls/ca.pem' > cognitum-local-ca.crt`.

- curl: `-k` / `--insecure` skips the check entirely (safe on your own LAN, not recommended in scripts).

##### `cognitum.local` resolves to the wrong seed

mDNS is a broadcast protocol — if multiple seeds on the same LAN advertise `cognitum.local`, the first to answer wins. To pin a specific seed, add to your OS hosts file:

```
# Windows: C:\Windows\System32\drivers\etc\hosts
# macOS/Linux: /etc/hosts
192.168.1.106   cognitum.local
```

Or use the per-device hostname from the cert SAN: `https://<device-id-short>.device.cognitum.one:8443` (visible in `GET /api/v1/identity`).

##### Guide's "Run" button hits a different URL than the curl example

The Run button calls `fetch(BASE + path)` where `BASE` is the origin the guide was loaded from (dynamically chosen when you Connect). The curl snippet shown in the `<pre>` block is just a copy-paste reference — it's often hard-coded to `169.254.42.1:8443` even when the Run button is firing against a different origin. If Run fails with 401 but your curl works, check the top-bar URL bar and make sure the guide is connected to the origin you expect.

##### Device not detected via USB

Use the USB data port (not power-only). Check for the `COGNITUM` drive. If USB Ethernet doesn't appear, SSH via WiFi and check: `cat /sys/kernel/config/usb_gadget/cognitum/UDC` (should show `3f980000.usb`).

##### OTA via `/api/v1/upgrade/apply` returns `failed to write binary: Read-only file system`

Fixed in v0.21.1 (issue #102). On v0.21.1 and later, the handler stages the binary at `/var/lib/cognitum/staging/cognitum-agent.new` (which is in `ReadWritePaths`) and triggers a transient root unit (`cognitum-agent-swap-transient.service`) via `systemd-run` to perform the atomic swap into `/opt/cognitum/` outside the agent's `ProtectSystem=strict` sandbox. No workaround needed.

If you see this error, the seed is on v0.21.0 or earlier. Either upgrade to v0.21.1+ (the OTA timer at `/api/v1/ota/check-now` still works on the older firmware because it runs as root outside the sandbox), or use the SCP+sudo workaround:

```
scp cognitum-agent-vX.Y.Z-arm genesis@<seed>:/tmp/
ssh genesis@<seed> '
  sudo systemctl stop cognitum-agent
  sudo cp /opt/cognitum/cognitum-agent /opt/cognitum/cognitum-agent.prev.bak
  sudo cp /tmp/cognitum-agent-vX.Y.Z-arm /opt/cognitum/cognitum-agent
  sudo chmod 755 /opt/cognitum/cognitum-agent
  sudo systemctl start cognitum-agent
'
```

##### 401 Unauthorized / 403 Forbidden on write endpoints

401: Missing or invalid bearer token. Go to [Pairing](#pairing) and pair your client, or paste an existing token into `localStorage` (see top of this section). For CLI, include `-H 'Authorization: Bearer <token>'`.

403: The pairing window is not open, or the request was rejected by a per-endpoint security rule (e.g. `/pair/window` on a paired device without a token). Check the error body for specifics.

##### TLS certificate warning (short version)

Install the Cognitum CA certificate (see dedicated section above). After installing, all Cognitum devices are trusted automatically with no browser warnings. For curl on Windows, add `--ssl-no-revoke` if needed.

##### 409 on import

The `.rvf` file has a different vector dimension than the store. Check with `GET /api/v1/store/import/formats`. To change dimension, see [How-To: Change Dimension](#howto-dimension).

##### Sensor endpoints return 404

Sensor endpoints require the optimizer loop to be running. In `--virtual` mode (localhost dev), only core + thermal endpoints are available. Deploy to Pi or run without `--virtual`.

##### Device goes to sleep

Check that `g_ether` is not loaded: `lsmod | grep g_ether`. If loaded, blacklist it and reboot.

##### Recovery

Hold the factory reset button (GPIO 27) for 10+ seconds to wipe data and regenerate identity. Or use the Cognitum mesh overlay for remote access.


## Appendix H — Cog Store page incl. ESP32 hardware setup wizard — full text

Source: https://seed.cognitum.one/store

Cognitum Cog Store
 [
⬢

Cognitum Cog Store
 ](/guide)

 Demo  [Guide](/guide) [Status](/api/v1/status) [ESP32 Setup](#)

<input name=searchInput placeholder='Search cogs...' value=None>

📦 Available
✅ Installed 0

★ Featured Cogs

★ Featured
 📡
RuView WiFi DensePose

See through walls with WiFi. 17-keypoint pose estimation, vital signs monitoring, no cameras needed.

cognitum-one/cogs

Install
Details [Demo ↗](/cogs/ui/ruview-densepose)

★ Featured
 📈
Neural Trader

Edge market analysis with temporal pattern recognition and multi-timeframe signal fusion.

cognitum-one/cogs

Install
Details [Demo ↗](/cogs/ui/neural-trader)

★ Featured
 💓
Health Monitor

Contactless vital signs: breathing rate, heart rate, sleep apnea detection, fall detection.

cognitum-one/cogs

Install [Demo ↗](/cogs/ui/health-monitor)
Details

All

Showing 66 cogs

Sort: Featured
Sort: Name
Sort: Category
Sort: Difficulty
Sort: Size

 🔍
No cogs match your search.

✅ Installed Cogs

 📦
No cogs installed

Browse the [Available](#) tab to find and install cogs.

⚙ Configure Cog

×

↺ Defaults
Cancel
Save Configuration

🔌 ESP32 Hardware Setup

×

1. Hardware

2. Download

3. Install tools

4. Flash

5. Verify

You'll need an ESP32-S3 dev board with USB-C (the dev kit DevKitC-1 N8R8 or similar). Single chip — no breakouts required.

What this firmware does: the ESP32 runs in WiFi promiscuous mode and ships every CSI (channel state info) frame it sees over UART (115200 baud) to the host (this seed). The seed then forwards them as the sensor stream consumed by 88 DSP cogs.

Already flashed?
 Skip ahead — click step 5. Verify at the top of this wizard. If the ESP32 is already connected to the seed, you'll see it under `/api/v1/csi/nodes`.

Tested boards: ESP32-S3-DevKitC-1, ESP32-S3-WROOM-1. Other S3 variants should work; non-S3 ESP32 boards do not — they lack the IRAM headroom needed by the v0.6.3 firmware.

Latest Cognitum-pinned firmware for the ESP32-S3 CSI node:
 [⬇ cognitum-esp32s3-v0.6.3.bin (846 KB)](https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin)

What's in v0.6.3
 SPI flash cache crash fixed (S3 no longer locks up after ~2400 CSI callbacks under load). MGMT-only promiscuous filter, 50 Hz callback rate gate, and esptool v5 compatibility for `provision.py`. Validated as 3000 callbacks / 0 crashes during a 4-min soak.

Also available — for boards with 4 MB flash: [cognitum-esp32s3-4mb-v0.6.3.bin](https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-4mb-v0.6.3.bin)

Source: [ruvnet/RuView](https://github.com/ruvnet/RuView) v0.6.3-esp32, mirrored under Cognitum branding (same bytes, Cognitum-pinned distribution path). SHA256 sidecar at `/sha256sums.txt` alongside the binary.

You need Python 3 and `esptool`. Pick your OS:

Windows
macOS
Linux
Web (no install)

Install Python 3 from [python.org](https://www.python.org/downloads/windows/) (tick "Add to PATH"). Then in PowerShell:

py -m pip install --upgrade esptool pyserial

Plug in the ESP32 over USB. Open Device Manager → Ports (COM & LPT) to find the COM port (e.g. `COM3`, `COM7`). If the board doesn't appear, install the [CP210x](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers) or [FTDI VCP](https://ftdichip.com/drivers/vcp-drivers/) driver depending on your board.

Install via Homebrew:

brew install esptool

Or via pip (if you prefer):

python3 -m pip install --upgrade esptool pyserial

Find the serial device with `ls /dev/cu.usbserial-* /dev/cu.usbmodem*`. On Apple Silicon, esptool runs natively under `arch -arm64`; no Rosetta required.

Most distros ship Python 3. Install esptool with pip:

python3 -m pip install --user --upgrade esptool pyserial

Add yourself to the `dialout` group so you can open the serial port without sudo:

sudo usermod -aG dialout $USER # log out and back in

Find the device with `ls /dev/ttyUSB* /dev/ttyACM*`. If the board's CDC chip needs a kernel module, dmesg will tell you.

Skip the local install — flash directly from your browser using esptool-js (Web Serial API). Works in Chrome and Edge on desktop.
 [🔗 Open esptool-js (browser flasher)](https://espressif.github.io/esptool-js/)
Pick ESP32-S3, set the file at offset 0x0 to the .bin you downloaded above, baud 460 800. Hold BOOT, tap RESET, release BOOT, then click Program. No drivers needed on Chromium browsers.

Put the board into download mode (hold BOOT, tap RESET, release BOOT) before running the flash command. Some boards do this automatically.

Windows
macOS
Linux

From PowerShell, in the directory where you saved `cognitum-esp32s3-v0.6.3.bin`:

esptool --chip esp32s3 --port COM3 --baud 460800 write_flash 0x0 cognitum-esp32s3-v0.6.3.bin

Replace COM3 with your port. If you see `could not open port`, close any open serial monitor (e.g. PuTTY, Arduino IDE Serial Monitor) and retry.

esptool --chip esp32s3 --port /dev/cu.usbserial-* --baud 460800 write_flash 0x0 cognitum-esp32s3-v0.6.3.bin

If multiple serial devices match the wildcard, replace it with the exact path. `/dev/cu.usbmodem*` for native USB-C boards.

esptool --chip esp32s3 --port /dev/ttyUSB0 --baud 460800 write_flash 0x0 cognitum-esp32s3-v0.6.3.bin

If you get `permission denied`, you skipped the `dialout` group step (see Install tools tab) — fix it with `sudo chmod a+rw /dev/ttyUSB0` as a one-shot, or re-run the usermod command and re-login.

Expected output
 `Hash of data verified.` followed by `Hard resetting via RTS pin...`. After that the board reboots and starts streaming CSI frames.

After flashing, the ESP32 reboots and immediately begins streaming CSI frames over UART. Connect it to a USB port on the seed (or pipe over the network with `esp32-uart-to-udp-bridge.py` for development).

🔍 Check Connection

Troubleshooting

- 0 nodes detected. The ESP32 is not connected to the seed. Plug it into a USB port on the seed; or run the dev bridge from your laptop: `python scripts/esp32-uart-to-udp-bridge.py --port COM3 --seed 169.254.42.1`.

- Frames detected, no cog data. Install a cog from the catalog (e.g. `presence`, `sleep-apnea`) and start it.

- Board boot-loops. Wrong chip — confirm ESP32-S3, not original ESP32 / S2 / C3. The v0.6.3 firmware is S3-only.

Previous
Next

🔍 Demo mode

×

You're browsing seed.cognitum.one — a static mirror of the Cognitum Seed cog store. The cogs and configuration shown here run on a real Cognitum Seed device, not in this browser.

A Cognitum Seed is a small headless appliance (Pi Zero 2 W class) that runs the Cognitum agent, hosts cogs, and exposes them over a local HTTP API and WiFi mesh.

- What's interactive here: browsing the catalog, reading cog details, opening the guide.

- What needs a real seed: install / uninstall / start / configure — those calls target `http://169.254.42.1`, which only exists on a connected device.
  [Order a Cognitum Seed →](https://cognitum.one/order)
Already have one? Plug it in over USB and visit [http://169.254.42.1](http://169.254.42.1).


## Appendix I — Framework page — full text

Source: https://seed.cognitum.one/framework

Cognitum Seed — Framework

### Cognitum Framework
 [API](/) [Guide](/guide) [Cog Store](/store) [Status](/api/v1/status)

#### Framework

Configuration surface for this seed. The seed exposes capabilities through MCP and the Cog Store; build your own applications against them with Claude or Claude Code.

Identity

##### This seed

Stable identity. Apps you build should partition client-side state by `device_id`.

device_id

…

firmware

…

paired

…

public_key

`…`

MCP connection

##### Browser-addressable endpoint

Paste this URL into your Claude / Claude Code session via `claude mcp add` — every cog management, sensor, and registry operation is exposed as an MCP tool here.

 `…`
Copy

Test connection not tested

Workflow tooling

##### Claude Code plugin

Slash commands, skills, and subagents for the cog dev/test/deploy/ops loop. Wires this seed's MCP into your Claude / Claude Code session.

 `npx -y @cognitum/cog-dev mcp connect --seed http://169.254.42.1`
Copy

Or `--auto-discover` to probe USB / mDNS / configured WiFi. Package scaffold lives at `tools/cog-dev-plugin/` in the seed repo (npm publish pending).

##### ESP32 firmware

Cognitum-pinned distribution. Flash via the Cog Store wizard or direct download.

version

…

download

[…](#)

Status

##### Mesh overlay

Cross-seed peer connectivity.

auto_mesh

…

peers

…

password set

…

##### Firmware OTA

Slot, version, boot count.

version

…

active slot

…

boot count

…

Persistence

##### Embedded WASM (rvlite + rulake)

rvlite: SQL/SPARQL/Cypher vector DB with IndexedDB persistence. rulake: exact brute-force kNN + SHAKE-256 bundle witnesses. Both served from `/static/wasm/` on this seed — no CDN, no external deps.

rvlite demo not loaded
rulake demo not loaded

```

```

```

```

User-built UIs `import { RvLite } from '/static/wasm/rvlite.js'` + `import init, { searchBruteForceL2, computeWitness } from '/static/wasm/rulake_wasm.js'` for persistence + provable bundles.

Settings

##### Framework defaults

Applied to user-built apps. Persisted on save.

Default sensor source

auto (probe UDP, fall back to seed-stream)
seed-stream (always loopback)
esp32-udp (port 5006)

Pairing window

<input name=setPairWin placeholder='e.g. 5m' value='5m'>

Auto-update

enabled
disabled

Save

 Cognitum Seed · … · [API](/) · [Guide](/guide) · [Cog Store](/store)


## Appendix J — /mcp stub on the mirror

Source: https://seed.cognitum.one/mcp

Cognitum Seed - MCP
### Cognitum Seed MCP

The MCP endpoint runs on the actual seed (not on this public mirror). Connect via:

```
npx -y @cognitum/cog-dev mcp connect --auto-discover
```

This probes USB (`169.254.42.1`), mDNS (`cognitum.local`), and configured WiFi seeds. See the [Framework](/framework) page on a live seed for the connection helper, or read the [guide overview](/guide#framework-overview).


## Appendix K — Live cog registry (app-registry.json) — all cogs

Source: https://storage.googleapis.com/cognitum-apps/app-registry.json (URL referenced by cognitum.one bundle and by the device API `GET /api/v1/apps/available`)

Registry version `2.3.2`, updated `2026-07-31`, `registry_url` `https://storage.googleapis.com/cognitum-apps`, `binary_base_url` `https://storage.googleapis.com/cognitum-apps/cogs/arm`, 107 cogs.

| id | name | category | version | size_kb | binary_size (bytes) | difficulty | featured | hardware req. | csi_packet_types | description |
|---|---|---|---|---|---|---|---|---|---|---|
| `sleep-apnea` | Sleep Apnea Detector | health | 1.2.2 | 394 | 403140 | easy |  |  |  | 🩺 Detects when someone stops breathing during sleep |
| `cardiac-arrhythmia` | Cardiac Arrhythmia | health | 1.2.2 | 395 | 404852 | hard |  |  |  | 🩺 Spots irregular heartbeats and abnormal heart rhythms |
| `respiratory-distress` | Respiratory Distress | health | 1.2.2 | 396 | 405012 | hard |  |  |  | 🩺 Alerts when breathing becomes labored or dangerously fast |
| `gait-analysis` | Gait Analysis | health | 1.2.0 | 12 | 396368 | hard |  |  |  | 🩺 Detects walking problems and scores fall risk |
| `seizure-detect` | Seizure Detection | health | 1.2.0 | 10 | 396368 | hard |  |  |  | 🩺 Recognizes seizures and sends immediate alerts |
| `vital-trend` | Vital Trend | health | 1.2.0 | 6 | 396368 | medium |  |  |  | 🩺 Tracks breathing and heart rate trends over weeks |
| `dream-stage` | Dream Stage | health | 1.2.0 | 14 | 396368 | hard |  |  |  | 🩺 Tracks your sleep stages — light, deep, and dreaming |
| `breathing-sync` | Breathing Sync | health | 1.2.0 | 10 | 461916 | hard |  |  |  | 🩺 Detects when two people breathe in sync |
| `intrusion` | Intrusion Detection | security | 1.2.0 | 6 | 396368 | medium |  |  |  | 🔒 Alerts when an unauthorized person enters a room |
| `perimeter-breach` | Perimeter Breach | security | 1.2.0 | 10 | 461904 | medium |  |  |  | 🔒 Guards multiple zones and shows entry direction |
| `weapon-detect` | Weapon Detection | security | 1.2.0 | 8 | 396368 | hard |  |  |  | 🔒 Detects concealed metal objects on a person |
| `tailgating` | Tailgating Detection | security | 1.2.0 | 6 | 396368 | medium |  |  |  | 🔒 Catches when someone sneaks in behind a badge holder |
| `loitering` | Loitering Detection | security | 1.2.0 | 3 | 396368 | easy |  |  |  | 🔒 Alerts when someone lingers too long in one spot |
| `panic-motion` | Panic Motion | security | 1.2.0 | 6 | 396368 | medium |  |  |  | 🔒 Detects sudden panicked or erratic movement |
| `prompt-shield` | Prompt Shield | security | 1.2.0 | 10 | 396368 | medium |  |  |  | 🔒 Blocks signal replay and injection attacks on the seed |
| `behavioral-profiler` | Behavioral Profiler | security | 1.2.0 | 12 | 396368 | hard |  |  |  | 🔒 Learns normal behavior and flags anything unusual |
| `fleet-auth` | Fleet Authentication | security | 1.2.0 | 12 | 396368 | medium |  |  |  | 🔒 Manage device certificates and access across all seeds |
| `audit-logger` | Audit Trail Logger | security | 1.2.0 | 8 | 396368 | easy |  |  |  | 🔒 Record every action for compliance — tamper-proof log |
| `network-firewall` | Network Firewall | security | 1.2.0 | 6 | 396368 | easy |  |  |  | 🔒 Block unauthorized network access per cog |
| `intrusion-detect-ml` | ML Intrusion Detection | security | 1.2.0 | 14 | 396368 | hard |  |  |  | 🔒 Detect network attacks using machine learning |
| `occupancy-zones` | Occupancy Zones | building | 1.2.0 | 8 | 396380 | medium |  |  |  | 🏢 Counts people in each room through walls |
| `hvac-presence` | HVAC Presence | building | 1.2.0 | 3 | 396368 | easy |  |  |  | 🏢 Turns heating and cooling on when you arrive |
| `lighting-zones` | Lighting Zones | building | 1.2.0 | 4 | 396380 | easy |  |  |  | 🏢 Turns lights on and off as people move between rooms |
| `elevator-count` | Elevator Count | building | 1.2.0 | 8 | 396368 | medium |  |  |  | 🏢 Counts how many people are in an elevator |
| `meeting-room` | Meeting Room | building | 1.2.0 | 5 | 396368 | easy |  |  |  | 🏢 Shows if a meeting room is free or occupied |
| `energy-audit` | Energy Audit | building | 1.2.0 | 6 | 396368 | medium |  |  |  | 🏢 Learns your schedule and cuts wasted energy |
| `queue-length` | Queue Length | retail | 1.2.0 | 6 | 396380 | medium |  |  |  | 🛒 Estimates line length and wait time |
| `dwell-heatmap` | Dwell Heatmap | retail | 1.2.0 | 6 | 396380 | medium |  |  |  | 🛒 Shows where customers spend the most time |
| `customer-flow` | Customer Flow | retail | 1.2.0 | 8 | 396380 | medium |  |  |  | 🛒 Counts foot traffic in and out of each entrance |
| `table-turnover` | Table Turnover | retail | 1.2.0 | 4 | 396380 | easy |  |  |  | 🛒 Tracks which restaurant tables are free or occupied |
| `shelf-engagement` | Shelf Engagement | retail | 1.2.0 | 6 | 396380 | medium |  |  |  | 🛒 Detects when customers interact with products |
| `forklift-proximity` | Forklift Proximity | industrial | 1.2.0 | 10 | 396368 | hard |  |  |  | 🏭 Warns if a forklift gets too close to workers |
| `confined-space` | Confined Space | industrial | 1.2.0 | 5 | 396368 | medium |  |  |  | 🏭 Monitors workers in tight spaces for safety |
| `clean-room` | Clean Room | industrial | 1.2.0 | 4 | 396368 | easy |  |  |  | 🏭 Enforces max headcount in controlled environments |
| `livestock-monitor` | Livestock Monitor | industrial | 1.2.0 | 6 | 396368 | medium |  |  |  | 🏭 Monitors animals for distress, escape, or illness |
| `structural-vibration` | Structural Vibration | industrial | 1.2.0 | 8 | 461904 | hard |  |  |  | 🏭 Detects dangerous vibrations in buildings or machines |
| `emotion-detect` | Emotion Detection | research | 1.2.0 | 10 | 396368 | hard |  |  |  | 🔬 Reads stress and calm from body language and breathing |
| `gesture-language` | Gesture Language | research | 1.2.0 | 12 | 396368 | hard |  |  |  | 🔬 Recognizes sign language gestures in real time |
| `music-conductor` | Music Conductor | research | 1.2.0 | 12 | 461904 | hard |  |  |  | 🔬 Reads a conductor's gestures for tempo and dynamics |
| `plant-growth` | Plant Growth | research | 1.2.0 | 8 | 396368 | medium |  |  |  | 🔬 Tracks plant growth rate and day/night cycles |
| `ghost-hunter` | Ghost Hunter | research | 1.2.0 | 10 | 396368 | hard |  |  |  | 🔬 Finds unexplained environmental anomalies — for fun |
| `rain-detect` | Rain Detection | research | 1.2.0 | 6 | 396368 | medium |  |  |  | 🔬 Detects when rain starts, stops, and how heavy it is |
| `time-crystal` | Time Crystal | research | 1.2.0 | 12 | 396368 | hard |  |  |  | 🔬 Experiments with repeating time-pattern symmetry |
| `hyperbolic-space` | Hyperbolic Space | research | 1.2.0 | 12 | 396368 | hard |  |  |  | 🔬 Maps data into curved space for tree-like structures |
| `happiness-score` | Happiness Score | research | 1.2.0 | 8 | 396368 | medium |  |  |  | 🔬 Estimates well-being from movement and mood signals |
| `sound-classifier` | Sound Classifier | research | 1.2.0 | 16 | 396368 | hard |  |  |  | 🔬 Identify sounds like glass break, alarm, or baby cry |
| `flash-attention` | Flash Attention | signal | 1.2.0 | 12 | 396368 | medium |  |  |  | 📡 Focuses sensing on specific areas for better accuracy |
| `temporal-compress` | Temporal Compress | signal | 1.2.0 | 14 | 396368 | medium |  |  |  | 📡 Shrinks old data to save memory without losing meaning |
| `coherence-gate` | Coherence Gate | signal | 1.2.0 | 8 | 461904 | medium |  |  |  | 📡 Filters out noisy signals and keeps clean ones |
| `sparse-recovery` | Sparse Recovery | signal | 1.2.0 | 16 | 396368 | hard |  |  |  | 📡 Recovers missing signal data from partial readings |
| `person-matching` | Person Matching | signal | 1.2.0 | 18 | 396368 | hard |  |  |  | 📡 Tells apart multiple people in the same room |
| `optimal-transport` | Optimal Transport | signal | 1.2.0 | 12 | 396368 | hard |  |  |  | 📡 Measures motion using shape-aware signal comparison |
| `dtw-gesture-learn` | DTW Gesture Learn | ai | 1.2.0 | 14 | 396368 | medium |  |  |  | 🤖 Teach custom hand gestures by showing examples |
| `anomaly-attractor` | Anomaly Attractor | ai | 1.2.0 | 10 | 396368 | hard |  |  |  | 🤖 Learns what's normal and catches anything weird |
| `meta-adapt` | Meta Adapt | ai | 1.2.0 | 10 | 396368 | hard |  |  |  | 🤖 Automatically tunes itself for best performance |
| `ewc-lifelong` | EWC Lifelong | ai | 1.2.0 | 8 | 396368 | hard |  |  |  | 🤖 Learns new things without forgetting old lessons |
| `pagerank-influence` | PageRank Influence | ai | 1.2.0 | 12 | 461916 | medium |  |  |  | 🤖 Finds the most influential person in a group |
| `micro-hnsw` | Micro HNSW | ai | 1.2.0 | 12 | 396368 | medium |  |  |  | 🤖 Fast on-device fingerprinting and classification |
| `spiking-tracker` | Spiking Tracker | ai | 1.2.0 | 16 | 461916 | hard |  |  |  | 🤖 Brain-inspired tracker that runs on tiny hardware |
| `pattern-sequence` | Pattern Sequence | ai | 1.2.0 | 10 | 396368 | medium |  |  |  | 🤖 Detects daily routines and repeated habits |
| `temporal-logic` | Temporal Logic Guard | ai | 1.2.0 | 12 | 396380 | hard |  |  |  | 🤖 Enforces safety rules on live event streams |
| `goap-autonomy` | GOAP Autonomy | ai | 1.2.0 | 14 | 461916 | hard |  |  |  | 🤖 Plans and executes goals on its own |
| `federated-learning` | Federated Learning | ai | 1.2.0 | 18 | 396368 | hard |  |  |  | 🤖 Train AI across seeds without sharing raw data |
| `rag-local` | Local RAG Engine | ai | 1.2.0 | 14 | 461916 | medium |  |  |  | 🤖 Search your documents using AI — runs on the seed |
| `time-series-forecast` | Time Series Forecast | ai | 1.2.0 | 12 | 396368 | medium |  |  |  | 🤖 Predict sensor trends using historical patterns |
| `gesture` | Gesture Recognition | developer | 1.2.0 | 6 | 396368 | medium |  |  |  | 🛠️ Core gesture recognition building block for cogs |
| `coherence` | Coherence Monitor | developer | 1.2.0 | 4 | 461916 | easy |  |  |  | 🛠️ Monitors signal quality across multiple channels |
| `adversarial` | Adversarial Detection | developer | 1.2.0 | 4 | 396380 | easy |  |  |  | 🛠️ Detects tampered or spoofed sensor signals |
| `quantum-coherence` | Quantum Coherence | developer | 1.2.0 | 16 | 396368 | hard |  |  |  | 🛠️ Quantum-inspired model for advanced signal states |
| `interference-search` | Interference Search | developer | 1.2.0 | 14 | 396368 | hard |  |  |  | 🛠️ Searches many possibilities at once for fast answers |
| `psycho-symbolic` | Psycho-Symbolic | developer | 1.2.0 | 16 | 396380 | hard |  |  |  | 🛠️ Reasons over knowledge graphs with multiple styles |
| `self-healing-mesh` | Self-Healing Mesh | developer | 1.2.0 | 14 | 461916 | hard |  |  |  | 🛠️ Keeps sensor mesh running even when nodes drop out |
| `neural-trader` | Neural Trader | ai | 1.2.0 | 20 | 396368 | hard | True |  |  | 🤖 Spot market patterns and trends from live data |
| `ruview-densepose` | RuView WiFi DensePose | research | 1.2.2 | 379 | 388016 | hard | True |  | feature | 🔬 Full body pose tracking from WiFi — no cameras needed |
| `health-monitor` | Health Monitor | health | 1.2.4 | 400 | 409776 | medium | True |  | vitals | 🩺 Contactless heart rate, breathing, sleep, and fall alerts |
| `air-quality-index` | Air Quality Monitor | health | 1.2.0 | 8 | 461904 | easy |  |  |  | 🩺 Track indoor air quality with CO2 and particle sensors |
| `energy-harvester` | Energy Harvester | research | 1.2.0 | 6 | 396368 | medium |  |  |  | 🔬 Optimize solar and battery for off-grid seed deployment |
| `swarm-mesh-manager` | Swarm Mesh Manager | swarm | 1.2.0 | 12 | 396368 | easy | True |  |  | 🐝 Find, connect, and monitor all seeds on your network |
| `swarm-delta-sync` | Swarm Delta Sync | swarm | 1.2.0 | 8 | 396368 | medium |  |  |  | 🐝 Auto-sync data between seeds — only sends changes |
| `swarm-distributed-store` | Distributed Vector Store | swarm | 1.2.0 | 14 | 396368 | hard |  |  |  | 🐝 Spread data across seeds and search them all at once |
| `swarm-cluster-monitor` | Cluster Health Monitor | swarm | 1.2.0 | 6 | 396368 | easy |  |  |  | 🐝 Live dashboard of every seed's health and status |
| `swarm-deploy` | Swarm Deploy | swarm | 1.2.0 | 10 | 396368 | medium |  |  |  | 🐝 Install or remove cogs on all seeds at once |
| `swarm-witness-federation` | Witness Chain Federation | swarm | 1.2.0 | 12 | 396368 | hard |  |  |  | 🐝 Share tamper-proof audit trails across seeds |
| `swarm-load-balancer` | Swarm Load Balancer | swarm | 1.2.0 | 10 | 396368 | medium |  |  |  | 🐝 Spread queries across seeds so no single one overloads |
| `swarm-backup-restore` | Swarm Backup & Restore | swarm | 1.2.0 | 8 | 396368 | easy |  |  |  | 🐝 Auto-backup data to other seeds — one-click restore |
| `swarm-consensus` | Swarm Consensus | swarm | 1.2.0 | 16 | 396368 | hard |  |  |  | 🐝 Seeds vote before making critical changes together |
| `swarm-edge-orchestrator` | Edge Orchestrator | swarm | 1.2.0 | 14 | 396380 | hard |  |  |  | 🐝 Manage all ESP32 sensor nodes from one place |
| `swarm-mqtt-bridge` | MQTT Bridge | swarm | 1.2.0 | 6 | 396368 | easy |  |  |  | 🐝 Share events between seeds over MQTT messaging |
| `fall-detect` | Fall Detection | health | 1.0.0 | 402 | 411332 | easy |  |  |  | Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement. |
| `cough-detect` | Cough Detection | health | 1.0.0 | 451 | 461904 | easy |  |  |  | Acoustic transient + spectral cough detector with 30s cluster aggregation. Early-warning signal for respiratory illness. |
| `baby-cry` | Baby Cry Detection | health | 1.0.0 | 451 | 461904 | easy |  |  |  | Sustained mid-band energy detector for nursery / infant monitoring. Audio-only, no camera. |
| `snore-monitor` | Snore Monitor | health | 1.0.0 | 451 | 461904 | easy |  |  |  | Periodic low-band energy tracker for sleep-quality / apnea-risk trending. Companion to sleep-apnea cog. |
| `glass-break` | Glass-Break Detection | security | 1.0.0 | 451 | 461904 | easy |  |  |  | Two-phase bang + shatter acoustic detector. Distinguishes glass break from ordinary impulse noise. |
| `gunshot-detect` | Gunshot Detection | security | 1.0.0 | 451 | 461904 | easy |  |  |  | Saturating peak + exponential decay acoustic detector with optional ruview CSI motion-drop reinforcement. |
| `package-detect` | Package Arrival Detection | retail | 1.0.0 | 451 | 461904 | easy |  |  |  | Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input. |
| `ppe-compliance` | PPE Compliance | industrial | 1.0.0 | 387 | 396368 | easy |  |  |  | Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector. |
| `slip-fall-zone` | Slip / Wet-Floor Zone | industrial | 1.0.0 | 451 | 461904 | easy |  |  |  | Pre-fall risk detector. Fires when motion-variance drop, splash audio, and optional cautious-gait CSI all signal elevated slip risk. |
| `water-leak` | Water Leak Detection | building | 1.0.0 | 451 | 461904 | easy |  |  |  | Persistent low-amplitude hiss + periodic drip acoustic detector with multi-minute persistence gate. Two-stage likely → confirmed. |
| `smoke-fire` | Smoke / Fire Detection | building | 1.0.0 | 451 | 461904 | easy |  |  |  | Multi-signal smoke and fire detector. Fuses acoustic crackle, thermal drift proxy, and optional ruview CSI plume signature. Not a UL-listed replacement for code-required smoke alarms. |
| `frost-warning` | Frost Warning | building | 1.0.0 | 451 | 461904 | easy |  |  |  | Predicts frost 6 hours ahead via temperature trend + dewpoint-depression gate. Field/orchard agriculture. |
| `beehive-monitor` | Beehive Monitor | building | 1.0.0 | 451 | 461904 | easy |  |  |  | Acoustic hive state classifier. Detects healthy / chaotic / queenless / swarming / robbing via hum-band energy + chaos + piping autocorr. |
| `predictive-maintenance` | Predictive Maintenance | building | 1.0.0 | 451 | 461904 | easy |  |  |  | Vibration harmonic analyzer for rotating equipment. Tracks F1 / 2×F1 / high-order / sideband energy to score degradation severity. |
| `parking-occupancy` | Parking Occupancy | retail | 1.0.0 | 451 | 461904 | easy |  |  |  | Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview. |
| `cognitive-pipeline` | Cognitive Pipeline (FastGRNN + SmolLM2) | ai | 0.1.1 | 320 |  | hard |  | pi-zero-2w, v0-appliance |  | 🧠 FastGRNN anomaly gate + SmolLM2 sparse-LLM inference for on-device Pi Zero 2W cognitive events |
| `tailscale` | Tailscale Mesh VPN | network | 0.1.4 | 700 |  | medium |  | pi-zero-2w |  | 🔒 Reach the seed from anywhere via a private WireGuard mesh (Tailscale). Userspace mode — no root. |
| `presence-field` | Presence Field | presence | 0.1.1 | 460 | 471156 | medium |  |  | raw | Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Owns UDP 5006 and relays vitals/feature packets to a loopback port so vitals cogs coexist. |
| `cloud-inference` | Cloud Inference (Tier-3 metered) | ai | 0.1.1 | 3568 | 3653472 | medium |  | pi-zero-2w |  | ☁️ Tier-3 cloud inference. Forwards chat completions to the Cognitum completions plane (api.cognitum.one) using the owner's renewable Cognitum session, with the legacy cog_ key retained as a fallback. Metered per request. Sign in from Seed Setup; without a usable credential it stays off and the seed degrades locally. |

### Config schema of every cog (key · type · default · range · CLI flag · description)

| cog | key | type | label | default | min | max | step/unit | cli_arg | description |
|---|---|---|---|---|---|---|---|---|---|
| `sleep-apnea` | `interval` | integer | Sampling interval | 5 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `cardiac-arrhythmia` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `respiratory-distress` | `interval` | integer | Sampling interval | 5 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `gait-analysis` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `seizure-detect` | `interval` | integer | Sampling interval | 3 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `vital-trend` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `vital-trend` | `breathing_low` | float | Breathing filter low frequency | 0.1 | 0.05 | 0.3 |  Hz | `--breathing-low` | Lower bound of bandpass filter for breathing extraction |
| `vital-trend` | `breathing_high` | float | Breathing filter high frequency | 0.5 | 0.3 | 1.0 |  Hz | `--breathing-high` | Upper bound of bandpass filter for breathing extraction |
| `vital-trend` | `hr_low` | float | Heart rate filter low frequency | 0.8 | 0.5 | 1.5 |  Hz | `--hr-low` |  |
| `vital-trend` | `hr_high` | float | Heart rate filter high frequency | 2.0 | 1.5 | 4.0 |  Hz | `--hr-high` |  |
| `vital-trend` | `tachypnea_threshold` | float | Tachypnea alert threshold | 30.0 | 20.0 | 60.0 |  BPM | `--tachypnea-threshold` | Breathing rate above this triggers alert |
| `vital-trend` | `tachycardia_threshold` | float | Tachycardia alert threshold | 100.0 | 80.0 | 200.0 |  BPM | `--tachycardia-threshold` | Heart rate above this triggers alert |
| `dream-stage` | `interval` | integer | Sampling interval | 60 | 10 | 600 |  seconds | `--interval` | Seconds between sleep stage evaluations |
| `breathing-sync` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `intrusion` | `interval` | integer | Scan interval | 3 | 1 | 60 |  seconds | `--interval` |  |
| `intrusion` | `arm_after` | integer | Arm after | 60 | 10 | 600 |  seconds | `--arm-after` | Seconds of baseline learning before arming the detector |
| `intrusion` | `detection_threshold` | float | Detection threshold | 3.0 | 1.5 | 6.0 | 0.5  | `--detection-threshold` | Combined z-score threshold to trigger intrusion alert |
| `intrusion` | `trigger_count` | integer | Consecutive triggers | 2 | 1 | 10 |   | `--trigger-count` | Number of consecutive detections before alarm |
| `perimeter-breach` | `interval` | integer | Scan interval | 2 | 1 | 60 |  seconds | `--interval` | Seconds between perimeter scans |
| `perimeter-breach` | `threshold` | float | Detection threshold | 3.0 | 1.0 | 10.0 | 0.5  | `--threshold` | Z-score threshold to trigger zone breach detection |
| `weapon-detect` | `interval` | integer | Scan interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between detection scans |
| `tailgating` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `loitering` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `loitering` | `loiter_time` | integer | Loiter time | 120 | 10 | 3600 |  seconds | `--loiter-time` | Seconds of stationary presence before triggering an alert |
| `panic-motion` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `prompt-shield` | `interval` | integer | Scan interval | 2 | 1 | 60 |  seconds | `--interval` | Seconds between security scans |
| `behavioral-profiler` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `fleet-auth` | `interval` | integer | Auth check interval | 30 | 5 | 3600 |  seconds | `--interval` | Seconds between authentication verification rounds |
| `audit-logger` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between audit checks |
| `audit-logger` | `cloud` | string | Cloud endpoint |  |  |  |   | `--cloud` | HTTP endpoint to forward audit events to (e.g. https://audit.example.com/ingest) |
| `network-firewall` | `interval` | integer | Scan interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between network scans |
| `intrusion-detect-ml` | `interval` | integer | Scan interval | 3 | 1 | 60 |  seconds | `--interval` | Seconds between intrusion checks |
| `occupancy-zones` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `hvac-presence` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `lighting-zones` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `elevator-count` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `meeting-room` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `energy-audit` | `interval` | integer | Sampling interval | 60 | 10 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `queue-length` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `dwell-heatmap` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `customer-flow` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `table-turnover` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `shelf-engagement` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `forklift-proximity` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `confined-space` | `interval` | integer | Sampling interval | 2 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `clean-room` | `interval` | integer | Sampling interval | 3 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `clean-room` | `max_occupancy` | integer | Maximum occupancy | 4 | 1 | 50 |   | `--max-occupancy` | Maximum allowed number of people before alert triggers |
| `livestock-monitor` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `structural-vibration` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between measurements |
| `structural-vibration` | `threshold` | float | RMS threshold | 50.0 | 5.0 | 500.0 | 5.0  | `--threshold` | RMS energy level above which vibration is considered dangerous |
| `emotion-detect` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `gesture-language` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between gesture matching attempts |
| `music-conductor` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `music-conductor` | `sample_rate` | float | Sample rate | 100.0 | 10.0 | 1000.0 |  Hz | `--sample-rate` | Expected sensor sampling rate for tempo calculation |
| `plant-growth` | `interval` | integer | Sampling interval | 300 | 30 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `ghost-hunter` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `rain-detect` | `interval` | integer | Sampling interval | 30 | 5 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `time-crystal` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `hyperbolic-space` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `happiness-score` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `sound-classifier` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between classifications |
| `flash-attention` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `flash-attention` | `top_k` | integer | Top-K channels | 4 | 1 | 16 |   | `--top-k` | Number of highest-importance channels to focus on |
| `temporal-compress` | `interval` | integer | Compression interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between compression cycles |
| `coherence-gate` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `coherence-gate` | `threshold` | float | Coherence threshold | 0.7 | 0.1 | 1.0 | 0.05  | `--threshold` | Minimum coherence level to pass signals through the gate |
| `sparse-recovery` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `person-matching` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `person-matching` | `max_people` | integer | Maximum people | 5 | 2 | 20 |   | `--max-people` | Maximum number of distinct people to track simultaneously |
| `optimal-transport` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `dtw-gesture-learn` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between gesture matching attempts |
| `anomaly-attractor` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `meta-adapt` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between optimization cycles |
| `ewc-lifelong` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `pagerank-influence` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `micro-hnsw` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `spiking-tracker` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `pattern-sequence` | `interval` | integer | Sampling interval | 60 | 10 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `temporal-logic` | `interval` | integer | Check interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between rule evaluation cycles |
| `goap-autonomy` | `interval` | integer | Planning interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between planning cycles |
| `federated-learning` | `interval` | integer | Sync interval | 30 | 5 | 3600 |  seconds | `--interval` | Seconds between federation rounds |
| `rag-local` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between index refresh cycles |
| `time-series-forecast` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between forecast updates |
| `gesture` | `interval` | integer | Sampling interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between gesture checks |
| `coherence` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `adversarial` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `quantum-coherence` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `interference-search` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `psycho-symbolic` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between reasoning cycles |
| `self-healing-mesh` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between mesh health checks |
| `neural-trader` | `interval` | integer | Analysis interval | 60 | 5 | 3600 |  seconds | `--interval` | Seconds between market data analysis cycles |
| `ruview-densepose` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between pose estimations |
| `health-monitor` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `air-quality-index` | `interval` | integer | Sampling interval | 30 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `energy-harvester` | `interval` | integer | Sampling interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between measurements |
| `swarm-mesh-manager` | `interval` | integer | Scan interval | 30 | 5 | 3600 |  seconds | `--interval` | Seconds between network discovery scans |
| `swarm-delta-sync` | `interval` | integer | Sync interval | 60 | 10 | 3600 |  seconds | `--interval` | Seconds between sync cycles |
| `swarm-delta-sync` | `peer` | string | Peer address | 169.254.42.1 |  |  |   | `--peer` | IP address of the peer seed to sync with |
| `swarm-distributed-store` | `interval` | integer | Sync interval | 10 | 1 | 3600 |  seconds | `--interval` | Seconds between distribution cycles |
| `swarm-distributed-store` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds in the distributed store |
| `swarm-cluster-monitor` | `interval` | integer | Poll interval | 15 | 5 | 3600 |  seconds | `--interval` | Seconds between health polls |
| `swarm-cluster-monitor` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds to monitor |
| `swarm-deploy` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds to deploy to |
| `swarm-deploy` | `install` | string | Install cog |  |  |  |   | `--install` | Cog ID to install on all peers (e.g. cog-presence) |
| `swarm-deploy` | `uninstall` | string | Uninstall cog |  |  |  |   | `--uninstall` | Cog ID to uninstall from all peers |
| `swarm-witness-federation` | `interval` | integer | Attestation interval | 30 | 5 | 3600 |  seconds | `--interval` | Seconds between federation rounds |
| `swarm-witness-federation` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds in the federation |
| `swarm-load-balancer` | `interval` | integer | Balance interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between load balancing cycles |
| `swarm-load-balancer` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds in the load pool |
| `swarm-backup-restore` | `interval` | integer | Backup interval | 120 | 10 | 3600 |  seconds | `--interval` | Seconds between backup cycles |
| `swarm-backup-restore` | `peer` | string | Peer address | 169.254.42.1 |  |  |   | `--peer` | IP address of the peer seed to backup to or restore from |
| `swarm-backup-restore` | `mode` | select | Operation mode | backup |  |  |   | `--mode` | Whether to backup local data to peer or restore from peer |
| `swarm-consensus` | `interval` | integer | Consensus interval | 60 | 10 | 3600 |  seconds | `--interval` | Seconds between consensus rounds |
| `swarm-consensus` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds to vote with |
| `swarm-consensus` | `propose` | string | Proposal |  |  |  |   | `--propose` | Action to propose for voting (e.g. enable-cog:presence) |
| `swarm-edge-orchestrator` | `interval` | integer | Poll interval | 2 | 1 | 60 |  seconds | `--interval` | Seconds between node polls |
| `swarm-edge-orchestrator` | `udp_port` | integer | UDP port | 5005 | 1024 | 65535 |   | `--udp-port` | Port for ESP32 CSI data reception |
| `swarm-mqtt-bridge` | `interval` | integer | Publish interval | 5 | 1 | 3600 |  seconds | `--interval` | Seconds between event publish cycles |
| `swarm-mqtt-bridge` | `peers` | string | Peer addresses |  |  |  |   | `--peers` | Comma-separated IP addresses of peer seeds to share events with |
| `fall-detect` | `interval` | integer | Sampling interval | 1 | 1 | 10 |  seconds | `--interval` |  |
| `fall-detect` | `impact_threshold` | float | Impact threshold | 6.0 | 3.0 | 12.0 | 0.5  | `--impact-threshold` | Z-score of variance spike that flags an impact event |
| `fall-detect` | `stillness_window` | integer | Stillness window | 8 | 3 | 30 |  seconds | `--stillness-window` | Seconds after impact in which post-fall stillness must occur |
| `fall-detect` | `cooldown` | integer | Cooldown after fire | 30 | 5 | 600 |  seconds | `--cooldown` | Seconds to suppress further firing after a detected fall |
| `fall-detect` | `ruview_mode` | boolean | RuView mode | False |  |  |   | `--ruview-mode` | Reinforce impact stage with WiFi-CSI head-height proxy if present |
| `cough-detect` | `interval` | integer | Sampling interval | 1 | 1 | 10 |  seconds | `--interval` |  |
| `cough-detect` | `transient_z` | float | Transient z-score | 3.0 | 1.5 | 6.0 | 0.25  | `--transient-z` | Z-score spike threshold to flag a candidate cough |
| `cough-detect` | `cluster_window` | integer | Cluster window | 30 | 10 | 300 |  seconds | `--cluster-window` | Seconds to count clustered events |
| `cough-detect` | `alert_count` | integer | Cluster alert count | 3 | 2 | 20 |   | `--alert-count` | Events within window to fire cluster alert |
| `baby-cry` | `interval` | integer | Sampling interval | 1 | 1 | 5 |  seconds | `--interval` |  |
| `baby-cry` | `cry_z` | float | Cry z-score | 2.5 | 1.0 | 5.0 | 0.25  | `--cry-z` | Mid-band z-score threshold above baseline to count as elevated |
| `baby-cry` | `cry_min_secs` | integer | Minimum sustained seconds | 2 | 1 | 30 |  seconds | `--cry-min-secs` | Continuous elevated frames required to fire |
| `baby-cry` | `cooldown` | integer | Cooldown after fire | 15 | 5 | 300 |  seconds | `--cooldown` |  |
| `snore-monitor` | `interval` | integer | Sampling interval | 1 | 1 | 5 |  seconds | `--interval` |  |
| `snore-monitor` | `burst_z` | float | Burst z-score | 2.0 | 1.0 | 4.0 | 0.25  | `--burst-z` |  |
| `snore-monitor` | `minimum_rate_hz` | float | Min snore rate | 1.5 | 0.5 | 3.0 | 0.1  | `--minimum-rate-hz` | Lower bound of expected snore repetition rate (Hz) |
| `snore-monitor` | `maximum_rate_hz` | float | Max snore rate | 4.0 | 2.0 | 8.0 | 0.1  | `--maximum-rate-hz` | Upper bound of expected snore repetition rate (Hz) |
| `glass-break` | `interval` | integer | Sampling interval | 1 | 1 | 5 |  seconds | `--interval` |  |
| `glass-break` | `bang_z` | float | Bang z-score | 5.0 | 2.0 | 10.0 | 0.5  | `--bang-z` |  |
| `glass-break` | `shatter_window_ms` | integer | Shatter window | 500 | 100 | 2000 |  ms | `--shatter-window-ms` | Milliseconds after bang within which shatter must be observed |
| `glass-break` | `cooldown` | integer | Cooldown after fire | 30 | 5 | 600 |  seconds | `--cooldown` |  |
| `gunshot-detect` | `interval` | integer | Sampling interval | 1 | 1 | 5 |  seconds | `--interval` |  |
| `gunshot-detect` | `peak_threshold` | float | Peak threshold | 0.95 | 0.5 | 1.0 | 0.05  | `--peak-threshold` | Normalized amplitude above which saturation gate fires |
| `gunshot-detect` | `decay_frames` | integer | Decay frames | 4 | 2 | 20 |   | `--decay-frames` | Frames in which exponential decay must match |
| `gunshot-detect` | `cooldown` | integer | Cooldown after fire | 30 | 5 | 600 |  seconds | `--cooldown` |  |
| `gunshot-detect` | `ruview_mode` | boolean | RuView mode | False |  |  |   | `--ruview-mode` | Reinforce detection with CSI motion-drop evidence in 5s post-peak window |
| `package-detect` | `interval` | integer | Sampling interval | 2 | 1 | 30 |  seconds | `--interval` |  |
| `package-detect` | `persistence` | integer | Persistence threshold | 30 | 5 | 600 |  seconds | `--persistence` | Seconds the shift must persist to count as package arrival |
| `package-detect` | `shift_z` | float | Shift z-score | 2.5 | 1.0 | 5.0 | 0.25  | `--shift-z` | Z-score of CSI variance shift to enter transient state |
| `ppe-compliance` | `interval` | integer | Sampling interval | 5 | 1 | 60 |  seconds | `--interval` |  |
| `ppe-compliance` | `zone` | string | Restricted zone label | restricted |  |  |   | `--zone` |  |
| `ppe-compliance` | `confirmation_window` | integer | Confirmation window | 60 | 5 | 600 |  seconds | `--confirmation-window` | Seconds within which PPE confirmation must be observed |
| `slip-fall-zone` | `interval` | integer | Sampling interval | 1 | 1 | 10 |  seconds | `--interval` |  |
| `slip-fall-zone` | `motion_drop_z` | float | Motion drop z-score | 1.5 | 0.5 | 5.0 | 0.25  | `--motion-drop-z` |  |
| `slip-fall-zone` | `splash_z` | float | Splash z-score | 3.0 | 1.5 | 6.0 | 0.25  | `--splash-z` |  |
| `slip-fall-zone` | `cooldown` | integer | Cooldown after fire | 600 | 60 | 3600 |  seconds | `--cooldown` |  |
| `slip-fall-zone` | `ruview_mode` | boolean | RuView mode | False |  |  |   | `--ruview-mode` | Add cautious-gait CSI score to risk fusion |
| `water-leak` | `interval` | integer | Sampling interval | 2 | 1 | 30 |  seconds | `--interval` |  |
| `water-leak` | `hiss_z` | float | Hiss z-score | 1.5 | 0.5 | 4.0 | 0.25  | `--hiss-z` |  |
| `water-leak` | `persistence` | integer | Persistence threshold | 300 | 30 | 3600 |  seconds | `--persistence` | Seconds the signature must hold to fire LEAK_CONFIRMED |
| `smoke-fire` | `interval` | integer | Sampling interval | 1 | 1 | 10 |  seconds | `--interval` |  |
| `smoke-fire` | `crackle_z` | float | Crackle z-score | 2.5 | 1.0 | 5.0 | 0.25  | `--crackle-z` |  |
| `smoke-fire` | `thermal_drift_z` | float | Thermal drift z-score | 1.5 | 0.5 | 4.0 | 0.25  | `--thermal-drift-z` |  |
| `smoke-fire` | `cooldown` | integer | Cooldown after fire | 60 | 30 | 600 |  seconds | `--cooldown` |  |
| `smoke-fire` | `ruview_mode` | boolean | RuView mode | False |  |  |   | `--ruview-mode` | Add CSI plume signature as a third evidence stream |
| `frost-warning` | `interval` | integer | Sampling interval | 10 | 1 | 600 |  seconds | `--interval` |  |
| `frost-warning` | `frost_threshold` | float | Frost threshold (Celsius) | 2.0 | -10.0 | 5.0 | 0.5 C | `--frost-threshold` |  |
| `frost-warning` | `projection_hours` | integer | Projection horizon (hours) | 6 | 1 | 24 |  hours | `--projection-hours` |  |
| `frost-warning` | `dewpoint_min_depression` | float | Dewpoint depression min (Celsius) | 3.0 | 0.0 | 10.0 | 0.5 C | `--dewpoint-min-depression` | Minimum (temp - dewpoint) below which frost-likely fires |
| `beehive-monitor` | `interval` | integer | Sampling interval | 10 | 5 | 600 |  seconds | `--interval` |  |
| `beehive-monitor` | `chaos_z` | float | Chaos z-score | 1.5 | 0.5 | 4.0 | 0.25  | `--chaos-z` |  |
| `beehive-monitor` | `robbing_z` | float | Robbing z-score | 3.0 | 1.5 | 6.0 | 0.25  | `--robbing-z` |  |
| `predictive-maintenance` | `interval` | integer | Sampling interval | 1 | 1 | 60 |  seconds | `--interval` |  |
| `predictive-maintenance` | `baseline_mins` | integer | Baseline learn period | 5 | 1 | 60 |  minutes | `--baseline-mins` |  |
| `predictive-maintenance` | `severity_warn` | float | Severity warn threshold | 0.4 | 0.1 | 0.9 | 0.05  | `--severity-warn` |  |
| `predictive-maintenance` | `severity_alarm` | float | Severity alarm threshold | 0.7 | 0.3 | 1.0 | 0.05  | `--severity-alarm` |  |
| `parking-occupancy` | `interval` | integer | Sampling interval | 5 | 2 | 60 |  seconds | `--interval` |  |
| `parking-occupancy` | `zones` | integer | Number of zones | 4 | 1 | 8 |   | `--zones` | Subcarrier groups; each is one parking-zone proxy |
| `parking-occupancy` | `threshold` | float | Occupancy threshold | 0.4 | 0.1 | 1.0 | 0.05  | `--threshold` | Subcarrier-energy ratio above baseline-mean to count as occupied |
| `cognitive-pipeline` | `model_id` | string | GGUF model | smollm2-135m |  |  |   | `--model` | smollm2-135m (fits Pi Zero) or qwen2.5-0.5b-q4 (Pi 5 only) |
| `cognitive-pipeline` | `bind_port` | integer | HTTP bind port | 8033 | 8001 | 9999 |   | `--port` | Cog binds 127.0.0.1:<this> |
| `cognitive-pipeline` | `deadline_secs` | integer | Decode deadline | 90 | 5 | 600 |  seconds | `--deadline-secs` | Max seconds per /generate before truncating |
| `cognitive-pipeline` | `gate_threshold` | float | FastGRNN threshold | 1.0 | 0.1 | 10.0 | 0.1  | `--gate-threshold` | Anomaly score above which SmolLM2 fires |
| `cognitive-pipeline` | `event_ring_cap` | integer | Event ring size | 100 | 10 | 10000 |   | `--ring-cap` | Events kept in memory |
| `tailscale` | `auth_key` | string | Auth key |  |  |  |   | `--auth-key` | One-time Tailscale auth key from https://login.tailscale.com/admin/settings/keys |
| `tailscale` | `hostname` | string | Tailnet hostname |  |  |  |   | `--hostname` | Defaults to the seed's hostname |
| `tailscale` | `serve_agent` | boolean | Expose dashboard | True |  |  |   | `--serve-agent` | Make https://localhost:8443 reachable via Tailscale |
| `tailscale` | `advertise_tags` | string | Tailnet tags | tag:seed |  |  |   | `--advertise-tags` | Comma-separated Tailscale ACL tags |
| `presence-field` | `thresh` | number | Presence threshold | 4.0 | 1.0 | 100.0 |   | `--thresh` | Residual energy multiple over the empty-room floor required to declare a person present. On-seed testing read lower than the 4.0 default, so this is tunable per site. |
| `presence-field` | `quorum` | integer | Node quorum | 1 | 1 | 8 |   | `--quorum` | Number of nodes whose residual must exceed the threshold to declare presence (multi-node fusion). 1 = any node; 2+ = robust medical-grade N-of-M gate that rejects a single through-wall node. |
| `presence-field` | `modes` | integer | Environmental modes | 8 | 1 | 32 |   | `--modes` | Number of top environmental eigenmodes projected out of the signal, per node. |
| `presence-field` | `hold` | integer | Presence hold | 5 | 1 | 120 |  seconds | `--hold` | Seconds to keep presence latched true after the last detection. |
| `presence-field` | `interval` | integer | Evaluation interval | 1 | 1 | 60 |  seconds | `--interval` | Seconds between presence evaluations. |
| `cloud-inference` | `bind_port` | integer | HTTP bind port (loopback only — agent proxies) | 8040 | 8001 | 9999 |   | `--port` | Cog binds 127.0.0.1:<this>; agent forwards /api/v1/cogs/cloud-inference/* to here. |
| `cloud-inference` | `inference_base_url` | string | Inference gateway base URL | https://api.cognitum.one |  |  |   | `--inference-base-url` | The Cognitum completions plane. Default api.cognitum.one routes /v1/* to the metered meta-llm service. For hub-mediated mode, point at the paired v0 hub instead. |
| `cloud-inference` | `timeout_secs` | integer | Upstream request timeout | 60 | 5 | 300 |  seconds | `--timeout-secs` | Max seconds to wait for a cloud completion before returning 504. |

### Cogs that declare extra `api` / `assets` blocks (verbatim JSON)

```json
[
  {
    "id": "cognitive-pipeline",
    "name": "Cognitive Pipeline (FastGRNN + SmolLM2)",
    "category": "ai",
    "version": "0.1.1",
    "size_kb": 320,
    "difficulty": "hard",
    "description": "🧠 FastGRNN anomaly gate + SmolLM2 sparse-LLM inference for on-device Pi Zero 2W cognitive events",
    "hardware_requirements": [
      "pi-zero-2w",
      "v0-appliance"
    ],
    "config": [
      {
        "key": "model_id",
        "type": "string",
        "label": "GGUF model",
        "description": "smollm2-135m (fits Pi Zero) or qwen2.5-0.5b-q4 (Pi 5 only)",
        "default": "smollm2-135m",
        "allowed": [
          "smollm2-135m",
          "qwen2.5-0.5b-q4"
        ],
        "cli_arg": "--model"
      },
      {
        "key": "bind_port",
        "type": "integer",
        "label": "HTTP bind port",
        "description": "Cog binds 127.0.0.1:<this>",
        "default": 8033,
        "min": 8001,
        "max": 9999,
        "cli_arg": "--port"
      },
      {
        "key": "deadline_secs",
        "type": "integer",
        "label": "Decode deadline",
        "description": "Max seconds per /generate before truncating",
        "default": 90,
        "min": 5,
        "max": 600,
        "unit": "seconds",
        "cli_arg": "--deadline-secs"
      },
      {
        "key": "gate_threshold",
        "type": "float",
        "label": "FastGRNN threshold",
        "description": "Anomaly score above which SmolLM2 fires",
        "default": 1.0,
        "min": 0.1,
        "max": 10.0,
        "step": 0.1,
        "cli_arg": "--gate-threshold"
      },
      {
        "key": "event_ring_cap",
        "type": "integer",
        "label": "Event ring size",
        "description": "Events kept in memory",
        "default": 100,
        "min": 10,
        "max": 10000,
        "cli_arg": "--ring-cap"
      }
    ],
    "api": {
      "bind_port": 8033,
      "bind_loopback_only": true
    },
    "assets": [
      {
        "id": "smollm2-135m",
        "filename": "smollm2-135m/model.gguf",
        "gcs_path": "models/smollm2-135m-q4_k_m.gguf",
        "sha256": "8030f04528538d47bda434f6f0bdf3952c40a58123e4d5e755332f23731a8684",
        "bytes": 105454144,
        "required_when": "config.model_id == 'smollm2-135m'"
      },
      {
        "id": "smollm2-135m-tokenizer",
        "filename": "smollm2-135m/tokenizer.json",
        "gcs_path": "models/smollm2-135m-tokenizer.json",
        "sha256": "9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c",
        "bytes": 2104556,
        "required_when": "config.model_id == 'smollm2-135m'"
      },
      {
        "id": "qwen2.5-0.5b-q4",
        "filename": "qwen2.5-0.5b-q4/model.gguf",
        "gcs_path": "models/qwen2.5-0.5b-q4_k_m.gguf",
        "sha256": "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db",
        "bytes": 491400032,
        "required_when": "config.model_id == 'qwen2.5-0.5b-q4'"
      },
      {
        "id": "qwen2.5-0.5b-q4-tokenizer",
        "filename": "qwen2.5-0.5b-q4/tokenizer.json",
        "gcs_path": "models/qwen2.5-0.5b-tokenizer.json",
        "sha256": "c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539",
        "bytes": 7031645,
        "required_when": "config.model_id == 'qwen2.5-0.5b-q4'"
      }
    ]
  },
  {
    "id": "tailscale",
    "sha256": "bc4c5560928d729ea621ce9af9da1d1c0368067e5173fef1cde0370172d266b1",
    "name": "Tailscale Mesh VPN",
    "category": "network",
    "version": "0.1.4",
    "size_kb": 700,
    "difficulty": "medium",
    "description": "🔒 Reach the seed from anywhere via a private WireGuard mesh (Tailscale). Userspace mode — no root.",
    "hardware_requirement": "pi-zero-2w",
    "config": [
      {
        "key": "auth_key",
        "type": "string",
        "label": "Auth key",
        "description": "One-time Tailscale auth key from https://login.tailscale.com/admin/settings/keys",
        "default": "",
        "cli_arg": "--auth-key",
        "secret": true
      },
      {
        "key": "hostname",
        "type": "string",
        "label": "Tailnet hostname",
        "description": "Defaults to the seed's hostname",
        "default": "",
        "cli_arg": "--hostname"
      },
      {
        "key": "serve_agent",
        "type": "boolean",
        "label": "Expose dashboard",
        "description": "Make https://localhost:8443 reachable via Tailscale",
        "default": true,
        "cli_arg": "--serve-agent"
      },
      {
        "key": "advertise_tags",
        "type": "string",
        "label": "Tailnet tags",
        "description": "Comma-separated Tailscale ACL tags",
        "default": "tag:seed",
        "cli_arg": "--advertise-tags"
      }
    ],
    "api": {
      "bind_port": 8044,
      "bind_loopback_only": true
    },
    "assets": [
      {
        "id": "tailscaled",
        "filename": "tailscaled",
        "gcs_path": "tailscale/0.1.0/tailscaled-armhf",
        "sha256": "0c9833f4969717475274d99106db97d2e563a4d3366d4f43f2cae0117f2d4d63",
        "bytes": 34971946,
        "executable": true
      },
      {
        "id": "tailscale_cli",
        "filename": "tailscale",
        "gcs_path": "tailscale/0.1.0/tailscale-armhf",
        "sha256": "4dbeacc22db9225b689efd24fa5462dccd0c8ba5db01942f176a370a80aa4f96",
        "bytes": 29257464,
        "executable": true
      }
    ]
  },
  {
    "id": "cloud-inference",
    "name": "Cloud Inference (Tier-3 metered)",
    "category": "ai",
    "version": "0.1.1",
    "size_kb": 3568,
    "difficulty": "medium",
    "hardware_requirement": "pi-zero-2w",
    "description": "☁️ Tier-3 cloud inference. Forwards chat completions to the Cognitum completions plane (api.cognitum.one) using the owner's renewable Cognitum session, with the legacy cog_ key retained as a fallback. Metered per request. Sign in from Seed Setup; without a usable credential it stays off and the seed degrades locally.",
    "config": [
      {
        "key": "bind_port",
        "type": "integer",
        "label": "HTTP bind port (loopback only — agent proxies)",
        "description": "Cog binds 127.0.0.1:<this>; agent forwards /api/v1/cogs/cloud-inference/* to here.",
        "default": 8040,
        "min": 8001,
        "max": 9999,
        "cli_arg": "--port"
      },
      {
        "key": "inference_base_url",
        "type": "string",
        "label": "Inference gateway base URL",
        "description": "The Cognitum completions plane. Default api.cognitum.one routes /v1/* to the metered meta-llm service. For hub-mediated mode, point at the paired v0 hub instead.",
        "default": "https://api.cognitum.one",
        "cli_arg": "--inference-base-url"
      },
      {
        "key": "timeout_secs",
        "type": "integer",
        "label": "Upstream request timeout",
        "description": "Max seconds to wait for a cloud completion before returning 504.",
        "default": 60,
        "min": 5,
        "max": 300,
        "unit": "seconds",
        "cli_arg": "--timeout-secs"
      }
    ],
    "sha256": "d4cc92d9f7a4317d885a959c17f4785eed7b64b3ade451bb0ce81c48b483da41",
    "binary_size": 3653472,
    "api": {
      "bind_port": 8040,
      "bind_loopback_only": true
    }
  }
]
```

### Verbatim registry entries of the presence / occupancy related cogs

```json
[
  {
    "id": "intrusion",
    "name": "Intrusion Detection",
    "category": "security",
    "version": "1.2.0",
    "size_kb": 6,
    "difficulty": "medium",
    "description": "🔒 Alerts when an unauthorized person enters a room",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Scan interval",
        "default": 3,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "arm_after",
        "type": "integer",
        "label": "Arm after",
        "description": "Seconds of baseline learning before arming the detector",
        "default": 60,
        "min": 10,
        "max": 600,
        "unit": "seconds",
        "cli_arg": "--arm-after"
      },
      {
        "key": "detection_threshold",
        "type": "float",
        "label": "Detection threshold",
        "description": "Combined z-score threshold to trigger intrusion alert",
        "default": 3.0,
        "min": 1.5,
        "max": 6.0,
        "step": 0.5,
        "cli_arg": "--detection-threshold"
      },
      {
        "key": "trigger_count",
        "type": "integer",
        "label": "Consecutive triggers",
        "description": "Number of consecutive detections before alarm",
        "default": 2,
        "min": 1,
        "max": 10,
        "cli_arg": "--trigger-count"
      }
    ],
    "sha256": "1b05dfac0ba793515c4b948e1f86404dff5ebbcbcb9affcc3a176b8b56161fcd",
    "binary_size": 396368
  },
  {
    "id": "perimeter-breach",
    "name": "Perimeter Breach",
    "category": "security",
    "version": "1.2.0",
    "size_kb": 10,
    "difficulty": "medium",
    "description": "🔒 Guards multiple zones and shows entry direction",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Scan interval",
        "description": "Seconds between perimeter scans",
        "default": 2,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "threshold",
        "type": "float",
        "label": "Detection threshold",
        "description": "Z-score threshold to trigger zone breach detection",
        "default": 3.0,
        "min": 1.0,
        "max": 10.0,
        "step": 0.5,
        "cli_arg": "--threshold"
      }
    ],
    "sha256": "bcf769c80d85e9717c440be020139ce6ba7535483d8c0ed38a6ff5b17654e42a",
    "binary_size": 461904
  },
  {
    "id": "tailgating",
    "name": "Tailgating Detection",
    "category": "security",
    "version": "1.2.0",
    "size_kb": 6,
    "difficulty": "medium",
    "description": "🔒 Catches when someone sneaks in behind a badge holder",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 1,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "94d861507b29015c2c8c3bbbbd70055ca402ab1704bd8592a9312547a914629b",
    "binary_size": 396368
  },
  {
    "id": "loitering",
    "name": "Loitering Detection",
    "category": "security",
    "version": "1.2.0",
    "size_kb": 3,
    "difficulty": "easy",
    "description": "🔒 Alerts when someone lingers too long in one spot",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "loiter_time",
        "type": "integer",
        "label": "Loiter time",
        "description": "Seconds of stationary presence before triggering an alert",
        "default": 120,
        "min": 10,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--loiter-time"
      }
    ],
    "sha256": "0f3380d0eee8fd2c7aa4ae87fc0182db0b9f8a9693db661a282229eae4837541",
    "binary_size": 396368
  },
  {
    "id": "occupancy-zones",
    "name": "Occupancy Zones",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 8,
    "difficulty": "medium",
    "description": "🏢 Counts people in each room through walls",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "686b3a5ceeb2d35b08643c27e36e10a397a4af9011403b77a652d209cd0cc7c0",
    "binary_size": 396380
  },
  {
    "id": "hvac-presence",
    "name": "HVAC Presence",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 3,
    "difficulty": "easy",
    "description": "🏢 Turns heating and cooling on when you arrive",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "28c842284a9fb60b31e749a01882c0b3a20721e3fb86ff44cc624f2d1cedcfa5",
    "binary_size": 396368
  },
  {
    "id": "lighting-zones",
    "name": "Lighting Zones",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 4,
    "difficulty": "easy",
    "description": "🏢 Turns lights on and off as people move between rooms",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "982c997434a0231133ab6fafaaa591f2c7a36d04b610b92ff106eee178de110b",
    "binary_size": 396380
  },
  {
    "id": "elevator-count",
    "name": "Elevator Count",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 8,
    "difficulty": "medium",
    "description": "🏢 Counts how many people are in an elevator",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "bb41e7062f49b008a14f946d14927e98d7f36b156209b2216aef62d134a8fed6",
    "binary_size": 396368
  },
  {
    "id": "meeting-room",
    "name": "Meeting Room",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 5,
    "difficulty": "easy",
    "description": "🏢 Shows if a meeting room is free or occupied",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "25c91b910101fcacb6ef69cbf9352f6aa0a2d57506a894b9a576038324add3e8",
    "binary_size": 396368
  },
  {
    "id": "energy-audit",
    "name": "Energy Audit",
    "category": "building",
    "version": "1.2.0",
    "size_kb": 6,
    "difficulty": "medium",
    "description": "🏢 Learns your schedule and cuts wasted energy",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 60,
        "min": 10,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "c8a8f6bb39d0061eeb239a63d35db5553e9890ea7a1bd0c40e2832f0ae6b0f6e",
    "binary_size": 396368
  },
  {
    "id": "queue-length",
    "name": "Queue Length",
    "category": "retail",
    "version": "1.2.0",
    "size_kb": 6,
    "difficulty": "medium",
    "description": "🛒 Estimates line length and wait time",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "f18e7464241c0fd8fdb7c8235f731f58b5a22bb4bcc0f6fdcf765327c0d79c8c",
    "binary_size": 396380
  },
  {
    "id": "dwell-heatmap",
    "name": "Dwell Heatmap",
    "category": "retail",
    "version": "1.2.0",
    "size_kb": 6,
    "difficulty": "medium",
    "description": "🛒 Shows where customers spend the most time",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "270bf96ebcf9ec6aebe81f35110b72392aa34551dbee4874b06405312864e5bf",
    "binary_size": 396380
  },
  {
    "id": "customer-flow",
    "name": "Customer Flow",
    "category": "retail",
    "version": "1.2.0",
    "size_kb": 8,
    "difficulty": "medium",
    "description": "🛒 Counts foot traffic in and out of each entrance",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 5,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "d84ca468d9bb81d32af1ca7e61b93189f904eeecaf6308191eb5368472ed8cb2",
    "binary_size": 396380
  },
  {
    "id": "table-turnover",
    "name": "Table Turnover",
    "category": "retail",
    "version": "1.2.0",
    "size_kb": 4,
    "difficulty": "easy",
    "description": "🛒 Tracks which restaurant tables are free or occupied",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "a58fa5657c3570e41ea9fd86580f40185ef3d0bdf19677b75f7c30e3cce02311",
    "binary_size": 396380
  },
  {
    "id": "clean-room",
    "name": "Clean Room",
    "category": "industrial",
    "version": "1.2.0",
    "size_kb": 4,
    "difficulty": "easy",
    "description": "🏭 Enforces max headcount in controlled environments",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 3,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "max_occupancy",
        "type": "integer",
        "label": "Maximum occupancy",
        "description": "Maximum allowed number of people before alert triggers",
        "default": 4,
        "min": 1,
        "max": 50,
        "cli_arg": "--max-occupancy"
      }
    ],
    "sha256": "19a80fccf728c36ce449ee9da2b292a20a46643d5e0b95f726d547d955040912",
    "binary_size": 396368
  },
  {
    "id": "coherence-gate",
    "name": "Coherence Gate",
    "category": "signal",
    "version": "1.2.0",
    "size_kb": 8,
    "difficulty": "medium",
    "description": "📡 Filters out noisy signals and keeps clean ones",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "threshold",
        "type": "float",
        "label": "Coherence threshold",
        "description": "Minimum coherence level to pass signals through the gate",
        "default": 0.7,
        "min": 0.1,
        "max": 1.0,
        "step": 0.05,
        "cli_arg": "--threshold"
      }
    ],
    "sha256": "40377f9540ff2c3237d8cf2f49482e451299020648f75502cf9fccf8878da7a1",
    "binary_size": 461904
  },
  {
    "id": "person-matching",
    "name": "Person Matching",
    "category": "signal",
    "version": "1.2.0",
    "size_kb": 18,
    "difficulty": "hard",
    "description": "📡 Tells apart multiple people in the same room",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "max_people",
        "type": "integer",
        "label": "Maximum people",
        "description": "Maximum number of distinct people to track simultaneously",
        "default": 5,
        "min": 2,
        "max": 20,
        "cli_arg": "--max-people"
      }
    ],
    "sha256": "a1263dc75a7a0aa0dfeedddf30238382222dddd0f6849cc7f43ecdfc2fc60b91",
    "binary_size": 396368
  },
  {
    "id": "coherence",
    "name": "Coherence Monitor",
    "category": "developer",
    "version": "1.2.0",
    "size_kb": 4,
    "difficulty": "easy",
    "description": "🛠️ Monitors signal quality across multiple channels",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "2655b6b85175d772d135412fddd1732449bfb3ab50c81de3a9ed44a1ce4b5f1a",
    "binary_size": 461916
  },
  {
    "id": "adversarial",
    "name": "Adversarial Detection",
    "category": "developer",
    "version": "1.2.0",
    "size_kb": 4,
    "difficulty": "easy",
    "description": "🛠️ Detects tampered or spoofed sensor signals",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "c6adcd5bb27864f1cabfde915a2633899a3c6df3d74e33b71e8c8b4bf284f6c7",
    "binary_size": 396380
  },
  {
    "id": "ruview-densepose",
    "name": "RuView WiFi DensePose",
    "category": "research",
    "version": "1.2.2",
    "size_kb": 379,
    "difficulty": "hard",
    "description": "🔬 Full body pose tracking from WiFi — no cameras needed",
    "featured": true,
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between pose estimations",
        "default": 1,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "90fc1e6041f10b15451281416d2af7f05087cf1523160f691c54be37805d7959",
    "binary_size": 388016,
    "csi_packet_types": [
      "feature"
    ],
    "source_sha": "08add39a38393ed0440670ece998b2bba109a29c"
  },
  {
    "id": "health-monitor",
    "name": "Health Monitor",
    "category": "health",
    "version": "1.2.4",
    "size_kb": 400,
    "difficulty": "medium",
    "description": "🩺 Contactless heart rate, breathing, sleep, and fall alerts",
    "featured": true,
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "description": "Seconds between measurements",
        "default": 10,
        "min": 1,
        "max": 3600,
        "unit": "seconds",
        "cli_arg": "--interval"
      }
    ],
    "sha256": "6f98996f0e480c56e8c1fc4ae1710bf492a9c0ced79b1bf7986705bff0460ea9",
    "binary_size": 409776,
    "source_sha": "08add39a38393ed0440670ece998b2bba109a29c",
    "csi_packet_types": [
      "vitals"
    ]
  },
  {
    "id": "swarm-edge-orchestrator",
    "name": "Edge Orchestrator",
    "category": "swarm",
    "version": "1.2.0",
    "size_kb": 14,
    "difficulty": "hard",
    "description": "🐝 Manage all ESP32 sensor nodes from one place",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Poll interval",
        "description": "Seconds between node polls",
        "default": 2,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "udp_port",
        "type": "integer",
        "label": "UDP port",
        "description": "Port for ESP32 CSI data reception",
        "default": 5005,
        "min": 1024,
        "max": 65535,
        "cli_arg": "--udp-port",
        "advanced": true
      }
    ],
    "sha256": "6d93b99470c933312d62673c90d3198561c92174f58eefdbbfbff018b9678577",
    "binary_size": 396380
  },
  {
    "id": "fall-detect",
    "name": "Fall Detection",
    "category": "health",
    "version": "1.0.0",
    "size_kb": 402,
    "difficulty": "easy",
    "description": "Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement.",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "default": 1,
        "min": 1,
        "max": 10,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "impact_threshold",
        "type": "float",
        "label": "Impact threshold",
        "description": "Z-score of variance spike that flags an impact event",
        "default": 6.0,
        "min": 3.0,
        "max": 12.0,
        "step": 0.5,
        "cli_arg": "--impact-threshold"
      },
      {
        "key": "stillness_window",
        "type": "integer",
        "label": "Stillness window",
        "description": "Seconds after impact in which post-fall stillness must occur",
        "default": 8,
        "min": 3,
        "max": 30,
        "unit": "seconds",
        "cli_arg": "--stillness-window"
      },
      {
        "key": "cooldown",
        "type": "integer",
        "label": "Cooldown after fire",
        "description": "Seconds to suppress further firing after a detected fall",
        "default": 30,
        "min": 5,
        "max": 600,
        "unit": "seconds",
        "cli_arg": "--cooldown"
      },
      {
        "key": "ruview_mode",
        "type": "boolean",
        "label": "RuView mode",
        "description": "Reinforce impact stage with WiFi-CSI head-height proxy if present",
        "default": false,
        "cli_arg": "--ruview-mode"
      }
    ],
    "sha256": "038d0712e3b026b66bcbce8708c782a96aeb4c3f7c0b2838a9ce288df88bc77e",
    "binary_size": 411332
  },
  {
    "id": "package-detect",
    "name": "Package Arrival Detection",
    "category": "retail",
    "version": "1.0.0",
    "size_kb": 451,
    "difficulty": "easy",
    "description": "Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input.",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "default": 2,
        "min": 1,
        "max": 30,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "persistence",
        "type": "integer",
        "label": "Persistence threshold",
        "description": "Seconds the shift must persist to count as package arrival",
        "default": 30,
        "min": 5,
        "max": 600,
        "unit": "seconds",
        "cli_arg": "--persistence"
      },
      {
        "key": "shift_z",
        "type": "float",
        "label": "Shift z-score",
        "description": "Z-score of CSI variance shift to enter transient state",
        "default": 2.5,
        "min": 1.0,
        "max": 5.0,
        "step": 0.25,
        "cli_arg": "--shift-z"
      }
    ],
    "sha256": "a9b669ff8421472cd2af833eb33a21d9c1f958a6333b80ba9e42d4bc573ae761",
    "binary_size": 461904
  },
  {
    "id": "ppe-compliance",
    "name": "PPE Compliance",
    "category": "industrial",
    "version": "1.0.0",
    "size_kb": 387,
    "difficulty": "easy",
    "description": "Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector.",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "default": 5,
        "min": 1,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "zone",
        "type": "string",
        "label": "Restricted zone label",
        "default": "restricted",
        "cli_arg": "--zone"
      },
      {
        "key": "confirmation_window",
        "type": "integer",
        "label": "Confirmation window",
        "description": "Seconds within which PPE confirmation must be observed",
        "default": 60,
        "min": 5,
        "max": 600,
        "unit": "seconds",
        "cli_arg": "--confirmation-window"
      }
    ],
    "sha256": "0870f7e6926e90ccfe6c93fa21d32491233fa7b17017001e6d38b4b441bf71cf",
    "binary_size": 396368
  },
  {
    "id": "parking-occupancy",
    "name": "Parking Occupancy",
    "category": "retail",
    "version": "1.0.0",
    "size_kb": 451,
    "difficulty": "easy",
    "description": "Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview.",
    "config": [
      {
        "key": "interval",
        "type": "integer",
        "label": "Sampling interval",
        "default": 5,
        "min": 2,
        "max": 60,
        "unit": "seconds",
        "cli_arg": "--interval"
      },
      {
        "key": "zones",
        "type": "integer",
        "label": "Number of zones",
        "description": "Subcarrier groups; each is one parking-zone proxy",
        "default": 4,
        "min": 1,
        "max": 8,
        "cli_arg": "--zones"
      },
      {
        "key": "threshold",
        "type": "float",
        "label": "Occupancy threshold",
        "description": "Subcarrier-energy ratio above baseline-mean to count as occupied",
        "default": 0.4,
        "min": 0.1,
        "max": 1.0,
        "step": 0.05,
        "cli_arg": "--threshold"
      }
    ],
    "sha256": "15709c92cdc4aac2b0fb3946825f420ca88e984c3e21b8cb81e95d9211a9d401",
    "binary_size": 461904
  },
  {
    "id": "presence-field",
    "name": "Presence Field",
    "category": "presence",
    "version": "0.1.1",
    "size_kb": 460,
    "difficulty": "medium",
    "description": "Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Owns UDP 5006 and relays vitals/feature packets to a loopback port so vitals cogs coexist.",
    "config": [
      {
        "key": "thresh",
        "type": "number",
        "label": "Presence threshold",
        "description": "Residual energy multiple over the empty-room floor required to declare a person present. On-seed testing read lower than the 4.0 default, so this is tunable per site.",
        "default": 4.0,
        "cli_arg": "--thresh",
        "min": 1.0,
        "max": 100.0
      },
      {
        "key": "quorum",
        "type": "integer",
        "label": "Node quorum",
        "description": "Number of nodes whose residual must exceed the threshold to declare presence (multi-node fusion). 1 = any node; 2+ = robust medical-grade N-of-M gate that rejects a single through-wall node.",
        "default": 1,
        "cli_arg": "--quorum",
        "min": 1,
        "max": 8
      },
      {
        "key": "modes",
        "type": "integer",
        "label": "Environmental modes",
        "description": "Number of top environmental eigenmodes projected out of the signal, per node.",
        "default": 8,
        "cli_arg": "--modes",
        "min": 1,
        "max": 32
      },
      {
        "key": "hold",
        "type": "integer",
        "label": "Presence hold",
        "description": "Seconds to keep presence latched true after the last detection.",
        "default": 5,
        "cli_arg": "--hold",
        "min": 1,
        "max": 120,
        "unit": "seconds"
      },
      {
        "key": "interval",
        "type": "integer",
        "label": "Evaluation interval",
        "description": "Seconds between presence evaluations.",
        "default": 1,
        "cli_arg": "--interval",
        "min": 1,
        "max": 60,
        "unit": "seconds"
      }
    ],
    "sha256": "4d4fda0af110e39f1bb08ff3168dd2013839c8713c21f6c963e85b9deeaac208",
    "binary_size": 471156,
    "csi_packet_types": [
      "raw"
    ],
    "source_sha": "08add39a38393ed0440670ece998b2bba109a29c"
  }
]
```


## Appendix L — Cog list embedded in the store page (`COGS` array: richer descriptions, events, hardware, input) — verbatim

Source: https://seed.cognitum.one/store (inline script)

> The store page says the embedded list is a fallback; versions/sizes here (e.g. hvac-presence v1.4.0/16 KB in its UI, v1.2.0/3 KB in the registry) differ from the live registry in Appendix K.

```js
[
  // Health & Medical
  {id:'sleep-apnea',name:'Sleep Apnea Detector',desc:'Detects obstructive/central sleep apnea via breathing cessation patterns',cat:'health',icon:'\u{1F634}',ver:'1.2.0',size:24,diff:'Medium',featured:false,
   full:'Monitors breathing patterns during sleep to detect obstructive and central sleep apnea events. Uses CSI amplitude variance to identify cessation periods.',
   events:['apnea_event','breathing_cessation','ahi_score'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},
  {id:'cardiac-arrhythmia',name:'Cardiac Arrhythmia',desc:'Irregular heartbeat, tachycardia, bradycardia detection via micro-motion',cat:'health',icon:'\u{1F493}',ver:'1.1.0',size:28,diff:'Hard',featured:false,
   full:'Detects cardiac rhythm anomalies through micro-motion analysis of chest wall movements captured via WiFi CSI.',
   events:['arrhythmia_detected','tachycardia','bradycardia','heart_rate'],hw:'ESP32-S3',input:'CSI micro-motion',repo:'cognitum-one/cogs'},
  {id:'respiratory-distress',name:'Respiratory Distress',desc:'Tachypnea, labored breathing, Cheyne-Stokes pattern recognition',cat:'health',icon:'\u{1F4A8}',ver:'1.0.1',size:22,diff:'Hard',featured:false,
   full:'Identifies respiratory distress patterns including tachypnea, labored breathing, and Cheyne-Stokes respiration through CSI breathing analysis.',
   events:['respiratory_distress','tachypnea','cheyne_stokes','breathing_rate'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},
  {id:'gait-analysis',name:'Gait Analysis',desc:'Parkinsonian gait, post-stroke asymmetry, fall-risk scoring',cat:'health',icon:'\u{1F6B6}',ver:'1.3.0',size:32,diff:'Hard',featured:false,
   full:'Analyzes walking patterns to detect Parkinsonian gait, post-stroke asymmetry, and generates fall-risk scores using temporal gait parameters.',
   events:['gait_score','fall_risk','asymmetry_detected','parkinsonian_gait'],hw:'ESP32-S3',input:'CSI motion, presence',repo:'cognitum-one/cogs'},
  {id:'seizure-detect',name:'Seizure Detection',desc:'Tonic-clonic seizure detection via rhythmic involuntary motion',cat:'health',icon:'\u{26A1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Detects tonic-clonic seizures through analysis of rhythmic involuntary motion patterns in CSI data. Triggers immediate alerts.',
   events:['seizure_detected','seizure_ended','alert'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'vital-trend',name:'Vital Trend',desc:'Long-term breathing/heart rate trending with NEWS2 scoring',cat:'health',icon:'\u{1F4C8}',ver:'1.1.0',size:18,diff:'Medium',featured:false,
   full:'Tracks breathing and heart rate over extended periods, computing NEWS2 early warning scores for clinical deterioration prediction.',
   events:['vital_trend','news2_score','trend_alert'],hw:'ESP32-S3',input:'CSI vitals',repo:'cognitum-one/cogs'},
  {id:'dream-stage',name:'Dream Stage',desc:'Sleep stage classification (REM/NREM/deep) from motion patterns',cat:'health',icon:'\u{1F319}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Classifies sleep stages including REM, NREM, and deep sleep using motion density and breathing rate patterns captured through WiFi CSI.',
   events:['sleep_stage','rem_detected','deep_sleep','sleep_quality'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},
  {id:'breathing-sync',name:'Breathing Sync',desc:'Multi-person breathing synchronization detection',cat:'health',icon:'\u{1F932}',ver:'0.8.0',size:20,diff:'Medium',featured:false,
   full:'Detects breathing synchronization between multiple people in a room, useful for meditation groups, therapy sessions, and research.',
   events:['sync_detected','sync_ratio','person_count'],hw:'ESP32-S3',input:'CSI breathing',repo:'cognitum-one/cogs'},

  // Security & Safety
  {id:'intrusion',name:'Intrusion Detection',desc:'Unauthorized human entry detection with zone awareness',cat:'security',icon:'\u{1F6A8}',ver:'2.0.0',size:16,diff:'Easy',featured:false,
   full:'Detects unauthorized human entry into monitored zones using CSI presence detection with configurable sensitivity and zone boundaries.',
   events:['intrusion_detected','zone_breach','alert'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'perimeter-breach',name:'Perimeter Breach',desc:'Multi-zone perimeter monitoring with directional detection',cat:'security',icon:'\u{1F6E1}',ver:'1.5.0',size:22,diff:'Medium',featured:false,
   full:'Monitors multiple perimeter zones with directional detection to identify approach direction and breach attempts.',
   events:['perimeter_breach','approach_detected','direction','zone_id'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'weapon-detect',name:'Weapon Detection',desc:'Metallic object detection via CSI amplitude anomalies',cat:'security',icon:'\u{1F50D}',ver:'0.7.0',size:30,diff:'Hard',featured:false,
   full:'Detects metallic objects through CSI amplitude anomaly analysis. Experimental capability for security screening augmentation.',
   events:['metallic_anomaly','amplitude_spike','alert'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'tailgating',name:'Tailgating',desc:'Multi-person rapid succession passage detection at entry points',cat:'security',icon:'\u{1F6AA}',ver:'1.2.0',size:18,diff:'Medium',featured:false,
   full:'Detects tailgating at access points by identifying multiple persons passing in rapid succession through a monitored doorway.',
   events:['tailgate_detected','person_count','passage_interval'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'loitering',name:'Loitering',desc:'Prolonged stationary presence detection with time thresholds',cat:'security',icon:'\u{23F1}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Detects prolonged stationary presence in monitored zones, triggering alerts when configurable dwell time thresholds are exceeded.',
   events:['loitering_detected','dwell_time','zone_id'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'panic-motion',name:'Panic Motion',desc:'High-energy erratic movement detection for emergency response',cat:'security',icon:'\u{1F3C3}',ver:'1.1.0',size:16,diff:'Medium',featured:false,
   full:'Identifies high-energy erratic movement patterns indicative of panic, fights, or emergency situations requiring immediate response.',
   events:['panic_detected','energy_level','motion_pattern','alert'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'prompt-shield',name:'Prompt Shield',desc:'CSI signal integrity verification vs replay/injection attacks',cat:'security',icon:'\u{1F6E1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Verifies CSI signal integrity to detect replay attacks and injection attempts that could fool other cogs into false readings.',
   events:['integrity_violation','replay_detected','injection_attempt'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'behavioral-profiler',name:'Behavioral Profiler',desc:'Behavioral anomaly scoring from routine pattern deviation',cat:'security',icon:'\u{1F9E0}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Builds behavioral baselines and scores anomalies based on deviation from learned routine patterns over time.',
   events:['anomaly_score','routine_deviation','profile_update'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},

  // Smart Building
  {id:'occupancy-zones',name:'Occupancy Zones',desc:'Zone-level occupancy mapping for space utilization',cat:'building',icon:'\u{1F3E2}',ver:'2.1.0',size:18,diff:'Easy',featured:false,
   full:'Maps occupancy at zone level for space utilization analytics. Supports multiple zones per seed with configurable boundaries.',
   events:['zone_occupancy','total_count','utilization_pct'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'hvac-presence',name:'HVAC Presence',desc:'HVAC control integration with arrival/departure prediction',cat:'building',icon:'\u{2744}',ver:'1.4.0',size:16,diff:'Easy',featured:false,
   full:'Integrates with HVAC systems to optimize heating/cooling based on presence detection with arrival and departure prediction.',
   events:['presence_changed','arrival_predicted','departure_predicted','hvac_signal'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'lighting-zones',name:'Lighting Zones',desc:'Presence-triggered zone lighting with dimming profiles',cat:'building',icon:'\u{1F4A1}',ver:'1.2.0',size:14,diff:'Easy',featured:false,
   full:'Controls zone lighting based on presence with configurable dimming profiles, timeout periods, and ambient light awareness.',
   events:['light_on','light_off','dim_level','zone_id'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'elevator-count',name:'Elevator Count',desc:'Real-time occupant counting in elevator cabs',cat:'building',icon:'\u{1F6D7}',ver:'1.0.0',size:16,diff:'Medium',featured:false,
   full:'Counts occupants in elevator cabs in real-time for capacity management and compliance with load limits.',
   events:['occupant_count','capacity_warning','door_event'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'meeting-room',name:'Meeting Room',desc:'Meeting state tracking with room utilization analytics',cat:'building',icon:'\u{1F4CB}',ver:'1.3.0',size:18,diff:'Easy',featured:false,
   full:'Tracks meeting room state (empty, occupied, in-meeting) with utilization analytics and no-show detection.',
   events:['room_state','utilization','no_show','meeting_end'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'energy-audit',name:'Energy Audit',desc:'Occupancy schedule learning for building energy optimization',cat:'building',icon:'\u{1F50B}',ver:'1.0.0',size:22,diff:'Medium',featured:false,
   full:'Learns occupancy schedules over time to generate energy optimization recommendations and integrate with BMS systems.',
   events:['schedule_learned','energy_recommendation','occupancy_pattern'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},

  // Retail & Hospitality
  {id:'queue-length',name:'Queue Length',desc:"Queue estimation + wait time prediction via Little's Law",cat:'retail',icon:'\u{1F465}',ver:'1.1.0',size:18,diff:'Medium',featured:false,
   full:"Estimates queue length and predicts wait times using Little's Law applied to CSI presence and motion data at service points.",
   events:['queue_length','wait_time','service_rate','alert'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'dwell-heatmap',name:'Dwell Heatmap',desc:'Dwell time per zone for customer engagement analysis',cat:'retail',icon:'\u{1F5FA}',ver:'1.0.0',size:20,diff:'Medium',featured:false,
   full:'Generates dwell time heatmaps per zone to analyze customer engagement patterns and optimize store layouts.',
   events:['dwell_time','zone_heatmap','engagement_score'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'customer-flow',name:'Customer Flow',desc:'Bidirectional foot traffic counting with entry/exit tracking',cat:'retail',icon:'\u{1F6B6}',ver:'1.5.0',size:16,diff:'Easy',featured:false,
   full:'Counts foot traffic bidirectionally at entry/exit points with time-series data for peak analysis and conversion tracking.',
   events:['entry_count','exit_count','net_occupancy','peak_detected'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'table-turnover',name:'Table Turnover',desc:'Restaurant table occupancy state tracking and analytics',cat:'retail',icon:'\u{1F37D}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Tracks restaurant table states (empty, seated, eating, waiting for check) with turnover rate analytics.',
   events:['table_state','turnover_rate','occupancy_pct','avg_duration'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'shelf-engagement',name:'Shelf Engagement',desc:'Customer product interaction and browsing detection',cat:'retail',icon:'\u{1F6D2}',ver:'0.8.0',size:22,diff:'Medium',featured:false,
   full:'Detects customer interaction with product shelves including browsing duration, reach events, and engagement scoring.',
   events:['shelf_interaction','browse_time','reach_event','engagement_score'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},

  // Industrial
  {id:'forklift-proximity',name:'Forklift Proximity',desc:'Pedestrian-forklift proximity alerts (LIFE SAFETY)',cat:'industrial',icon:'\u{26A0}',ver:'2.0.0',size:18,diff:'Medium',featured:false,
   full:'LIFE SAFETY system: Alerts when pedestrians enter proximity zones around forklifts. Configurable warning and danger zones.',
   events:['proximity_warning','danger_zone','alert','distance'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'confined-space',name:'Confined Space',desc:'Worker presence/vital monitoring per OSHA requirements',cat:'industrial',icon:'\u{1F477}',ver:'1.2.0',size:24,diff:'Hard',featured:false,
   full:'Monitors worker presence and vital signs in confined spaces per OSHA requirements. Tracks entry/exit and breathing patterns.',
   events:['worker_present','vital_alert','entry','exit','breathing_rate'],hw:'ESP32-S3',input:'CSI presence, breathing',repo:'cognitum-one/cogs'},
  {id:'clean-room',name:'Clean Room',desc:'Personnel count for ISO 14644 cleanroom compliance',cat:'industrial',icon:'\u{1F9EA}',ver:'1.0.0',size:14,diff:'Easy',featured:false,
   full:'Counts personnel in cleanroom environments for ISO 14644 compliance. Alerts when maximum occupancy limits are approached.',
   events:['personnel_count','limit_warning','compliance_status'],hw:'ESP32-S3',input:'CSI presence',repo:'cognitum-one/cogs'},
  {id:'livestock-monitor',name:'Livestock Monitor',desc:'Animal presence, breathing patterns, and escape detection',cat:'industrial',icon:'\u{1F404}',ver:'0.9.0',size:20,diff:'Medium',featured:false,
   full:'Monitors livestock presence, breathing patterns for health, and detects escape events in agricultural settings.',
   events:['animal_present','breathing_anomaly','escape_detected','count'],hw:'ESP32-S3',input:'CSI presence, breathing',repo:'cognitum-one/cogs'},
  {id:'structural-vibration',name:'Structural Vibration',desc:'Seismic activity, mechanical resonance detection',cat:'industrial',icon:'\u{1F3D7}',ver:'0.7.0',size:26,diff:'Hard',featured:false,
   full:'Detects structural vibrations including seismic activity and mechanical resonance using CSI phase variance analysis.',
   events:['vibration_detected','resonance_alert','magnitude','frequency'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},

  // Research & Exotic
  {id:'emotion-detect',name:'Emotion Detection',desc:'Arousal, stress, calm inference from gait + breathing',cat:'research',icon:'\u{1F60A}',ver:'0.6.0',size:30,diff:'Hard',featured:false,
   full:'Infers emotional states (arousal, stress, calm) from combined gait analysis and breathing pattern features. Experimental.',
   events:['emotion_state','arousal_level','stress_score','valence'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},
  {id:'gesture-language',name:'Gesture Language',desc:'Sign language recognition via Dynamic Time Warping',cat:'research',icon:'\u{1F91F}',ver:'0.5.0',size:28,diff:'Hard',featured:false,
   full:'Recognizes sign language gestures using DTW template matching against WiFi CSI motion signatures.',
   events:['gesture_recognized','confidence','template_id'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'music-conductor',name:'Music Conductor',desc:'Conductor gesture recognition for BPM, dynamics control',cat:'research',icon:'\u{1F3B5}',ver:'0.4.0',size:24,diff:'Hard',featured:false,
   full:'Recognizes conductor gestures to extract BPM, dynamics (forte/piano), and beat patterns for music performance applications.',
   events:['bpm','dynamics','beat','gesture_type'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'plant-growth',name:'Plant Growth',desc:'Plant presence + growth rate + circadian phase tracking',cat:'research',icon:'\u{1F331}',ver:'0.5.0',size:18,diff:'Medium',featured:false,
   full:'Monitors plant presence and estimates growth rate through CSI signal changes. Tracks circadian rhythm phases.',
   events:['growth_rate','circadian_phase','presence','height_estimate'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'ghost-hunter',name:'Ghost Hunter',desc:'Anomaly detection via attractor-based environmental baseline',cat:'research',icon:'\u{1F47B}',ver:'0.3.0',size:22,diff:'Medium',featured:false,
   full:'Detects environmental anomalies by building attractor-based baselines and flagging deviations. Entertainment/research use.',
   events:['anomaly_detected','deviation_score','baseline_shift'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'rain-detect',name:'Rain Detection',desc:'Rainfall onset, intensity classification, cessation detection',cat:'research',icon:'\u{1F327}',ver:'0.6.0',size:16,diff:'Medium',featured:false,
   full:'Detects rainfall through CSI signal analysis of environmental reflections. Classifies intensity and detects cessation.',
   events:['rain_onset','rain_intensity','rain_cessation'],hw:'ESP32-S3',input:'CSI amplitude',repo:'cognitum-one/cogs'},
  {id:'time-crystal',name:'Time Crystal',desc:'Period-doubling temporal symmetry breaking detection',cat:'research',icon:'\u{1F48E}',ver:'0.2.0',size:32,diff:'Hard',featured:false,
   full:'Detects period-doubling phenomena and temporal symmetry breaking patterns in CSI time series. Theoretical physics research tool.',
   events:['period_doubling','symmetry_break','temporal_pattern'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'hyperbolic-space',name:'Hyperbolic Space',desc:'Poincare ball hierarchical embeddings for spatial data',cat:'research',icon:'\u{1F30C}',ver:'0.4.0',size:28,diff:'Hard',featured:false,
   full:'Maps spatial relationships into hyperbolic (Poincare ball) space for hierarchical embedding of room topology and motion paths.',
   events:['embedding_updated','hierarchy_detected','curvature'],hw:'ESP32-S3',input:'CSI spatial',repo:'cognitum-one/cogs'},
  {id:'happiness-score',name:'Happiness Score',desc:'Composite well-being from gait energy + affect inference',cat:'research',icon:'\u{1F31F}',ver:'0.3.0',size:24,diff:'Hard',featured:false,
   full:'Computes a composite happiness/well-being score from gait energy, movement fluidity, and breathing-based affect inference.',
   events:['happiness_score','gait_energy','affect_state','wellbeing'],hw:'ESP32-S3',input:'CSI motion, breathing',repo:'cognitum-one/cogs'},

  // Signal Intelligence
  {id:'flash-attention',name:'Flash Attention',desc:'Spatial focus via attention on subcarrier groups',cat:'signal',icon:'\u{26A1}',ver:'1.0.0',size:20,diff:'Hard',featured:false,
   full:'Applies flash attention mechanisms to subcarrier groups for spatial focusing, improving signal-to-noise ratio in dense environments.',
   events:['attention_map','focus_zone','snr_improvement'],hw:'ESP32-S3',input:'CSI subcarriers',repo:'cognitum-one/cogs'},
  {id:'temporal-compress',name:'Temporal Compress',desc:'Multi-tier history compression for efficient storage',cat:'signal',icon:'\u{1F4BE}',ver:'1.1.0',size:16,diff:'Medium',featured:false,
   full:'Compresses temporal CSI history using multi-tier storage: raw (recent), summarized (medium), statistical (long-term).',
   events:['compression_event','tier_promotion','storage_saved'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'coherence-gate',name:'Coherence Gate',desc:'Adaptive gating based on subcarrier coherence scores',cat:'signal',icon:'\u{1F50F}',ver:'1.0.0',size:18,diff:'Hard',featured:false,
   full:'Gates CSI data through coherence scoring, filtering unreliable subcarriers and adapting thresholds to environmental conditions.',
   events:['coherence_score','gate_state','filtered_pct'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'sparse-recovery',name:'Sparse Recovery',desc:'Compressed sensing recovery of lost/corrupted subcarriers',cat:'signal',icon:'\u{1F9E9}',ver:'0.8.0',size:24,diff:'Hard',featured:false,
   full:'Recovers lost or corrupted subcarrier data using compressed sensing techniques for improved signal reliability.',
   events:['recovery_complete','subcarriers_recovered','quality_score'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'person-matching',name:'Person Matching',desc:'Multi-person identity matching via minimum-cut graph',cat:'signal',icon:'\u{1F465}',ver:'0.9.0',size:26,diff:'Hard',featured:false,
   full:'Matches person identities across sessions using minimum-cut graph partitioning of CSI motion signatures.',
   events:['person_matched','identity_score','graph_partition'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'optimal-transport',name:'Optimal Transport',desc:'Wasserstein distance for geometric motion comparison',cat:'signal',icon:'\u{1F4D0}',ver:'0.7.0',size:22,diff:'Hard',featured:false,
   full:'Uses Wasserstein (Earth Mover) distance for geometric comparison of motion distributions across time windows.',
   events:['wasserstein_distance','distribution_shift','motion_similarity'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},

  // AI & Learning
  {id:'dtw-gesture-learn',name:'DTW Gesture Learn',desc:'Online gesture template learning with user enrollment',cat:'ai',icon:'\u{270B}',ver:'1.2.0',size:20,diff:'Medium',featured:false,
   full:'Learns custom gesture templates online through user enrollment. Uses DTW for template matching and adaptation.',
   events:['gesture_learned','template_updated','recognition_event'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'anomaly-attractor',name:'Anomaly Attractor',desc:'Attractor-based anomaly detection with Lyapunov exponents',cat:'ai',icon:'\u{1F300}',ver:'0.9.0',size:28,diff:'Hard',featured:false,
   full:'Builds attractor models of normal behavior and detects anomalies using Lyapunov exponent analysis for chaos quantification.',
   events:['anomaly_detected','lyapunov_exponent','attractor_state'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'meta-adapt',name:'Meta Adapt',desc:'Self-adjusting algorithm parameters via meta-learning',cat:'ai',icon:'\u{1F9EC}',ver:'0.8.0',size:22,diff:'Hard',featured:false,
   full:'Meta-learning system that automatically adjusts algorithm parameters based on environment changes and performance feedback.',
   events:['param_adjusted','performance_score','adaptation_event'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'ewc-lifelong',name:'EWC Lifelong',desc:'Elastic Weight Consolidation for lifelong learning',cat:'ai',icon:'\u{1F9E0}',ver:'0.7.0',size:24,diff:'Hard',featured:false,
   full:'Implements Elastic Weight Consolidation to prevent catastrophic forgetting when learning new tasks on-device.',
   events:['weight_consolidated','task_learned','fisher_updated'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'pagerank-influence',name:'PageRank Influence',desc:'Social dominance scoring in multi-person scenarios',cat:'ai',icon:'\u{1F451}',ver:'0.6.0',size:18,diff:'Medium',featured:false,
   full:'Applies PageRank-style influence scoring to multi-person interaction graphs derived from CSI motion patterns.',
   events:['influence_score','rank_changed','interaction_graph'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'micro-hnsw',name:'Micro HNSW',desc:'On-device WiFi fingerprinting index (11.8 KB footprint)',cat:'ai',icon:'\u{1F4CD}',ver:'1.0.0',size:12,diff:'Medium',featured:false,
   full:'Hierarchical Navigable Small World graph for on-device WiFi fingerprinting. Only 11.8 KB memory footprint.',
   events:['fingerprint_matched','location_estimate','index_updated'],hw:'ESP32-S3',input:'CSI fingerprint',repo:'cognitum-one/cogs'},
  {id:'spiking-tracker',name:'Spiking Tracker',desc:'Spiking neural network tracking with temporal coding',cat:'ai',icon:'\u{1F50C}',ver:'0.5.0',size:26,diff:'Hard',featured:false,
   full:'Implements spiking neural network for energy-efficient person tracking using temporal spike coding of CSI events.',
   events:['spike_event','track_updated','person_id','energy_saved'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'pattern-sequence',name:'Pattern Sequence',desc:'Routine/pattern detection via Longest Common Subsequence',cat:'ai',icon:'\u{1F504}',ver:'0.8.0',size:18,diff:'Medium',featured:false,
   full:'Detects recurring routines and behavioral patterns using Longest Common Subsequence analysis on event streams.',
   events:['pattern_detected','routine_match','sequence_score'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'temporal-logic',name:'Temporal Logic Guard',desc:'LTL verification on continuous event streams',cat:'ai',icon:'\u{1F6E1}',ver:'0.6.0',size:20,diff:'Hard',featured:false,
   full:'Applies Linear Temporal Logic verification on event streams to enforce safety and liveness properties.',
   events:['property_violated','property_satisfied','guard_state'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'goap-autonomy',name:'GOAP Autonomy',desc:'Goal-Oriented Action Planning for autonomous decisions',cat:'ai',icon:'\u{1F3AF}',ver:'0.5.0',size:30,diff:'Hard',featured:false,
   full:'Implements Goal-Oriented Action Planning for autonomous decision-making based on environmental state from CSI.',
   events:['goal_set','plan_generated','action_executed','goal_achieved'],hw:'ESP32-S3',input:'CSI state',repo:'cognitum-one/cogs'},

  // Developer Tools
  {id:'gesture',name:'Gesture',desc:'Core DTW gesture recognition engine with template management',cat:'developer',icon:'\u{1F528}',ver:'2.0.0',size:16,diff:'Easy',featured:false,
   full:'Core gesture recognition engine using Dynamic Time Warping. Provides template management, matching, and confidence scoring.',
   events:['gesture_match','confidence','template_id'],hw:'ESP32-S3',input:'CSI motion',repo:'cognitum-one/cogs'},
  {id:'coherence',name:'Coherence',desc:'Multi-subcarrier phase coherence analysis library',cat:'developer',icon:'\u{1F517}',ver:'1.5.0',size:14,diff:'Medium',featured:false,
   full:'Library for computing multi-subcarrier phase coherence. Foundation for environment quality assessment and signal gating.',
   events:['coherence_score','quality_report'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'adversarial',name:'Adversarial',desc:'Signal consistency and anomaly detection for CSI integrity',cat:'developer',icon:'\u{1F50D}',ver:'1.0.0',size:18,diff:'Medium',featured:false,
   full:'Detects signal consistency anomalies that may indicate adversarial interference, replay attacks, or hardware faults.',
   events:['anomaly_detected','consistency_score','integrity_alert'],hw:'ESP32-S3',input:'CSI raw',repo:'cognitum-one/cogs'},
  {id:'rag-local',name:'RVF',desc:'RVF container format utilities for data packaging',cat:'developer',icon:'\u{1F4E6}',ver:'1.3.0',size:12,diff:'Easy',featured:false,
   full:'Utilities for working with the RVF (RuVector Format) container format. Pack, unpack, validate, and stream RVF data.',
   events:['rvf_packed','rvf_unpacked','validation_result'],hw:'ESP32-S3',input:'RVF data',repo:'cognitum-one/cogs'},
  {id:'occupancy-zones',name:'Occupancy',desc:'Room occupancy estimation from presence and motion fusion',cat:'developer',icon:'\u{1F3E0}',ver:'1.8.0',size:14,diff:'Easy',featured:false,
   full:'Estimates room occupancy count by fusing presence detection and motion analysis data from CSI.',
   events:['occupancy_count','room_state','confidence'],hw:'ESP32-S3',input:'CSI presence, motion',repo:'cognitum-one/cogs'},
  {id:'quantum-coherence',name:'Quantum Coherence',desc:'Quantum state model with Bloch sphere visualization',cat:'developer',icon:'\u{269B}',ver:'0.4.0',size:24,diff:'Hard',featured:false,
   full:'Models CSI signal states as quantum states on the Bloch sphere for novel analysis approaches. Research/experimental.',
   events:['state_vector','bloch_coords','coherence_length'],hw:'ESP32-S3',input:'CSI phase',repo:'cognitum-one/cogs'},
  {id:'interference-search',name:'Interference Search',desc:'Grover-inspired multi-hypothesis parallel search',cat:'developer',icon:'\u{1F50E}',ver:'0.3.0',size:20,diff:'Hard',featured:false,
   full:'Applies Grover-inspired amplitude amplification for parallel hypothesis testing on CSI feature spaces.',
   events:['hypothesis_found','search_iterations','amplitude'],hw:'ESP32-S3',input:'CSI features',repo:'cognitum-one/cogs'},
  {id:'psycho-symbolic',name:'Psycho-Symbolic',desc:'Knowledge graph reasoning with 14+ inference styles',cat:'developer',icon:'\u{1F9E9}',ver:'0.5.0',size:32,diff:'Hard',featured:false,
   full:'Knowledge graph reasoning engine supporting 14+ inference styles for complex environmental understanding.',
   events:['inference_result','graph_updated','reasoning_path'],hw:'ESP32-S3',input:'CSI events',repo:'cognitum-one/cogs'},
  {id:'self-healing-mesh',name:'Self-Healing Mesh',desc:'Multi-node ESP32 mesh resilience and auto-recovery',cat:'developer',icon:'\u{1F310}',ver:'1.0.0',size:22,diff:'Medium',featured:false,
   full:'Provides mesh networking resilience for multi-ESP32 deployments with automatic node recovery and route repair.',
   events:['node_joined','node_lost','route_repaired','mesh_health'],hw:'ESP32-S3 (multiple)',input:'CSI + mesh',repo:'cognitum-one/cogs'},

  // Swarm
  {id:'swarm-mesh-manager',name:'Swarm Mesh Manager',desc:'Discover, configure, and monitor seed mesh peers',cat:'swarm',icon:'\u{1F310}',ver:'1.0.0',size:12,diff:'Easy',featured:true,
   full:'Complete mesh management: auto-discover peers on the network, configure mesh passwords, monitor peer health, view sync status. Dashboard shows all seeds in your swarm.',
   events:['peer_discovered','peer_online','peer_offline','mesh_configured'],hw:'None (WiFi only)',input:'Network',repo:'cognitum-one/cogs'},
  {id:'swarm-delta-sync',name:'Swarm Delta Sync',desc:'Automatic bi-directional vector store sync across peers',cat:'swarm',icon:'\u{1F504}',ver:'1.0.0',size:8,diff:'Medium',featured:false,
   full:'Continuous delta sync between mesh peers. Only sends changed vectors since last sync epoch. Conflict resolution, bandwidth optimization, configurable sync interval.',
   events:['sync_started','sync_complete','conflict_resolved','vectors_synced'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-distributed-store',name:'Distributed Vector Store',desc:'Shard vectors across seeds with consistent hashing',cat:'swarm',icon:'\u{1F4CA}',ver:'1.0.0',size:14,diff:'Hard',featured:false,
   full:'Distributed vector store using consistent hashing. Query any seed, get results from all peers. Automatic shard rebalancing when seeds join/leave.',
   events:['shard_assigned','query_distributed','rebalance_started','rebalance_complete'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-cluster-monitor',name:'Cluster Health Monitor',desc:'Real-time dashboard of all seeds in the swarm',cat:'swarm',icon:'\u{1F4DF}',ver:'1.0.0',size:6,diff:'Easy',featured:false,
   full:'Monitor all seeds: uptime, vector count, CPU temperature, WiFi signal, disk usage, installed cogs. Alerts when a seed goes offline or exceeds thresholds.',
   events:['seed_online','seed_offline','threshold_exceeded','health_report'],hw:'None (WiFi only)',input:'Network',repo:'cognitum-one/cogs'},
  {id:'swarm-deploy',name:'Swarm Deploy',desc:'Install/uninstall cogs across all peers simultaneously',cat:'swarm',icon:'\u{1F680}',ver:'1.0.0',size:10,diff:'Medium',featured:false,
   full:'Deploy cogs to the entire swarm with one click. Staged rollout with health checks between batches. Rollback if any seed fails.',
   events:['deploy_started','seed_updated','deploy_complete','rollback_triggered'],hw:'None (WiFi only)',input:'Cog Store API',repo:'cognitum-one/cogs'},
  {id:'swarm-witness-federation',name:'Witness Chain Federation',desc:'Federate witness chains across seeds for distributed audit',cat:'swarm',icon:'\u{1F512}',ver:'1.0.0',size:12,diff:'Hard',featured:false,
   full:'Cross-seed witness chain attestation. Every mutation on any seed is witnessed by peers. Tamper detection across the entire swarm. Distributed audit trail.',
   events:['witness_federated','tamper_detected','chain_verified','attestation_complete'],hw:'None (WiFi only)',input:'Witness chain',repo:'cognitum-one/cogs'},
  {id:'swarm-load-balancer',name:'Swarm Load Balancer',desc:'Distribute queries across mesh peers by load and latency',cat:'swarm',icon:'\u{2696}',ver:'1.0.0',size:10,diff:'Medium',featured:false,
   full:'Smart query routing across mesh peers. Routes based on current CPU load, network latency, and vector count. Automatic failover if a seed goes down.',
   events:['query_routed','failover_triggered','load_rebalanced'],hw:'None (WiFi only)',input:'API queries',repo:'cognitum-one/cogs'},
  {id:'swarm-backup-restore',name:'Swarm Backup & Restore',desc:'Automatic redundant backup across 2+ seeds',cat:'swarm',icon:'\u{1F4BE}',ver:'1.0.0',size:8,diff:'Easy',featured:false,
   full:'Continuous backup of vector store to peer seeds. Configurable redundancy (2x, 3x). One-click restore from any peer. Never lose data even if a seed dies.',
   events:['backup_started','backup_complete','restore_initiated','restore_complete'],hw:'None (WiFi only)',input:'Vector store',repo:'cognitum-one/cogs'},
  {id:'swarm-consensus',name:'Swarm Consensus',desc:'Byzantine fault-tolerant consensus for critical operations',cat:'swarm',icon:'\u{1F91D}',ver:'1.0.0',size:16,diff:'Hard',featured:false,
   full:'Raft-based leader election with Byzantine fault tolerance. Quorum-based writes ensure consistency across the swarm. Split-brain protection.',
   events:['leader_elected','quorum_reached','write_committed','split_brain_detected'],hw:'None (WiFi only)',input:'Consensus protocol',repo:'cognitum-one/cogs'},
  {id:'swarm-edge-orchestrator',name:'Edge Orchestrator',desc:'Coordinate ESP32 nodes across the mesh',cat:'swarm',icon:'\u{1F3AF}',ver:'1.0.0',size:14,diff:'Hard',featured:false,
   full:'Assign ESP32 CSI nodes to seeds, balance CSI processing load, manage ESP32 firmware updates over-the-air across the entire mesh.',
   events:['node_assigned','load_balanced','firmware_updated','coverage_optimized'],hw:'ESP32-S3 (multiple)',input:'CSI nodes',repo:'cognitum-one/cogs'},
  {id:'swarm-mqtt-bridge',name:'MQTT Bridge',desc:'Bridge events between seeds via MQTT topic routing',cat:'swarm',icon:'\u{1F4E8}',ver:'1.0.0',size:6,diff:'Easy',featured:false,
   full:'Subscribe to events from any seed in the mesh. Topic-based routing and filtering. Bridge to external MQTT brokers for smart home integration.',
   events:['message_bridged','topic_subscribed','broker_connected'],hw:'None (WiFi only)',input:'Events',repo:'cognitum-one/cogs'},

  // Featured pseudo-entries (for scrollToCog)
  {id:'ruview-densepose',name:'RuView WiFi DensePose',desc:'See through walls with WiFi. 17-keypoint pose estimation, vital signs, no cameras.',cat:'research',icon:'\u{1F4E1}',ver:'2.0.0',size:48,diff:'Hard',featured:true,
   full:'Full-body 17-keypoint pose estimation through walls using WiFi CSI. Includes vital signs monitoring, activity recognition, and multi-person tracking. No cameras, no wearables, complete privacy preservation.',
   events:['pose_keypoints','vital_signs','activity','person_count','fall_detected'],hw:'ESP32-S3 (2+ recommended)',input:'CSI dense',repo:'cognitum-one/cogs'},
  {id:'neural-trader',name:'Neural Trader',desc:'Edge market analysis with temporal pattern recognition and signal fusion.',cat:'ai',icon:'\u{1F4C8}',ver:'1.5.0',size:36,diff:'Hard',featured:true,
   full:'On-device market analysis using temporal pattern recognition, multi-timeframe signal fusion, and anomaly-based trade signal generation.',
   events:['signal_generated','pattern_detected','anomaly_score','trade_recommendation'],hw:'ESP32-S3',input:'Market data stream',repo:'cognitum-one/cogs'},
  {id:'health-monitor',name:'Health Monitor',desc:'Contactless vital signs: breathing, heart rate, sleep apnea, fall detection.',cat:'health',icon:'\u{1F49A}',ver:'2.2.0',size:32,diff:'Medium',featured:true,
   full:'Comprehensive contactless health monitoring suite. Tracks breathing rate, heart rate, detects sleep apnea events, and provides fall detection with automatic alerting.',
   events:['breathing_rate','heart_rate','apnea_event','fall_detected','vital_alert'],hw:'ESP32-S3',input:'CSI vitals',repo:'cognitum-one/cogs'}
]
```

### Legacy per-category config fields embedded in the store page (`CONFIG_FIELDS`) — verbatim

```js
{
  health: [
    {key:'sensitivity',label:'Sensitivity',type:'select',options:['low','medium','high'],def:'medium'},
    {key:'alert_enabled',label:'Alerts Enabled',type:'toggle',def:true},
    {key:'threshold',label:'Threshold',type:'range',min:1,max:100,step:1,def:50},
    {key:'report_interval',label:'Report Interval (sec)',type:'range',min:10,max:600,step:10,def:60}
  ],
  security: [
    {key:'alert_level',label:'Alert Level',type:'range',min:1,max:5,step:1,def:3},
    {key:'zone_count',label:'Zone Count',type:'range',min:1,max:8,step:1,def:4},
    {key:'cooldown_seconds',label:'Cooldown (sec)',type:'range',min:10,max:300,step:10,def:60},
    {key:'armed',label:'Armed',type:'toggle',def:true}
  ],
  building: [
    {key:'occupancy_threshold',label:'Occupancy Threshold',type:'range',min:1,max:50,step:1,def:20},
    {key:'hvac_delay_minutes',label:'HVAC Delay (min)',type:'range',min:1,max:30,step:1,def:5},
    {key:'lighting_fade_seconds',label:'Lighting Fade (sec)',type:'range',min:5,max:60,step:5,def:15}
  ],
  retail: [
    {key:'queue_alert_threshold',label:'Queue Alert Threshold',type:'range',min:1,max:20,step:1,def:8},
    {key:'dwell_zone_grid',label:'Dwell Zone Grid',type:'select',options:['2x2','3x3','4x4'],def:'3x3'},
    {key:'flow_direction',label:'Flow Direction',type:'select',options:['in','out','both'],def:'both'}
  ],
  industrial: [
    {key:'proximity_meters',label:'Proximity (meters)',type:'range',min:1,max:10,step:1,def:3},
    {key:'compliance_mode',label:'Compliance Mode',type:'select',options:['osha','iso','custom'],def:'osha'},
    {key:'shift_hours',label:'Shift Hours',type:'select',options:['8','10','12'],def:'8'}
  ],
  research: [
    {key:'learning_rate',label:'Learning Rate',type:'range',min:0.001,max:0.1,step:0.001,def:0.01},
    {key:'export_interval',label:'Export Interval (sec)',type:'range',min:60,max:3600,step:60,def:300},
    {key:'model_complexity',label:'Model Complexity',type:'select',options:['simple','standard','complex'],def:'standard'}
  ],
  signal: [
    {key:'attention_heads',label:'Attention Heads',type:'select',options:['2','4','8'],def:'4'},
    {key:'compression_tiers',label:'Compression Tiers',type:'select',options:['2','3','4'],def:'3'},
    {key:'gate_threshold',label:'Gate Threshold',type:'range',min:0.1,max:0.9,step:0.05,def:0.5}
  ],
  ai: [
    {key:'learning_rate',label:'Learning Rate',type:'range',min:0.001,max:0.1,step:0.001,def:0.01},
    {key:'ewc_lambda',label:'EWC Lambda',type:'range',min:0.1,max:100,step:0.1,def:5},
    {key:'max_templates',label:'Max Templates',type:'range',min:10,max:1000,step:10,def:100}
  ],
  developer: [
    {key:'log_level',label:'Log Level',type:'select',options:['debug','info','warn','error'],def:'info'},
    {key:'benchmark_mode',label:'Benchmark Mode',type:'toggle',def:false},
    {key:'profiling',label:'Profiling',type:'toggle',def:false}
  ]
}
```


## Appendix M — Cog UI demo pages for presence / occupancy related cogs — full text

Source: https://seed.cognitum.one/cogs/ui/{id}

> These are static demo dashboards; values such as "17.4% energy savings", "arrival MAE 5.2 min" are baked-in demo numbers on a page with no backend, not measurements.

### Cog UI: `hvac-presence`

Source: https://seed.cognitum.one/cogs/ui/hvac-presence

      HVAC Presence — Cognitum Cog

 Cognitum/HVAC Presencev1.4.0
  Overview Presence Predictions HVAC Control Events Settings

#### HVAC Presence

HVAC control integration with arrival/departure prediction. CSI-based occupancy inference on ESP32-S3 feeds setpoint adjustments before you walk through the door.

###### Cog status running

cognitum-one/cogs/src/cogs/hvac-presence · ESP32-S3 · CSI presence input · 16 KB

Pause
Restart

Presence

—

confidence —

HVAC Mode

Auto

cooling · 22.0°C

Next Predicted

—

— · — confidence

Energy savings

17.4%

vs always-on baseline (7d)

CSI Quality

—

SNR — dB

Occupancy probability (24h) live

Rolling presence belief from CSI inference

24h
12h
6h
1h

 Occupancy probability HVAC active

Current state

Heat pump · zone living

 cooling

22.0°

current

set 22.0°C

 humidity 42% target 22.0°C fan auto

Recent activity

Last 12 events from the cog

View all →

Zones

Per-zone occupancy from CSI signature

Recalibrate

CSI signal quality live

Last 5 minutes · subcarrier amplitude

Amplitude
SNR
Phase

 subcarrier 12 subcarrier 28 subcarrier 47

24-hour occupancy compass

7d · concentric rings = days · angle = hour

Occupancy
HVAC duty

Arrival / departure forecast live

Next 12 hours · model confidence band

12h
6h
3h

 Occupied period Vacant period Arrival transition Departure transition

Upcoming events

Predicted arrivals & departures

Re-run model

Model accuracy
 7d

 arrival MAE 5.2 min departure MAE 7.8 min

Lead time

12 min

avg pre-arrival HVAC ramp

<input name=lead-slider placeholder=None value='12'>

 0 min30 min

Model

 name tiny-lstm-presence params 14.2k trained 2d 4h ago device esp32-s3 / RVF

Retrain
Export

Live control

Setpoint, mode, fan

 following schedule

MODECOOL

FANAUTO

COMPON

DUTY42%

22.0°

setpoint

current 22.0°C

+ 0.5°C
22.0 °C

- 0.5°C

Mode

Heat
Cool
Auto
Fan only
Off

Fan

Auto
Low
Med
High

Temperature trend live

Setpoint vs measured · last 6 hours

 Measured Setpoint Compressor on

Pre-conditioning

Auto pre-condition

Ramp HVAC ahead of predicted arrival

Departure setback

Relax setpoint after predicted departure

Min confidence

Only act on predictions above

<input name=conf-slider placeholder=None value='78'> 78%

Override

Hold setpoint for a fixed duration. The cog will resume schedule after.

30 min
1 h
2 h
Cancel

 status no override

Schedule (today)

+ Add block

Event log

Live stream from cog · 0 events

Pause
Clear
Export JSON

All
presence_changed
arrival_predicted
departure_predicted
hvac_signal

Hardware

Device

ESP32-S3 · 8MB PSRAM

 connected

CSI sample rate

Hz, packets per second

<input name=set-rate placeholder=None value='100'>

Subcarriers

Active subcarriers in window

<input name=set-subc placeholder=None value='52'>

HVAC bridge

Relay protocol

24V relay
IR (Daikin)
Modbus RTU
Zigbee

Detection

Sensitivity

Lower = fewer false positives

<input name=set-sens placeholder=None value='6'> 6

Smoothing window

Seconds of CSI averaging

<input name=set-smooth placeholder=None value='3'>

Idle timeout

Time to confirm vacancy (s)

<input name=set-idle placeholder=None value='120'>

Publish events to RVF

Index for retrieval-augmented queries

Events & routing

presence_changed

Emit on any belief change > 20%

arrival_predicted

Emit when arrival within lead time

departure_predicted

Emit when departure within lead time

hvac_signal

Emit every relay command

About

 cog hvac-presence version v1.4.0 size 16 KB category Building complexity Easy source cognitum-one/cogs/src/cogs/hvac-presence events presence_changed, arrival_predicted, departure_predicted, hvac_signal

Save settings
Reset defaults
Uninstall cog

cog: hvac-presence@1.4.0 · esp32-s3 / csi-presence · [guide](#)

All times local · data refreshes every 5s

    

### Cog UI: `occupancy-zones`

Source: https://seed.cognitum.one/cogs/ui/occupancy-zones

     COGS · Occupancy Zones

    COGS/occupancy-zones

☰  [Overview](#overview) [Zone Map](#zones) [Events](#events) [Hardware](#hardware) [Analytics](#analytics) [About](#about)  streaming

 ● CSI sensing · zero cameras
#### Occupancy Zones

Zone-level occupancy mapping for space utilization. Estimates room occupancy count by fusing presence detection and motion analysis from Wi-Fi Channel State Information — entirely on the edge device.

⏸ Pause live feed [View zone map](#zones)

######  Building occupancy · live

Occupants now

—

Mean confidence

—

##### Overview
live—

👥

Current occupancy

0

tracking

🗺️

Active zones

0

of 8 monitored

🎯

Mean confidence

0%

fusion model

📈

Peak today

0

—

📐

Space utilization

0%

of capacity 93

##### Live Zone Map
heatmapEach dot is an estimated occupant · click a zone to inspect

Floor plan — live occupancy
Floor 1
Floor 2

Room tint = density · moving dots = estimated occupants, fused from CSI presence + motion.

Empty

Crowded

Zone detail —

State—

Occupant count—

Confidence—

Motion index—

Capacity—

Utilization—

Last 30 samples · occupants

##### Emitted Events
jsonThree event types streamed per zone

👥

occupancy_count

integer · per-zone

Estimated number of people in the zone, fused from CSI presence and motion analysis.

🚪

room_state

enum · empty | occupied | active | crowded

Discrete occupancy state derived from count thresholds and motion energy.

🎯

confidence

float · 0.0 – 1.0

Model confidence for the current estimate, from signal quality and fusion agreement.

Sample payload occupancy_count

Copy

##### Hardware
edgeOn-device inference · no cloud dependency

ESP32-S3 supported

SoCESP32-S3 · Xtensa LX7

Cores / clockDual-core · 240 MHz

SRAM / PSRAM512 KB · 8 MB

WirelessWi-Fi 802.11 b/g/n

CSI subcarriers52 (HT20)

Sample rate100 Hz

Inference latency~14 ms on-device

Signal inputs

The fusion pipeline ingests two CSI-derived feature streams.

CSI presenceprimary

CSI motionprimary

Pipeline

CSI capturedenoisepresence det.motion analysisfusioncount + state

Live CSI motion energy

##### Analytics
real-timeAll charts interactive

Occupancy timeline
1H
6H
24H
7D

Building-wide occupant count over time · fused estimate with confidence band. Hover for values.

Room-state distribution

Share of zones by state · click legend to toggle.

Fusion confidence

Live mean confidence across active zones.

Publish threshold: 0.60

Presence vs motion
All
Selected

Each bubble = one zone reading · colour = state · size = count.

Live event feed 0 events

Streaming occupancy_count · room_state · confidence events.

##### About
module

Occupancy Zones is a COGS sensing module delivering zone-level occupancy mapping for space utilization. It estimates room occupancy count by fusing presence detection and motion analysis derived from Wi-Fi Channel State Information — no cameras, wearables, or PIR sensors.

Each zone publishes three events — occupancy_count, room_state, and confidence — entirely on the ESP32-S3 edge device.

CSI presenceCSI motionsensor fusionon-deviceprivacy-first

Module facts

Moduleoccupancy-zones

Sourcecogs/src/cogs/occupancy-zones

HardwareESP32-S3

InputsCSI presence, motion

Events3

Privacyno cameras

COGS · Occupancy Zones — edge AI presence sensing from Wi-Fi CSI.

cogs/src/cogs/occupancy-zones · ESP32-S3 · [back to top ↑](#top)

    

### Cog UI: `meeting-room`

Source: https://seed.cognitum.one/cogs/ui/meeting-room

      Meeting Room — Cognitum

 Cognitum/Meeting Roomv1.3.0 live

Dashboard
Live Rooms
Meetings
Analytics
Event Stream
Settings

 Building · CSI Presence · ESP32-S3
#### Meeting Room State & Utilization

Real-time presence detection across rooms with no-show inference, occupancy density, and meeting-length analytics.

Sensors6 / 6

Today—

Last eventjust now

Active meetings

—

▲ 0 vs avg

Rooms occupied

—

of 6

Avg meeting

—

last 24 h

No-shows today

—

flag > 5 min empty

Utilization

—

today, 09:00–18:00

Utilization over time

CSI-derived occupancy per 5-minute slot

1H
24H
7D
30D

 occupancy % avg meetings

Room state distribution

Current state across 6 rooms

Refresh

—in use

Occupancy heatmap

Last 7 days · darker = higher utilization

All rooms
Per-room

 low  peak

Today's utilization

9-5 working window

—

in use

No-show breakdown

Bookings released after 5 min empty

| Room | Today | Week | Recovered |
|---|---|---|---|

#### Live room status

CSI presence detection updates every ~2 seconds from each ESP32-S3 sensor. Tap a room for full session detail.

All
In-meeting
Occupied
Empty

Simulate event

#### Recent meetings

Completed sessions inferred from `meeting_end` events, with detected attendees and duration.

<input name=search-meet placeholder='Filter by room…' value=None>
Export CSV

| Room | Start | Duration | Attendees | Outcome | Confidence |
|---|---|---|---|---|---|

#### Analytics

Trends derived from `room_state`, `utilization`, `meeting_end` and `no_show` events.

7D
30D
90D

Generate report

Utilization trend

Daily mean across all rooms · glow envelope

Meeting length distribution

Density wave of completed meetings

densitymedian —

No-show rate

Released bookings ÷ scheduled bookings

Room utilization radar

All rooms · 7-day mean

#### Event stream

Tap to pause. Filter by event type. The first 200 events are retained in-memory.

All
room_state
utilization
no_show
meeting_end

Pause
Clear

#### Settings

Detection sensitivity, no-show thresholds, and room metadata. Changes apply immediately to the local demo state.

Save changes

Detection

CSI presence model parameters

CSI sensitivity

Trade false-positives against missed presence

<input name=set-sens placeholder=None value='65'> 65

Sampling rate

CSI frames per second per sensor

5 fps
10 fps
20 fps
40 fps

Empty hold-down

Seconds of zero presence before state→empty

<input name=set-hold placeholder=None value='20'>

No-show detection

When to flag a booking as unattended

Grace period

Minutes after booking start with no presence

<input name=set-grace placeholder=None value='5'>

Auto-release

Free the room in calendar integration

<input name=set-release placeholder=None value=None>

Notify organiser

Send a no-show email summary

<input name=set-notify placeholder=None value=None>

Rooms

Edit display name, capacity, and sensor binding

| Name | Capacity | Sensor MAC | Floor | Status | Actions |
|---|---|---|---|---|---|

 cog: meeting-room · v1.3.0 · 18 KB · [docs](#) · [/api/v1/meeting-room](#)

events: room_state · utilization · no_show · meeting_end

###### Room

✕

Occupancy (24 h)

Session summary

Mark as no-show
End meeting
Done

    

### Cog UI: `intrusion`

Source: https://seed.cognitum.one/cogs/ui/intrusion

     Intrusion Detection — Cognitum

 Cognitum/Intrusion Detectionv2.0.0
  Overview Zones Events Calibration Settings

##### System Status

Armed · Monitoring

All zones nominal · CSI link healthy

Disarm
Trigger Test Alert

Active zones

4

of 4 configured

CSI signal

—

subcarrier RMS

Events today

—

— alerts

Last detection

—

—

Sensor

ESP32-S3

CSI · 80MHz · ch 6

Live CSI presence signal

24 subcarriers · 80 MHz channel · 4 Hz sample · 30 s window

 monitoring
Clear

###### Mean amplitude · time series —

 mean 24-sub envelope baseline threshold trigger

###### Subcarrier polar · instant —

###### Waterfall spectrogram · 24 subcarriers × time —

Detection confidence

Current model output · live

 idle

—

Events by zone

Distribution · last 24h

Recent events

Last 5 detections

 View all

Weekly activity heatmap

Detections by hour and day · with daily totals, hourly trend, and week-over-week change

 —

quiet

busy◻ peak cell

—

 Hourly average · 7-day trend —

#### Zones

Define the monitored areas of your space. Each zone has its own sensitivity, schedule and alert routing. Click a zone in the map below to edit, or use + Add zone to drag a new rectangle.

Floor plan

— zones · — armed

Reset layout
+ Add zone

 door window perimeter interior sensor
 ESP32-S3 · CSI scan through exterior walls · click any zone to edit

Select a zone to alert on

Click a rectangle on the map above to edit which zone triggers an alert, its sensitivity, and priority.

 —

Name
<input name=zf-name placeholder='e.g. Hallway' value=None>

Armed

<input name=zf-armed placeholder=None value=None> Generate alerts for this zone

Sensitivity

<input name=zf-sens placeholder=None value='5'> 5

Priority
Low
Normal
High
Critical

Type
Perimeter (outdoor)
Interior (room)
Vehicle (garage)

X
<input name=zf-x placeholder=None value=None>

Y
<input name=zf-y placeholder=None value=None>

Width
<input name=zf-w placeholder=None value=None>

Height
<input name=zf-h placeholder=None value=None>

Delete
Save

##### Zone activity (live)
 Detection probability per zone · updated every second

#### Events

Chronological feed of `intrusion_detected`, `zone_breach` and `alert` events. Filter by type or zone, search by text, and export the visible set as JSON.

<input name=ev-search placeholder='Search zone or note…' value=None>
All types
intrusion_detected
zone_breach
alert
All zones
Last 24h
Last 7 days
All time
Export JSON
Clear filters

—

#### Calibration

Tune CSI presence detection for your space. Run a baseline scan with the room empty, then walk through to capture human signatures. Sensitivity controls the trade-off between false positives and missed detections.

Baseline scan

Empty-room CSI fingerprint

 Captured

 Last baseline: 3 hours ago
 Samples: 512 / 512
 Stability: 0.94

Clear
Run new baseline

Scanning…

Detection thresholds

Adjust to reduce false positives

Global sensitivity

<input name=cal-sens placeholder=None value='6'> 6

Detection threshold

<input name=cal-thresh placeholder=None value='65'> 0.65

Dwell time (ms)

<input name=cal-dwell placeholder=None value='800'> 800

Alert debounce (s)

<input name=cal-debounce placeholder=None value='30'> 30

Reset defaults
Save thresholds

Threshold preview

Simulated signal over current threshold · adjust sliders to see how many of the last 60 samples would trigger

 — / 60 trigger

 presence signal threshold triggered sample

#### Settings

General preferences for the intrusion detection cog. Hardware identity is read-only.

Hardware

Read-only sensor info

SensorESP32-S3 (CSI)

Cog versionv2.0.0

Size16 KB

DifficultyEasy

CategorySecurity

Channel6 · 80 MHz

Device IDcog-id-•••

Alert routing

Where to send events

Webhook URL
<input name=set-webhook placeholder='https://example.com/hook' value=None>

Minimum priority
Low
Normal
High
Critical

Quiet hours

<input name=set-quiet-start placeholder=None value='23:00'> to
<input name=set-quiet-end placeholder=None value='07:00'>

Audible alert
Off
Soft chime
Siren

Send test
Save

Danger zone

Irreversible actions

Clear event history
Factory reset

device: cog-id-••• · intrusion-detection v2.0.0

Events: `intrusion_detected` · `zone_breach` · `alert` · Hardware: ESP32-S3 · Input: CSI presence

###### Confirm

—

Cancel
Confirm

    

### Cog UI: `person-matching`

Source: https://seed.cognitum.one/cogs/ui/person-matching

      Person Matching — Cognitum

 Cognitum/Person Matching0.9.0
  Overview Identity graph CSI signatures Sessions Events Config

####  Person Matching live

Resolves multi-person identities across capture sessions by partitioning a graph of CSI motion signatures with a minimum-cut algorithm. Tracks whose Channel-State-Information signatures stay tightly connected collapse into one identity; the weakest cut in the graph separates two distinct people moving through the sensing field.

 Signal Hard ESP32-S3 Input: CSI motion 26 KB Stoer–Wagner min-cut

Identities resolved

—

distinct people

Tracks observed

—

signature nodes

Capture sessions

—

time windows

Avg identity score

—

match confidence

Min-cut weight

—

weakest partition

Run partition
Re-capture signatures
Pause stream
Inject track

Export JSON
Reset

Match threshold θ
<input name=thresh placeholder=None value='52'> 0.52

Highlight min-cut
<input name=show-cut placeholder=None value=None>

Show sub-threshold edges
<input name=show-weak placeholder=None value=None>

Signal flow
<input name=show-flow placeholder=None value=None>

Identity graph — minimum-cut partition

nodes = CSI tracks · edge weight = signature similarity · halos = resolved identities · the dashed red edges are the global minimum cut · drag to reposition, click to inspect

drag nodes · click to inspect

Track inspector

Select a node in the graph, a lane node in Sessions, or a cell in the similarity matrix to inspect a CSI track, its resolved identity and its strongest cross-session matches.

CSI motion signatures — live

reconstructed Doppler envelope per track from its CSI subcarrier signature · same-identity tracks share a waveform shape · click a trace to inspect, hover an identity in the graph to isolate

Cross-session identity links

tracks grouped by capture session · curves connect tracks the matcher fused into one identity across sessions · hover or click a node to isolate a person

Signature similarity matrix

cosine similarity between tracks · click a cell to inspect the pair

Confirmed matches

`person_matched` events above threshold

| Track A | Track B | Identity | Confidence |
|---|---|---|---|

Event stream

cog emits `person_matched`, `identity_score`, `graph_partition`

Clear

 person_matched identity_score graph_partition

Configuration

reconfigure the matcher model — changes regenerate CSI signatures and re-run the partition across every view

Restore defaults

 Distinct people latent identities
2
3
4
5
6
 Capture sessions
2
3
4
 Total tracks nodes

<input name=cfg-tracks placeholder=None value='9'>9

 CSI subcarriers signature dims
8
16
24
32
 Intra-identity noise σ

<input name=cfg-noise placeholder=None value='30'>0.30

 Live stream interval

<input name=cfg-interval placeholder=None value='1800'>1.8s

cog: person-matching · ver 0.9.0 · hw: ESP32-S3 · input: CSI motion

source: cogs/src/cogs/person-matching

    

### Cog UI: `ruview-densepose`

Source: https://seed.cognitum.one/cogs/ui/ruview-densepose

     RuView WiFi DensePose · Cognitum

 [ 📡 cognitum · cog store ](#)  2 sensors streaming [Docs](#) [Source](#) [Settings](#)

 02 / Sensing · Research · v2.0.0

#### See through walls with WiFi.

 Full-body 17-keypoint pose estimation through walls using WiFi CSI. Vital signs, activity recognition, and multi-person tracking — no cameras, no wearables, complete privacy preservation.

 📡 ESP32-S3 ×2 CSI dense 17 keypoints Research Hard install 48 KB cognitum-one/cogs/src/cogs/ruview-densepose

Persons

3

CSI Throughput

87Hz

Pose Confidence

0.92

WiFi CSI propagation

17-keypoint pose

Vital signs (HR / Resp)

Wall (RF-attenuating)

 [RuView](#) / Live View 3 persons tracked

 ⌕
<input name=None placeholder='Filter events…' value=None>

⤓ Export CSI

+ New Capture

Streams

- [Dashboard](#)

- [Live View](#)

- [Recordings](#)

Events

- [pose_keypoints](#)

- [vital_signs](#)

- [activity](#)

- [person_count](#)

- [fall_detected](#)

Hardware

- [ESP32-S3 #1](#)

- [ESP32-S3 #2](#)

- [Calibration](#)

Overview
Real-time
Historical
Alerts
Models

######  Through-Wall Detection Streaming

Updated 2s ago

 All sensors operational · 87 Hz CSI · [view pipeline](#)

Live Telemetry

Persons

3

Frame Rate

87Hz

Avg Heart Rate

74bpm

Avg Respiration

15/min

Keypoints

17×3

Latency

38ms

System

 2 ESP32-S3 sensors emit & receive CSI across 4 walls. No cameras, no audio, no biometric IDs — output is pose tensors only.

Privacy guarantees

 no camera no audio no PII on-device

Detector Settings

 Multi-person tracking

 Fall detection alert

 Vital signs stream

 Anonymous mode

 cognitum-one/cogs/src/cogs/ruview-densepose · v2.0.0 · 48 KB · MIT

##### 📡 RuView WiFi DensePose · docs

×

###### Overview

Full-body 17-keypoint pose estimation through walls using WiFi CSI. Vital signs, activity recognition, and multi-person tracking. No cameras, no wearables, complete privacy preservation.

###### Events emitted

- pose_keypoints{ person_id, kp[17][3] }

- vital_signs{ person_id, hr_bpm, resp_per_min, hrv_ms }

- activity{ person_id, label, confidence }

- person_count{ total, per_room: {A,B,C} }

- fall_detected{ person_id, vertical_velocity, ts }

###### Hardware

2× ESP32-S3 sensors recommended (TX + RX). CSI dense input. Place sensors on opposite walls of the monitored space, 3–6 m apart. PCB or dipole antennas both supported.

###### Install

#### on the cognitum host cog install ruview-densepose cog calibrate ruview-densepose # vacate the room first cog start ruview-densepose

###### Subscribe (Python)

from cogs import subscribe async for evt in subscribe("ruview-densepose.pose_keypoints"): print(evt.person_id, evt.kp["nose"])

###### Privacy guarantees

No cameras, no audio, no biometric identifiers. Person IDs are session-scoped and never leave the device unless an alert webhook fires. Anonymous mode strips IDs entirely.

CLOSE

##### 🗂 cognitum-one/cogs/src/cogs/ruview-densepose

×

###### Repository

 branch main commits 23 compiled 48 KB license MIT tag v2.0.0

###### File tree

·cog.toml412 B

·main.py2.3 KB

·events.py1.8 KB

·vitals.py3.1 KB

▾csi/3 files

 ·capture.py2.1 KB

 ·preprocess.py3.4 KB

 ·__init__.py120 B

▾models/2 files

 ·densepose_v2.tflite48 KB

 ·tracker.py5.6 KB

▾tests/3 files

 ·test_pose.py1.4 KB

 ·test_vitals.py980 B

 ▾fixtures/2 .npz

·README.md4.2 KB

·LICENSE1.1 KB

###### Latest commits

- a8f2e91bump model to v2.0.0 · 3h ago

- 7c43d10tracker: lower drop-out threshold · 1d ago

- 2b1f0acvitals: chest-region weight tuning · 4d ago

CLOSE
OPEN ON GITHUB ↗

##### ⚙ Settings

×

###### General

 Themeinterface color scheme
Cognitum dark
System

 Telemetry refreshhow often the dashboard polls
1 s
1.5 s
5 s

###### Sensors

 CSI sample ratecapture frequency in Hz
50 Hz
87 Hz
100 Hz

 WiFi channel802.11 channel for CSI probes
<input name=None placeholder=None value='6'>

###### Privacy

 Anonymous modestrip person IDs from event payloads

 Recording retentiondays to keep captures
<input name=None placeholder=None value='30'>

###### Alerts

 Webhook URLPOST destination for fall_detected
<input name=None placeholder=None value='https://hooks.example/ruview'>

 Slack channel
<input name=None placeholder=None value='#alerts'>

CANCEL
SAVE CHANGES

Settings saved
       

### Cog UI: `lighting-zones`

Source: https://seed.cognitum.one/cogs/ui/lighting-zones

     Lighting Zones — Cognitum Cog

 Cognitum/Lighting Zonesv1.2.0
  Overview Zones Profiles Schedule Activity Sensors Settings

#### Lighting Zones

Presence-triggered zone lighting with configurable dimming profiles, timeout periods, and ambient light awareness. Streaming live from ESP32-S3 CSI presence sensors over RVF.

Cog status

All zones nominal

Six zones armed · CSI presence stable · ambient-light tracking engaged. The cog reacts in 42 ms from motion to dim_level event.

Zones armed

6 / 6

all reporting

Lights on

3

of 6 zones

Avg dim level

68%

across lit zones

Motion / hour

47

rolling 60 min

Ambient lux

312

sensor avg

Power draw

142 W

estimated

Dim levels — last 60 min

Per-zone dim_level events, smoothed

60m
4h
24h

Ambient light vs. lit zones

Lux reading drives auto-dim adjustments

 Ambient lux Lit zones

Energy share by zone

Estimated W·h over last hour

Recalculate

—

Wh / hr

Recent events

light_on · light_off · dim_level · presence

Clear

#### Zones

Six configured zones. Toggle override, adjust dim, or change assigned profile per zone. Overrides expire automatically after the configured timeout.

  Turn all on
  Turn all off
Clear overrides — / —
Sort
Name
State
Dim level
Recent motion

#### Dimming profiles

A profile defines the dim curve over the occupancy lifecycle: fade-in on detection, hold at active level, fade-down on idle, and off after timeout. Drag the points on the curve to reshape, or use the inputs below.

Active profile

—

profile

 cycle—  peak—%

Fade-in

600 ms

Active dim

85 %

Hold

120 s

Fade-down

40 %

Timeout

45 s

Ambient cap

400 lux

Fade-in (ms)
<input name=i-fadein placeholder=None value='600'>

Active dim (%)
<input name=i-active placeholder=None value='85'>

Hold (s)
<input name=i-hold placeholder=None value='120'>

Fade-down dim (%)
<input name=i-fadedown placeholder=None value='40'>

Timeout (s)
<input name=i-timeout placeholder=None value='45'>

Ambient cap (lux)
<input name=i-amb placeholder=None value='400'>

Save profile
Duplicate
Test on zone…
Delete

#### Schedule

Assign profiles to time bands. Click any cell to cycle the assigned profile (Bright → Warm → Night → Off). Cells repeat daily; profile takes effect at zone occupancy.

Weekly schedule

7 days × 24 hours · click a cell to change profile

Reset
Save

 Bright Warm Night Off

#### Activity

Event log and presence heatmap. The heatmap shows hourly motion counts across the last 7 days, aggregated from CSI presence frames.

Presence heatmap

7-day × 24-hour motion density

All zones

 quiet

busy

Event log

—

All zones
All events
light_on
light_off
dim_level
presence
Export CSV

| Time | Zone | Event | Value | Source |
|---|---|---|---|---|

#### Sensors

ESP32-S3 nodes broadcasting CSI presence frames. Six nodes, one per zone, plus a single ambient light sensor feeding the auto-dim calculation.

Ambient lux — last 4 hours

SI1145 ambient + IR sensor

 Ambient lux Auto-dim ceiling

CSI signal quality

Per-sensor RSSI & detection confidence

Sensor diagnostics

cog runtime · firmware · CSI pipeline

Run diagnostics

#### Settings

Cog-level configuration. Changes are written to the cog manifest and broadcast to the fleet on save.

General

Cog identity and runtime

Cog name
<input name=s-name placeholder=None value='Lighting Zones'>

Hardware target
ESP32-S3
ESP32-C6
ESP32-WROOM

Presence input
CSI presence
PIR + CSI fusion
mmWave

Sample rate (Hz)
<input name=s-rate placeholder=None value='10'>

Behaviour

Defaults applied to new zones

Ambient-aware dimming

Skip light_on when lux > cap

<input name=t-ambient placeholder=None value=None>

Fade transitions

Smooth changes instead of step

<input name=t-fade placeholder=None value=None>

Adaptive timeout

Extend timeout in busy zones

<input name=t-adapt placeholder=None value=None>

Publish dim_level events

Every intermediate step

<input name=t-publish placeholder=None value=None>

Event topics

RVF event names emitted by this cog

| Event | Direction | Payload |
|---|---|---|
| light_on | emit | { zone_id, profile, dim } |
| light_off | emit | { zone_id, reason } |
| dim_level | emit | { zone_id, level, lux } |
| zone_id | topic | string identifier |

Save settings
Reset to defaults
Uninstall cog

cog: lighting-zones · v1.2.0 · 14 KB · ESP32-S3

cognitum-one/cogs/src/cogs/lighting-zones

###### Test profile on zone

Apply the current profile temporarily. Override clears after the profile's timeout.

Zone

Duration (s)
<input name=m-test-duration placeholder=None value='30'>

Cancel
Apply

###### Uninstall lighting-zones?

All zones revert to manual switches. Profile and schedule data will be removed from the cog manifest.

Cancel
Uninstall

    

### Cog UI: `elevator-count`

Source: https://seed.cognitum.one/cogs/ui/elevator-count

      Elevator Count · Building Ops

 Building Ops/Elevator Countv1.0.0
  Live Cabs Events Capacity Analytics Config Hardware

 [Cogs](#) / [Building](#) / elevator-count

 Cab B1 at 90% capacity · 9 / 10 occupants · threshold 80%

🛗

 Building
Elevator Count

Real-time occupant counting in elevator cabs for capacity management and compliance with load limits. Operates on ESP32-S3 nodes using channel-state-information (CSI) presence inference — no cameras, no PII.

 Building Medium v1.0.0 16 KB ESP32-S3

  LIVE · 3 cabs streaming

Pause stream
Deploy update

Live occupants

18

across 3 cabs

Capacity util.

62%

18 / 29 load limit

Capacity warnings

4

today · last 17m ago

Door cycles

312

today · 9.4/hr avg

Avg dwell

28s

per occupant ride

Active cabs

ESP32-S3 nodes reporting via mDNS · select to inspect

  3 / 3 online

Live cab view cab-a1

CSI-inferred occupants · updates every 500 ms

  ascending

F · 07

 Occupancy 6 / 10 · 60%

 Estimated load 462 kg / 800 kg

Door

closed

held 22s

Direction

↑ up

1.4 m/s

Last event

door_event

3s ago

Confidence

0.94

CSI delta var.

Occupancy — last 30 min

All cabs · 30 s buckets

 count warn

 peak 24 occ. · 11:42 min 0 · 11:05 avg 14.6

#### Cabs

Per-cab telemetry, capacity, and recent activity · 3 ESP32-S3 nodes reporting

#### Event stream

Cog-emitted events · `occupant_count`, `capacity_warning`, `door_event`

Events / min

—

live rate

occupant_count

0

today

capacity_warning

0

today

door_event

0

today

All event types
occupant_count
capacity_warning
door_event
All cabs
cab-a1
cab-b1
cab-c1
<input name=f-search placeholder='Search payload…' value=None>
 count warn door

Clear

#### Capacity & compliance

Load-limit enforcement, threshold policy, and breach history

Warnings today

4

last 17m ago

Peak utilization

94%

cab-b1 · 11:42

Time at >80%

14 min

in last 24 h

Compliance

99.6%

no load-limit breaches

Threshold policy

Emit `capacity_warning` when occupants exceed these limits

Warn at
<input name=None placeholder=None value='80'> % of max occupants

Block at
<input name=None placeholder=None value='100'> % — refuse door close on breach

Load assumption
<input name=None placeholder=None value='77'> kg per occupant (avg)

Cab load limit
<input name=None placeholder=None value='800'> kg · from elevator spec plate

Buzzer on warnAudible alarm in cab at threshold breach

Refuse door close on blockHold doors open until occupants reduce

Notify building opsForward to facilities desk webhook

Save policy
Defaults

Recent breaches

Capacity events from the last 24 hours

TimeCabDetailPeak

11:42cab-b1Threshold breach during AM rush94%

10:18cab-a1Sustained >80% for 4m 12s86%

09:51cab-b1Lobby boarding surge90%

08:33cab-b1Threshold breach82%

——no further breaches in window—

#### Analytics

Occupancy trends across all cabs · last 24 h

Total rides

1,284

today · all cabs

Busiest hour

11–12

peak 24 occupants

Avg dwell

28s

per occupant ride

Door cycles

312

9.4 / hr avg

Occupancy by hour

Average occupants across all cabs · 24 h window

Per-cab utilization

Hours at ≥50% capacity · today

cab-a13.2 h

cab-b15.8 h

cab-c11.4 h

cab-b1 is the busiest — recommend balancing dispatch during 11–13.

cab-c1 sits idle ~74% of the day — candidate for off-hours sleep mode.

Day × hour heatmap

Occupancy intensity · last 7 days

 0%     100%

#### Configuration

Runtime parameters for elevator-count cog · applied per cab on next deploy

Counting

CSI inference and cadence

Max occupants
<input name=cfg-max placeholder=None value='10'> per cab · from elevator spec

Warning threshold
<input name=cfg-warn placeholder=None value='80'> % capacity · emits capacity_warning

CSI sensitivity
low (conservative)
medium (recommended)
high (twitchy)  presence inference gain

Emit interval
250 ms
500 ms
1 s
2 s  occupant_count cadence

CSI window
1 s
2 s
5 s  rolling delta window

Confidence floor
<input name=None placeholder=None value='0.65'> drop events below this

Behaviour

Feature flags and integrations

Door-edge debounceSuppress count events during transitions

Persist to RVF indexVectorize hourly occupancy traces

Capacity-warning audibleTrigger cab buzzer on threshold breach

Sleep mode off-hoursDisable counting between 23:00–05:00

Forward to facilities webhookPOST events to building-ops desk

Verbose telemetryInclude raw CSI deltas in payload

Save & reload
Defaults

#### Hardware

Edge node fleet · firmware, signal, uptime

Hardware & signal

Edge node configuration

  nominal

MCU

ESP32-S3 / 8 MB PSRAM

Input

CSI presence (802.11n)

Antenna

2.4 GHz on-board PCB

Power

PoE-passive · 5 V / 1.2 W

Mount

Cab ceiling, IP30 housing

Firmware

cogd 1.4.2-rc3

Source & manifest

cog package metadata

View manifest →

Repository

cognitum-one/cogs/src/cogs/elevator-count

Bundle

elevator-count_1.0.0.cog · 16 KB

Checksum

sha256:e8c1…b94a

Signed

building-ops-publisher 2026-Q2 ✓

Edge nodes

ESP32-S3 devices running this cog

Push firmware

NodeFirmwareSignal / uptimeStatus

cab-a1cogd 1.4.2-rc3RSSI -52 dBm · up 17d 4honline

cab-b1cogd 1.4.2-rc3RSSI -48 dBm · up 17d 4honline

cab-c1cogd 1.4.1RSSI -61 dBm · up 9d 22hupdate available

cog: elevator-count@1.0.0 · building/occupancy · [/healthz](#) · [manifest](#)

Building Ops console · sample UI · no live data sources connected

    

### Cog UI: `clean-room`

Source: https://seed.cognitum.one/cogs/ui/clean-room

      Clean Room — Personnel & ISO 14644 Compliance

  Cognitum/Clean Room v1.0.0 ISO 14644
  [Dashboard](#dashboard) [Live Monitor](#monitor) [Personnel](#personnel) [Compliance](#compliance) [Sensors](#sensors) [Alerts](#alerts) [Reports](#reports) [Settings](#settings)

Personnel now

7

of 10 max allowed

Compliance

PASS

ISO 14644-1 Class 7

Active warnings

1

limit approach (80%)

Sensors online

4

ESP32-S3 · CSI presence

Peak today

9

at 11:42 · 90% occ.

Cleanroom A · Live Personnel

Real-time CSI-based occupancy · refreshed every 2s

LIVE

 7 / 10 occupants

 0safewarn @ 8limit · 10

Trend (5m)+2 entries

Last evententry · 14s ago

Avg dwell22 min

Particle count312 / m³ (0.5µm)

ISO 14644-1 Compliance

Continuous monitoring · last audit 2026-05-12

 compliant

 Class 7 ≤ 352,000 particles ≥0.5µm / m³

- Personnel limit (≤10)7 / 10 ok

- Gowning protocolpassed ok

- Air changes / hour62 ACH ok

- Differential pressure+12.4 Pa ok

- Particle count drift+8% watch

##### ESP32-S3 sensor mesh

Personnel event log

CSI-derived entry / exit · last 24h

 [Export CSV →](#reports)

| Time | Event | Sensor | Count | Status |
|---|---|---|---|---|

Alerts & warnings

limit_warning · compliance_status

 warn Occupancy at 80% of ISO limitcleanroom-a 2m ago

 info Compliance check passediso-14644-1 14m ago

 warn Particle drift +8% — schedule inspectionparticle-rt 38m ago

 info Sensor csi-03 reconnectedesp32-s3 1h ago

 crit Peak 9/10 occupants reachedlimit_warning 3h ago

Cog manifest

clean-room · v1.0.0 · 14 KB · Easy install

Install →

Category

Industrial

Hardware

ESP32-S3

Input

CSI presence

Events emitted

 personnel_count limit_warning compliance_status

 Counts personnel in cleanroom environments for ISO 14644 compliance. Alerts when maximum occupancy limits are approached, with continuous compliance status reporting.

##### Reports & exports

Compliance & occupancy reports

Download audit-ready records for ISO 14644 review

Last 24 hours
Last 7 days
Last 30 days
Custom range…

Personnel event log

All entry / exit events with sensor, timestamp, count, and ISO status.

CSV
JSON

Compliance status

ISO 14644-1 checks: occupancy, gowning, ACH, pressure, particle drift.

CSV
PDF

Limit warnings

All limit_warning events emitted by the cog with peak occupancy.

CSV
JSON

Sensor uptime

ESP32-S3 CSI sensor health, RSSI history, and firmware versions.

CSV
JSON

##### Settings

Cleanroom configuration

Edit thresholds, ISO class, and sensor mesh options

Save changes

Max occupancy
<input name=set-max placeholder=None value='10'>
Hard cap before compliance_status flips to FAIL

Warning threshold
<input name=set-warn placeholder=None value='8'>
Emits limit_warning when reached (80% default)

ISO 14644-1 class
Class 5
Class 6
Class 7
Class 8
Class 9
Determines allowed particle counts

Cleanroom name
<input name=set-room placeholder=None value='Cleanroom A'>
Used in events and reports

Poll interval (ms)
<input name=set-poll placeholder=None value='2500'>
Sensor refresh rate

Hardware profile
ESP32-S3 · CSI presence
ESP32-S3 · mmWave
ESP32-S3 · PIR + CSI
Defined by the cog manifest

cog: clean-room@1.0.0 · esp32-s3 · csi · ISO 14644-1 Class 7

 [Dashboard](#dashboard) · [Compliance](#compliance) · [Sensors](#sensors) · [Alerts](#alerts)

    

### Cog UI: `loitering`

Source: https://seed.cognitum.one/cogs/ui/loitering

      Loitering — Cognitum Cog

 Cognitum/Loiteringv1.0.0Security

Overview
Live
Zones
Alerts
Thresholds
Devices
Analytics
Settings

 Security
##### Loitering Detection

Detects prolonged stationary presence in monitored zones, triggering alerts when configurable dwell time thresholds are exceeded. Runs on ESP32-S3 with CSI presence input — no cameras, no images, no PII.

 Source cognitum-one/cogs/src/cogs/loitering Hardware ESP32-S3 Input CSI presence Size 14 KB Difficulty Easy

  Disarm
Test alert

Monitored zones

—

active / total

Active presences

—

across all zones

Avg dwell time

—

last 24h

Alerts today

—

vs yesterday

CSI sample rate

—

across fleet

Active occupancy (last 30 min)

Stacked by zone · 1s tick

Pause

Current zone occupancy

Ring gauges — % of threshold dwell

Recent loitering alerts

Last 10 detections

View all →

| Time | Zone | Dwell | Threshold | Device | Status \| |
|---|---|---|---|---|---|
| loading… |  |  |  |  |  |

#### Live presence stream

Real-time CSI presence and dwell counters from paired ESP32-S3 sensors. Events are emitted on the cog event bus as `loitering_detected` when the dwell threshold is crossed.

Dwell time per zone (live)

Seconds since each zone became occupied

Event feed

Newest first · click to acknowledge

Clear

CSI signal heatmap (rolling 60s)

Per-device CSI variance — bright = motion, dim = stationary

#### Zones

Define monitored areas. Each zone maps to one or more CSI sensors and has its own dwell threshold.

  Add zone

#### Alerts

Every `loitering_detected` event, with ack/dismiss/resolve actions.

<input name=alert-search placeholder='Search by zone, device, or status…' value=None>
All statuses
Active
Acknowledged
Resolved
Last 24 hours
Last 7 days
Last 30 days
Export CSV
Clear all

| Time | Zone | Dwell | Threshold | Device | Status | Actions |
|---|---|---|---|---|---|---|

No alerts match the current filters.

Alert timeline

Detections per hour — last 24h

#### Thresholds

Tune dwell-time thresholds per zone. Lower = more sensitive (more alerts). Higher = fewer but more confident detections.

Per-zone dwell thresholds

Slide to adjust — applies immediately

Reset to defaults

Global defaults

Applied to newly created zones

Default dwell threshold
<input name=def-dwell placeholder=None value='120'>
120 s

CSI presence sensitivity
<input name=def-sens placeholder=None value='6'>
6 / 10

Cooldown between alerts
<input name=def-cooldown placeholder=None value='180'>
180 s

Save defaults

Threshold impact preview

Estimated alerts/day at each global threshold

#### Devices

ESP32-S3 seeds reporting CSI presence into this cog. Each device feeds one zone.

Rescan
Pair new

#### Analytics

Patterns in loitering events: when, where, and how long. Histories are rolled in-process; persist to RVF index for cross-session retention.

Detection heatmap (last 26 weeks)

Each cell is one day · brighter = more detections

All zones

 0  — —

Dwell-time distribution

Histogram of all detections — 30s buckets

Detections by zone

Last 14 days

0

total

Detections per day (14d trend)

All zones combined

#### Settings

Cog-level configuration for the Loitering detector.

Notifications

How loitering events are surfaced

<input name=cfg-notify-ui placeholder=None value=None> In-app toasts

<input name=cfg-notify-webhook placeholder=None value=None> Webhook POST

Webhook URL
<input name=cfg-webhook placeholder='https://example.com/hooks/loitering' value=None>

<input name=cfg-notify-mqtt placeholder=None value=None> MQTT publish

MQTT topic
<input name=cfg-mqtt placeholder='cognitum/loitering/events' value='cognitum/loitering/events'>

Save notifications

Event schema

Emitted on the cog event bus

Copy

```
{
  "event": "loitering_detected",
  "fields": {
    "zone_id":   "string",
    "dwell_time":"integer (seconds)"
  },
  "hardware":  "ESP32-S3",
  "input":     "CSI presence",
  "version":   "1.0.0"
}
```

Data retention

How long events are kept locally

Retain events for
1 day
7 days
30 days
90 days

<input name=cfg-anon placeholder=None value=None> Strip device serial from exports

Save retention

Danger zone

Irreversible operations

Purge event history
Uninstall cog

cog: loitering · v1.0.0 · 14 KB · Easy

cognitum-one/cogs/src/cogs/loitering

###### Add zone

Configure a new monitored area.

Zone name
<input name=zm-name placeholder='e.g. East lobby' value=None>

Zone id (snake_case)
<input name=zm-id placeholder='east_lobby' value=None>

Dwell threshold (s)
<input name=zm-dwell placeholder=None value='120'>
120 seconds

Assigned device

Cancel
Save zone

    

### Cog UI: `tailgating`

Source: https://seed.cognitum.one/cogs/ui/tailgating

     Tailgating

🚪

Tailgating

Security·v1.2.0·ESP32-S3

 LIVE  Seed online CSI presence, motion

📊 Overview
🚪 Live Monitor
📈 Analytics
🔔 Event Log 0
⚙ Configuration
 🚪

Tailgating detected at doorway

Multiple persons passed in rapid succession — access event flagged

Acknowledge

Doorway State

Clear

no passage

Passages Today

0

Tailgate Events

0

flagged today

Last Person Count

1

in last passage

Min Interval

3.4 s

Threshold

2.0 s

tailgate gap

📊 Doorway Passage Energy

presencetailgate window

⏱ Passage Interval

Last interval3.4 s

Mean interval5.1 s

Tailgate gap< 2.0 s

🧩 Passage Type (24h)

📋 Recent Passages
tail

| Time | Count | Gap |
|---|---|---|

🔒 System Status

DetectorArmed

CSI linkStable

Door zoneMain entrance

Alert channelSecurity desk

Modelpassage-net v2

🚪 Real-time Presence Waveform
50 Hz

⏱ Interval to Last Passage

Persons in window1

Directioninbound

👤 Passages per Hour
today

📝 Passage Count Distribution

Single-person86%

Multi-person14%

🌡 Occupancy Heatmap
hour × day

rows: Mon–Sun · cols: 00:00 → 23:00

Avg Passages/Day

412

last 30 days

Tailgate Rate

2.7 %

of passages

Peak Hour

09:00

morning rush

Median Gap

4.8 s

between persons

👤 Passages per Hour
24h

📐 Inter-passage Gap Distribution

🌡 Occupancy by Hour × Day
7×24

🧩 Passage Classification

Single86%

Authorized pair11%

Tailgate3%

📋 Event Log

All

| Time | Event | Severity | Detail |
|---|---|---|---|

🔔 Live Stream
tail

🎛 Detection Tuning

Tailgate gap threshold

<input name=None placeholder=None value='20'>2.0 s

Passages closer than this gap are flagged as tailgating.

Presence sensitivity

<input name=None placeholder=None value='74'>74%

Min persons to flag

<input name=None placeholder=None value='2'>2 persons

CSI sample rate
50 Hz (recommended)
25 Hz
100 Hz

🔔 Alerts & Routing

Security desk alert

Notify on confirmed tailgate

<input name=None placeholder=None value=None>

Snapshot on event

Capture CSI passage signature

<input name=None placeholder=None value=None>

Count outbound passages

Track both directions

<input name=None placeholder=None value=None>

Quiet hours

Suppress alerts 22:00–06:00

<input name=None placeholder=None value=None>

Save changes
Reset

📋 Cog Details

✓ Installed

DescriptionDetects tailgating at access points by identifying multiple persons passing in rapid succession through a monitored doorway.

Events
tailgate_detectedperson_countpassage_interval

HardwareESP32-S3

InputCSI presence, motion

Versionv1.2.0 · 18 KB · Medium

Source[cognitum-one/cogs/src/cogs/tailgating](#)

 Running on Cognitum Seed · cognitum-esp32s3-v0.6.3 tailgating@1.2.0       

### Cog UI: `perimeter-breach`

Source: https://seed.cognitum.one/cogs/ui/perimeter-breach

      Perimeter Breach — Cognitum

 Cognitum/Perimeter Breachv1.5.0

Overview
Zones
Events
Detection
Settings
 --:--:--

 ARMED

#### Perimeter Overview

Multi-zone perimeter monitoring with directional detection — fusing CSI presence and motion to identify approach direction and breach attempts across all guarded zones.

  0

Threat level: Clear

All zones nominal. Directional detection active.

StatusArmed

Active zones4 / 4

Last contact—

Breaches today

0

0 unacknowledged

Approaches detected

0

last 60 min

Zones armed

4 / 4

guarded sectors

Avg confidence

—

CSI + motion fusion

Live perimeter radar

Directional contacts by zone · range = confidence

Pause

Live event stream

perimeter_breach · approach_detected

Ack all

#### Perimeter Zones

Each zone is an independently armed sector with directional detection. Arm or disarm sectors individually and review live contact bearing per zone.

Arm all
Disarm all

#### Event Log

Full history of `perimeter_breach` and `approach_detected` events with `zone_id` and `direction` payload fields. Filter, acknowledge, and export.

All events
perimeter_breach
approach_detected
Any state
Unacknowledged
Acknowledged

CSV
JSON
Clear

  | Time | Event | zone_id | direction | Confidence | State |

#### Directional Detection

Approach-direction analytics from CSI presence and motion fusion. All charts update live from the detection engine.

Approach direction distribution

8-point compass · polar density of inbound contacts

Detection activity

contacts per minute · rolling 30 min

 approach_detected perimeter_breach

Contacts by zone

share of total detections

Fusion confidence

CSI presence × motion agreement

 Mean conf— Peak conf— CSI hits0 Motion hits0 Total0

#### Settings & Cog Info

Tune detection sensitivity and breach logic, and review the deployed cog manifest.

Detection tuning

Sensitivity — 65%
<input name=sens placeholder=None value='65'> Higher sensitivity raises detection rate and false-positive likelihood.

Breach threshold — confidence ≥ 0.80
<input name=thresh placeholder=None value='80'> An approach escalates to `perimeter_breach` above this confidence.

Contact frequency — normal
<input name=rate placeholder=None value='2'> Simulated environment activity level (quiet → busy).

Behaviour

Auto-acknowledge approaches

Clear low-severity approach events automatically.

Breach toast alerts

Show a pop-up when a breach is detected.

Audible alarm cue

Play a short beep on breach (browser audio).

Outbound only suppression

Ignore contacts moving away from the perimeter.

Simulate approach
Simulate breach
Reset session

Cog manifest
Security

 NamePerimeter Breach Versionv1.5.0 Size22 KB DifficultyMedium HardwareESP32-S3 InputCSI presence, motion Eventsperimeter_breach, approach_detected Fieldsdirection, zone_id Sourcecognitum-one/cogs/src/cogs/perimeter-breach

cog: perimeter-breach · v1.5.0 · ESP32-S3 · uptime 0s

Cognitum COGS · multi-zone directional perimeter monitoring

    

### Cog UI: `customer-flow`

Source: https://seed.cognitum.one/cogs/ui/customer-flow

      Customer Flow — Foot Traffic Counter

🚶

 Customer Flow retail · bidirectional · v1.5.0

    [  Overview ](#overview) [  Traffic ](#traffic) [  Patterns ](#patterns) [  Conversion ](#conversion) [  Events ](#events)

#### Foot traffic — entries, exits, occupancy

 Bidirectional people counting at gated entry/exit points. Live time-series captures occupancy, peak-window detection, and conversion against transaction signals. Inputs blend CSI presence with PIR motion to debounce loitering.

 Retail ESP32-S3 CSI · PIR  Live · —

 Window
1h
6h
24h
7d

 Current occupancy

0

people on premises

 Entries

0

—

 Exits

0

net direction tracked

 Peak window

—

highest entry hour

Live traffic stream

Continuously streaming · entries (cyan), exits (amber), net occupancy (green)

Sensor mesh

ESP32-S3 · CSI presence + PIR motion

24-hour cycle

Entries (cyan) and exits (amber) by hour · current hour glows green

—

live · last hour

—

 entries exits now

Weekly pattern

Day × hour entry density · today & current hour highlighted

 quiet

 peak

Conversion signals

Entries × dwell-filter ratio · 24h window

Unique visitors

0

after dwell + revisit dedupe

Transactions

0

POS-correlated

Conversion rate

0.0%

transactions ÷ visitors

Event stream

Emitted: `entry_count` · `exit_count` · `net_occupancy` · `peak_detected`

 cog: customer-flow · v1.5.0 · 16 KB · difficulty: easy

 Source: cognitum-one/cogs/src/cogs/customer-flow
      

### Cog UI: `queue-length`

Source: https://seed.cognitum.one/cogs/ui/queue-length

      Queue Length — Cognitum

 Cognitum/Queue Lengthv1.1.0retail

Overview
Live Monitor
Analytics
Service Points
Alerts
Settings

Queue length

0people

L = λ · W

Predicted wait

0.0min

at current arrival rate

Service rate

0.0/min

across open points

Active alerts

0

thresholds nominal

#### Queue overview

Live queue estimation and wait-time prediction via Little's Law applied to CSI presence and motion data at your service points.

1m
5m
15m

Little's Law — live

Average queue length equals arrival rate multiplied by average time in system.

 streaming

L · queue0

=

λ · arrivals/min0

×

W · wait (min)0

Queue length

—

Predicted wait time

—

#### Live monitor

Real-time stream from the ESP32-S3 sensor mesh. Arrivals are inferred from CSI presence transitions; departures from service-point motion.

Pause
Reset
Export CSV

1m
5m
15m

predicted wait

utilization ρ = λ/μ

Sensor telemetry

CSI presence—

Motion (PIR)—

Arrivals λ—

Departures μ—

Queue length — real time

—

Arrival rate vs service rate

 arrivals λ service μ

#### Analytics

Trend overlays and an interactive Little's Law solver. Use it to plan staffing: pick a target wait, read off the queue length you can tolerate.

5m
15m

Queue length & wait time — overlay

 queue length (people) wait time (min)

Little's Law solver

Enter any two, solve the third

L — queue (people)
<input name=calc-L placeholder='e.g. 8' value=None>

λ — arrivals /min
<input name=calc-lam placeholder='e.g. 4' value=None>

W — wait (min)
<input name=calc-W placeholder='e.g. 2' value=None>

Solve

Leave exactly one field blank, then press Solve.

Load live values

Wait vs queue (Little's Law curve)

W = L / λ

Curve drawn at the current arrival rate λ = —/min. Dot marks the live operating point.

#### Service points

Each point is one checkout/counter served by a CSI + motion seed. Toggle a point open or closed to rebalance load — the model re-derives queue length and wait instantly.

—

#### Alerts

Raised when queue length or predicted wait crosses the thresholds set in Settings. Acknowledge to mute; new breaches re-raise.

Acknowledge all

#### Settings

Tune alert thresholds and the sensor model. Saved to this browser; the live estimate responds immediately.

Alert thresholds

Queue length alert — people

<input name=set-qthresh placeholder=None value=None>12

Wait time alert — minutes

<input name=set-wthresh placeholder=None value=None>5

Critical multiplier

<input name=set-critmul placeholder=None value=None>1.5×

Sensor & service model

CSI presence sensitivity

<input name=set-sens placeholder=None value=None>65%

Service rate per open point — /min

<input name=set-srate placeholder=None value=None>2.5

Expected peak arrivals — /min

<input name=set-peak placeholder=None value=None>9

Sampling interval
1 s (default)
0.5 s
2 s

Save settings
Restore defaults

Cog manifest

HardwareESP32-S3

InputCSI presence · motion

Eventsqueue_length · wait_time · service_rate · alert

Categoryretail · medium

Versionv1.1.0

Queue Length · queue estimation + wait-time prediction via Little's Law

ESP32-S3CSI presencemotionevents: queue_length · wait_time · service_rate · alert

    

### Cog UI: `health-monitor`

Source: https://seed.cognitum.one/cogs/ui/health-monitor

     Health Monitor — Cognitum Cog Store

 Cognitum/Health Monitor
  [  Cogs ](https://seed.cognitum.one/store)  [Overview](#overview) [  Live ](#live) [  Vitals ](#vitals) [  Events ](#events) [  Activity ](#activity) [  Hardware ](#hardware) [  Install ](#install)

 [store](https://seed.cognitum.one/store)  [health](https://seed.cognitum.one/store#health)  health-monitor

 💚

#### Health Monitor
 Featured

 Contactless vital signs cog — breathing, heart rate, sleep apnea, and fall detection from CSI signals.

 Health v2.2.0 32 KB Medium ESP32-S3

 [ Details](#hardware) [ Install](#install)

 Live · CSI vitals
##### Bedroom 1

Alex · 5 sensors monitored

 SIGNAL LOCKED

 SENSORS 5/5 live · bpm/br

br1-s01Headboard
 68 / 14

br1-s02Ceiling
 67 / 14

br1-s03Doorway
 69 / 15

br1-s04Closet
 68 / 14

br1-s05Window
 69 / 14

HEART RATE

68bpm

 ECG · 24Hz RR 880 ms

 Live · CSI vitals
##### Bedroom 2

Sam · 4 sensors monitored

 SIGNAL LOCKED

 SENSORS 4/4 live · bpm/br

br2-s01Headboard
 74 / 16

br2-s02Ceiling
 72 / 16

br2-s03Doorway
 73 / 17

br2-s04Window
 72 / 16

HEART RATE

72bpm

 ECG · 24Hz RR 832 ms

 Live · CSI vitals
##### Nursery

Riley · 5 sensors monitored

 SIGNAL LOCKED

 SENSORS 5/5 live · bpm/br

br3-s01Crib
 118 / 32

br3-s02Ceiling
 116 / 31

br3-s03Wall mount
 117 / 32

br3-s04Window
 117 / 32

br3-s05Floor
 118 / 31

HEART RATE

117bpm

 ECG · 24Hz RR 512 ms

 BREATHING aggregate · last 60s

16/min

Normal · within range

 SLEEP

Deep

Stage · 23m

QUALITY · 86%

 FALL

Clear

No events · 14d

  MONITORING

 README
###### Description

 [ View source  ](#)

 Comprehensive contactless health monitoring suite. Tracks breathing rate, heart rate, detects sleep apnea events, and provides fall detection with automatic alerting.

VERSION

v2.2.0

SIZE

32 KB

DIFFICULTY

 Medium

CATEGORY

 Health

 DEPLOY
###### Hardware

PLATFORM

ESP32-S3

 Compatible

INPUT

CSI vitals

 802.11n
 [

SOURCE

cognitum-one/cogs/src/cogs/health-monitor

 ](#)

 EVENTS
###### Emitted topics

 5 channels

-

breathing_rate

breaths · per minute

 live

-

heart_rate

beats · per minute

 live

-

apnea_event

duration · severity

 idle

-

fall_detected

location · confidence

 armed

-

vital_alert

composite · routing

 armed

 FEED
###### Recent activity

all
vitals
alerts

Heart rate baseline updated
 just now

Bedroom · Sensor 01 · resting 68 bpm

apnea_event · 12s
 02:14 AM

Mild · resumed normal breathing autonomously

Breathing rate stabilized
 01:48 AM

14–16 /min · entered REM sleep stage

Fall detection armed
 yesterday

14-day clean window · auto-alerting enabled

###### Ready to install on your ESP32-S3

Flashes in ~12s over USB-C · 32 KB firmware delta · no hardware changes required.

 cogs/src/cogs/health-monitor v2.2.0 signed

 Configure
 Details
 Install Cog

 appliance: cognitum-v0 · v0.7 · [guide](/guide) · [GitHub](https://github.com/cognitum-one/v0-appliance)
 build 2026.05.06 · ESP32-S3 · CSI vitals pipeline     

### Cog UI: `swarm-edge-orchestrator`

Source: https://seed.cognitum.one/cogs/ui/swarm-edge-orchestrator

     Edge Orchestrator · Cognitum
 [
🛰️
 cognitum / edge orchestrator ](/)
  Mesh Healthy [Topology](#topology) [Firmware](#ota) [Events](#events) [⚙ Settings](#settings)

🛰️

 Edge Orchestrator ✓ Running

Assign ESP32 CSI nodes to seeds, balance CSI processing load, and manage ESP32 firmware updates over-the-air across the entire mesh.

 Swarm v1.0.0 14 KB Hard ESP32-S3 · CSI Input

⚖️ Rebalance
📡 Optimize Coverage
⚙️ Configure

 Emits node_assigned load_balanced firmware_updated coverage_optimized

📦 Total Nodes

24online

↑ 2 since 12:00

⚓ Active Seeds

4/ 4 healthy

Quorum ✓ · uptime 99.8%

⚖️ Load Balance

87% even

σ 0.13 · re-balance soon

🔄 OTA Campaign

14/ 24 nodes

v2.1.3 · rolling 58%

🕸️Mesh Topology
 live · 4 seeds · 20 CSI nodes · 38 links

 Seed

 CSI Node

 Updating

 Offline

 uplink 12.4 Mb/s mesh hops avg 1.8 RTT 4.2 ms

All 24
Seeds 4
CSI 19
Updating 1
Offline 1
 last sync 2s ago

 NodeRoleRSSILoad · CPUActions

seed-01

esp32s3 · a4:cf:12:88:01

 ⚓ Seed

-42 dBm
 62% · 5 nodes
📜
⚙

seed-02

esp32s3 · a4:cf:12:88:02

 ⚓ Seed

-55 dBm
 71% · 5 nodes
📜
⚙

seed-03

esp32s3 · a4:cf:12:88:03

 ⚓ Seed

-48 dBm
 54% · 5 nodes
📜
⚙

seed-04

esp32s3 · a4:cf:12:88:04

 ⚓ Seed

-67 dBm
 49% · 4 nodes
📜
⚙

csi-living-rm

esp32s3 · a4:cf:12:88:1a

 📡 CSI

-46 dBm
 34% · → seed-01
↔
⚙

csi-kitchen

esp32s3 · a4:cf:12:88:1b

 📡 CSI

-58 dBm
 41% · → seed-01
↔
⚙

csi-bedroom-1

esp32s3 · a4:cf:12:88:1c

 📡 CSI

-51 dBm
 28% · → seed-02
↔
⚙

csi-hallway

esp32s3 · a4:cf:12:88:1d

 📡 CSI

-69 dBm
 flashing v2.1.3 · 64%
📜

csi-office

esp32s3 · a4:cf:12:88:1e

 📡 CSI

-44 dBm
 37% · → seed-03
↔
⚙

csi-garage

esp32s3 · a4:cf:12:88:1f

 📡 CSI

no signal
 offline · 4m 12s
⏻

csi-patio

esp32s3 · a4:cf:12:88:20

 📡 CSI

-56 dBm
 52% · → seed-04
↔
⚙

Show 13 more nodes

⚓Seed Assignments
 5 nodes / seed avg

seed-01
 62% load

 csi-living-rm csi-kitchen csi-entry csi-laundry csi-pantry

seed-02
 71% load

 csi-bedroom-1 csi-bedroom-2 csi-bath-up csi-hallway·OTA csi-stairs

seed-03
 54% load

 csi-office csi-studio csi-storage csi-basement csi-utility

seed-04
 49% load · 4 nodes

 csi-patio csi-yard csi-shed csi-garage·OFF

⚖️Load Balancer
 auto-tuning

Rebalance threshold σ ≥ 0.15

<input name=None placeholder=None value='15'>

Heartbeat interval 2.0s

<input name=None placeholder=None value='20'>

CSI sample window 512 pkts

<input name=None placeholder=None value='512'>

Auto-rebalancemigrate CSI nodes when seed load drifts

<input name=None placeholder=None value=None>

Coverage optimizationRSSI-aware seed selection

<input name=None placeholder=None value=None>

Quorum guardhalt OTA if seed quorum drops

<input name=None placeholder=None value=None>

🔄Firmware OTA
 staged rollout · canary 10% → 50% → 100%
▶ Promote ring

Running firmware

v2.1.2

sha256: 7c1f…a3e9 · built 2026-05-12

 21 nodes uptime 6d 14h crashes 0

Available

v2.1.3 + new

sha256: 1d92…ff04 · 14 KB · signed ✓

 changelog CSI denoiser, mesh fairness fix

canary (10%)

3 / 3

✓ Done

ring-1 (50%)

11 / 15

⟳ Rolling

ring-2 (100%)

0 / 9

◷ Staged

failures

1 / 14

! Retry

⚙Settings
 orchestrator configuration · auto-saved
💾 Save changes

###### 🛰️General

Identity and operating region for this orchestrator instance.

Orchestrator nameShown in the mesh registry

<input name=None placeholder=None value='edge-orch-prod-01'>

RegionGeographic deployment zone

us-east-1
us-west-2
eu-central-1
ap-southeast-1

Log levelVerbosity of orchestrator logs

error
warn
info
debug
trace

TimezoneFor scheduled OTA windows

UTC
America/Los_Angeles
America/New_York
Europe/Berlin

###### 🕸️Mesh Network

Wi-Fi mesh fabric and peer discovery.

Mesh IDUnique identifier for this mesh
 cog-mesh-77a3

EncryptionLink-layer cipher between nodes

WPA2-PSK
WPA3-SAE
AES-CCMP-256

Max nodesPer-mesh capacity ceiling

<input name=None placeholder=None value='64'>

Mesh channel2.4 GHz operating channel

1
6
11
auto

###### 🔌API & Integrations

Outbound endpoints for events and remote control.

MQTT brokerEvent egress (TLS recommended)

<input name=None placeholder=None value='mqtts://broker.cogs:8883'>

Webhook URLPOST on every emitted event

<input name=None placeholder=None value='https://hooks.cogs/edge'>

API keyBearer token for inbound calls
 eok_•••••••• 4f2c

Prometheus scrapeExpose /metrics on :9100

<input name=None placeholder=None value=None>

###### 🔔Alerts

When to page on-call for mesh degradation.

Node offline thresholdAlert if > N nodes drop

<input name=None placeholder=None value='3'>

Quorum loss alertPage when seeds < 3/4

<input name=None placeholder=None value=None>

OTA failure alertPage on rollback or signature mismatch

<input name=None placeholder=None value=None>

ChannelWhere alerts are delivered

Email only
Slack
PagerDuty
Discord

###### ⚠️Danger zoneDestructive

These actions affect the entire mesh and cannot be undone without a re-pairing flow.

Re-pair all CSI nodesDrops every CSI node and forces re-handshake with seeds

↻ Re-pair

Rotate API keyInvalidates the current bearer token immediately

⟳ Rotate

Factory reset orchestratorWipes configuration, assignments, and OTA campaigns

⌫ Reset

Revert
💾 Save changes

📡Event Stream
 last 60 min · tail -f

All
node_assigned
load_balanced
firmware_updated
coverage_optimized

17:42:18

firmware_updated

csi-bedroom-1 → v2.1.3 · sha256 1d92…ff04 · 18.4s

17:42:11

load_balanced

rebalance complete · σ 0.21 → 0.13 · 2 migrations

17:42:10

node_assigned

csi-stairs reassigned seed-01 → seed-02 (lower RSSI hop)

17:42:09

node_assigned

csi-laundry reassigned seed-03 → seed-01 (load shed)

17:41:47

warning

csi-garage heartbeat missed · marking offline after 3 retries

17:41:02

coverage_optimized

coverage map recomputed · 38 mesh links · avg hop 1.8

17:40:55

firmware_updated

csi-office → v2.1.3 · sha256 1d92…ff04 · 17.9s

17:39:30

firmware_updated

OTA ring-1 started · target v2.1.3 · batch 5/15

17:37:14

firmware_updated

canary ring complete · 3/3 nodes on v2.1.3 · 0 rollbacks

17:35:02

load_balanced

load balancer tick · seeds 62/71/54/49% · no action

17:32:48

node_assigned

csi-shed joined mesh · assigned seed-04 · RSSI -61 dBm

17:30:00

coverage_optimized

hourly optimization pass · seed quorum 4/4 · all rooms covered

    

### Cog UI: `coherence`

Source: https://seed.cognitum.one/cogs/ui/coherence

      Coherence — Multi-subcarrier phase analysis

 [

 Coherence/Phase Analysisv1.5.0 ](#/overview)  [Overview](#/overview) [Live](#/live) [Events](#/events) [Config](#/config) [Docs](#/docs)

#### Multi-subcarrier phase coherence

 Computes per-subcarrier phase coherence from CSI input and emits `coherence_score` + `quality_report` events. Foundation for environment quality assessment and signal gating.

Install [Docs](#/docs) v1.5.0 14 KB medium ESP32-S3 input: CSI phase

  CSI capture online · analyzer running at 1 Hz uptime 00:00

Coherence score

—

mean across active subcarriers

Quality grade

—

5s rolling window

Active subcarriers

— / 52

OFDM data subcarriers

Gate state

—

threshold 0.60

Events / sec

—

rolling 5s

##### Live signal

Aggregate score

mean coherence · 0..1

 [Live →](#/live)

—

coherence

Score · last 60s

dashed line = gate threshold

 min — mean — max —

Recent events

last 5 emitted

 [All →](#/events)

##### Subcarrier health

CSI coherence waterfall

52 OFDM data subcarriers × last 60 samples · pilot tones marked · DC null at index 0

 — / 52 active

 mean— worst— best— pilots— peak hold—

 1.0 0.75 0.50 0.25 0.0

  coherence  peak hold  pilot tone  gate threshold

##### Library manifest

cogs.coherence

module metadata · source-of-truth

 [API reference →](#/docs)

| field | value | notes |
|---|---|---|
| name | coherence | module · cogs.coherence |
| version | 1.5.0 | semver · released 2026-04-22 |
| size | 14 KB | compiled footprint |
| difficulty | medium | install complexity |
| hardware | ESP32-S3 | required radio |
| input | float32[52] | CSI phase (radians) |
| events | coherence_score, quality_report | cog event bus |
| source | cogs/src/cogs/coherence | relative to repo root |

#### Live signal

Aggregate score gauge, polar phase distribution, score trend and per-subcarrier coherence — all driven by the live CSI stream.

  gate open · grade — · usable — / 52 seq 0

##### Real-time analysis

Aggregate score

mean of active subcarriers

—

coherence

Phase distribution

per-subcarrier vectors · length = coherence

Score · trend

120 samples · 1 Hz

 min — mean — max —

##### Per-subcarrier coherence

CSI coherence waterfall

52 OFDM data subcarriers × last 60 samples · pilot tones marked · DC null at center

 — / 52 active

 mean— worst— best— pilots— peak hold—

 1.0 0.75 0.50 0.25 0.0

  coherence  peak hold  pilot tone  gate threshold

#### Events

Streaming feed of `coherence_score`, `quality_report` and `gate_change`. Capped at 200 entries; older events drop off.

Events / sec

—

rolling 5s

coherence_score

0

since session start

quality_report

0

aggregated grades

gate_change

0

edge-triggered

##### Event stream

All
coherence_score
quality_report
gate_change

Pause stream
Clear

#### Configuration

Tunable parameters. Edits update the running analyzer in this preview but do not persist.

##### Thresholds & cadence

Parameters

drive grading + gate state

Reset

Emit rate how often `coherence_score` publishes

<input name=emit-rate placeholder=None value='1000'>
1000 ms

Gate threshold below this, gate closes

<input name=gate-th placeholder=None value='60'>
0.60

Warn threshold below this, grade is `MARGINAL`

<input name=warn-th placeholder=None value='80'>
0.80

Quality window samples per `quality_report`

<input name=qw placeholder=None value='5'>
5 samples

Live preview

current config applied to the active stream

| current_score | — |
|---|---|
| grade (local) | — |
| gate (local) | — |
| usable_subcarriers | — |
| emit_rate_ms | 1000 |

##### Subcarrier mask

52 OFDM subcarriers · click to toggle

Edge bands and DC null are commonly masked

Enable all
Mask edges (0–5, 46–51)
Disable all

  active  masked  — / 52 active

##### Resolved configuration

cogs.coherence.toml

JSON payload sent to the on-device library

Copy

```
—
```

#### Documentation

Coherence consumes per-subcarrier CSI phase from an ESP32-S3 and emits a scalar coherence score plus a categorical quality report. Downstream cogs use the score (or the derived gate signal) to drop frames captured during interference or motion-induced phase chaos.

##### Reference

Quick reference

cogs.coherence · v1.5.0

| module | cogs.coherence |
|---|---|
| hardware | ESP32-S3 |
| input | float32[52] phase (rad) |
| output | float32 score · grade |
| events | coherence_score, quality_report, gate_change |
| source | cogs/src/cogs/coherence |
| license | MIT |

Score derivation

how the scalar score is computed

 For each tick the analyzer computes the per-subcarrier phase residual against the running mean phase, then maps each residual through `exp(-|Δφ|)` to produce a per-subcarrier coherence in `[0, 1]`. The reported score is the mean across active subcarriers (see [Config](#/config) for masking):

```
score = mean(exp(-|phase_i - phase_mean|))
        for i in active_subcarriers
```

 A perfectly phase-locked signal yields 1.0; uniform phase noise drifts the score toward 0.

##### Event schema

###### coherence_score 1 Hz

Scalar coherence score plus per-subcarrier breakdown. Used by downstream cogs for gating.

```
{
  "type": "coherence_score",
  "ts":   1762345678.421,
  "score": 0.872,
  "raw_score": 0.891,
  "usable_subcarriers": 46,
  "total_subcarriers": 52,
  "gate_open": true,
  "subcarrier_coherence": [0.92, 0.88, ..., 0.74]
}
```

###### quality_report every N ticks

Categorical quality grade aggregated over a configurable window. Grades: `STABLE`, `MARGINAL`, `DEGRADED`.

```
{
  "type": "quality_report",
  "ts":   1762345683.421,
  "grade": "STABLE",
  "window_s": 5,
  "mean_score": 0.871,
  "min_score": 0.812,
  "usable": 46,
  "total": 52
}
```

###### gate_change on transition

Edge-triggered notification when the gate transitions between open and closed.

```
{
  "type": "gate_change",
  "ts":   1762345684.123,
  "state": "closed",
  "reason": "interference",
  "score": 0.412
}
```

##### Integration

###### Subscribe to scores

```
from cogs.coherence import Coherence
from cogs.bus import bus

coh = Coherence(emit_rate_ms=1000, gate_threshold=0.60)
coh.start()

@bus.on("coherence_score")
def on_score(evt):
    if not evt["gate_open"]:
        return  # phase coherence collapsed — drop this tick
    process_frame(evt["score"])
```

###### Configure subcarrier mask

Edge subcarriers (indices 0–5 and 46–51) carry pilot tones or guard bands and are typically masked. The library accepts a list of indices to exclude:

```
coh = Coherence(
    emit_rate_ms=1000,
    gate_threshold=0.60,
    warn_threshold=0.80,
    quality_window=5,
    subcarrier_mask=[0,1,2,3,4,5, 46,47,48,49,50,51],
)
```

###### Gate signal contract

- `gate_open=true` iff `score >= gate_threshold`.

- `gate_change` emits only on transitions, not every tick.

- The gate is advisory — coherence never drops frames itself.

coherence · v1.5.0 · foundation for environment quality assessment and signal gating

source: cogs/src/cogs/coherence · [docs](#/docs) · [config](#/config)

    

### Other cog UI demo pages saved but not inlined

All 79 cog UI pages that exist on the mirror were saved (HTML + text) under `docs/raw/website/subdomains/cog-ui/`: `adversarial`, `anomaly-attractor`, `behavioral-profiler`, `breathing-sync`, `cardiac-arrhythmia`, `clean-room`, `coherence`, `coherence-gate`, `confined-space`, `customer-flow`, `dream-stage`, `dtw-gesture-learn`, `dwell-heatmap`, `elevator-count`, `emotion-detect`, `energy-audit`, `ewc-lifelong`, `flash-attention`, `forklift-proximity`, `gait-analysis`, `gesture`, `gesture-language`, `ghost-hunter`, `goap-autonomy`, `happiness-score`, `health-monitor`, `hvac-presence`, `hyperbolic-space`, `interference-search`, `intrusion`, `lighting-zones`, `livestock-monitor`, `loitering`, `meeting-room`, `meta-adapt`, `micro-hnsw`, `music-conductor`, `neural-trader`, `occupancy-zones`, `optimal-transport`, `pagerank-influence`, `panic-motion`, `pattern-sequence`, `perimeter-breach`, `person-matching`, `plant-growth`, `prompt-shield`, `psycho-symbolic`, `quantum-coherence`, `queue-length`, `rag-local`, `rain-detect`, `respiratory-distress`, `ruview-densepose`, `seizure-detect`, `self-healing-mesh`, `shelf-engagement`, `sleep-apnea`, `sparse-recovery`, `spiking-tracker`, `structural-vibration`, `swarm-backup-restore`, `swarm-cluster-monitor`, `swarm-consensus`, `swarm-delta-sync`, `swarm-deploy`, `swarm-distributed-store`, `swarm-edge-orchestrator`, `swarm-load-balancer`, `swarm-mesh-manager`, `swarm-mqtt-bridge`, `swarm-witness-federation`, `table-turnover`, `tailgating`, `temporal-compress`, `temporal-logic`, `time-crystal`, `vital-trend`, `weapon-detect`.

Registry cogs with **no** UI page on the mirror (the mirror returned its API-explorer fallback): `fleet-auth`, `audit-logger`, `network-firewall`, `intrusion-detect-ml`, `sound-classifier`, `federated-learning`, `time-series-forecast`, `air-quality-index`, `energy-harvester`, `fall-detect`, `cough-detect`, `baby-cry`, `snore-monitor`, `glass-break`, `gunshot-detect`, `package-detect`, `ppe-compliance`, `slip-fall-zone`, `water-leak`, `smoke-fire`, `frost-warning`, `beehive-monitor`, `predictive-maintenance`, `parking-occupancy`, `cognitive-pipeline`, `tailscale`, `presence-field`, `cloud-inference`.


## Appendix N — Firmware release pointer (latest.json) — verbatim

Source: https://storage.googleapis.com/cognitum-apps/firmware/latest.json (URL quoted in the device guide, OTA section)

```json
{
  "version": "0.24.2",
  "url": "https://storage.googleapis.com/cognitum-apps/firmware/cognitum-agent-v0.24.2-arm",
  "sha256": "8926f9f85af3d0d6dd3254937aaccd6282a826be09b2f1b0e06cca2a7047fc9f",
  "signature": "4ccd2e522659e0898dc172c62ba503ad57d52b2a91ca0d410807afac221affbbc09f36c3a221e564d0bfd8a2b99597052201dcbb5b8f5e8f414f589f59cf0702",
  "size": 9048000,
  "date": "2026-07-31T18:32:09Z",
  "released_at": "2026-07-31T18:32:09Z",
  "channel": "stable",
  "guide": "https://storage.googleapis.com/cognitum-apps/guide.html",
  "store": "https://storage.googleapis.com/cognitum-apps/cog-store.html",
  "release_notes_url": "https://github.com/cognitum-one/seed/releases/tag/seed-v0.24.2-image"
}
```

Website bundle version snapshot (`firmware-versions.generated` chunk), verbatim:

```js
const o="v0.24.3",s="v0.8.8-esp32",t="v0.3.0",n="v0.4.0",c="v0.3.0",e={seedFirmware:o,esp32Addon:s,cognitumSdkPython:t,cognitumSdkJavaScript:n,cognitumSdkRust:c};export{e as f};
```


---

# Not retrieved / gaps

- **`/.well-known/openapi.json`, `/.well-known/mcp-tools.json`, `/.well-known/health.json`** on `cognitum.one` are advertised in `robots.txt` but return the SPA HTML shell (27,815 bytes, `text/html`), not JSON. Their intended content could not be retrieved from that host. (A real OpenAPI document and a 12-tool MCP catalog exist on `api.cognitum.one`; see doc 11.)
- **No OpenAPI or JSON schema for the device API is published.** The device endpoints are known only from the guide and API Explorer text: method, path, one-line description, and for some an example body. Response schemas for sensor, CSI and cog endpoints (`/api/v1/sensor/stream`, `/api/v1/csi/nodes`, `/api/v1/apps/...`) are not documented; only the field names the store page reads are known (doc 11, Appendix H).
- **`seed.cognitum.one` is a static mirror.** Every `/api/v1/*` path returns `{"status":"static_mirror","message":"This is a static demo mirror with no live backend. Real data is only available on a physical Cognitum Seed at http://169.254.42.1/."}`. Unknown paths (`/docs`, `/cogs`, `/api`, `/robots.txt`, `/sitemap.xml`, …) return the API Explorer page; `/store` and `/cogs` return the Cog Store. Live values in the guide show as `—`.
- **`presence-field`**: no UI page, no guide text, no event/output schema, no calibration instructions.
- **Rendered numbers and booleans.** Values injected from variables at render time (some prices, the yes/no cells of the deck comparison's "Works offline?" row, counters) are not present as strings; prices were recovered from the `pricing` module, booleans were not.
- **Images, diagrams, videos and PDFs** (deck PDFs such as `cognitum-seed.pdf` are generated client-side) were not captured; only alt text is recorded.
- **Not published anywhere found:** Seed dimensions other than 65×30 mm, enclosure details, operating temperature range, certifications (FCC/CE), battery operation, how an ESP32 is physically attached to the Seed, presence-detection accuracy or range, number of ESP32 nodes a Seed supports.
- `/store`, `/cogs`, `/docs`, `/pricing`, `/faq`, `/support`, `/blog`, `/search`, `/sdks/node`, `/llms.txt` on `cognitum.one` return the shell and resolve to the 404 route ("*" → NotFound) in the router. `docs.cognitum.one`, `store.cognitum.one` and `marketplace.cognitum.one` do not resolve.
- The device at `169.254.42.1` was deliberately not contacted.

**Raw file map** (`docs/raw/website/`): `robots.txt`, `sitemap.xml`, `team-sitemap.xml`, `index.html` (SPA shell), `wellknown-*.json|md` (the three `.SPA-FALLBACK.html` files are the shell returned in place of JSON), `route-map.json` (route → chunk), `chunks/` (JavaScript page chunks), `extracted/` (strings per chunk), `html/` (static `/learn` articles, `marketplace.json`, `manifest.webmanifest`, beacon/analytics scripts), `subdomains/` (seed mirror pages + `.txt` conversions, `cog-ui/`, extracted `COGS`/`CONFIG_FIELDS`/registry, `api.cognitum.one` responses incl. OpenAPI JSON/YAML, `ruos`, `console`, `comms`), `gcs/` (`app-registry.json`, `firmware-latest.json`, `guide.html`, `cog-store.html`).
