# Cognitum Seed Agent v0.22.17
tag: seed-v0.22.17
published: 2026-06-26T13:40:49Z
prerelease: false
assets:
  - cognitum-agent-v0.22.17-arm (7212368 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm
  - cognitum-agent-v0.22.17-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm.sha256
  - cognitum-agent-v0.22.17-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm.sig

# Cognitum Seed v0.22.17

Seed-side half of **cognitum-one/v0-appliance#238**: the proper RVF export contract endpoint so seed vectors reach the V0 aggregator store. Binary-compatible with paired clients and existing cog manifests.

## Added — `GET /api/v1/rvf/export` (seed#241)

The V0 `cognitum-rvf-aggregator` pulls seed vectors via `GET /api/v1/rvf/export?since=&limit=`, expecting:

```
RvfExportPage { vectors: [{ id, embedding, meta }], next_epoch, total_remaining }
```

The seed never served that path → **404 every sync pass → seed vectors never reached the V0 store** (confirmed live on a released-firmware seed over USB). The only existing surface, `/api/v1/store/sync`, was lossy — `[u64,[f32]]` tuples with no metadata.

This adds the contract endpoint with **metadata + correct cursor paging**:
- `rvf_bridge.rs` — `RvfExportRecord { id, embedding, metadata }` + `records_since_epoch(since, limit)` filtering write-epoch > `since`, sorted by `(epoch, id)`, returning `(page, total_matching, next_epoch)`.
- `api.rs` — `GET /api/v1/rvf/export` wired to the bridge, with `since`/`limit` query params.

## Infrastructure — golden image now functional (seed#232)

Independent of the agent binary, the pi-gen CI golden-image build was repaired to match the live OTA fleet. Affects **freshly-flashed images only**; OTA-updated seeds are unchanged. Fixes:

- **Trixie base** — the agent is cross-compiled against glibc 2.39 (Debian Trixie); the image was being built on Bookworm (glibc 2.36), so the agent crash-looped with `GLIBC_2.39 not found`. Now `RELEASE=trixie`.
- **Real agent binary** — a `cp -r` was clobbering the cross-compiled agent with a Python reference stub.
- **USB composite gadget** — `dwc2` + `libcomposite` modules, first-boot `gadget.img` build, and a first-boot reboot so the agent starts cleanly.
- **Setup AP** — bundle `hostapd` + `dnsmasq` (+ mask the stock services) so the `Cognitum-Setup-XXXX` AP broadcasts.
- **SSH** — `genesis` user is now `/bin/bash` + working password (was locked + `nologin`).
- **Self-bootstrap** — the `cognitum-agent --bootstrap-helpers` drop-in so the agent deploys its embedded helper units (gadget/usb-keepalive/usb-watchdog/auto-cert).

## Validation

- **Host:** `cargo test` + armhf `cargo check`.
- **On-hardware:** golden image flashed to a Pi Zero 2 W — agent runs (Trixie), USB gadget enumerates (COGNITUM drive + `169.254.42.1` API), SSH works; `GET /api/v1/rvf/export` returns the paged contract.

