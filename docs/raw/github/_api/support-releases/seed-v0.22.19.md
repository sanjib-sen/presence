# Cognitum Seed Agent v0.22.19
tag: seed-v0.22.19
published: 2026-06-29T14:16:10Z
prerelease: false
assets:
  - cognitum-agent-v0.22.19-arm (7212376 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm
  - cognitum-agent-v0.22.19-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm.sha256
  - cognitum-agent-v0.22.19-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm.sig

# Cognitum Seed v0.22.19

Setup-AP stability fix for BCM43430/1 seeds, found while onboarding `cognitum-3ffe` over WiFi (2026-06-29). Binary-compatible with paired clients and existing cog manifests.

## Fixed — Setup AP flapping on BCM43430/1 (seed#250)

On Pi Zero 2 W units with the **BCM43430/1** WiFi chip, the first-run `Cognitum-Setup-XXXX` AP flapped — present in the WiFi list one moment, gone the next, and "not started" in the UI when caught mid-cycle. The API was honest (`setup_wifi.active` toggled per cycle); the AP genuinely cycled. Stable on `BCM43436b0` seeds. Two compounding causes, fixed together:

### 1. Chip-aware AP mode (`cognitum-setup-wifi.sh`)
BCM43430/1's only AP-capable interface combination is `#{ managed } <= 1, #{ AP } <= 1, … #channels <= 1` — AP and station must share **one** channel. While `wlan0` scans/channel-hops, the driver tears the virtual `wlan0_ap` down (`unmanaged-link-not-init`). The old logic chose VIRTUAL mode because `iw dev wlan0 interface add wlan0_ap type __ap` *succeeds* (but the interface isn't sustainable).

Now `setup-wifi.sh` inspects `iw phy` interface combinations: if AP is only offered at `#channels <= 1`, it uses the **exclusive** AP path (hostapd directly on `wlan0`). BCM43436b0 (AP combo with `#channels >= 2`) keeps the concurrent virtual AP.

### 2. auto-mesh no longer flaps the Setup AP (`auto_mesh_loop`)
The mesh auto-formation loop stopped `cognitum-setup-wifi.service` after 3 client-less minutes to rescan for peer seed APs — tearing down the human-onboarding AP even on a lone seed with no peer to join. It now only abandons the AP to join if a peer seed AP (`Cognitum-Setup-*` or the configured custom prefix) is actually present in the pre-AP scan cache; otherwise it keeps the Setup AP up.

## Validation

- **Host:** `cargo check` clean.
- **On-hardware (`cognitum-3ffe` / BCM43430/1):** AP comes up in EXCLUSIVE mode; auto-mesh logs `no peer seed AP in scan cache — keeping setup AP up for onboarding`; hostapd stays up (uptime 294s, no teardown); `GET /api/v1/network/status` → `setup_wifi.active: true`.

