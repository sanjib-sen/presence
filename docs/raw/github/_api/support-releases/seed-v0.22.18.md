# Cognitum Seed Agent v0.22.18
tag: seed-v0.22.18
published: 2026-06-29T12:43:33Z
prerelease: false
assets:
  - cognitum-agent-v0.22.18-arm (7277912 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm
  - cognitum-agent-v0.22.18-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm.sha256
  - cognitum-agent-v0.22.18-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm.sig

# Cognitum Seed v0.22.18

V0 ↔ seed discovery + pairing fixes, found while testing seed adoption from V0 appliances on `dev3` (2026-06-29). Binary-compatible with paired clients and existing cog manifests.

## Fixed

### mDNS discovery (seed#247, pairs with v0-appliance#250)
A live, reachable Wi-Fi seed (`cognitum-c8ab` @ `192.168.1.96`) returned `scanned:0` from a V0's "Discover seeds". Root cause: the seed advertised **no** mDNS service — `/etc/avahi/services/` was empty. v0.22.18 bakes a `_cognitum._tcp` avahi service file into the image, so every seed is discoverable on the LAN (wlan0 + usb0) from first boot.

### Adoptable after AP setup (seed#248)
A seed set up over its own Setup AP was discovered + reachable from a V0 but **un-pairable** — Pair returned `403 "pairing window can only be opened from localhost, USB, Setup WiFi AP, or with a valid Bearer token"`. Root cause: the setup wizard claimed the device with a throwaway `setup-wizard` pairing it never needed and never cleaned up, leaving an orphaned client that blocks V0 adoption. The wizard no longer creates that pairing, so the seed finishes setup **unpaired and adoptable**. (`setup.html` is bundled into the agent binary, so this ships in the v0.22.18 agent.)

## Validation

- **Host:** `cargo test` + armhf `cargo check` (both PRs CI-green pre-merge).
- **On-hardware:** golden image flashed — seed advertises `_cognitum._tcp` and is adoptable by a V0 over WiFi without a manual unpair.

