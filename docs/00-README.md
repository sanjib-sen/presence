# Cognitum Seed documentation set

Compiled 2026-10-06 for presence-detection work with one Cognitum Seed (device `7935e77c-d7dc-4a68-8dad-60cc8eae4682`,
hostname `cognitum-cfe3`, firmware 0.22.5). It combines three kinds of source: the device itself (its pages and every
API endpoint, called over USB), Cognitum's website and cloud endpoints, and the public GitHub repositories of Cognitum
and RuView.

## 1. Where things stand

> **Update, later the same day (sections 13 to 16 of `05-this-device-state-and-findings.md`):**
> - Two Seeed XIAO ESP32-S3 boards are flashed with RuView v0.8.8 and streaming to the Mac. They needed their external
>   antennas attached; without them nothing worked.
> - **Movement is detected** from the raw signal frames, on one of the two boards, at about 2 times the empty-room
>   level (section 16; an earlier, larger figure was partly an artifact). A person sitting still is not detected, and
>   the firmware's own presence score is not usable.
> - The Seed's store was lost on restart twice after compaction. It has since been reset and now holds a signed
>   occupancy log written by `occupancy_log.py` (section 15). Do not run compaction on this firmware.
>
> The points below describe the state before that.

1. **The Seed works, and it is not detecting presence.** It is reachable over USB and all its services respond. It
   produces only its built-in synthetic test signal, has no ESP32 attached, no cog installed, and no sensor data in its
   store. Details: `05-this-device-state-and-findings.md`.
2. **The Seed does not sense people on its own.** All three source groups agree: presence comes from an ESP32-S3 board
   that measures WiFi channel state information (CSI), plus software that interprets it. The Seed stores, analyses and
   signs what it is given.
3. **Two things are missing:** an ESP32-S3 board, and a WiFi network the Seed can join (it is offline here, and cogs
   and firmware come from the cloud).
4. **No source publishes a measured presence accuracy.** RuView's own documents call its presence output a heuristic.
   The Cognitum presence cog is marked work in progress in its own design note. Plan to measure accuracy yourselves.
5. **Nothing public shows the Seed-side presence path working on firmware 0.22.5.** The one user report found ran
   0.24.1. The current stable firmware is 0.24.2, and this Seed will update itself once it has internet unless
   auto-update is turned off first.

## 2. The documents

| File | What it covers | Built from | Size |
|---|---|---|---|
| `01-device-rest-api-reference.md` | All 142 REST endpoints: description, request format, real captured responses, errors, and where the vendor documentation is wrong for this firmware | Direct calls to the device | 173 KB |
| `02-device-user-guide.md` | The Seed's own User Guide and Framework page as Markdown, plus the files on the `COGNITUM` USB drive | Pages served by the device | 89 KB |
| `03-device-mcp-reference.md` | The on-device MCP server: 130 tools with input schemas, resources, prompts, built-in tutorials and concept explanations | Device MCP endpoint | 110 KB |
| `04-cog-store-and-esp32.md` | Cog catalog, cog API, the `presence-field` cog entry, the ESP32 setup wizard | Device store page, live registry | 40 KB |
| `05-this-device-state-and-findings.md` | Snapshot of this unit, what was changed during testing, security observations, next steps | Direct calls to the device | 15 KB |
| `06-what-wifi-sensing-can-detect.md` | Design-level summary: motion vs presence, what can be detected and how dependably, how many boards per room, room setup checklist | General reasoning, RuView guidance, measurements here | 9 KB |
| `10-website-seed-product.md` | Everything the website says about the Seed: specs, price, setup, claims; the 107-cog registry with config schemas | cognitum.one, seed.cognitum.one, cloud storage | 397 KB |
| `11-website-sdks-api-mcp.md` | Website SDK, API and MCP pages; the cloud API's OpenAPI spec; the machine-readable manifest and agent guide | cognitum.one, api.cognitum.one | 608 KB |
| `12-website-platform-other.md` | RuView and RuVector pages, appliance, decks, enterprise, marketplace, learn articles | cognitum.one | 702 KB |
| `20-python-sdk.md` | Python SDK reference for the Seed client: every class, method, error, TLS and retry behaviour, with examples | `cognitum-one/sdks`, installed `cognitum-sdk` 0.3.0 | 100 KB |
| `21-seed-architecture-and-protocol.md` | Architecture and wire protocol from the design records: roles, glossary, endpoint inventory, auth, errors, security, mesh | `cognitum-one/sdks` ADRs | 190 KB |
| `22-support-firmware-plugin-cogs.md` | Firmware releases and notes, the issue tracker, the Claude Code plugin, the cogs repository including the presence cogs | `cognitum-one/support`, `cognitum-claude-plugin`, `cogs` | 674 KB |
| `30-presence-detection-ruview.md` | How presence sensing works end to end, hardware, macOS setup steps, capability claims and their status, troubleshooting | `ruvnet/RuView` | 133 KB |

Raw material is under `docs/raw/` (device captures, website chunks, repository clones). The scripts that generated
documents 01 to 04 are in `docs/tools/`.

**Reading order for the presence work:** this file, then 05, 04, 30, and the presence parts of 22. Use 01 as the
lookup reference while writing code.

## 3. How the documents were produced, and how far to trust them

- **01 to 05** were built from requests made to the device in this session. Response bodies are real captures.
  Statements marked "Finding" were observed directly.
- **10 to 12, 20 to 22 and 30** were written by three research agents working in parallel, each reading its sources
  in full and reproducing them with citations. Each file ends with its own "Contradictions" and "Gaps" sections. Their
  long appendices are verbatim source text inserted by script. These seven files have not been proofread line by line;
  where they report something as tested, it is their sources' claim unless it also appears in 01 or 05.
- The website is a JavaScript application, so its text was recovered from its script bundles. Text order within a page
  can differ from what a browser shows, and some numbers that the site fills in at run time are missing.
- The Seed's own source repository (`cognitum-one/seed`) is private. Its API reference, security model and file-format
  documents are cited by other documents but could not be read.
- 22 endpoints were not called because over USB they execute without authentication and would have changed firmware,
  networking or hardware state. They are documented from the device's text only.

## 4. Routes to presence detection

Three routes appear in the sources. None was run in this session.

### Route A: cog on the Seed (Cognitum's current design)

ESP32-S3 sends CSI data to the Seed; the `presence-field` cog on the Seed decides presence.

1. Put the Seed on a 2.4 GHz WiFi network with internet (`POST /api/v1/wifi/connect`).
2. Install and start the cog: `POST /api/v1/apps/install` with `{"id":"presence-field"}`, then
   `POST /api/v1/apps/presence-field/start`.
3. Flash an ESP32-S3 with the CSI firmware and provision it to send to the Seed's WiFi address on UDP port 5006.
4. Set the cog's data source to the ESP32, then stop and start the cog. Per doc 22, without the restart it keeps
   serving demo data while every call still returns 200.
5. Calibrate with the room empty, then tune `thresh` (default 4.0; the registry entry itself says on-device readings
   came in lower).
6. Read results from `GET /api/v1/apps/presence-field/logs`. Per doc 22, check the `source` field: values naming
   `esp32` are real, `seed-stream` is synthetic.

Unresolved for this route:
- A maintainer said in June 2026 that ESP32 UDP ingest was "compiled out of cog builds" (doc 22). Whether that still
  holds for the firmware this Seed would update to is not stated.
- The design note for `presence-field` marks it work in progress, with detection of a still person unsolved (doc 22).
- How to calibrate is documented two ways: an API route and a command-line flag needing shell access (doc 22).
- `/api/v1/csi/nodes`, which the setup wizard uses to verify the ESP32 link, returns 404 on firmware 0.22.5.

### Route B: bridge on the Mac (the RuView tutorial)

ESP32-S3 sends to the Mac over WiFi; a Python script on the Mac forwards 8-number feature vectors to the Seed over USB.

1. Flash and provision the ESP32-S3 to send to the Mac's WiFi address on UDP 5006.
2. Run `scripts/seed_csi_bridge.py` from the RuView repository on the Mac.
3. Read the presence flag from the ESP32's own packet on the Mac. The Seed stores the vectors but returns no
   presence yes/no.

Unresolved for this route (all from doc 30, from reading the code, not from hardware):
- The tutorial's flash offsets are wrong; the correct ones are `0xf000` and `0x20000`.
- The bridge appears to store extra placeholder vectors and sends no labels or timestamps, so the Seed's similarity
  search cannot say "occupied now" without changes.
- Presence is a threshold on signal variance learned in the first minute; power the board up in an empty room.

This route does not need the Seed on WiFi and does not depend on a cog, so it is the one that can be tried first.

### Route C: a wired sensor on the Seed's GPIO header

The Seed's configuration already names a PIR motion input on GPIO 6, and the User Guide has a short "Add Real Sensors"
how-to using a `gpio_digital` driver.

Unresolved for this route:
- The request body for `PUT /api/v1/sensor/embedding/config` is shown only for a BME280 example. No complete example
  for a PIR exists in any source.
- `/api/v1/sensor/latest/pir-motion` returns 404 on this device, and RuView's own validation marks the PIR check as
  blocked for the same reason (doc 30).
- GPIO 17 and 27 have conflicting assignments (doc 05).

### What to buy for routes A and B

- One or two **ESP32-S3** development boards with 8 MB flash (the device wizard names ESP32-S3-DevKitC-1 N8R8 and
  ESP32-S3-WROOM-1). Other ESP32 families are not supported.
- A USB-C **data** cable per board.
- A 2.4 GHz WiFi network that the ESP32, and for route A the Seed, can join.

## 5. Where the sources disagree

| Topic | Versions found | Where |
|---|---|---|
| Seed price | $131; $257 founding / $399 later; $15 and $20 in RuView | docs 10, 30 |
| Presence cog ID | `presence` (device explorer and wizard); `presence-field` (live registry, support repo) | docs 04, 22 |
| ESP32 firmware to flash | Cognitum-pinned v0.6.3, single file at offset `0x0` (device wizard); RuView v0.8.x, four files (support guide, RuView) | docs 04, 22, 30 |
| How the ESP32 reaches the Seed | UART into the Seed's USB port (wizard); UDP 5006 to the Seed (support guide, cog); UDP to a laptop bridge (RuView tutorial); direct HTTPS, blocked by an open bug (RuView) | docs 04, 22, 30 |
| Device API base and auth | `cognitum.local` with `X-Api-Key` and paths like `/sensors` (website manifest); `169.254.42.1` with bearer token and `/sensor/list` (device) | docs 11, 01 |
| Token header | `Authorization: Bearer` (device guide, plugin); `X-Pairing-Token` (Python SDK) | docs 02, 20 |
| Endpoint count | 63, 71, 90, 98, 100+, 105; 141 found | docs 10, 20, 01 |
| MCP tools | "12" (five different lists); 24/114/18 by scope; 40/130/34 returned by the device | docs 11, 03 |
| Pairing window | 30 s (device, measured); 60 s with a button hold (plugin); `5m` (framework setting) | docs 01, 22 |
| CPU frequency steps | 600/1000/1200/1300 MHz (guide); 600 to 1000 MHz in five steps (device) | doc 01 |
| Cog format | signed WASM, about 30 KB (website); native ARM binaries, 390 to 470 KB (registry, repo) | docs 10, 22 |
| Seed firmware version | 0.22.5 on this unit; 0.24.2 in the update manifest; 0.24.3 latest release; design records synced to 0.20.0 | docs 05, 21, 22 |
| OpenAPI spec on the device | `/openapi.json` (support docs) | 404 on this unit (doc 05) |

## 6. Questions for Cognitum

1. With one Seed whose single data USB port is connected to the computer, how should the ESP32 be attached?
2. Which ESP32 firmware is correct for a Seed on 0.22.5 and on 0.24.x: the pinned v0.6.3 or RuView v0.8.x?
3. Is ESP32 UDP ingest enabled in the current cog builds, and from which Seed firmware version?
4. What is the calibration procedure for `presence-field`, and what does its output look like?
5. Is the PIR on GPIO 6 supported, and what is the full `PUT /sensor/embedding/config` body to enable it?
6. Which is right for GPIO 17 and 27: status LED and factory reset, or relay outputs?
7. Is there any measured presence accuracy (true and false detection rates, range, through-wall)?
8. Is an API reference for the device available, given the source repository is private?

## 7. Tools left in this folder

- `seed_check.py` (in the project root): `uv run seed_check.py` prints a health report; `--watch` polls for presence
  changes. It reports whether sensor data is real or synthetic.
- Claude Code plugin: `/plugin marketplace add https://cognitum.one/marketplace.json`, then
  `/plugin install cognitum-seed@cognitum`. An open issue reports this can install a different plugin; the fallback
  and details are in doc 22.
- Device MCP server: `claude mcp add cognitum-seed --transport http http://169.254.42.1/mcp`. Many of its tools return
  placeholders on firmware 0.22.5 (doc 03), so prefer the REST API.
