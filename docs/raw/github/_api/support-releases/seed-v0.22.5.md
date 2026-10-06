# Cognitum Seed Agent v0.22.5
tag: seed-v0.22.5
published: 2026-05-14T16:47:42Z
prerelease: false
assets:
  - cognitum-agent-v0.22.5-arm (7015752 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm
  - cognitum-agent-v0.22.5-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm.sha256
  - cognitum-agent-v0.22.5-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm.sig

# Cognitum Seed v0.22.5

Cross-platform onboarding stabilization release. v0.22.4 was withdrawn (broken `/etc/passwd` from the source-image capture) and v0.22.5 ships a clean, fully-sanitized image build plus 4 substantive code fixes uncovered during QE.

## Highlights

- **ADR-098 / ADR-099 onboarding shipped to fleet** (`#150`). USB-gadget DHCP for Linux zero-touch parity. First-run setup-AP + `/setup` wizard with captive portal. OTA-signing fix (Ed25519 over SHA256(method+path+body+timestamp)).
- **Tailscale Mesh-VPN cog** (`#154` + `cognitum-one/cogs#19`). ADR-100. Userspace-mode `tailscaled` runs as `genesis`, exposes the agent dashboard via `tailscale serve`. Installable on demand from the cog store under the new **Network** filter category.
- **/setup wizard now stops the setup-AP before station-connect** (`#162`, closes `#161`). The Pi Zero 2 W brcmfmac chip cannot reliably keep an AP up on one channel while a STA associates on another — pre-fix, the WPA 4-way-handshake silently failed with the misleading "no secrets" error even though the saved PSK was byte-correct. Now the wizard stops the AP, waits for the station to connect, restarts the AP on any failure path.
- **Agent honors `executable: true` for cog assets** (`#158`, closes `#157`). Cogs shipping pre-fetched native binaries per ADR-095 §4 (tailscaled, future privileged-mode mesh cogs) get +x at install time. Previously assets landed mode 0644 → cog crashed on first exec.
- **Cog-store filter pills derive from the live registry** (`#156`). v0.22.4 shipped with hardcoded "All 66" pill, no `Network` category, mutually-inconsistent counts. Now the page reads `/api/v1/apps/available` and rebuilds the cat-tabs on load — self-healing as the registry grows.
- **Gold-image sanitize step rewrite** (`#156`). The v0.22.4 image shipped with bundled state from the source Pi: `gadget-dhcp.leases` (broke Mac DHCP for the first hour on every fresh flash), `mesh-config.json`, `measurements.json`, `update-log.json`, `ota-config.json`. All wiped now. Post-sanitize assertion gate refuses to capture if `.needs-first-boot` sentinel is missing or `device-id` is anything other than `UNCONFIGURED`.
- **`create-release-image.sh` build-script fixes** — case-pattern bug inside `$(run_remote …)` (`#159`), dd capture trimmed to end of last partition instead of full block device (`#160`), and a new `--sanitize-only` flag for workstation-side image capture (`#163`).

## Hardware regression tests run

- cognitum-3ffe (Pi Zero 2 W, 29 GB SD): full v0.22.5 flash + boot + setup-AP + phone-wizard + station connect + persistence over reboot. PASS.
- cognitum-8b40 (canary): sideloaded the same v0.22.5 binary, mesh + witness + MCP surface all healthy.

## Known issues

- Pi Zero 2 W brcmfmac chip variant BCM43430/1 still falls back to exclusive AP mode (kicks the station off) per `#152`. BCM43436b0 fleet supports virtual `wlan0_ap` AP+STA but channel-locked. The wizard fix (`#162`) works around the channel issue cleanly for both chip variants by stopping the AP before connect.
- v0.22.4 `framework.html` Identity card 403 on AP-side paired phone (`#151`) is unchanged in v0.22.5 — separate MCP auth issue, fix pending.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

