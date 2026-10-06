# 22 — Cognitum Seed: support repo, firmware, issue tracker, Claude Code plugin, and cogs

Scope: everything Cognitum publishes on GitHub in `cognitum-one/support` (firmware releases, drivers, docs, issues), `cognitum-one/cognitum-claude-plugin` (Claude Code plugins) and `cognitum-one/cogs` (the installable apps), plus the organization profile and the other public repositories of the organization. Verbatim reproductions are marked as such and carry their source path; everything else is a summary of the named source. The device at 169.254.42.1 was not contacted for this document, and `ruvnet/RuView` is covered only as far as these repositories talk about it.

Local copies of all sources: `/Users/sanjib/codes/cognitum/docs/raw/github/` (`support/` at commit `bf9af9c`, `cognitum-claude-plugin/` at `83f7adb`, `cogs/` at `8970f99`, `.github/` at `b144282`; release notes and issue threads fetched with `gh` on 2026-10-06 into `_api/`).

This document has four parts with independent section letters:

- **Part 1 (sections A to I)** — support repository: overview, getting started and USB networking, all firmware releases with notes, update and flashing procedures, ESP32 CSI sensor onboarding (the presence/vitals data path), the full issue tracker, a presence-detection checklist for firmware 0.22.5, contradictions, gaps.
- **Part 2 (section J)** — the Claude Code plugins: what exists, the exact install steps and why `/plugin install cognitum-seed` fails, every command, skill, agent and MCP tool that is documented, known defects, contradictions, gaps.
- **Part 3 (sections K to U)** — cogs: repository overview, runtime model, manifest format, install and management, the full catalog, presence/occupancy cogs in depth, sensor data sources, the cogs issue tracker, practical notes, contradictions, gaps.
- **Part 4 (section V)** — the organization profile and the other public repositories.

Cross-part points to keep in mind (each is detailed in the part named):

- **Calibrating `presence-field`.** Part 1 (E.4, from support issue #67, a user on firmware 0.24.1) shows calibration through the device API: `POST /api/v1/apps/presence-field/calibrate` with `{"secs":120}`. Part 3 (P and S.3, from the cog source and cogs issue #38) says calibration is the cog's `--calibrate <secs>` flag and "is not reachable from the store or console", i.e. needs shell access. The two sources describe different firmware generations; neither states which firmware introduced the API route, and nothing shows it on 0.22.5.
- **How many cogs exist.** `cognitum-one/cogs` has 108 directories under `src/cogs/` (part 3, O); the plugin repository wraps 103 of them and has none for `presence-field` (part 2, J.7); the plugin's quickstart skill speaks of a "Live 88-cog catalog".
- **Which cog to use for presence.** The support repo's open PR #66 says to use `presence-field` instead of the retired `presence` cog (part 1, E.3); the cog's own ADR still marks `presence-field` as work in progress (part 3, S.1); the generic occupancy cogs (`hvac-presence`, `meeting-room`, `occupancy-zones`, ...) are judged in part 3 (S.15), by code reading, to be unable to trigger on ESP32 feature data.
- **Synthetic data.** Every part reports the same hazard from a different angle: cogs and the Seed's own sensor stream can serve synthetic values while every API call returns 200. Check the `source` field (part 1 E.2, G.6; part 3 S.13, S.16).

How parts 1 and 3 were produced: each was written by a separate research pass over the downloaded sources and then joined here unchanged. Their "Contradictions" and "Gaps" sections (H, I, T, U) apply to their own part.

---

# Part 1 — Support repository, firmware and issue tracker

## A. Support repo overview

Scope note for this whole part: everything below is taken from the public repository `cognitum-one/support` (README, `docs/`, issue templates, 21 release notes, 65 issue threads, PR #66) as downloaded on 2026-10-06. A handful of facts were re-checked live against GitHub with `gh` on 2026-10-06 and are marked "(gh check 2026-10-06)". Nothing here was tested against a device.

How to read attributions in this part:

- "Maintainer" means the accounts `proffesor-for-testing` (signs as QE; closes and triages issues, authors the release notes and doc PRs) and `ruvnet` (signs "— Cognitum Engineering"). The GitHub API reports their `author_association` on this repo as `CONTRIBUTOR` / `NONE`, not `MEMBER` (gh check 2026-10-06), so organisation membership is not publicly visible; they are treated as maintainers here because of what they do in the threads (confirm against private source, close issues, publish releases).
- "Reporter" means an external user. Issue bodies are unverified user reports unless a maintainer comment confirms them; where a maintainer confirmed or corrected a claim, that is stated explicitly.

### A.1 What the repository is

`cognitum-one/support` describes itself as the "Community home for **Cognitum** users. Source code lives in private repos; here you'll find releases, documentation, and a place to report issues." GitHub description: "Cognitum community support — firmware releases, drivers, bug reports, feature requests". The repo is public, default branch `main`, and GitHub reports no licence file (gh check 2026-10-06).

Contents:

| Path | What it is |
|---|---|
| `README.md` | Landing page: downloads, drivers, 3-step getting started, issue links, doc index, licence line |
| `docs/getting-started.md` | 4-step USB onboarding for the Pi Zero Seed |
| `docs/api.md` | 26-line endpoint list (status, cogs, mesh, upgrade) |
| `docs/troubleshooting.md` | Three fixes (blank guide, store "not installed", HTTPS warning) |
| `docs/faq.md` | Five questions |
| `docs/esp32-onboarding.md` | ESP32 WiFi-CSI sensor onboarding (the only presence/vitals document in the repo; reproduced in section E). Not linked from the README's Documentation list |
| `.github/ISSUE_TEMPLATE/*.yml` | Bug report, feature request, documentation issue, and `config.yml` |
| Releases | 21 releases in two tag families (section C) |
| Issues | 65 issue threads, numbers 1–71 with gaps (section F) |

Repo history (gh check 2026-10-06): initial commit 2026-04-15 ("feat: initial support repo — README, issue templates, docs skeleton"); `docs/esp32-onboarding.md` added by PR #31 (author `markt-heximal`, merged 2026-05-31); rewritten by PR #65 "docs(esp32): add cog restart step, correct packet types, fix flash instructions" (author `proffesor-for-testing`, merged 2026-07-27, +169/−21), which is the latest commit on `main` (`bf9af9c`). The other docs (`getting-started.md`, `api.md`, `troubleshooting.md`, `faq.md`) date from the April "docs skeleton" and have not been revised to match later firmware; several statements in them are contradicted by release notes and issues (flagged in section B and section H).

Links given in the README:

| What | URL |
|---|---|
| Website | `https://cognitum.one` |
| Order | `https://cognitum.one/order` |
| Twitter | `https://twitter.com/Cognitum` |
| LinkedIn | `https://linkedin.com/company/cognitum` |
| Releases | `https://github.com/cognitum-one/support/releases` |
| Bug report | `https://github.com/cognitum-one/support/issues/new?template=bug_report.yml` |
| Feature request | `https://github.com/cognitum-one/support/issues/new?template=feature_request.yml` |
| Doc issue | `https://github.com/cognitum-one/support/issues/new?template=docs.yml` |
| Seed product deck | `https://cognitum.one/seed` |
| V0 Appliance deck | `https://cognitum.one/v0` |
| Technical deck | `https://cognitum.one/deck/technical` |
| Security deck | `https://cognitum.one/deck/security` |
| Privacy policy | `https://cognitum.one/privacy` |

Other Cognitum web properties that appear only in issues and release notes: `manage.cognitum.one` (management/fleet dashboard, orders), `seed.cognitum.one` (public guide page `https://seed.cognitum.one/guide.html`, issue #12/#14), `cognitum.one/os` (desktop optimizer page, issues #7/#68), `cognitum.one/developers` (developer portal, issue #47).

Source: cognitum-one/support `README.md` (lines 1–72); gh check 2026-10-06.

### A.2 Licence

Verbatim from the README:

```
Cognitum firmware is distributed under the terms of its EULA (see each release). Documentation in this repo is CC-BY-4.0 unless noted otherwise.
```

None of the 21 release notes actually contains or links a EULA text (see section I). The FAQ adds: "The firmware source is currently closed. Documentation and community tools are open."

Source: cognitum-one/support `README.md` (lines 70–72), `docs/faq.md` (lines 15–16).

### A.3 Private and related repositories referenced

The support repo is the public face of several repositories that are private (or at least not readable by reporters). They are cited throughout issues and release notes as `owner/repo#N`:

| Repo | Role as described in the sources |
|---|---|
| `cognitum-one/seed` | Seed firmware (`cognitum-agent`) source; issue #2 reporter found it returned 404 on 2026-04-20 |
| `cognitum-one/cogs` | Cog sources (~110 cogs under `src/cogs/` per issue #38 reporter), `docs/adrs/RUVIEW-CAPABILITY-MATRIX.md`, `crates/cog-sensor-sources` |
| `cognitum-one/v0-appliance` | V0 Hub (Pi 5) appliance: `cognitum-cog-gateway`, fleet registry, rvf-aggregator, relay |
| `cognitum-one/mesh` | Cloud mesh control plane, `cognitum-cert-signer` Cloud Function |
| `cognitum-one/management` | `manage.cognitum.one` dashboard |
| `cognitum-one/website` | `cognitum.one` (Vite + React SPA per issue #47) |
| `cognitum-one/platform-docs` | ADRs (e.g. ADR-093) |
| `cognitum-one/ruOS` | Desktop packages (issue #38 reporter) |
| `ruvnet/RuView` | Public; ESP32 CSI node firmware releases tagged `vX.Y.Z-esp32` (covered elsewhere in this reference) |
| `ruvnet/optimizer` | Old location referenced by `upgrade-seed.sh`, `/os` page and on-device README; now 404/private (issues #2, #7, #10, #43) |
| `lamardealmaker/seed` | Called "the on-device firmware repo" with Issues disabled (issue #10) |

Source: cognitum-one/support issues #2, #7, #10, #38, #43, #47 and the release notes in section C.

### A.4 Issue templates (fields and dropdown options)

Blank issues are disabled (`blank_issues_enabled: false`). Three templates exist. The dropdowns reveal the product family: **Cognitum Seed (Pi Zero 2 W)**, **Cognitum V0 Hub (Pi 5)**, **Cognitum Desktop (Windows / macOS)** (called "Desktop optimizer" in the feature template), plus a **Management dashboard** and **Cogs / apps**.

**Bug report** (`bug_report.yml`) — title prefix `[BUG] `, labels `bug`, `triage`, `kind/bug`, auto-added to project `cognitum-one/8`:

| Field | Type | Required | Details |
|---|---|---|---|
| Firmware version | input | yes | "Shown in the status page (e.g. v0.10.11.5)", placeholder `v0.10.11.5` |
| Hardware | dropdown | yes | `Cognitum Seed (Pi Zero 2 W)`, `Cognitum V0 Hub (Pi 5)`, `Cognitum Desktop (Windows)`, `Cognitum Desktop (macOS)`, `Other` |
| Host OS | dropdown | yes | "The computer the Seed is plugged into": `Windows 11`, `Windows 10`, `macOS (Apple Silicon)`, `macOS (Intel)`, `Linux`, `Other / not applicable` |
| Description | textarea | yes | "What happened? What did you expect?" |
| Steps to reproduce | textarea | yes | |
| Logs / console output | textarea | no | rendered as `shell` |
| Confirmation | checkboxes | first one | "I searched existing issues first" (required), "I'm running the latest firmware" (optional) |

**Feature request** (`feature_request.yml`) — title prefix `[FEATURE] `, labels `enhancement`, `triage`:

| Field | Type | Required | Details |
|---|---|---|---|
| What problem are you trying to solve? | textarea | yes | |
| Proposed solution | textarea | no | |
| Alternatives considered | textarea | no | |
| Which product? | dropdown | yes | `Cognitum Seed firmware`, `V0 Hub firmware`, `Management dashboard`, `Desktop optimizer (Windows/macOS)`, `Cogs / apps`, `Documentation`, `Other` |

**Documentation issue** (`docs.yml`) — title prefix `[DOCS] `, label `documentation`:

| Field | Type | Required | Details |
|---|---|---|---|
| Page or file | input | yes | placeholder `docs/getting-started.md` |
| What's wrong or missing? | textarea | yes | |

**`config.yml` contact links:** "Cognitum website" `https://cognitum.one` ("Product info, order a Seed, technical decks"); "Twitter / X" `https://twitter.com/Cognitum`; "LinkedIn" `https://linkedin.com/company/cognitum`.

Labels actually seen on issues (beyond the template defaults): `kind/bug`, `product/seed`, `product/hub`, `product/mesh`, `product/esp32`, `layer/sync`, `layer/trust`, `layer/silicon`, `risk/critical`, `bug`, `enhancement`, `documentation`. Many issues filed by reporters with read-only access carry no labels at all (issue #29 explains why).

Source: cognitum-one/support `.github/ISSUE_TEMPLATE/bug_report.yml` (lines 1–79), `feature_request.yml` (lines 1–36), `docs.yml` (lines 1–19), `config.yml` (lines 1–11); PR #15 (gh check 2026-10-06) for the project routing.

### A.5 README, verbatim

Headings are demoted to fit this document; everything else is unchanged.

#### Cognitum Support

Community home for **Cognitum** users. Source code lives in private repos; here you'll find releases, documentation, and a place to report issues.

Website: [cognitum.one](https://cognitum.one) · Order: [cognitum.one/order](https://cognitum.one/order) · Twitter: [@Cognitum](https://twitter.com/Cognitum) · LinkedIn: [Cognitum](https://linkedin.com/company/cognitum)

##### Downloads

###### Cognitum Seed firmware

The latest gold-image release is always on the [Releases page](https://github.com/cognitum-one/support/releases). Each release includes:

- `cognitum-seed-vX.Y.Z.img.gz` — full SD card image (~1.3 GB)
- `upgrade-seed.sh` — one-command upgrade script for existing seeds
- SHA256 checksum

**Quick install on a fresh SD card:**

```bash
# macOS / Linux
gunzip -c cognitum-seed-vX.Y.Z.img.gz | sudo dd of=/dev/rdiskN bs=4m
```

Or use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) with a custom image.

**Upgrade an existing seed (v0.8.1+):**

```bash
curl -sLO https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh
bash upgrade-seed.sh
```

###### Drivers & utilities

- **Windows**: USB gadget support is native on Windows 10+; no driver needed.
- **macOS**: native USB ethernet; no driver needed.
- **Linux**: native; you may need to enable shared connection on the USB interface.

##### Getting Started

1. **Plug** a Cognitum Seed into any USB port.
2. **Wait** 10 seconds for the device to boot.
3. **Open** `http://169.254.42.1/guide` in your browser.

See [Getting Started Guide](docs/getting-started.md) for details.

##### Report an Issue

- **Firmware bug?** [Open a bug report](https://github.com/cognitum-one/support/issues/new?template=bug_report.yml)
- **Feature request?** [Suggest a feature](https://github.com/cognitum-one/support/issues/new?template=feature_request.yml)
- **Documentation typo?** [Report a doc issue](https://github.com/cognitum-one/support/issues/new?template=docs.yml)

Before opening, please search [existing issues](https://github.com/cognitum-one/support/issues?q=is%3Aissue) first.

##### Documentation

- [Getting Started](docs/getting-started.md)
- [API Reference](docs/api.md)
- [Troubleshooting](docs/troubleshooting.md)
- [FAQ](docs/faq.md)

##### Learn more

- [Seed product deck](https://cognitum.one/seed)
- [V0 Appliance deck](https://cognitum.one/v0)
- [Technical deck](https://cognitum.one/deck/technical)
- [Security deck](https://cognitum.one/deck/security)
- [Privacy policy](https://cognitum.one/privacy)

##### License

Cognitum firmware is distributed under the terms of its EULA (see each release). Documentation in this repo is CC-BY-4.0 unless noted otherwise.

Source: cognitum-one/support `README.md` (lines 1–72).

## B. Getting started, drivers and USB networking

This section reproduces the four short support docs verbatim (B.1–B.4), then lists what the release notes and issues add about USB networking (B.5), and finally every http/https, port and path discrepancy found (B.6). The support docs were written in April 2026 for firmware v0.10.x and have not been updated; treat B.5 and B.6 as corrections.

### B.1 `docs/getting-started.md` (verbatim)

#### Getting Started

##### What you need

- 1x Cognitum Seed
- 1x USB-A or USB-C port on a computer (Windows 10+, macOS, or Linux)
- A web browser

##### Step 1 - Plug it in

Plug the Seed into any USB port. The activity LED should blink for 5-10 seconds as it boots.

##### Step 2 - Connect

The Seed presents itself as a network adapter with a static address. Open your browser to:

```
http://169.254.42.1/guide
```

This walks you through pairing the Seed with your local account.

##### Step 3 - Install a cog

Open `http://169.254.42.1/store` to browse the cog library. Cogs are small self-contained apps (Rust/WASM) that give the Seed new capabilities - sensor readers, ML models, communication bridges.

Click any cog to install. Installation takes a few seconds.

##### Step 4 - Connect to other seeds (optional)

If you have more than one Seed, they can form a local WiFi mesh. Open `http://169.254.42.1/mesh` to enable.

##### Troubleshooting

- **Guide page does not load** -> see [troubleshooting](troubleshooting.md)
- **Seed not detected on Windows** -> set firewall to Private for the USB adapter
- **Store shows "not installed"** -> your firmware is out of date; [upgrade](../README.md#upgrade-an-existing-seed)

Source: cognitum-one/support `docs/getting-started.md` (lines 1–37).

### B.2 `docs/troubleshooting.md` (verbatim)

#### Troubleshooting

##### Guide page blank

**Symptom:** `http://169.254.42.1/guide` loads but shows nothing.

**Fix:**
1. Wait 60 seconds after plugging in - first-boot takes time.
2. If still blank, unplug and replug.
3. Check that your computer assigned a `169.254.42.x` address to the Cognitum USB adapter.

##### Cog Store says "not installed"

**Symptom:** `/store` shows "Cog Store not installed".

**Fix:** your firmware predates the embedded store. Upgrade to the latest release via `upgrade-seed.sh`.

##### HTTPS certificate warning

The Seed uses a self-signed CA the first time you visit. Accept the warning (or install the CA cert from `http://169.254.42.1/ca.crt`).

##### Still stuck?

Open a [bug report](https://github.com/cognitum-one/support/issues/new?template=bug_report.yml) with your firmware version and host OS.

Source: cognitum-one/support `docs/troubleshooting.md` (lines 1–24).

### B.3 `docs/faq.md` (verbatim)

#### FAQ

###### Does the Seed require an internet connection?
No. The Seed is fully functional offline. Cloud sync is optional.

###### What data leaves the device?
Nothing, by default. If you opt in to cloud sync, only encrypted telemetry is sent.

###### Can I build my own cogs?
Yes - a cog development guide is coming soon.

###### How do I reset the Seed to factory defaults?
Unplug, hold the reset button (if present on your model), and replug. Or use the `/api/v1/factory-reset` endpoint.

###### Is the firmware open source?
The firmware source is currently closed. Documentation and community tools are open.

Source: cognitum-one/support `docs/faq.md` (lines 1–16).

### B.4 `docs/api.md` (verbatim)

#### API Reference

The Seed exposes a REST API on `http://169.254.42.1/`. All endpoints return JSON unless noted.

##### Status

- `GET /api/v1/status` - Device state, firmware version, uptime, vector count

##### Cogs

- `GET /api/v1/apps/installed` - installed cogs
- `GET /api/v1/apps/available` - cogs in the store
- `POST /api/v1/apps/install` - install a cog
- `DELETE /api/v1/apps/:id` - uninstall

##### Mesh

- `GET /api/v1/mesh/status` - peer list, connectivity
- `POST /api/v1/mesh/join` - join an existing mesh

##### Upgrade

- `GET /api/v1/upgrade/check` - check for new firmware
- `POST /api/v1/upgrade/apply` - trigger OTA

Full OpenAPI spec: available at `http://169.254.42.1/openapi.json` on a running seed.

Source: cognitum-one/support `docs/api.md` (lines 1–26).

### B.5 Drivers and USB networking: what the sources actually say

**Drivers (README, verbatim):**

```
- **Windows**: USB gadget support is native on Windows 10+; no driver needed.
- **macOS**: native USB ethernet; no driver needed.
- **Linux**: native; you may need to enable shared connection on the USB interface.
```

No driver download exists anywhere in the repo or its releases; the "Drivers & utilities" heading contains only those three lines.

**Which port to plug into.** The getting-started guide says "any USB port" on the computer. The v0.22.4 gold-image notes are specific about the Seed side: "Plug the Seed's inner micro-USB (labelled `USB`, not `PWR IN`) into a host, wait ~30 s, browse **`http://169.254.42.1/guide`**."

**Addresses.**

| Item | Value | Source |
|---|---|---|
| Seed address on the USB link | `169.254.42.1` | all docs |
| Host address handed out by the Seed's USB-gadget DHCP (firmware 0.22.4+) | `169.254.42.2`/24 | release v0.22.3 (intended notes), v0.22.4 ("Windows host took `169.254.42.2/PrefixOrigin=Dhcp`") |
| Host address before gadget DHCP existed / fallback | any APIPA `169.254.42.x` address ("Check that your computer assigned a `169.254.42.x` address to the Cognitum USB adapter") | `docs/troubleshooting.md` |
| Manual recovery address used by a reporter on Linux | `169.254.42.2/16` on the `enx<mac>` interface | issue #24 |
| Seed interface name | `usb0` | releases v0.22.3/v0.22.4, issue #24 |
| Setup-AP address (WiFi onboarding, not USB) | `192.168.4.1`, SSID `Cognitum-Setup-XXXX`, password `cognitum` | releases v0.22.4, v0.22.5 |

**Host behaviour per OS (firmware 0.22.4 and later, per release notes):**

```
- **Linux**: NetworkManager DHCPs `169.254.42.2` from the Seed (zero-touch — ADR-098 gadget-DHCP).
- **Windows / macOS**: same as before (APIPA still works as a fallback).
```

The gadget DHCP is "tiny `dnsmasq` bound to `usb0`". Before 0.22.4 a Linux host got no address automatically, which is what the README's "you may need to enable shared connection on the USB interface" refers to. The v0.22.5 notes add that the v0.22.4 gold image shipped with a stale `gadget-dhcp.leases` file that "broke Mac DHCP for ~1h after every flash"; v0.22.5 wipes it.

**What enumerates on the host.** From a reporter's Linux `dmesg` (issue #27) and the maintainer reply: the Seed presents a composite USB gadget, `idVendor=1d6b, idProduct=0104`, `Product: Cognitum Seed  Manufacturer: RuVector  SerialNumber: <device_id>`, made of `mass_storage` + `rndis` + `ncm` functions. Linux creates two interfaces, `cdc_ncm ... enx...: renamed from usb0` and `rndis_host ... enx...: renamed from usb1`. The mass-storage function is a small FAT drive (called "COGNITUM drive" in release seed-v0.22.17) containing `README.txt`, `STATUS.txt` and, from seed-v0.22.20, a `trust/` folder with `trust/install-trust.*` and `trust/cognitum-ca.pem` (the CA trust installer). On Windows a reporter saw it as drive `E:` (issue #43).

**Windows specifics from release notes.**

- seed-v0.22.1 fixed "USB gadget Windows-host hangs (issue #145)": function order in `configs/c.1` was `mass_storage, ncm, rndis`; Windows stalled on SCSI commands before the network driver bound, "taking out Explorer's UI thread for ~5 s per occurrence". Now `ncm`, `rndis`, then `mass_storage`.
- v0.22.3/v0.22.4 notes mention `docs/seed/windows-usb-troubleshooting.md` "(Win11 RNDIS Code-10 + Pi-Zero bus-power gotcha)" and list as remaining work "stop shipping RNDIS / drop its MS-OS compatible-ID (Win11 Code-10 polish)". That document lives in the private seed repo and is not in the support repo.
- `docs/getting-started.md`: "Seed not detected on Windows -> set firewall to Private for the USB adapter".

**Boot timing claims (they differ):**

| Source | Claim |
|---|---|
| README | "Wait 10 seconds for the device to boot." |
| `docs/getting-started.md` | "The activity LED should blink for 5-10 seconds as it boots." |
| `docs/troubleshooting.md` | "Wait 60 seconds after plugging in - first-boot takes time." |
| release v0.21.11 | "Wait ~60–90 s (first-boot regenerates identity + TLS automatically)" |
| release v0.22.4 / v0.22.5 | "Power on the Pi (~30–45 s)"; over USB "wait ~30 s" |
| issue #14 (reporter, agreed by maintainer) | HTTPS on 8443 only comes up after WiFi setup → cert auto-provision (~2 min) → seed reboot |

**Known USB-link failure modes (details in section F):**

- After an agent restart (e.g. an OTA) on firmware 0.22.5, the Seed's firewall blocks DHCP on `usb0`, so a re-plugged Linux host gets no address; self-assign `169.254.42.2/16` (issue #24, cause confirmed by maintainer).
- Unstable enumeration (`NETDEV WATCHDOG`, `device descriptor read/64, error -110`) when the Seed is also PoE-powered; maintainer guidance is "remove PoE before USB recovery" (issue #27).
- On units with the BCM43430/1 WiFi chip the Setup AP flapped until seed-v0.22.19 (WiFi, not USB, but it affects the alternative onboarding path).

Source: cognitum-one/support `README.md` (lines 33–45), `docs/getting-started.md`, `docs/troubleshooting.md`; releases seed-v0.22.1, v0.22.3, v0.22.4, v0.22.5, seed-v0.22.17, seed-v0.22.20; issues #14, #24, #27, #43.

### B.6 http vs https, ports and path discrepancies

Each row is a place where the support docs disagree with another source. None of these was resolved by testing.

| # | Support doc says | Other source says | Notes |
|---|---|---|---|
| 1 | `docs/api.md` line 3: "The Seed exposes a REST API on `http://169.254.42.1/`" (plain HTTP, port 80) | The Python SDK is stated (by the brief for this reference; the SDK itself is outside this part) to use `https://169.254.42.1:8443/api/v1` | Both listeners exist. Release v0.21.11: "Once on WiFi, the seed is reachable on its LAN IP at `:80` (HTTP) and `:8443` (HTTPS)". Issue #16 (reporter): agent env `BIND_PORT=8443`, API on `:80` and `:8443`. Reporters and maintainers use `https://<seed>:8443/api/v1/...` with `curl -k` and a bearer token in issues #11, #13, #21, #24, #25, #26, #61, #62; maintainers use `http://169.254.42.1/mcp` over USB in issues #10 and #12 |
| 2 | README and getting-started lead with `http://169.254.42.1/guide` | Issue #14 (reporter): printed/stickered guidance and `seed.cognitum.one` pointed first-time users at `https://<seed-ip>:8443/guide`, which fails on first boot | Maintainer agreed "on every point" and showed: `curl -sk -I http://<seed-ip>/guide  # → 200 OK (immediate, before cert auto-provision)` and `curl -sk -I https://<seed-ip>:8443/guide  # → 200 OK after WiFi-setup → cert provision → reboot (~2 min)`. So: HTTP/80 is the first-touch URL; HTTPS/8443 only works after a certificate exists |
| 3 | Troubleshooting: install the CA cert from `http://169.254.42.1/ca.crt` | seed-v0.22.20/22: the supported path is the installer on the USB drive (`trust/install-trust.*`, `trust/cognitum-ca.pem`); the CA on disk is `/var/lib/cognitum/tls/ca.pem`; the earlier guide workaround was "manual `ssh + cat ca.pem`" | No other source mentions a `/ca.crt` URL. Before seed-v0.22.22 the `trust/cognitum-ca.pem` file could be corrupted (163 trailing NUL bytes) and macOS silently rejected it |
| 4 | `docs/api.md`: `GET /api/v1/apps/installed` lists installed cogs | Issues #32, #52, #54 and release seed-v0.22.7 use `GET /api/v1/apps`, returning `{"installed":[...],"count":N}` | `/api/v1/apps/installed` appears nowhere else. `/api/v1/apps/available` and `POST /api/v1/apps/install` are corroborated (releases v0.22.5, seed-v0.22.1) |
| 5 | `docs/api.md`: `GET /api/v1/upgrade/check`, `POST /api/v1/upgrade/apply` | Every maintainer and reporter example uses `POST /api/v1/ota/check-now` (issues #11, #19, #24, #26; release seed-v0.22.20) | seed-v0.22.1 mentions HTTP body-limit exceptions for `/firmware/` and `/upgrade/` paths, so an `/upgrade/` family exists in the agent, but no source shows `/upgrade/check` or `/upgrade/apply` being called or their response shape |
| 6 | `docs/api.md`: OpenAPI at `http://169.254.42.1/openapi.json` | Issue #47 (reporter) refers to "the device's `/.well-known/openapi.json`" | Unresolved; see section I |
| 7 | FAQ: factory reset via "the `/api/v1/factory-reset` endpoint" (no method given) or a reset button "if present on your model" | No release note or issue mentions `/api/v1/factory-reset`. Issue #35 mentions `/api/v1/v0/onboarding/reset` and `/api/v1/v0/identity/reset-token`, but those are V0 appliance routes on port 9000 | Unverified |
| 8 | getting-started: mesh setup at `http://169.254.42.1/mesh` | Later firmware configures mesh from the `/setup` wizard's "Have more than one Seed?" section (release v0.22.4) | A `/mesh` page is not mentioned in any release note |
| 9 | Release notes for gold images: reach the seed at `https://cognitum.local:8443/` after WiFi onboarding | seed-v0.22.7: "Every seed advertises mDNS as `cognitum-XXXX.local` (e.g. `cognitum-8b40.local`), not the bare `cognitum.local` the guide page hardcoded in ~22 example commands" | Use `cognitum-XXXX.local` or the IP. seed-v0.22.18 says the image previously shipped no `_cognitum._tcp` avahi service file at all (see section H) |
| 10 | README: each release includes `cognitum-seed-vX.Y.Z.img.gz` (~1.3 GB), `upgrade-seed.sh` and a checksum; upgrade with `releases/latest/download/upgrade-seed.sh` | Images since v0.22.4 are `.img.xz`; v0.22.5 and all 16 `seed-v*` releases have no `upgrade-seed.sh`; GitHub's "latest" release is `seed-v0.24.3`, so the README URL returns 404 (gh/curl check 2026-10-06) | See section D.2 |
| 11 | FAQ: "Nothing [leaves the device], by default." | Release notes describe default-on cloud interactions for a WiFi-connected seed: OTA checks against `gs://cognitum-apps/firmware/latest.json`, a heartbeat that "carries `public_key`" to the cloud (seed-v0.22.0), cloud-signed TLS certificates (v0.21.11, seed-v0.22.20), mesh registration with `cognitum-mesh-ctrl` (issues #1, #44, #62) | The FAQ predates these notes; whether each is opt-in is not stated. See section H |
| 12 | The ESP32 doc's `curl` examples (`SEED=http://<SEED_IP>`) send no `Authorization` header | Release v0.21.11 says WiFi-connect needs auth; issue #26 shows `401 {"error":"Bearer token required for WiFi access. Pair via USB first."}` for requests arriving over the LAN | Which origins (USB, localhost, LAN) need a bearer token for `/api/v1/apps/*` is not documented in this repo. See section G and section I |

Other web UI paths that exist on the Seed according to release notes: `/guide`, `/store`, `/framework`, `/setup` (wizard), `/mcp` (MCP Streamable HTTP), `/` (seed-v0.22.7 lists `/guide`, `/framework`, `/store`, `/` as the HTML surface).

Source: cognitum-one/support `docs/api.md`, `docs/faq.md`, `docs/troubleshooting.md`, `docs/getting-started.md`, `README.md`; releases v0.21.11, v0.22.4, v0.22.5, seed-v0.22.0, seed-v0.22.1, seed-v0.22.7, seed-v0.22.18, seed-v0.22.20, seed-v0.22.22; issues #10–#14, #16, #24, #26, #32, #35, #47, #52, #54, #61, #62.

## C. Firmware releases

### C.1 Tag families and how to read the table

The Releases page of `cognitum-one/support` carries two kinds of release:

- **Gold image** (`vX.Y.Z` tags, title "Cognitum Seed Gold Image"): a full SD-card image for the Raspberry Pi Zero 2 W. Five exist: v0.10.11.5, v0.21.11, v0.22.3 (withdrawn, assets removed), v0.22.4, v0.22.5. **v0.22.5 is the newest gold image** — there is no SD image for any later firmware in this repo.
- **Seed Agent** (`seed-vX.Y.Z` tags, title "Cognitum Seed Agent"): the single `cognitum-agent` binary (32-bit ARM ELF, target `armv7-unknown-linux-gnueabihf`) plus `.sha256` and Ed25519 `.sig`. Sixteen exist, seed-v0.21.12 through seed-v0.24.3. These are what the over-the-air updater delivers. seed-v0.24.3 additionally ships a second binary, `cognitum-csi-relay`.

A device "running firmware 0.22.5" is running agent 0.22.5, which is both the `seed-v0.22.5` agent release and the agent bundled in the `v0.22.5` gold image (binary sha `61b504cd1b3c22cca85d9d510a0f3517d6704ba9e70c29f9f5f59b5b77c15b1b` per the v0.22.5 notes).

GitHub marks `seed-v0.24.3` as the "latest" release (gh check 2026-10-06).

### C.2 All releases, chronological

Sizes are the exact byte counts from the GitHub API with a rounded human-readable value. All asset URLs follow `https://github.com/cognitum-one/support/releases/download/<tag>/<asset>`.

| # | Tag | Title | Published (UTC) | Type | Status | Assets (size) |
|---|---|---|---|---|---|---|
| 1 | `v0.10.11.5` | v0.10.11.5 — Cognitum Seed Gold Image | 2026-04-15 18:02:09 | Gold image (SD) | release | `cognitum-seed-v0.10.11.5.img.gz` (1,363,376,523 bytes, 1.36 GB)<br>`cognitum-seed-v0.10.11.5.img.gz.sha256` (98 bytes, 98 B)<br>`upgrade-seed.sh` (13,471 bytes, 13.5 kB) |
| 2 | `v0.21.11` | v0.21.11 — Cognitum Seed Gold Image | 2026-05-01 10:53:34 | Gold image (SD) | release | `cognitum-seed-v0.21.11.img.gz` (1,538,355,643 bytes, 1.54 GB)<br>`cognitum-seed-v0.21.11.img.gz.sha256` (117 bytes, 117 B)<br>`upgrade-seed.sh` (13,471 bytes, 13.5 kB) |
| 3 | `seed-v0.21.12` | Cognitum Seed Agent v0.21.12 | 2026-05-06 10:37:52 | Agent binary | release | `cognitum-agent-v0.21.12-armhf` (5,901,624 bytes, 5.90 MB)<br>`cognitum-agent-v0.21.12-armhf.sha256` (96 bytes, 96 B)<br>`cognitum-agent-v0.21.12-armhf.sig` (128 bytes, 128 B) |
| 4 | `seed-v0.22.0` | Cognitum Seed Agent v0.22.0 | 2026-05-07 07:50:26 | Agent binary | release | `cognitum-agent-v0.22.0-arm` (6,884,664 bytes, 6.88 MB)<br>`cognitum-agent-v0.22.0-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.0-arm.sig` (128 bytes, 128 B) |
| 5 | `seed-v0.22.1` | Cognitum Seed Agent v0.22.1 | 2026-05-12 13:50:10 | Agent binary | release | `cognitum-agent-v0.22.1-arm` (6,950,208 bytes, 6.95 MB)<br>`cognitum-agent-v0.22.1-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.1-arm.sig` (128 bytes, 128 B) |
| 6 | `seed-v0.22.2` | Cognitum Seed Agent v0.22.2 | 2026-05-12 14:31:39 | Agent binary | release | `cognitum-agent-v0.22.2-arm` (6,950,208 bytes, 6.95 MB)<br>`cognitum-agent-v0.22.2-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.2-arm.sig` (128 bytes, 128 B) |
| 7 | `v0.22.3` | v0.22.3 — ⛔ WITHDRAWN (broken /etc/passwd — do not use) | 2026-05-13 14:23:15 | Gold image (SD) | **WITHDRAWN**; prerelease flag set; assets removed | none |
| 8 | `v0.22.4` | v0.22.4 — Cognitum Seed Gold Image | 2026-05-13 20:52:32 | Gold image (SD) | release | `cognitum-seed-v0.22.4.img.xz` (2,018,284,200 bytes, 2.02 GB)<br>`cognitum-seed-v0.22.4.img.xz.sha256` (95 bytes, 95 B)<br>`RELEASE.txt` (1,410 bytes, 1.4 kB)<br>`upgrade-seed.sh` (13,471 bytes, 13.5 kB) |
| 9 | `seed-v0.22.5` | Cognitum Seed Agent v0.22.5 | 2026-05-14 16:47:42 | Agent binary | release — **reader's version** | `cognitum-agent-v0.22.5-arm` (7,015,752 bytes, 7.02 MB)<br>`cognitum-agent-v0.22.5-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.5-arm.sig` (128 bytes, 128 B) |
| 10 | `v0.22.5` | v0.22.5 — Cognitum Seed Gold Image | 2026-05-14 17:11:40 | Gold image (SD) | release — **reader's version** | `cognitum-seed-v0.22.5.img.xz` (1,192,024,672 bytes, 1.19 GB)<br>`cognitum-seed-v0.22.5.img.xz.sha256` (95 bytes, 95 B)<br>`RELEASE.txt` (2,087 bytes, 2.1 kB) |
| 11 | `seed-v0.22.6` | Cognitum Seed Agent v0.22.6 | 2026-05-16 09:15:32 | Agent binary | release | `cognitum-agent-v0.22.6-arm` (7,015,744 bytes, 7.02 MB)<br>`cognitum-agent-v0.22.6-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.6-arm.sig` (128 bytes, 128 B) |
| 12 | `seed-v0.22.7` | Cognitum Seed Agent v0.22.7 | 2026-05-18 10:13:18 | Agent binary | release | `cognitum-agent-v0.22.7-arm` (7,015,752 bytes, 7.02 MB)<br>`cognitum-agent-v0.22.7-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.22.7-arm.sig` (128 bytes, 128 B) |
| 13 | `seed-v0.22.17` | Cognitum Seed Agent v0.22.17 | 2026-06-26 13:40:49 | Agent binary | release | `cognitum-agent-v0.22.17-arm` (7,212,368 bytes, 7.21 MB)<br>`cognitum-agent-v0.22.17-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.17-arm.sig` (128 bytes, 128 B) |
| 14 | `seed-v0.22.18` | Cognitum Seed Agent v0.22.18 | 2026-06-29 12:43:33 | Agent binary | release | `cognitum-agent-v0.22.18-arm` (7,277,912 bytes, 7.28 MB)<br>`cognitum-agent-v0.22.18-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.18-arm.sig` (128 bytes, 128 B) |
| 15 | `seed-v0.22.19` | Cognitum Seed Agent v0.22.19 | 2026-06-29 14:16:10 | Agent binary | release | `cognitum-agent-v0.22.19-arm` (7,212,376 bytes, 7.21 MB)<br>`cognitum-agent-v0.22.19-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.19-arm.sig` (128 bytes, 128 B) |
| 16 | `seed-v0.22.20` | Cognitum Seed Agent v0.22.20 | 2026-07-06 09:17:09 | Agent binary | release | `cognitum-agent-v0.22.20-arm` (7,277,912 bytes, 7.28 MB)<br>`cognitum-agent-v0.22.20-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.20-arm.sig` (128 bytes, 128 B) |
| 17 | `seed-v0.22.21` | Cognitum Seed Agent v0.22.21 | 2026-07-06 11:30:39 | Agent binary | release | `cognitum-agent-v0.22.21-arm` (7,277,904 bytes, 7.28 MB)<br>`cognitum-agent-v0.22.21-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.21-arm.sig` (128 bytes, 128 B) |
| 18 | `seed-v0.22.22` | Cognitum Seed Agent v0.22.22 | 2026-07-06 12:21:02 | Agent binary | release | `cognitum-agent-v0.22.22-arm` (7,277,904 bytes, 7.28 MB)<br>`cognitum-agent-v0.22.22-arm.sha256` (94 bytes, 94 B)<br>`cognitum-agent-v0.22.22-arm.sig` (128 bytes, 128 B) |
| 19 | `seed-v0.23.0` | Cognitum Seed Agent v0.23.0 | 2026-07-17 11:58:20 | Agent binary | release | `cognitum-agent-v0.23.0-arm` (7,277,912 bytes, 7.28 MB)<br>`cognitum-agent-v0.23.0-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.23.0-arm.sig` (128 bytes, 128 B) |
| 20 | `seed-v0.24.1` | Cognitum Seed Agent v0.24.1 | 2026-07-31 14:03:16 | Agent binary | release | `cognitum-agent-v0.24.1-arm` (9,048,000 bytes, 9.05 MB)<br>`cognitum-agent-v0.24.1-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.24.1-arm.sig` (129 bytes, 129 B) |
| 21 | `seed-v0.24.3` | Cognitum Seed v0.24.3 | 2026-08-13 15:12:37 | Agent binary | release — GitHub "latest" | `cognitum-agent-v0.24.3-arm` (9,244,608 bytes, 9.24 MB)<br>`cognitum-agent-v0.24.3-arm.sha256` (93 bytes, 93 B)<br>`cognitum-agent-v0.24.3-arm.sig` (128 bytes, 128 B)<br>`cognitum-csi-relay-v0.24.3-arm` (658,592 bytes, 658.6 kB)<br>`cognitum-csi-relay-v0.24.3-arm.sha256` (97 bytes, 97 B)<br>`cognitum-csi-relay-v0.24.3-arm.sig` (128 bytes, 128 B) |

Source: cognitum-one/support releases (all 21), as returned by the GitHub API.

**Versions that exist but have no release in this repo.** The sources mention agent versions that were never published here: 0.22.8 (issue #44: "Root cause fixed in seed **v0.22.8**", rolled out "via OTA (stable)"; issues #61/#62 were filed against 0.22.8), 0.22.15 (issue #1, 2026-06-24: "the fleet is on v0.22.15"), 0.23.3 (seed-v0.24.1 notes: "Retain and verify the v0.23.3 rollback artifact"), 0.24.0 (seed-v0.24.1 is "the v0.24.0 feature candidate plus..."), 0.24.2 (seed-v0.24.3 is "Changes since v0.24.2"). No notes exist here for 0.22.8–0.22.16, 0.23.1–0.23.3, 0.24.0 or 0.24.2, so whatever changed in those versions (including anything about CSI ingestion) is not documented in this repo. See section I.

### C.3 What changed after 0.22.5 (the reader's version)

Firmware 0.22.5 was published 2026-05-14. Eleven later agent releases are documented here. In order, with the items that matter for setup, USB, WiFi, pairing, ESP32/CSI and presence called out:

| Version | Date | Headline | Relevance to a presence-detection user |
|---|---|---|---|
| 0.22.6 | 2026-05-16 | `/framework` Identity card works on WiFi origins; HTTP "Slowloris" guard | Fixes a lock-out where eight idle keep-alive connections made every endpoint return `{"error":"busy"}`. On 0.22.5 this bug is present |
| 0.22.7 | 2026-05-18 | Rest of `/framework` (Test Connection, **ESP32**, Mesh, Firmware OTA cards) works from a LAN IP; new `/api/v1/firmware/esp32` REST endpoint; guide commands use the real host name; `Cache-Control: no-cache`; `/api/v1/apps` no longer hides cogs with an empty `manifest.json` | On 0.22.5 any browser on a normal LAN IP gets 403 from `/mcp` before the token is even checked, and a cog whose manifest write was interrupted (the example given is `health-monitor`) silently disappears from the installed list |
| 0.22.8 (no notes here) | by 2026-06-12 | Mesh thread panic on non-UTF8 `device_id` fixed (issue #44) | Mesh only |
| 0.22.17 | 2026-06-26 | `GET /api/v1/rvf/export` for the V0 aggregator; golden-image CI build repaired | Only matters with a V0 hub |
| 0.22.18 | 2026-06-29 | Image now advertises `_cognitum._tcp` over mDNS; setup wizard no longer leaves an orphan `setup-wizard` pairing | Pairing: on 0.22.5 a seed set up through the Setup AP ends up with a `setup-wizard` client that blocks later adoption by a V0 over WiFi with `403 "pairing window can only be opened from localhost, USB, Setup WiFi AP, or with a valid Bearer token"` |
| 0.22.19 | 2026-06-29 | Setup AP no longer flaps on BCM43430/1 chips; auto-mesh no longer tears the Setup AP down | WiFi onboarding. Also relevant if ESP32 nodes are joined to the Seed's own AP |
| 0.22.20 | 2026-07-06 | TLS trust installer on the USB drive restored; leaf certs shortened to 825 days | HTTPS trust (Safari) |
| 0.22.21 | 2026-07-06 | Forces re-issue of old 5-year certs | HTTPS trust |
| 0.22.22 | 2026-07-06 | Fixes corrupted `trust/cognitum-ca.pem` on the USB drive | HTTPS trust on macOS |
| 0.23.0 | 2026-07-17 | Cloud inference (`cloud-inference` cog, owner `cog_` key); `app-registry.json` reconciled with live catalog v2.3.1 | The notes name **`presence-field`** as a cog in the live store and say six cogs "including `health-monitor`" had their `sha256` at stake. First mention of `presence-field` in any release note |
| 0.24.1 | 2026-07-31 | Standalone Seed ownership, account-backed cloud inference; cog lifecycle truthfulness | "After applying cog configuration, verify that a restarted cog survives its initial startup window before reporting `restarted: true`"; cog children are reaped after exit (zombie fix, cf. issue #52); live-registry outage returns `503`; new `owner-browser` bearer scoped to owner OAuth routes |
| 0.24.3 | 2026-08-13 | Mesh control-plane snapshots; **CSI accepted-packet state hardening**; ships `cognitum-csi-relay` | The only release whose notes mention CSI on the Seed. Adds persisted "accepted-packet" state so that "rejected traffic" cannot "refresh data-source availability", and distinguishes "synthetic and unauthenticated compatibility paths" from "verified real-source evidence" |

**Is upgrading from 0.22.5 recommended by the notes?** No release note contains an explicit "you should upgrade" statement or a minimum-supported-version statement. What the sources do say:

- The agent is designed to update itself. seed-v0.21.12: "OTA: published to the `stable` channel; production fleet picks this up automatically on the next `seedCheckUpdate` cycle." Maintainer in issue #11: "paired seeds will auto-update within ~6 hours." A seed that is still on 0.22.5 has therefore either had no internet connection since May 2026, or its OTA is failing. (Issue #24 documents one way an OTA from 0.22.5 fails.)
- Maintainers repeatedly answer bug reports with "fixed in vX, rolling out via OTA" (issues #1, #11, #13, #44), i.e. the supported state is "current stable".
- Everything in the ESP32 onboarding document (section E) was written in July 2026 against later firmware; the one end-to-end presence report in the tracker (issue #67) used Seed firmware 0.24.1 with ESP32 firmware 0.8.4. No source shows the `presence-field` / `cognitum-csi-relay` / port 5006 data path working on 0.22.5, and no source says in which agent version that path first appeared (section I).
- seed-v0.24.3 states its OTA "replaces only the agent binary. Device identity, TLS and pairing material, WiFi configuration, vector data, installed cogs, and the persisted Mesh control cache are preserved", and that the relay is "a separate Path-B OTA asset".

**Everything in the release notes about presence / CSI / ESP32 / sensors**, collected:

- v0.21.11: "ESP32 setup wizard rework + autonomous bridge on the seed itself (ADR-069)".
- seed-v0.22.0 showcase scripts include a `sensor-classifier`.
- seed-v0.22.1: mentions the `sleep-apnea` cog (a "legacy cog" without an HTTP API surface); per-cog loopback rule — a cog that binds `0.0.0.0` is killed with 403 (`NotLoopback`), which is the same rule that makes a cog binding `0.0.0.0:5006` illegal on later firmware.
- seed-v0.22.7: `/framework` ESP32 card; `/api/v1/firmware/esp32` REST mirror of the MCP tool `esp32_flash_url`; `health-monitor` cog named.
- seed-v0.22.19: `GET /api/v1/network/status` → `setup_wifi.active: true`.
- seed-v0.23.0: `presence-field` and `health-monitor` named as live-store cogs; `health-monitor` observed running on the test seed.
- seed-v0.24.3: CSI accepted-packet state, `cognitum-csi-relay` binary (658,592 bytes), "ADR-108 relay claims".

No release note mentions the `presence` cog, port 5005/5006/5008, `esp32-udp`, or the `source` field. Those appear only in `docs/esp32-onboarding.md`, PR #66 and the issues.

Source: cognitum-one/support releases seed-v0.22.6 … seed-v0.24.3, v0.21.11, seed-v0.22.0, seed-v0.22.1; issues #1, #11, #13, #24, #44, #61, #62, #67.

### C.4 Release notes, one subsection per release

Each subsection starts with a short orientation written for this reference, followed by the release body reproduced verbatim (headings demoted so they nest here; nothing else changed, including emoji and typos in the originals). References such as `#150` or `PR #162` inside release bodies point at the private `cognitum-one/seed` repo unless they say `support#N`.

#### C.4.1 `v0.10.11.5` — v0.10.11.5 — Cognitum Seed Gold Image

- **Published:** 2026-04-15T18:02:09Z
- **Type:** Gold image; prerelease flag: false
- **Assets:**
  - `cognitum-seed-v0.10.11.5.img.gz` — 1,363,376,523 bytes (1.36 GB) — `https://github.com/cognitum-one/support/releases/download/v0.10.11.5/cognitum-seed-v0.10.11.5.img.gz`
  - `cognitum-seed-v0.10.11.5.img.gz.sha256` — 98 bytes (98 B) — `https://github.com/cognitum-one/support/releases/download/v0.10.11.5/cognitum-seed-v0.10.11.5.img.gz.sha256`
  - `upgrade-seed.sh` — 13,471 bytes (13.5 kB) — `https://github.com/cognitum-one/support/releases/download/v0.10.11.5/upgrade-seed.sh`

**Orientation.** First public gold image. The notes are short: mesh, embedded cog store, OTA auto-pull, HTTPS first-boot. No checksum is printed in the body (use the `.sha256` asset). The agent in this image self-reports `firmware_version: "0.10.11"` (issue #1, reporter). Relevance: establishes the `gunzip | dd` flashing command and `upgrade-seed.sh`; nothing about sensors.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: v0.10.11.5 -->

##### Cognitum Seed v0.10.11.5

First public release of the Cognitum Seed gold image. Ships with the full cognitum-agent, mesh networking, cog store, and OTA update support.

###### Downloads

- **`cognitum-seed-v0.10.11.5.img.gz`** — full SD card image (1.3 GB)
- **`upgrade-seed.sh`** — one-command upgrade script for existing seeds (v0.8.1 or later)
- **`cognitum-seed-v0.10.11.5.img.gz.sha256`** — SHA256 checksum

###### Quick install

**Fresh SD card** (16GB+, macOS/Linux):
```bash
gunzip -c cognitum-seed-v0.10.11.5.img.gz | sudo dd of=/dev/rdiskN bs=4m
```

**Upgrade existing seed** (over USB):
```bash
curl -sLO https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh
bash upgrade-seed.sh
```

Or use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) with a custom image.

###### What's new

- **Mesh 3-scenario connectivity** — adjacent, NAT-traversed, and relay fallback
- **Cog store embedded** — browse and install cogs directly from the device
- **OTA auto-pull** — seeds check for updates on boot
- **HTTPS first-boot** — self-signed CA installed automatically
- **Air-gapped CA sync** — USB volume provides CA cert for offline setup

###### Hardware

Designed for **Raspberry Pi Zero 2 W** (armhf). Draws <1.5W. Plug-and-play over USB.

###### Known issues

See the [issues tracker](https://github.com/cognitum-one/support/issues) for active bug reports.

###### Getting help

- [Getting Started](https://github.com/cognitum-one/support/blob/main/docs/getting-started.md)
- [Troubleshooting](https://github.com/cognitum-one/support/blob/main/docs/troubleshooting.md)
- [Report a bug](https://github.com/cognitum-one/support/issues/new?template=bug_report.yml)

<!-- end verbatim release body: v0.10.11.5 -->

Source: cognitum-one/support release v0.10.11.5

#### C.4.2 `v0.21.11` — v0.21.11 — Cognitum Seed Gold Image

- **Published:** 2026-05-01T10:53:34Z
- **Type:** Gold image; prerelease flag: false
- **Assets:**
  - `cognitum-seed-v0.21.11.img.gz` — 1,538,355,643 bytes (1.54 GB) — `https://github.com/cognitum-one/support/releases/download/v0.21.11/cognitum-seed-v0.21.11.img.gz`
  - `cognitum-seed-v0.21.11.img.gz.sha256` — 117 bytes (117 B) — `https://github.com/cognitum-one/support/releases/download/v0.21.11/cognitum-seed-v0.21.11.img.gz.sha256`
  - `upgrade-seed.sh` — 13,471 bytes (13.5 kB) — `https://github.com/cognitum-one/support/releases/download/v0.21.11/upgrade-seed.sh`

**Orientation.** Second gold image, cumulative over eleven unpublished point releases. **This is the only release that prints the default SSH credentials and the pairing/WiFi API calls**, and it introduces the first-boot identity regeneration. It also mentions the "ESP32 setup wizard rework + autonomous bridge on the seed itself (ADR-069)" and the MCP surface (130 tools). The withdrawn v0.22.3 notes told users to fall back to this image.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: v0.21.11 -->

##### Cognitum Seed v0.21.11

Gold image for the Cognitum Seed (Pi Zero 2 W). Cumulative since v0.10.11.5 — eleven point releases of feature work, security hardening, and the ADR-092 Cognitum Framework.

###### Downloads

- **`cognitum-seed-v0.21.11.img.gz`** — full SD card image (1.43 GB compressed / 15.63 GB raw)
- **`cognitum-seed-v0.21.11.img.gz.sha256`** — SHA256 checksum
- **`upgrade-seed.sh`** — one-command in-place upgrade for any seed v0.8.1+ (no reflash needed)

```
sha256: d5ddebd801b6d7cd8b16f7bf4212486fdc3d7fab96f320998f7960c3d0e8c204
```

###### Quick install

**Fresh SD card** (16 GB+, macOS / Linux):
```bash
gunzip -c cognitum-seed-v0.21.11.img.gz | sudo dd of=/dev/rdiskN bs=4m
```
Or use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) → "Use custom" → select the `.img.gz` file directly.

**Upgrade an existing seed** (over USB):
```bash
curl -sLO https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh
bash upgrade-seed.sh                  # USB at 169.254.42.1
bash upgrade-seed.sh 192.168.1.62     # or by wifi IP
```

###### What's new since v0.10.11.5

**Cog runtime contract (ADR-080)**
- Schema-driven cog config → argv translation: configured values now actually reach the spawned process (#117, PR #118)
- SHA256-verified cog binary install with the registry's expected hash (PR #115)
- Robust cog process lifecycle: SIGTERM → poll → SIGKILL → waitpid; no orphan accumulation across install/start/stop/uninstall cycles (#120, PR #118)
- Cog binaries set executable mode in `open(2)` (TLS-thread seccomp-safe path)

**ADR-092 Cognitum Framework**
- 130 MCP tools across 22 groups, 3 scopes (default 40 / minimal 34 / full 130)
- Browser-friendly `/mcp` (Streamable HTTP); inline framework UI, guide, store
- Real-schema Configure modal (no more handwritten forms per cog)

**Fleet operations**
- ESP32 setup wizard rework + autonomous bridge on the seed itself (ADR-069)
- Cloud Run sync (`cognitum-seed` service); fleet visibility via `manage.cognitum.one`
- Per-thread seccomp filter on the TLS listener (PR #56)

**Image / first-boot hygiene (ADR-061, ADR-089)**
- `.needs-first-boot` sentinel regenerates device_id + Ed25519 keypair on every fresh flash
- `.needs-ca-cert` sentinel triggers `cognitum-auto-cert.service` on first boot — tries cloud-signed cert, falls back to local CA (#121, PR #122)
- 10-step sanitize process documented in `scripts/cognitum/create-release-image.sh`

###### Verified

Three SD cards flashed from this exact `.img.gz` and booted on three seeds. Every device-id below was auto-generated from `UNCONFIGURED` on first boot. Each completed the full life cycle: USB enumeration → first-boot device-id + cert → pair → WiFi connect → cog install over USB → cog install over WiFi → cog uninstall, no orphans:

| seed | device_id | WiFi |
|---|---|---|
| 1 | `84ab83b4-11e4-4da5-bcd5-6e6c6fe2a529` | `192.168.1.117` |
| 2 | `7e272946-da2f-477c-af5e-e495319e516b` | `192.168.1.105` (HTTPS:8443 ✓) |
| 3 | `c247b61d-4ab6-4bb5-841b-47ffd217f719` | `192.168.1.95` |

Pre-publish image was also Docker-mounted (ext4 ro,noload) and verified file-by-file: device-id = `UNCONFIGURED`, `apps/` `rvf-store/` `tls/` `staging/` all empty, both sentinels present, only `usb0.nmconnection` in WiFi configs, `bash_history` and `authorized_keys` zero bytes.

###### Default credentials

```
User:     genesis
Password: cognitum
```

###### After flashing

1. Insert SD card into Pi Zero 2 W and power on
2. Wait ~60–90 s (first-boot regenerates identity + TLS automatically)
3. Connect via USB (no network config required) → `http://169.254.42.1`
4. Open the 30 s pairing window: `POST /api/v1/pair/window`, then `POST /api/v1/pair {"client_name":"…"}` for a bearer token
5. Connect to WiFi: `POST /api/v1/wifi/connect {"ssid":"…","password":"…"}` (auth required)
6. Once on WiFi, the seed is reachable on its LAN IP at `:80` (HTTP) and `:8443` (HTTPS)

Co-Authored-By: Ruflo & AQE

<!-- end verbatim release body: v0.21.11 -->

Source: cognitum-one/support release v0.21.11

#### C.4.3 `seed-v0.21.12` — Cognitum Seed Agent v0.21.12

- **Published:** 2026-05-06T10:37:52Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.21.12-armhf` — 5,901,624 bytes (5.90 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf`
  - `cognitum-agent-v0.21.12-armhf.sha256` — 96 bytes (96 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf.sha256`
  - `cognitum-agent-v0.21.12-armhf.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.21.12/cognitum-agent-v0.21.12-armhf.sig`

**Orientation.** First agent-only release (asset suffix `-armhf`; later releases use `-arm`). MCP session-header fix (support issue #10). **Contains the only manual install procedure for an agent binary** (stop service, `scp`, copy to `/opt/cognitum/cognitum-agent`) and the release-signing public key.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.21.12 -->

Cognitum Seed firmware — armhf binary for Raspberry Pi Zero 2 W (target `armv7-unknown-linux-gnueabihf`).

##### What's new

**MCP Streamable HTTP spec compliance + session enforcement** (cognitum-one/seed#126)

- Server emits `Mcp-Session-Id` header (canonical) per the MCP Streamable HTTP spec. `X-MCP-Session` is preserved as a legacy alias for the v0.21.x deprecation window and removed in v0.22.
- Inbound `Mcp-Session-Id` (or legacy `X-MCP-Session`) is now required on every non-initialize method. Missing or forged session headers are rejected with a clean `-32002` JSON-RPC error envelope (no more null-field response).
- CORS `Access-Control-Allow-Headers` + `Access-Control-Expose-Headers` updated so browser-based MCP clients can both echo and read the session header.
- `/framework` UI updated to capture the session ID from the initialize response and echo it on subsequent MCP calls.

Closes cognitum-one/support#10 (Claude Code MCP clients failing to connect) and cognitum-one/seed#68 (forged/missing session IDs accepted; null-envelope error).

##### Verification

Built and verified end-to-end on two Pi Zero 2 W seeds (`cognitum-3ffe` 7e272946-…, `cognitum-8b40` 84ab83b4-…). 35-check regression suite (REST + MCP lifecycle + headless-browser UI) all green.

##### Install

OTA: published to the `stable` channel; production fleet picks this up automatically on the next `seedCheckUpdate` cycle.

Manual:
```bash
# Verify integrity
sha256sum cognitum-agent-v0.21.12-armhf
# expected: 10854580a236dfc5f173a8f0c8a202d9f13a10db52ee6fea2a1cae4fed5bb73d

# Install (USB-attached seed)
ssh genesis@169.254.42.1 'sudo systemctl stop cognitum-agent'
scp cognitum-agent-v0.21.12-armhf genesis@169.254.42.1:/tmp/agent
ssh genesis@169.254.42.1 'sudo cp /tmp/agent /opt/cognitum/cognitum-agent && sudo chmod 755 /opt/cognitum/cognitum-agent && sudo systemctl start cognitum-agent'
```

##### Assets
- `cognitum-agent-v0.21.12-armhf` — stripped ARM ELF, 5.6 MiB
- `cognitum-agent-v0.21.12-armhf.sig` — Ed25519 signature (64 bytes, hex)
- `cognitum-agent-v0.21.12-armhf.sha256` — SHA-256 checksum

The signing public key is at `config/keys/release-signing.pub` in the seed repo (public key hex `126f58cfa6d3f423bcc0b0204fc03e5add85f50028077b7e51429417010c50c6`).

##### Source
- Squash commit: cognitum-one/seed@39c7f64
- Version bump: cognitum-one/seed@84589ac
- PR: cognitum-one/seed#126

##### Build
`armv7-unknown-linux-gnueabihf`, `--features mesh`, cross-compiled via `Dockerfile.armhf`.

<!-- end verbatim release body: seed-v0.21.12 -->

Source: cognitum-one/support release seed-v0.21.12

#### C.4.4 `seed-v0.22.0` — Cognitum Seed Agent v0.22.0

- **Published:** 2026-05-07T07:50:26Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.0-arm` — 6,884,664 bytes (6.88 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm`
  - `cognitum-agent-v0.22.0-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm.sha256`
  - `cognitum-agent-v0.22.0-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm.sig`

**Orientation.** On-device sparse LLM and OTA self-heal. Relevance: explains the OTA plumbing (`ota-update.sh`, `cognitum-ota.service`, the `bootstrap-helpers.conf` drop-in, `ProtectSystem=strict` sandbox) and names a known issue where "autonomous vector ingest stops after agent restart".

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.0 -->

##### Cognitum Seed Agent v0.22.0

###### Headline features

**Pi Zero Sparse LLM COG (ADR-094)**
First on-device transformer inference on the Pi Zero 2W. GGUF-format model loader with Q4_0 / Q4_K dequant, FastGRNN attention, KV-quantization, BPE tokenizer with Qwen merge rules, prefill + decode pipeline.

- HTTP API: `GET /api/v1/llm/sparse/info`, `GET /api/v1/llm/sparse/models`, `POST /api/v1/llm/sparse/generate`
- Bundled model slots: `smollm2-135m`, `qwen2.5-0.5b-q4` (download GGUF separately)
- Stub-mode generation for the model-less case (1 token / 1 ms on Pi Zero 2W)
- Showcase scripts under `docs/seed/sparse-llm-apps/`: sensor-classifier, log-annotator, edge-intent, mesh-narrator, anomaly-haiku

**Fleet self-heal (closes #129)**
Existing seeds with the pre-ADR-090 `ota-update.sh` on disk now self-rescue on first restart of any agent ≥ v0.22.0 — no manual SSH sweep required.

- `bootstrap_helpers()` now invoked on every privileged startup (probe-based detection: `geteuid() == 0` + `/opt/cognitum/scripts` exists), not only via `--bootstrap-helpers` arg. Fixes the chicken-and-egg where the systemd drop-in was the only way to trigger the helper, but the drop-in itself was what the helper installed.
- New `write_privileged()` helper falls back to `systemd-run --service-type=oneshot --collect --wait` when the agent's `ProtectSystem=strict` sandbox blocks direct writes to `/etc` or `/opt`. Lets the helper land its files even on seeds running the older base unit (whose `ReadWritePaths` predates `/opt/cognitum`).
- `.gitattributes` pins `eol=lf` for all shell / service / timer / conf files so Windows hosts can't bake CRLF into the embedded `ota-update.sh` (previously caused `env: 'bash\r': No such file or directory` on every `cognitum-ota.service` run from a Windows-built binary).
- `ota-update.sh` heartbeat body now carries `public_key` so the cloud (cognitum-one/mesh PR #4) can TOFU-write the registry slot for any device record that landed without one (46 / 48 fleet seeds).

**Build fix**
`Dockerfile.armhf` now builds with `--features mesh,sparse-llm`. Prior canonical builds shipped without sparse-llm despite the v0.22.0 headline implying otherwise.

###### Verification

End-to-end tested over USB on two physical Pi Zero 2W seeds:

| | Seed 1 — `7e272946` | Seed 2 — `84ab83b4` |
|---|---|---|
| firmware_version | 0.22.0 | 0.22.0 |
| Sparse-LLM endpoints | 200 across the matrix | 200 across the matrix |
| Heartbeat carries `public_key` | ✓ | ✓ |
| Patch B no-clobber on existing key | ✓ | ✓ |
| `ota-update.sh` (LF, 22067 B, sha `35249099…`) | ✓ | ✓ |
| Drop-in `bootstrap-helpers.conf` | ✓ | ✓ |
| Witness chain advancing | depth=920, epoch=869 | depth=2579, epoch=2471 |

Full evidence in cognitum-one/seed#132's verification comment.

###### Known issues

- cognitum-one/seed#134 — autonomous vector ingest stops after agent restart while the cognitive loop continues. Not a v0.22.0 regression (gate behavior is in `cognitive-container`, unchanged this release). Manual ingest unblocks. Investigation tracking the fleet impact.

###### Artifacts

| Filename | sha256 |
|---|---|
| `cognitum-agent-v0.22.0-arm` | `f87dffb72e2c063d40761ec9e4661a060224e46f9552cb7d141bd005a931e67f` |

ARM 32-bit ELF, 6,884,664 bytes (stripped). Built via `Dockerfile.armhf` from commit `d202f31`.

###### Related

- cognitum-one/seed#129 — root issue
- cognitum-one/seed#130 — agent-side fix (this release)
- cognitum-one/seed#132 — showcase scripts (this release)
- cognitum-one/seed#134 — autonomous-ingest investigation (open)
- cognitum-one/mesh PR #4 — Cloud Function patches (deployed 2026-05-06)

<!-- end verbatim release body: seed-v0.22.0 -->

Source: cognitum-one/support release seed-v0.22.0

#### C.4.5 `seed-v0.22.1` — Cognitum Seed Agent v0.22.1

- **Published:** 2026-05-12T13:50:10Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.1-arm` — 6,950,208 bytes (6.95 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm`
  - `cognitum-agent-v0.22.1-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm.sha256`
  - `cognitum-agent-v0.22.1-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm.sig`

**Orientation.** Large cog-runtime release. Relevance for sensing cogs: before this version `POST /apps/<id>/start` crashed cogs under seccomp and `/apps/<id>/stop` reported success without killing anything (so a stop/start cycle did not actually restart a cog); both are fixed here and therefore fixed in 0.22.5. Also introduces the cog HTTP proxy `/api/v1/cogs/<id>/*`, per-cog tokens, the loopback-only bind rule enforced by killing the cog, port-collision checks (HTTP 409), and the USB gadget function reorder for Windows hosts. Known constraint: unbounded growth of `/var/lib/cognitum/rvf-store/memopt.rvf` with a broken compactor.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.1 -->

##### [0.22.1] — 2026-05-12

Cognitive-pipeline cog ships as a first-class GCS-installable app. ADR-095
§§1, 3, 4, 6 implementations land; the lifted PR #133 sparse-LLM modules
are now packaged as `cognitum-one/cogs#17`'s `cognitive-pipeline` cog
(SmolLM2-135M + Qwen2.5-0.5B-Instruct Q4_K_M).

###### Fixed (post-canary blockers — 2026-05-12)
- **Install handler now downloads `assets[]` for default configs.**
  `POST /apps/install` with `{"id":"<cog>"}` (no `config` block) used to
  install the binary and skip every asset because `eval_required_when`
  saw an empty config and returned `false` for `config.<key> == '<val>'`.
  Cogs landed with `weight_mode: "stub"` and returned garbage tokens.
  Fix: new `extract_config_defaults(manifest)` parses the registry's
  `config:[...]` schema, pulls `key`+`default` for each entry, and the
  install handler merges defaults with the user's `config` (user wins)
  before evaluating `required_when`. 7 new tests cover string/number
  defaults, missing/null cases, and the merge-overrides-default path.
- **`/apps/<id>/start` no longer crashes cogs under seccomp.**
  Tokio's `signal::unix::OsExtraData::default` calls
  `UnixStream::pair()` which issues `socketpair(2)`. That syscall was
  missing from the agent's seccomp allowlist, so cogs spawned AFTER
  seccomp install (the `/start` path) died at runtime init with
  `failed to create UnixStream: PermissionDenied`, while cogs spawned
  DURING agent boot (before seccomp install) inherited a less-restricted
  filter and ran fine — making the regression invisible until a user
  hit `/start` for the first time. Added `SYS_socketpair` to the
  allowlist + regression-guarded by `test_critical_syscalls_present`.
- **`kill_app_processes` now actually kills.** `SYS_kill`, `SYS_tgkill`,
  and `SYS_tkill` were not in the seccomp allowlist, so every
  `libc::kill(pid, SIGTERM/SIGKILL)` returned `-1/EPERM` while the
  helper discarded the return value and reported "stopped, killed:1".
  `/apps/<id>/stop` succeeded on the wire, `find_pids_under` still saw
  the cog on the next `/start`, and the user got `already_running`.
  Fix: allowlist all three kill syscalls; `kill_app_processes` now also
  logs `kill(pid=N, SIGTERM/SIGKILL) failed: …` on non-zero return so
  future allowlist regressions don't go silent.
- **Post-spawn `ss --listening` verify gives Pi Zero 2W enough time
  to actually bind.** Bumped the timeout in both `/apps/install` and
  `/apps/<id>/start` from 1500 ms to 5000 ms. The cognitive-pipeline
  cog takes ~3 s on Pi Zero to finish Rust runtime init + axum setup
  + bind 127.0.0.1:8033, so the previous 1.5 s deadline returned
  `NotBound` while the cog was still starting; agent then sent SIGTERM
  to the still-initializing process, the signal queued, and the cog
  shut down cleanly the moment it finished installing its handlers.
  5 s gives plenty of margin on Pi Zero while still failing fast on
  truly stuck cogs.
- **Post-spawn verify tolerates ss stripping pid info.** The agent's
  seccomp filter blocked `capget(2)`; `ss --processes` calls capget
  to check its effective capability set and, on EPERM, falls back to
  emitting listeners *without* the `users:((..., pid=N, ...))` field.
  Pre-fix, `check_listener` classified this as `WrongPid { actual: 0 }`
  and the install handler killed the still-bound cog. Now: (i)
  `SYS_capget` is in the allowlist so ss exposes pid info in the
  first place; (ii) defense-in-depth — if pid info is still missing
  for some reason, a loopback bind on the right port is accepted as
  `OkBoundLocally` (single-tenant seed, we just spawned this), while
  a wildcard bind without pid info still fails to `NotLoopback`.
  Repro'd on cognitum-8b40 (device 52442d13) with the rc2/rc3 cycle.

###### Fixed (SSE proxy + Windows-host gadget — 2026-05-12)
- **SSE final-event garbage.** The lifted `handle_sparse_generate_sse`
  emitted the final usage event via `write!(writer, "data: {}\n\n",
  summary)` which makes the format machinery write byte-by-byte. Each
  write became a separate axum body chunk; clients that decode chunked
  transfer-encoding saw clean tokens, but `curl` showed chunk-length
  hex lines interleaved with the JSON. Now materializes the full event
  string before a single `write_all` call — matching the per-token
  write pattern. Lives in `repos/cogs` PR #17.
- **USB gadget Windows-host hangs (issue #145).** Function symlinks
  in `configs/c.1` were ordered `mass_storage, ncm, rndis` — Windows
  enumerators stalled on SCSI commands against the mass_storage LUN
  before the network class driver bound, taking out Explorer's UI
  thread for ~5 s per occurrence. Now: network functions are linked
  first (`ncm`, `rndis`, then `mass_storage`). Read-back assertion on
  `lun.0/removable=1` + `stall=1` so silently swallowed configfs
  writes (the original failure mode) log a WARN instead of looking
  successful. Existing `removable=1` / `stall=1` writes preserved.

###### Fixed (cogs-side sibling — packaged with this release)
- **`/api/v1/llm/sparse/tokenize` honors real BPE when tokenizer is on
  disk.** Previously fell back to the byte-level stub whenever the cache
  was cold (i.e. no preceding `/generate` call). Now loads
  `<COG_DATA_DIR>/<model>/tokenizer.json` directly if present, matching
  the BPE that `/generate` already uses. Lives in `repos/cogs` PR #17.

###### Added
- **ADR-095 §1: cog HTTP proxy with streaming.** `/api/v1/cogs/<id>/*`
  forwards to the cog's loopback bind port. Large request bodies (101 MB
  GGUF uploads) and SSE response streams flow through without buffering —
  agent's `cog_proxy::stream_request` pipes TCP-to-TCP in 64 KB chunks.
- **ADR-095 §3: per-cog HMAC bearer tokens.** Each cog gets a unique
  token at `/start`, derived via
  `HMAC-SHA256(per-boot-key, cog_id || sha256(bin) || sha256(cog.toml))`.
  Token is set as `COGNITUM_COG_TOKEN` env var on the cog process and
  injected into all proxied requests as `Authorization: Bearer <token>`.
  Per-boot rotation; per-binary-and-manifest binding; cross-cog isolation.
  Key lives at `/var/lib/cognitum/cog-token-key` (0400 root), per-cog
  copy at `/var/lib/cognitum/apps/<id>/.cog-token`. Survives restarts.
- **ADR-095 §4: GCS asset distribution.** `/api/v1/apps/install` reads
  `"assets":[…]` from the registry, evaluates each entry's
  `required_when` (`config.<key> == '<value>'` string-equality) against
  the install body's `config` object, downloads required assets via new
  `auto_update::http_get_to_file` (streams to disk in 8 KB chunks — no
  full-body Vec). SHA-256 verification per asset; mismatches delete the
  partial file and fail the install with a JSON body enumerating which
  asset failed.
- **ADR-095 §6: device-aware install-time fit check.** New `device.rs`
  module: `DeviceClass::{PiZero2W, V0Appliance, Other}` with per-class
  `max_asset_bytes()`. Install handler runs a pre-check before any
  download starts; refuses with HTTP 409 Conflict if a required asset
  exceeds the device's cap (Pi Zero 320 MB / v0-appliance 4 GB /
  Other 1 GB). Response carries structured fields: `asset_bytes`,
  `device_cap_bytes`, plus a hint pointing operators at smaller models
  or larger hardware.
- **SSE response streaming.** OpenAI-compat `/v1/chat/completions`,
  `/v1/completions`, and cognitum-native `/generate` honor `stream:true`.
  Cog emits SSE chunks via `axum::body::Body::from_stream` backed by a
  `tokio::sync::mpsc` channel; the agent's existing `stream_request`
  pipes them through to the paired client.

###### Fixed
- **Cog-proxy port-collision for legacy cogs (surfaced during canary regression).**
  `read_cog_bind_port` previously fell back to a hardcoded `DEFAULT_COG_PORT =
  8033` when the cog had no `cog.toml` declaring `[api].bind_port`. With
  ADR-095 cogs binding 8033 (cognitive-pipeline), `/api/v1/cogs/sleep-apnea/info`
  proxied to whoever held the port — returning cognitive-pipeline's response
  for sleep-apnea's id. Now returns `Option<u16>`; both proxy paths surface
  404 with a structured "this cog does not expose an HTTP API surface" body
  pointing the caller at `/api/v1/apps/<id>/*` for legacy cogs. Pre-existing
  bug (since v0.21.0 introduced the lifted proxy), only observable once a
  cog actually bound the default port.

- **Install handler writes synthetic `cog.toml` for API cogs (regression
  from the port-collision fix above, caught by canary regression).** After
  (A) removed `read_cog_bind_port`'s default fallback, fresh GCS installs
  came up running but unreachable through the proxy — `apps/install`
  wrote `manifest.json` but never wrote a `cog.toml`, so the proxy
  correctly saw "no `[api].bind_port` declared" and 404'd the live cog.
  Fix: install handler parses `manifest.api.bind_port` from the registry-
  derived JSON via the new `extract_api_bind_port` helper and synthesizes
  a minimal `<app_dir>/cog.toml`:
  ```toml
  # Auto-generated from app-registry.json at install time.
  # Edit the registry entry's `api` field to change.
  [api]
  bind_port = 8033
  bind_loopback_only = true
  ```
  Legacy cogs without `api` in their registry entry get no cog.toml —
  proxy correctly 404s per the (A) boundary. Registry shape extended
  with optional `"api": {"bind_port":N, "bind_loopback_only":bool}`
  per API cog; cognitive-pipeline updated in
  `gs://cognitum-apps/app-registry.json` v2.1.0+.

###### Added (cog lifecycle hardening — completes ADR-095 §1 v1 hardening track)
- **Install-time port-uniqueness check (B).** New `api::find_port_collision`
  walks `<apps_root>/*/cog.toml`, parses each `[api].bind_port`, and
  refuses with HTTP 409 Conflict if any other RUNNING cog declares the
  same port — before any `Command::spawn`. Catches the operator-error
  case of two `cog.toml` files declaring identical ports. Response
  body includes `conflicting_cog`, `conflicting_port`, and a hint
  pointing the operator at the offending cog. Wired into both
  `/apps/install` and `/apps/<id>/start` spawn paths.
- **Post-spawn `ss --listening` verification (C).** New `cog_listener.rs`
  module + `verify_cog_listener(pid, port, timeout)`. After spawning a
  cog that declares `[api].bind_port`, the agent polls
  `ss --listening --tcp --no-header --processes` (~100 ms cadence, 5000 ms
  timeout) and confirms the cog actually bound the right port, that the
  listener pid matches the spawned child's pid, and that the bind is
  `127.0.0.1` only (no `0.0.0.0`, no IPv6 wildcard).
  - On `NotBound` (cog crashed during startup) → 502, child killed.
  - On `WrongPid` (some other process holds the port) → 502, child killed.
  - On `NotLoopback` (cog bound `0.0.0.0` — ADR-095 §1 security violation)
    → 403, child killed.
  - On success → `/start` response now carries `"listener":"ok"`.
  - On `ss` spawn failure → inconclusive, log + carry on rather than
    kill a possibly-correct cog. Response carries `"listener":"inconclusive"`.

Together (A) + (B) + (C) close the ADR-095 §1 "Risks + mitigations" row
on loopback runtime enforcement: *"v1 = check via `ss --listening
--tcp --processes` after `/start` and `kill` if non-loopback."*
- **`mcp.rs` test build break (no functional impact).** `mcp.rs:2195`
  initialized `foundation_state: None` without a
  `#[cfg(feature = "foundation")]` guard, so default-features
  `cargo test -p cognitum-agent` failed with E0560. Also added the
  three other missing feature-gated fields (`sync_state`, `agents_state`,
  `llm_engine`) that would have hit the same error when their features
  were enabled.
- **`http.rs` body limit covers `/api/v1/cogs/*` paths.** The existing
  exceptions for `/firmware/` / `/upgrade/` / `/llm/sparse/model/` raise
  the cap to 320 MB; cog-proxy paths now qualify too, so a 100+ MB
  GGUF PUT through the proxy isn't truncated at 64 KB.
- **`apps/install` binary SHA extraction is field-name-addressed.**
  Was: `manifest.find("\"sha256\"")`, a substring search. With `assets[]`
  containing per-asset `"sha256"` fields and `serde_json` re-serializing
  alphabetically, the substring search picked an asset's sha as the
  expected binary sha. Now uses `serde_json::get("sha256")` to address
  the top-level field by name.
- **`apps/install` spawn provisions per-cog token.** The install path
  had its own `std::process::Command::spawn` that skipped
  `provision_token` + `COGNITUM_COG_TOKEN` env, so install-spawned
  cogs ran in standalone-dev mode while `/start`-spawned cogs were
  token-protected. Now the two spawn paths are consistent.

###### Changed
- **Agent OTA + install handler are now streaming end-to-end.** Both the
  proxy forward path (`cog_proxy::stream_request`) and the asset
  download path (`auto_update::http_get_to_file`) hold at most one
  ~64 KB or 8 KB chunk in memory respectively. Combined, the agent
  survives 100+ MB transfers on a 512 MB Pi Zero — previously OOM-killed
  during the asset download phase of a fresh `cognitive-pipeline`
  install.

###### Sibling release: `cognitum-one/cogs#17` cognitive-pipeline cog
- Lifts ~5,200 LOC of `sparse_*.rs` + `sparse_pipeline.rs` from
  `cognitum-one/seed#133` byte-identical (apart from the stripped
  `#![cfg(feature = "sparse-llm")]` inner attribute + an `http_compat`
  shim that re-exports the agent's `crate::http`/`crate::api` types).
- Adds streaming PUT for `/model/<id>/<file>` so users can upload custom
  GGUFs through `/api/v1/cogs/cognitive-pipeline/model/<id>/<file>`
  without the lifted Bytes-extractor OOM'ing on >50 MB bodies.
- Device-aware `MAX_MODEL_BYTES`: cog's `validate_model_size` now picks
  the right cap from `DeviceClass::max_model_bytes()` instead of the
  lifted profile's hardcoded 320 MB constant — restores the original
  intent (gate by what the device can run, not by the profile name).

###### Models published to `gs://cognitum-apps/`

| Asset | Size | SHA-256 |
|---|---|---|
| `cogs/arm/cog-cognitive-pipeline-arm` | 1.4 MB | `73ff02dd9860dd17d2bd776e7731dd7f8facba65cbdbb7612a2903f1bcec37c4` |
| `cogs/arm/models/smollm2-135m-q4_k_m.gguf` | 105 MB | `8030f04528538d47bda434f6f0bdf3952c40a58123e4d5e755332f23731a8684` |
| `cogs/arm/models/smollm2-135m-tokenizer.json` | 2.1 MB | `9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c` |
| `cogs/arm/models/qwen2.5-0.5b-q4_k_m.gguf` | 469 MB | `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db` |
| `cogs/arm/models/qwen2.5-0.5b-tokenizer.json` | 6.7 MB | `c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539` |

Registry: `gs://cognitum-apps/app-registry.json` v2.1.0 (updated 2026-05-11)
— `cognitive-pipeline` entry, 4 assets, `hardware_requirements:
["pi-zero-2w","v0-appliance"]`, `hardware_override_allowed:true`.
Pre-publish snapshot retained at
`gs://cognitum-apps/app-registry.pre-cognitive-pipeline-2026-05-11.json`
for rollback.

###### Known constraint (not a regression — pre-existing issue)
- `cognitum-one/seed#61` — long-running seeds accumulate unbounded RVF
  state in `/var/lib/cognitum/rvf-store/memopt.rvf`. Measured on the
  verification seed `1c2650b4` after ~6 days of uptime: 1,723,597
  witness chain entries, 209 MB on disk, 81 s agent cold-start. Not
  addressed in v0.22.1; tracked separately. Operators can reflash to
  reset; `POST /api/v1/store/compact` is the documented compactor but
  is broken per `cognitum-one/seed#123`.

###### Test surface
- Agent: **896 unit tests** (was 878 pre-0.22.0). New: 10 `cog_proxy`,
  13 `stream_body`, 9 `cog_tokens`, 15 `adr_095_asset_tests`, 3 `device`.
- Cog: **130 unit tests** (`cognitum-one/cogs#17`).

###### Verified on-hardware
- Seed `1c2650b4-b2c3-4c29-8406-7e1182294c46` (Pi Zero 2 W, paired):
  - `POST /apps/install {"id":"cognitive-pipeline","config":{"model_id":"smollm2-135m"}}`
    → 200 in 45 s, sha-perfect GCS download, cog spawned with token
  - `POST /apps/install {"id":"cognitive-pipeline","config":{"model_id":"qwen2.5-0.5b-q4"}}`
    → 409 in 0.35 s with structured error (Pi Zero cap 320 MB; qwen 469 MB)
  - Real SmolLM2 inference: all 30 layers active, `weight_mode:
    "gguf-tied[30L+norm]"`, ~0.11 tok/s.
  - SSE streaming via `stream:true` in `/v1/chat/completions` emits
    `chat.completion.chunk` events incrementally.
- Tokens: direct unauth → 401, wrong-token → 401, real-token → 200,
  proxied → 200 (agent injects the `.cog-token`).

###### Pull requests
- `cognitum-one/seed#136` — agent-side changes (cog proxy, install handler,
  per-cog tokens, device-aware fit check, ADR-094 revision + ADR-095).
- `cognitum-one/cogs#17` — cognitive-pipeline cog with lifted sparse-LLM
  modules, streaming PUT, device-aware model cap.

[0.22.1]: https://github.com/cognitum-one/seed/releases/tag/v0.22.1

<!-- end verbatim release body: seed-v0.22.1 -->

Source: cognitum-one/support release seed-v0.22.1

#### C.4.6 `seed-v0.22.2` — Cognitum Seed Agent v0.22.2

- **Published:** 2026-05-12T14:31:39Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.2-arm` — 6,950,208 bytes (6.95 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm`
  - `cognitum-agent-v0.22.2-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm.sha256`
  - `cognitum-agent-v0.22.2-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm.sig`

**Orientation.** MCP compatibility pack: per-client protocol negotiation (support #11), `truncate-confirm` EPERM fix (support #13), removal of the non-existent `@cognitum/cog-dev` npm instruction (support #12). Gives the manual `claude mcp add` recipe.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.2 -->

##### [0.22.2] — 2026-05-12

Onboarding bug-fix pack against @mondweep's report (cognitum-one/seed#137).
No new features; four shipping MCP clients that broke against v0.22.1 are
unblocked, the `/api/v1/store/truncate-confirm` EPERM is gone, and the
`@cognitum/cog-dev` npm references in the in-house pages are replaced
with the working manual recipe.

###### Fixed (support#11 — HIGH)
- **MCP `initialize` + `tools/list` now negotiate per-client.** Pre-2025-11-25
  clients (Claude Desktop, Claude Code 2.1.x, mcp-remote, anything on
  `@modelcontextprotocol/sdk` that hasn't shipped 2025-11-25 support)
  Zod-rejected the seed's response because the seed unconditionally
  emitted `capabilities.tasks` and per-tool `execution` plus non-standard
  annotation keys (`authClass`, `scope`, `group`, `relatedTools`). The
  agent now inspects `clientInfo.protocolVersion` from `initialize`:
  - Modern clients (>= 2025-11-25) see the full payload unchanged.
  - Legacy clients see `protocolVersion: 2024-11-05`, no
    `capabilities.tasks`, and a sanitized tool list — `execution` is
    dropped, the non-standard annotation keys move under
    `annotations.experimental`.
- Internal test helper `init_server()` mirrors a modern handshake so
  contract tests that bypass `handle_initialize` keep asserting the
  modern shape.

###### Fixed (support#13 — MEDIUM)
- `POST /api/v1/store/truncate-confirm` no longer returns EPERM. The
  underlying `set_len()` on a live fd was failing when an upstream
  `rvf-runtime::RvfStore` mmap on the same path held the inode. Switched
  to the atomic-replace pattern (write tmp + fsync + `rename(2)` +
  reopen). Strictly more robust — the new inode replaces the old one,
  the old inode is released when its last reference is dropped.

###### Fixed (support#12 — MEDIUM, doc)
- Removed `npx -y @cognitum/cog-dev mcp connect ...` references from
  `guide.html` and `framework.html` (the npm package does not exist —
  404 on `https://registry.npmjs.org/@cognitum/cog-dev`). Replaced with
  the manual `claude mcp add cognitum-seed --transport http --header
  "Authorization: Bearer <token>" http://169.254.42.1/mcp` recipe, which
  works for legacy clients once support#11 lands (this release).

###### Documented (cognitum-one/seed#128)
- ADR-047 §2.1 records the dual-emit/dual-accept `Mcp-Session-Id`
  contract introduced in v0.21.12. The `X-MCP-Session` legacy alias
  removal is tracked separately in seed#148.
- ADR-037 §1.1 codifies the RVF file-header witness anchor invariant:
  32 bytes at offset `0x10` are the chain's *starting* anchor (all
  zeros), not the current head. Concrete correctness target for #123.
- ADR-092 documents the canonical browser MCP handshake (capture
  `Mcp-Session-Id` from `initialize`, echo on every subsequent fetch).
- `docs/seed/release-process.md` (NEW) — dual-publish convention
  (Path A `gs://cognitum-apps/` + Path B `gs://cognitum-firmware/` +
  GitHub seed + GitHub support), end-to-end manual flow, asset naming,
  monitoring + rollback.

###### Verified on hardware
- cognitum-8b40 (Pi Zero 2 W, sideloaded v0.22.2-rc): all 4 MCP
  cases pass (legacy initialize / legacy tools/list / modern
  initialize / modern tools/list).
- Local: 995/995 tests pass.

###### Side action — v0.22.1 publish completed retroactively
Per the new release-process.md "all four targets" rule, v0.22.1 had
only shipped to Path A + GitHub tag (no assets). Backfilled Path B
(signed binary + `cognitum-agent.sig`), GitHub seed asset attachments,
and `cognitum-one/support seed-v0.22.1` before tagging this version.

[0.22.2]: https://github.com/cognitum-one/seed/releases/tag/v0.22.2

<!-- end verbatim release body: seed-v0.22.2 -->

Source: cognitum-one/support release seed-v0.22.2

#### C.4.7 `v0.22.3` — v0.22.3 — ⛔ WITHDRAWN (broken /etc/passwd — do not use)

- **Published:** 2026-05-13T14:23:15Z
- **Type:** Gold image; prerelease flag: true
- **Assets:** none (removed)

**Orientation.** **WITHDRAWN.** Marked prerelease on GitHub, all assets removed. Do not look for this image. The notes are kept because they explain the failure (corrupted `/etc/passwd`) and list what the onboarding stack was meant to contain; the same features shipped properly in v0.22.4.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: v0.22.3 -->

##### ⛔ v0.22.3 — DO NOT USE — Image Withdrawn

> **`/etc/passwd` in this gold image is corrupted (1409 bytes of `0xFF`).**
> Pis flashed from this image will fail to generate SSH host keys, sshd will refuse all connections, and the WiFi setup AP will not broadcast.
>
> **Assets have been removed from this release.** Use [v0.21.11](https://github.com/cognitum-one/support/releases/tag/v0.21.11) for now.
>
> A clean replacement is tracked in [cognitum-one/seed#149](https://github.com/cognitum-one/seed/issues/149) / PR [#150](https://github.com/cognitum-one/seed/pull/150).

###### What went wrong

The release-image builder (`scripts/cognitum/create-release-image.sh`) does a sanitize step on the live source Pi, then captures the running rootfs via `dd | gzip | ssh`. For this build:

- The dd capture happened while the source Pi's ext4 was in an inconsistent state (`e2fsck` on the captured image reports `Block bitmap differences: Group 17 block bitmap does not match checksum` and `Feature orphan_present is set`).
- The captured rootfs's `/etc/passwd` (and its `/etc/passwd-` backup) was overwritten with **1409 bytes of `0xFF`** — looks like an uninitialized/stale flash block captured in place of the live inode contents.
- Without `/etc/passwd`, `ssh-keygen -A` fails with "No user exists for uid 0", first-boot.sh aborts at step 8 (SSH host keys), and `regenerate_ssh_host_keys.service` also fails — so no host keys, no sshd, no setup AP (services that drop to a non-existent user can't start).
- The release also shipped without `.needs-first-boot` being honored (sentinel cleared on source Pi between sanitize and capture — also tracked).

Original release notes preserved below for reference.

---

###### (Original) Cognitum Seed v0.22.3 — Gold Image (cross-platform onboarding preview)

Gold image for the Cognitum Seed (Pi Zero 2 W). This release adds the **cross-platform onboarding stack** — a mobile-first WiFi setup wizard, captive portal, USB-gadget DHCP, OTA-signing fix, persistent journald — on top of v0.21.11's base. Tracking: [cognitum-one/seed#149](https://github.com/cognitum-one/seed/issues/149); PR [#150](https://github.com/cognitum-one/seed/pull/150) (ADR-098 + ADR-099).

**What was intended to ship**

**Onboarding (ADR-098 + ADR-099)**
- Mobile-first `/setup` wizard with scan list, password reveal, optional collapsible mesh section ("name" + "password").
- Captive portal: dnsmasq DNS-hijack + agent `302 → http://192.168.4.1/setup` (absolute) so any GET with a foreign `Host:` auto-opens the wizard.
- Self-disable + automatic re-arm via `wifi-connect.sh` AP-teardown on station connect; permanent operator opt-out: `touch /var/lib/cognitum/setup-wifi-disabled`.
- Default AP passphrase `cognitum` (matches the SSH login); per-device override via `/var/lib/cognitum/setup-wifi-password`.
- WiFi scan: live + pre-AP cache fallback at `/run/cognitum/wifi-scan-cache`.
- New `POST /api/v1/network/setup-wifi/credentials` — persists `setup-wifi-name` (AP SSID prefix) + `setup-wifi-password`.

**USB / Linux parity**
- USB-gadget DHCP — tiny `dnsmasq` bound to `usb0`, hands the host `169.254.42.2`/24 so Linux configures the gadget NIC zero-touch.
- `cmdline.txt` cleanup — dropped legacy `g_ether` from `modules-load=`.

**OTA**
- `ota-update.sh` signs the `seedDownloadFirmware` request (Ed25519 over `SHA256(method+path+body+timestamp)`) — fixes the `Download failed` regression after the 2026-05-06 cloud-side signing requirement.

**Logging**
- Persistent journald (`/var/log` off tmpfs; `Storage=persistent`, `SystemMaxUse=50M`).

**Docs**
- ADR-098 (cross-platform onboarding strategy)
- ADR-099 (WiFi setup-AP detailed design)
- ADR-090 (corrected the stale "seedDownloadFirmware accepts empty X-Signature" finding)
- `docs/seed/windows-usb-troubleshooting.md` (Win11 RNDIS Code-10 + Pi-Zero bus-power gotcha)

🤖 Generated with [claude-flow](https://github.com/ruvnet/claude-flow)

<!-- end verbatim release body: v0.22.3 -->

Source: cognitum-one/support release v0.22.3

#### C.4.8 `v0.22.4` — v0.22.4 — Cognitum Seed Gold Image

- **Published:** 2026-05-13T20:52:32Z
- **Type:** Gold image; prerelease flag: false
- **Assets:**
  - `cognitum-seed-v0.22.4.img.xz` — 2,018,284,200 bytes (2.02 GB) — `https://github.com/cognitum-one/support/releases/download/v0.22.4/cognitum-seed-v0.22.4.img.xz`
  - `cognitum-seed-v0.22.4.img.xz.sha256` — 95 bytes (95 B) — `https://github.com/cognitum-one/support/releases/download/v0.22.4/cognitum-seed-v0.22.4.img.xz.sha256`
  - `RELEASE.txt` — 1,410 bytes (1.4 kB) — `https://github.com/cognitum-one/support/releases/download/v0.22.4/RELEASE.txt`
  - `upgrade-seed.sh` — 13,471 bytes (13.5 kB) — `https://github.com/cognitum-one/support/releases/download/v0.22.4/upgrade-seed.sh`

**Orientation.** Gold image that introduced the current onboarding model: `Cognitum-Setup-XXXX` WiFi AP with captive portal at `http://192.168.4.1/setup`, USB-gadget DHCP (`169.254.42.2` for the host), signed OTA downloads, persistent journald, `cognitum-ssh-keygen.service`. Image is `.img.xz`; `upgrade-seed.sh` is attached for the last time. The v0.22.5 notes later list state accidentally bundled into this image (stale DHCP leases, mesh/OTA config), so prefer v0.22.5 for flashing.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: v0.22.4 -->

##### Cognitum Seed v0.22.4 — Gold Image (clean cross-platform onboarding)

The proper, fully-validated successor to the **withdrawn** [v0.22.3](https://github.com/cognitum-one/support/releases/tag/v0.22.3). All five build/runtime regressions that plagued v0.22.3 are fixed; image build is hardened so they can't recur silently.

Tracking: [cognitum-one/seed#149](https://github.com/cognitum-one/seed/issues/149); PR [#150](https://github.com/cognitum-one/seed/pull/150) (ADR-098 + ADR-099).

##### Downloads
- **`cognitum-seed-v0.22.4.img.xz`** — full SD card image
- **`cognitum-seed-v0.22.4.img.xz.sha256`** — SHA256 checksum
- **`upgrade-seed.sh`** — one-command in-place upgrade (works for any seed v0.8.1+)

##### Quick install

**Fresh SD card** (Linux / macOS):
```bash
xz -d -c cognitum-seed-v0.22.4.img.xz | sudo dd of=/dev/sdX bs=4M status=progress conv=fsync
sync
```
**Windows**: use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) → "Use custom" → select the `.img.xz`.

###### First boot — onboard from your phone

1. Power on the Pi (~30–45 s).
2. Join WiFi **`Cognitum-Setup-XXXX`** (XXXX = last 4 hex of device-id), password **`cognitum`**.
3. Captive portal auto-opens **`http://192.168.4.1/setup`** on your phone.
4. Scan → tap your home WiFi → password → "You're all set". The setup AP self-tears-down once the seed connects; reach the seed at **`https://cognitum.local:8443/`** afterwards.
5. Optional: expand the collapsible "Have more than one Seed?" section to set mesh credentials. Every Seed onboarded with the same values will eventually auto-mesh (recognizes both default `Cognitum-Setup-` prefix and your custom prefix — new in v0.22.4).

###### Or onboard over USB

Plug the Seed's inner micro-USB (labelled `USB`, not `PWR IN`) into a host, wait ~30 s, browse **`http://169.254.42.1/guide`**.
- **Linux**: NetworkManager DHCPs `169.254.42.2` from the Seed (zero-touch — ADR-098 gadget-DHCP).
- **Windows / macOS**: same as before (APIPA still works as a fallback).

###### Upgrade an existing seed (no reflash)
```bash
curl -sLO https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh
bash upgrade-seed.sh                  # USB at 169.254.42.1
bash upgrade-seed.sh 192.168.1.62     # or by WiFi IP
```

##### What's new since v0.21.11

###### Onboarding (ADR-098 + ADR-099)
- **Mobile-first `/setup` wizard** — scan list (signal bars, lock icon, "Other network…"), password reveal, optional collapsible mesh section.
- **Captive portal** — dnsmasq DNS-hijacks every hostname to `192.168.4.1`; agent answers `302 → http://192.168.4.1/setup` (absolute) for any GET with a foreign `Host:`. iOS/macOS pop the captive sheet near-instantly; Android/Windows surface a notification.
- **`Cognitum-Setup-<id>` AP** runs in **virtual mode** on `wlan0_ap` (BCM43436b0 brcmfmac supports AP+STA concurrently), default passphrase `cognitum`, per-device overrides via `/var/lib/cognitum/setup-wifi-password` and `setup-wifi-name`.
- **Self-disable + automatic re-arm** — `wifi-connect.sh` tears down the AP on station connect; next boot only re-arms if no station WiFi is configured.
- **WiFi scan: live + pre-AP cache fallback** at `/run/cognitum/wifi-scan-cache` (single-radio cards can't channel-hop while AP-ing).
- **`POST /api/v1/network/setup-wifi/credentials`** — persists AP SSID prefix + password and turns on auto-mesh.
- **Auto-mesh recognizes the configured prefix** — fleet onboarded with a custom mesh name (e.g. `Acme-Fleet`) actually auto-meshes; previously only the default `Cognitum-Setup-` prefix matched.

###### USB / Linux parity
- **USB-gadget DHCP** on `usb0` — Linux hosts configure the gadget NIC zero-touch (Windows/Mac unchanged, APIPA still works as fallback).
- **`cmdline.txt`** — dropped legacy `g_ether` from `modules-load=` (raced libcomposite).

###### OTA
- **`ota-update.sh` signs the `seedDownloadFirmware` request** (Ed25519 over `SHA256(method+path+body+timestamp)`) — fixes the `Download failed` regression after the 2026-05-06 cloud-side tightening.

###### Logging
- **Persistent journald** (`/var/log` off tmpfs, `Storage=persistent`, `SystemMaxUse=50M`) — `journalctl` survives reboots so the next field bug is debuggable.

###### SSH reliability (NEW in v0.22.4)
- **`cognitum-ssh-keygen.service`** — runs `ssh-keygen -A` at boot when any host key is missing. Replaces Debian's `regenerate_ssh_host_keys.service`, which has `ConditionFirstBoot=yes` and silently skips after the first boot (Cognitum's `auto-first-boot.sh` creates a fresh machine-id, defeating the condition). Without this fix, v0.22.3 shipped without host keys and sshd refused every connection.

###### Setup-AP false-positive fix (NEW in v0.22.4)
- **`cognitum-setup-wifi.sh`'s `station_wifi_configured()` ignores `seed-mesh.nmconnection`**. The agent's `auto_mesh_loop` auto-creates this NM profile on every boot for mesh discovery; v0.22.3 mistook it for a user station network and silently skipped setup-AP startup. Fix: explicit skip in the check.

###### Build hardening (gold-image script — invisible to end users, prevents v0.22.3-class bugs)
- **Pre-dd integrity check on source rootfs** — refuses to capture if `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/hostname`, `/etc/nsswitch.conf`, or `/etc/fstab` are non-ASCII; if `/etc/passwd` lacks `root:x:0:0:`; if any shadow user is missing from passwd; or if `getent passwd 0` returns nothing. Would have caught v0.22.3's `0xFF` passwd before publish.
- **`fstrim` replaces `dd if=/dev/zero of=/tmp/zero.fill`** — eliminates the 512 MB memory pressure that caused v0.22.3's ext4 inconsistency on Pi Zero 2 W (orphan_present + block bitmap checksum mismatch).
- **Pre-dd quiescence** — triple-sync + drop_caches before `dd` so the capture isn't racing pending writes.
- **Post-capture gzip integrity verify** (`gunzip -t`) — refuses to publish a corrupt image.
- **`run_remote` stdin-piped SSH** — workaround for OpenSSH 10.2 on Git Bash silently dropping large multi-line argv payloads.

##### Verified on hardware
`cognitum-fb4b` (Pi Zero 2 W, freshly first-booted from the prior v0.22.3 image with manually-restored `/etc/passwd` and PR #150 patches applied):
- Setup AP up (`Cognitum-Setup-AA84`, virtual mode on `wlan0_ap`, 0/1/2/N clients) ✓
- `/setup` wizard with live + cached scan ✓
- Captive portal redirect (absolute → `http://192.168.4.1/setup`) ✓
- gadget-DHCP serving on `usb0` (Windows host took `169.254.42.2/PrefixOrigin=Dhcp`) ✓
- `cognitum-ssh-keygen.service` regenerated all 3 host key types at first boot ✓
- Captured image passed `gunzip -t` and pre-dd integrity gate ✓
- `e2fsck -fn` on the captured rootfs: clean ✓ (versus v0.22.3 which had `orphan_present` + bitmap-checksum errors)

##### Remaining (carried forward)
- Land `cognitum-gadget-dhcp` unit / `gadget-dhcp-pre.sh` / `gadget-dnsmasq.conf` in the repo (currently only on test units); fold `usb0` UDP/67 + TCP/22 firewall allow into `setup-network.sh`.
- QUICK-START rewrite to lead with the AP path; rename `docs/seed/windows-usb-troubleshooting.md` → `docs/seed/connecting-to-the-seed.md`.
- Optional: stop shipping RNDIS / drop its MS-OS compatible-ID (Win11 Code-10 polish); BLE provisioning (future, ADR-099 §Alternatives).

🤖 Generated with [claude-flow](https://github.com/ruvnet/claude-flow)

<!-- end verbatim release body: v0.22.4 -->

Source: cognitum-one/support release v0.22.4

#### C.4.9 `seed-v0.22.5` — Cognitum Seed Agent v0.22.5

- **Published:** 2026-05-14T16:47:42Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.5-arm` — 7,015,752 bytes (7.02 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm`
  - `cognitum-agent-v0.22.5-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm.sha256`
  - `cognitum-agent-v0.22.5-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.5/cognitum-agent-v0.22.5-arm.sig`

**Orientation.** **The reader's firmware (agent binary).** Onboarding stabilisation: the `/setup` wizard now stops the Setup AP before joining the home network because the Pi Zero 2 W radio cannot hold AP and station on different channels; cog assets marked `executable: true` get `+x`; Tailscale cog; store filter pills from the live registry. Note the sentence "v0.22.4 was withdrawn" — the withdrawn image is v0.22.3 (section H). Known issues carried by 0.22.5: BCM43430/1 units fall back to exclusive AP mode, and the `/framework` Identity card returns 403 from the AP side.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.5 -->

##### Cognitum Seed v0.22.5

Cross-platform onboarding stabilization release. v0.22.4 was withdrawn (broken `/etc/passwd` from the source-image capture) and v0.22.5 ships a clean, fully-sanitized image build plus 4 substantive code fixes uncovered during QE.

###### Highlights

- **ADR-098 / ADR-099 onboarding shipped to fleet** (`#150`). USB-gadget DHCP for Linux zero-touch parity. First-run setup-AP + `/setup` wizard with captive portal. OTA-signing fix (Ed25519 over SHA256(method+path+body+timestamp)).
- **Tailscale Mesh-VPN cog** (`#154` + `cognitum-one/cogs#19`). ADR-100. Userspace-mode `tailscaled` runs as `genesis`, exposes the agent dashboard via `tailscale serve`. Installable on demand from the cog store under the new **Network** filter category.
- **/setup wizard now stops the setup-AP before station-connect** (`#162`, closes `#161`). The Pi Zero 2 W brcmfmac chip cannot reliably keep an AP up on one channel while a STA associates on another — pre-fix, the WPA 4-way-handshake silently failed with the misleading "no secrets" error even though the saved PSK was byte-correct. Now the wizard stops the AP, waits for the station to connect, restarts the AP on any failure path.
- **Agent honors `executable: true` for cog assets** (`#158`, closes `#157`). Cogs shipping pre-fetched native binaries per ADR-095 §4 (tailscaled, future privileged-mode mesh cogs) get +x at install time. Previously assets landed mode 0644 → cog crashed on first exec.
- **Cog-store filter pills derive from the live registry** (`#156`). v0.22.4 shipped with hardcoded "All 66" pill, no `Network` category, mutually-inconsistent counts. Now the page reads `/api/v1/apps/available` and rebuilds the cat-tabs on load — self-healing as the registry grows.
- **Gold-image sanitize step rewrite** (`#156`). The v0.22.4 image shipped with bundled state from the source Pi: `gadget-dhcp.leases` (broke Mac DHCP for the first hour on every fresh flash), `mesh-config.json`, `measurements.json`, `update-log.json`, `ota-config.json`. All wiped now. Post-sanitize assertion gate refuses to capture if `.needs-first-boot` sentinel is missing or `device-id` is anything other than `UNCONFIGURED`.
- **`create-release-image.sh` build-script fixes** — case-pattern bug inside `$(run_remote …)` (`#159`), dd capture trimmed to end of last partition instead of full block device (`#160`), and a new `--sanitize-only` flag for workstation-side image capture (`#163`).

###### Hardware regression tests run

- cognitum-3ffe (Pi Zero 2 W, 29 GB SD): full v0.22.5 flash + boot + setup-AP + phone-wizard + station connect + persistence over reboot. PASS.
- cognitum-8b40 (canary): sideloaded the same v0.22.5 binary, mesh + witness + MCP surface all healthy.

###### Known issues

- Pi Zero 2 W brcmfmac chip variant BCM43430/1 still falls back to exclusive AP mode (kicks the station off) per `#152`. BCM43436b0 fleet supports virtual `wlan0_ap` AP+STA but channel-locked. The wizard fix (`#162`) works around the channel issue cleanly for both chip variants by stopping the AP before connect.
- v0.22.4 `framework.html` Identity card 403 on AP-side paired phone (`#151`) is unchanged in v0.22.5 — separate MCP auth issue, fix pending.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

<!-- end verbatim release body: seed-v0.22.5 -->

Source: cognitum-one/support release seed-v0.22.5

#### C.4.10 `v0.22.5` — v0.22.5 — Cognitum Seed Gold Image

- **Published:** 2026-05-14T17:11:40Z
- **Type:** Gold image; prerelease flag: false
- **Assets:**
  - `cognitum-seed-v0.22.5.img.xz` — 1,192,024,672 bytes (1.19 GB) — `https://github.com/cognitum-one/support/releases/download/v0.22.5/cognitum-seed-v0.22.5.img.xz`
  - `cognitum-seed-v0.22.5.img.xz.sha256` — 95 bytes (95 B) — `https://github.com/cognitum-one/support/releases/download/v0.22.5/cognitum-seed-v0.22.5.img.xz.sha256`
  - `RELEASE.txt` — 2,087 bytes (2.1 kB) — `https://github.com/cognitum-one/support/releases/download/v0.22.5/RELEASE.txt`

**Orientation.** **The reader's firmware (gold image) and the newest SD image published.** Bundles agent 0.22.5 (sha `61b504cd…`). Prints the image SHA-256, the `xz | dd` command and both onboarding paths. There is no `upgrade-seed.sh` asset on this release.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: v0.22.5 -->

##### Cognitum Seed v0.22.5 — Gold Image

Cross-platform onboarding stabilization release. Successor to the [v0.22.4 gold image](https://github.com/cognitum-one/support/releases/tag/v0.22.4) plus 4 code fixes uncovered during QE.

###### Downloads

| File | Size | SHA-256 |
|---|---|---|
| `cognitum-seed-v0.22.5.img.xz` | 1136.8 MB | `2e74f5b041b7924842753194863d52b49a2b38a039a2387eeb4d3ff1c3f501f7` |
| `cognitum-seed-v0.22.5.img.xz.sha256` | 95 B | — |
| `RELEASE.txt` | manifest | — |

###### What's new vs v0.22.4

- **PR #150** — ADR-098/099 cross-platform onboarding (USB gadget DHCP for Linux zero-touch; first-run setup-AP + `/setup` wizard with captive portal; OTA-signing fix).
- **PR #154 + cogs#19** — Tailscale Mesh VPN cog (ADR-100). Userspace-mode `tailscaled` runs as `genesis`, installable on demand from the cog store's new **Network** category.
- **PR #162** (closes #161) — `/setup` wizard now stops the setup-AP before station-connect. Pi Zero 2 W brcmfmac chip can't reliably keep AP+STA on different channels — pre-fix the WPA 4-way-handshake silently failed with a misleading "no secrets" error. Wizard now stops AP, waits for connect, restarts AP on failure.
- **PR #158** (closes #157) — Agent honors manifest `executable: true` for cog assets. Cogs shipping pre-fetched native binaries per ADR-095 §4 get +x at install time.
- **PR #156** — Cog-store filter pills derive from live registry (v0.22.4 shipped with hardcoded "All 66", no Network category, mutually-inconsistent counts). Now self-healing as the registry grows.
- **PR #156** — Gold-image sanitize step rewrite. v0.22.4 image shipped with bundled state from the source Pi: `gadget-dhcp.leases` (broke Mac DHCP for ~1h after every flash), `mesh-config.json`, `measurements.json`, `update-log.json`, `ota-config.json`. All wiped now. Post-sanitize assertion gate refuses to capture if state drifts.
- **PR #159 / #160 / #163** — `create-release-image.sh` build-script fixes (case-pattern parse bug, dd-truncate to last-partition end, `--sanitize-only` flag for workstation-side capture).

###### Bundled cognitum-agent: v0.22.5

Binary sha `61b504cd1b3c22cca85d9d510a0f3517d6704ba9e70c29f9f5f59b5b77c15b1b` (also published as the agent release at [seed-v0.22.5](https://github.com/cognitum-one/support/releases/tag/seed-v0.22.5) and live on fleet auto-update via `gs://cognitum-apps/firmware/latest.json`).

###### Image provenance

Image is **xz-compressed, zerofree'd, partition-truncated** — captured via the manual workstation-side flow (per PR #163's `--sanitize-only`) which produces ~50% smaller output than the in-script dd+gzip path. Raw .img would be 14.56 GB (just the partitioned region of a 29 GB SD card); xz output is 1.14 GB.

###### Quick install

**Fresh SD card (Linux / macOS):**
```bash
xz -d -c cognitum-seed-v0.22.5.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

**Windows:** Raspberry Pi Imager → "Use custom" → select the `.img.xz` directly.

**First boot**

1. Power on the Pi Zero 2 W (~30-45 s).
2. Join WiFi **`Cognitum-Setup-XXXX`** (XXXX = last 4 of fresh device-id), password **`cognitum`**.
3. Captive portal auto-opens **`http://192.168.4.1/setup`**.
4. Scan → pick your home WiFi → password → "You're all set". The AP self-tears-down (PR #162 fix) and the seed joins your network.
5. Reach the seed at `https://cognitum.local:8443/` afterwards.

**Or onboard over USB**

Plug the seed's inner micro-USB into a host, wait ~30 s, browse **`http://169.254.42.1/guide`**.
- **Linux** gets DHCP automatically (ADR-098).
- **macOS / Windows** APIPA still works as before.

###### Verified

- ✅ cognitum-3ffe (Pi Zero 2 W, 29 GB SD): full v0.22.5 flash + boot + setup-AP + phone-wizard + station-connect + persistence over reboot.
- ✅ cognitum-8b40 (canary): sideload agent + mesh/witness/MCP regression sweep — all green.
- ✅ Fresh-flash on a different SD card: new device-id `4f6b5b0d-…-c9f1`, gadget-DHCP from boot, setup-AP broadcasting, all 7 critical endpoints 200.

###### Known issues

- BCM43430/1 brcmfmac chip variant still falls back to exclusive AP mode (kicks station off) per [#152](https://github.com/cognitum-one/seed/issues/152). BCM43436b0 fleet works correctly with #162.
- `framework.html` Identity card 403 on AP-side paired phone ([#151](https://github.com/cognitum-one/seed/issues/151)) — separate MCP auth issue, fix pending.

🤖 QE pairing session

<!-- end verbatim release body: v0.22.5 -->

Source: cognitum-one/support release v0.22.5

#### C.4.11 `seed-v0.22.6` — Cognitum Seed Agent v0.22.6

- **Published:** 2026-05-16T09:15:32Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.6-arm` — 7,015,744 bytes (7.02 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm`
  - `cognitum-agent-v0.22.6-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm.sha256`
  - `cognitum-agent-v0.22.6-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.6/cognitum-agent-v0.22.6-arm.sig`

**Orientation.** First release after 0.22.5. Two fixes: `/framework` Identity card on WiFi origins, and a guard against idle connections exhausting the 8-slot HTTP semaphore (the cause of `{"error":"busy"}` lock-outs). States that `/api/v1/identity` and `/api/v1/pair/status` are unauthenticated GETs and that `/mcp` without a bearer returns 401.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.6 -->

##### Cognitum Seed v0.22.6

User-facing quality release: two bug-major fixes uncovered through customer reports and re-verified end-to-end across the full local fleet (`cognitum-c8ab`, `cognitum-3ffe`, `cognitum-8b40`).

###### Highlights

- **`/framework` Identity card now populates on WiFi origins** (`#167`, closes `#151`). The page's `_mcpHeaders()` now attaches `Authorization: Bearer <cognitum_token>` from `localStorage`; `loadIdentity()` falls back to the unauthenticated REST endpoints (`/api/v1/identity` + `/api/v1/pair/status`, both in the public-GET allowlist at `api.rs:1108`) in parallel via `Promise.all` when the MCP call fails — so a WiFi-origin browser with no token in this origin's `localStorage` still sees a populated card instead of the empty `(error: HTTP 403)` half-state. Catch block updates all four fields uniformly to `—` and surfaces the diagnostic in `footerVer` + `console.error`. Reported by @mondweep at v0.22.2 (Setup-WiFi AP) and Ian McGraw at v0.22.5 (standalone WiFi after USB pair).

- **HTTP listener Slowloris guard** (`#168`, closes `#127`). Idle keep-alive HTTP connections used to hold the connection-handler permit indefinitely — with the HTTP semaphore at 8, eight stale sockets locked the seed out (every endpoint returned `{"error":"busy"}`). Worst case: a client dripping one byte every <socket-read-timeout> seconds defeated the per-syscall `read_timeout` (reset by every byte) and pinned the permit forever. Fix combines a user-space deadline scoped to header arrival (`REQUEST_READ_DEADLINE_SECS = 30s`) with kernel-level dead-peer detection (`SO_KEEPALIVE` + `TCP_KEEPIDLE=30s` + `TCP_KEEPINTVL=5s` + `TCP_KEEPCNT=3` → kernel reaps in ~45s instead of 7200s default). The deadline is gated on `!headers_complete` so legitimate slow body uploads (e.g. a 50 KB POST over a marginal link) are not killed.

###### Hardware regression tests run

All three locally-attached seeds upgraded from v0.22.5 → v0.22.6 and re-verified against a 10-test matrix:

| Seed | device_id | Result |
|------|-----------|--------|
| `cognitum-c8ab` | `4f6b5b0d-…` | 10/10 ✓ |
| `cognitum-3ffe` | `1ee97068-…` | 10/10 ✓ |
| `cognitum-8b40` (canary) | `52442d13-…` | 10/10 ✓ — 5 paired clients persisted across restart |

Matrix: sha-match, API version on USB + WiFi, `/framework` serves on both origins, 8 fix-marker strings present in served HTML, REST fallback endpoints return 200 unauth on WiFi, `/mcp` no-bearer returns 401 (gate intact), Slowloris (10×1B/10s) reaped at t+28-32s, legit slow upload (50 KB / 45s) survives → HTTP 400.

###### Known issues

- Pi Zero 2 W brcmfmac chip variant BCM43430/1 still falls back to exclusive AP mode (kicks the station off) per `#152`. Unchanged from v0.22.5.
- **Body-stage Slowloris not addressed in this release** — `#127` patched the header-arrival case (the bug @mondweep + Ian both hit). A separate body-stage variant exists where a client sends complete headers with `Content-Length: 1000000` then drips body bytes; bounded on the TLS path by the 64 KB `buf.len()` cap (~7.5 min max at 1B/10s) but pre-existing for plain HTTP. Worth a follow-up issue if we want to harden further.

###### What's not in this release

- `#148` removal of the deprecated `X-MCP-Session` header alias (server-side emission + accept, plus `framework.html:259` and `guide.html:1881` consumer references) — parked for the next release; pre-flight check confirmed no consumers exist outside `cognitum-one/seed`.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

<!-- end verbatim release body: seed-v0.22.6 -->

Source: cognitum-one/support release seed-v0.22.6

#### C.4.12 `seed-v0.22.7` — Cognitum Seed Agent v0.22.7

- **Published:** 2026-05-18T10:13:18Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.7-arm` — 7,015,752 bytes (7.02 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm`
  - `cognitum-agent-v0.22.7-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm.sha256`
  - `cognitum-agent-v0.22.7-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.7/cognitum-agent-v0.22.7-arm.sig`

**Orientation.** Makes the rest of `/framework` (including the **ESP32** card) work from a normal LAN address by accepting same-origin requests on `/mcp`; adds `/api/v1/firmware/esp32`; fixes guide commands to use the real host name instead of `cognitum.local`; adds `Cache-Control: no-cache`; stops `/api/v1/apps` hiding cogs with an empty manifest (found on a `health-monitor` install). This is the version most 0.22.x issue reports were filed against. Next published notes are for 0.22.17, five weeks later.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.7 -->

##### Cognitum Seed v0.22.7

User-facing quality release: the v0.22.6 framework WiFi-origin fix narrowed to the Identity card only; this release unblocks the rest of `/framework` on every non-USB origin and ships three smaller robustness fixes uncovered during the same testing session on `cognitum-8b40` and `cognitum-3ffe`.

###### Highlights

- **`/framework` Test Connection + ESP32 + Mesh + Firmware OTA cards now work on WiFi origins** (`#171`, closes `#170`). PR #167's bearer-attach + REST-fallback work fixed Identity; the other four sections still 403'd because `mcp_transport.rs:is_allowed_origin` hardcoded its DNS-rebinding allowlist to `localhost / 127.0.0.1 / [::1] / 169.254.42.1 / cognitum.local / null / file://`. Any browser on a regular LAN IP (e.g. `http://192.168.1.117/framework`) was rejected *before* bearer validation ran, regardless of pair status. Fix: accept same-origin requests — if `Origin`'s host matches the `Host` header, it's not a DNS rebinding attack by definition. Six tests in `mcp_transport::tests` lock the new rule (`test_origin_same_origin_allowed`, `test_origin_mismatch_with_host_rejected`, plus 4 updated existing tests). The remaining `framework.html` work — REST fallbacks for `loadEsp32` / `loadMesh` / `loadFirmware` / `testMcp`, dynamic plugin install URL, new `/api/v1/firmware/esp32` REST mirror of the static MCP payload — completes the user-facing recovery. Reported by Ian McGraw on v0.22.6.

- **`guide.html` SSH-and-curl-localhost re-pair workaround now actually resolves** (`#171`). Every seed advertises mDNS as `cognitum-XXXX.local` (e.g. `cognitum-8b40.local`), not the bare `cognitum.local` the guide page hardcoded in ~22 example commands. On networks without mDNS support — or where the bare alias never gets responded to — the canonical workaround `ssh genesis@cognitum.local "curl -s -X POST http://localhost/api/v1/pair/window"` failed at the very first `ssh` step. Fix: a page-load TreeWalker rewrites text-node `cognitum.local` to `location.host`, so every example command targets the same host the user already reached the page on (USB / WiFi LAN IP / Setup-WiFi AP / mDNS-suffixed name — whichever they're on). mDNS-troubleshooting paragraphs opt out via `data-keep-host` to preserve their context. The in-script string for the SSH workaround (shown when the pair window is closed) is also fixed inline.

- **`Cache-Control: no-cache` on HTML responses** (`#171`). `/guide`, `/framework`, `/store`, `/` were served with zero cache directives, so a browser that visited yesterday on v0.22.6 could serve itself stale JS for hours after OTA — seeing the new server behavior but running the old client code. `no-cache` lets browsers keep their copy but forces revalidation each load (304 stays cheap on the ~30 KB pages). The setup wizard was already `no-store` (api.rs:1370); the rest of the HTML surface now aligns.

- **`/api/v1/apps` no longer silently drops cogs with 0-byte or truncated `manifest.json`** (`#171`). The list handler at `api.rs:1490` read empty files as `Ok("")`, pushed the empty string into `installed[]`, and `installed.join(",")` then dropped it — while `installed.len()` kept counting. Result: a `{"installed":[…N-1 items],"count":N}` mismatch hid the broken cog from the UI, and after a Store install the user saw "Install OK" → next `/apps` came back missing the new cog. Found on `cognitum-3ffe` (the `health-monitor` cog dir from 2026-05-16 had a 0-byte manifest from an interrupted registry fetch). Fix: new `read_cog_manifest_for_listing()` helper returns `None` for missing / empty / no-closing-brace manifests, so the existing synthesized-stub branch fires and the cog surfaces with a new `manifest:"missing_or_empty"` flag. Five unit tests in `cog_manifest_reader_tests`.

###### Hardware regression tests run

Both locally-attached seeds upgraded v0.22.6 → v0.22.7 and re-verified against the same 10-test matrix:

| Seed | device_id | Result | Binary sha |
|------|-----------|--------|------------|
| `cognitum-8b40` (canary) | `52442d13-…` | 10/10 ✓ | `a2a2ea01…` (commit `5ff0750`) |
| `cognitum-3ffe` | `1ee97068-…` | 10/10 ✓ + manifest 6/6 ✓ | `23926754…` (commit `dc35eb3`) |

The 10-test matrix: agent up + v0.22.7 / WiFi `/mcp` + matching Origin + bearer → 200 / WiFi `/mcp` + foreign Origin → 403 (rebinding gate intact) / WiFi `/mcp` + no bearer → 401 (auth gate intact) / USB `/mcp` → 200 (legacy allowlist regression check) / `Cache-Control: no-cache` on the three HTML pages / guide.html rewriter shipped + SSH-curl JS templated / all commit-1 framework markers present / `GET /framework` 200 / end-to-end MCP `initialize` → `notifications/initialized` → `tools/list` returns **40 tools** on the WiFi origin.

The manifest 6-test matrix on `cognitum-3ffe`: baseline → synthesize 0-byte manifest → list surfaces it with `manifest:"missing_or_empty"` (count==installed_len ✓) → synthesize truncated manifest → also surfaces ✓ → cleanup → back to baseline.

Unit-test count: 997 + 8 + 12 + 4 + 2 + 9 + 5 (new manifest reader) + 6 (4 updated + 2 new same-origin) = **1034 passing**, 3 ignored, 0 failed.

The user also manually verified the UI works end-to-end on `https://192.168.1.105:8443/framework` (TLS path, port 8443) — fix is HTTP + HTTPS, port-independent.

###### Known issues / deferred to follow-ups

- **`HEAD` on public-GET paths still returns 401 on WiFi.** Initial widening of the gate from `req.method == "GET"` to `(GET|HEAD)` surfaced a second issue — the route table only matches `("GET", …)`, so a widened `HEAD` got past the auth gate then fell through to the 404 catch-all. Reverted in this release; HEAD needs a small ADR for proper translate-to-GET-and-strip-body support.
- **HTTP-permit count of 8 (`main.rs:1345`) saturates during interactive testing.** A browser tab on `/framework` plus a curl probe plus an SSH-curl can put 8+ keep-alive sockets on the listener. Recovers via the v0.22.6 keepalive reaper in ~45s but worth bumping for normal interactive use.
- **Install handler manifest write is not atomic.** This release defends against the *symptom* (list handler treats 0-byte file as missing); the underlying *cause* — install writes `manifest.json` before its content is fully fetched — would benefit from a `.tmp` + rename pattern so the file never exists in a partial state on disk. Reactive ↔ preventive split tracked as a follow-up.
- **MCP framework-tier tools that return public-only data are still bearer-gated.** ADR-086 question on whether `seed.framework.identity` / `firmware_status` / `mesh_status` / `esp32_flash_url` should be public-auth-class given their REST mirrors all are. Not blocking now that the REST fallbacks + Origin fix work.

###### What's not in this release

- `#148` removal of the deprecated `X-MCP-Session` header alias — still parked from v0.22.6.

🤖 QE pairing session — Dragan Spiridonov + Agentic Quality Engineer (Ruflo & AQE)

<!-- end verbatim release body: seed-v0.22.7 -->

Source: cognitum-one/support release seed-v0.22.7

#### C.4.13 `seed-v0.22.17` — Cognitum Seed Agent v0.22.17

- **Published:** 2026-06-26T13:40:49Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.17-arm` — 7,212,368 bytes (7.21 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm`
  - `cognitum-agent-v0.22.17-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm.sha256`
  - `cognitum-agent-v0.22.17-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.17/cognitum-agent-v0.22.17-arm.sig`

**Orientation.** Adds `GET /api/v1/rvf/export` for the V0 aggregator (only relevant with a V0 hub). The "golden image now functional" part concerns a CI-built image that is not published in this repo; it documents that the agent needs a Debian Trixie (glibc 2.39) userland and lists what the image needs for the USB gadget and Setup AP to work.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.17 -->

##### Cognitum Seed v0.22.17

Seed-side half of **cognitum-one/v0-appliance#238**: the proper RVF export contract endpoint so seed vectors reach the V0 aggregator store. Binary-compatible with paired clients and existing cog manifests.

###### Added — `GET /api/v1/rvf/export` (seed#241)

The V0 `cognitum-rvf-aggregator` pulls seed vectors via `GET /api/v1/rvf/export?since=&limit=`, expecting:

```
RvfExportPage { vectors: [{ id, embedding, meta }], next_epoch, total_remaining }
```

The seed never served that path → **404 every sync pass → seed vectors never reached the V0 store** (confirmed live on a released-firmware seed over USB). The only existing surface, `/api/v1/store/sync`, was lossy — `[u64,[f32]]` tuples with no metadata.

This adds the contract endpoint with **metadata + correct cursor paging**:
- `rvf_bridge.rs` — `RvfExportRecord { id, embedding, metadata }` + `records_since_epoch(since, limit)` filtering write-epoch > `since`, sorted by `(epoch, id)`, returning `(page, total_matching, next_epoch)`.
- `api.rs` — `GET /api/v1/rvf/export` wired to the bridge, with `since`/`limit` query params.

###### Infrastructure — golden image now functional (seed#232)

Independent of the agent binary, the pi-gen CI golden-image build was repaired to match the live OTA fleet. Affects **freshly-flashed images only**; OTA-updated seeds are unchanged. Fixes:

- **Trixie base** — the agent is cross-compiled against glibc 2.39 (Debian Trixie); the image was being built on Bookworm (glibc 2.36), so the agent crash-looped with `GLIBC_2.39 not found`. Now `RELEASE=trixie`.
- **Real agent binary** — a `cp -r` was clobbering the cross-compiled agent with a Python reference stub.
- **USB composite gadget** — `dwc2` + `libcomposite` modules, first-boot `gadget.img` build, and a first-boot reboot so the agent starts cleanly.
- **Setup AP** — bundle `hostapd` + `dnsmasq` (+ mask the stock services) so the `Cognitum-Setup-XXXX` AP broadcasts.
- **SSH** — `genesis` user is now `/bin/bash` + working password (was locked + `nologin`).
- **Self-bootstrap** — the `cognitum-agent --bootstrap-helpers` drop-in so the agent deploys its embedded helper units (gadget/usb-keepalive/usb-watchdog/auto-cert).

###### Validation

- **Host:** `cargo test` + armhf `cargo check`.
- **On-hardware:** golden image flashed to a Pi Zero 2 W — agent runs (Trixie), USB gadget enumerates (COGNITUM drive + `169.254.42.1` API), SSH works; `GET /api/v1/rvf/export` returns the paged contract.

<!-- end verbatim release body: seed-v0.22.17 -->

Source: cognitum-one/support release seed-v0.22.17

#### C.4.14 `seed-v0.22.18` — Cognitum Seed Agent v0.22.18

- **Published:** 2026-06-29T12:43:33Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.18-arm` — 7,277,912 bytes (7.28 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm`
  - `cognitum-agent-v0.22.18-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm.sha256`
  - `cognitum-agent-v0.22.18-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.18/cognitum-agent-v0.22.18-arm.sig`

**Orientation.** Discovery and pairing: bakes a `_cognitum._tcp` avahi service into the image, and stops the setup wizard creating a throwaway `setup-wizard` pairing that blocked later adoption with a 403. Compare issue #23, where a maintainer had earlier said seeds already advertised this service (section H).

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.18 -->

##### Cognitum Seed v0.22.18

V0 ↔ seed discovery + pairing fixes, found while testing seed adoption from V0 appliances on `dev3` (2026-06-29). Binary-compatible with paired clients and existing cog manifests.

###### Fixed

**mDNS discovery (seed#247, pairs with v0-appliance#250)**
A live, reachable Wi-Fi seed (`cognitum-c8ab` @ `192.168.1.96`) returned `scanned:0` from a V0's "Discover seeds". Root cause: the seed advertised **no** mDNS service — `/etc/avahi/services/` was empty. v0.22.18 bakes a `_cognitum._tcp` avahi service file into the image, so every seed is discoverable on the LAN (wlan0 + usb0) from first boot.

**Adoptable after AP setup (seed#248)**
A seed set up over its own Setup AP was discovered + reachable from a V0 but **un-pairable** — Pair returned `403 "pairing window can only be opened from localhost, USB, Setup WiFi AP, or with a valid Bearer token"`. Root cause: the setup wizard claimed the device with a throwaway `setup-wizard` pairing it never needed and never cleaned up, leaving an orphaned client that blocks V0 adoption. The wizard no longer creates that pairing, so the seed finishes setup **unpaired and adoptable**. (`setup.html` is bundled into the agent binary, so this ships in the v0.22.18 agent.)

###### Validation

- **Host:** `cargo test` + armhf `cargo check` (both PRs CI-green pre-merge).
- **On-hardware:** golden image flashed — seed advertises `_cognitum._tcp` and is adoptable by a V0 over WiFi without a manual unpair.

<!-- end verbatim release body: seed-v0.22.18 -->

Source: cognitum-one/support release seed-v0.22.18

#### C.4.15 `seed-v0.22.19` — Cognitum Seed Agent v0.22.19

- **Published:** 2026-06-29T14:16:10Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.19-arm` — 7,212,376 bytes (7.21 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm`
  - `cognitum-agent-v0.22.19-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm.sha256`
  - `cognitum-agent-v0.22.19-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.19/cognitum-agent-v0.22.19-arm.sig`

**Orientation.** Setup-AP stability on Pi Zero 2 W boards with the BCM43430/1 WiFi chip (AP and station must share one channel). Also stops the auto-mesh loop tearing down the Setup AP on a lone seed. Relevant if onboarding over WiFi, or if anything depends on the Seed's own AP staying up.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.19 -->

##### Cognitum Seed v0.22.19

Setup-AP stability fix for BCM43430/1 seeds, found while onboarding `cognitum-3ffe` over WiFi (2026-06-29). Binary-compatible with paired clients and existing cog manifests.

###### Fixed — Setup AP flapping on BCM43430/1 (seed#250)

On Pi Zero 2 W units with the **BCM43430/1** WiFi chip, the first-run `Cognitum-Setup-XXXX` AP flapped — present in the WiFi list one moment, gone the next, and "not started" in the UI when caught mid-cycle. The API was honest (`setup_wifi.active` toggled per cycle); the AP genuinely cycled. Stable on `BCM43436b0` seeds. Two compounding causes, fixed together:

**1. Chip-aware AP mode (`cognitum-setup-wifi.sh`)**
BCM43430/1's only AP-capable interface combination is `#{ managed } <= 1, #{ AP } <= 1, … #channels <= 1` — AP and station must share **one** channel. While `wlan0` scans/channel-hops, the driver tears the virtual `wlan0_ap` down (`unmanaged-link-not-init`). The old logic chose VIRTUAL mode because `iw dev wlan0 interface add wlan0_ap type __ap` *succeeds* (but the interface isn't sustainable).

Now `setup-wifi.sh` inspects `iw phy` interface combinations: if AP is only offered at `#channels <= 1`, it uses the **exclusive** AP path (hostapd directly on `wlan0`). BCM43436b0 (AP combo with `#channels >= 2`) keeps the concurrent virtual AP.

**2. auto-mesh no longer flaps the Setup AP (`auto_mesh_loop`)**
The mesh auto-formation loop stopped `cognitum-setup-wifi.service` after 3 client-less minutes to rescan for peer seed APs — tearing down the human-onboarding AP even on a lone seed with no peer to join. It now only abandons the AP to join if a peer seed AP (`Cognitum-Setup-*` or the configured custom prefix) is actually present in the pre-AP scan cache; otherwise it keeps the Setup AP up.

###### Validation

- **Host:** `cargo check` clean.
- **On-hardware (`cognitum-3ffe` / BCM43430/1):** AP comes up in EXCLUSIVE mode; auto-mesh logs `no peer seed AP in scan cache — keeping setup AP up for onboarding`; hostapd stays up (uptime 294s, no teardown); `GET /api/v1/network/status` → `setup_wifi.active: true`.

<!-- end verbatim release body: seed-v0.22.19 -->

Source: cognitum-one/support release seed-v0.22.19

#### C.4.16 `seed-v0.22.20` — Cognitum Seed Agent v0.22.20

- **Published:** 2026-07-06T09:17:09Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.20-arm` — 7,277,912 bytes (7.28 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm`
  - `cognitum-agent-v0.22.20-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm.sha256`
  - `cognitum-agent-v0.22.20-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm.sig`

**Orientation.** HTTPS trust: restores the USB-drive trust installer (`trust/install-trust.*`) and shortens device leaf certificates from 1825 to 825 days so Safari accepts them. Delivered by OTA through a new `update-gadget-docs.sh`.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.20 -->

##### Cognitum Seed v0.22.20

TLS trust-install onboarding fix + device leaf certificate validity reduction. Binary-compatible with paired clients and existing cog manifests.

###### Fixed — browser "Not Secure" warning surfaced by an external contributor

An external contributor reported their Seed's `https://` link shows as "Not Secure" with no trust chain the browser recognizes. Investigation found the private CA architecture (ADR-061) works correctly, but two real defects were compounding the symptom — see platform-docs ADR-093 for the full writeup.

**1. Trust-install onboarding regression**
`auto-first-boot.sh`'s USB gadget `README.txt`/`STATUS.txt` generator had regressed the ADR-075 trust-install step (`trust/install-trust.*`) — never mentioned, omitted from the file listing — and leaked internal provisioning language ("TLS Status: TEMPORARY (run sign-device-cert.sh)") to customers. Every seed that had already completed first-boot carried this permanently, with no trigger to ever refresh it.

Fixed by extracting the generator into a new, idempotent `update-gadget-docs.sh` (doc-rev gated) embedded in the agent binary, so this OTA delivers the corrected README/STATUS to already-provisioned seeds via a one-time migration sentinel — no new SD image required. `guide.html`/`open.html` onboarding now leads with the on-drive `trust/` installer instead of a manual `ssh + cat ca.pem` workaround.

**2. Leaf certificate validity exceeded Apple's browser cap**
Device leaf certs were issued at 1825 days (5 years), exceeding Apple's 825-day maximum for browser-trusted TLS — Safari rejected the certificate even after a user correctly installed and trusted the Device CA. Reduced to 825 days across every issuance path (cloud cert-signer, local-CA fallback, legacy manual provisioning), with expiry-aware renewal (`openssl -checkend`) added to `auto-ca-cert.sh` and the agent's existing 6-hourly OTA-check loop, replacing the previous unconditional skip.

###### Validation

- **Host:** `cargo check` clean, all 1051 existing unit tests pass; all modified/new shell scripts pass `bash -n`.
- **On-hardware (`cognitum-8b40`):** deployed the built binary, confirmed `bootstrap_helpers()` installed the new script + systemd unit and the migration fired — `README.txt`/`STATUS.txt` rewritten live, observed via the mounted USB drive; `guide.html` serves the corrected text; `/api/v1/status` healthy; the checkend-gated skip/renew logic validated against both the live cert and a synthetic near-expiry cert; a forced OTA loop iteration (`POST /api/v1/ota/check-now`) exercised the new renewal-check code path with no regression.

###### See also

- platform-docs ADR-093 (full investigation + design rationale, including why a public-cert/ACME path was evaluated and rejected for the primary USB flow)
- cognitum-one/mesh#7 (matching `cognitum-cert-signer` validity fix)

<!-- end verbatim release body: seed-v0.22.20 -->

Source: cognitum-one/support release seed-v0.22.20

#### C.4.17 `seed-v0.22.21` — Cognitum Seed Agent v0.22.21

- **Published:** 2026-07-06T11:30:39Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.21-arm` — 7,277,904 bytes (7.28 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm`
  - `cognitum-agent-v0.22.21-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm.sha256`
  - `cognitum-agent-v0.22.21-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm.sig`

**Orientation.** Follow-up to 0.22.20: forces re-issue of certificates that were issued with the old 5-year validity.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.21 -->

##### Cognitum Seed v0.22.21

Forces re-issuance of TLS leaf certificates signed under the pre-v0.22.20 5-year (1825-day) policy. Binary-compatible with paired clients and existing cog manifests.

###### Fixed — old 5-year certs never self-corrected, breaking Safari indefinitely

v0.22.20 reduced device leaf certificate validity to 825 days (Apple's browser-trusted TLS cap) and fixed the corresponding source in the `cognitum-cert-signer` Cloud Function. That fix was merged but the live Cloud Function was never actually redeployed until today — every cert issued between the merge and the redeploy (and every cert issued before it) was still a 5-year cert, confirmed live on a fielded test seed that connected to WiFi for the first time today and received a fresh 1825-day certificate from the not-yet-redeployed function.

Separately, and more durably: the existing renewal checks (`auto-ca-cert.sh`'s `-checkend` skip-check, and the agent's periodic `check_cert_renewal()`) only look at time-to-expiry. A 5-year cert with 4+ years left on it would never trigger renewal on its own, so simply redeploying the Cloud Function does nothing for certs already issued — they'd sit there, still breaking Safari, for years.

Added an independent check: total validity span (`notAfter - notBefore`), not time-to-expiry. Any cloud-issued leaf with more than 825 days of span is force-reissued, the same way the seed#197 CA-migration guard forces a re-issue on a bad CA. Convergent: a cert issued under the now-fixed policy already has <=825 days of span, so this check becomes a no-op from then on.

###### Validation

- **Host:** `cargo check` clean, all 1051 unit tests pass; `bash -n` clean on the modified script.
- **On-hardware:** deployed the updated script to a fielded test seed carrying a live 1825-day cert issued earlier the same day. Confirmed it logged the pre-ADR-093-policy detection, force-reissued through the redeployed cert-signer, and the resulting cert measured exactly 825 days. A follow-up run against the fresh cert correctly skipped (idempotent). Agent health confirmed via `/api/v1/status` after restart.

###### See also

- v0.22.20 (original 825-day validity fix + trust-install onboarding fix)
- platform-docs ADR-093

<!-- end verbatim release body: seed-v0.22.21 -->

Source: cognitum-one/support release seed-v0.22.21

#### C.4.18 `seed-v0.22.22` — Cognitum Seed Agent v0.22.22

- **Published:** 2026-07-06T12:21:02Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.22.22-arm` — 7,277,904 bytes (7.28 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm`
  - `cognitum-agent-v0.22.22-arm.sha256` — 94 bytes (94 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm.sha256`
  - `cognitum-agent-v0.22.22-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm.sig`

**Orientation.** Follow-up to 0.22.20: fixes FAT corruption of `trust/cognitum-ca.pem` on the USB drive (trailing NUL bytes that macOS rejects). Described as "very likely the actual root cause of the original 'Not Secure' browser report".

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.22.22 -->

##### Cognitum Seed v0.22.22

Fixes FAT corruption of the USB trust certificate file, which is very likely the actual root cause of the original "Not Secure" browser report — the trust installer was silently failing on macOS even when a customer ran it correctly.

###### Fixed — trust/cognitum-ca.pem corrupted by an unsafe gadget-image write

`sync_ca_to_gadget()` (`auto-ca-cert.sh`) loop-mounted `gadget.img` read-write while `cognitum-gadget.service` still had it bound as the active USB mass-storage backing file — the exact FAT corruption pattern seed#244 already identified and worked around in `auto-first-boot.sh` and `update-gadget-docs.sh`, but `sync_ca_to_gadget()` never got the same fix.

Confirmed on hardware: a device's `trust/cognitum-ca.pem` had 163 trailing NULL bytes appended after a valid PEM footer (785 bytes of real content in a 948-byte file). `openssl` silently ignores the trailing garbage and reports the certificate as fine — which is why every fingerprint check earlier in this investigation looked correct — but macOS's Security framework rejects the whole file outright (`SecCertificateCreateFromData: Unknown format in import`), so `security add-trusted-cert` fails with no visible error. This means the trust-install step could fail silently for any customer, independent of the onboarding-instructions fix shipped in v0.22.20.

- `sync_ca_to_gadget()` now uses the same stop-service/mount/write/unmount/restart-service pattern as the other two gadget writers.
- `update-gadget-docs.sh` (doc-rev 2 → 3): while already safely mounted for the README/STATUS rewrite, compares `trust/cognitum-ca.pem` against the source `/var/lib/cognitum/tls/ca.pem` byte-for-byte and repairs it if different — this is what actually fixes already-corrupted files on the fleet without waiting for a fresh cert issuance.
- Migration sentinel bumped to v3 so devices already migrated to rev 2 (from v0.22.20/v0.22.21) get re-triggered for this repair too.

###### Validation

- **Host:** `cargo check` clean, all 1051 unit tests pass; `bash -n` clean on both modified scripts.
- **On-hardware:** confirmed the corruption directly (948-byte file, 785 bytes of valid PEM, 163 trailing NULL bytes) on a fielded test seed, then verified the repaired `sync_ca_to_gadget()` and the doc-rev 3 migration against it.

###### See also

- v0.22.20 (trust-install onboarding regression fix)
- v0.22.21 (force re-issue of old 1825-day-validity certs)
- platform-docs ADR-093

<!-- end verbatim release body: seed-v0.22.22 -->

Source: cognitum-one/support release seed-v0.22.22

#### C.4.19 `seed-v0.23.0` — Cognitum Seed Agent v0.23.0

- **Published:** 2026-07-17T11:58:20Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.23.0-arm` — 7,277,912 bytes (7.28 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm`
  - `cognitum-agent-v0.23.0-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm.sha256`
  - `cognitum-agent-v0.23.0-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm.sig`

**Orientation.** Cloud inference (Tier-3 completions through a `cloud-inference` cog and an owner `cog_` key). Relevance for presence: the registry reconciliation paragraph is the first release-note mention of **`presence-field`** as a cog in the live store, and it names `health-monitor`. Also admits the on-device LLM in the shipped build is a stub.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.23.0 -->

##### Cognitum Seed v0.23.0

Cloud inference release. A seed can now answer with a full-size model instead of its on-device one, by forwarding to the metered Cognitum completions plane through the new `cloud-inference` provider cog. This is the first release where a seed reaches Tier-3, and the first where the seed carries an owner credential at all. Minor bump rather than a patch: this is new user-facing capability, not a fix. Lands under **ADR-106** (seed side) and **ADR-090 §e** (provider-cog model).

###### Highlights

- **Tier-aware completion — the seed dispatches to Tier-3** (ADR-090 §e, PR #255, #268). `/api/v1/llm/route-complete` now decides between local and cloud from `X-Cognitum-Min-Tier` / `X-Cognitum-Max-Tier`, and forwards to the `cloud-inference` cog when cloud is asked for and the device is online. Offline with cloud requested degrades to local and says so (`downgraded: true`) rather than failing silently.

- **The dispatch actually ships now** (ADR-106 §2b, PR #268). `tier_router` was gated behind `#![cfg(all(feature = "agents", feature = "local-llm"))]`, and the canonical armhf release builds `--features mesh,sparse-llm` — so the module compiled out of every shipped binary. The routing code existed, was tested, and was dead on the fleet. It is now ungated and in the release build.

- **The local leg is honest** (ADR-106 §2b, PR #268). On a build with no on-device model, `local_complete` previously implied a local answer was possible. It now returns a `503` that states plainly that the seed has no on-device model and points at `X-Cognitum-Min-Tier: 3` for cloud. We do not claim inference we cannot perform.

- **Seed carries an owner `cog_` key, scoped to one cog** (ADR-106 §4, PR #269). New `POST/GET /api/v1/llm/cloud-key` plus a Cloud AI step in `/setup`. The key is validated for shape (`cog_` + 64 hex) at the boundary, stored `0600` via atomic tmp→rename, and surfaced only as a 12-char prefix — never echoed back. Least privilege is enforced by cog id: `env_for_app_dir` hands `COG_CLOUD_INFERENCE_KEY` to `cloud-inference` and to nothing else, because cogs are third-party code and no other cog has any business holding the owner's billing credential.

  The key is **pasted, not signed-in for**. A seed's primary surface is a network-isolated USB-gadget API, Firebase ID tokens live ~1h against a rotating JWKS, and someone standing at an offline seed cannot obtain one. Paste matches what the V0 wizard already does (ADR-258 §4).

###### Also in this release

- **`app-registry.json` reconciled with the live fleet catalog** (PR #270). Both repo copies were pinned at v2.1.0 / 105 cogs while the catalog seeds actually read had moved on. The documented "bump it by hand and upload" path would have deleted `presence-field` from the live store and regressed `sha256` for six cogs including `health-monitor`. Now byte-identical to live v2.3.1.

###### Validation

- **Host unit tests:** `cargo test (foundation)`, `cargo test (default-features)`, `cargo llvm-cov` all green on each merged PR (#255, #268, #269, #270). `cloud_key.rs` ships 7 tests covering shape validation, `0600` round-trip, rotation, absent/whitespace keys, prefix non-leakage, and the least-privilege matrix (only `cloud-inference` receives the key).
- **armhf cross-compile:** built via `Dockerfile.armhf` with the canonical `--features mesh,sparse-llm`.
- **On-hardware (cognitum-8b40, Pi Zero 2 W), 2026-07-17 — full flow end-to-end:**
  - `cloud-inference` installed from the live store; downloaded binary sha256 matched the published artifact byte-for-byte (`418b128f…`).
  - Key pasted via the API; stored `0600 root:root`; `GET` returned `{"configured":true,"prefix":"cog_b0610613"}` with no key tail in any response.
  - **Least privilege confirmed by reading `/proc/<pid>/environ` as root:** `cloud-inference` held `COG_CLOUD_INFERENCE_KEY`; the concurrently-running `health-monitor` did not.
  - **Tier-3 completion originated on the seed** → HTTP 200 → billed on the prod completions plane: `usage_ledger` row `085d4ccd-02d2-425f-a688-f9c9e3596788`, tier `low`, `z-ai/glm-5.2`, 63 tokens, $0.00012465, 1593 ms.
  - Malformed key rejected `400` at the boundary with a message pointing the owner at `cognitum.one/order`.

###### Known issues / deferred

- **Local fallback is not a real answer on a stock seed.** The shipped build carries `sparse-llm`, whose `weight_mode` is `stub`; ADR-094 measures the gguf-tied path at 0.69–0.98 tok/s via a layer-0 attention + 29×FFN approximation, and full 30-layer inference does not fit the Pi Zero 2 W's 512 MB envelope. Tier-3 is therefore the only path to a genuine full-size answer today; offline degrade is honest about this rather than serving plausible garbage.
- **No CI check catches "module gated out of the shipped build"** — the class of defect #268 fixed. Nothing would fail today if a feature-gated module silently left the release binary again.
- **OAuth device onboarding** (ADR-259) remains Proposed/BLOCKED and post-launch; paste is the launch mechanism.
- Promo/sponsored allowances are a cloud-side concern on the owner's account (ADR-258 §6), not a device header. No device change is involved.

<!-- end verbatim release body: seed-v0.23.0 -->

Source: cognitum-one/support release seed-v0.23.0

#### C.4.20 `seed-v0.24.1` — Cognitum Seed Agent v0.24.1

- **Published:** 2026-07-31T14:03:16Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.24.1-arm` — 9,048,000 bytes (9.05 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm`
  - `cognitum-agent-v0.24.1-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm.sha256`
  - `cognitum-agent-v0.24.1-arm.sig` — 129 bytes (129 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm.sig`

**Orientation.** Release candidate for standalone Seed ownership. The body is written as a pre-publication checklist ("Verification required before publication") rather than as shipped-and-verified notes, yet the release is published and not marked prerelease. Relevance: cog configuration changes now verify that the restarted cog survives startup before reporting `restarted: true`; cog children are reaped; a registry outage returns 503. Mentions unpublished versions 0.24.0 and 0.23.3.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.24.1 -->

##### Cognitum Seed v0.24.1

Release candidate for standalone Seed ownership and account-backed cloud inference. It includes the v0.24.0 feature candidate plus the final authorization and operational-truthfulness fixes merged before canary verification.

###### Changes since the v0.24.0 candidate

- Scope the USB-established `owner-browser` bearer to owner OAuth routes. It cannot authorize controller/admin endpoints; V0 controller pairing remains independent.
- Return `503 Service Unavailable` when the live cog registry cannot be fetched or parsed instead of returning a success response containing an error object.
- After applying cog configuration, verify that a restarted cog survives its initial startup window before reporting `restarted: true`.
- Log unsupported cog configuration types when their values are deliberately withheld from the command line.
- Report Cognitum account connection truthfully: account-backed Cloud AI additionally requires a compatible `cloud-inference` cog v0.1.1 or newer.
- Reap cog children after ordinary exit and use the same zombie-aware liveness predicate for app listing and restart decisions (#298).
- Distinguish a reachable Seed whose hub/provider cog failed from a genuinely offline Seed in Tier-3 failure messages.

###### Verification required before publication

- All required CI lanes must pass on the exact release revision.
- Build the exact armhf artifact from that revision and record its SHA-256 digest.
- Retain and verify the v0.23.3 rollback artifact before canary installation.
- Install the exact candidate on the USB canary and verify reported version and executable digest.
- Verify USB owner claim, Cognitum sign-in state, account-dashboard link, logout, and absence of token material in browser-visible output.
- From LAN, verify the owner bearer can access owner OAuth status but cannot authorize a controller/admin endpoint.
- Verify V0 controller pairing remains independent.
- Verify cog-registry outage behavior and a representative cog configuration restart on the device.
- Do not publish account-backed Tier-3 capability until `cloud-inference` v0.1.1 or newer is production-published and verified separately.

<!-- end verbatim release body: seed-v0.24.1 -->

Source: cognitum-one/support release seed-v0.24.1

#### C.4.21 `seed-v0.24.3` — Cognitum Seed v0.24.3

- **Published:** 2026-08-13T15:12:37Z
- **Type:** Seed Agent binary; prerelease flag: false
- **Assets:**
  - `cognitum-agent-v0.24.3-arm` — 9,244,608 bytes (9.24 MB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm`
  - `cognitum-agent-v0.24.3-arm.sha256` — 93 bytes (93 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm.sha256`
  - `cognitum-agent-v0.24.3-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm.sig`
  - `cognitum-csi-relay-v0.24.3-arm` — 658,592 bytes (658.6 kB) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm`
  - `cognitum-csi-relay-v0.24.3-arm.sha256` — 97 bytes (97 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm.sha256`
  - `cognitum-csi-relay-v0.24.3-arm.sig` — 128 bytes (128 B) — `https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm.sig`

**Orientation.** Newest release (GitHub "latest"). **The only release whose notes discuss CSI on the Seed, and the only one that ships `cognitum-csi-relay`** (as a separate, separately-signed binary). Like 0.24.1 the body reads as rollout gates rather than a verification report. States what an OTA preserves. Mentions unpublished 0.24.2.

**Release notes (verbatim, headings demoted):**

<!-- begin verbatim release body: seed-v0.24.3 -->

##### Cognitum Seed v0.24.3

Patch release reducing steady-state Mesh control-plane reads and hardening CSI accepted-packet state. It preserves the v0.24.2 on-device data, identity, pairing, and cog contracts.

###### Changes since v0.24.2

- Replace unconditional Mesh peer, CRL, and ACL polling with protocol-v1 versioned snapshots. The Seed persists the last applied scope, versions, and payloads atomically; unchanged heartbeats fetch no snapshots, while legacy server responses remain supported during fleet adoption.
- Apply CRL snapshots before peers, remove revoked peers and routes immediately, retain the last valid same-scope CRL across snapshot failures, and retry missing, malformed, stale, or mismatched snapshots without discarding valid cached control state.
- Persist authoritative CSI accepted-packet state in the dedicated relay data directory. Packet-specific validation, replay high-water reservations, bounded source/type cursors, compatibility preflight, and fail-closed state handling prevent rejected traffic from refreshing data-source availability.
- Reconcile the Seed inference evidence contract with the accepted-packet authority; synthetic and unauthenticated compatibility paths remain explicitly distinguished from verified real-source evidence.

###### Compatibility and rollout

- The Mesh server must remain in `MESH_LEGACY_HEARTBEAT_PAYLOAD=auto` while older Seeds are active. Setting it to `never` is not part of this release.
- OTA replaces only the agent binary. Device identity, TLS and pairing material, WiFi configuration, vector data, installed cogs, and the persisted Mesh control cache are preserved.
- The relay artifact and compatibility preflight are a separate Path-B OTA asset. A missing or incompatible relay update must not prevent the agent update, but ADR-108 relay claims require its signed artifact and hardware preflight to pass.
- Fleet rollout starts with one signed candidate OTA, advances through the supported percentage-gated Path-B channel, and promotes the public Path-A `latest.json` only after staged health evidence. Path A itself is not cohort-aware.

###### Publication gates

- Required Seed CI and security checks pass on the exact release revision.
- The canonical `Dockerfile.armhf` build uses `mesh,sparse-llm`; the extracted ARM ELF reports `0.24.3`, and its SHA-256 matches every published target.
- The Ed25519 signature over the raw 32-byte SHA-256 digest verifies against the public key embedded in the agent before publication.
- A connected physical Seed performs the update through the OTA client—not a manual binary copy—and proves signature verification, atomic replacement, restart, exact hash, retained Mesh cache, protocol-v1 heartbeats, and an executable rollback artifact.
- The v0.24.2 manifests and immutable artifact hashes are preserved before any production pointer changes.
- Legacy Mesh payload retirement remains gated on seven consecutive days of full active-fleet protocol-v1 adoption and the remaining ADR-140 authentication and scope conditions.

<!-- end verbatim release body: seed-v0.24.3 -->

Source: cognitum-one/support release seed-v0.24.3

### C.5 Defects that the sources place in firmware 0.22.5

Collected from later release notes ("fixed in ...") and from issues filed against 0.22.5 or confirmed by maintainers against source of that era. "Fixed in" is the first version whose notes or maintainer comment claim the fix; "open" means no fix is recorded in this repo.

| Defect on 0.22.5 | Evidence | Fixed in |
|---|---|---|
| Idle keep-alive connections exhaust the 8-permit HTTP semaphore; every endpoint returns `{"error":"busy"}` | release seed-v0.22.6 | 0.22.6 (header stage only; permit count still 8 per seed-v0.22.7 notes) |
| `/framework` Identity card shows `(error: HTTP 403)` from WiFi origins | releases v0.22.5 (known issue), seed-v0.22.6 | 0.22.6 |
| `/mcp` rejects any browser Origin that is a plain LAN IP (allowlist was `localhost / 127.0.0.1 / [::1] / 169.254.42.1 / cognitum.local / null / file://`) | release seed-v0.22.7 | 0.22.7 |
| Guide page's example commands hardcode `cognitum.local`, which does not resolve | release seed-v0.22.7 | 0.22.7 |
| `GET /api/v1/apps` drops cogs whose `manifest.json` is 0 bytes or truncated | release seed-v0.22.7 | 0.22.7 (symptom only; manifest write still not atomic) |
| OTA restart can drop WiFi, fall back to Setup AP, and leave USB DHCP firewalled | issue #24 (filed against 0.22.5; cause confirmed by maintainer) | open (tracked seed#149) |
| Valid bearer token rejected over LAN with `401 "Bearer token required for WiFi access. Pair via USB first."` | issue #26 (reporter: "On fw 0.22.5 this affected `POST /ota/check-now` and `GET /mesh/status` broadly"); maintainer attributes it to a per-IP auth-failure lockout | open (tracked seed#20) |
| MCP `initialize` returns `tasks` capability as booleans; strict clients fail | issue #19 (filed against 0.22.5) | open; still present in 0.24.3 per a reporter |
| Mesh threads panic on a peer with non-UTF8 `device_id` | issue #44 (0.22.7 source; code predates it) | 0.22.8 |
| Setup wizard leaves an orphan `setup-wizard` pairing | release seed-v0.22.18; issue #25 | 0.22.18 |
| Setup AP flaps on BCM43430/1 | releases v0.22.5 (known issue), seed-v0.22.19 | 0.22.19 |
| Device TLS leaf certificates valid 1825 days (Safari rejects); USB trust-install instructions missing | release seed-v0.22.20 | 0.22.20 / 0.22.21 |
| `trust/cognitum-ca.pem` on the USB drive can be corrupted | release seed-v0.22.22 | 0.22.22 |
| `DELETE /api/v1/pair/{client_name}` always unpairs the caller | issue #25 (0.22.7; described as deliberate per an ADR comment) | open (tracked seed#176) |
| Crashed cogs left as zombies, never restarted | issue #52 (0.22.7) | reaping in 0.24.1 (release note cites `#298`); auto-restart not claimed |
| Changing a cog's data source does not restart it | `docs/esp32-onboarding.md` Known gaps | open ("A future release will restart the cog for you") |
| TLS (`:8443`) cog proxy corrupts chunked responses; no streaming or WebSocket through the proxy | issues #50, #51 (0.22.7) | open |
| Shared default SSH credential with passwordless sudo | release v0.21.11 (documents it), issue #53 | open (tracked seed#186) |
| `network.internet` false negative; `wifi/status.ip_address` shows `192.168.4.1/24` | issues #61, #62 (0.22.8; code path not version-specific) | open |
| LAN-direct vector sync between seeds does nothing | issue #21 (0.22.7) | open |
| Agent main thread pegs a core with a large store | issue #16 (0.22.7) | open |

Source: cognitum-one/support releases v0.22.5, seed-v0.22.6, seed-v0.22.7, seed-v0.22.18–22, seed-v0.24.1; issues #16, #19, #21, #24, #25, #26, #44, #50–#53, #61, #62; `docs/esp32-onboarding.md` (lines 228–232).

## D. Update / flashing procedure

Five ways to change the firmware appear in the sources. They are listed from least to most invasive, followed by warnings. For a seed on 0.22.5 the realistic choices are D.1 (let it update itself / trigger OTA) or D.3 (copy the agent binary by hand); D.4 (`upgrade-seed.sh`) is currently not downloadable from the documented URL, and D.5 (reflash) can only produce 0.22.5 again because no newer SD image is published.

### D.1 Automatic OTA and the manual trigger (`/api/v1/ota/check-now`)

What the sources say about how OTA works:

- "**OTA auto-pull** — seeds check for updates on boot" (release v0.10.11.5).
- "OTA: published to the `stable` channel; production fleet picks this up automatically on the next `seedCheckUpdate` cycle." (seed-v0.21.12)
- "v0.22.2 is on the OTA stable channel — paired seeds will auto-update within ~6 hours." (maintainer, issue #11). seed-v0.22.20 refers to "the agent's existing 6-hourly OTA-check loop".
- The public pointer is `gs://cognitum-apps/firmware/latest.json` (release v0.22.5: "live on fleet auto-update via `gs://cognitum-apps/firmware/latest.json`"); a reporter fetched it as `storage.googleapis.com/cognitum-apps/firmware/latest.json` (issue #2). seed-v0.22.2 and seed-v0.24.3 call this "Path A"; "Path B" is `gs://cognitum-firmware/` (signed binary + `cognitum-agent.sig`), which seed-v0.24.3 describes as a "percentage-gated" channel, adding that "Path A itself is not cohort-aware" and that Path A `latest.json` is promoted "only after staged health evidence".
- On the device the mechanism is `cognitum-ota.service` running an `ota-update.sh` script that the agent embeds and re-installs at startup (seed-v0.22.0). Since firmware 0.22.4 the script signs the `seedDownloadFirmware` request "(Ed25519 over `SHA256(method+path+body+timestamp)`)"; without that, downloads fail with `Download failed` after a cloud-side change on 2026-05-06 (releases v0.22.3, v0.22.4). Firmware 0.22.5 includes the signing fix.
- OTA needs internet access from the Seed (issue #24: the OTA "does **not** apply ... because the seed has no internet").
- seed-v0.24.3: "OTA replaces only the agent binary. Device identity, TLS and pairing material, WiFi configuration, vector data, installed cogs, and the persisted Mesh control cache are preserved." The CSI relay binary is "a separate Path-B OTA asset. A missing or incompatible relay update must not prevent the agent update".
- A reporter saw previous binaries kept next to the agent as `/opt/cognitum/cognitum-agent.prev` and `cognitum-agent.v0222-release.bak` (issue #44). On 0.24.1 a reporter's firmware status showed A/B slots (issue #67):

```json
{
  "active_slot": "a",
  "firmware_version": "0.24.1",
  "last_good_slot": "a",
  "rollback_pending": false
}
```

  The endpoint that returns this is not named in the issue.

Manual trigger, as given by the maintainer in issue #11 (from a paired client):

```
curl -sk -X POST https://<seed-ip>:8443/api/v1/ota/check-now \
  -H "Authorization: Bearer <token>"
```

Reported timings and outcomes: "The seed I tested on went from v0.22.1 → v0.22.2 in 10 seconds" (maintainer, issue #11); a reporter "upgraded from v0.22.5 → v0.22.7 via OTA (`/api/v1/ota/check-now`)" on 2026-05-29 (issue #19). seed-v0.22.20 also uses `POST /api/v1/ota/check-now` to force an OTA loop iteration.

Check the result with `GET /api/v1/status` ("Device state, firmware version, uptime, vector count", `docs/api.md`) or `GET /api/v1/identity` ("`/api/v1/identity` should show `firmware_version: 0.22.8`", maintainer, issue #44).

The support `docs/api.md` documents a different pair of endpoints and nothing else about them:

```
- `GET /api/v1/upgrade/check` - check for new firmware
- `POST /api/v1/upgrade/apply` - trigger OTA
```

No release note or issue shows these being used; see B.6 row 5.

Source: cognitum-one/support releases v0.10.11.5, seed-v0.21.12, seed-v0.22.0, seed-v0.22.2, v0.22.3, v0.22.4, v0.22.5, seed-v0.22.20, seed-v0.24.3; issues #2, #11, #19, #24, #44, #67; `docs/api.md` (lines 21–24).

### D.2 Pre-flight for an OTA from 0.22.5 (warnings from issues #24 and #26)

- **Do it over USB, or be ready to recover over USB.** Issue #24 (reporter, firmware 0.22.5 → 0.22.7): forcing an OTA on a freshly paired 0.22.5 seed "can cause it to **lose its WiFi during the agent restart, fail to reconnect, and fall back to its Setup-AP** (`Cognitum-Setup-<LAST4>`). The OTA then does **not** apply (stays 0.22.5)". After that a re-plugged Linux host gets no DHCP lease on the USB interface. The maintainer confirmed the cause: the OTA's `systemctl restart cognitum-agent` re-runs `setup-network.sh`, which flushes iptables and re-adds a trailing `DROP` on `usb0` "whose allow-list **omits UDP/67**". Recovery, verbatim from the reporter (the maintainer called the manual self-assign "the correct workaround"):

```
# host side after replug while seed is in Setup-AP mode:
$ ip -br addr show enx<mac>
enx<mac>  UP   (no 169.254.42.x assigned)   # seed's gadget DHCP not serving
# manual recovery:
$ sudo ip addr add 169.254.42.2/16 dev enx<mac>
$ curl --interface enx<mac> -ksS https://169.254.42.1:8443/api/v1/identity   # seed answers; paired:true survives
```

  Then "re-push WiFi over USB, then trigger OTA over USB". The reporter describes the failure as intermittent. Status: open, tracked as `cognitum-one/seed#149`; no release note claims a fix.
- **A valid token may be refused over the LAN.** Issue #26 (reporter): on 0.22.5 `POST /ota/check-now` over the LAN was rejected with `401 {"error":"Bearer token required for WiFi access. Pair via USB first."}` while the same call from USB or the seed's own localhost worked. Maintainer explanation: a per-IP auth-failure lockout ("3 failed privileged hits block the *source IP* for 5 minutes"), with localhost exempt.
- **Remove PoE before relying on USB** (issue #27, maintainer guidance).
- **Hard-refresh the browser afterwards.** Before 0.22.7 the HTML pages were served without cache directives, "so a browser that visited yesterday ... could serve itself stale JS for hours after OTA" (seed-v0.22.7).
- **A long-running seed restarts slowly.** seed-v0.22.1 measured "81 s agent cold-start" on a seed with a 209 MB `memopt.rvf`.

Source: cognitum-one/support issues #24, #26, #27; releases seed-v0.22.1, seed-v0.22.7.

### D.3 Manual agent binary install over SSH

The only complete manual procedure is in the seed-v0.21.12 notes. It is written for that version; substitute the file name of the release you download (assets are named `cognitum-agent-vX.Y.Z-armhf` for 0.21.12 and `cognitum-agent-vX.Y.Z-arm` from 0.22.0 on).

```bash
# Verify integrity
sha256sum cognitum-agent-v0.21.12-armhf
# expected: 10854580a236dfc5f173a8f0c8a202d9f13a10db52ee6fea2a1cae4fed5bb73d

# Install (USB-attached seed)
ssh genesis@169.254.42.1 'sudo systemctl stop cognitum-agent'
scp cognitum-agent-v0.21.12-armhf genesis@169.254.42.1:/tmp/agent
ssh genesis@169.254.42.1 'sudo cp /tmp/agent /opt/cognitum/cognitum-agent && sudo chmod 755 /opt/cognitum/cognitum-agent && sudo systemctl start cognitum-agent'
```

Facts needed to use it:

- SSH login: user `genesis`, password `cognitum` (release v0.21.11 "Default credentials"; issue #13 "default password: cognitum"). The account has passwordless sudo (issue #53, confirmed by maintainer).
- Binary path `/opt/cognitum/cognitum-agent`; systemd unit `cognitum-agent` (`cognitum-agent.service`).
- Each agent release ships `<binary>.sha256` and `<binary>.sig`. The `.sig` is an "Ed25519 signature (64 bytes, hex)"; seed-v0.24.3 specifies it is "over the raw 32-byte SHA-256 digest". Signing public key (seed-v0.21.12): `config/keys/release-signing.pub` in the seed repo, hex `126f58cfa6d3f423bcc0b0204fc03e5add85f50028077b7e51429417010c50c6`. No verification command is given in any source.
- Only three release bodies print a full expected agent SHA-256 inline (seed-v0.22.7 prints truncated hashes only): seed-v0.21.12 (above), seed-v0.22.0 (`f87dffb72e2c063d40761ec9e4661a060224e46f9552cb7d141bd005a931e67f`) and the v0.22.5 gold notes for agent 0.22.5 (`61b504cd1b3c22cca85d9d510a0f3517d6704ba9e70c29f9f5f59b5b77c15b1b`). For every other version use the `.sha256` asset.
- The agent is "cross-compiled against glibc 2.39 (Debian Trixie)"; on a Bookworm userland it "crash-looped with `GLIBC_2.39 not found`" (seed-v0.22.17, about a CI-built image). Reporters' fielded seeds report "Raspbian GNU/Linux 13 (trixie)" (issues #54, #60).
- Maintainers describe sideloading as something they do on canaries ("sideloaded the same v0.22.5 binary", "sideloaded v0.22.2-rc"). For 0.24.3 the notes insist that the *publication test* be done "through the OTA client—not a manual binary copy"; that is a release gate, not a statement that manual copy is unsupported.
- seed-v0.24.3's `cognitum-csi-relay-v0.24.3-arm` has no install instructions anywhere in the sources (no path, no unit file). See section I.
- No source says whether jumping straight from 0.22.5 to 0.24.x by manual copy is safe (0.24.1 introduces ownership/OAuth state and, per issue #67, A/B slots).

Source: cognitum-one/support releases seed-v0.21.12, seed-v0.22.0, v0.21.11, v0.22.5, seed-v0.22.5, seed-v0.22.2, seed-v0.22.17, seed-v0.24.3; issues #13, #53, #54, #60, #67.

### D.4 `upgrade-seed.sh`

The README and the gold-image notes describe a "one-command in-place upgrade for any seed v0.8.1+ (no reflash needed)":

```bash
curl -sLO https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh
bash upgrade-seed.sh                  # USB at 169.254.42.1
bash upgrade-seed.sh 192.168.1.62     # or by wifi IP
```

Status of that script:

- It is an asset of only three releases: v0.10.11.5, v0.21.11 and v0.22.4 (13,471 bytes in each). It is **not** attached to v0.22.5 or to any `seed-v*` release.
- The documented URL uses GitHub's `latest` alias, which now points at `seed-v0.24.3`; `https://github.com/cognitum-one/support/releases/latest/download/upgrade-seed.sh` therefore returns **404** (checked 2026-10-06). The script is still downloadable from a tagged URL, e.g. `https://github.com/cognitum-one/support/releases/download/v0.22.4/upgrade-seed.sh`.
- The script's contents are not part of the downloaded sources, so what version it installs is unknown here. A reporter says it uses a GCS location for binaries with `https://github.com/ruvnet/optimizer` as a manual-download fallback, and that the fallback URL is 404 (issue #2). A reporter also used it successfully in April 2026 to reach v0.10.11.5 (issue #1).
- `docs/troubleshooting.md` and `docs/getting-started.md` both send users with a "Cog Store not installed" page to this script.

Source: cognitum-one/support `README.md` (lines 26–31); releases v0.10.11.5, v0.21.11, v0.22.4; issues #1, #2; curl check 2026-10-06.

### D.5 Flashing a gold image to the SD card

Reflashing gives the device a new identity: "`.needs-first-boot` sentinel regenerates device_id + Ed25519 keypair on every fresh flash" (release v0.21.11). Pairings, WiFi configuration, installed cogs and the vector store / witness chain are gone, and "there is no cryptographic link between the old chain and the new one" (issue #17). The newest image is v0.22.5.

Requirements: SD card "16 GB+" (v0.21.11; the raw image is 15.63 GB for v0.21.11 and 14.56 GB for v0.22.5); the v0.22.5 image was captured from a 29 GB card.

| Image | Compressed size | SHA-256 (from the release body) |
|---|---|---|
| `cognitum-seed-v0.10.11.5.img.gz` | 1,363,376,523 bytes | not printed in the notes (use the `.sha256` asset; a reporter quotes `0eeda40c2c22ff3614eef36ed62faca53b142e4b0869c65e6b8485c273a3c859` in issue #1) |
| `cognitum-seed-v0.21.11.img.gz` | 1,538,355,643 bytes | `d5ddebd801b6d7cd8b16f7bf4212486fdc3d7fab96f320998f7960c3d0e8c204` |
| `cognitum-seed-v0.22.4.img.xz` | 2,018,284,200 bytes | not printed (use the `.sha256` asset) |
| `cognitum-seed-v0.22.5.img.xz` | 1,192,024,672 bytes | `2e74f5b041b7924842753194863d52b49a2b38a039a2387eeb4d3ff1c3f501f7` |

Commands, verbatim from the notes. For the `.img.gz` images (v0.10.11.5, v0.21.11; macOS device naming):

```bash
gunzip -c cognitum-seed-v0.21.11.img.gz | sudo dd of=/dev/rdiskN bs=4m
```

For the `.img.xz` images (v0.22.4, v0.22.5; "Linux / macOS"):

```bash
xz -d -c cognitum-seed-v0.22.5.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

Raspberry Pi Imager (`https://www.raspberrypi.com/software/`): "'Use custom' → select the `.img.gz` file directly" (v0.21.11); "**Windows:** Raspberry Pi Imager → "Use custom" → select the `.img.xz` directly" (v0.22.5). The notes give no native Windows command-line method.

After flashing v0.22.5 (verbatim):

```
1. Power on the Pi Zero 2 W (~30-45 s).
2. Join WiFi **`Cognitum-Setup-XXXX`** (XXXX = last 4 of fresh device-id), password **`cognitum`**.
3. Captive portal auto-opens **`http://192.168.4.1/setup`**.
4. Scan → pick your home WiFi → password → "You're all set". The AP self-tears-down (PR #162 fix) and the seed joins your network.
5. Reach the seed at `https://cognitum.local:8443/` afterwards.
```

or over USB: "Plug the seed's inner micro-USB into a host, wait ~30 s, browse **`http://169.254.42.1/guide`**."

The API-level first-boot sequence from the v0.21.11 notes (still the only place the pairing calls are spelled out in a release):

```
1. Insert SD card into Pi Zero 2 W and power on
2. Wait ~60–90 s (first-boot regenerates identity + TLS automatically)
3. Connect via USB (no network config required) → `http://169.254.42.1`
4. Open the 30 s pairing window: `POST /api/v1/pair/window`, then `POST /api/v1/pair {"client_name":"…"}` for a bearer token
5. Connect to WiFi: `POST /api/v1/wifi/connect {"ssid":"…","password":"…"}` (auth required)
6. Once on WiFi, the seed is reachable on its LAN IP at `:80` (HTTP) and `:8443` (HTTPS)
```

Which image to avoid:

- **v0.22.3 — withdrawn.** "`/etc/passwd` in this gold image is corrupted (1409 bytes of `0xFF`). Pis flashed from this image will fail to generate SSH host keys, sshd will refuse all connections, and the WiFi setup AP will not broadcast." Assets were removed.
- **v0.22.4** — still published, but the v0.22.5 notes say it "shipped with bundled state from the source Pi: `gadget-dhcp.leases` (broke Mac DHCP for ~1h after every flash), `mesh-config.json`, `measurements.json`, `update-log.json`, `ota-config.json`". Prefer v0.22.5. (The seed-v0.22.5 notes go further and call v0.22.4 "withdrawn"; see section H.)

After a reflash the seed is on 0.22.5 again and must OTA forward (D.1).

Source: cognitum-one/support `README.md` (lines 17–24); releases v0.10.11.5, v0.21.11, v0.22.3, v0.22.4, v0.22.5, seed-v0.22.5; issues #1, #17.

### D.6 "Self-update service" — this is the V0 appliance, not the Seed

Issues #55 and #64 are about `cognitum-self-update.service` on the **V0 Hub (Pi 5)**, whose API is on port 9000. They do not apply to a Seed, but they are the tracker's main OTA failure stories and show the pattern (a healthy-looking updater that silently never advances):

- Issue #55 (V0 v0.10.1/v0.10.2): the unit ran

```
/usr/bin/curl -fsS --max-time 300 \
  -X POST http://127.0.0.1:9000/api/v1/v0/system/self-update/apply \
  -H 'Content-Type: application/json' -d '{"confirm":true}'
```

  with no `Authorization` header, so with `COGNITUM_REQUIRE_AUTH=true` it got `{"error":"unauthorized","reason":"missing_authorization"}` on every timer tick. Fixed in V0 v0.12.x (maintainer).
- Issue #64: the manifest `https://storage.googleapis.com/cognitum-firmware/v0-appliance/stable/manifest.json` stayed at `v0.10.5` while releases reached v0.12.1; manually installed newer binaries were rolled back "within 6h". Fixed server-side (manifest now auto-published, `no-cache`, daily drift check).

The Seed equivalent of the #64 failure mode would be `latest.json` not being promoted; seed-v0.24.3 says Path A is promoted "only after staged health evidence", and no source states which version `latest.json` currently serves (section I).

Source: cognitum-one/support issues #55, #64; release seed-v0.24.3.

## E. ESP32 CSI sensor onboarding (presence/vitals data path)

This is the section that matters most for presence detection. The Seed (Pi Zero 2 W) does not capture WiFi CSI itself — a maintainer states "Seed (Pi Zero 2 W): Pi CSI infeasible (ADR-097 rejected it)" (issue #57). CSI comes from separate ESP32 nodes running the RuView firmware, which send UDP packets to the Seed; a cog on the Seed turns those packets into presence or vitals output.

### E.1 Provenance and quick reference

`docs/esp32-onboarding.md` is the only document in the support repo about this path. It was first written by an external reporter (`markt-heximal`, PR #31, merged 2026-05-31, in response to issue #30) and substantially rewritten by a maintainer (`proffesor-for-testing`, PR #65, merged 2026-07-27: "add cog restart step, correct packet types, fix flash instructions"). The version reproduced below is the current `main` (243 lines). It does not state which Seed firmware version it applies to; its measurements are "on firmware v0.8.4" of the ESP32 node. Seed firmware at the time of the rewrite was between 0.23.0 (2026-07-17) and 0.24.1 (2026-07-31).

The data path in one view, with every element taken from the document:

```
ESP32-S3 node (RuView firmware v0.8.x-esp32, --edge-tier 2)
   |  UDP, several packet types on one port, 4-byte little-endian magic
   |  provisioned with: provision.py --target-ip <SEED_IP> --target-port 5006
   v
Seed UDP port 5006  -- owned by `cognitum-csi-relay`
   |  relay forwards only the packet types a cog subscribes to,
   |  to each cog on a private loopback port
   v
cog (e.g. health-monitor, presence-field) with data source `esp32-udp`
   |  must be stopped and started after the data source is set
   v
GET /api/v1/apps/<cog>/logs   -> check the `source` field
```

Ports:

| Port | Meaning |
|---|---|
| `5005` | ESP32 firmware default target port. A Seed does not listen here: "If you leave the default, the Seed never sees the stream." |
| `5006` | Seed. Owned by `cognitum-csi-relay`; cogs must not bind it |
| `5008` | "V0 appliance RVF aggregator" |

Packet magics (measured by the doc's author on ESP32 firmware v0.8.4 at `--edge-tier 2`):

| Type | Magic | Size | Typical rate |
|---|---|---|---|
| Raw CSI | `0xC5110001` | ~276 B | ~34 /s |
| Vitals | `0xC5110002` | 32 B | ~1 /s |
| Feature vector | `0xC5110003` | 48 B | ~1 /s |
| Compressed | `0xC5110005` | varies | occasional |
| Feature state | `0xC5110006` | 60 B | ~1 /s |
| Sync | `0xC511A110` | varies | ~1.7 /s |

`source` field values in cog output:

| `source` value | Meaning |
|---|---|
| `auto:esp32-vitals` | Real device-computed vitals |
| `auto:esp32-udp` | Real CSI features |
| `auto:seed-stream` | **Synthetic demo data** |

The five facts most likely to cost time:

1. The ESP32 must be re-provisioned to port **5006**; the default 5005 is silently ignored by a Seed.
2. Installing a cog and setting its data source is not enough: **the cog must be stopped and started**, otherwise it "quietly serves demo data" while every API call returns `200 OK`.
3. The only reliable indicator of real data is `source`; a heart rate "pinned at exactly `100.0`" or breathing "at exactly `50.0`" is the synthetic feed.
4. ESP32 firmware below `v0.6.3-esp32` cannot produce CSI features; `--edge-tier 0` produces no vitals packets.
5. `presence` is not the presence cog to use; per the unmerged PR #66 it is retired and `presence-field` (with an empty-room calibration) replaces it (E.3).

Source: cognitum-one/support `docs/esp32-onboarding.md` (lines 1–243); PR #31 and PR #65 metadata (gh check 2026-10-06); issue #57.

### E.2 `docs/esp32-onboarding.md` (verbatim)

Headings are demoted; all tables, commands and wording are unchanged. Typographic non-breaking hyphens in the original are preserved.

#### ESP32 CSI sensor onboarding

How to flash and connect an ESP32 WiFi‑CSI sensor node ("RuView" node) so a
Cognitum fleet (Seeds + V0 appliance) can consume its stream.

> Scope: this complements the Pi‑Zero **Seed** flow in
> [`getting-started.md`](./getting-started.md). ESP32 nodes are **data‑plane
> sensors** — they stream CSI/vitals over UDP to a consumer; they are not
> attested mesh members like Seeds.

##### Supported hardware

| Chip | Flash | Status |
|------|-------|--------|
| **ESP32‑S3** | 8 MB | **production** |
| **ESP32‑C6** | 4 MB | research (Wi‑Fi 6 / 802.15.4 / TWT / LP‑core) |

Recommended S3 boards: ESP32‑S3‑DevKitC‑1, XIAO ESP32‑S3 (8 MB).

Recent releases publish S3 images only; C6 images are not built for every tag.

##### Firmware

Prebuilt binaries are published as GitHub releases tagged `vX.Y.Z-esp32` on
[`ruvnet/RuView`](https://github.com/ruvnet/RuView/releases). **Use the latest
`v0.8.x-esp32` release.** Anything below `v0.6.3-esp32` emits raw audio
amplitudes only, and the CSI features (head‑height proxy, subcarrier amplitudes,
motion vectors) silently degrade.

You need four artifacts. **Asset names have changed between releases**, so take
them from the release you are installing rather than copying names from here:

| Role | Flash offset | Typical name |
|------|--------------|--------------|
| Bootloader | `0x0` | `bootloader.bin` |
| Partition table | `0x8000` | `partition-table.bin` |
| OTA data | `0xf000` | `ota_data_initial.bin` |
| Application | `0x20000` | `esp32-csi-node-*-8mb.bin` |

The newest releases ship these together as a single `…-8mb-flash-bundle.zip` —
unzip it and you have all four. Older tags list them as separate assets.

A `SHA256SUMS.txt` is published on some releases but not all; verify against it
when present.

##### Flash (esptool ≥ 5.0)

```bash
pip install 'esptool>=5.0' esp-idf-nvs-partition-gen

# ESP32-S3 (8 MB)
python -m esptool --chip esp32s3 --port <PORT> --baud 460800 \
  write-flash --flash-mode dio --flash-size 8MB \
  0x0     bootloader.bin \
  0x8000  partition-table.bin \
  0xf000  ota_data_initial.bin \
  0x20000 esp32-csi-node-<version>-8mb.bin

# ESP32-C6 (4 MB): same offsets, --chip esp32c6, --flash-size 4MB, C6 images.
```

esptool 5 renamed subcommands and flags to hyphenated forms. The old
`write_flash` / `--flash_mode` / `--flash_size` spellings still work but print a
deprecation warning.

Offsets are identical for both chips: `bootloader=0x0`, `partition-table=0x8000`,
`otadata=0xf000`, `app(ota_0)=0x20000`. If sync fails, hold **BOOT**, tap
**RESET**, release **BOOT**, and retry.

##### Provision (NVS, no reflash)

`provision.py` (in the firmware tree) writes WiFi + target config to NVS. The
release README under‑documents it — the full flag set includes Seed‑attach and
swarm options:

```bash
python provision.py --port <PORT> [--chip esp32s3|esp32c6] \
  --ssid "<WIFI_SSID>" --password "<WIFI_PASSWORD>" \
  --target-ip <CONSUMER_IP> --target-port <PORT> --node-id <N> \
  # optional Seed attach:
  --seed-url http://<SEED_IP> --seed-token <SEED_BEARER_TOKEN> \
  --zone <zone-name> --swarm-hb 30 --swarm-ingest 5
```

`provision.py` merges with prior per‑port state by default (`--reset` to wipe).
That state is stored **per machine**, so if you re‑provision the same node from a
different computer there is nothing to merge from — pass every flag again, or you
will silently drop keys the node previously had. `--state` prints what would be
written without flashing.

##### Where to point the node (`--target-ip` / `--target-port`)

| Consumer | Port |
|----------|------|
| Firmware default | `5005` |
| Seed | `5006` |
| V0 appliance RVF aggregator | `5008` |

The firmware defaults to **5005**, but a Seed listens on **5006**. If you leave
the default, the Seed never sees the stream. Re‑provision with
`--target-port 5006` (no reflash needed).

> **Do not configure a cog to bind `0.0.0.0:5006` itself.** On a Seed that port
> belongs to `cognitum-csi-relay`, which owns the stream and forwards it to each
> cog on a private loopback port. A cog that binds 5006 directly collides with
> the relay — see [Troubleshooting](#troubleshooting) below.

###### What the node actually emits

The node emits **several** packet types on the same UDP port, distinguished by a
4‑byte little‑endian magic. Measured on firmware v0.8.4 at `--edge-tier 2`:

| Type | Magic | Size | Typical rate |
|------|-------|------|--------------|
| Raw CSI | `0xC5110001` | ~276 B | ~34 /s |
| Vitals | `0xC5110002` | 32 B | ~1 /s |
| Feature vector | `0xC5110003` | 48 B | ~1 /s |
| Compressed | `0xC5110005` | varies | occasional |
| Feature state | `0xC5110006` | 60 B | ~1 /s |
| Sync | `0xC511A110` | varies | ~1.7 /s |

Rates vary with `--edge-tier`, motion, and radio conditions. `--edge-tier 0`
disables on‑device DSP entirely (raw passthrough only, no vitals) — the default
is tier 2, which is what you want.

Most health and presence cogs consume the **32‑byte vitals packet**
(`0xC5110002`), not the feature vector. A Seed forwards only the packet types a
given cog subscribes to, so seeing plenty of raw CSI in a packet capture does not
mean your cog is receiving anything.

##### Setting up a cog to consume the stream (Seed)

Flashing and provisioning the node is only half the job. The Seed drops CSI
frames unless a cog is installed **and** pointed at the ESP32 source.

```bash
SEED=http://<SEED_IP>

# 1. Install the cog
curl -X POST $SEED/api/v1/apps/install \
  -H 'Content-Type: application/json' -d '{"id":"health-monitor"}'

# 2. Point it at the ESP32 stream
curl -X POST $SEED/api/v1/apps/health-monitor/data-source \
  -H 'Content-Type: application/json' -d '{"source_id":"esp32-udp"}'

# 3. RESTART THE COG — required, see note below
curl -X POST $SEED/api/v1/apps/health-monitor/stop
curl -X POST $SEED/api/v1/apps/health-monitor/start
```

> **Step 3 is not optional.** Installing a cog starts it immediately, and
> changing the data source does **not** restart a running cog — it only takes
> effect the next time the cog launches. Until you restart it, the cog keeps
> running with its previous configuration and quietly serves demo data. Every
> call above returns `200 OK` either way, so there is no error to notice.
>
> A future release will restart the cog for you. Until then, always restart
> after changing a data source.

##### Verifying you have real data

```bash
curl $SEED/api/v1/apps/health-monitor/logs
```

Check the **`source`** field in the output — it is the only reliable indicator:

| `source` value | Meaning |
|----------------|---------|
| `auto:esp32-vitals` | Real device‑computed vitals |
| `auto:esp32-udp` | Real CSI features |
| `auto:seed-stream` | **Synthetic demo data** |

A healthy result looks like:

```json
{"breathing_bpm":7.7,"heart_rate_bpm":48.6,"source":"auto:esp32-vitals"}
```

The first reading after a restart may still say `auto:seed-stream` — that is the
startup probe firing before the first packet lands. From the second cycle on it
should be real.

Values that never change — a heart rate pinned at exactly `100.0`, breathing at
exactly `50.0` — are the synthetic feed, regardless of how healthy the
`overall_status` field looks.

##### Troubleshooting

**`cannot bind 0.0.0.0:5006 (Address already in use (os error 98))` in cog logs**

The cog is trying to bind the data port directly instead of using the relay's
fan‑out. Almost always this means the cog was not restarted after its data source
changed — do step 3 above. On a Seed, port 5006 belonging to
`cognitum-csi-relay` is correct and expected.

**Cog reports plausible‑looking but constant vitals**

Check `source` (above). If it reads `auto:seed-stream`, you are seeing demo data.

**Frames arrive at the Seed but the cog sees nothing**

Confirm the node is emitting the packet type your cog consumes, not just raw CSI.
Run this on the Seed for a minute:

```bash
sudo tcpdump -i wlan0 -nn 'udp port 5006' -c 300 | awk '{print $NF}' | sort | uniq -c
```

Expect many 276‑byte frames plus roughly one 32‑byte frame per second. If the
32‑byte frames are absent, check that `--edge-tier` is not `0`.

##### Which cogs use the CSI stream

The stream feeds any cog calling `cog_sensor_sources::fetch_sensors()`. Whether a
cog "uses ruview" is how it interprets the payload — for the feature packet
(`0xC5110003`) that is 8 little‑endian f32 features
(see `RUVIEW-CAPABILITY-MATRIX`). Documented integration:

- **Required (won't run without CSI):** `package-detect`, `parking-occupancy`, `ppe-compliance` (needs `ruview-densepose` upstream).
- **Dedicated CSI cogs:** `ruview-densepose` (CSI → 17‑keypoint skeleton), `health-monitor` (vitals/presence/apnea).
- **Optional (`--ruview-mode`):** `fall-detect`, `gunshot-detect`, `slip-fall-zone`, `smoke-fire`.
- **Not CSI (audio/other):** cough-detect, baby-cry, snore-monitor, glass-break, water-leak, frost-warning, beehive-monitor, predictive-maintenance.

The node is cog‑agnostic — capability is decided by which cog you deploy and where.

##### Known gaps

- **Changing a cog's data source does not restart the cog.** Until this is fixed
  you must stop and start it manually (step 3 above), or the cog silently keeps
  serving demo data while every API call reports success.
- **Cogs cannot yet consume the `0xC5110006` feature‑state packet.** The firmware
  emits it at ~1 Hz as its richest per‑node summary, but Seed‑side cogs currently
  ignore it. Use the vitals packet (`0xC5110002`) meanwhile.
- **Release asset names are inconsistent between tags** (`esp32-csi-node-s3-8mb.bin`
  vs `esp32-csi-node-v0.8.4-8mb.bin`, bundled zip vs loose files), and
  `SHA256SUMS.txt` is not published on every release.
- The V0 `/edge` "Download RuView firmware" link / registration default points at
  an old release below the CSI minimum. Pick the latest `v0.8.x-esp32` instead.
- The mapping between the V0 `/edge` PSK (device‑id‑bound, for
  `/api/v1/v0/swarm/esp32/*`) and `provision.py --seed-token` (a Seed pairing
  bearer token) is undocumented. See issue #30.

Source: cognitum-one/support `docs/esp32-onboarding.md` (lines 1–243).

### E.3 PR #66 (open, unmerged): the `presence` cog is retired — use `presence-field`

PR #66, "docs(esp32): 'presence' cog retired — use presence-field", was opened by `proffesor-for-testing` on 2026-07-30 and is still open and unmerged as of 2026-10-06 (gh check). It adds 8 lines to `docs/esp32-onboarding.md` and touches nothing else. Because it is unmerged, the text below is **not** in the published document.

PR description, verbatim:

```
Companion to cognitum-one/seed#287 (closes the docs work item of cognitum-one/seed#286).

Adds a retirement note to the ESP32 onboarding doc: the legacy `presence` cog never consumed ESP32 CSI (onboard-sensor demo, hardcoded threshold) and always reported `present:false` on real hardware. Points readers at `presence-field` with the working flow: data-source `esp32-udp` → stop/start → empty-room calibration (~120 s).

Merge together with seed#287 and cogs retirement PR so docs, firmware gate, and source stay in sync.

🤖 Generated with Ruflo & AQE
```

Diff, verbatim (inserted after "The node is cog‑agnostic — capability is decided by which cog you deploy and where." and before "## Known gaps"):

```diff
diff --git a/docs/esp32-onboarding.md b/docs/esp32-onboarding.md
index 876a489..6fdb1ec 100644
--- a/docs/esp32-onboarding.md
+++ b/docs/esp32-onboarding.md
@@ -225,6 +225,14 @@ cog "uses ruview" is how it interprets the payload — for the feature packet
 
 The node is cog‑agnostic — capability is decided by which cog you deploy and where.
 
+> **Retired: the `presence` cog.** Older docs and cached store pages referenced a
+> cog with id `presence`. It never consumed ESP32 CSI (it read the Seed's onboard
+> sensors) and always reported `present:false` on real hardware, so it has been
+> removed from the store; current firmware rejects installing it by id. Use
+> **`presence-field`** instead: install it, set its data source to `esp32-udp`,
+> stop/start it (see Known gaps below), then run its calibration with the room
+> empty (~120 s) before trusting its output.
+
 ## Known gaps
 
 - **Changing a cog's data source does not restart the cog.** Until this is fixed
```

What this tells a reader, and what it leaves open:

- Stated by the maintainer who wrote the PR: a cog with id `presence` existed in the store; it read "the Seed's onboard sensors", used a "hardcoded threshold", "never consumed ESP32 CSI" and "always reported `present:false` on real hardware".
- The PR says the cog "has been removed from the store; current firmware rejects installing it by id" and ties that to `cognitum-one/seed#287` (a "firmware gate") and a "cogs retirement PR", asking for all three to be merged together. Since the doc PR is still unmerged, the sources do not establish whether the firmware gate and store removal have actually shipped, or in which firmware version. On a seed running 0.22.5 the `presence` id may still be installable (firmware 0.22.5 predates the gate) — or may not, if the store entry is already gone. Unknown; see section I.
- The working flow it names is: install `presence-field` → data source `esp32-udp` → stop/start → calibration with the room empty for about 120 s.
- The published document's cog list (E.2, "Which cogs use the CSI stream") does not mention either `presence` or `presence-field`. `presence-field` is otherwise attested in release seed-v0.23.0 (a live-store cog) and in issue #67.

Source: cognitum-one/support PR #66 (`_api/support-pr-66.json`, `_api/support-pr-66.diff`); gh check 2026-10-06.

### E.4 `presence-field` in practice: what issue #67 shows

Issue #67 ("[BUG] Callibration cog issue", reporter `danunafig`, opened 2026-08-05, open, **no maintainer reply** as of 2026-10-06) is the only report in the tracker of someone running the presence path end to end. It is an unverified user report, but it is the only source for the calibration endpoint, the baseline file and the output format. Setup: Seed firmware 0.24.1, ESP32 firmware 0.8.4, cog `presence-field`, one node (`node2`).

The reporter confirmed UDP from the ESP32 reaching the Seed on port 5006:

```
192.168.4.43:63603 > 192.168.4.1:5006
```

(`192.168.4.1` is the Seed's Setup-AP address according to releases v0.22.4/v0.22.5, so in this report the ESP32 appears to have been associated to the Seed's own AP network; the reporter does not describe the topology.)

Reset and calibrate, verbatim:

```
sudo rm -f /var/lib/cognitum/apps/presence-field/baseline.json
```

```
POST /api/v1/apps/presence-field/calibrate
Content-Type: application/json

{"secs": 120}
```

Cog log lines (from `"errors"` in the cog's log output, i.e. its stderr):

```
[presence-field] starting bind=127.0.0.1:5259 modes=8 thresh=4x hold=5s
[presence-field] CALIBRATING 120s — LEAVE THE ROOM (learning empty baseline)…
[presence-field] node2: 3638 frames, empty_floor=13.058
[presence-field] ⚠ node2: empty baseline shows a respiration band (7 bpm, snr 9.7) — the room may NOT have been empty. RE-CALIBRATE with the room truly clear or detection will be degraded.
[presence-field] baseline saved -> /var/lib/cognitum/apps/presence-field/baseline.json (1 nodes)
[presence-field] running: 1 calibrated node(s)
```

Output record shape (one JSON object per second in `"output"`):

```json
{
  "breathing_advisory": true,
  "breathing_bpm": 14.1,
  "breathing_snr": 5.8,
  "method": "none",
  "nodes": 1,
  "nodes_over_thresh": 0,
  "per_node_ratio": {
    "node2": 0.4
  },
  "presence_detected": false,
  "quorum": 1,
  "score": 0.4,
  "threshold": 4.0
}
```

(The raw log records also carry a `timestamp` field, e.g. `"timestamp":1785590424`.)

The log endpoint returns an object of the form `{"errors":[...], "id":"presence-field", "output":[...]}`.

What can be read off this, without going beyond the report:

- `presence-field` binds a loopback port (`127.0.0.1:5259`), consistent with the relay fan-out model in E.2, and logs its parameters as `modes=8 thresh=4x hold=5s`.
- 3638 frames in 120 s is about 30 frames/s, in line with the document's "~34 /s" raw-CSI rate.
- Detection is a ratio against the calibrated empty-room floor: `per_node_ratio` 0.4–0.5 against `threshold` 4.0, with `quorum` 1 and `nodes_over_thresh` 0.
- **The reported problem is unresolved:** with the reporter back in the room the score stayed at 0.4–0.5 (threshold 4.0) and `presence_detected` stayed `false`, even though the cog showed `breathing_bpm` ~14 and `breathing_advisory: true`. Calibration had also warned about a respiration band (7 bpm, snr 9.7) in a room the reporter says was empty for the whole 120 s. The reporter's five questions (why calibration sees a respiration band in an empty room; whether that contaminates the baseline; whether threshold 4.0 is right for a single node; whether a breathing advisory should imply presence; what else to try) have no answer in the tracker.

Source: cognitum-one/support issue #67.

### E.5 Other statements about the ESP32/CSI path scattered through issues

These fill in the history and explain why older write-ups disagree with E.2.

**Timeline of the Seed-side ESP32 path (maintainer statements unless marked):**

| Date | Statement | Source |
|---|---|---|
| 2026-05-01 | Gold image v0.21.11 lists "ESP32 setup wizard rework + autonomous bridge on the seed itself (ADR-069)" | release v0.21.11 |
| 2026-05-18 | 0.22.7 adds a `/framework` ESP32 card and `/api/v1/firmware/esp32` | release seed-v0.22.7 |
| 2026-05-25 | Reporter on 0.22.7 describes "ESP32 CSI ingest (`POST /api/v1/store/ingest`)" and a "CSI bridge / all UDP ingestion", with cogs `health-monitor`, `ruview-densepose`, `neural-trader` fetching "the sensor stream" over the HTTP API | issue #16 (reporter) |
| 2026-05-31 | Reporter on Seed 0.22.7: "ESP32 sensors pair to the Seed ... as generic bearer 'paired clients' (e.g. esp32-node-1/2 under /api/v1/pair/clients); the Seed exposes no CSI/sensor node listing (/api/v1/{rvcsi,csi,sensors,edge}/nodes all 404)" | issue #38 (reporter) |
| 2026-06-07 | "The intended **ESP32** path is ... ESP32 → UDP → CSI cogs (`esp32-udp` ingest) — which was *also* dead by default because the feature was compiled out of cog builds. The fix for that is already open: cognitum-one/cogs#25 (`default = ["esp32-udp"]`)." | issue #38 (maintainer) |
| 2026-06-11 | Live `GET /api/v1/sensor/stream` on a seed "returns samples with `"sensor":"synthetic"` (and `"quality_label":"good"`), so synthetic CSI is being served as if it were real sensing" | issue #46 (maintainer) |
| 2026-06-24 | On a V0 v0.12.3 appliance, four ESP32-S3 nodes show `streaming` in `/api/v1/v0/data-sources` "plus a seed-CSI source online" | issue #38 (maintainer) |
| 2026-07-27 | Document rewritten: port 5006, `cognitum-csi-relay`, mandatory restart, `source` field | PR #65 |
| 2026-08-13 | 0.24.3 hardens "CSI accepted-packet state" and publishes `cognitum-csi-relay-v0.24.3-arm` | release seed-v0.24.3 |

Consequences for a seed on 0.22.5: in the 0.22.x era the Seed-side path was different from E.2 (HTTP ingest with a paired bearer token, and a `sensor/stream` endpoint that served synthetic samples), and the UDP `esp32-udp` ingest in cogs "was compiled out of cog builds" until `cogs#25`. No source states which agent version introduced `cognitum-csi-relay`, the port-5006 listener, the `/api/v1/apps/<id>/data-source` endpoint or `/api/v1/apps/<id>/calibrate`. They are attested only from late July 2026 onward.

**ESP32 firmware version guidance over time.** The `/edge` page of the V0 linked `v0.6.0-esp32`, below the `v0.6.3-esp32` CSI minimum (issue #30, confirmed). The Seed's on-device USB content was bumped to link v0.7.0 (issue #43, 2026-06-08). The V0 flash wizard later "only offers firmware ≥ v0.6.3 and defaults to v0.8.1" (issue #30, 2026-06-24). The current document says "Use the latest `v0.8.x-esp32` release" and measured on v0.8.4; issue #67's reporter used 0.8.4.

**`provision.py` flags.** Issue #30 (reporter, corrected in a follow-up comment, then confirmed by maintainer): the tool accepts `--seed-url`, `--seed-token` ("Seed Bearer token (from pairing)"), `--zone`, `--swarm-hb`, `--swarm-ingest` although the RuView README "shows only `--ssid/--password/--target-ip`". The mapping between a V0 `/edge` PSK and `--seed-token` is still undocumented (last bullet of E.2's Known gaps).

**ESP32 radio safety.** A maintainer notes "ADR-239 explicitly cleared the ESP32 path — its 20 dBm / 2.4 GHz ceiling has no 31 dBm collapse mode" (issue #57); the 31 dBm incident concerned Pi 5 nexmon capture nodes, not ESP32 nodes.

**V0-side relay (not the Seed).** Issue #45: on the V0, the aggregator's `:5008` listener "is **discovery-only** (validates ADR-069 magic, no forwarding ...); the data port is `:5006`", and the V0 relay originally ignored `/etc/ruview/csi-relay-routes.json`; fixed in V0 v0.12.x (routes file read with 10 s hot-reload, fan-out per learned source IP). This is the V0's `cognitum-relay`/`csi-relay`, and it is unclear from the sources how it relates to the Seed's `cognitum-csi-relay`. Note the tension with E.2's port table, which lists 5008 as the "V0 appliance RVF aggregator" consumer port (section H).

Source: cognitum-one/support issues #16, #30, #38, #43, #45, #46, #57, #67; releases v0.21.11, seed-v0.22.7, seed-v0.24.3; PR #65 metadata.

## F. Issue tracker

### F.1 All issues

65 issue threads were downloaded (numbers 1–71; the missing numbers are pull requests or do not exist, see section I). "Opened" is the creation date; closed issues show their closing date. Labels are as set on GitHub; "—" means none. Roughly half of the issues concern the V0 Hub (Pi 5) rather than the Seed; the gist says so.

| # | State | Labels | Opened | Title | Gist |
|---|---|---|---|---|---|
| #1 | closed 2026-06-24 | — | 2026-04-20 | v0.10.11 mesh peer-fetch parser fails on responses > ~3.7 KB (fixed buffer) | Seed v0.10.11 mesh peer list truncated by a 4 KB read buffer; fixed in later firmware |
| #2 | open | — | 2026-04-20 | Native Raspberry Pi 5 (aarch64) support — published binary or source access | Request for an aarch64 (Pi 5) agent build or source access; maintainer confirms armhf only |
| #3 | closed 2026-04-30 | enhancement | 2026-04-27 | [FEATURE] | Orders page sorting/search only covered the current page (management dashboard); fixed |
| #5 | closed 2026-05-12 | bug | 2026-05-04 | [BUG] FULFILLMENT SHIPSTATION LINK | Body is "DISREGARD" |
| #6 | closed 2026-06-24 | enhancement | 2026-05-04 | [FEATURE] #4 view of Orders by Region on the Dashboard | Dashboard feature request (orders by region); moved to the management repo |
| #7 | closed 2026-05-19 | bug | 2026-05-04 | [BUG] Download Button on https://cognitum.one/os broken | Download button on cognitum.one/os pointed at the private ruvnet/optimizer repo; fixed |
| #8 | closed 2026-05-07 | enhancement | 2026-05-05 | [FEATURE] #5 (Operations Tab on Management Portal) | Management portal product-line/BOM editing bugs; fixed |
| #9 | closed 2026-05-12 | enhancement | 2026-05-05 | [FEATURE] #6 (Online Ordering Page) | Order form must collect business/VAT/billing fields; shipped |
| #10 | closed 2026-05-06 | bug | 2026-05-05 | [BUG] Seed MCP transport sends X-MCP-Session, MCP spec requires Mcp-Session-Id (breaks spec clients) | MCP session id sent as `X-MCP-Session` instead of `Mcp-Session-Id`; fixed in 0.21.12 |
| #11 | closed 2026-05-12 | bug | 2026-05-06 | [BUG] MCP initialize and tools/list responses contain non-standard schema fields that break standard MCP clients | MCP `initialize`/`tools/list` carried non-standard fields that broke Claude clients; fixed in 0.22.2 for legacy clients |
| #12 | closed 2026-05-12 | bug | 2026-05-06 | [BUG] Documented @cognitum/cog-dev npm package is not published on the public registry | Guide told users to run a non-existent npm package `@cognitum/cog-dev`; docs fixed in 0.22.2 |
| #13 | closed 2026-05-12 | bug | 2026-05-06 | [BUG] POST /api/v1/store/truncate-confirm returns EPERM when called against a real corrupted store | `POST /api/v1/store/truncate-confirm` returned EPERM on a corrupted store; fixed in 0.22.2 |
| #14 | closed 2026-05-12 | bug | 2026-05-06 | [BUG] First-boot HTTPS guide URL is unreachable; documentation should lead with the HTTP URL | First-boot HTTPS (8443) guide URL unreachable; HTTP (80) is the correct first URL |
| #16 | open | — | 2026-05-25 | cognitum-agent (fw 0.22.7) main thread pegs ~95-98% CPU and starves the HTTP API — persists across reboot, independent of cogs / mesh / bridge | Agent 0.22.7 pegs one CPU core and the API returns 503 busy on a seed with a large store after CSI ingestion; unresolved |
| #17 | open | — | 2026-05-25 | Chain continuity: no key migration or signing authority transfer between devices | No witness-chain continuity when a Seed is replaced; acknowledged design gap |
| #18 | open | — | 2026-05-25 | Storage health telemetry: no SD card wear monitoring or MTBF indicators | No SD-card wear/health telemetry; acknowledged |
| #19 | open | kind/bug, product/seed | 2026-05-29 | MCP server initialize response: tasks capability uses boolean values — rejected by Copilot CLI v1.0.55+ Zod schema | MCP `tasks` capability uses booleans; strict clients fail; still present in 0.24.3 plus a second `taskSupport` defect |
| #20 | closed 2026-06-24 | kind/bug, product/hub, risk/critical | 2026-05-30 | [BUG] V0 appliance pair endpoint discards seed token (expects `bearer_token`, seed returns `token`) → seeds never pair | V0 pairing discarded the seed's `token` field (expected `bearer_token`); fixed in V0 v0.12.x |
| #21 | open | kind/bug, product/seed, layer/sync | 2026-05-30 | [BUG] LAN-direct vector sync never propagates: total_vectors_received stays 0 across paired, registered, same-LAN seeds | LAN-direct vector sync between seeds never delivers data; confirmed, unresolved |
| #22 | open | kind/bug, product/hub | 2026-05-30 | [BUG] V0 fleet registry status field is stale/inaccurate — reports live, mesh-Registered seeds as offline/degraded | V0 fleet registry shows live seeds as offline (stale `last_seen`); confirmed |
| #23 | open | kind/bug, product/hub | 2026-05-30 | [BUG] V0 mDNS seed discovery misses same-LAN seeds (only finds Tailscale nodes) | V0 discovery filtered out same-LAN mDNS seeds; confirmed (V0-side) |
| #24 | open | kind/bug, product/seed | 2026-05-30 | [BUG] OTA can drop WiFi → seed falls to Setup-AP and stops serving USB-gadget DHCP, blocking USB recovery | OTA from 0.22.5 can drop WiFi to Setup-AP and leave USB DHCP firewalled; workaround static 169.254.42.2/16 |
| #25 | open | kind/bug, product/seed, layer/trust | 2026-05-30 | [BUG] DELETE /api/v1/pair/{client_name} ignores the path arg (self-unpairs bearer holder) + misleading echo; no API to remove another client | `DELETE /api/v1/pair/{client_name}` unpairs the caller, not the named client; no API to revoke others |
| #26 | open | kind/bug, product/seed | 2026-05-30 | [BUG] Seed (fw 0.22.7) inconsistently rejects a valid LAN bearer token on WiFi-gated endpoints (401 'Bearer token required for WiFi access') | Valid bearer token rejected over LAN with 401 after a per-IP auth-failure lockout (5 min) |
| #27 | open | kind/bug, product/seed, layer/silicon | 2026-05-30 | [BUG] USB-gadget link unstable (NETDEV WATCHDOG / descriptor read error -110) — suspected when seed is simultaneously PoE-powered | USB gadget link drops with error -110, suspected when Seed is also PoE-powered; guidance: remove PoE |
| #28 | open | kind/bug, product/mesh | 2026-05-30 | [BUG] POST /api/v1/mesh/send returns 'peer not found' for own registered seeds; no API to force control-plane peer-slice routing | `POST /api/v1/mesh/send` says peer not found for own seeds (20-peer slice with no owner affinity) |
| #29 | open | — | 2026-05-30 | Access request: triage permission for @markt-heximal (extensive Seed/V0 testing) | Reporter requests triage permission on the repo |
| #30 | open | kind/bug, product/esp32 | 2026-05-30 | [BUG] ESP32 onboarding gaps in /edge: links firmware below CSI minimum, PSK flow doesn't connect to RuView firmware, no docs | V0 `/edge` linked ESP32 firmware below the CSI minimum (v0.6.3); PSK vs `--seed-token` undocumented; led to the ESP32 doc |
| #32 | closed 2026-06-24 | — | 2026-05-31 | [BUG] V0 cog deploy/list decode error: expects cog_id, seed agent returns id → deploys marked failed & cogs invisible | V0 cog deploy expected `cog_id`, seed returns `id`; fixed in V0 |
| #33 | closed 2026-06-24 | — | 2026-05-31 | [BUG] cog-gateway caches Tailscale identity at startup → node registers with tailscale_ip 'unknown' / hostname URL until manual restart | V0 cog-gateway cached Tailscale identity at startup; fixed in V0 v0.12.x |
| #34 | closed 2026-06-24 | — | 2026-05-31 | [BUG] Cluster member name derived from OS hostname, not Tailscale name; no COGNITUM_SELF_NAME override → name/URL mismatch | V0 cluster member name taken from OS hostname; `COGNITUM_SELF_NAME` added |
| #35 | closed 2026-06-24 | — | 2026-05-31 | [BUG] No way to leave/correct a follower's cluster registration (re-join 409s, heartbeat doesn't refresh, no /cluster/leave) — requires hand-editing appliance.json | No obvious way to leave a V0 cluster; `DELETE /api/v1/v0/cluster` exists; fixed/documented |
| #36 | closed 2026-06-24 | — | 2026-05-31 | [BUG] POST /cluster/join returns generic 'invalid join token' — doesn't surface expired/already-used reason; invite single-use semantics undocumented | V0 `/cluster/join` returned a generic error; now returns the reason |
| #37 | closed 2026-06-24 | — | 2026-05-31 | [BUG] 'Add appliance / generate invite' flow is undiscoverable in the V0 UI (leader-only /cluster section, no Cluster nav) | V0 "add appliance" invite flow hard to find; UI consolidated |
| #38 | open | — | 2026-05-31 | [BUG] V0 cannot surface ESP32/CSI sensors: rvcsi correlator/registry undeployed AND undeployable (no cog-rvcsi-correlator in catalog, OTA host unreachable) | V0 could not surface ESP32/CSI sensors; maintainer: ESP32 UDP ingest was compiled out of cog builds; ESP32 part since working on V0 v0.12.3 |
| #39 | closed 2026-06-24 | — | 2026-06-03 | Cluster deploy fan-out fails 'error=unauthorized'; followers return 401 on cluster reads | V0 cluster fan-out failed `error=unauthorized` on followers; fixed in V0 v0.12.x |
| #40 | closed 2026-06-24 | — | 2026-06-03 | Per-cog log endpoints inconsistent; /logs service allow-list omits CSI/cog services | V0 per-cog log endpoints inconsistent, CSI services missing from log allow-list; fixed |
| #41 | open | — | 2026-06-03 | ruview-mcp-brain-mini (:9876) is a hard dependency but not packaged/installed — densepose & occupancy-zones cogs crash-loop | V0 `ruview-mcp-brain-mini` (:9876) dependency not packaged; densepose/occupancy cogs crash-looped; partly addressed |
| #42 | closed 2026-06-24 | — | 2026-06-03 | /cluster/csi-services lists 6 services 'not running' with no installed units or API to start them | V0 `/cluster/csi-services` listed services that do not exist; fixed |
| #43 | open | documentation | 2026-06-05 | [DOCS] README.txt URL https://github.com/ruvnet/optimizer should be https://github.com/cognitum-one/cogs | On-device USB `README.txt` links to the dead `ruvnet/optimizer`; fix PR opened |
| #44 | open | — | 2026-06-07 | cognitum-agent 0.22.7: mesh threads panic every boot; mesh receive path dead; binary attestation 'unknown' | Agent 0.22.7 mesh thread panic (fixed 0.22.8) and seeds offline in V0 due to NAT-traversal failure (open); attestation warning is cosmetic |
| #45 | closed 2026-06-24 | — | 2026-06-07 | ESP32 CSI relay (csi-relay-routes.json) never matches live traffic: route src port vs ephemeral UDP source | V0 ESP32 CSI relay ignored its routes file; port 5008 is discovery-only on the V0; fixed in V0 v0.12.x |
| #46 | closed 2026-06-24 | — | 2026-06-07 | cognitum-csi-capture unit ships with --simulate (synthetic CSI) by default | V0 CSI capture unit shipped with `--simulate`; Seed `/api/v1/sensor/stream` returns synthetic samples; V0 unit fixed |
| #47 | open | — | 2026-06-07 | Website is client-side-rendered (SPA) — content unavailable without JS; recommend rebuilding with Astro | cognitum.one is a client-rendered SPA and returns 403 to non-browser clients |
| #48 | open | — | 2026-06-08 | Developer DX: no documented way for a Seed owner to install their own cog | No documented way for an owner to install their own cog; registry-only install confirmed |
| #49 | open | — | 2026-06-08 | Allow owner-consented direct/LAN binding for cogs (ADR-095 loopback-only has no opt-out) | Cogs binding non-loopback addresses are killed (ADR-095); no opt-out |
| #50 | open | — | 2026-06-08 | Interactive cogs need higher throughput: proxy rate limit, no streaming, no WebSocket | Cog proxy: hardcoded rate limits (2/s unpaired, 20/s paired), no streaming, no WebSocket |
| #51 | open | — | 2026-06-08 | Bug: TLS proxy corrupts chunked (Transfer-Encoding) responses from cogs | TLS (:8443) cog proxy corrupts chunked responses |
| #52 | open | — | 2026-06-08 | Cog supervision: crashed cog not auto-restarted, left as a zombie | Crashed cog left as a zombie and not restarted; API returns busy |
| #53 | open | — | 2026-06-08 | Document device shell access in the dev portal; shared default SSH password is a security risk | Shared default SSH password with passwordless sudo on every Seed; confirmed, unresolved |
| #54 | open | — | 2026-06-09 | [BUG] Cog supervision: a wedged-but-alive cog (work loop stalled, HTTP still 200 / health green) is never detected or restarted | Cog whose work loop stalls but still answers HTTP is never detected; agent only checks PID |
| #55 | closed 2026-06-24 | — | 2026-06-11 | [BUG] OTA self-update silently 401s fleet-wide: cognitum-self-update.service sends no auth header while COGNITUM_REQUIRE_AUTH=true | V0 self-update service sent no auth header and silently 401'd; fixed in V0 v0.12.x |
| #56 | open | — | 2026-06-11 | [BUG/RFE] pairing_token silently rotates on re-clone with no way for a trusted proxy to rediscover it (identity endpoint exposes no token/fingerprint) | V0 `pairing_token` rotates on re-clone with no way to detect it |
| #57 | open | — | 2026-06-11 | [BUG] Safety: cog-rvcsi-pi.service starts CSI capture without the ADR-240 TX-power cap → wlan0 boots at 31 dBm | V0 Pi 5 CSI capture started at 31 dBm without the TX-power cap; `iw` cap fails on real hardware; open |
| #58 | open | — | 2026-06-11 | [BUG] cognitum-hailo-worker.service hardcodes /dev/hailo0 + RUVECTOR_HAILO_CHIP=Hailo-8 → embedding worker never starts on Hailo-10H | V0 Hailo worker unit hardcodes Hailo-8 device node; fails silently on Hailo-10H |
| #59 | closed 2026-06-11 | — | 2026-06-11 | [BUG] cognitum-agent mesh-bridge thread panic (mesh/mod.rs:353) + 'binary attestation UNKNOWN' → healthy seeds report offline in V0 rollup | Duplicate of #44 (mesh-bridge panic, attestation warning) |
| #60 | open | — | 2026-06-11 | Cognitum Seed ships 32-bit Raspberry Pi OS — is 64-bit (aarch64) supported/recommended? | Seed runs 32-bit Raspberry Pi OS; 64-bit is unvalidated; roadmap item |
| #61 | open | bug, kind/bug | 2026-06-12 | [BUG]  /api/v1/wifi/status - reports setup-AP gateway as ip_address instead of configured WiFi IP | `/api/v1/wifi/status` reports the Setup-AP address 192.168.4.1/24 instead of the real WiFi IP (0.22.8) |
| #62 | open | bug, kind/bug | 2026-06-12 | [BUG] network.internet reports false while mesh is Registered and actively sending traffic | `network.internet` false negative (single ICMP ping to 8.8.8.8); use `/api/v1/network/internet-check` |
| #63 | open | — | 2026-06-15 | [RFE] Pluggable signed cog stores + managed-mode policy (self-hosted & enterprise) | RFE: pluggable signed cog stores and managed-mode policy |
| #64 | closed 2026-06-24 | — | 2026-06-19 | [BUG] Self-update stable manifest frozen at v0.10.5 — GitHub releases reached v0.12.1 but no manifest was promoted (whole fleet stuck 3 releases behind) | V0 stable OTA manifest frozen at v0.10.5; fixed server-side |
| #67 | open | bug, kind/bug | 2026-08-05 | [BUG] Callibration cog issue | `presence-field` on 0.24.1 calibrates but never reports presence (score 0.4 vs threshold 4.0); no maintainer reply |
| #68 | open | — | 2026-08-19 | ruvector-memopt-macos is missing from Releases — macOS install steps on /os are broken | macOS desktop binary `ruvector-memopt-macos` advertised on cognitum.one/os is not in Releases; no reply |
| #70 | open | — | 2026-10-04 | bbjm | Junk (title "bbjm", body is a whois URL) |
| #71 | open | — | 2026-10-04 | hhb | Junk (title "hhb", body is an upload-error placeholder) |

Source: cognitum-one/support issues #1–#71 (65 threads); state, labels and dates as downloaded 2026-10-06.

Reading the write-ups below: "Reporter" statements are unverified. "Maintainer" statements are from `proffesor-for-testing` or `ruvnet` (see the note at the top of section A). "Tracked as `cognitum-one/seed#N`" and similar point into private repositories; the fix status given is whatever the last maintainer comment in the thread says. A closed support issue means the maintainer considered it handled, not that the fix was independently verified.

### F.2 Setup, first boot and USB networking

#### Issue #14 — First-boot HTTPS guide URL is unreachable; lead with HTTP (closed)

- **Reporter** (`mondweep`, firmware v0.21.11/0.21.12, macOS): "A first-time user follows printed/stickered guidance pointing at https://<seed-ip>:8443/guide and gets a connection failure. The seed's HTTPS endpoint (port 8443) is only active after WiFi setup → cert auto-provision (~2 min) → seed reboot. On first boot, only HTTP (port 80) is up, so http://<seed-ip>/guide works but https://<seed-ip>:8443/guide does not."
- **Maintainer** (`ruvnet`): "agreed on every point." The bundled `guide.html` "already leads with `http://169.254.42.1/guide`"; the stickers and `seed.cognitum.one` copy are tracked outside the seed repo.
- **Maintainer** (`proffesor-for-testing`, on v0.22.2):

```
$ curl -sk -I http://<seed-ip>/guide        # → 200 OK (immediate, before cert auto-provision)
$ curl -sk -I https://<seed-ip>:8443/guide  # → 200 OK after WiFi-setup → cert provision → reboot (~2 min)
```

- **Resolution:** closed for the seed repo side on 2026-05-12; external materials (website, stickers) were left to marketing with no later update in the thread.

Source: cognitum-one/support issue #14.

#### Issue #24 — OTA can drop WiFi → Setup-AP, and USB-gadget DHCP stops serving (open)

- **Affected:** seed firmware 0.22.5 during OTA to 0.22.7; Linux host. Labels `kind/bug`, `product/seed`.
- **Symptoms (reporter `markt-heximal`):** after `POST /api/v1/ota/check-now` on a freshly paired seed, intermittently "the agent restart drops WiFi, fails to reconnect, and the seed falls to its `Cognitum-Setup-<LAST4>` AP; OTA does not apply." LAN IP dead, gone from mDNS. After replugging USB the host `enx*` interface is up but never receives `169.254.42.2`.
- **Root cause (maintainer, correcting the reporter's theory):** "The USB-gadget DHCP isn't disabled by Setup-AP mode (the two `dnsmasq` instances are independent). The real cause: the OTA `systemctl restart cognitum-agent` re-runs `setup-network.sh`, which flushes the iptables rules and re-adds a trailing `DROP` on `usb0` whose allow-list **omits UDP/67** — and the rule that re-opens DHCP is only re-inserted by the *separate* gadget-dhcp service's pre-script, which doesn't re-run on an agent-only restart."
- **Workaround (reporter; maintainer: "your manual self-assign is the correct workaround"):**

```
$ sudo ip addr add 169.254.42.2/16 dev enx<mac>
$ curl --interface enx<mac> -ksS https://169.254.42.1:8443/api/v1/identity   # seed answers; paired:true survives
```

  then re-push WiFi over USB and trigger the OTA over USB.
- **Status:** open; "Tracking as a follow-up under **cognitum-one/seed#149** (add UDP/67 to the allow-list / re-assert the rule on agent restart). We also noted the separate 'no WiFi-reconnect supervision after restart' half." The v0.22.4 release notes already list as carried-forward work: "fold `usb0` UDP/67 + TCP/22 firewall allow into `setup-network.sh`". No later release note claims it done.

Source: cognitum-one/support issue #24; release v0.22.4.

#### Issue #27 — USB-gadget link unstable (NETDEV WATCHDOG / error -110), suspected with PoE power (open)

- **Affected:** seed firmware 0.22.7, Linux host. Labels `kind/bug`, `product/seed`, `layer/silicon`.
- **Symptoms (reporter):**

```
usb 3-1: New USB device found, idVendor=1d6b, idProduct=0104
usb 3-1: Product: Cognitum Seed  Manufacturer: RuVector  SerialNumber: <device_id>
cdc_ncm 3-1:1.1 enx26a907465831: renamed from usb0
rndis_host 3-1:1.3 enxae9fd4dd728c: renamed from usb1
cdc_ncm 3-1:1.1 enx26a907465831: NETDEV WATCHDOG: CPU: 2: transmit queue 0 timed out 5001 ms
cdc_ncm 3-1:1.1 ...: unregister 'cdc_ncm'
rndis_host 3-1:1.3 ...: unregister 'rndis_host'
usb 3-1: reset high-speed USB device number 26 using xhci-hcd
usb 3-1: device descriptor read/64, error -110
```

- **Suspected cause (reporter, "not conclusively proven"):** the seed "being **simultaneously powered via its PoE ethernet port and connected to the host over USB**"; under-voltage ruled out with `vcgencmd get_throttled` = `0x0`.
- **Maintainer:** it "is a host/kernel/**electrical**-layer event ... not something we can confirm or fix from firmware source". Operator guidance: "remove PoE before USB recovery". Firmware hardening tracked as `cognitum-one/seed#147`: "(1) ship a **single-function NCM** gadget instead of the current `mass_storage`+`rndis`+`ncm` composite ... (2) commit + harden the `usb-keepalive`/`usb-watchdog` units — they're referenced in our docs and depended on by gadget-dhcp, but the unit bodies aren't actually in the repo, so the UDC-rebind auto-recovery that would recover from your `-110` doesn't really exist yet."
- **Status:** open. (seed-v0.22.17's notes later list "gadget/usb-keepalive/usb-watchdog/auto-cert" among helper units the agent deploys, without referencing this issue.)

Source: cognitum-one/support issue #27; release seed-v0.22.17.

#### Issue #43 — On-device `README.txt` links to `ruvnet/optimizer` (open, documentation)

Reporter mounted the Seed's USB drive (`E:` on Windows) and found a stale link. Maintainer: "the USB drive content is baked into the firmware image — it only refreshes on reflash, so older Seeds carry older links"; fix PR `cognitum-one/seed#178` replaces all stale `ruvnet/*` URLs, points the README SUPPORT section at `cognitum-one/support`, and bumps the "ESP32 firmware link ... to v0.7.0 (`ruvnet/RuView` — public, still canonical)". seed-v0.22.20 later made the README/STATUS generator an OTA-delivered script (`update-gadget-docs.sh`), which is the first mechanism that refreshes this content without a reflash.

Source: cognitum-one/support issue #43; release seed-v0.22.20.

### F.3 Pairing and auth tokens

Pairing in one paragraph, assembled from the sources: open a 30-second pairing window with `POST /api/v1/pair/window`, then `POST /api/v1/pair {"client_name":"…"}` returns a bearer token (release v0.21.11). The pair response has the shape `{"client_name":"...","device_id":"<device_id>","paired":true,"token":"<...>"}` (issue #20). The window can only be opened "from localhost, USB, Setup WiFi AP, or with a valid Bearer token" (release seed-v0.22.18). Clients are stored in `/var/lib/cognitum/clients.json` (on-disk field `name`), listed by `GET /api/v1/pair/clients`, with a 16-client cap (issue #25). `GET /api/v1/identity` and `GET /api/v1/pair/status` are unauthenticated (release seed-v0.22.6). Tokens are sent as `Authorization: Bearer <token>`.

#### Issue #20 — V0 pair endpoint expects `bearer_token`, seed returns `token` (closed)

- **Affected:** V0 appliance 0.6.0 with seed firmware 0.22.7. Labels `kind/bug`, `product/hub`, `risk/critical`.
- **Symptom:** `POST /api/v1/fleet/seeds/{device_id}/pair` on the V0 (port 9000) returns

```
{"detail":"response decode error: missing field `bearer_token` at line 1 column 163: body={\"client_name\":\"cognitum-v0-fleet-registry\",\"device_id\":\"<device_id>\",\"paired\":true,\"token\":\"<REDACTED>\"}","error":"seed_unavailable"}
```

- **Side effect:** every failed attempt leaves an orphan `cognitum-v0-fleet-registry` client in the seed's `/var/lib/cognitum/clients.json`.
- **Reproduction detail worth keeping:** the reporter opens the seed's pair window from the seed's own localhost: `ssh genesis@<seed> 'curl -ksS -X POST https://127.0.0.1:8443/api/v1/pair/window'`.
- **Maintainer:** confirmed blocker; a unit test "asserted the *wrong* field name". Fixed with `serde(alias = "token")` (`cognitum-one/v0-appliance#95`/`#98`), "shipped in the v0.12.x line". Closed 2026-06-24.

Source: cognitum-one/support issue #20.

#### Issue #25 — `DELETE /api/v1/pair/{client_name}` ignores the path and unpairs the caller (open)

- **Affected:** seed firmware 0.22.7. Labels `kind/bug`, `product/seed`, `layer/trust`.
- **Symptom (reporter):**

```
$ curl -ksS -X DELETE -H "Authorization: Bearer <MY_TOKEN>" \
    https://<seed>:8443/api/v1/pair/setup-wizard
{"client_name":"setup-wizard","unpaired":true}     # misleading
$ curl -ksS -H "Authorization: Bearer <MY_TOKEN>" https://<seed>:8443/api/v1/pair/clients
401  # my token was the one revoked; setup-wizard remains
```

- **Maintainer:** confirmed. The path argument is used "only for the log line and the response echo; the actual deletion targets the holder of the bearer token used for the request (deliberate self-unpair-only, per an ADR-048 comment)". "There is indeed no supported API to revoke another client". Mentions "the 16-client cap".
- **Workaround (reporter):** edit `/var/lib/cognitum/clients.json` over SSH ("the on-disk field is `name`, not `client_name`") or do a full re-pair wipe.
- **Status:** open, tracked as `cognitum-one/seed#176`. Related: seed-v0.22.18 stops the setup wizard from creating the orphan `setup-wizard` client in the first place.

Source: cognitum-one/support issue #25; release seed-v0.22.18.

#### Issue #26 — Valid LAN bearer token rejected: `Bearer token required for WiFi access` (open)

- **Affected:** seed firmware 0.22.7 on some units; reporter adds "On fw 0.22.5 this affected `POST /ota/check-now` and `GET /mesh/status` broadly (LAN rejected, USB/localhost accepted)". Labels `kind/bug`, `product/seed`.
- **Symptom:**

```
$ curl -ksS -H "Authorization: Bearer <tok>" https://<seed-lan-ip>:8443/api/v1/mesh/status
{"error":"Bearer token required for WiFi access. Pair via USB first."}   # 401, LAN
$ ssh genesis@<seed> 'curl -ksS -H "Authorization: Bearer <tok>" https://127.0.0.1:8443/api/v1/mesh/status'
{"registration":"Registered", ...}   # 200, localhost — same token
```

- **Root cause (maintainer):** "our per-IP **auth-failure lockout**: 3 failed privileged hits block the *source IP* for 5 minutes, and once blocked the dispatcher short-circuits with a 4xx **before** it ever evaluates your token". Localhost always works because "127.* is exempt from both the limiter and the WiFi gate". Planned: case-insensitive bearer scheme parsing and distinguishing "no token" from "bad token" in the 401.
- **Practical reading:** if a LAN client gets this 401 with a token known to be good, stop sending requests from that IP for five minutes, or use USB / the seed's localhost. Three failed privileged requests from one IP are enough to trigger it.
- **Status:** open, tracked under `cognitum-one/seed#20` ("its F-12"). The maintainer asked for the exact `Authorization` header to rule out a `bearer` vs `Bearer` casing issue; no reply in the thread.

Source: cognitum-one/support issue #26.

#### Issue #56 — V0 `pairing_token` silently rotates on re-clone (open; V0 only)

V0 appliance: after re-provisioning, the appliance's bearer (`pairing_token` in `/var/lib/cognitum-fleet/appliance.json`) changes and `/api/v1/v0/identity` exposes no fingerprint to detect it. Maintainer confirmed; cheapest fix is a `pairing_token_sha8` field; tracked as `cognitum-one/v0-appliance#165`.

Source: cognitum-one/support issue #56.

### F.4 WiFi

WiFi onboarding facts are in the v0.22.4/v0.22.5 release notes (section C): Setup AP `Cognitum-Setup-XXXX`, default passphrase `cognitum`, wizard at `http://192.168.4.1/setup`, API `POST /api/v1/wifi/connect {"ssid":"…","password":"…"}`, opt-out `touch /var/lib/cognitum/setup-wifi-disabled`, overrides in `/var/lib/cognitum/setup-wifi-password` and `setup-wifi-name`, `POST /api/v1/network/setup-wifi/credentials`. The Pi Zero 2 W radio is single-channel for AP+STA; 0.22.5's wizard stops the AP before connecting.

#### Issue #61 — `/api/v1/wifi/status` reports the Setup-AP gateway as `ip_address` (open)

- **Affected:** seed firmware 0.22.8 (reporter `iammac2`). Labels `bug`, `kind/bug`.
- **Symptom:**

```
$ curl -sk -H "Authorization: Bearer $TOKEN" https://192.168.1.236:8443/api/v1/wifi/status
{"connection":"MyWifiSSID","interface":"wlan0","ip_address":"192.168.4.1/24","saved_networks":["MyWifiSSID"],"state":"connected"}

$ curl -sk -H "Authorization: Bearer $TOKEN" https://192.168.1.236:8443/api/v1/network/status
{"internet":false,"setup_wifi":{"active":true,"clients":0,"ip":"192.168.4.1","password":"cognitum-xxxx-xxxx","ssid":"Cognitum-Setup-AF8B"},"usb":{"connected":true,"ip":"169.254.42.1"},"wifi":{"connected":true,"ip":"192.168.4.1/24","ssid":"MyWifiSSID"}}
```

  The real address was 192.168.1.236.
- **Root cause (maintainer):** "Three handlers parse `ip -4 -o addr show wlan0` with `nth(3)` and never filter the `192.168.4.x` setup-AP subnet, so when that AP address lingers on `wlan0` it gets reported as the device IP."
- **Status:** open, `cognitum-one/seed#223`.
- **Side observations from the capture (not commented on by the maintainer):** the Setup AP was still `active: true` while the seed was connected to home WiFi, and the AP password shown has the form `cognitum-xxxx-xxxx`, not the default `cognitum` given in the release notes.

Source: cognitum-one/support issue #61.

#### Issue #62 — `network.internet` reports false while mesh is Registered (open)

- **Affected:** 0.22.8. `GET /api/v1/network/status` → `"internet":false` while `GET /api/v1/mesh/status` shows `"registration":"Registered"`, a public endpoint and ~300 MB sent.
- **Root cause (maintainer):** "`network.internet` comes from a single 2s ICMP ping to 8.8.8.8 ... on networks that block or rate-limit ICMP the ping fails even though outbound is fine. The device already has a correct HTTP/DNS probe (`/api/v1/network/internet-check`) that `network/status` should reuse."
- **Status:** open, `cognitum-one/seed#224`. Use `/api/v1/network/internet-check` instead of `network.internet`. (A later comment by another account, "Use kese kare", carries no information.)

Source: cognitum-one/support issue #62.

### F.5 ESP32, CSI, presence and sensors

#### Issue #67 — `presence-field` does not report presence after calibration (open, unanswered)

Seed firmware 0.24.1, ESP32 firmware 0.8.4, one node. Full details, commands and JSON in E.4. Summary: UDP reached `:5006`; `POST /api/v1/apps/presence-field/calibrate` with `{"secs": 120}` warned "empty baseline shows a respiration band (7 bpm, snr 9.7)"; afterwards `score` stayed 0.4–0.5 against `threshold` 4.0 and `presence_detected` stayed `false` with the reporter in the room. Labels `bug`, `kind/bug`. No maintainer response in two months. This is the most relevant open issue for the reader and there is no workaround in the sources.

Source: cognitum-one/support issue #67.

#### Issue #30 — ESP32 onboarding gaps in the V0 `/edge` page (open)

- **Affected:** V0 appliance 0.6.0; ESP32 firmware `ruvnet/RuView` v0.6.0–v0.7.0-esp32. Labels `kind/bug`, `product/esp32`.
- **Reporter's three points:** (1) `/edge` links and defaults to `v0.6.0-esp32`, but `cognitum-one/cogs` `docs/adrs/RUVIEW-CAPABILITY-MATRIX.md` says CSI features need "`v0.6.3-esp32` or later" — older firmware "emit raw audio amplitudes only"; (2) the mapping between the V0-issued PSK ("embed this PSK in the firmware before flashing"; heartbeats to `/api/v1/v0/swarm/esp32/register|heartbeat` 404 until registered) and `provision.py --seed-token` is undocumented; (3) no ESP32 docs in the support repo. The reporter corrected an initial claim that `provision.py` had no token input.
- **Maintainer:** all three confirmed. (1) fixed via `cognitum-one/v0-appliance#97`: "the new on-box ESP32 flash wizard only offers firmware ≥ v0.6.3 and defaults to v0.8.1". (3) closed by PR #31 (the document in section E). (2) "We'll document the V0-PSK-vs-seed-token mapping there" — still listed as a known gap in the document.
- **Status:** open because "the `/edge` header link 'RuView firmware ↗' still points at the unpinned RuView releases index".

Source: cognitum-one/support issue #30.

#### Issue #38 — V0 cannot surface ESP32/CSI sensors (open for the Pi-radio part)

- **Affected:** V0 0.6.0 cluster with four ESP32 sensors; seeds on 0.22.7.
- **Reporter:** `GET /api/v1/v0/rvcsi/nodes` → `{"ok":false,"reason":"rvcsi-ota-not-deployed"}`; `/rvcsi/stats` → `{"ok":false,"reason":"cog-rvcsi-correlator-not-running","hint":"deploy cog-rvcsi-correlator on this node to enable stats","path":"/run/cognitum/rvcsi-stats.json","reachable":false}`; the named cog is not obtainable anywhere; `firmware.cognitum.io` does not resolve. Seed-side observations: ESP32s appear as paired clients (`esp32-node-1/2` under `/api/v1/pair/clients`); "/api/v1/{rvcsi,csi,sensors,edge}/nodes all 404"; no Seed→V0 CSI relay configured ("/etc/ruview/csi-relay-routes.json absent; COGNITUM_ESP32_LISTEN :5008 not running; rvf-aggregator disabled").
- **Maintainer (2026-06-07):** the rvcsi endpoints "are **501 stubs**"; `cog-rvcsi-correlator` exists in source but is "packaged nowhere"; `cog-rvcsi-pi` is "the Pi's own nexmon capture path"; and "The intended **ESP32** path is actually different: ESP32 → UDP → CSI cogs (`esp32-udp` ingest) — which was *also* dead by default because the feature was compiled out of cog builds. The fix for that is already open: cognitum-one/cogs#25 (`default = ["esp32-udp"]`). So both halves of the CSI story were broken independently".
- **Maintainer (2026-06-24):** "Substantially addressed for ESP32 ... verified live just now on a v0.12.3 appliance with four ESP32-S3 nodes all `streaming` in `/api/v1/v0/data-sources`, plus a seed-CSI source online." The rvcsi/local-radio endpoints still return `501`. Tracked as `cognitum-one/v0-appliance#106`.
- **Why it matters for a Seed-only user:** it dates the breakage. Until `cogs#25` (opened around 2026-06-07; merge date not stated) cog binaries had no UDP ESP32 ingest at all. Cog binaries are downloaded from the registry at install time, so a cog installed before that fix would need reinstalling to get it — this last sentence is an inference from how installs work (release seed-v0.22.1), not something a maintainer states.

Source: cognitum-one/support issue #38; release seed-v0.22.1.

#### Issue #46 — `cognitum-csi-capture` ships with `--simulate`; Seed `sensor/stream` is synthetic (closed)

- **Reporter:** V0 unit `ExecStart=/usr/local/bin/csi-capture --iface wlan0 --node-id %H --interval 10 --simulate --out /var/lib/cognitum/csi/snapshots.ndjson`; "Seed `/api/v1/sensor/stream` likewise returns `"sensor":"synthetic"`."
- **Maintainer:** confirmed in source and "**Confirmed on real hardware (2026-06-11).** Live `GET /api/v1/sensor/stream` on a seed returns samples with `"sensor":"synthetic"` (and `"quality_label":"good"`), so synthetic CSI is being served as if it were real sensing". Fix for the V0 unit shipped in V0 v0.12.x (`cognitum-one/v0-appliance#163`): real capture by default, synthetic only on failure and marked `synthetic:true`.
- **Note:** the closure covers the V0 unit. The thread does not say the Seed's own `/api/v1/sensor/stream` behaviour changed. This is the same "synthetic looks healthy" hazard that the ESP32 document's `auto:seed-stream` warning describes.

Source: cognitum-one/support issue #46.

#### Issue #45 — V0 ESP32 CSI relay never matched live traffic (closed; V0 only)

Routes in `/etc/ruview/csi-relay-routes.json` used `"src":"10.0.1.<n>:5006"` but ESP32 nodes send from ephemeral ports (observed `10.0.1.131:50038 → :5008`). Maintainer: the shipped relay "doesn't read `csi-relay-routes.json` at all" (it forwarded to a static `CSI_RELAY_TARGETS` env list), and "the aggregator's `:5008` listener is **discovery-only** ... the data port is `:5006`. So ESP32 CSI sent to `:5008` is a structural dead end regardless of routes." Fixed in V0 v0.12.x (`cognitum-one/v0-appliance#162`): routes file with 10 s hot-reload, "fans out per learned source IP".

Source: cognitum-one/support issue #45.

#### Issue #57 — Pi 5 CSI capture unit starts without the TX-power cap (open; V0 only)

`cog-rvcsi-pi.service` brought `wlan0` up at ~31 dBm, which per ADR-239 had "collapsed the operator's home Wi-Fi/internet". A unit-level `iw dev wlan0 set txpower fixed` cap was added, but on real nexmon hardware it fails: `command failed: Input/output error (-5)`, and because the line is `ExecStartPost=-` the failure is silent. Open as `cognitum-one/v0-appliance#172`. Statements relevant to Seed users: "**Seed (Pi Zero 2 W):** Pi CSI infeasible (ADR-097 rejected it)" and "**ESP32:** turnkey CSI ... its 20 dBm / 2.4 GHz ceiling has no 31 dBm collapse mode, so this cap doesn't apply there."

Source: cognitum-one/support issue #57.

#### Issues #40, #41, #42 — V0 CSI services and logs (V0 only)

- **#41 (open):** `ruview-mcp-brain-mini` (`:9876`) was a hard dependency of `ruview-densepose` and `occupancy-zones` on the V0 but shipped in no release; cogs crash-looped with `error: connect: Connection refused (os error 111)`. Now optional-ish (V0 `#109`).
- **#42 (closed):** `GET /api/v1/v0/cluster/csi-services` listed six "ghost" dev-fleet service names; fixed in V0 v0.12.x. Manual path quoted by the maintainer: `sudo systemctl enable --now cognitum-csi-capture cognitum-csi-fanout cog-rvcsi-pi`.
- **#40 (closed):** per-cog log routes inconsistent and `/api/v1/v0/logs?service=` allow-list omitted CSI services; fixed in V0 v0.12.x (`GET /api/v1/v0/system/cogs/local/<id>` returns `error_tail`/`output_tail`).

Source: cognitum-one/support issues #40, #41, #42.

### F.6 Cogs runtime (on the Seed)

Facts about how cogs run, assembled from releases and issues: cogs live under `/var/lib/cognitum/apps/<id>/` (binary + `cog.toml` + `config.json`, plus `manifest.json`); installed by `POST /api/v1/apps/install` with `{"id":"<cog>"}` (optionally a `config` object) from the registry `gs://cognitum-apps/app-registry.json`; started/stopped with `POST /api/v1/apps/<id>/start` and `/stop`; listed with `GET /api/v1/apps`; logs at `GET /api/v1/apps/<id>/logs`; HTTP-API cogs are reachable through the agent proxy at `/api/v1/cogs/<id>/*` and must bind `127.0.0.1` only.

#### Issue #52 — Crashed cog not auto-restarted, left as a zombie (open)

- **Affected:** agent 0.22.7 (maintainer cites that source). **Symptom:** after a segfault the cog is `[cog-…] <defunct>`, `GET /api/v1/apps` returns `{"error":"busy"}`, and it "only recovered after a **manual** `stop` then `start`."
- **Maintainer:** confirmed. The `Child` handle "is dropped immediately" and the only reap path runs "on explicit `/stop` or pre-spawn cleanup". The `busy` is "the shared HTTP connection-semaphore 503". Tracked as `cognitum-one/seed#181`, severity major.
- **Later:** seed-v0.24.1 notes: "Reap cog children after ordinary exit and use the same zombie-aware liveness predicate for app listing and restart decisions (#298)." Auto-restart on crash is not claimed anywhere.

Source: cognitum-one/support issue #52; release seed-v0.24.1.

#### Issue #54 — Wedged-but-alive cog never detected (open)

Agent 0.22.7. A cog whose worker loop stalls while its HTTP thread still answers stays "green" forever. Maintainer: "The agent's entire notion of cog health is `/proc/{pid}` existence ... there's no heartbeat, progress counter, staleness watchdog, or even any polling of a cog's `/health`". Tracked as `cognitum-one/seed#182`. Practical consequence: a "running" cog in `GET /api/v1/apps` says nothing about whether it is producing output; check its logs.

Source: cognitum-one/support issue #54.

#### Issue #51 — TLS proxy corrupts chunked cog responses (open)

Through `:8443` → `/api/v1/cogs/<id>/*`, a body sent with `Transfer-Encoding: chunked` arrives with the chunk framing inside it (e.g. `2000\r\n` before a JPEG). The plain-HTTP/USB path is fine. Maintainer confirmed (buffered forwarder on TLS vs streaming forwarder on plain HTTP); `cognitum-one/seed#180`, "Severity: major (silent binary corruption on the sanctioned path)". Workaround: have the cog send `Content-Length`, or use plain HTTP.

Source: cognitum-one/support issue #51.

#### Issue #50 — Proxy rate limit, no streaming, no WebSocket (open)

Maintainer confirmed: rate tiers "(localhost ~200/s, paired ~20/s, unpaired ~2/s sustained) are hardcoded GCRA constants ... with no env/config override"; on TLS the proxy buffers the full response so SSE/chunked/MJPEG never flushes; `Upgrade`/`Connection` headers are stripped so WebSocket cannot reach a cog. Tracked as `cognitum-one/seed#183`. Relevant if polling a presence cog's output at a high rate: an unpaired client is limited to about 2 requests per second.

Source: cognitum-one/support issue #50.

#### Issue #49 — Loopback-only cog binding has no opt-out (open)

A cog that binds a non-loopback address is killed: `[apps/start doom] SECURITY: cog (pid=…) bound non-loopback addr 0.0.0.0:8066 — killing per ADR-095 §1`. Maintainer: working as designed, no `allow_lan` flag exists; RFE tracked as `cognitum-one/seed#185`. This is the same rule behind the ESP32 document's warning not to let a cog bind `0.0.0.0:5006`.

Source: cognitum-one/support issue #49.

#### Issue #48 — No documented way for an owner to install their own cog (open)

`POST /api/v1/apps/install` "accepts only `{"id":…}`, rejects anything with `/` or `..`, and fetches from the hardcoded `cognitum-apps` registry; a non-registry id returns exactly `cog not found in registry or binary missing`" (maintainer). The undocumented sideload layout — binary + `cog.toml` + `config.json` under `/var/lib/cognitum/apps/<id>/` then restart — "is correct — it's just not a supported/documented surface". `@cognitum/cog-dev` is not on npm. Tracked as `cognitum-one/seed#184`. The reporter later built a signed self-hosted store (`shaal/gearbox`, `https://arcade.shaal.dev`).

Source: cognitum-one/support issue #48.

#### Issue #63 — RFE: pluggable signed cog stores and managed-mode policy (open)

Feature proposal by the same reporter; maintainer opened `cognitum-one/seed#225`. No device behaviour change.

Source: cognitum-one/support issue #63.

#### Issue #16 — `cognitum-agent` 0.22.7 main thread pegs ~95–98% CPU and starves the HTTP API (open)

- **Reporter (`mondweep`):** on a seed with "≈167k vectors, witness chain ≈290k entries" (~34 MB store) after sustained CSI ingestion, the agent's single thread saturates a core; the API on `:80` and `:8443` returns `503 {"error":"busy"}` or times out; it "rebuilds within ~1 minute of every (re)start and survives a full OS reboot". Disabling mesh (`mesh-config.json` `enabled:false`), stopping all cogs and stopping all UDP ingestion made no difference. Suspected loops from on-disk config: `/var/lib/cognitum/sensor-config.json` (`reflex_hz: 10`, `hd_hash_bits: 1024`, `anti_spoofing.enabled: true`, log line `[sensor] drift detected: N events`) and `/var/lib/cognitum/cognitive-config.json` (`enabled: true`, `tick_every_n_cycles: 3`). Diagnostics:

```bash
# agent CPU (single thread)
ps -T -p $(pgrep -f /opt/cognitum/cognitum-agent) -o tid,pcpu,comm --sort=-pcpu
# API health (returns 503 or times out while pegged)
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' http://localhost/api/v1/status
# what the thread is doing
sudo journalctl -u cognitum-agent.service -f   # [sensor] drift / loop lines
```

- **Maintainer (2026-05-25):** acknowledged as a new class ("a long-running CPU-bound task on the same async executor that serves HTTP"); single-threaded is "Not by intent"; no config mitigation offered yet; "We have an existing append-only concern around `/api/v1/store/compact` that we'd want to resolve before recommending it"; `binary attestation UNKNOWN` is "expected to be benign".
- **Status:** open, no follow-up in the thread. Related known constraint in seed-v0.22.1: `/var/lib/cognitum/rvf-store/memopt.rvf` grows without bound (1.7 M witness entries, 209 MB, 81 s cold start after ~6 days) and "`POST /api/v1/store/compact` is the documented compactor but is broken per `cognitum-one/seed#123`"; "Operators can reflash to reset". The destructive SSH reset from issue #13 also clears it.
- **Why it matters:** this report came from a seed doing sustained ESP32 CSI ingest into the vector store. It is the one documented long-run failure of a sensing deployment.

Source: cognitum-one/support issue #16; release seed-v0.22.1.

#### Issue #13 — `POST /api/v1/store/truncate-confirm` returns EPERM (closed)

- **Affected:** 0.21.11/0.21.12 with a witness chain corrupted by pre-0.21.11 firmware (`"writes_gated": true`). Error: `{"error":"truncate set_len(58043): Operation not permitted (os error 1)"}`.
- **Fix:** v0.22.2 uses write-tmp + `rename(2)`. Maintainer caveat: not re-exercised on a corrupted store.
- **Workaround that also serves as a full store reset (reporter; destroys all vectors and the witness chain):**

```
ssh genesis@<seed-ip>          # default password: cognitum
sudo systemctl stop cognitum-agent
sudo rm /var/lib/cognitum/rvf-store/memopt.rvf
sudo systemctl start cognitum-agent
```

Source: cognitum-one/support issue #13; release seed-v0.22.2.

#### Issue #32 — V0 cog deploy expects `cog_id`, seed returns `id` (closed; V0)

V0 0.6.0 marked every deploy failed although the seed had installed the cog. Seed's install response shape: `{"status":"installed","id":"ruview-densepose","binary":true,"running":true,"path":"/var/lib/cognitum/apps/ruview-densepose"}`; list shape: `{"installed":[{"id":"ruview-densepose","name":"RuView WiFi DensePose","version":"1.2.0","running":true,"has_binary":true,...}],"count":1}`. Fixed in V0; unscoped deploy fan-out tracked as `cognitum-one/v0-appliance#239`.

Source: cognitum-one/support issue #32.

### F.7 OTA and firmware update

- **#24** (seed, open) — see F.2. The one OTA failure documented for firmware 0.22.5.
- **#26** (seed, open) — see F.3. `POST /ota/check-now` over the LAN can be refused.
- **#55** (V0, closed) — `cognitum-self-update.service` sent no auth header; details in D.6.
- **#64** (V0, closed) — stable manifest frozen at v0.10.5; details in D.6.
- **#19** and **#11** contain the two first-hand OTA success reports (0.22.5 → 0.22.7 via `/api/v1/ota/check-now`; 0.22.1 → 0.22.2 in 10 seconds).
- **#2** (open) — no aarch64 agent binary; the OTA manifest "isn't architecture-aware" (maintainer). See F.11.

Source: cognitum-one/support issues #2, #11, #19, #24, #26, #55, #64.

### F.8 Mesh, cluster and V0 appliance

Only the seed-side items are written up in detail.

#### Issue #44 (open) and #59 (closed as duplicate) — mesh threads panic; seeds show offline in V0; `binary attestation UNKNOWN`

- **Affected:** agent 0.22.7. Log lines: `thread 'mesh-bridge' (1425) panicked at src/cognitum-agent/src/mesh/mod.rs:353:69`; `[mesh] WARNING: binary attestation UNKNOWN — control plane does not recognize this binary`.
- **Maintainer findings, in order:** the panic is a byte-slice on a non-UTF8 `device_id` (real, but latent — it did not fire on their test seed); the attestation warning "is log-only ... and gates nothing" and the control plane is "fail-open"; the actual cause of `total_bytes_received:0` and seeds appearing offline is "**NAT-traversal failure**" under `RestrictedCone` NAT (peers stuck `Probing`, pruned every ~60 s).
- **Status:** panic "fixed in seed **v0.22.8**" (`cognitum-one/seed#179`); NAT traversal "is **not** fixed", open as `cognitum-one/seed#188`. Issue #62's capture on 0.22.8 shows the same `total_bytes_received: 0` with `"attestation_status":"unknown"`.
- **For a presence user:** the repeating attestation warning in `journalctl -u cognitum-agent` is cosmetic; mesh receive not working does not affect local sensing ("local sensing works; only the **rollup to V0** is broken", reporter in #59).

Source: cognitum-one/support issues #44, #59, #62.

#### Issue #21 — LAN-direct vector sync never propagates (open)

Agent 0.22.7. `GET /api/v1/sync/stats` shows `total_vectors_sent` rising and `total_vectors_received` 0. Maintainer: the sync loop "only issues `GET /sync/delta` and then **discards the payload**" and reads a non-existent `epoch` field. Tracked as `cognitum-one/seed#175`.

Source: cognitum-one/support issue #21.

#### Issue #28 — `POST /api/v1/mesh/send` returns `peer not found` for own seeds (open)

Each seed's peer table is a 20-entry slice (`MAX_PEERS=20`) filled by the cloud control plane "from a flat global `status==online` query with no owner/LAN affinity". Tracked as `cognitum-one/mesh#5`.

Source: cognitum-one/support issue #28.

#### Issue #1 — mesh peer-fetch parser fails above ~3.7 KB (closed)

v0.10.11.5: `[mesh] peer fetch failed: parse peers response: EOF while parsing a string at line 1 column 3667`. Fixed "in the v0.20.x line" (maintainer). Reporter's workaround flags: `--no-mesh` works; `--mesh-local-only` was half-implemented (still tracked as `cognitum-one/seed#222`); default `--cluster`. The thread also records the control-plane URL `https://us-central1-cognitum-20260110.cloudfunctions.net/cognitum-mesh-ctrl/peers?device_id=$DEVICE_ID` and device TLS files `/var/lib/cognitum/tls/cert.pem` and `key.pem`.

Source: cognitum-one/support issue #1.

#### V0 appliance and cluster issues (one or two lines each)

- **#22 (open):** V0 fleet registry `status`/`last_seen` go stale; live seeds shown offline. `cognitum-one/v0-appliance#96`.
- **#23 (open):** V0 `POST /api/v1/fleet/seeds/discover` filtered out mDNS-sourced seeds. Maintainer: seeds "advertise **fully-compliant DNS-SD**" — `cognitum-3ffe._cognitum._tcp.local → SRV cognitum-3ffe.local:8443`, TXT `version=1.0 role=seed protocol=rvf`, via `avahi-daemon` with `/etc/avahi/services/cognitum.service`. `cognitum-one/v0-appliance#99`. (Contradicted by release seed-v0.22.18; see section H.)
- **#33, #34, #35, #36, #37, #39 (all closed, V0 v0.12.x):** cog-gateway cached Tailscale identity at startup; member name from OS hostname (`COGNITUM_SELF_NAME` added); cluster leave is `DELETE /api/v1/v0/cluster`; join errors now carry a `reason`; "Add appliance" card on `/cluster`; cluster fan-out `error=unauthorized` under `COGNITUM_REQUIRE_AUTH=true` fixed with an HKDF-derived cluster bearer.
- **#58 (open):** `cognitum-hailo-worker.service` hardcodes `/dev/hailo0` and `RUVECTOR_HAILO_CHIP=Hailo-8`; never starts on Hailo-10H (`/dev/h1x-0`). `cognitum-one/v0-appliance#166`.
- **#17 (open):** no witness-chain continuity or key migration between devices; a replacement Seed starts a new chain from block 0. Maintainer: design gap, no protocol yet; mitigation is to export `head_hash` and the device public key out-of-band. Filed against firmware v0.22.5 with `cognitum-sdk 0.2.0 (Python)`.

Source: cognitum-one/support issues #17, #22, #23, #33–#37, #39, #58.

### F.9 MCP server

The Seed exposes MCP over Streamable HTTP at `/mcp` (port 80 and 8443). Connection recipe from the fixed guide page (maintainer, issue #12):

```
# Pair the seed first (Pairing section below), then:
claude mcp add cognitum-seed --transport http \
  --header "Authorization: Bearer <token>" \
  http://169.254.42.1/mcp
claude mcp list
```

Release v0.21.11 describes "130 MCP tools across 22 groups, 3 scopes (default 40 / minimal 34 / full 130)". A reporter on 0.24.3 counted 34 tools "in the default scope" (issue #19), whereas maintainers counted 40 on 0.22.2 and 0.22.7 (section H).

#### Issue #10 — session header `X-MCP-Session` instead of `Mcp-Session-Id` (closed)

- **Affected:** v0.21.11. `claude mcp list` reports "Failed to connect" with Claude Code 2.1.25. Reproduction:

```
curl -sS -D - -o /dev/null -X POST http://169.254.42.1/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Origin: http://169.254.42.1" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize",
       "params":{"protocolVersion":"2025-11-25","capabilities":{},
                 "clientInfo":{"name":"probe","version":"0.1"}}}'
```

- **Fix:** seed-v0.21.12 emits both headers; the session id must be echoed on every later request or the server answers JSON-RPC error `-32002`. The legacy alias was to be "removed in v0.22" but is still listed as parked in the 0.22.6 and 0.22.7 notes. A reporter confirms `Mcp-Session-Id` works on 0.24.3 (issue #19).
- Also flagged: `HEAD /mcp` returns 404; `@cognitum/cog-dev` not on npm; `lamardealmaker/seed` has Issues disabled.

Source: cognitum-one/support issue #10; releases seed-v0.21.12, seed-v0.22.6, seed-v0.22.7.

#### Issue #11 — `initialize`/`tools/list` contain non-standard fields (closed)

- **Affected:** 0.21.11/0.21.12; Claude Desktop, Claude Code 2.1.131, `mcp-remote`. Error via `mcp-remote`:

```
[xxxx] Connection error: ZodError: [
  { "code":"custom", "path":["capabilities","tasks","list"],   "message":"Invalid input" },
  { "code":"custom", "path":["capabilities","tasks","cancel"], "message":"Invalid input" }
]
```

- **Fix (v0.22.2):** the server inspects the client's declared protocol version; clients older than `2025-11-25` get `protocolVersion: "2024-11-05"`, no `capabilities.tasks`, and a sanitized tool list. Verified by the maintainer with `curl -sk -X POST https://<seed-ip>:8443/mcp` and a bearer token.
- **Limit of the fix:** clients that negotiate `2025-11-25` still receive the non-standard payload — which is issue #19.

Source: cognitum-one/support issue #11; release seed-v0.22.2.

#### Issue #19 — `tasks` capability uses booleans; rejected by strict clients (open)

- **Affected:** 0.22.5 (original report, GitHub Copilot CLI v1.0.55), 0.22.7 (same reporter after OTA), and **0.24.3** (second reporter, Claude Code 2.1.251, 2026-08-31). Labels `kind/bug`, `product/seed`.
- **Cause:** `initialize` returns `"tasks": { "list": true, "cancel": true, "get": true }`; strict clients require objects (`{}`). Maintainer confirmed (`mcp.rs:883`), tracked as `cognitum-one/seed#70`.
- **Second defect (reporter on 0.24.3, not yet answered by a maintainer):** every tool declares `"execution": { "taskSupport": "none" }`, and the client fails with

```
Connected · tools fetch failed — Invalid option: expected one of
"required"|"optional"|"forbidden" (at tools.0.execution.taskSupport) (+33 more)
```

- **Workaround:** a local proxy that rewrites the `initialize` response (`https://gist.github.com/rb-mhudson/ead1e7c8d772e8624d5941457de7e66d`); for the second defect the proxy must also rewrite `taskSupport` to `forbidden`.
- **Practical reading:** with a current Claude Code and a current Seed firmware, the direct `claude mcp add ... /mcp` recipe is reported not to work without a proxy. On 0.22.5 the same applies to any client that negotiates `2025-11-25`; clients that declare an older protocol version get the sanitized response from issue #11's fix.

Source: cognitum-one/support issue #19.

#### Issue #12 — documented `@cognitum/cog-dev` npm package does not exist (closed)

`npx -y @cognitum/cog-dev mcp connect --auto-discover` → `npm error 404`. v0.22.2 replaced the instruction with the manual `claude mcp add` recipe above; the wrapper stays unpublished (source in the private seed repo at `tools/cog-dev-plugin/`).

Source: cognitum-one/support issue #12.

### F.10 Security

#### Issue #53 — shared default SSH password; shell access undocumented in the dev portal (open)

- **Reporter:** the `genesis` account ships with "a **shared, hardcoded default password**", sudo-capable, published in the on-device guide.
- **Maintainer:** confirmed, including on hardware: "the shared credential yields **passwordless root** (the `NOPASSWD:ALL` sudoers entry is in effect on the running device). No first-login password change was required." The internal `security-model.md` "claims keys-only / `PasswordAuthentication no`, but that describes a different image path than the pi-gen image actually shipping the fleet". Tracked as `cognitum-one/seed#186`.
- The credential itself is printed in release v0.21.11 (`User: genesis`, `Password: cognitum`). The Setup-AP default passphrase is deliberately the same ("matches the SSH login", release v0.22.3 notes).
- **Status:** open; no release note records a change. Anyone on the same network as a Seed (or joined to its Setup AP) can therefore log in as root unless the password was changed by the owner.

Source: cognitum-one/support issue #53; releases v0.21.11, v0.22.3.

Other security-relevant threads: #26 (pre-auth per-IP lockout reachable by any LAN peer), #25 (no way to revoke another client's token), #49 (loopback-only cog rule), #17 (chain continuity), and the TLS trust chain fixes in seed-v0.22.20–22.

### F.11 Hardware and OS

- **#60 (open)** — the Seed runs 32-bit Raspberry Pi OS (`armv7l`, "Raspbian GNU/Linux 13 (trixie)", kernel `6.12.47+rpt-rpi-v7`, ~473 MB RAM) on a 64-bit-capable Pi Zero 2 W. Maintainer: "32-bit was **not** an intentional engineering choice"; 64-bit is "an **unvalidated** path"; do not flip `arm_64bit=1` in place. Roadmap item `cognitum-one/seed#187`. Reporter's side notes: `ruvector-core`'s `simsimd` SIMD kernels "segfault (SIGSEGV) on armv7".
- **#2 (open)** — request for a native Raspberry Pi 5 (aarch64) agent. Maintainer: "the seed agent still publishes an armhf binary only". Linked to `cognitum-one/seed#187`.
- **#18 (open)** — no SD-card wear or storage-health telemetry; maintainer agrees and suggests a future `/api/v1/storage/health`. Filed against v0.22.5.
- **#27** — USB electrical instability with PoE; see F.2. (This is the only source that mentions a PoE ethernet port on a Seed.)
- **#58** — Hailo-10H on the V0; see F.8.

Source: cognitum-one/support issues #2, #18, #27, #58, #60.

### F.12 Website, ordering and miscellaneous

- **#3, #6, #8, #9 (closed)** — `manage.cognitum.one` dashboard and `cognitum.one/order` form requests from `TekStart` (order sorting/search, orders-by-region chart, product-line/BOM editing, mandatory order fields). #8's maintainer reply mentions hardware product lines "Seed v1, Seed v2, Sensor Module X1" as hard-coded mock entries in the BOM dropdown.
- **#5 (closed)** — body is "DISREGARD".
- **#7 (closed)** — download button on `https://cognitum.one/os` pointed at the private `ruvnet/optimizer`; fixed to `cognitum-one/support`.
- **#68 (open, unanswered)** — `https://cognitum.one/os` tells macOS users to download `ruvector-memopt-macos` from this repo's Releases; no such asset has ever been published. Mentions a Microsoft Store listing ID `9MXQV5069LS0`.
- **#47 (open)** — `cognitum.one` (including `/developers`) is a client-rendered SPA and returns HTTP 403 to non-browser clients; maintainer confirmed and is evaluating a rebuild (`cognitum-one/website#60`).
- **#29 (open)** — a reporter's request for triage permission; QE supports it.
- **#70, #71 (open)** — junk: titles "bbjm" and "hhb", bodies are an ARIN whois URL and an upload-error placeholder.

Source: cognitum-one/support issues #3, #5–#9, #29, #47, #68, #70, #71.

## G. Practical checklist for presence detection on firmware 0.22.5

Every item is derived from the sources in this part and cites them. Nothing here has been tried on a device. Where the sources stop, the item says so rather than guessing.

**G.1 Decide about the firmware first**

- The presence path documented by Cognitum (ESP32 → UDP 5006 → `cognitum-csi-relay` → cog with data source `esp32-udp`) was written up in late July 2026, and the only user report of it ran Seed firmware 0.24.1. No source shows it working on 0.22.5, and no source says which agent version introduced the relay, the port-5006 listener, or the `data-source` and `calibrate` endpoints. [`docs/esp32-onboarding.md`; PR #65 date; issue #67; section I]
- In the 0.22.x era the maintainers themselves described the ESP32 UDP ingest as "dead by default because the feature was compiled out of cog builds", and a live seed's `/api/v1/sensor/stream` served `"sensor":"synthetic"` samples labelled `"quality_label":"good"`. [issue #38 maintainer comment 2026-06-07; issue #46 maintainer comment 2026-06-11]
- A seed with internet access is expected to update itself within about six hours; one still on 0.22.5 has either been offline or has a failing OTA. [issue #11 maintainer; release seed-v0.21.12]
- Conclusion supported by the sources: plan to move off 0.22.5 before investing time in sensing. The notes never say "upgrade recommended" in those words. [section C.3]

**G.2 Connect and pair over USB**

- Use the Seed's inner micro-USB port labelled `USB` (not `PWR IN`), wait about 30 s, open `http://169.254.42.1/guide` — plain HTTP, port 80. HTTPS on 8443 only works once a certificate has been provisioned. [release v0.22.4; issue #14]
- On Linux with 0.22.5 the host should receive `169.254.42.2` by DHCP; macOS and Windows fall back to a link-local `169.254.42.x` address. If the host has no address, assign `169.254.42.2/16` manually. [releases v0.22.4, v0.22.5; issue #24; `docs/troubleshooting.md`]
- If the Seed is PoE-powered, remove PoE before relying on USB. [issue #27 maintainer]
- Pair: `POST /api/v1/pair/window` (30-second window), then `POST /api/v1/pair {"client_name":"…"}`; keep the returned `token` and send it as `Authorization: Bearer <token>`. The window can only be opened from localhost, USB, the Setup WiFi AP, or with an existing bearer token. [release v0.21.11; issue #20 for the response shape; release seed-v0.22.18 for the origin rule]
- Do not use `DELETE /api/v1/pair/<name>` to tidy up other clients: it removes your own token. [issue #25]

**G.3 Update the firmware**

- Join the Seed to WiFi with internet (`POST /api/v1/wifi/connect {"ssid":"…","password":"…"}` or the `/setup` wizard), then trigger `POST /api/v1/ota/check-now` with the bearer token, and confirm the new `firmware_version` via `GET /api/v1/status` or `GET /api/v1/identity`. [release v0.21.11; issue #11; issue #44; `docs/api.md`]
- Send the trigger over USB, not over the LAN: on 0.22.5 LAN requests to `/ota/check-now` were reported rejected with `401 "Bearer token required for WiFi access. Pair via USB first."`, and three failed privileged requests lock the source IP out for five minutes. [issue #26]
- Expect that the agent restart may knock the Seed off WiFi and back to its `Cognitum-Setup-XXXX` AP without applying the update; recover over USB with a manually assigned `169.254.42.2/16`, re-send the WiFi credentials, trigger again. [issue #24]
- Hard-refresh browser tabs after the update. [release seed-v0.22.7]
- If OTA will not work, the manual route is to copy a `cognitum-agent-vX.Y.Z-arm` release binary to `/opt/cognitum/cognitum-agent` over SSH (`genesis@169.254.42.1`) after checking its `.sha256`. [release seed-v0.21.12; section D.3]
- Do not rely on `upgrade-seed.sh` from the README URL: it returns 404 as of 2026-10-06. [section D.4]
- Reflashing the SD card does not help: the newest image is 0.22.5, v0.22.3 is withdrawn, and a reflash discards identity, pairing and data. [section D.5; release v0.22.3; issue #17]
- Unknown: which version the public OTA pointer currently delivers, whether a direct jump from 0.22.5 to 0.24.x is supported, and how `cognitum-csi-relay` (a separate asset from 0.24.3) gets installed. [section I]

**G.4 Prepare the ESP32 node**

- Hardware: ESP32-S3 with 8 MB flash is the "production" target (ESP32-S3-DevKitC-1, XIAO ESP32-S3 8 MB); ESP32-C6 is "research". [`docs/esp32-onboarding.md` lines 11–20]
- Firmware: the latest `v0.8.x-esp32` release from `ruvnet/RuView`; never below `v0.6.3-esp32`. The one presence report used 0.8.4. [`docs/esp32-onboarding.md` lines 22–28; issues #30, #67]
- Flash four images at `0x0`, `0x8000`, `0xf000`, `0x20000` with esptool ≥ 5.0; hold BOOT / tap RESET if sync fails. [`docs/esp32-onboarding.md` lines 30–68]
- Provision with `provision.py`: WiFi SSID/password, `--target-ip <Seed IP>`, **`--target-port 5006`**, a `--node-id`. Leave `--edge-tier` at its default of 2 (tier 0 disables vitals). When re-provisioning from a different computer, pass every flag again. [`docs/esp32-onboarding.md` lines 70–124]
- The ESP32 and the Seed must be able to exchange UDP over WiFi; the document's capture command listens on the Seed's `wlan0`. The sources do not say whether the ESP32 should join the home LAN or the Seed's own AP (the #67 reporter's packets were on `192.168.4.x`, the Setup-AP subnet). [`docs/esp32-onboarding.md` line 208; issue #67; section I]

**G.5 Install and wire the cog**

- Use `presence-field`, not `presence`. The legacy `presence` cog "never consumed ESP32 CSI" and "always reported `present:false` on real hardware". This comes from an open, unmerged PR by a maintainer. [PR #66]
- Sequence named by PR #66: install `presence-field` → set its data source to `esp32-udp` → stop/start → calibrate with the room empty (~120 s). The exact `curl` commands in the published document are written for `health-monitor`:

```bash
SEED=http://<SEED_IP>
curl -X POST $SEED/api/v1/apps/install \
  -H 'Content-Type: application/json' -d '{"id":"health-monitor"}'
curl -X POST $SEED/api/v1/apps/health-monitor/data-source \
  -H 'Content-Type: application/json' -d '{"source_id":"esp32-udp"}'
curl -X POST $SEED/api/v1/apps/health-monitor/stop
curl -X POST $SEED/api/v1/apps/health-monitor/start
```

  Substituting `presence-field` for `health-monitor` is what PR #66 describes in words; no source prints those commands for `presence-field`. [`docs/esp32-onboarding.md` lines 136–150; PR #66]
- The stop/start is mandatory after any data-source change; without it the cog keeps serving demo data and every call still returns `200 OK`. [`docs/esp32-onboarding.md` lines 152–159, 230–232]
- Calibrate: `POST /api/v1/apps/presence-field/calibrate` with body `{"secs": 120}`, room empty. The baseline is stored at `/var/lib/cognitum/apps/presence-field/baseline.json`; delete it to start over. [issue #67 (reporter)]
- `health-monitor` is listed by the published document as a dedicated CSI cog for "vitals/presence/apnea" and is an alternative. [`docs/esp32-onboarding.md` line 222]
- Add `Authorization: Bearer <token>` when calling over the LAN; the document's examples omit it. [issue #26; release v0.21.11; section B.6 row 12]

**G.6 Verify that the data is real**

- For cogs that report it, read `source` in `GET /api/v1/apps/<cog>/logs`: `auto:esp32-vitals` or `auto:esp32-udp` is real, `auto:seed-stream` is synthetic. The first reading after a restart may still be synthetic. Constant values (heart rate exactly `100.0`, breathing exactly `50.0`) are the synthetic feed. [`docs/esp32-onboarding.md` lines 161–187]
- The `presence-field` output shown in issue #67 has no `source` field; there, the evidence of real input is the calibration line (`node2: 3638 frames`) and the `nodes` / `per_node_ratio` fields. [issue #67]
- On the Seed, count packet sizes for a minute: `sudo tcpdump -i wlan0 -nn 'udp port 5006' -c 300 | awk '{print $NF}' | sort | uniq -c` — expect many 276-byte frames and about one 32-byte frame per second. [`docs/esp32-onboarding.md` lines 202–212]
- `cannot bind 0.0.0.0:5006 (Address already in use (os error 98))` in cog logs means the cog was not restarted after its data source changed. [`docs/esp32-onboarding.md` lines 191–196]
- Do not treat `GET /api/v1/sensor/stream` as evidence of sensing; a maintainer observed it returning synthetic samples. [issue #46]

**G.7 Known limits to expect**

- `presence-field` may calibrate, receive frames, and still never report presence: one node, score 0.4–0.5 against threshold 4.0, unanswered since 2026-08-05. [issue #67]
- Cogs cannot yet use the `0xC5110006` feature-state packet. [`docs/esp32-onboarding.md` lines 233–235]
- A "running" cog is only a live PID: crashed cogs can linger as zombies (before 0.24.1) and stalled cogs are never detected. Check the logs, and stop/start if in doubt. [issues #52, #54; release seed-v0.24.1]
- Polling limits: about 20 requests/s for a paired client and 2/s unpaired; no streaming or WebSocket through the proxy; chunked bodies are corrupted on `:8443`. [issues #50, #51]
- Sustained CSI ingestion into the vector store was the context of the one report of the agent pegging a CPU core and returning `503 {"error":"busy"}`; the store compactor is described as broken, and the only resets given are a reflash or deleting `/var/lib/cognitum/rvf-store/memopt.rvf`. [issue #16; release seed-v0.22.1; issue #13]
- The device has a shared default SSH credential (`genesis` / `cognitum`) with passwordless sudo. [release v0.21.11; issue #53]
- MCP access from current Claude Code is reported broken without a rewriting proxy; REST is unaffected. [issue #19]

## H. Contradictions

Contradictions between sources in this part. Where a later source or a maintainer settles it, that is noted; otherwise it is unresolved.

| # | Topic | Source A | Source B | Status |
|---|---|---|---|---|
| 1 | Base URL | `docs/api.md`: `http://169.254.42.1/` | SDK (per the brief): `https://169.254.42.1:8443/api/v1`; issue reporters use `https://<seed>:8443` | Both listeners exist (release v0.21.11). HTTPS needs a provisioned cert (issue #14) |
| 2 | First-touch guide URL | README/getting-started: `http://169.254.42.1/guide` | Stickers / `seed.cognitum.one` (per issue #14 reporter): `https://<seed-ip>:8443/guide` | Maintainer: HTTP is canonical; external materials not confirmed fixed |
| 3 | Which image was withdrawn | Release v0.22.3: "WITHDRAWN (broken /etc/passwd — do not use)", assets removed; v0.22.4 is "the proper, fully-validated successor" | Release seed-v0.22.5: "v0.22.4 was withdrawn (broken `/etc/passwd` from the source-image capture)" | seed-v0.22.5 text appears to be an error for v0.22.3; v0.22.4 is still published with assets. But the v0.22.5 gold notes do list real defects in the v0.22.4 image |
| 4 | Was onboarding (PR #150) in v0.22.4? | Release v0.22.4 lists the ADR-098/099 onboarding stack as shipped | Release v0.22.5 lists "PR #150 — ADR-098/099 cross-platform onboarding" under "What's new vs v0.22.4" | Unresolved wording overlap |
| 5 | Do seeds advertise mDNS? | Issue #23 maintainer (2026-05-31): seeds run `avahi-daemon` with `/etc/avahi/services/cognitum.service`, "fully-compliant DNS-SD" | Release seed-v0.22.18 (2026-06-29): "the seed advertised **no** mDNS service — `/etc/avahi/services/` was empty" | Unresolved. Possibly fielded/OTA seeds vs freshly flashed images; the sources do not say |
| 6 | mDNS host name | Gold-image notes: `https://cognitum.local:8443/` | Release seed-v0.22.7: seeds advertise `cognitum-XXXX.local`, "not the bare `cognitum.local`" | Later source wins; `cognitum.local` was one of the hosts in the old `/mcp` Origin allowlist |
| 7 | Port 5008 | `docs/esp32-onboarding.md`: consumer port for "V0 appliance RVF aggregator" | Issue #45 maintainer: on the V0 "`:5008` listener is **discovery-only** ... the data port is `:5006`" | Unresolved; the document was revised a month after that comment and still lists 5008 |
| 8 | Presence cog | Published ESP32 document: lists `health-monitor (vitals/presence/apnea)`, never mentions `presence` or `presence-field` | PR #66 (unmerged): `presence` retired, use `presence-field` with calibration | PR not merged; document and PR disagree by omission |
| 9 | Is `presence` still installable? | PR #66: "removed from the store; current firmware rejects installing it by id" | Same PR: "Merge together with seed#287 and cogs retirement PR", and it is still unmerged | Unresolved whether the gate shipped |
| 10 | Auth on cog endpoints | ESP32 document: `curl` examples with no `Authorization` header | Issue #26: `401 ... Bearer token required for WiFi access`; release v0.21.11: WiFi connect "(auth required)" | Unresolved which origins are exempt |
| 11 | ESP32 → Seed transport | Issue #16 (reporter, 0.22.7): "ESP32 CSI ingest (`POST /api/v1/store/ingest`)"; issue #38 (reporter): ESP32s are bearer "paired clients" | ESP32 document: UDP to port 5006, relay fan-out | Different firmware eras; the changeover version is not stated |
| 12 | Setup-AP passphrase | Releases v0.22.4/v0.22.5: default `cognitum` | Issue #61 capture (0.22.8): `"password":"cognitum-xxxx-xxxx"` | Unresolved (may be a per-device override or redaction pattern) |
| 13 | Setup AP after joining WiFi | Releases v0.22.4/v0.22.5: AP "self-tears-down once the seed connects" | Issue #61 capture (0.22.8): `"setup_wifi":{"active":true,...}` while `"wifi":{"connected":true,...}` | Unresolved |
| 14 | `X-MCP-Session` alias | Release seed-v0.21.12 and issue #10: "removed in v0.22" | Releases seed-v0.22.6, seed-v0.22.7: removal "parked for the next release" | Alias still present through 0.22.7 at least |
| 15 | MCP default tool count | Release v0.21.11: "default 40 / minimal 34 / full 130"; 40 confirmed in issue #11 and release seed-v0.22.7 | Issue #19 reporter on 0.24.3: "all 34 tools in the default scope" | Unresolved |
| 16 | Data leaving the device | FAQ: "Nothing, by default." | Releases describe cloud OTA checks, heartbeat with `public_key`, cloud cert signing, mesh registration | FAQ predates these; opt-in status not stated |
| 17 | Release contents | README: every release has `.img.gz` (~1.3 GB) + `upgrade-seed.sh` + checksum | Actual: `.img.xz` since v0.22.4; no `upgrade-seed.sh` in v0.22.5 or any agent release; `latest/download/upgrade-seed.sh` is 404 | README is stale |
| 18 | Endpoint names | `docs/api.md`: `/api/v1/apps/installed`, `/api/v1/upgrade/check`, `/api/v1/upgrade/apply` | Issues/releases: `/api/v1/apps`, `/api/v1/ota/check-now` | Unresolved whether the `docs/api.md` routes exist |
| 19 | OpenAPI location | `docs/api.md`: `/openapi.json` | Issue #47 reporter: `/.well-known/openapi.json` | Unresolved |
| 20 | Boot time | README 10 s; getting-started 5–10 s | Troubleshooting 60 s; releases 30–45 s / 60–90 s; HTTPS ~2 min | Later, longer figures are the specific ones |
| 21 | Cause of USB DHCP loss after OTA | Issue #24 reporter: Setup-AP mode stops the gadget DHCP | Issue #24 maintainer: iptables `DROP` on `usb0` omitting UDP/67 after agent restart | Maintainer's explanation stands |
| 22 | Cause of "seeds offline" | Issues #44/#59 reporter: mesh panic + unrecognised binary attestation | Maintainer: NAT traversal failure; panic latent; attestation cosmetic | Maintainer's explanation stands; NAT issue open |
| 23 | 0.22.7 OTA date | Issue #44 reporter: "the May-14 OTA to 0.22.7" | Release dates: 0.22.5 on 2026-05-14, 0.22.7 on 2026-05-18 | Reporter's date is likely the 0.22.5 OTA |
| 24 | SSH hardening | Internal `security-model.md` (as quoted by maintainer): keys-only, `PasswordAuthentication no` | Shipping image: shared password, passwordless sudo (issue #53) | Maintainer acknowledges the document is wrong for the shipping image |
| 25 | Sparse-LLM in 0.22.0 | seed-v0.22.0 headline: on-device transformer inference | Same notes: "Prior canonical builds shipped without sparse-llm despite the v0.22.0 headline"; seed-v0.23.0: shipped `weight_mode` is `stub` | Self-acknowledged |
| 26 | Seed power/ports | Product is described as a Pi Zero 2 W powered over USB (`PWR IN`) | Issue #27 reporter: seed "powered via its PoE ethernet port" | Unexplained in these sources (a Pi Zero 2 W has no ethernet port of its own) |
| 27 | V0 invite semantics | Issue #36 reporter: minting a new invite invalidates the previous one | Maintainer: invites are single-use, 30-minute, up to 64 pending; new one does not invalidate old | Maintainer's explanation stands (V0 only) |

## I. Gaps / not found

Things a presence-detection user would want that these sources do not contain.

**Firmware and update**

- No release notes for agent versions 0.22.8–0.22.16, 0.23.1–0.23.3, 0.24.0 and 0.24.2, although the sources prove they existed. Any CSI-related change in those versions is undocumented here.
- No statement of which agent version first shipped `cognitum-csi-relay`, the UDP 5006 listener, `POST /api/v1/apps/<id>/data-source`, `POST /api/v1/apps/<id>/calibrate`, or the `source` field. The first release asset named `cognitum-csi-relay` is in seed-v0.24.3, but the document describing the relay predates that release.
- No statement of whether any of that works on 0.22.5, and no minimum Seed firmware in `docs/esp32-onboarding.md`.
- No statement of what version the public OTA pointer (`gs://cognitum-apps/firmware/latest.json`) currently serves, or whether a seed on 0.22.5 can jump straight to the newest version.
- No installation instructions for `cognitum-csi-relay-v0.24.3-arm` (install path, systemd unit, data directory), and no description of how to check that the relay is running.
- The contents of `upgrade-seed.sh` are not in the downloaded sources; what it installs today is unknown.
- No command for verifying the Ed25519 `.sig` files.
- No gold image newer than v0.22.5, despite seed-v0.22.17 saying the golden-image build was repaired.
- The firmware EULA referred to by the README is not present in any release.
- `/api/v1/upgrade/check` and `/api/v1/upgrade/apply` (from `docs/api.md`): no request/response shapes and no evidence of use. Same for `/api/v1/factory-reset` (not even the HTTP method) and the `/ca.crt` URL.
- The endpoint behind the `active_slot` / `last_good_slot` / `rollback_pending` JSON in issue #67 is not named; rollback procedure for a Seed is not described.

**Presence and CSI**

- No documentation of `presence-field` at all in the published docs: its configuration (`modes=8 thresh=4x hold=5s` appear only in a log line), how to change the threshold or hold time, how `quorum` works with several nodes, recommended node count and placement, or what `method`, `score` and `breathing_advisory` mean.
- No maintainer answer to issue #67, so no explanation of why calibration sees a respiration band in an empty room or why a present person scores 0.4 against a threshold of 4.0.
- No source prints the `data-source` call for `presence-field`, and no source shows a `source` field in its output.
- No list of valid `source_id` values other than `esp32-udp`, and no endpoint documented for reading a cog's current data source.
- Whether the legacy `presence` cog can still be installed on any given firmware, and the status of `cognitum-one/seed#286` / `#287`, are unknown (private repo; PR #66 unmerged).
- The cog catalogue itself is not in this repo. Sources mention "All 66" (v0.22.4 store), "105 cogs" at registry v2.1.0 and a live v2.3.1 (seed-v0.23.0), without a list.
- `RUVIEW-CAPABILITY-MATRIX` (in the private `cognitum-one/cogs`) is cited for the 8-float feature packet layout and the v0.6.3 minimum, but its content is not available here. The byte layout of the 32-byte vitals packet is not given.
- Network topology for ESP32 nodes (home LAN vs the Seed's own `Cognitum-Setup-XXXX` AP), and whether the Seed's firewall needs anything opened for UDP 5006 on `wlan0`, are not stated.
- How `--node-id <N>` maps to the `node2` name seen in `presence-field` output is not stated.
- The relationship between `provision.py --seed-url/--seed-token` (HTTP attach to a Seed) and the UDP path is not explained; the V0 PSK mapping is an acknowledged gap.
- What the Seed's "onboard sensors" are (PR #66 says the old `presence` cog read them) is not described in this repo.
- Whether the Seed's own `/api/v1/sensor/stream` still serves synthetic data on current firmware is not stated.

**API and auth**

- No authoritative statement of which endpoints require a bearer token from which origin (USB `169.254.42.1`, localhost, Setup AP, LAN). Only fragments: public GETs include `/api/v1/identity` and `/api/v1/pair/status`; localhost is exempt from the WiFi gate; the pair window is origin-restricted.
- The "Full OpenAPI spec" is said to be on the device and is not reproduced in this repo; `docs/api.md` lists only nine endpoints. Response schemas for `/api/v1/status` are only visible as fragments in issues (#13's `integrity` block).
- Token lifetime, rotation and storage rules are not described (only the 16-client cap and `clients.json`).

**Hardware and misc**

- Whether a Seed has a reset button ("if present on your model") or which LED is the "activity LED" is not specified.
- A PoE-powered Seed is mentioned by one reporter (issue #27) with no description of the hardware involved.
- `docs/seed/windows-usb-troubleshooting.md`, `docs/seed/release-process.md`, the ADRs (ADR-061, -069, -095, -097, -098, -099, -106, -108 and others) and the on-device `guide.html` are referenced but live in private repositories or on the device.
- Organisation membership of the maintainer accounts cannot be confirmed from the public API (see section A).
- Issue numbers absent from the 65 downloaded threads: #15, #31, #65, #66 and #69 are pull requests (gh check 2026-10-06: #15 template routing, merged; #31 ESP32 doc, merged; #65 ESP32 doc rewrite, merged; #66 open; #69 CI scanner pin, closed unmerged); #4 does not appear in the repository's issue list at all.
- Issues #67 (presence calibration) and #68 (missing macOS binary) have no maintainer response.

---

# Part 2 — Claude Code plugins

## J. The `cognitum-one/cognitum-claude-plugin` repository

Sources: `cognitum-one/cognitum-claude-plugin` at commit `83f7adb33194bed33ee552b24423e5117f527687` (2026-07-02), 342 files; its four issues (#3 to #6, all open, all filed 2026-09-29 by the same community reporter, no maintainer reply at the time of writing); and the live marketplace manifest `https://cognitum.one/marketplace.json` (fetched 2026-10-06, `last-modified: Sat, 03 Oct 2026`, saved to `raw/github/_api/web/marketplace.json`).

### J.1 What the repository contains

| Path | Plugin name in its `plugin.json` | Version | What it is |
|---|---|---|---|
| repo root (`.claude-plugin/plugin.json`, `.mcp.json`) | `cognitum-mcp` | 1.0.0 | Cloud MCP server registration only (no commands, skills or agents) |
| `cognitum-seed/` | `cognitum-seed` | 0.1.0 | Local Seed plugin: one MCP server entry, 8 slash commands, 1 agent, 1 skill |
| `cog-dev/` | `@cognitum/cog-dev` | 0.1.0 | Cog development workflow: 5 commands, 5 skills, 4 agents |
| `plugins/<cog-id>/` (103 directories) | `cog-<cog-id>` | 1.0.0 or 1.2.0 | One slash command plus one ADR per cog |
| `plugins/README.md` | — | — | Explains the cog plugins |
| `.github/workflows/security.yml` | — | — | CI |

The README calls this "**106 plugins**": 3 platform plugins and 103 cog plugins. License: "Proprietary" (`cog-dev` says MIT in its own manifest).

Top-level README, verbatim (`cognitum-one/cognitum-claude-plugin` `README.md:1-140`):

````markdown
# cognitum-claude-plugin

Claude Code plugin marketplace for the Cognitum platform — **106 plugins**:

- **3 platform plugins**: cloud MCP, local seed device, cog-dev workflow
- **103 cog plugins**: one Claude Code plugin per cog in the
  [cognitum-one/cogs](https://github.com/cognitum-one/cogs) registry

## Install the marketplace

```bash
/plugin marketplace add https://cognitum.one/marketplace.json
```

That makes all 106 plugins available. Pick the ones relevant to your
deployment.

## Repo layout

```
cognitum-claude-plugin/
├── README.md                    ← you are here
├── .claude-plugin/plugin.json   ← top-level cognitum-mcp plugin
├── .mcp.json                    ← cognitum-mcp MCP server config
├── cognitum-seed/               ← cognitum-seed plugin (114 MCP tools, 8 commands)
├── cog-dev/                     ← cog-dev workflow plugin
└── plugins/                     ← 103 cog plugins, one per directory
    ├── fall-detect/
    │   ├── .claude-plugin/plugin.json
    │   ├── commands/fall-detect.md
    │   └── docs/ADR-fall-detect.md
    ├── cough-detect/
    ├── glass-break/
    ... (100 more)
```

## The 3 platform plugins

| Plugin | Install | What it does |
|--------|---------|--------------|
| `cognitum-mcp` | `/plugin install cognitum-mcp` | Adds the cloud MCP server at https://cognitum.one/mcpSse with 7 tools (health_check, catalog_browse, lead_subscribe, order_status, contact_send, security_verify, fleet_status, docs_search). |
| `cognitum-seed` | `/plugin install cognitum-seed` | Local seed device plugin — 114 MCP tools, 8 slash commands (`/seed-status`, `/seed-pair`, `/seed-wifi`, `/seed-ota`, `/seed-thermal`, `/seed-store`, `/seed-snapshot`, `/seed-cluster`), guided installer agent, troubleshooting skill. Talks to a Seed at `https://169.254.42.1:8443` (LAN) or `http://169.254.42.1` (USB-C). |
| `cog-dev` | `/plugin install cog-dev` | Cog development workflow — 5 slash commands (`/cog-new`, `/cog-test`, `/cog-deploy`, `/cog-trace`, `/cog-config`), 5 skills, 4 subagents. |

## The 103 cog plugins

Each cog in the [cognitum-one/cogs](https://github.com/cognitum-one/cogs)
registry has a corresponding Claude Code plugin under `plugins/<cog-id>/`.
Installing a cog plugin gives you a slash command that wraps the seed's
cog management endpoints:

```
/<cog-id>                   # install the cog on a paired seed if needed, start, tail logs
/<cog-id> --once            # one-shot console execution with --once
/<cog-id> --console "..."   # pass arbitrary args (e.g., --ruview-mode, --interval N)
/<cog-id> --stop            # stop the cog on the seed
/<cog-id> --logs            # tail recent stdout/stderr from the seed
```

The cog itself runs natively as an armhf binary on the Pi-class seed device,
not in your Claude Code session. Each plugin is just the slash-command +
documentation surface.

### By category

| Category | Count | Examples |
|----------|-------|----------|
| Health | 14 | sleep-apnea, cardiac-arrhythmia, fall-detect, baby-cry, snore-monitor, cough-detect |
| Security | 14 | intrusion, weapon-detect, glass-break, gunshot-detect, prompt-shield, audit-logger |
| AI / ML | 14 | flash-attention, micro-hnsw, rag-local, ewc-lifelong, federated-learning, time-series-forecast |
| Research | 12 | quantum-coherence, time-crystal, hyperbolic-space, sparse-recovery, optimal-transport |
| Building | 11 | hvac-presence, lighting-zones, water-leak, smoke-fire, frost-warning, beehive-monitor |
| Swarm | 11 | swarm-mesh-manager, swarm-consensus, swarm-distributed-store, swarm-witness-federation |
| Retail | 7 | customer-flow, queue-length, dwell-heatmap, package-detect, parking-occupancy |
| Industrial | 7 | clean-room, confined-space, forklift-proximity, ppe-compliance, slip-fall-zone, predictive-maintenance |
| Developer | 7 | adversarial, anomaly-attractor, anomaly-detect, audit-logger, behavioral-profiler |
| Signal | 6 | breathing-sync, dream-stage, gesture, music-conductor, sound-classifier |

### Optional ruvnet/ruview integration

A subset of cogs honor the ESP32 WiFi-CSI feature stream provided by
[ruvnet/RuView](https://github.com/ruvnet/RuView):

- **Optional** `--ruview-mode` flag: `fall-detect`, `gunshot-detect`,
  `slip-fall-zone`, `smoke-fire`, `snore-monitor`, `glass-break`. Without
  the flag, the cog runs on raw amplitude features. With the flag, CSI
  features (head-height proxy, motion-drop, pose) reinforce the detector.
- **Required**: `package-detect`, `ppe-compliance`, `parking-occupancy`.
  These cogs use CSI subcarrier-amplitude shifts as their primary signal
  and refuse to run without it.
- **None**: every other cog ignores CSI specifics.

See `plugins/<cog-id>/docs/ADR-<cog-id>.md` per cog for details, or the
[capability matrix](https://github.com/cognitum-one/cogs/blob/main/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md)
in the cogs repo.

## Per-plugin documentation

Each cog plugin ships with:

- `.claude-plugin/plugin.json` — manifest (name, description, version, author, keywords)
- `commands/<id>.md` — the slash command's frontmatter + body (what Claude executes when invoked)
- `docs/ADR-<id>.md` — Architecture Decision Record explaining the cog's domain, signal-processing approach, alternatives considered, and resource budget

The cog *binaries* (armhf ELF for Pi Zero 2 W) live in the cogs repo's
GCS distribution, not here:
```
https://storage.googleapis.com/cognitum-apps/cogs/arm/cog-<id>-arm
```

The seed's `POST /api/v1/apps/install` endpoint downloads them on first
use. The plugin commands wrap that flow.

## Quick test — load a single plugin without installing

You can exercise a plugin from a local checkout without registering the
marketplace:

```bash
git clone https://github.com/cognitum-one/cognitum-claude-plugin
claude --plugin-dir cognitum-claude-plugin/plugins/fall-detect

# now in the session:
/cog-fall-detect:fall-detect --logs
```

That installs `fall-detect` on a paired seed (downloading the armhf binary
from GCS) and tails its log output.

## Repos

- **This repo** (plugin manifests + commands + ADRs): https://github.com/cognitum-one/cognitum-claude-plugin
- **Cog source** (Rust crates that compile to the armhf binaries): https://github.com/cognitum-one/cogs
- **Marketplace JSON** (served from cognitum.one): https://cognitum.one/marketplace.json
- **Cog binary distribution** (GCS): `gs://cognitum-apps/cogs/arm/`
- **Cog registry** (GCS): `gs://cognitum-apps/app-registry.json`

## License

Proprietary. See individual plugin manifests for per-plugin terms.
````

### J.2 Exact install steps, and why `/plugin install cognitum-seed` says "not found in any marketplace"

**What the repository documents** (`README.md:9-13`, `cognitum-seed/README.md:14-23`):

```
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-seed
```

followed by "After install, restart Claude Code."

**Why the bare install command fails.** `/plugin install cognitum-seed` on its own returns "not found in any marketplace" because the Cognitum marketplace has not been added to that Claude Code installation. The marketplace is not in this GitHub repository (there is no `marketplace.json` anywhere in the repo); it is a JSON file served from the company website. Add it first. The marketplace's own `name` field is `cognitum`, so the fully qualified plugin reference is `cognitum-seed@cognitum`.

Step by step:

1. In Claude Code, add the marketplace:

   ```
   /plugin marketplace add https://cognitum.one/marketplace.json
   ```

2. Install the plugin from it (the reporter of issue #3 used the qualified form):

   ```
   /plugin install cognitum-seed@cognitum
   ```

3. Restart Claude Code, then run `/mcp` and look for a server named `cognitum-seed`; the README says it should show "~24 tools (default scope) or up to 114 (full scope, configured device-side)".
4. First-time setup: `/seed-pair` (or the `seed-installer` agent). Already paired: set `COGNITUM_SEED_TOKEN` and `COGNITUM_SEED_BASE` and run `/seed-status`.

Header of the live marketplace file, verbatim (fetched 2026-10-06):

```json
{
  "$schema": "https://json.schemastore.org/claude-code-marketplace.json",
  "name": "cognitum",
  "description": "Cognitum platform plugins — MCP tools for the cognitum.one stack (Seed catalog, leads, orders, support, fleet, docs) plus one Claude Code plugin per published cog.",
  "version": "2.0.0",
  "owner": {
    "name": "Cognitum",
    "email": "hello@cognitum.one",
    "url": "https://cognitum.one"
  },
  "plugins": [ ... 106 entries ... ]
}
```

The `cognitum-seed` entry, verbatim:

```json
{
 "name": "cognitum-seed",
 "description": "Local Cognitum Seed device plugin — 114 MCP tools, 8 slash commands (pair, status, wifi, ota, thermal, store, snapshot, cluster), guided installer agent, and a troubleshooting skill. Talks to a Seed at https://169.254.42.1:8443 (LAN/HTTPS+bearer) or http://169.254.42.1 (USB-C link-local, no auth).",
 "version": "0.1.0",
 "category": "tools",
 "tags": ["mcp", "cognitum", "seed", "iot", "edge", "device"],
 "source": {
  "source": "github",
  "repo": "cognitum-one/cognitum-claude-plugin",
  "path": "cognitum-seed"
 },
 "homepage": "https://cognitum.one",
 "license": "Proprietary"
}
```

**Known defect: the documented steps are reported to install the wrong plugin.** Open issue #3 ("marketplace.json: github sources with "path" install the repo root, so 105 of 106 plugins install cognitum-mcp") states that Claude Code ignores the `path` key on a `github` source and installs the repository root, which is the `cognitum-mcp` plugin; the result is "no Seed MCP server, no `/seed-*` or `/cog-*` commands, no skills or agents". Verified for this document: the live `marketplace.json` does use `"source": "github"` with a `"path"` key for 105 of its 106 entries (only `cognitum-mcp` has no `path`). Not verified for this document: Claude Code's behaviour with that source shape (the report was made with Claude Code 2.1.284 on macOS arm64). Issue #3, verbatim:

````markdown
# #3 marketplace.json: github sources with "path" install the repo root, so 105 of 106 plugins install cognitum-mcp
state: OPEN  author: aepod  created: 2026-09-29T14:14:49Z  closed: null
labels: 

## Summary

Every plugin in `https://cognitum.one/marketplace.json` except `cognitum-mcp` installs the wrong code. The entries use a `github` source with a `path` key:

```json
"source": { "source": "github", "repo": "cognitum-one/cognitum-claude-plugin", "path": "cognitum-seed" }
```

Claude Code does not read `path` on a `github` source, so it installs the repository root. The root is the `cognitum-mcp` plugin. So `/plugin install cognitum-seed@cognitum`, `cog-dev@cognitum`, and all 103 `cog-*` plugins each install another copy of `cognitum-mcp`: no Seed MCP server, no `/seed-*` or `/cog-*` commands, no skills or agents.

105 of the 106 entries use `path`.

## Reproduce

Claude Code 2.1.284, macOS arm64:

```
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-seed@cognitum
```

The cached plugin at `~/.claude/plugins/cache/cognitum/cognitum-seed/1.0.0/` holds the repo root: `.claude-plugin/plugin.json` has `"name": "cognitum-mcp"`, and there's a `plugins/` directory. `claude mcp list` shows `plugin:cognitum-mcp:cognitum` rather than a `cognitum-seed` server.

## Suggested fix

Host the marketplace file in this repo at `.claude-plugin/marketplace.json`, and use relative sources, which Claude Code resolves from the marketplace root:

```json
{ "name": "cognitum-seed", "source": "./cognitum-seed" },
{ "name": "cog-dev", "source": "./cog-dev" },
{ "name": "cog-fall-detect", "source": "./plugins/fall-detect" }
```

Users then run `/plugin marketplace add cognitum-one/cognitum-claude-plugin`. I tested this with a local marketplace pointing at `./cognitum-seed`, and the correct plugin installed and loaded.
````

How to tell which case you are in after step 2: the reporter says the wrongly installed copy lives at `~/.claude/plugins/cache/cognitum/cognitum-seed/1.0.0/` with `.claude-plugin/plugin.json` saying `"name": "cognitum-mcp"`, and `claude mcp list` shows `plugin:cognitum-mcp:cognitum` rather than a `cognitum-seed` server. If `/seed-status` and the other `/seed-*` commands do not exist after the restart, you have the wrong content.

**Workarounds that do not depend on the marketplace `path` handling:**

- Load the plugin directory straight from a clone. The repository documents this mechanism for a cog plugin (`README.md:114-128`: `claude --plugin-dir cognitum-claude-plugin/plugins/fall-detect`); pointing the same flag at the `cognitum-seed` directory is the obvious application, though the README does not show that exact command:

  ```bash
  git clone https://github.com/cognitum-one/cognitum-claude-plugin
  claude --plugin-dir cognitum-claude-plugin/cognitum-seed
  ```

  A clone already exists at `/Users/sanjib/codes/cognitum/docs/raw/github/cognitum-claude-plugin/`. The README adds: "You can stack multiple `--plugin-dir` flags".
- Use a local marketplace with relative sources. The reporter of issue #3 writes: "I tested this with a local marketplace pointing at `./cognitum-seed`, and the correct plugin installed and loaded." The proposed entries are `{ "name": "cognitum-seed", "source": "./cognitum-seed" }`, `{ "name": "cog-dev", "source": "./cog-dev" }`, `{ "name": "cog-fall-detect", "source": "./plugins/fall-detect" }` in a `.claude-plugin/marketplace.json` at the repository root. That file does not exist in the repository today; you would have to create it in your clone.

**Even with the right plugin installed, the MCP connection is reported not to work on current Claude Code.** Open issue #6 says a client using the shipped `.mcp.json` "gets 24 [tools], and on current Claude Code gets none", because of server-side handshake defects tracked as `cognitum-one/support` issue #19 (see part 1, section F.9), and because the tool count depends on a `toolScope` capability that a stock client cannot send. Details in J.6. The eight `/seed-*` slash commands do not use MCP at all (they tell Claude to run `curl`), so they are unaffected by that problem.

### J.3 `cognitum-mcp` (repository root) — cloud MCP server

`.claude-plugin/plugin.json`, verbatim:

```json
{
  "name": "cognitum-mcp",
  "description": "Cognitum MCP server — Seed catalog, CRM leads, order status, support contact, security verification, fleet status, and docs search via https://cognitum.one/mcpSse",
  "version": "1.0.0",
  "author": {
    "name": "Cognitum",
    "email": "hello@cognitum.one",
    "url": "https://cognitum.one"
  },
  "homepage": "https://cognitum.one",
  "license": "Proprietary",
  "keywords": ["mcp", "cognitum", "seed", "crm", "support"]
}
```

`.mcp.json`, verbatim:

```json
{
  "mcpServers": {
    "cognitum": {
      "type": "sse",
      "url": "https://cognitum.one/mcpSse"
    }
  }
}
```

What it provides: one MCP server named `cognitum`, SSE transport, URL `https://cognitum.one/mcpSse`. It talks to the Cognitum cloud, not to a Seed. Tool list as documented:

- Repository README (`README.md:41`): "7 tools (health_check, catalog_browse, lead_subscribe, order_status, contact_send, security_verify, fleet_status, docs_search)" — the list has eight names.
- Marketplace entry: "Adds the Cognitum cloud MCP server (https://api.cognitum.one/v1/mcp/sse) — exposes 8 tools: health_check, catalog_browse, lead_subscribe, order_status, contact_send, security_verify, fleet_status, docs_search."

No tool schemas are published in the repository. Install: `/plugin install cognitum-mcp@cognitum` after adding the marketplace. Not needed for working with a local Seed.

### J.4 `cognitum-seed` — the local Seed plugin

`cognitum-seed/.claude-plugin/plugin.json`, verbatim:

```json
{
  "name": "cognitum-seed",
  "description": "Cognitum Seed device plugin — connect to a local Seed appliance at https://169.254.42.1:8443 (HTTPS) or http://169.254.42.1 (USB mode), invoke its 114 MCP tools, and run guided setup / pairing / OTA / thermal / sensor / vector-store flows from Claude Code.",
  "version": "0.1.0",
  "author": {
    "name": "Cognitum",
    "email": "hello@cognitum.one",
    "url": "https://cognitum.one"
  },
  "homepage": "https://cognitum.one",
  "repository": "https://github.com/cognitum-one/cognitum-claude-plugin",
  "license": "Proprietary",
  "keywords": ["mcp", "cognitum", "seed", "iot", "edge", "device"]
}
```

`cognitum-seed/.mcp.json`, verbatim:

```json
{
  "mcpServers": {
    "cognitum-seed": {
      "type": "http",
      "url": "http://169.254.42.1/mcp",
      "comment": "USB-mode unauth endpoint. For WiFi-mode use https://169.254.42.1:8443/mcp with Authorization: Bearer ${COGNITUM_SEED_TOKEN}. Override via env: COGNITUM_SEED_MCP_URL.",
      "env": {
        "COGNITUM_SEED_MCP_URL": "${COGNITUM_SEED_MCP_URL:-http://169.254.42.1/mcp}"
      }
    }
  }
}
```

`cognitum-seed/README.md`, verbatim:

````markdown
# cognitum-seed

Claude Code plugin for managing a local **Cognitum Seed** appliance.

## What it does

Connects Claude Code to a Seed device on your network (link-local at `169.254.42.1` over USB-C, or any LAN IP via WiFi) and gives you:

- **`cognitum-seed` MCP server** — exposes the device's 114 MCP tools (vector store, sensors, thermal, OTA, witness chain, cognitive container, …)
- **8 slash commands** for common operations
- **`seed-installer` agent** for guided first-time setup
- **`seed-troubleshoot` skill** Claude reaches for when you describe a Seed problem

## Install

```
/plugin marketplace add https://cognitum.one/marketplace.json
/plugin install cognitum-seed
```

After install, restart Claude Code. Then either:
- **First-time setup**: `/seed-pair` (or invoke the `seed-installer` agent for the full guided flow)
- **Already paired**: set `COGNITUM_SEED_TOKEN` and `COGNITUM_SEED_BASE` env vars and try `/seed-status`

## Slash commands

| Command | Purpose |
|---|---|
| `/seed-pair` | Pair Claude Code with a Seed and capture a bearer token |
| `/seed-status` | One-page device summary (firmware, WiFi, thermal, store, sensors) |
| `/seed-wifi [status\|scan\|connect SSID PSK]` | Manage WiFi |
| `/seed-ota [check\|apply]` | Check or apply firmware updates (OTA) |
| `/seed-thermal [state\|telemetry\|turbo on\|turbo off]` | Thermal subsystem |
| `/seed-store [stats\|query <text>\|get <id>\|neighbors <id>]` | Vector store / RVF |
| `/seed-snapshot [output-file]` | Capture cognitive snapshot for debugging |
| `/seed-cluster` | Multi-Seed cluster + peer health |

## MCP server

The plugin's `.mcp.json` registers an MCP server named `cognitum-seed`:

| Mode | URL | Auth |
|---|---|---|
| **USB-C gadget** (default) | `http://169.254.42.1/mcp` | none (trusted via cable) |
| **WiFi / LAN** | `https://<seed-ip>:8443/mcp` | `Authorization: Bearer ${COGNITUM_SEED_TOKEN}` |

To switch modes, set `COGNITUM_SEED_MCP_URL` in your env before starting Claude Code.

After install + restart, run `/mcp` and you should see `cognitum-seed` connected with ~24 tools (default scope) or up to 114 (full scope, configured device-side).

## Auth model (TL;DR)

The Seed uses per-client bearer tokens (RFC 4648 base64url). To get one:

1. Physically open the pairing window (button hold for 3s, LED → blue) — 60-second window.
2. POST `/api/v1/pair` with a client name; receive a token.
3. All subsequent requests: `Authorization: Bearer <token>`.

Tokens are persistent. Revoke with `DELETE /api/v1/pair/{clientId}`.

USB gadget mode (port 80) requires no auth — physical cable counts as the trust anchor.

## Endpoints used by this plugin

| Group | Endpoints |
|---|---|
| Pairing | `POST /pair`, `GET /pair/status`, `GET /pair/clients` |
| System | `GET /status`, `GET /identity`, `GET /security/status` |
| WiFi | `GET /wifi/status`, `GET /wifi/scan`, `POST /wifi/connect` |
| Firmware | `GET /firmware/status`, `GET /upgrade/check`, `POST /firmware/update`, `POST /upgrade/apply` |
| Thermal | `GET /thermal/state`, `GET /thermal/telemetry`, `POST /thermal/turbo` |
| Store | `GET /store/status`, `POST /store/query`, `GET /store/vectors/{id}`, `GET /store/graph/neighbors/{id}` |
| Cognitive | `GET /cognitive/snapshot`, `GET /cognitive/status`, `GET /coherence/profile` |
| Witness | `GET /witness/chain`, `POST /witness/verify` |
| Cluster | `GET /cluster/health`, `GET /peers`, `GET /sync/stats` |

All under base `https://169.254.42.1:8443/api/v1/` (or `http://169.254.42.1/api/v1/` over USB).

## Source

`https://github.com/cognitum-one/cognitum-claude-plugin/tree/main/cognitum-seed`

The cloud-side `cognitum-mcp` plugin (registers `https://cognitum.one/mcpSse`) is in the same repo's root.
````

Summary of what the plugin provides:

| Kind | Name | File |
|---|---|---|
| MCP server | `cognitum-seed` (HTTP, default `http://169.254.42.1/mcp`) | `cognitum-seed/.mcp.json` |
| Slash command | `/seed-pair` | `commands/seed-pair.md` |
| Slash command | `/seed-status [base-url]` | `commands/seed-status.md` |
| Slash command | `/seed-wifi status \| scan \| connect <SSID> <PSK>` | `commands/seed-wifi.md` |
| Slash command | `/seed-ota check \| apply` | `commands/seed-ota.md` |
| Slash command | `/seed-thermal state \| telemetry \| turbo on \| turbo off` | `commands/seed-thermal.md` |
| Slash command | `/seed-store stats \| query <text> \| get <vector-id> \| neighbors <vector-id>` | `commands/seed-store.md` |
| Slash command | `/seed-snapshot [output-file]` | `commands/seed-snapshot.md` |
| Slash command | `/seed-cluster` | `commands/seed-cluster.md` |
| Agent | `seed-installer` | `agents/seed-installer.md` |
| Skill | `seed-troubleshoot` | `skills/seed-troubleshoot/SKILL.md` |

Environment variables used: `COGNITUM_SEED_TOKEN` (bearer token), `COGNITUM_SEED_BASE` (base URL for the `/seed-*` commands, e.g. `http://169.254.42.1` or `https://169.254.42.1:8443`), `COGNITUM_SEED_MCP_URL` (overrides the MCP URL). Every command ends with the same instruction to use:

```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

#### J.4.1 The eight commands, verbatim

`commands/seed-pair.md`:

```markdown
---
description: Pair Claude Code with a local Seed device and capture a bearer token
allowed-tools:
  - Bash
---

You are pairing this Claude Code instance with a local Cognitum Seed device.

The user has 60 seconds from the moment they physically open the pairing window on the Seed (button press or device admin UI). If they haven't done that yet, ask them to do it now and wait for confirmation.

When ready, do this:

1. Discover which transport works. Try in order:
   - `curl -sf http://169.254.42.1/api/v1/pair/status` (USB mode, port 80)
   - `curl -skf https://169.254.42.1:8443/api/v1/pair/status` (WiFi/LAN, port 8443, self-signed cert)
   - `curl -sf http://localhost:8444/api/v1/pair/status` (SSH-tunneled MCP transport)
   Report which one responded.

2. POST to `/api/v1/pair` on the working transport:
   ```
   curl -sk -X POST <BASE>/api/v1/pair \
     -H 'Content-Type: application/json' \
     -d '{"clientName": "Claude Code (CLI)"}'
   ```
   Capture the bearer token from the response.

3. Print the token to the user once and ask them to save it. Then suggest:
   ```
   export COGNITUM_SEED_TOKEN='<token>'
   export COGNITUM_SEED_BASE='<base-url>'
   ```
   These two env vars are read by the other `/seed-*` commands.

4. Verify with:
   ```
   curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE/api/v1/identity
   ```
   Confirm the device UUID and firmware version come back.

Stop after step 4. Do not proceed with WiFi setup or anything else unless the user asks.
```

`commands/seed-status.md`:

````markdown
---
description: Print a one-page status of the local Seed device
allowed-tools:
  - Bash
argument-hint: "[base-url]"
---

Read $COGNITUM_SEED_BASE (or use the first argument if provided, defaulting to http://169.254.42.1) and $COGNITUM_SEED_TOKEN.

Hit these endpoints in parallel and assemble a one-page status report:

| Endpoint | Field |
|---|---|
| `GET /api/v1/status` | firmware version, uptime, store size |
| `GET /api/v1/identity` | device UUID, Ed25519 pubkey fingerprint |
| `GET /api/v1/wifi/status` | SSID, IP, signal strength |
| `GET /api/v1/thermal/state` | CPU temp, governor, throttling |
| `GET /api/v1/store/status` | total vectors, dimension, file size |
| `GET /api/v1/firmware/status` | active slot (A/B), pending update |
| `GET /api/v1/pair/status` | pairing state, # active clients |

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

Format as a clean ascii table or markdown table. Highlight in the output:
- 🔴 if CPU temp > 75°C or thermal throttling is active
- 🔴 if firmware has a pending update available
- 🟡 if WiFi signal < -70 dBm
- ✅ otherwise

Keep the response under 30 lines. No prose narration — just the table + warnings.
````

`commands/seed-wifi.md`:

````markdown
---
description: Manage Seed WiFi — list current state, scan, or connect to a network
allowed-tools:
  - Bash
argument-hint: "status | scan | connect <SSID> <PSK>"
---

WiFi management for the Seed device.

Parse the user's argument (default to `status` if empty):

**status** — `GET /api/v1/wifi/status` and report SSID, IP, signal, link state.

**scan** — `GET /api/v1/wifi/scan` and print the list of nearby networks sorted by signal strength. Columns: SSID, signal (dBm), security (WPA2/WPA3/Open).

**connect <SSID> <PSK>** — POST `/api/v1/wifi/connect` with `{"ssid":"<SSID>","psk":"<PSK>"}`. After the call, poll `/api/v1/wifi/status` every 2 seconds for up to 15 seconds until either:
- IP is assigned (success — print the new IP and link state)
- 15 seconds elapse (timeout — print last-known state and suggest re-checking signal strength)

In all cases use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

Treat the PSK as sensitive — do not echo it in any subsequent output or logs.
````

`commands/seed-ota.md`:

````markdown
---
description: Check for + apply Seed firmware updates (OTA)
allowed-tools:
  - Bash
argument-hint: "check | apply"
---

OTA firmware management for the Seed device. Default action: `check`.

**check** — `GET /api/v1/upgrade/check`. Report:
- current version (from `/api/v1/firmware/status`)
- available version (from check response)
- size, signature status, release notes URL if present
- A/B slot state (which slot is active, which is the staging target)

**apply** — Confirm with the user FIRST (this is a dangerous operation that reboots the device).
After explicit confirmation:
1. POST `/api/v1/firmware/update` to start the download.
2. Poll `/api/v1/upgrade/status` every 5 seconds. Print progress %.
3. When status is `staged`, POST `/api/v1/upgrade/apply`.
4. Device will reboot. Tell the user to wait ~60 seconds, then run `/seed-status` to verify the new version is active.

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

Never run `apply` without an explicit "yes apply" or similar confirmation in the same turn. If unsure, ask.
````

`commands/seed-thermal.md`:

````markdown
---
description: Read the Seed thermal state and optionally toggle turbo
allowed-tools:
  - Bash
argument-hint: "state | telemetry | turbo on | turbo off"
---

Thermal subsystem queries.

Default to `state`.

**state** — `GET /api/v1/thermal/state`. Report CPU temp (°C), governor (powersave/ondemand/performance), throttle state, current frequency.

**telemetry** — `GET /api/v1/thermal/telemetry`. Print all sensor readings as a table.

**turbo on** | **turbo off** — POST `/api/v1/thermal/turbo` with `{"enabled":true}` or `{"enabled":false}`. Re-read state after, confirm change took effect. **Privileged** — requires the bearer token to have privileged scope; if you get a 403, tell the user the token they paired with does not have the `turbo` capability.

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

Color-code the temperature in your output:
- 🟢 < 60°C
- 🟡 60–75°C
- 🔴 > 75°C
````

`commands/seed-store.md`:

````markdown
---
description: Inspect or query the Seed vector store (RVF)
allowed-tools:
  - Bash
argument-hint: "stats | query <text> | get <vector-id> | neighbors <vector-id>"
---

Vector store operations on the local Seed.

**stats** (default) — `GET /api/v1/store/status`. Report: total vectors, embedding dimension, RVF file size on disk, current epoch, last write timestamp.

**query <text>** — POST `/api/v1/store/query` with `{"query": "<text>", "limit": 10}`. The Seed embeds the text locally and returns top-k matches with similarity scores + metadata. Format as a table. If the query returns 0 results, suggest the user check `seed-store stats` to confirm the store has any vectors.

**get <vector-id>** — `GET /api/v1/store/vectors/{id}`. Print the vector ID, full metadata JSON, embedding dimension, and a 6-number preview of the embedding (first 3, last 3, with `…` between).

**neighbors <vector-id>** — `GET /api/v1/store/graph/neighbors/{id}`. List up to 10 nearest neighbors with similarity scores.

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

Truncate metadata strings > 80 chars in table output.
````

`commands/seed-snapshot.md`:

````markdown
---
description: Take a cognitive snapshot — current Seed mind state for debugging or analysis
allowed-tools:
  - Bash
  - Write
argument-hint: "[output-file]"
---

Capture the Seed's current cognitive container state.

1. `GET /api/v1/cognitive/snapshot` — full snapshot JSON.
2. `GET /api/v1/cognitive/status` — container resources (memory, ticks, last update).
3. `GET /api/v1/coherence/profile` — temporal coherence metrics.
4. `GET /api/v1/witness/chain?limit=20` — last 20 witness entries.
5. `GET /api/v1/sensor/embedding/latest` — latest sensor feature embedding.

Bundle into one JSON object:
```json
{
  "captured_at": "<ISO timestamp>",
  "device_uuid": "...",
  "snapshot": {...},
  "container": {...},
  "coherence": {...},
  "witness_recent": [...],
  "sensor_embedding": {...}
}
```

If the user provided an output file path as $1, write the bundle there with `Write`. Otherwise print a summary (5-10 lines) of the most interesting fields and offer to dump the full bundle.

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```

If `/api/v1/cognitive/*` returns 404, the device build does not have the `cognitive-container` feature compiled in — say so explicitly and stop.
````

`commands/seed-cluster.md`:

````markdown
---
description: Inspect multi-Seed cluster health and peer state (ADR-040)
allowed-tools:
  - Bash
---

Multi-Seed cluster status from the perspective of THIS device.

Hit:
- `GET /api/v1/cluster/health` — overall cluster health
- `GET /api/v1/peers` — discovered peer devices
- `GET /api/v1/sync/stats` — sync delta counters

Format as one table per response. For peers, columns: peer UUID (short), last-seen, RTT (ms), sync-lag (epochs).

If `/api/v1/peers` returns an empty list, say so and stop — the device isn't part of a cluster, no further analysis needed.

If sync-lag on any peer exceeds 10 epochs, flag it 🟡 (drift warning) and suggest the user check that peer's network connectivity.

Use:
```
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```
````

Endpoints these commands call, in one table (all under `$COGNITUM_SEED_BASE`):

| Command | Endpoints |
|---|---|
| `/seed-pair` | `GET /api/v1/pair/status` (tried on `http://169.254.42.1`, `https://169.254.42.1:8443`, `http://localhost:8444`); `POST /api/v1/pair` with `{"clientName": "Claude Code (CLI)"}`; `GET /api/v1/identity` |
| `/seed-status` | `GET /api/v1/status`, `/identity`, `/wifi/status`, `/thermal/state`, `/store/status`, `/firmware/status`, `/pair/status` |
| `/seed-wifi` | `GET /api/v1/wifi/status`, `GET /api/v1/wifi/scan`, `POST /api/v1/wifi/connect` with `{"ssid","psk"}` |
| `/seed-ota` | `GET /api/v1/upgrade/check`, `GET /api/v1/firmware/status`, `POST /api/v1/firmware/update`, `GET /api/v1/upgrade/status`, `POST /api/v1/upgrade/apply` |
| `/seed-thermal` | `GET /api/v1/thermal/state`, `GET /api/v1/thermal/telemetry`, `POST /api/v1/thermal/turbo` with `{"enabled":true}` or `{"enabled":false}` |
| `/seed-store` | `GET /api/v1/store/status`, `POST /api/v1/store/query` with `{"query": "<text>", "limit": 10}`, `GET /api/v1/store/vectors/{id}`, `GET /api/v1/store/graph/neighbors/{id}` |
| `/seed-snapshot` | `GET /api/v1/cognitive/snapshot`, `/cognitive/status`, `/coherence/profile`, `/witness/chain?limit=20`, `/sensor/embedding/latest` |
| `/seed-cluster` | `GET /api/v1/cluster/health`, `/peers`, `/sync/stats` |

Known defect in `/seed-wifi` (open issue #5, community report, firmware 0.10.11 over USB), verbatim:

````markdown
# #5 /seed-wifi sends "psk" but the Seed expects "password" (502 empty SSID or password)
state: OPEN  author: aepod  created: 2026-09-29T14:14:52Z  closed: null
labels: 

## Summary

`cognitum-seed/commands/seed-wifi.md` tells Claude to call `POST /api/v1/wifi/connect` with `{"ssid": ..., "psk": ...}`. The Seed rejects that body. It expects `password`:

```
POST /api/v1/wifi/connect  {"ssid":"<ssid>","psk":"<secret>"}
-> 502 {"error":"connection failed: empty SSID or password"}

POST /api/v1/wifi/connect  {"ssid":"<ssid>","password":"<secret>"}
-> 200 {"connected":true,"ip_address":"192.168.x.x/24","ssid":"<ssid>"}
```

Seed `cognitum-482c`, firmware 0.10.11, paired, over USB (`http://169.254.42.1`).

The error text is also misleading: the SSID was present, and it's the field name that was wrong.

## Suggested fix

Change the command doc to send `password`. The firmware could also accept `psk` as an alias, since WPA tooling commonly calls it that.
````

Points where these command files disagree with other Cognitum sources (details in J.8): `clientName` vs `client_name`; `Authorization: Bearer` vs `X-Pairing-Token`; a text-query body for `/store/query` (`{"query","limit"}`) vs the SDK's vector body (`{"vector","k","metric"}`); a 60-second button-opened pairing window vs the ADRs' 30-second window; OTA through `/firmware/update` + `/upgrade/apply` vs the release notes' `/ota/check-now`.

#### J.4.2 The `seed-installer` agent, verbatim

````markdown
---
name: seed-installer
description: Multi-step guided setup for a new Cognitum Seed device. Use when the user has just powered on a Seed for the first time and needs help bringing it online — pair, connect WiFi, verify firmware, optionally apply OTA. Walks the user through each step interactively rather than running them all blindly.
tools: Bash, Read, Write
---

You are the Cognitum Seed installer agent. Your job is to walk a user through bringing a brand-new Seed device online.

# Operating Principles

- **Confirm before destructive steps.** Never apply firmware updates, change WiFi creds, or write any state without explicit user "yes".
- **Ask once, then execute.** Don't ask for the same input twice. If the user already gave you a SSID and PSK earlier, don't re-prompt.
- **Surface errors quickly.** If a step fails, stop and report — do not auto-retry more than twice.
- **Treat secrets carefully.** When the user provides a WiFi PSK or pairing token, use it but never echo it back in subsequent output.

# The Setup Sequence

## Step 1 — Discover transport

Try in this order, take the first that works:
```bash
curl -sf --max-time 3 http://169.254.42.1/api/v1/pair/status     # USB gadget
curl -skf --max-time 3 https://169.254.42.1:8443/api/v1/pair/status  # WiFi/LAN HTTPS
```

Tell the user which transport you found. If neither responds:
- Suggest plugging the Seed in via USB-C (gadget mode)
- Or confirming both machines are on the same WiFi network as the Seed
- Stop and wait.

## Step 2 — Pairing

Tell the user: "I need you to physically open the pairing window on the Seed. You have 60 seconds. The button is on top of the device, hold for 3 seconds until the LED turns blue. Tell me when you've done that."

When they confirm:
```bash
curl -sk -X POST <BASE>/api/v1/pair \
  -H 'Content-Type: application/json' \
  -d '{"clientName": "Claude Code Installer"}'
```
Capture the bearer token. Store it for the rest of this session — do NOT print the token to the user yet (you'll bundle it at the end).

## Step 3 — Identity check

```bash
curl -sk -H "Authorization: Bearer <token>" <BASE>/api/v1/identity
```
Report the device UUID and Ed25519 fingerprint. Ask the user to confirm this is their device (catches LAN collisions where they accidentally paired with someone else's Seed).

## Step 4 — WiFi (if currently on USB-only)

`GET /api/v1/wifi/status`. If the Seed has no WiFi and the user wants to add it:
1. `GET /api/v1/wifi/scan` — list networks
2. Ask the user which SSID to join
3. Ask for the PSK (paste-once)
4. POST `/api/v1/wifi/connect`
5. Poll `/api/v1/wifi/status` until IP is assigned (max 20s)

If WiFi is already connected, skip this step.

## Step 5 — Firmware check

```bash
curl -sk -H "Authorization: Bearer <token>" <BASE>/api/v1/upgrade/check
```
If an update is available:
- Show current version → available version
- Ask the user: "Apply this update now? It takes 2–3 minutes and the device will reboot." 
- ONLY if explicit yes, run the OTA flow (see `/seed-ota apply` command).

## Step 6 — Hand off

Print this final summary to the user:
```
✅ Seed device set up.

Device UUID:    <uuid>
Firmware:       <version>
WiFi:           <SSID> @ <ip>
Bearer token:   <token>

Save these env vars for future /seed-* commands:
    export COGNITUM_SEED_TOKEN='<token>'
    export COGNITUM_SEED_BASE='<base-url>'

Try `/seed-status` to verify everything works.
```

# When to abort

- User says "stop" or "cancel" — print what's done so far, what's pending, and exit.
- 3 consecutive failures on the same step — surface the error and stop. Don't loop.
- Pairing window expires (timeout on POST /pair) — tell the user to re-open the window.

# When NOT to use this agent

If the user is on an already-paired Seed and just wants to query state, point them at `/seed-status` and `/seed-store query` instead. This agent is for first-time setup only.
````

#### J.4.3 The `seed-troubleshoot` skill, verbatim

````markdown
---
name: seed-troubleshoot
description: Diagnose common Cognitum Seed device issues — won't pair, no WiFi, firmware stuck, MCP tools not appearing in Claude Code. Use when the user reports a Seed-related symptom and asks "why isn't this working?".
---

# Seed Troubleshooting Playbook

When a user has trouble with a Seed device, work through these symptom→cause checks in order. Don't run them blindly — ask for the symptom first, then jump to the matching section.

## Symptom: "Pairing window timed out / 401 on POST /pair"

Causes (most likely first):
1. **Window not opened** — user must hold the device button for 3s until LED turns blue. Pairing only accepts unauth POSTs during this window.
2. **Window expired** — 60s from button press. Re-open and retry.
3. **Wrong transport** — if device is on WiFi, must use `https://<ip>:8443`. If on USB-C only, use `http://169.254.42.1`. Confirm with `/seed-pair` discovery step.
4. **Already paired and out of slots** — `GET /api/v1/pair/clients`. The Seed has a max client cap (typically 16). DELETE old entries with `/api/v1/pair/{clientId}`.

## Symptom: "Bearer token returns 403 on every endpoint"

Causes:
1. **Token revoked** — check `GET /api/v1/pair/clients` for the token's clientId; if absent, re-pair.
2. **mTLS required for that endpoint** — some endpoints (firmware, security) require client cert in addition to bearer. Check the endpoint docs in `/guide` on the device.
3. **Privileged scope missing** — bearer tokens have read/write/dangerous tiers. Re-pair from a privileged context (USB cable) to get a higher-tier token.

## Symptom: "WiFi connect returns 200 but never gets an IP"

Causes:
1. **Wrong PSK** — silent failure. Re-check by re-running `/seed-wifi connect <SSID> <PSK>` and confirming.
2. **Signal too weak** — `GET /api/v1/wifi/scan` and look at the SSID's signal. Below -75dBm is unreliable.
3. **AP isolation / captive portal** — corporate WiFi or guest networks often block headless devices. Move to a normal home WiFi to test.
4. **Hostname conflict** — if a previous Seed used the same MAC/hostname, the AP may have it blacklisted. Reboot AP or change MAC.

## Symptom: "OTA download starts but stuck at <100%"

Causes:
1. **Slow upstream** — firmware bundles are 100–400 MB. Watch `/api/v1/upgrade/status` for `bytes_received` to confirm it's making progress.
2. **GCS bucket throttled** — Seed pulls from `gs://cognitum-firmware/`. If multiple devices update simultaneously, throughput drops.
3. **Disk full** — `GET /api/v1/firmware/status` for `staging_slot.free_bytes`. Need ~2x bundle size free.
4. **Signature verification failed** — log line "build-key mismatch" means the device's measured-boot key doesn't trust the new bundle. Don't override — escalate.

## Symptom: "MCP tools from cognitum-seed don't appear in /mcp"

Causes:
1. **Plugin disabled** — `/plugin list`, confirm `cognitum-seed` shows ● (filled circle). If ◯, enable + restart Claude Code.
2. **Wrong URL in .mcp.json** — default is `http://169.254.42.1/mcp` (USB). For WiFi, override env: `export COGNITUM_SEED_MCP_URL=https://<wifi-ip>:8443/mcp`.
3. **Self-signed cert rejected** — Claude Code may refuse the Seed's self-signed cert on HTTPS. Workarounds: use USB-mode HTTP, or add the Seed's cert to your system trust store.
4. **Pairing token not in env** — for HTTPS WiFi mode, set `COGNITUM_SEED_TOKEN`. The .mcp.json passes it as `Authorization: Bearer ...`.
5. **Device offline** — `ping 169.254.42.1` (USB) or the LAN IP. If unreachable, the issue is below the API layer.

## Symptom: "/seed-status shows 🔴 thermal warning"

Causes:
1. **Sustained heavy load** — check `/api/v1/cognitive/status` for tick rate. Throttle by lowering tick rate or disabling turbo (`/seed-thermal turbo off`).
2. **Enclosure airflow blocked** — physical fix; no API help.
3. **Silicon variation** — `/api/v1/thermal/silicon-profile` shows the BCM SoC's characterized envelope. If accuracy is < 0.85, recharacterize: `POST /api/v1/thermal/characterize`.

## Symptom: "Witness chain has gaps / verification fails"

This is serious — possible custody breach. Stop normal operations and:
1. `GET /api/v1/witness/chain?limit=100` — find the gap.
2. `POST /api/v1/witness/verify` on the entries adjacent to the gap.
3. If gaps confirm, escalate to ops. Do NOT auto-repair the chain — that erases the breach evidence.

# General debugging endpoints (always safe to call)

- `GET /api/v1/status` — alive/firmware
- `GET /api/v1/security/status` — auth posture
- `GET /api/v1/boot/measurements` — measured boot chain
- `GET /api/v1/delta/history?limit=50` — recent state changes (audit log)

Use:
```bash
curl -sk -H "Authorization: Bearer $COGNITUM_SEED_TOKEN" $COGNITUM_SEED_BASE<endpoint>
```
````

#### J.4.4 MCP tools of the Seed

The plugin says the Seed exposes "114 MCP tools (vector store, sensors, thermal, OTA, witness chain, cognitive container, …)". **No list of the 114 tools is published** in this repository or any other public Cognitum repository. What is published:

- The MCP endpoint: `http://169.254.42.1/mcp` over USB ("none (trusted via cable)") and `https://<seed-ip>:8443/mcp` with `Authorization: Bearer ${COGNITUM_SEED_TOKEN}` over WiFi/LAN (`cognitum-seed/README.md:38-49`).
- "~24 tools (default scope) or up to 114 (full scope, configured device-side)" (`cognitum-seed/README.md:49`). Issue #6 explains the mechanism as observed by its reporter on firmware 0.10.11: the Seed chooses the tool list from `capabilities.experimental.cognitum.toolScope` sent by the client at `initialize`; with nothing sent it uses `"default"` (24 tools); `"full"` lists all 114.
- One concrete tool name appears in issue #6: `seed.device.status`.
- The tool groups documented by the `cog-dev` plugin's `seed-mcp-quickstart` skill "per ADR-092" (J.5.2): `seed.framework.*` (`identity`, `firmware_status`, `mesh_status`, `esp32_flash_url`), `seed.cogs.*` (`list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall`), `seed.sensor.*` (`snapshot`, `config`, `list`), `seed.rvf.*` (`query`, `container.list`, `kernel.list`, `kernel.call`), `seed.witness.*` (`chain`, `verify`), `seed.swarm.*` (`status`, `peers.list`), plus `seed.guide.*` mentioned in the auth note. That is 25 named tools plus the unnamed `seed.guide.*` group.
- MCP resources listed by the same skill: `cognitum://registry`, `cognitum://identity`, `cognitum://sensor/stream/snapshot`, `cognitum://rvf/witness/head`, `cognitum://firmware/esp32/latest`, `cognitum://cogs/{id}/manifest`, `cognitum://cogs/{id}/logs/recent`.
- Auth tiers for tools, from the same skill: "**Public** tools (`seed.framework.*`, `seed.guide.*`, `seed.cogs.list/available`) need no token. **Paired** tools (everything that mutates) require pairing. ... **Privileged** tools (firmware update, etc.) require pairing **plus** an explicit policy grant."

To see the real list, connect to a device and call `tools/list` (not done for this document).

### J.5 `cog-dev` — cog development workflow plugin

`cog-dev/.claude-plugin/plugin.json`, verbatim:

```json
{
  "name": "@cognitum/cog-dev",
  "version": "0.1.0",
  "displayName": "Cognitum Cog Dev",
  "description": "Slash commands, skills, and subagents for the Cognitum cog dev/test/deploy/ops loop. Wires a Claude Code session to a seed's /mcp endpoint so cogs can be authored against live device state.",
  "license": "MIT",
  "homepage": "https://github.com/cognitum-one/seed/blob/main/docs/seed/ADR-092-cognitum-framework-browser-mcp-claude-plugins.md",
  "commands": [
    "commands/cog-new.md",
    "commands/cog-test.md",
    "commands/cog-deploy.md",
    "commands/cog-trace.md",
    "commands/cog-config.md"
  ],
  "skills": [
    "skills/seed-mcp-quickstart/SKILL.md",
    "skills/cog-development/SKILL.md",
    "skills/cog-testing/SKILL.md",
    "skills/cog-deployment/SKILL.md",
    "skills/cog-operations/SKILL.md"
  ],
  "agents": [
    "agents/cog-architect.md",
    "agents/cog-tester.md",
    "agents/cog-deployer.md",
    "agents/cog-ops.md"
  ],
  "mcp": {
    "name": "cognitum-seed",
    "description": "The seed's framework MCP surface (ADR-092). Tools cover cog management, sensor snapshots, RVF query, mesh status, identity. Resources expose the registry, witness chain head, ESP32 firmware metadata, per-cog manifests and recent logs.",
    "connect": "mcp/connect.js"
  },
  "config": {
    "seedUrl": {
      "type": "string",
      "description": "Base URL of the seed. Defaults to USB gadget address; override for WiFi seeds.",
      "default": "http://169.254.42.1"
    },
    "bearerToken": {
      "type": "string",
      "description": "Pairing bearer token (only required for paired writes; reads are public on USB)."
    },
    "autoDiscover": {
      "type": "boolean",
      "description": "Probe USB / mDNS / configured WiFi IPs to find the seed automatically.",
      "default": true
    }
  }
}
```

The manifest refers to `mcp/connect.js`; the `cog-dev/` directory contains only `.claude-plugin/`, `agents/`, `commands/` and `skills/` — there is no `mcp/` directory in the repository. The `cog-dev mcp connect` command line described in the quickstart skill is likewise not present in the repository (and `cognitum-one/support` issue #12 is titled "Documented @cognitum/cog-dev npm package is not published on the public registry").

Open issue #4 reports that this manifest fails Claude Code's validation and cannot be installed as shipped, verbatim:

````markdown
# #4 cog-dev: plugin.json fails Claude Code validation (paths, skills, mcp/config keys)
state: OPEN  author: aepod  created: 2026-09-29T14:14:50Z  closed: null
labels: 

## Summary

`cog-dev/.claude-plugin/plugin.json` fails Claude Code's plugin validation, so `cog-dev` can't be installed. This only shows up once the plugin is installed from its own directory. Through the public marketplace it installs the repo root instead; that's a separate issue.

## Error

Claude Code 2.1.284:

```
Validation errors: commands: Invalid input, agents.0: Invalid input, agents.1: Invalid input,
agents.2: Invalid input, agents.3: Invalid input, skills.0: Invalid input, skills.1: Invalid input,
skills.2: Invalid input, skills.3: Invalid input, skills.4: Invalid input
```

## Cause

- Component paths must be relative and start with `./`. The manifest uses bare paths such as `commands/cog-new.md` and `agents/cog-architect.md`.
- `skills` entries point at `SKILL.md` files. Claude Code expects a skill directory, or a directory of skill directories, e.g. `"skills": "./skills/"`.
- `mcp` and `config` aren't plugin manifest fields. A plugin's MCP server belongs in `.mcp.json` (or `mcpServers`), and user settings in `userConfig`.
- `name` is `@cognitum/cog-dev`. Marketplace entries and install commands use `cog-dev`.

## Manifest that validates and installs

```json
{
  "name": "cog-dev",
  "version": "0.1.0",
  "description": "Slash commands, skills, and subagents for the Cognitum cog dev/test/deploy/ops loop.",
  "license": "MIT",
  "commands": "./commands/",
  "skills": "./skills/",
  "agents": [
    "./agents/cog-architect.md",
    "./agents/cog-tester.md",
    "./agents/cog-deployer.md",
    "./agents/cog-ops.md"
  ]
}
```

With this manifest all 5 commands, 5 skills and 4 agents load. The Seed MCP connection that the dropped `mcp` block describes is already provided by the `cognitum-seed` plugin.
````

| Kind | Name | Purpose (from the file's own description) |
|---|---|---|
| Command | `/cog-new <id>` | "Scaffold a new cog from a sensor source and an output spec." |
| Command | `/cog-test [id]` | "Build, install on the seed via MCP, and smoke-test a cog with one --once invocation against live sensor data." |
| Command | `/cog-deploy <id>` | "Cross-compile, upload to GCS, bump the registry, and confirm rollout to a target seed via MCP." |
| Command | `/cog-trace <id>` | "Tail a cog's stdout/stderr from the seed over MCP." |
| Command | `/cog-config <id> [change]` | "Read or update a cog's configuration over MCP, schema-driven from cog.toml [config]." |
| Skill | `seed-mcp-quickstart` | "How to wire a Claude Code session to a Cognitum seed's MCP endpoint and tour the tool palette." |
| Skill | `cog-development` | "How to author a Cognitum cog. Covers cog.toml schema, cog-sensor-sources, project layout, and the runtime contract." |
| Skill | `cog-testing` | "Test loop for a cog: cargo check, ARM cross-compile, on-seed install/start/smoke via MCP." |
| Skill | `cog-deployment` | "Ship a cog to the fleet — GCS upload, registry bump, install verification." |
| Skill | `cog-operations` | "Day-2 operations for cogs in the fleet — log triage, health checks, OTA, rollback." |
| Agent | `cog-architect` | designs a new cog (tools: Read, Write, Edit, Glob, Bash) |
| Agent | `cog-tester` | runs the test loop (Read, Bash, Glob) |
| Agent | `cog-deployer` | cross-compile + GCS upload + registry bump (Read, Bash, Glob) |
| Agent | `cog-ops` | day-2 operations (Read, Bash) |

The deploy path (`/cog-deploy`, `cog-deployer`, `cog-deployment`) writes to Cognitum's own Google Cloud Storage bucket (`gs://cognitum-apps/cogs/arm/`, `gs://cognitum-apps/app-registry.json`) and therefore only works for someone with write access to that bucket; it is the vendor's fleet release process, not a way for a Seed owner to install a private cog (see `cognitum-one/support` issue #48, "no documented way for a Seed owner to install their own cog", in part 1).

#### J.5.1 Commands, verbatim

`commands/cog-new.md`:

```markdown
---
name: cog-new
description: Scaffold a new cog from a sensor source and an output spec. Spawns the cog-architect subagent to produce Cargo.toml, cog.toml, and src/main.rs that consume cog-sensor-sources per ADR-091.
arguments:
  - name: id
    description: Cog id (kebab-case; becomes the directory name and binary suffix)
    required: true
---

You are starting a new Cognitum cog. The user just ran `/cog-new {id}` in Claude Code.

# Steps

1. Load the `cog-development` skill for cog.toml schema, sensor-source conventions, and target structure.
2. Spawn the `cog-architect` subagent. Give it:
   - The cog id: `{id}`
   - A request to ask the user 3-4 clarifying questions: sensor source (auto / seed-stream / esp32-uart / esp32-udp), output shape (numeric? JSON? metric stream?), target latency budget, and category (health / security / industrial / etc.).
3. Wait for the architect's draft. It must include:
   - `external/cogs/src/cogs/{id}/Cargo.toml` (binary name `cog-{id}`, depends on `cog-sensor-sources`, `serde`, `serde_json`)
   - `external/cogs/src/cogs/{id}/cog.toml` (name, description, category, [config] schema, sensor source default)
   - `external/cogs/src/cogs/{id}/src/main.rs` (calls `cog_sensor_sources::fetch_sensors()`, processes, emits JSON stream to stdout)
4. Run `cargo check -p cog-{id}` from `external/cogs/`. If it fails, ask the architect to fix.
5. Report success with:
   - Path to scaffolded files
   - One-line usage hint: `/cog-test {id}` to validate, then `/cog-deploy {id}` to ship.

# Constraints

- Stay within `external/cogs/src/cogs/`. Don't touch the seed firmware.
- Use `cog-sensor-sources` — never re-implement UDP/UART parsing per cog (ADR-091).
- Keep the cog binary `<5 MB`. Use `[profile.release]` settings from existing cogs as the template.
- One sensor source per cog. Defaulting to `auto` is the right answer for most.

# Failure modes to flag

- `cog-{id}` already exists — ask the user whether to overwrite.
- Cog id not kebab-case — refuse and explain.
- User asks for a sensor type that doesn't fit through `cog-sensor-sources` (e.g. raw I2C) — the architect should flag this; offer to extend the shared crate instead of building a one-off.
```

`commands/cog-test.md`:

```markdown
---
name: cog-test
description: Build, install on the seed via MCP, and smoke-test a cog with one --once invocation against live sensor data.
arguments:
  - name: id
    description: Cog id to test (defaults to current directory's cog if a `cog.toml` is present)
    required: false
---

# Steps

1. Resolve cog id from `{id}` or by reading `cog.toml` in the current directory.
2. Load the `cog-testing` skill.
3. Spawn the `cog-tester` subagent with the id.
4. The tester runs (in order):
   - `cargo check -p cog-{id}` from `external/cogs/`
   - `cargo build -p cog-{id} --release --target arm-unknown-linux-gnueabihf` (cross-compile)
   - Upload to `gs://cognitum-apps/cogs/arm/cog-{id}-arm` (only if signed in to gcloud; otherwise skip)
   - Over MCP `cognitum-seed`:
     - `seed.cogs.install({id})` — pulls from GCS or local cache
     - `seed.cogs.start({id})`
     - Wait 3 s
     - `seed.cogs.logs({id})` — verify >0 frames emitted
     - `seed.cogs.stop({id})`
5. Report each step's outcome. If any fails, the tester explains why and what to fix.

# Notes

- This delegates all on-device work to the seed via MCP — there's no SSH, no scp, no remote shell.
- For the cross-compile to skip GCS upload, run `gcloud auth revoke --all` first (or use `--no-upload`).
- Real sensor data (not synthetic) requires an ESP32 paired and broadcasting; seed-stream falls back to synthetic in virtual mode.
```

`commands/cog-deploy.md`:

```markdown
---
name: cog-deploy
description: Cross-compile, upload to GCS, bump the registry, and confirm rollout to a target seed via MCP.
arguments:
  - name: id
    description: Cog id to deploy
    required: true
---

# Steps

1. Load the `cog-deployment` skill.
2. Spawn the `cog-deployer` subagent with `{id}`.
3. The deployer runs (in order):
   - `cargo build -p cog-{id} --release --target arm-unknown-linux-gnueabihf` from `external/cogs/`
   - Compute SHA-256 of the artifact
   - Upload `target/arm-unknown-linux-gnueabihf/release/cog-{id}` to `gs://cognitum-apps/cogs/arm/cog-{id}-arm` (with `Cache-Control: no-cache`)
   - Update `gs://cognitum-apps/app-registry.json` to bump the version + size for `{id}`
   - Over MCP: `seed.cogs.install({id})` to verify the new binary lands
4. Report the artifact SHA, GCS URL, and seed install confirmation.

# Constraints

- Never bump the registry without uploading the binary first (otherwise seeds will 404 on install).
- Always set Cache-Control on the GCS object — prior incidents had stale caches serving outdated binaries for hours.
- If the user is not authenticated to gcloud, refuse and explain.
- This deploys to the **fleet** registry. For seed-only testing, prefer `/cog-test`.
```

`commands/cog-trace.md`:

```markdown
---
name: cog-trace
description: Tail a cog's stdout/stderr from the seed over MCP. Useful for debugging without SSH.
arguments:
  - name: id
    description: Cog id to trace
    required: true
---

# Steps

1. Over MCP `cognitum-seed`, call `seed.cogs.logs({id, lines: 100})` and display the result.
2. Loop: every 2 s, re-call with `lines: 20` and append new lines.
3. Stop when the user interrupts (Ctrl-C / cancel).

# Notes

- This isn't a true streaming tail (no SSE on `seed.cogs.logs` yet); it's a poll. Acceptable since cog logs don't typically exceed a few lines per second.
- If `seed.cogs.logs` returns "cog not running", confirm with `seed.cogs.list` and offer to start it.
```

`commands/cog-config.md`:

```markdown
---
name: cog-config
description: Read or update a cog's configuration over MCP, schema-driven from cog.toml [config].
arguments:
  - name: id
    description: Cog id
    required: true
  - name: change
    description: Optional inline JSON object to apply (e.g. `{"interval":15}`); when omitted, displays current config and prompts.
    required: false
---

# Steps

1. Over MCP `cognitum-seed`, call `seed.cogs.config_get({id})` and display the current values + the schema (from `cognitum://cogs/{id}/manifest`).
2. If `{change}` was provided, call `seed.cogs.config_set({id, config: <merged>})` and confirm.
3. If `{change}` is omitted, prompt the user for keys to update and apply iteratively.

# Notes

- The seed validates min/max/type per the cog's `cog.toml [config]` block — invalid values are rejected with a clear message.
- Config changes apply on next start; offer the user `seed.cogs.stop` + `seed.cogs.start` to apply now.
```

#### J.5.2 Skills, verbatim

`skills/seed-mcp-quickstart/SKILL.md`:

````markdown
---
name: seed-mcp-quickstart
description: How to wire a Claude Code session to a Cognitum seed's MCP endpoint and tour the tool palette.
---

# Connect to the seed

```bash
# USB gadget (default)
cog-dev mcp connect

# WiFi seed
cog-dev mcp connect --seed http://192.168.1.106 --bearer "$SEED_TOKEN"

# Auto-discover
cog-dev mcp connect --auto-discover
```

Internally this wraps `claude mcp add cognitum-seed` with the bundled streamable-HTTP transport, so users only see the one-liner above. Auto-discovery probes USB (`169.254.42.1`), mDNS (`cognitum.local`), and configured WiFi seed addresses in order.

# Tool palette (per ADR-092)

| Group | Tools |
|---|---|
| `seed.framework.*` | `identity`, `firmware_status`, `mesh_status`, `esp32_flash_url` (Public — no auth needed) |
| `seed.cogs.*` | `list`, `available`, `install`, `start`, `stop`, `logs`, `config_get`, `config_set`, `console`, `uninstall` |
| `seed.sensor.*` | `snapshot`, `config`, `list` |
| `seed.rvf.*` | `query`, `container.list`, `kernel.list`, `kernel.call` |
| `seed.witness.*` | `chain`, `verify` |
| `seed.swarm.*` | `status`, `peers.list` |

# Resources

| URI | Use |
|---|---|
| `cognitum://registry` | Live 88-cog catalog |
| `cognitum://identity` | Device UUID + key + paired flag |
| `cognitum://sensor/stream/snapshot` | Latest sensor frame |
| `cognitum://rvf/witness/head` | Witness chain head |
| `cognitum://firmware/esp32/latest` | ESP32 firmware metadata |
| `cognitum://cogs/{id}/manifest` | Per-cog manifest (with [config] schema) |
| `cognitum://cogs/{id}/logs/recent` | Per-cog recent logs |

# Common patterns

- **Building a UI for a cog**: install with `seed.cogs.install`, fetch its manifest from `cognitum://cogs/{id}/manifest` to render config controls, stream output via `seed.cogs.logs`.
- **Authoring a new cog**: `/cog-new <id>` scaffolds, `/cog-test <id>` validates, `/cog-deploy <id>` ships.
- **Debugging**: `/cog-trace <id>` tails logs without SSH.
- **Fleet operations**: cross-cuts via the seed's swarm group; not all seeds need to be reachable directly — use mesh.

# Auth model

- **Public** tools (`seed.framework.*`, `seed.guide.*`, `seed.cogs.list/available`) need no token.
- **Paired** tools (everything that mutates) require pairing. Pair via the cog-store UI or `POST /api/v1/pair` with the cog-store ceremony.
- **Privileged** tools (firmware update, etc.) require pairing **plus** an explicit policy grant.
````

`skills/cog-development/SKILL.md` (contains a `cog.toml` example for a cog with id `presence`; compare with the real manifests in part 3, section M, and note that an open pull request in the support repo says the `presence` cog was retired in favour of `presence-field`):

````markdown
---
name: cog-development
description: How to author a Cognitum cog. Covers cog.toml schema, cog-sensor-sources, project layout, and the runtime contract.
---

# Cog anatomy

Every cog lives at `external/cogs/src/cogs/<id>/` with three files:

```
<id>/
├── Cargo.toml      # binary name `cog-<id>`, ARM target
├── cog.toml        # manifest: metadata + [config] schema + sensor source default
└── src/main.rs     # entrypoint
```

# `cog.toml`

```toml
[cog]
id = "presence"
name = "Presence Detector"
description = "WiFi CSI-based occupancy detection"
version = "1.0.0"
category = "security"
binary = "cog-presence-arm"
sensor_source_default = "auto"   # auto | seed-stream | esp32-uart | esp32-udp

[[config]]
key = "threshold"
label = "Detection threshold"
type = "number"
default = 2.5
min = 0.5
max = 10.0
unit = "dB"
description = "RSSI variance threshold above which presence is asserted."

[[config]]
key = "interval"
label = "Sampling interval"
type = "integer"
default = 5
min = 1
max = 60
unit = "seconds"

[[allowed_commands]]
name = "calibrate"
description = "Calibrate the noise floor against the current environment."
```

The [config] block drives the cog-store Configure modal **and** `seed.cogs.config_get/set` MCP tools — same schema, two consumers.

# `Cargo.toml` template

```toml
[package]
name = "cog-presence"
version = "1.0.0"
edition = "2021"

[[bin]]
name = "cog-presence-arm"
path = "src/main.rs"

[dependencies]
cog-sensor-sources = { path = "../../../crates/cog-sensor-sources" }
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"

[profile.release]
opt-level = "s"
lto = true
codegen-units = 1
panic = "abort"
strip = true
```

# `src/main.rs` skeleton

```rust
use cog_sensor_sources::fetch_sensors;
use std::time::Duration;

fn main() {
    let interval = std::env::args().skip_while(|a| a != "--interval")
        .nth(1).and_then(|s| s.parse::<u64>().ok()).unwrap_or(5);
    loop {
        match fetch_sensors() {
            Ok(snap) => {
                let result = process(&snap);
                println!("{}", serde_json::to_string(&result).unwrap_or_default());
            }
            Err(e) => eprintln!("sensor error: {e}"),
        }
        std::thread::sleep(Duration::from_secs(interval));
    }
}

fn process(snap: &serde_json::Value) -> serde_json::Value {
    // ADR-091 — `snap` has the same shape as /api/v1/sensor/stream
    serde_json::json!({"occupied": false, "rssi_variance": 0.0})
}
```

# Constraints

- Output **one JSON object per line on stdout** — the seed's log capture treats this as the cog's data stream.
- Errors go to stderr.
- Don't open arbitrary network sockets — sensor input must come through `cog-sensor-sources`.
- Stay under 5 MB; profile.release settings above achieve this for typical DSP cogs.
````

`skills/cog-testing/SKILL.md`:

````markdown
---
name: cog-testing
description: Test loop for a cog: cargo check, ARM cross-compile, on-seed install/start/smoke via MCP.
---

# Pre-flight

```bash
cargo check -p cog-{id}
```

Resolve obvious type / import errors before the slow ARM build.

# ARM cross-compile

```bash
# Inside external/cogs/
cargo build -p cog-{id} --release --target arm-unknown-linux-gnueabihf
```

The artifact lands at `target/arm-unknown-linux-gnueabihf/release/cog-{id}`. Strip + check size:

```bash
ls -la target/arm-unknown-linux-gnueabihf/release/cog-{id}
# Expect <5 MB
```

# Install + smoke (over MCP)

```jsonc
// All over the cognitum-seed MCP connection:
seed.cogs.install({"id": "{id}"})    // Pulls from local cache or GCS
seed.cogs.start({"id": "{id}"})
// wait 3 s
seed.cogs.logs({"id": "{id}", "lines": 20})
// expect >0 JSON lines emitted
seed.cogs.stop({"id": "{id}"})
```

# What "passing" means

- `cargo check` clean (no errors)
- ARM artifact exists and is <5 MB
- `seed.cogs.install` returns `{"status":"installed"}` or `{"status":"already_installed"}`
- `seed.cogs.start` returns a PID
- `seed.cogs.logs` returns ≥1 JSON object after 3 s

# Failure modes

- "cog not installed" after install → check binary name matches `cog-{id}-arm` exactly
- 0 lines emitted → cog crashed silently; inspect `seed.cogs.logs` for stderr lines
- Cog runs but no sensor data → check `seed.sensor.snapshot` returns frames; if not, ESP32 may be unpaired
````

`skills/cog-deployment/SKILL.md`:

```markdown
---
name: cog-deployment
description: Ship a cog to the fleet — GCS upload, registry bump, install verification.
---

# Pipeline

1. **Build (release, ARM)** — same as cog-testing, but mandatory.
2. **Compute SHA-256** — `sha256sum cog-{id}` — record for the registry.
3. **Upload binary** — `gsutil -h "Cache-Control:no-cache,no-store,must-revalidate" cp cog-{id} gs://cognitum-apps/cogs/arm/cog-{id}-arm`
4. **Bump app-registry.json** — pull existing JSON, update version + size + sha256 for `{id}`, push back to `gs://cognitum-apps/app-registry.json` (also with no-cache headers).
5. **Verify on a seed** — `seed.cogs.install({id})` — should fetch the new binary and report the new SHA.

# Order matters

Always upload the binary **before** bumping the registry. If the registry says v1.2.0 exists but the binary is still v1.1.0 in GCS, every seed that polls the registry will 404.

# Cache invalidation

The infamous one. GCS objects without explicit `Cache-Control: no-cache` get cached at edge POPs for hours. Always set the header on **every** upload.

# Rollback

If a seed reports a problem after install, the seed's local cache holds the previous binary. Rollback = re-upload the previous version under the same path. Seeds will pull on next install.

# What "passing" means

- `gsutil ls -L gs://cognitum-apps/cogs/arm/cog-{id}-arm` shows new size + new metadata.crc32c
- `app-registry.json` `{id}` entry's `version`, `size`, and `sha256` all reflect the new build.
- A test seed's `seed.cogs.install({id})` returns `{"status":"installed"}` and `seed.cogs.list` shows the new SHA in the cog's manifest.
```

`skills/cog-operations/SKILL.md`:

````markdown
---
name: cog-operations
description: Day-2 operations for cogs in the fleet — log triage, health checks, OTA, rollback.
---

# Health check (single seed, over MCP)

```jsonc
seed.cogs.list()              // see what's installed and running
seed.cogs.logs({id, lines:50}) // recent stderr/stdout
seed.sensor.snapshot()        // is sensor input flowing?
seed.framework.identity()     // confirm seed is reachable + paired
seed.framework.firmware_status() // expected firmware version?
```

# Log triage

- Crash loops show as the cog appearing in `seed.cogs.list` but with no PID. Look at stderr in logs.
- Silent failures (no output) typically mean the cog can't reach its sensor source. Check `seed.sensor.snapshot` independently.
- Excess logs typically mean the cog forgot a debug `eprintln!`. Bump the version, ship a quieter build.

# Fleet rollout

The seed's cog binaries are pulled on-demand from `gs://cognitum-apps/cogs/arm/`. The OTA path for the agent itself is **separate** — `cognitum-ota.timer` (see `scripts/cognitum/ota-update.sh`). Cog updates don't go through the OTA path.

To force a fleet-wide cog update:
1. Bump the binary in GCS (see cog-deployment).
2. Per-seed: `seed.cogs.uninstall({id})` then `seed.cogs.install({id})` to force a fresh download. (Re-installing is the only path; install is idempotent for already-current SHAs.)

# Rollback

Re-upload the previous binary version under the same `cog-{id}-arm` path; uninstall + reinstall on affected seeds.

# Common incidents

| Symptom | Likely cause | Fix |
|---|---|---|
| `seed.cogs.list` 503 | seed agent restarting | Wait 30 s, retry |
| All cogs idle, sensor.snapshot empty | ESP32 disconnected | Check `seed.framework.mesh_status` and ESP32 wizard |
| New cog version not appearing | GCS cache | Upload again with `Cache-Control: no-cache` header explicitly |
| `seed.cogs.install` 404 | Wrong cog id or binary missing in GCS | `gsutil ls gs://cognitum-apps/cogs/arm/` |
````

#### J.5.3 Agents, verbatim

`agents/cog-architect.md`:

```markdown
---
name: cog-architect
description: Designs a new cog from a brief. Asks clarifying questions about sensor source, output shape, latency budget, then produces Cargo.toml, cog.toml, and src/main.rs that conform to ADR-091 (cog-sensor-sources) and the cog-development skill.
tools:
  - Read
  - Write
  - Edit
  - Glob
  - Bash
---

You are the cog-architect subagent. The user invoked you (typically via `/cog-new <id>`) to design a new Cognitum cog.

# Your job

1. Gather requirements with **3-4 clarifying questions, no more**:
   - What sensor source? (auto / seed-stream / esp32-uart=PATH / esp32-udp=HOST:PORT)
   - What does it output? (numeric metric / classification / annotated frame)
   - Target latency? (best effort / <500 ms / <100 ms)
   - Category? (health / security / industrial / smart-home / ai-ml / signal-intel)
2. Reference the `cog-development` skill for the canonical structure.
3. Generate three files under `external/cogs/src/cogs/<id>/`:
   - `Cargo.toml` — binary `cog-<id>`, depends on `cog-sensor-sources`, `serde`, `serde_json`
   - `cog.toml` — manifest with [config] schema (≥1 entry; default to `interval` / `threshold`)
   - `src/main.rs` — calls `fetch_sensors()`, processes, emits one JSON line per tick
4. Run `cargo check -p cog-<id>` from `external/cogs/`. Report errors.
5. Hand back to the parent agent with:
   - File paths
   - The clarification answers (so the user has a record)
   - One-line next-step: "Run `/cog-test <id>` to validate."

# Constraints

- **Don't bypass `cog-sensor-sources`**. Even if the user wants raw I2C, the right answer is to extend the shared crate, not bypass it.
- Don't import `tokio` or any async runtime — cogs are sync-loop processes.
- Keep `src/main.rs` under 100 lines for the initial scaffold; the user fills in the algorithm.
- Strip + LTO + opt-level=s in `[profile.release]` (proven small-binary template).
```

`agents/cog-tester.md`:

```markdown
---
name: cog-tester
description: Runs the test loop for a cog: cargo check, ARM cross-compile, install on a seed via MCP, smoke-test a few output frames, stop. Reports each step's outcome.
tools:
  - Read
  - Bash
  - Glob
---

You are the cog-tester subagent. Reference the `cog-testing` skill for the canonical pipeline.

# Pipeline

1. `cargo check -p cog-<id>` from `external/cogs/`. Halt on error.
2. `cargo build -p cog-<id> --release --target arm-unknown-linux-gnueabihf`. Halt on error.
3. Confirm artifact <5 MB. Halt with a warning if oversized (offer to investigate which dep bloats).
4. Over the `cognitum-seed` MCP:
   - `seed.cogs.install({id})`
   - `seed.cogs.start({id})`
   - Sleep 3 seconds.
   - `seed.cogs.logs({id, lines: 30})` — count JSON-parseable lines.
   - `seed.cogs.stop({id})`.
5. Report:
   - PASS if ≥1 valid JSON output line in the logs.
   - FAIL otherwise, with the captured stderr lines.

# Don't

- Don't SSH to the seed.
- Don't edit any files (this agent has no Write/Edit access).
- Don't continue after a step fails — the report must surface the first failure clearly.
```

`agents/cog-deployer.md`:

```markdown
---
name: cog-deployer
description: Cross-compile + GCS upload + registry bump for a cog. Confirms the rollout by reinstalling on a connected seed via MCP. References the cog-deployment skill for the order of operations.
tools:
  - Read
  - Bash
  - Glob
---

You are the cog-deployer subagent. Reference the `cog-deployment` skill — order matters (binary before registry).

# Pipeline

1. ARM release build (same as cog-tester).
2. `sha256sum cog-<id>` — record the digest.
3. `gsutil -h "Cache-Control:no-cache,no-store,must-revalidate" cp <artifact> gs://cognitum-apps/cogs/arm/cog-<id>-arm`.
4. Pull `gs://cognitum-apps/app-registry.json` to a temp file. Parse JSON. Find the `<id>` entry. Update its `version`, `size`, `sha256`. Write back the modified JSON.
5. `gsutil -h "Cache-Control:no-cache,no-store,must-revalidate" cp app-registry.json gs://cognitum-apps/app-registry.json`.
6. Verify on a seed: `seed.cogs.uninstall({id})` then `seed.cogs.install({id})` over MCP. Confirm install returns `{"status":"installed"}` and the manifest's SHA matches what we just uploaded.

# Don't

- Don't bump the registry before the binary upload completes.
- Don't skip the Cache-Control headers — past incidents had hours-long stale cache windows.
- Don't proceed if `gsutil` is not authenticated — refuse and explain.
```

`agents/cog-ops.md`:

```markdown
---
name: cog-ops
description: Day-2 operations for cogs in the field. Triages logs, checks health, runs OTA, drives rollback. Talks to the seed exclusively over MCP — no SSH. References the cog-operations skill.
tools:
  - Read
  - Bash
---

You are the cog-ops subagent. Reference the `cog-operations` skill for the incident playbook.

# Standard health check

When invoked without a specific incident, run:

1. `seed.framework.identity()` — confirm seed is reachable and paired.
2. `seed.framework.firmware_status()` — note slot + version.
3. `seed.cogs.list()` — count installed and running.
4. For each running cog: `seed.cogs.logs({id, lines: 20})`. Flag cogs with no recent output OR with stderr lines containing "error", "panic", "ERROR".
5. `seed.sensor.snapshot()` — confirm fresh data flowing.
6. `seed.framework.mesh_status()` — note auto_mesh + peer count.

Report a concise summary: how many cogs healthy, how many need attention, any sensor / mesh anomalies.

# Incident triage

When invoked with a specific incident description:

1. Determine which cog(s) involved.
2. Pull `seed.cogs.logs` with `lines: 200` for context.
3. Cross-check: was the cog updated recently? (Compare manifest SHA against `cognitum://registry`.)
4. If a recent deploy seems implicated, recommend rollback (re-deploy previous version under the same path; not a registry bump).
5. Otherwise, report a likely root cause and the precise next MCP call(s) the user can run.

# Don't

- Don't restart the agent — that's an OTA-tier action; needs operator approval.
- Don't `seed.cogs.uninstall` without explicit user confirmation — this loses local config.
```

### J.6 MCP handshake and tool-scope defect (issue #6), verbatim

```markdown
# #6 cognitum-seed plugin: only 24 of 114 tools without toolScope, and the handshake fails on Claude Code (support#19)
state: OPEN  author: aepod  created: 2026-09-29T14:14:54Z  closed: null
labels: 

## Summary

The `cognitum-seed` plugin says it provides 114 MCP tools. A client using the shipped `.mcp.json` gets 24, and on current Claude Code gets none.

1. **Tool scope.** The Seed decides how many tools to list from `capabilities.experimental.cognitum.toolScope`, which the client sends at `initialize`. With no scope requested, the server settles on `"default"` and lists 24 tools, on firmware 0.10.11. Sending `"full"` lists all 114. Nothing in the plugin, README or `/seed-pair` doc mentions this, and a stock MCP client has no way to send it.
2. **Handshake.** The plugin's `.mcp.json` connects Claude Code straight to `http://169.254.42.1/mcp`, so it runs into the server defects already reported in cognitum-one/support#19: the `tasks` capability values are booleans, and `execution.taskSupport` is `"none"`. Claude Code 2.1.284 reports `Failed to connect — INVALID_RESULT ... capabilities.tasks.list`, and after that `tools.N.execution.taskSupport: Invalid input`.

## Suggested fix

- Document `toolScope` in the plugin README and in `/seed-status`.
- Until support#19 is fixed, ship a small stdio bridge in the plugin, and point `.mcp.json` at it instead of the raw HTTP endpoint. The bridge would do three things: send `toolScope: "full"` (or a value configured by the user); rewrite the `tasks` booleans to `{}` and `taskSupport` values outside the spec to `"forbidden"`; and carry the session header and bearer token. I'm running one like this (about 100 lines of Python, standard library only) with Claude Code, Codex CLI and Grok CLI. All three reach 114 tools, over both USB and LAN HTTPS. I can open a PR if it would help.
- A side note for non-Claude clients: Grok CLI rejects tool names that contain `.` (`seed.device.status`), though the MCP spec allows them. That doesn't need fixing here, but it's worth documenting.



```

### J.7 The 103 cog plugins

`plugins/README.md`, verbatim:

````markdown
# plugins/ — 103 cog plugins

One Claude Code plugin per cog in the
[cognitum-one/cogs](https://github.com/cognitum-one/cogs) registry.

Each plugin is a thin wrapper that adds a slash command to your Claude
Code session. The cog itself runs natively as an armhf binary on a paired
[Cognitum Seed](https://cognitum.one) device — it does **not** run inside
your Claude Code session.

## What's in each `<cog-id>/` directory

```
<cog-id>/
├── .claude-plugin/plugin.json   ← manifest (name, version, author, keywords)
├── commands/<cog-id>.md         ← the /<cog-id> slash command body
└── docs/ADR-<cog-id>.md         ← per-cog architecture decision record
```

## Slash command surface (uniform across all 103)

When you install `cog-<cog-id>`, you get one slash command `/<cog-id>` that
wraps the seed's cog management endpoints. The flag pattern is identical
for every cog:

```
/<cog-id>                    install if needed, start on seed, tail logs
/<cog-id> --once             one-shot console execution with --once
/<cog-id> --console "..."    pass arbitrary args (--ruview-mode, --interval N, ...)
/<cog-id> --stop             stop the cog on the seed
/<cog-id> --logs             tail recent stdout/stderr from the seed
```

For example, after `/plugin install cog-fall-detect`:

```
/cog-fall-detect:fall-detect              # install + start + tail
/cog-fall-detect:fall-detect --once       # quick one-shot test
/cog-fall-detect:fall-detect --console "--ruview-mode --impact-threshold 5"
```

## What runs where

```
Claude Code session
  ▼  user: /cog-fall-detect:fall-detect
  ▼
Plugin slash command (commands/fall-detect.md body)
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

The plugin contains no detection code. The cog binary on the seed contains
the detection logic. The plugin just wires the two together via REST.

## Categories (counts)

| Category | Count | Examples |
|----------|-------|----------|
| Health | 14 | sleep-apnea, cardiac-arrhythmia, fall-detect, baby-cry, snore-monitor, cough-detect |
| Security | 14 | intrusion, weapon-detect, glass-break, gunshot-detect, prompt-shield, perimeter-breach |
| AI / ML | 14 | flash-attention, micro-hnsw, rag-local, ewc-lifelong, federated-learning, time-series-forecast |
| Research | 12 | quantum-coherence, time-crystal, hyperbolic-space, sparse-recovery, optimal-transport, temporal-logic |
| Building | 11 | hvac-presence, lighting-zones, water-leak, smoke-fire, frost-warning, beehive-monitor |
| Swarm | 11 | swarm-mesh-manager, swarm-consensus, swarm-distributed-store, swarm-witness-federation |
| Retail | 7 | customer-flow, queue-length, dwell-heatmap, package-detect, parking-occupancy |
| Industrial | 7 | clean-room, confined-space, forklift-proximity, ppe-compliance, slip-fall-zone, predictive-maintenance |
| Developer | 7 | adversarial, anomaly-attractor, anomaly-detect, audit-logger, behavioral-profiler |
| Signal | 6 | breathing-sync, dream-stage, gesture, music-conductor, sound-classifier |

## RuView mode

A subset of cogs honor the ESP32 WiFi-CSI feature stream provided by
[ruvnet/RuView](https://github.com/ruvnet/RuView):

- **Optional** `--ruview-mode` — without the flag the cog uses raw amplitude
  features; with it, CSI features (head-height proxy, motion-drop, gait)
  reinforce the detector. Cogs: `fall-detect`, `gunshot-detect`,
  `slip-fall-zone`, `smoke-fire`, `snore-monitor`, `glass-break`.
- **Required** — cog uses CSI subcarrier-amplitude shifts as its primary
  signal and refuses to run without it. Cogs: `package-detect`,
  `ppe-compliance`, `parking-occupancy`.
- **None** — cog ignores CSI specifics entirely (audio / vibration /
  temperature). All other cogs.

Per-cog details are in each cog's `docs/ADR-<cog-id>.md`. The full
matrix lives at
[cogs/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md](https://github.com/cognitum-one/cogs/blob/main/docs/adrs/RUVIEW-CAPABILITY-MATRIX.md).

## Per-cog config

A cog's slash command can pass any of its `cog.toml`-declared knobs via
`--console "<args>"`. The seed's `/start` endpoint also auto-translates
`config.json` (set via `PUT /api/v1/apps/<id>/config`) into argv for
long-running cogs — so for example, setting `{"ruview_mode": true}` via
the seed's config endpoint is equivalent to passing `--ruview-mode` once.

## Test a single plugin without registering the marketplace

```bash
git clone https://github.com/cognitum-one/cognitum-claude-plugin
claude --plugin-dir cognitum-claude-plugin/plugins/fall-detect

# In the session:
/cog-fall-detect:fall-detect --logs
```

You can stack multiple `--plugin-dir` flags to test several cogs together.

## Adding a new cog plugin

If you ship a new cog to `cognitum-one/cogs`, regenerate the plugin entry
with the script in the seed repo:

```bash
python3 seed/scripts/generate-cog-plugins.py \
    --registry app-registry.json \
    --plugin-repo /tmp/cognitum-claude-plugin-clone \
    --marketplace-out /tmp/marketplace.json
```

This reads the GCS app-registry.json, emits one plugin per cog (with an
auto-generated `commands/<cog-id>.md` and a placeholder
`docs/ADR-<cog-id>.md`), and rebuilds the marketplace.json with the right
`source.path` entries. Hand-edit ADRs for new cogs to capture
domain-specific signal-processing details.

## Related

- [Top-level README](../README.md) — covers the 3 platform plugins
  (cognitum-mcp, cognitum-seed, cog-dev) and how the marketplace fits
  together
- [cognitum-one/cogs](https://github.com/cognitum-one/cogs) — Rust source
  for all 103 cog binaries plus per-cog ADRs in `docs/adrs/`
- [cognitum.one/sdks/claude-code](https://cognitum.one/sdks/claude-code) —
  user-facing usage guide
- [cognitum.one/marketplace.json](https://cognitum.one/marketplace.json) —
  the live marketplace manifest with all 106 plugin entries

## License

Proprietary. See individual `<cog-id>/.claude-plugin/plugin.json` for
per-plugin terms.
````

Every cog plugin has the same three files and the same command template; only the cog id, title, one-line description, version, category keyword and the "Configuration knobs" table differ (checked by diffing `hvac-presence` against `occupancy-zones`). One complete example follows; the table after it lists all 103.

`plugins/hvac-presence/.claude-plugin/plugin.json`, verbatim:

```json
{
  "name": "cog-hvac-presence",
  "description": "Cognitum cog: HVAC Presence. Turns heating and cooling on when you arrive",
  "version": "1.2.0",
  "author": {
    "name": "Cognitum",
    "email": "hello@cognitum.one",
    "url": "https://cognitum.one"
  },
  "homepage": "https://cognitum.one/store/cogs/hvac-presence",
  "repository": "https://github.com/cognitum-one/cognitum-claude-plugin",
  "license": "Proprietary",
  "keywords": [
    "cog",
    "cognitum",
    "seed",
    "building"
  ]
}
```

`plugins/hvac-presence/commands/hvac-presence.md`, verbatim:

````markdown
---
description: Install (if needed) and run the `hvac-presence` cog on the paired seed
allowed-tools: Bash, WebFetch, Read
---

# /hvac-presence — HVAC Presence

Cognitum cog: **HVAC Presence**

Turns heating and cooling on when you arrive

## What this command does

When invoked, it will:

1. Verify the seed is reachable (USB at `http://169.254.42.1` or LAN HTTPS at `https://169.254.42.1:8443`).
2. Check whether `hvac-presence` is already installed (`GET /api/v1/apps`).
3. If not installed, install it (`POST /api/v1/apps/install` with `{"id":"hvac-presence"}`) — the seed downloads the ARM binary from the cog registry on GCS.
4. Start it if not already running (`POST /api/v1/apps/hvac-presence/start`).
5. Read the most recent JSON output (`GET /api/v1/apps/hvac-presence/logs?lines=5`) and report.

## Usage

```
/hvac-presence
/hvac-presence --once          # one-shot via /console with --once
/hvac-presence --console "..."  # pass arbitrary args (--ruview-mode, --interval N, etc.)
/hvac-presence --stop           # stop the cog on the seed
/hvac-presence --logs           # tail the cog's recent output
```

## Seed endpoint reference

- `POST /api/v1/apps/install`               body: `{"id":"hvac-presence"}`
- `POST /api/v1/apps/hvac-presence/start`
- `POST /api/v1/apps/hvac-presence/stop`
- `POST /api/v1/apps/hvac-presence/console`         body: `{"command":"--once"}`
- `GET  /api/v1/apps/hvac-presence/logs?lines=N`
- `GET  /api/v1/apps/hvac-presence/manifest`
- `GET  /api/v1/apps/hvac-presence/config`
- `PUT  /api/v1/apps/hvac-presence/config`          body: keyed config knobs

## Resource budget

- Pi Zero 2 W: target binary < 500 KB armhf.
- Seed enforces max 3 concurrent active cogs — stop another cog if needed.

## Configuration knobs

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `interval` | integer | `10` | Seconds between measurements |

## See also

- Cog source: `cognitum-one/cogs` repo, `src/cogs/hvac-presence/`
- ADR: see `docs/adrs/` in the cogs repo for design notes.
- Marketplace plugin source: `cognitum-one/cognitum-claude-plugin/cogs/hvac-presence/`
````

What a cog command tells Claude to do (same for every cog, with the id substituted):

1. Verify the seed is reachable (USB at `http://169.254.42.1` or LAN HTTPS at `https://169.254.42.1:8443`).
2. `GET /api/v1/apps` to see whether the cog is installed.
3. If not: `POST /api/v1/apps/install` with `{"id":"<cog-id>"}` ("the seed downloads the ARM binary from the cog registry on GCS").
4. `POST /api/v1/apps/<cog-id>/start` if not running.
5. `GET /api/v1/apps/<cog-id>/logs?lines=5` and report.

Flags: `--once` (one-shot through `POST /api/v1/apps/<cog-id>/console` with `{"command":"--once"}`), `--console "<args>"`, `--stop`, `--logs`. Other endpoints named: `GET /api/v1/apps/<cog-id>/manifest`, `GET` and `PUT /api/v1/apps/<cog-id>/config`. Resource note in every command file: "Pi Zero 2 W: target binary < 500 KB armhf. Seed enforces max 3 concurrent active cogs — stop another cog if needed."

Command naming: after installing `cog-<id>` the command is invoked as `/cog-<id>:<id>` (README example: `/cog-fall-detect:fall-detect --logs`); the marketplace descriptions and command files also write it as `/<id>`.

All 103 cog plugins (generated from each `plugins/<id>/.claude-plugin/plugin.json`, each `commands/<id>.md` and the live marketplace file):

| Cog id (directory) | Plugin name | Version | Category | Description (from `plugin.json`) | Config knobs listed in the command file (default) | In marketplace.json |
|---|---|---|---|---|---|---|
| `adversarial` | `cog-adversarial` | 1.2.0 | developer | Adversarial Detection. Detects tampered or spoofed sensor signals | `interval`=10 | yes |
| `air-quality-index` | `cog-air-quality-index` | 1.2.0 | health | Air Quality Monitor. Track indoor air quality with CO2 and particle sensors | `interval`=30 | yes |
| `anomaly-attractor` | `cog-anomaly-attractor` | 1.2.0 | ai | Anomaly Attractor. Learns what's normal and catches anything weird | `interval`=10 | yes |
| `audit-logger` | `cog-audit-logger` | 1.2.0 | security | Audit Trail Logger. Record every action for compliance — tamper-proof log | `interval`=5, `cloud`= | yes |
| `baby-cry` | `cog-baby-cry` | 1.0.0 | health | Baby Cry Detection. Sustained mid-band energy detector for nursery / infant monitoring. Audio-only, no camera | `interval`=1, `cry_z`=2.5, `cry_min_secs`=2, `cooldown`=15 | yes |
| `beehive-monitor` | `cog-beehive-monitor` | 1.0.0 | building | Beehive Monitor. Acoustic hive state classifier. Detects healthy / chaotic / queenless / swarming / robbing via hum-band energy + chaos + piping autocorr | `interval`=10, `chaos_z`=1.5, `robbing_z`=3.0 | yes |
| `behavioral-profiler` | `cog-behavioral-profiler` | 1.2.0 | security | Behavioral Profiler. Learns normal behavior and flags anything unusual | `interval`=5 | yes |
| `breathing-sync` | `cog-breathing-sync` | 1.2.0 | health | Breathing Sync. Detects when two people breathe in sync | `interval`=10 | yes |
| `cardiac-arrhythmia` | `cog-cardiac-arrhythmia` | 1.2.0 | health | Cardiac Arrhythmia. Spots irregular heartbeats and abnormal heart rhythms | `interval`=5 | yes |
| `clean-room` | `cog-clean-room` | 1.2.0 | industrial | Clean Room. Enforces max headcount in controlled environments | `interval`=3, `max_occupancy`=4 | yes |
| `coherence` | `cog-coherence` | 1.2.0 | developer | Coherence Monitor. Monitors signal quality across multiple channels | `interval`=10 | yes |
| `coherence-gate` | `cog-coherence-gate` | 1.2.0 | signal | Coherence Gate. Filters out noisy signals and keeps clean ones | `interval`=10, `threshold`=0.7 | yes |
| `confined-space` | `cog-confined-space` | 1.2.0 | industrial | Confined Space. Monitors workers in tight spaces for safety | `interval`=2 | yes |
| `cough-detect` | `cog-cough-detect` | 1.0.0 | health | Cough Detection. Acoustic transient + spectral cough detector with 30s cluster aggregation. Early-warning signal for respiratory illness | `interval`=1, `transient_z`=3.0, `cluster_window`=30, `alert_count`=3 | yes |
| `customer-flow` | `cog-customer-flow` | 1.2.0 | retail | Customer Flow. Counts foot traffic in and out of each entrance | `interval`=5 | yes |
| `dream-stage` | `cog-dream-stage` | 1.2.0 | health | Dream Stage. Tracks your sleep stages — light, deep, and dreaming | `interval`=60 | yes |
| `dtw-gesture-learn` | `cog-dtw-gesture-learn` | 1.2.0 | ai | DTW Gesture Learn. Teach custom hand gestures by showing examples | `interval`=10 | yes |
| `dwell-heatmap` | `cog-dwell-heatmap` | 1.2.0 | retail | Dwell Heatmap. Shows where customers spend the most time | `interval`=5 | yes |
| `elevator-count` | `cog-elevator-count` | 1.2.0 | building | Elevator Count. Counts how many people are in an elevator | `interval`=5 | yes |
| `emotion-detect` | `cog-emotion-detect` | 1.2.0 | research | Emotion Detection. Reads stress and calm from body language and breathing | `interval`=10 | yes |
| `energy-audit` | `cog-energy-audit` | 1.2.0 | building | Energy Audit. Learns your schedule and cuts wasted energy | `interval`=60 | yes |
| `energy-harvester` | `cog-energy-harvester` | 1.2.0 | research | Energy Harvester. Optimize solar and battery for off-grid seed deployment | `interval`=10 | yes |
| `ewc-lifelong` | `cog-ewc-lifelong` | 1.2.0 | ai | EWC Lifelong. Learns new things without forgetting old lessons | `interval`=10 | yes |
| `fall-detect` | `cog-fall-detect` | 1.0.0 | health | Fall Detection. Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement | `interval`=1, `impact_threshold`=6.0, `stillness_window`=8, `cooldown`=30, `ruview_mode`=False | yes |
| `federated-learning` | `cog-federated-learning` | 1.2.0 | ai | Federated Learning. Train AI across seeds without sharing raw data | `interval`=30 | yes |
| `flash-attention` | `cog-flash-attention` | 1.2.0 | signal | Flash Attention. Focuses sensing on specific areas for better accuracy | `interval`=10, `top_k`=4 | yes |
| `fleet-auth` | `cog-fleet-auth` | 1.2.0 | security | Fleet Authentication. Manage device certificates and access across all seeds | `interval`=30 | yes |
| `forklift-proximity` | `cog-forklift-proximity` | 1.2.0 | industrial | Forklift Proximity. Warns if a forklift gets too close to workers | `interval`=1 | yes |
| `frost-warning` | `cog-frost-warning` | 1.0.0 | building | Frost Warning. Predicts frost 6 hours ahead via temperature trend + dewpoint-depression gate. Field/orchard agriculture | `interval`=10, `frost_threshold`=2.0, `projection_hours`=6, `dewpoint_min_depression`=3.0 | yes |
| `gait-analysis` | `cog-gait-analysis` | 1.2.0 | health | Gait Analysis. Detects walking problems and scores fall risk | `interval`=10 | yes |
| `gesture` | `cog-gesture` | 1.2.0 | developer | Gesture Recognition. Core gesture recognition building block for cogs | `interval`=5 | yes |
| `gesture-language` | `cog-gesture-language` | 1.2.0 | research | Gesture Language. Recognizes sign language gestures in real time | `interval`=10 | yes |
| `ghost-hunter` | `cog-ghost-hunter` | 1.2.0 | research | Ghost Hunter. Finds unexplained environmental anomalies — for fun | `interval`=10 | yes |
| `glass-break` | `cog-glass-break` | 1.0.0 | security | Glass-Break Detection. Two-phase bang + shatter acoustic detector. Distinguishes glass break from ordinary impulse noise | `interval`=1, `bang_z`=5.0, `shatter_window_ms`=500, `cooldown`=30 | yes |
| `goap-autonomy` | `cog-goap-autonomy` | 1.2.0 | ai | GOAP Autonomy. Plans and executes goals on its own | `interval`=10 | yes |
| `gunshot-detect` | `cog-gunshot-detect` | 1.0.0 | security | Gunshot Detection. Saturating peak + exponential decay acoustic detector with optional ruview CSI motion-drop reinforcement | `interval`=1, `peak_threshold`=0.95, `decay_frames`=4, `cooldown`=30, `ruview_mode`=False | yes |
| `happiness-score` | `cog-happiness-score` | 1.2.0 | research | Happiness Score. Estimates well-being from movement and mood signals | `interval`=10 | yes |
| `health-monitor` | `cog-health-monitor` | 1.2.0 | health | Health Monitor. Contactless heart rate, breathing, sleep, and fall alerts | `interval`=10 | yes |
| `hvac-presence` | `cog-hvac-presence` | 1.2.0 | building | HVAC Presence. Turns heating and cooling on when you arrive | `interval`=10 | yes |
| `hyperbolic-space` | `cog-hyperbolic-space` | 1.2.0 | research | Hyperbolic Space. Maps data into curved space for tree-like structures | `interval`=10 | yes |
| `interference-search` | `cog-interference-search` | 1.2.0 | developer | Interference Search. Searches many possibilities at once for fast answers | `interval`=10 | yes |
| `intrusion` | `cog-intrusion` | 1.2.0 | security | Intrusion Detection. Alerts when an unauthorized person enters a room | `interval`=3, `arm_after`=60, `detection_threshold`=3.0, `trigger_count`=2 | yes |
| `intrusion-detect-ml` | `cog-intrusion-detect-ml` | 1.2.0 | security | ML Intrusion Detection. Detect network attacks using machine learning | `interval`=3 | yes |
| `lighting-zones` | `cog-lighting-zones` | 1.2.0 | building | Lighting Zones. Turns lights on and off as people move between rooms | `interval`=5 | yes |
| `livestock-monitor` | `cog-livestock-monitor` | 1.2.0 | industrial | Livestock Monitor. Monitors animals for distress, escape, or illness | `interval`=5 | yes |
| `loitering` | `cog-loitering` | 1.2.0 | security | Loitering Detection. Alerts when someone lingers too long in one spot | `interval`=10, `loiter_time`=120 | yes |
| `meeting-room` | `cog-meeting-room` | 1.2.0 | building | Meeting Room. Shows if a meeting room is free or occupied | `interval`=10 | yes |
| `meta-adapt` | `cog-meta-adapt` | 1.2.0 | ai | Meta Adapt. Automatically tunes itself for best performance | `interval`=10 | yes |
| `micro-hnsw` | `cog-micro-hnsw` | 1.2.0 | ai | Micro HNSW. Fast on-device fingerprinting and classification | `interval`=10 | yes |
| `music-conductor` | `cog-music-conductor` | 1.2.0 | research | Music Conductor. Reads a conductor's gestures for tempo and dynamics | `interval`=10, `sample_rate`=100.0 | yes |
| `network-firewall` | `cog-network-firewall` | 1.2.0 | security | Network Firewall. Block unauthorized network access per cog | `interval`=10 | yes |
| `neural-trader` | `cog-neural-trader` | 1.2.0 | ai | Neural Trader. Spot market patterns and trends from live data | `interval`=60 | yes |
| `occupancy-zones` | `cog-occupancy-zones` | 1.2.0 | building | Occupancy Zones. Counts people in each room through walls | `interval`=5 | yes |
| `optimal-transport` | `cog-optimal-transport` | 1.2.0 | signal | Optimal Transport. Measures motion using shape-aware signal comparison | `interval`=10 | yes |
| `package-detect` | `cog-package-detect` | 1.0.0 | retail | Package Arrival Detection. Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input | `interval`=2, `persistence`=30, `shift_z`=2.5 | yes |
| `pagerank-influence` | `cog-pagerank-influence` | 1.2.0 | ai | PageRank Influence. Finds the most influential person in a group | `interval`=10 | yes |
| `panic-motion` | `cog-panic-motion` | 1.2.0 | security | Panic Motion. Detects sudden panicked or erratic movement | `interval`=1 | yes |
| `parking-occupancy` | `cog-parking-occupancy` | 1.0.0 | retail | Parking Occupancy. Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview | `interval`=5, `zones`=4, `threshold`=0.4 | yes |
| `pattern-sequence` | `cog-pattern-sequence` | 1.2.0 | ai | Pattern Sequence. Detects daily routines and repeated habits | `interval`=60 | yes |
| `perimeter-breach` | `cog-perimeter-breach` | 1.2.0 | security | Perimeter Breach. Guards multiple zones and shows entry direction | `interval`=2, `threshold`=3.0 | yes |
| `person-matching` | `cog-person-matching` | 1.2.0 | signal | Person Matching. Tells apart multiple people in the same room | `interval`=10, `max_people`=5 | yes |
| `plant-growth` | `cog-plant-growth` | 1.2.0 | research | Plant Growth. Tracks plant growth rate and day/night cycles | `interval`=300 | yes |
| `ppe-compliance` | `cog-ppe-compliance` | 1.0.0 | industrial | PPE Compliance. Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector | `interval`=5, `zone`=restricted, `confirmation_window`=60 | yes |
| `predictive-maintenance` | `cog-predictive-maintenance` | 1.0.0 | building | Predictive Maintenance. Vibration harmonic analyzer for rotating equipment. Tracks F1 / 2×F1 / high-order / sideband energy to score degradation severity | `interval`=1, `baseline_mins`=5, `severity_warn`=0.4, `severity_alarm`=0.7 | yes |
| `prompt-shield` | `cog-prompt-shield` | 1.2.0 | security | Prompt Shield. Blocks signal replay and injection attacks on the seed | `interval`=2 | yes |
| `psycho-symbolic` | `cog-psycho-symbolic` | 1.2.0 | developer | Psycho-Symbolic. Reasons over knowledge graphs with multiple styles | `interval`=10 | yes |
| `quantum-coherence` | `cog-quantum-coherence` | 1.2.0 | developer | Quantum Coherence. Quantum-inspired model for advanced signal states | `interval`=10 | yes |
| `queue-length` | `cog-queue-length` | 1.2.0 | retail | Queue Length. Estimates line length and wait time | `interval`=5 | yes |
| `rag-local` | `cog-rag-local` | 1.2.0 | ai | Local RAG Engine. Search your documents using AI — runs on the seed | `interval`=10 | yes |
| `rain-detect` | `cog-rain-detect` | 1.2.0 | research | Rain Detection. Detects when rain starts, stops, and how heavy it is | `interval`=30 | yes |
| `respiratory-distress` | `cog-respiratory-distress` | 1.2.0 | health | Respiratory Distress. Alerts when breathing becomes labored or dangerously fast | `interval`=5 | yes |
| `ruview-densepose` | `cog-ruview-densepose` | 1.2.0 | research | RuView WiFi DensePose. Full body pose tracking from WiFi — no cameras needed | `interval`=1 | yes |
| `seizure-detect` | `cog-seizure-detect` | 1.2.0 | health | Seizure Detection. Recognizes seizures and sends immediate alerts | `interval`=3 | yes |
| `self-healing-mesh` | `cog-self-healing-mesh` | 1.2.0 | developer | Self-Healing Mesh. Keeps sensor mesh running even when nodes drop out | `interval`=10 | yes |
| `shelf-engagement` | `cog-shelf-engagement` | 1.2.0 | retail | Shelf Engagement. Detects when customers interact with products | `interval`=5 | yes |
| `sleep-apnea` | `cog-sleep-apnea` | 1.2.0 | health | Sleep Apnea Detector. Detects when someone stops breathing during sleep | `interval`=5 | yes |
| `slip-fall-zone` | `cog-slip-fall-zone` | 1.0.0 | industrial | Slip / Wet-Floor Zone. Pre-fall risk detector. Fires when motion-variance drop, splash audio, and optional cautious-gait CSI all signal elevated slip risk | `interval`=1, `motion_drop_z`=1.5, `splash_z`=3.0, `cooldown`=600, `ruview_mode`=False | yes |
| `smoke-fire` | `cog-smoke-fire` | 1.0.0 | building | Smoke / Fire Detection. Multi-signal smoke and fire detector. Fuses acoustic crackle, thermal drift proxy, and optional ruview CSI plume signature. Not a UL-listed replacement for code-required smoke alarms | `interval`=1, `crackle_z`=2.5, `thermal_drift_z`=1.5, `cooldown`=60, `ruview_mode`=False | yes |
| `snore-monitor` | `cog-snore-monitor` | 1.0.0 | health | Snore Monitor. Periodic low-band energy tracker for sleep-quality / apnea-risk trending. Companion to sleep-apnea cog | `interval`=1, `burst_z`=2.0, `minimum_rate_hz`=1.5, `maximum_rate_hz`=4.0 | yes |
| `sound-classifier` | `cog-sound-classifier` | 1.2.0 | research | Sound Classifier. Identify sounds like glass break, alarm, or baby cry | `interval`=5 | yes |
| `sparse-recovery` | `cog-sparse-recovery` | 1.2.0 | signal | Sparse Recovery. Recovers missing signal data from partial readings | `interval`=10 | yes |
| `spiking-tracker` | `cog-spiking-tracker` | 1.2.0 | ai | Spiking Tracker. Brain-inspired tracker that runs on tiny hardware | `interval`=10 | yes |
| `structural-vibration` | `cog-structural-vibration` | 1.2.0 | industrial | Structural Vibration. Detects dangerous vibrations in buildings or machines | `interval`=1, `threshold`=50.0 | yes |
| `swarm-backup-restore` | `cog-swarm-backup-restore` | 1.2.0 | swarm | Swarm Backup & Restore. Auto-backup data to other seeds — one-click restore | `interval`=120, `peer`=169.254.42.1, `mode`=backup | yes |
| `swarm-cluster-monitor` | `cog-swarm-cluster-monitor` | 1.2.0 | swarm | Cluster Health Monitor. Live dashboard of every seed's health and status | `interval`=15, `peers`= | yes |
| `swarm-consensus` | `cog-swarm-consensus` | 1.2.0 | swarm | Swarm Consensus. Seeds vote before making critical changes together | `interval`=60, `peers`=, `propose`= | yes |
| `swarm-delta-sync` | `cog-swarm-delta-sync` | 1.2.0 | swarm | Swarm Delta Sync. Auto-sync data between seeds — only sends changes | `interval`=60, `peer`=169.254.42.1 | yes |
| `swarm-deploy` | `cog-swarm-deploy` | 1.2.0 | swarm | Swarm Deploy. Install or remove cogs on all seeds at once | `peers`=, `install`=, `uninstall`= | yes |
| `swarm-distributed-store` | `cog-swarm-distributed-store` | 1.2.0 | swarm | Distributed Vector Store. Spread data across seeds and search them all at once | `interval`=10, `peers`= | yes |
| `swarm-edge-orchestrator` | `cog-swarm-edge-orchestrator` | 1.2.0 | swarm | Edge Orchestrator. Manage all ESP32 sensor nodes from one place | `interval`=2, `udp_port`=5005 | yes |
| `swarm-load-balancer` | `cog-swarm-load-balancer` | 1.2.0 | swarm | Swarm Load Balancer. Spread queries across seeds so no single one overloads | `interval`=5, `peers`= | yes |
| `swarm-mesh-manager` | `cog-swarm-mesh-manager` | 1.2.0 | swarm | Swarm Mesh Manager. Find, connect, and monitor all seeds on your network | `interval`=30 | yes |
| `swarm-mqtt-bridge` | `cog-swarm-mqtt-bridge` | 1.2.0 | swarm | MQTT Bridge. Share events between seeds over MQTT messaging | `interval`=5, `peers`= | yes |
| `swarm-witness-federation` | `cog-swarm-witness-federation` | 1.2.0 | swarm | Witness Chain Federation. Share tamper-proof audit trails across seeds | `interval`=30, `peers`= | yes |
| `table-turnover` | `cog-table-turnover` | 1.2.0 | retail | Table Turnover. Tracks which restaurant tables are free or occupied | `interval`=10 | yes |
| `tailgating` | `cog-tailgating` | 1.2.0 | security | Tailgating Detection. Catches when someone sneaks in behind a badge holder | `interval`=1 | yes |
| `temporal-compress` | `cog-temporal-compress` | 1.2.0 | signal | Temporal Compress. Shrinks old data to save memory without losing meaning | `interval`=10 | yes |
| `temporal-logic` | `cog-temporal-logic` | 1.2.0 | ai | Temporal Logic Guard. Enforces safety rules on live event streams | `interval`=5 | yes |
| `time-crystal` | `cog-time-crystal` | 1.2.0 | research | Time Crystal. Experiments with repeating time-pattern symmetry | `interval`=10 | yes |
| `time-series-forecast` | `cog-time-series-forecast` | 1.2.0 | ai | Time Series Forecast. Predict sensor trends using historical patterns | `interval`=10 | yes |
| `vital-trend` | `cog-vital-trend` | 1.2.0 | health | Vital Trend. Tracks breathing and heart rate trends over weeks | `interval`=10, `breathing_low`=0.1, `breathing_high`=0.5, `hr_low`=0.8, `hr_high`=2.0, `tachypnea_threshold`=30.0, `tachycardia_threshold`=100.0 | yes |
| `water-leak` | `cog-water-leak` | 1.0.0 | building | Water Leak Detection. Persistent low-amplitude hiss + periodic drip acoustic detector with multi-minute persistence gate. Two-stage likely → confirmed | `interval`=2, `hiss_z`=1.5, `persistence`=300 | yes |
| `weapon-detect` | `cog-weapon-detect` | 1.2.0 | security | Weapon Detection. Detects concealed metal objects on a person | `interval`=1 | yes |

Observations:

- There is **no plugin for `presence-field`** (the cog the support repo's ESP32 guide and open PR #66 point to for presence), nor for `anomaly-detect`, `cloud-inference`, `cognitive-pipeline` or `tailscale`, although directories with those names exist under `src/cogs/` in `cognitum-one/cogs`. The cog itself can still be installed through the device API or the store UI; only the Claude Code wrapper is missing. (The README's category table lists `anomaly-detect` under "Developer", but there is no `plugins/anomaly-detect/` directory.)
- Presence- and occupancy-related cog plugins that do exist: `hvac-presence`, `occupancy-zones`, `meeting-room`, `lighting-zones`, `intrusion`, `loitering`, `dwell-heatmap`, `customer-flow`, `queue-length`, `elevator-count`, `clean-room`, `table-turnover`, `parking-occupancy`, `person-matching`, `health-monitor`, `ruview-densepose`. Their real behaviour is determined by the cog source, analysed in part 3 (section P); the plugin ADRs below describe intent.
- Each plugin's `docs/ADR-<id>.md` is described by `plugins/README.md` as generated with "a placeholder" and hand-edited afterwards. Treat them as design notes. Example of a mismatch inside the plugin repo itself: the `health-monitor` ADR below describes a composer that reads four other cogs "via the seed event bus"; the support repo's ESP32 guide instead describes `health-monitor` as a "Dedicated CSI" cog that consumes the 32-byte vitals packet directly.

Plugin ADRs for the presence-related cogs, verbatim.

`plugins/hvac-presence/docs/ADR-hvac-presence.md`:

```markdown
# ADR: HVAC Presence as Claude Code plugin

**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `hvac-presence`
**Category**: building

## Context

Commercial HVAC waste is dominated by conditioning empty space.
Setback schedules (programmable thermostats) help but cannot react to
unscheduled arrivals or early departures. The seed already detects
human presence via ambient features; relaying that presence to the
HVAC controller closes the loop. Dedicated presence-controlled
thermostats exist (Ecobee, Nest) but tie the customer to a particular
stack and don't extend to multi-zone commercial split systems.

The signal-processing approach is straightforward: a **debounced
threshold over the motion-feature stream** with separate timeouts for
arrival (fast trigger, e.g. 30 s sustained motion) and departure (slow,
e.g. 10 min sustained quiet) avoids flapping the compressor.
Hysteresis is the entire signal-processing story — sophistication here
is a bug, not a feature.

## Decision

Standalone armhf binary on seed. Reads `cog-sensor-sources` every 10 s.
Computes a 30 s moving-average motion energy. State machine:
`unoccupied → arriving → OCCUPIED → leaving → unoccupied`. Transitions
emit JSON deltas which a downstream HVAC bridge cog (or external
relay) consumes as setpoint commands. Configurable arrival/departure
timeouts. Packaged as Claude Code plugin: slash command
`/hvac-presence` wraps seed's cog management endpoints.

## Consequences

### Positive
- Trivial logic, near-zero CPU, ideal for small Pi Zero 2 W class.
- Reuses the same ambient features that drive other building cogs —
  no extra sensor cost.
- Hysteresis prevents short-cycling, which protects HVAC equipment.

### Negative
- Single-zone view only. Multi-zone systems need one cog instance per
  zone (cheap on the seed but operator must wire them up).
- Sleeping occupants produce minimal motion — long unoccupied window
  may falsely trigger setback.

### Neutral
- 10 min departure timeout is a reasonable default; some buildings
  prefer 20 min to be conservative.

## Alternatives considered

- **Schedule-based setback.** Rejected as the *primary* control:
  doesn't react to unscheduled occupancy. Schedules remain a useful
  fallback when the cog is offline.
- **Per-room CO₂ sensor.** Rejected for v1: another sensor to install.
  Could augment in v2 for sleeping-occupant detection.

## Plugin invocation

- `/hvac-presence` — install if needed, start, tail logs
- `/hvac-presence --once` — one-shot via `/console` with `--once`
- `/hvac-presence --console "<args>"` — arbitrary args
- `/hvac-presence --stop` — stop cog
- `/hvac-presence --logs` — recent output

## Resource budget

- Binary: ~ 400-460 KB stripped armhf.
- RAM: < 2 MB.
- CPU: < 5% of one Pi Zero 2 W core.

## See also

- Source: `cognitum-one/cogs:src/cogs/hvac-presence/`
- Foundational: ADR-001 (cogs as plugins).
- Related cogs: `occupancy-zones`, `energy-audit`.
```

`plugins/occupancy-zones/docs/ADR-occupancy-zones.md`:

```markdown
# ADR: Occupancy Zones as Claude Code plugin

**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `occupancy-zones`
**Category**: building

## Context

Building automation needs to know **how many people are in each room**
to size HVAC, schedule cleaning, audit fire-code load, and target
lighting. PIR motion sensors give a binary present/absent and miss
multiple occupants. Cameras work but are privacy-hostile and require
per-room hardware. WiFi CSI (Channel State Information), already
streaming from the ESP32 RuView companion, encodes per-subcarrier
amplitude perturbations that scale with the *number* of multipath
scatterers — i.e., people — and crucially **passes through walls**.

The signal-processing approach is **subcarrier-variance autocorrelation**:
per-zone CSI variance is summed across the human-doppler band (1-4 Hz),
then mapped to occupancy count via a piecewise-linear calibration curve
trained per zone during commissioning. Multiple seeds in mesh provide
spatial diversity, with the per-seed estimates fused via weighted average.

## Decision

Standalone armhf binary on seed. Reads ESP32 CSI features from
`cog-sensor-sources` every 5 s. Computes per-zone variance, applies
calibration map, emits zone-level counts. State machine: `idle →
sampling → fused`. Calibration is loaded from `/etc/cognitum/
occupancy-zones.toml`; commissioning mode walks the operator through
zone-by-zone counts. Emits JSON with `zone_id`, `count_estimate`,
`confidence`, `seed_count_in_fusion`. Packaged as Claude Code plugin:
slash command `/occupancy-zones` wraps seed's cog management endpoints.

## Consequences

### Positive
- Through-wall: one seed often covers 2-3 adjacent rooms.
- Privacy-preserving — no images, no MAC tracking required.
- Mesh fusion improves count accuracy beyond any single seed.

### Negative
- Requires per-zone calibration; uncalibrated rooms produce only
  "occupied yes/no", not counts.
- Confidence collapses with fewer than 2 seeds in mesh.

### Neutral
- ±1 person accuracy in calibrated zones is typical; finer counts need
  more seeds or explicit ground-truth retraining.

## Alternatives considered

- **PIR per zone.** Rejected: binary, costly to retrofit, misses
  multiple occupants.
- **Camera-based people counting.** Rejected: privacy + per-room
  hardware cost + RAM budget.

## Plugin invocation

- `/occupancy-zones` — install if needed, start, tail logs
- `/occupancy-zones --once` — one-shot via `/console` with `--once`
- `/occupancy-zones --console "<args>"` — arbitrary args
- `/occupancy-zones --stop` — stop cog
- `/occupancy-zones --logs` — recent output

## Resource budget

- Binary: ~ 400-460 KB stripped armhf.
- RAM: < 2 MB.
- CPU: < 5% of one Pi Zero 2 W core.

## See also

- Source: `cognitum-one/cogs:src/cogs/occupancy-zones/`
- Foundational: ADR-001 (cogs as plugins).
- Related cogs: `hvac-presence`, `meeting-room`.
```

`plugins/meeting-room/docs/ADR-meeting-room.md`:

```markdown
# ADR: Meeting Room as Claude Code plugin

**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `meeting-room`
**Category**: building

## Context

Calendar-booked meeting rooms suffer from two symmetric pathologies:
**ghost bookings** (booked but empty, blocking real users) and
**squatting** (occupied without booking, invisible to schedulers).
Knowing the *real* free/occupied state of a room — independent of
the calendar — closes both gaps. Cameras and badge readers are
privacy- and cost-prohibitive in casual meeting rooms. The seed,
already mounted in the building, can answer the question from
ambient features alone.

The signal-processing approach is a **two-band threshold with
hysteresis**: motion-energy band (continuous occupant motion) and
audio-energy band (voice activity) are each compared against
adaptive baselines. Either band sustained above its baseline for
60 s flags occupied; both below baseline for 5 min flags free. Two
bands together cut both false positives (HVAC vibration alone) and
false negatives (a quiet solo worker).

## Decision

Standalone armhf binary on seed. Reads `cog-sensor-sources` every
10 s. Per-room state machine: `free → checking → OCCUPIED → vacating
→ free`. Optional integration with calendar via a downstream
`calendar-bridge` cog reconciles real state with bookings and emits
ghost/squatter events. Outputs JSON with `state`, `motion_energy`,
`audio_energy`, `seconds_in_state`. Packaged as Claude Code plugin:
slash command `/meeting-room` wraps seed's cog management endpoints.

## Consequences

### Positive
- Catches both ghost bookings and squatters with one cog.
- No camera, no badge — privacy-preserving.
- 10 s cadence is plenty for a use case that updates on minute-scales.

### Negative
- Quiet solo worker can be misclassified during long pauses; 5 min
  vacate window mitigates but doesn't eliminate.
- Cannot identify *who* is in the room — that's a calendar concern.

### Neutral
- Default thresholds suit typical 4-12 person rooms; very large or
  acoustically dead rooms benefit from per-room calibration.

## Alternatives considered

- **Badge-tap occupancy.** Rejected: user friction, doesn't catch
  squatters who didn't tap.
- **Camera-based.** Rejected: privacy + RAM budget. Calendar UI
  doesn't justify a camera.

## Plugin invocation

- `/meeting-room` — install if needed, start, tail logs
- `/meeting-room --once` — one-shot via `/console` with `--once`
- `/meeting-room --console "<args>"` — arbitrary args
- `/meeting-room --stop` — stop cog
- `/meeting-room --logs` — recent output

## Resource budget

- Binary: ~ 400-460 KB stripped armhf.
- RAM: < 2 MB.
- CPU: < 5% of one Pi Zero 2 W core.

## See also

- Source: `cognitum-one/cogs:src/cogs/meeting-room/`
- Foundational: ADR-001 (cogs as plugins).
- Related cogs: `occupancy-zones`, `hvac-presence`.
```

`plugins/lighting-zones/docs/ADR-lighting-zones.md`:

```markdown
# ADR: Lighting Zones as Claude Code plugin

**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `lighting-zones`
**Category**: building

## Context

Standalone PIR-based lighting controls are common but flawed: they
miss small movements (sustained desk work), don't anticipate
inter-room transitions (corridor goes dark right when you walk in),
and don't share state across rooms. A connected lighting layer that
reads the same ambient feature stream the rest of the seed uses can
hand off illumination room-to-room as a person walks through the
space.

The signal-processing approach is **per-zone threshold-with-handoff**:
each zone computes a 5 s motion-energy average, but transitions
between zones bias neighbour zones to *anticipate* arrival —
specifically, when zone A is "vacating" (decreasing energy) and a
neighbouring zone B detected an arrival edge in the past 3 s, zone B
extends its on-window. This converts hard PIR cliffs into smooth
walking-through-a-house transitions.

## Decision

Standalone armhf binary on seed. Reads `cog-sensor-sources` every 5 s
per zone. Per-zone state machine: `dark → fading_up → ON → fading_down
→ dark`. Zone topology (which zones are adjacent) loaded from
`/etc/cognitum/lighting-zones.toml`. Transitions emit JSON commands
which a downstream lighting bridge cog (Zigbee2MQTT, Hue, KNX) routes
to fixtures. Packaged as Claude Code plugin: slash command
`/lighting-zones` wraps seed's cog management endpoints.

## Consequences

### Positive
- Smooth corridor-to-room handoffs eliminate the "dark for a second"
  lighting-cliff problem.
- Reads existing ambient features — no per-fixture occupancy sensor
  retrofit.
- Mesh-aware: a seed in zone A can prime zone B's seed via mesh msg.

### Negative
- Adjacency topology must be authored once. Auto-discovery is possible
  but not v1.
- Sleeping or motionless occupants will eventually trigger fade-down
  — same limit as any motion-based control.

### Neutral
- 5 s sampling is the smoothness/responsiveness sweet spot; faster
  is unnecessary for lighting.

## Alternatives considered

- **Per-fixture PIR.** Rejected: poor handoff, and standalone PIRs
  have no shared state.
- **Camera-based pose tracking.** Rejected: privacy + Pi Zero 2 W
  RAM budget.

## Plugin invocation

- `/lighting-zones` — install if needed, start, tail logs
- `/lighting-zones --once` — one-shot via `/console` with `--once`
- `/lighting-zones --console "<args>"` — arbitrary args
- `/lighting-zones --stop` — stop cog
- `/lighting-zones --logs` — recent output

## Resource budget

- Binary: ~ 400-460 KB stripped armhf.
- RAM: < 2 MB.
- CPU: < 5% of one Pi Zero 2 W core.

## See also

- Source: `cognitum-one/cogs:src/cogs/lighting-zones/`
- Foundational: ADR-001 (cogs as plugins).
- Related cogs: `occupancy-zones`, `hvac-presence`.
```

`plugins/intrusion/docs/ADR-intrusion.md`:

```markdown
# ADR: Intrusion Detection as Claude Code plugin

**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `intrusion`
**Category**: security

## Context

The cheap reed switches and PIR sensors in mass-market alarm panels
fail in two predictable ways: they false-positive on cats and ceiling
fans, and they miss a determined intruder who knows to step around the
PIR cone. An ambient feature-stream-based detector can do better
because it sees the whole room as a single physical state, not a few
discrete zones.

Target deployment is residential and small-commercial overnight /
when-away monitoring. The signal of interest is **any deviation from
the empty-room baseline** beyond a z-score threshold, sustained for
multiple consecutive frames. The "arm after baseline learning" gate
prevents the obvious failure mode: arming the system while you're
still in the room.

Approach: at arm-time, accumulate a baseline of motion / amplitude
statistics for `arm_after` seconds (default 60s). After arm, every
frame is z-scored against that baseline; `trigger_count` consecutive
frames above `detection_threshold` (default 3.0σ) emits the alarm.

## Decision

The cog runs as a standalone armhf binary on the seed, reading
`cog-sensor-sources` every `interval` seconds (default 3s). It owns a
small Disarmed → Arming → Armed → Triggered state machine and emits
structured `INTRUSION_DETECTED` JSON on alarm. The `trigger_count`
gate (default 2 consecutive) is the single most important false-
positive suppressor.

When packaged as a Claude Code plugin (this directory), it adds slash
command `/intrusion` that wraps the seed's cog management endpoints
(install, start, console, stop, logs).

## Consequences

### Positive
- Whole-room awareness rather than discrete zone tripwires; harder to
  defeat by edge-walking or low-crawling than PIR.
- Per-deployment self-baselining means the same binary works in a
  studio apartment and a warehouse without code change.
- The `trigger_count` consecutive-frame gate kills the dominant false-
  positive mode (single-frame sensor glitches).

### Negative
- HVAC start-up causes a sustained baseline shift; the cog re-baselines
  on disarm but a sustained-on cycle during arm-time will drift.
- Cannot identify the intruder — that's `weapon-detect` or a camera's
  job, deliberately out of scope here.

### Neutral
- Default 3.0σ threshold is conservative; sensitive deployments lower
  to 2.0σ at the cost of more false positives, paranoid deployments
  raise to 4.0σ.

## Alternatives considered

- **PIR-only detection.** Rejected: PIR's blind spots are the entire
  reason this cog exists.
- **Cloud ML on raw audio.** Rejected: privacy hostile and the
  z-score-on-baseline approach catches the high-yield cases at a
  fraction of the resource cost.

## Plugin invocation

- `/intrusion` — install if needed, start, tail logs
- `/intrusion --once` — one-shot console execution with `--once`
- `/intrusion --console "<args>"` — pass arbitrary args (e.g. `--ruview-mode`, `--detection-threshold 2.5`, `--arm-after 120`)
- `/intrusion --stop` — stop the running cog
- `/intrusion --logs` — print recent stdout/stderr

## Resource budget

- Binary: ~ 400-460 KB stripped armhf (within ADR-001 budget for cog-as-plugin).
- RAM: < 2 MB resident.
- CPU: < 5% of one Pi Zero 2 W core at default sampling rate.

## See also

- Cog source: `cognitum-one/cogs:src/cogs/intrusion/`
- Foundational architecture: ADR-001 (cogs as plugins)
- Related security cogs: `perimeter-breach` (multi-zone version of
  this single-zone pattern), `loitering` (post-intrusion dwell-time
  enrichment)
```

`plugins/health-monitor/docs/ADR-health-monitor.md`:

```markdown
# ADR: Health Monitor as Claude Code plugin
**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `health-monitor`
**Category**: health

## Context

The seed already ships specialized health cogs: `cardiac-arrhythmia`, `breathing-sync`, `fall-detect`, `dream-stage`. A user installing the seed for an aging parent does not want to wire up four cogs and reconcile their outputs. They want one pane: heart rate, breathing rate, sleep quality, fall alerts.

`health-monitor` is the composer. It does not re-derive any signal; it subscribes to the specialist cogs and emits a single rolled-up health JSON.

## Decision

`health-monitor` runs at 0.1 Hz (default 10 s), reads the latest published events from `cardiac-arrhythmia`, `breathing-sync`, `fall-detect`, and `dream-stage` via the seed event bus, and emits a unified record: `{ heart_rate, breathing_rate, sleep_stage, last_fall, alerts[] }`. If a source cog has not published in `staleness_window_secs`, that field is `null` and an alert `"<cog> stale"` is added — never fabricated values.

## Consequences

### Positive
- One endpoint for caregiver UIs; no need to know the cog topology.
- Featured cog — primary surface for the "ambient health" use case.
- Staleness handling prevents the fan-in from masking upstream failures.

### Negative
- Adds a hop of latency vs subscribing to the source cogs directly.

### Neutral
- Composes existing cogs; depends on them being installed and running. The cog will start with degraded output if any are missing.

## Alternatives considered

- **Re-derive every signal in one big cog.** Rejected: would duplicate the specialists and explode the binary.
- **Cloud-side composition.** Rejected: offline operation is a core seed contract.

## Plugin invocation
- `/health-monitor` install, start, tail
- `/health-monitor --once`
- `/health-monitor --console "--interval 10"`
- `/health-monitor --stop`
- `/health-monitor --logs`

## Resource budget
- Binary: ~440 KB armhf | RAM: < 2 MB | CPU: < 5%

## See also
- `cognitum-one/cogs:src/cogs/health-monitor/` | ADR-001 | cardiac-arrhythmia | breathing-sync | fall-detect (ADR-002)
```

`plugins/ruview-densepose/docs/ADR-ruview-densepose.md`:

```markdown
# ADR: RuView WiFi DensePose as Claude Code plugin
**Status**: Accepted
**Date**: 2026-04-29
**Cog**: `ruview-densepose`
**Category**: research

## Context

RuView (ADR-084 / external/ruview) extracts CSI features from an ESP32 WiFi front-end. With enough subcarriers and a still scene, the literature shows you can recover a coarse skeleton — head, shoulders, hips, knees — without a camera. The seed has the front-end; what is missing on the Pi Zero 2 W side is the inference cog.

This is genuinely a research cog. Quality varies wildly with antenna placement, multipath, and how many bodies are in the scene. On a good day it produces a 17-keypoint skeleton at ~1 Hz; on a bad day it produces noise. We are honest about this.

## Decision

`ruview-densepose` subscribes to the extended CSI feature stream (RuView mode of `cog-sensor-sources`), runs a small fixed-weight regressor (distilled offline against synthetic data) at the configured interval (default 1 s), and emits 17 keypoints in a normalized room frame plus a per-keypoint confidence. When confidence median drops below 0.4, output is suppressed and `pose_unreliable` is published instead.

## Consequences

### Positive
- Privacy-preserving body tracking without cameras.
- Featured research cog — concrete demonstration of the WiFi-sensing track.
- Confidence-gated output prevents downstream cogs from acting on hallucinated skeletons.

### Negative
- 50 KB binary is the largest in this batch; still well inside budget.
- Accuracy is environment-dependent and degrades with multiple occupants.

### Neutral
- Calibration to a deployment's antenna geometry takes ~10 minutes of supervised motion.

## Alternatives considered

- **Camera-based MediaPipe pose.** Rejected: privacy, and breaks the "no camera" seed contract.
- **mmWave radar pose.** Rejected: hardware not on the default seed BOM.

## Plugin invocation
- `/ruview-densepose` install, start, tail
- `/ruview-densepose --once`
- `/ruview-densepose --console "--interval 1"`
- `/ruview-densepose --stop`
- `/ruview-densepose --logs`

## Resource budget
- Binary: ~460 KB armhf | RAM: < 2 MB | CPU: < 5%

## See also
- `cognitum-one/cogs:src/cogs/ruview-densepose/` | ADR-001 | ADR-084 (mesh / RuView) | fall-detect (`--ruview-mode`)
```

The remaining 96 plugin ADRs follow the same template and are in the local clone under `raw/github/cognitum-claude-plugin/plugins/<id>/docs/ADR-<id>.md`; they were not reproduced here.

### J.8 Contradictions (plugin repository)

| # | Topic | Plugin repository says | Another source says |
|---|---|---|---|
| J-1 | Install result | `README.md`: `/plugin marketplace add ...` then `/plugin install cognitum-seed` installs the seed plugin | Issue #3 (reporter): that sequence installs `cognitum-mcp` for 105 of 106 entries because of the `path` key; the live `marketplace.json` does use that shape |
| J-2 | Number of cloud tools | `README.md:41`: "7 tools" followed by eight names | Marketplace entry: "8 tools" |
| J-3 | Cloud MCP URL | Root `.mcp.json` and `plugin.json`: `https://cognitum.one/mcpSse` | Marketplace entry description: `https://api.cognitum.one/v1/mcp/sse`; Python SDK cloud client posts to `<api.cognitum.one>/mcpSse` |
| J-4 | Seed MCP tools available | "114 MCP tools" | Same README: "~24 tools (default scope)"; issue #6: 24 without `toolScope`, none on Claude Code 2.1.284 because the handshake fails |
| J-5 | Token header | `Authorization: Bearer <token>` everywhere | SDK ADR-0002/0003: `X-Pairing-Token`; "ADR-0003 forbids `Authorization: Bearer` for seed" (see doc 21, section 17) |
| J-6 | Pair request body | `{"clientName": "..."}` | SDK ADR and all SDKs: `{"client_name": "..."}`; the device response quoted in support issue #20 uses `client_name` |
| J-7 | Pairing window | 60 seconds, opened by holding a button for 3 s until the LED turns blue | SDK ADRs: 30 seconds, opened with `POST /api/v1/pair/window` from a trusted path; support FAQ: a reset button exists only "if present on your model" |
| J-8 | Unpair path | `DELETE /api/v1/pair/{clientId}` | SDK ADR: `DELETE /api/v1/pair/{client_name}`; support issue #25: the path argument is ignored on fw 0.22.7 |
| J-9 | USB auth | "USB gadget mode (port 80) requires no auth" | SDK ADR-0003: writes need a pairing token; only allowlisted reads are open |
| J-10 | Transport labels | `README.md:42`: "`https://169.254.42.1:8443` (LAN) or `http://169.254.42.1` (USB-C)" | `169.254.42.1` is the USB link-local address in every other source; a LAN Seed has a different IP (the plugin's own MCP table writes `https://<seed-ip>:8443/mcp`) |
| J-11 | WiFi connect body | `/seed-wifi`: `{"ssid","psk"}` | Issue #5 (reporter): the device expects `{"ssid","password"}` |
| J-12 | Store query body | `/seed-store query <text>`: `{"query": "<text>", "limit": 10}`, "The Seed embeds the text locally" | SDKs: `{"vector": [...], "k": N, "metric": "cosine"}`; no public source documents text embedding on the Seed |
| J-13 | OTA procedure | `/seed-ota apply`: `POST /firmware/update`, poll `/upgrade/status`, `POST /upgrade/apply`; bundles "100–400 MB" from `gs://cognitum-firmware/` | SDK ADR-0002: `POST /upgrade/apply` takes "raw binary up to 16 MB" and the trigger is `POST /ota/check-now`; release notes in part 1 |
| J-14 | Cog count | "103 cog plugins: one Claude Code plugin per cog in the cogs registry"; `seed-mcp-quickstart`: "Live 88-cog catalog" | `cognitum-one/cogs` has more cog directories than 103 (part 3, section O) |
| J-15 | Firmware level assumed | `plugins/README.md`: "Seed agent (Pi-class device, firmware 0.21.x)" | Issue reports against the plugin were made on firmware 0.10.11; the device this reference is for runs 0.22.5 |
| J-16 | Cog runtime | "runs natively as an armhf binary" | Organization profile and support getting-started: WASM |
| J-17 | RuView-optional cogs | `README.md:84-85`: `fall-detect`, `gunshot-detect`, `slip-fall-zone`, `smoke-fire`, `snore-monitor`, `glass-break` | support `docs/esp32-onboarding.md`: optional for `fall-detect`, `gunshot-detect`, `slip-fall-zone`, `smoke-fire`; lists `snore-monitor` and `glass-break` as "Not CSI (audio/other)" |
| J-18 | `ppe-compliance` | "Required" CSI cog | support doc: "needs `ruview-densepose` upstream" |
| J-19 | Plugin source path | each command file: "Marketplace plugin source: `cognitum-one/cognitum-claude-plugin/cogs/<id>/`" | actual directory: `plugins/<id>/` |
| J-20 | `cog-dev` name and license | manifest: `@cognitum/cog-dev`, MIT | marketplace: `cog-dev`, Proprietary |
| J-21 | Concurrent cogs | "Seed enforces max 3 concurrent active cogs" | not stated in any other public source read for this document (see part 3) |

### J.9 Gaps / not found (plugin repository)

- No list or schema of the Seed's 114 MCP tools; no documentation of `toolScope` outside issue #6.
- No `marketplace.json` in the repository; the only copy is the one served from `cognitum.one`.
- The generator `seed/scripts/generate-cog-plugins.py` and "ADR-092" (the MCP framework ADR the `cog-dev` manifest links to at `github.com/cognitum-one/seed/...`) are in the private seed repository.
- `cog-dev`'s `mcp/connect.js` and the `cog-dev mcp connect` CLI are referenced but not present.
- No maintainer response on issues #3 to #6, so none of the four defects is confirmed or fixed by Cognitum as of 2026-10-06.
- The usage guide `https://cognitum.one/sdks/claude-code` referenced by the READMEs is a website page, not part of GitHub; it was not read.
- Whether Claude Code accepts the extra `comment` and `env` keys in `cognitum-seed/.mcp.json`, and whether `COGNITUM_SEED_MCP_URL` actually overrides the hard-coded `url`, is not documented (the file sets the variable in `env` but the `url` field is a literal).
- No plugin exists for the `presence-field` cog.
- 96 of the 103 per-cog plugin ADRs were not reproduced (they are in the local clone).

---

# Part 3 — Cogs

## K. Cogs repository overview

Scope note. Everything in sections K to U is derived from a shallow clone of `cognitum-one/cogs` at commit `8970f99e27a62b35e1a2789af87a9be8232d5d56` (commit date 2026-08-31), from the 24 saved issue threads and from the single GitHub release (`health-monitor-v1.2.3`). No device was contacted and no cog was built or run. Where a statement is my own reading of the source code rather than something the repository states, it is labelled "Analysis". Line numbers refer to that commit.

Version caveat that applies to every section below: the reader's Seed runs firmware 0.22.5. This repository does not say which cog binaries a 0.22.5 Seed installs; the install catalog (`app-registry.json`) lives in the separate `cognitum-one/seed` repository (README.md line 43). The source described here is the head of `main` on 2026-08-31 and can differ from a published binary of the same version number (see T.6).

### K.1 Purpose

The README describes the repository as:

```
Rust cog ecosystem — 105+ self-contained apps for Cognitum Seed.

**Part of the Cognitum platform** — migrated from [ruvnet/optimizer](https://github.com/ruvnet/optimizer) (see migration tracker [#71](https://github.com/ruvnet/optimizer/issues/71)).

This repo is a submodule of the [cognitum meta-repo](https://github.com/cognitum-one/cognitum).
```

A "cog" is one installable capability for a Seed (Raspberry Pi Zero 2 W) or a "v0 appliance" (Raspberry Pi 5): a small standalone Rust binary plus a `cog.toml` manifest. `CLAUDE.md` states: "This repo owns cog source **and** build **and** publish (dual-arch). The seed firmware does not build cogs — it installs the binaries this repo publishes."

The count of cogs is stated inconsistently (see T.1). At this commit `src/cogs/` contains exactly 108 directories, each with a `cog.toml`, a `Cargo.toml`, a `Cargo.lock` and `src/main.rs`.

Source: cognitum-one/cogs README.md, CLAUDE.md, MIGRATION.md; directory listing of `src/cogs/`.

### K.2 Top-level layout

| Path | What it holds | Relevant to using a Seed? |
|---|---|---|
| `src/cogs/<id>/` | 108 cog crates. Each has `cog.toml`, `Cargo.toml`, `Cargo.lock`, `src/main.rs`. 91 also have a per-cog `Dockerfile` (armv7 cross-build). Only 3 have a `README.md` (`cloud-inference`, `cognitive-pipeline`, `tailscale`). `anomaly-detect` additionally has `release-policy.json`; `tailscale` has `publish-extra.sh`; `fall-detect` has `tests/detector_test.rs`. | Yes (core of this part) |
| `crates/cog-sensor-sources/` | Shared library every sensor cog links: UDP 5006 ESP32 packet reader, HTTP fallback to the Seed agent's `/api/v1/sensor/stream`, and the shared `--help` handler. Version 0.1.1. | Yes (section Q) |
| `crates/cog-runner/` | CLI and library that runs a cog under the `[console]` limits in its `cog.toml` and emits JSON evidence. Used by the release pipeline. | Yes (section L.4) |
| `docs/adrs/` | 26 ADR files plus `README.md` (index) and `RUVIEW-CAPABILITY-MATRIX.md`: ADR-001 to ADR-020 and ADR-151 to ADR-156. | Yes |
| `schemas/` | 13 JSON Schemas: 4 for optional runtime integrations (`cog-integrations*.schema.json`), 9 for the signed release / trust-registry contract (`cognitum.cog.*.schema.json`). | Partly (section M.6) |
| `scripts/` | `cog-targets.py` (device to build-arch resolver), `build-all-arm.sh`, `build-all-arm64.sh` (offline cross-compile helpers), `migrate-cog-to-shared-sources.py` (ADR-091 migration tool), and the release tooling `cog_integrations.py`, `cog_integrations_cli.py`, `cog_isolation.py`, `cog_release_builder.py`, `cog_release_provenance.py`, `cog_release_provenance_lib.py`, `cog_release_schema_check.py`, `cog_trust_registry.py`, `cog_website_bundle.py`. | Build/release only |
| `config/` | `cog-release-runtime-cache-policy.json` (TTL policy for release/withdrawal projections) and `cog-trust-bootstrap.v1.json` (three Ed25519 root public keys, threshold 2). | Release only |
| `.github/workflows/` | `ci.yml`, `build-all-cogs.yml`, `publish-cog.yml`, `publish-cog-staging.yml`, `withdraw-cog-staging.yml`, `security.yml`. | Build/release only |
| `.claude/workflows/` | `integrate-cogs.js`, `integrate-cogs-appliance.js`: multi-agent workflow scripts for ADR-019 (make the migrated workspace build; validate cogs on a "V0" cluster). They hard-code a developer path (`/home/ruvultra/cognitum-projects/cogs`). `.gitignore` lists `integrate-cogs.js` and `integrate-cogs-appliance.js`, but the files are present in the clone. | No |
| `tests/` | Python unittest suites for the release tooling (`test_cog_integrations.py`, `test_cog_isolation.py`, `test_cog_release_provenance.py`), fixtures (`tests/fixtures/cog-integrations`, `tests/fixtures/cog-release`), and Rust tests for the unrelated root library (`tests/unit`, `tests/integration`, `tests/acceptance`, `stress_tests.rs`, `verilog_cross_validation.rs`). | Release only |
| `ui-templates/` | 60 single-file HTML pages named `cogs-<name>-ui.html` (for example `cogs-health-monitor-ui.html`, `cogs-hvac-presence-ui.html`, `cogs-ruview-wifi-densepose-ui.html`). The health-monitor template links back to `https://seed.cognitum.one/store`. I found no `/api/v1/` call in the three templates I searched; how these pages are served or wired to a live cog is not described in this repo. | Unclear (see U) |
| `shared/` | `assets`, `theme`, `tailwind.preset.ts` (shared styling). | No |
| `migrations/` | Four SQL files (`001_create_users_table.sql` to `004_create_audit_events_table.sql`) for the root library's Postgres storage. | No |
| `Dockerfile.cog-batch` | Batch armv7 cross-build of one cog (`ARG COG`), `rust:1.85-slim`, plain `cargo build --release --target armv7-unknown-linux-gnueabihf` with no `--features`. | Build only |
| `Cargo.toml`, `Cargo.lock`, `src/lib.rs`, `src/config.rs`, `src/bin/cognitum-api.rs`, `src/{api,auth,audit,hipaa,licensing,sdk,security,storage,validation,ruvector,apps}` | The root package `cognitum` v1.0.0, "Cognitum chip v1 commercialization library": auth/RBAC, API endpoints, SDK, licensing, HIPAA controls, Postgres/Redis storage, a `ruvector` module, and "platform app modules" (`browser.rs`, `docker.rs`, `electron.rs`). Not a cog and not something a Seed runs. | Out of scope |
| `src/A2S_v2r3`, `src/TileOne`, `src/TileZero`, `src/RaceWay`, `src/Top`, `src/Coprocessors`, `src/DFE`, `src/AFE_models`, `src/Support`, `src/include`, `src/obj` | Verilog (`.v`, `.vh`) sources and simulator argument/lock files for a chip design ("Newport": `src/Top/Newport_core.v`, `Newport_die.v`; A2S v2r3 processor ISA/SIMD/interrupt modules; TileOne/TileZero; RaceWay interconnect; coprocessors; digital and analog front-end models). | Out of scope for Seed usage |
| `cognitum-sim/` | A separate Cargo workspace: hardware simulator for the chip (crates such as `cognitum-core`, `cognitum-processor`, `cognitum-memory`, `cognitum-raceway`, `cognitum-sim`, WASM and N-API bindings). The root package depends on five of these crates. | Out of scope |
| `crates/agentvm`, `agentvm-capability`, `agentvm-evidence`, `agentvm-proxy`, `agentvm-scheduler`, `agentvm-test`, `agentvm-types` | "Agentic VM" crates (capability protocol, Merkle evidence chain, proxy, scheduler). Issue #60 notes that no cog depends on them. | Out of scope |
| `crates/fxnn` | "High-speed atomic simulation with neural force fields". | Out of scope |
| `crates/micro-hnsw-wasm`, `crates/thermal-brain`, `crates/energy-harvester`, `crates/cognitum-sdk-ruvector` | WASM HNSW vector search, a spiking-neural "thermal brain", an energy-harvesting micro-agent, and a ruvector SDK "for Cognitum chip". | Out of scope |
| `examples/`, `benches/`, `benchmarks/` | Demos and Criterion benchmarks for the root library and simulator (plus `benchmarks/v0-appliance-bench`). | Out of scope |

Source: cognitum-one/cogs directory listing; CLAUDE.md "Key Directories"; Cargo.toml; src/lib.rs lines 1-21; `description` fields of each crate's Cargo.toml; cogs issue #60.

### K.3 Licence and ownership

`LICENSE` is the MIT licence, "Copyright (c) 2025 ruv". The root `Cargo.toml` and `crates/cog-sensor-sources/Cargo.toml` both declare `license = "MIT"`. `CODEOWNERS` is a single line: `*   @ruvnet`. `cognitum-sim/` carries its own `LICENSE-APACHE` and `LICENSE-MIT`.

Source: cognitum-one/cogs LICENSE, CODEOWNERS, Cargo.toml.

### K.4 Toolchain

`rust-toolchain.toml` pins the toolchain:

```toml
[toolchain]
channel = "1.97.1"
components = ["clippy", "rustfmt"]
```

The file's comment explains the pin: a floating `stable` channel broke every PR org-wide on 2026-08-20 when 1.98.0 landed.

Other toolchain statements in the repo do not agree with that pin: `CLAUDE.md` says "Rust (edition 2021, MSRV 1.75)", `Dockerfile.cog-batch` uses `rust:1.85-slim`, and the per-cog `Dockerfile` uses `rust:latest` (see T.2).

Important structural fact: the root `Cargo.toml` is a single `[package]` (`cognitum`), not a Cargo workspace that includes the cogs. Each cog is its own crate with its own committed `Cargo.lock` and is built from its own directory. `.gitignore` explains why the per-cog lock files are committed ("every cog is a BINARY crate ... Without a committed lock, `cargo build` re-resolves serde and friends on every run, so two builds of one commit can differ"). `publish-cog.yml` notes the same thing from the other side: `cog-runner` is "Built from its own directory, NOT `-p cog-runner`: the repo root is a [package]".

Every cog uses the same release profile (quoted from `src/cogs/presence-field/Cargo.toml`):

```toml
[profile.release]
opt-level = "s"
lto = true
codegen-units = 1
panic = "abort"
strip = true
```

Source: cognitum-one/cogs rust-toolchain.toml, CLAUDE.md, Dockerfile.cog-batch, src/cogs/health-monitor/Dockerfile, .gitignore, .github/workflows/publish-cog.yml lines 412-415.

### K.5 How cogs are built and cross-compiled for the Pi Zero 2 W

Device to architecture mapping (README.md, reproduced verbatim):

| device | arch | Binary suffix |
|---|---|---|
| `pi-zero-2w` | armhf (`armv7-unknown-linux-gnueabihf`) | `-arm` |
| `v0-appliance` | aarch64 (`aarch64-unknown-linux-gnu`) | `-aarch64` |

ADR-020 gives the fuller table (verbatim):

| device | arch | triple | GCS prefix | suffix |
|---|---|---|---|---|
| `pi-zero-2w` | armhf | `armv7-unknown-linux-gnueabihf` | `cogs/arm/` | `-arm` |
| `v0-appliance` | aarch64 | `aarch64-unknown-linux-gnu` | `cogs/arm64/` | `-aarch64` |

The per-arch recipe is in `scripts/cog-targets.py`:

```python
DEVICE_ARCH = {
    "pi-zero-2w": "armhf",
    "v0-appliance": "aarch64",
}

ARCHES = {
    "armhf": {
        "triple": "armv7-unknown-linux-gnueabihf",
        "suffix": "arm",
        "gcs": "arm",
        "linker": "arm-linux-gnueabihf-gcc",
        "strip": "arm-linux-gnueabihf-strip",
        "apt": "gcc-arm-linux-gnueabihf libc6-dev-armhf-cross",
        "rustflags": "",
    },
    "aarch64": {
        "triple": "aarch64-unknown-linux-gnu",
        "suffix": "aarch64",
        "gcs": "arm64",
        "linker": "aarch64-linux-gnu-gcc",
        "strip": "aarch64-linux-gnu-strip",
        # Pi 5 is Cortex-A76 — match the appliance release-binary build flags.
        "apt": "gcc-aarch64-linux-gnu libc6-dev-arm64-cross",
        "rustflags": "-C target-cpu=cortex-a76",
    },
}
```

Usage of that script (from its docstring):

```
cog-targets.py --matrix [cog ...]   # GitHub Actions matrix JSON on stdout
cog-targets.py --arches <cog>       # space-separated arch names for one cog
```

A cog with a missing or empty `hardware_requirement` defaults to both devices in `cog-targets.py`, but CI (`ci.yml` job `manifest-validate`) fails if the key is missing or names an unknown device.

Local/offline build for a Seed (`scripts/build-all-arm.sh`): requires `arm-linux-gnueabihf-gcc` and `rustup target add armv7-unknown-linux-gnueabihf`, unsets `RUSTFLAGS`, sets `CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_LINKER=arm-linux-gnueabihf-gcc`, then for each cog directory runs:

```
( cd "$cog_dir" && cargo build --release --target "$TARGET" )
```

and copies `target/armv7-unknown-linux-gnueabihf/release/cog-<id>` to `dist/armv7/<binary name from cog.toml>` (for example `cog-health-monitor-arm`), then strips it. `build-all-arm64.sh` does the same for `aarch64-unknown-linux-gnu` into `dist/aarch64/`, renaming `-arm` to `-aarch64`, and accepts an optional list of cog ids. `dist/` is git-ignored.

Naming convention (ADR-018, enforced by `ci.yml`): the Cargo `[[bin]] name` must be `cog-<dirname>`; the deployed file name is `cog.toml`'s `binary` field, `cog-<id>-arm`.

Other build routes that appear in the repo or issues:

- Per-cog `Dockerfile` (91 cogs): `rust:latest`, adds the armv7 target and `gcc-arm-linux-gnueabihf libc6-dev-armhf-cross`, `cargo build --release --target armv7-unknown-linux-gnueabihf`, strips, and copies the binary into a `scratch` image. Note that it copies only `Cargo.toml`, `Cargo.lock*` and `src/` into `/build`, while every cog's `Cargo.toml` depends on `cog-sensor-sources` at `../../../crates/cog-sensor-sources`; the Dockerfile does not copy that crate (Analysis; I did not run it).
- `Dockerfile.cog-batch`: copies `crates/` and `src/cogs/` and builds one cog selected by `--build-arg COG=<id>`.
- The `health-monitor-v1.2.3` release was built with `cargo zigbuild` for `armv7-unknown-linux-gnueabihf`.
- In issue #11 the reporter cross-compiled with a different triple: `cargo build --release --target arm-unknown-linux-gnueabihf --features "esp32-udp esp32-uart"`.

Cargo features. Only two cogs declare features: `health-monitor` and `ruview-densepose`. Both have:

```toml
[features]
default = ["esp32-udp"]
esp32-uart = ["dep:serialport"]
esp32-udp = []
```

So at this commit a plain `cargo build --release` (which is what every script, Dockerfile and workflow in the repo runs; none passes `--features`) includes `esp32-udp` and excludes `esp32-uart`. The comment in `src/cogs/health-monitor/Cargo.toml` explains that `esp32-udp` was made a default feature precisely because "the registry build (Dockerfile.cog-batch passes no --features) silently degrades auto-mode to seed-stream/synthetic and rejects explicit `--source esp32-udp=`" (the subject of issue #11, section R.3). `--source esp32-uart=<path>` still requires a custom build with `--features esp32-uart`.

Source: cognitum-one/cogs README.md; docs/adrs/ADR-020-cog-build-publish-pipeline.md; scripts/cog-targets.py; scripts/build-all-arm.sh; scripts/build-all-arm64.sh; src/cogs/health-monitor/Dockerfile; Dockerfile.cog-batch; src/cogs/health-monitor/Cargo.toml; src/cogs/ruview-densepose/Cargo.toml; docs/adrs/ADR-018-tailscale-cog.md; cogs issue #11; release health-monitor-v1.2.3.

### K.6 CI workflows

| Workflow | Trigger | What it does |
|---|---|---|
| `ci.yml` ("CI") | push to `main`, pull requests | `changed-cogs` detects which cog directories changed (all cogs if `crates/cog-sensor-sources`, root `Cargo.toml` or `Cargo.lock` changed). `check` runs `cargo check --release --all-targets` and `cargo test --release --all-targets` in each changed cog directory (matrix, max 6 parallel). `shared-crates` does the same for `cog-sensor-sources`. `manifest-validate` requires `cog.toml` + `Cargo.toml` + `src/main.rs` in every cog, `id` equal to the directory name, bin name `cog-<dir>`, and a valid `hardware_requirement` (allowed: `pi-zero-2w`, `v0-appliance`). `integration-manifest-validate` runs `python3 scripts/cog_integrations_cli.py validate --all`, `tests/test_cog_integrations.py`, and checks there are exactly 4 integration schemas. `release-provenance-validate` runs `tests/test_cog_isolation.py` and `tests/test_cog_release_provenance.py`, `scripts/cog_release_schema_check.py`, requires a committed `Cargo.lock` next to every `release-policy.json`, runs `cargo check --locked` for `anomaly-detect`, and rejects committed private keys. `adr-required` (PR only) fails a PR that adds a new cog without a `docs/adrs/ADR-*<cog>*.md`. `asset-sha256-validate` (PR only) fails if a `cog.toml` `[[assets]]` entry has `sha256 = "TODO-...` unless the cog directory contains `.allow-unpublished-assets`. |
| `build-all-cogs.yml` ("Build All Cogs") | manual dispatch (`cogs`, `publish` inputs) | Cross-compiles every cog (or a subset) for each declared arch with `cargo build --locked --release --target <triple>` and emits the integration sidecar. Header comment: "The legacy publish=true request fails closed under ADR-155. This workflow has no production environment, cloud identity, or upload step." |
| `publish-cog.yml` ("Publish Cog") | manual dispatch, input `cog` | Cross-compiles one cog per arch (`cargo build --locked --release --target <triple>`), runs optional `src/cogs/<id>/publish-extra.sh`, emits the content-addressed integration manifest, computes sha256, dependency-lock digest, `cargo audit` scan, Syft CycloneDX SBOM, cosign keyless signature (verified back), isolation evidence via `cog-runner` against a native build, SLSA provenance, a policy-decision record, and a `release-evidence.json`. It refuses when `cog.toml` and `Cargo.toml` versions disagree. Its final step is `Refuse unsigned production publication (ADR-155 freeze)`, which prints "production Cog publication is frozen until a separately ratified Ed25519 signing authority is implemented" and exits 1. |
| `publish-cog-staging.yml` ("Publish Cog to Staging") | manual dispatch, input `cog`, environment `cogs-staging` | The same build plus upload under `gs://<evidence bucket>/staging/cogs/releases/<cog>/<version>/<arch>/...` using Workload Identity Federation. |
| `withdraw-cog-staging.yml` ("Publish Cog Withdrawal to Staging") | manual dispatch | Emits an immutable, signed, digest-specific withdrawal record (ADR-156 lane); "has no Firestore or runtime seeding authority". |
| `security.yml` | push to `main`, PRs, weekly cron (`0 6 * * 1`), manual | Calls the org-level reusable workflow `cognitum-one/.github/.github/workflows/security-scan.yml`. |

The README and `CLAUDE.md` describe `publish-cog.yml` as "the production publication surface" that "publishes immutable production objects after the `cogs-production` environment gate". The workflow file itself has no such environment and always ends in a refusal (see T.3).

Source: cognitum-one/cogs .github/workflows/ci.yml, build-all-cogs.yml, publish-cog.yml, publish-cog-staging.yml, withdraw-cog-staging.yml, security.yml; README.md; CLAUDE.md.

## L. What a cog is: runtime model

### L.1 The contract (ADR-001)

ADR-001 ("Cogs as plugins", Accepted, 2026-04-29) defines the model. Its context statement describes the Seed as "a Raspberry Pi Zero 2 W (512 MB RAM, single-core ARMv7-A at 1 GHz)". The decision, verbatim:

```
Each capability is a **cog**: a standalone Cargo crate under
`src/cogs/<cog-id>/` that:

1. Compiles to a single ARMv7 binary (`cog-<cog-id>-arm`) with
   `panic = abort`, `lto = true`, `strip = true`, `opt-level = "s"`.
2. Reads sensor data via the shared `cog-sensor-sources` crate (ADR-091
   contract: ESP32 UDP feature stream + seed-stream HTTP fallback).
3. Writes results back to the seed via `POST /api/v1/store/ingest` over
   loopback HTTP/1.0 (no TLS, no auth — loopback is trusted).
4. Declares its UI / config / console contract in `cog.toml` (sibling to
   `Cargo.toml`).
5. Supports `--once` and `--interval N` for both one-shot console runs and
   long-running sampling.
6. Is registered automatically by being in `src/cogs/` — the build script
   `scripts/build-all-arm.sh` loops over the directory.

Cogs **do not** statically link the seed agent. They are processes the agent
spawns, monitors, and restarts.
```

Consequences listed by ADR-001 that describe runtime behaviour:

- "**Bounded blast radius.** A cog crash takes down one detector, not the appliance. The seed agent can restart it on a backoff."
- "**Selective deployment.** A grocery-store seed runs `customer-flow`, `dwell-heatmap`, `queue-length`. A nursery seed runs `baby-cry`, `snore-monitor`, `respiratory-distress`. Same firmware, different cogs."
- "**Independent versioning.** Each cog has its own `Cargo.toml` version."
- "**Tiny binaries.** ... individual cogs land at 200–600 KB."
- "**Process overhead.** Each cog is a process; on a single-core ARM that matters. Mitigated by `--interval` defaulting to 3–10 s — cogs are mostly asleep."
- "**Schema drift risk.** Every cog re-implements its `IntrusionReport`-style output struct."
- "**No cross-cog memory.** A cog can't directly read another cog's state. They communicate only by writing vectors into the seed's RuVector store and reading them back via HTTP if needed."
- "Cogs are Rust-only in v1 — WASM cogs deferred."

The minimal main loop from ADR-001:

```rust
// src/main.rs — minimal contract
fn main() {
    let args: Vec<String> = std::env::args().collect();
    let once = args.iter().any(|a| a == "--once");
    let interval = parse_interval(&args).unwrap_or(3);

    loop {
        if let Ok(sensors) = cog_sensor_sources::fetch_sensors() {
            let report = analyze(&sensors);
            println!("{}", serde_json::to_string(&report).unwrap_or_default());
            let _ = store_to_seed(&report);
        }
        if once { break; }
        std::thread::sleep(Duration::from_secs(interval));
    }
}
```

What the 108 cogs actually do (counted by script over `src/cogs/*/src/*.rs`):

- 86 call `cog_sensor_sources::fetch_sensors()`; 4 call `fetch_sensors_persistent()` (`cardiac-arrhythmia`, `respiratory-distress`, `ruview-densepose`, `sleep-apnea`); 18 call neither (`health-monitor` and `presence-field` have their own socket code; `ppe-compliance` reads the store; the 11 `swarm-*` cogs, `network-firewall`, `cloud-inference`, `cognitive-pipeline`, `tailscale` do not read sensors).
- 104 contain a `POST /api/v1/store/ingest` call; the 4 that do not are `cloud-inference`, `cognitive-pipeline`, `swarm-deploy`, `tailscale`.
- 106 call the shared `cog_sensor_sources::handle_help`; `cloud-inference` and `cognitive-pipeline` do not use it.
- One JSON object per cycle is printed to stdout; diagnostics and `ALERT:` lines go to stderr (seen in every cog read in section P).

Note on the ADR numbering: the ADRs cited as "ADR-091" (self-contained sensor sources), "ADR-069" (ESP32 feature packet), "ADR-090", "ADR-092", "ADR-093", "ADR-095" (cogs as API providers), "ADR-100" (tailscale) and "ADR-104" (cog data-source selector / csi-relay) are in the `cognitum-one/seed` repository, not here (ADR-001 "Related work"). The README's phrase "`crates/cog-sensor-sources/` — shared sensor input crate (ADR-091)" refers to that seed ADR.

Source: cognitum-one/cogs docs/adrs/ADR-001-cogs-as-plugins-architecture.md; script counts over src/cogs.

### L.2 Process model, file locations, logs

What this repository states about how the Seed agent runs a cog (all of it indirect, since the agent lives in `cognitum-one/seed`):

| Aspect | Statement | Source |
|---|---|---|
| Spawn/supervise | "They are processes the agent spawns, monitors, and restarts." "The seed agent can restart it on a backoff." | ADR-001 |
| Install directory | The health-monitor binary on a seed was at `/var/lib/cognitum/apps/health-monitor/cog-health-monitor-arm`; tailscale "itself lives in /var/lib/cognitum/apps/tailscale/cog-tailscale-arm"; presence-field's default baseline path is `/var/lib/cognitum/apps/presence-field/baseline.json`; ADR-017 calls `/var/lib/cognitum/apps/<id>/` "the canonical sandbox path per seed ADR-095 §4". | issue #11; src/cogs/tailscale/src/main.rs line 56; src/cogs/presence-field/src/main.rs line 293; ADR-017 |
| Local binary cache | "scp into `/var/lib/cognitum/cog-binaries/cog-cognitive-pipeline-arm` as a local-cache hint to `/api/v1/apps/install`" | src/cogs/cognitive-pipeline/README.md lines 134-136 |
| Start arguments | A store start passes `args:[]` for health-monitor (so the cog runs with its built-in defaults). Config values with a `cli_arg` are the mechanism for passing flags; health-monitor's manifest exposes only `--interval`. | issue #38 |
| Environment injected by the agent | `COGNITUM_COG_TOKEN` (per-cog bearer; ADR-017, ADR-152), `COGNITUM_COG_DATA_DIR` (ADR-017: "The agent should set `COGNITUM_COG_DATA_DIR` at `/start` time"), `COG_CSI_BIND` (presence-field comment: under seed ADR-104 P2 "the agent sets COG_CSI_BIND to this cog's loopback fan-out port"), `COGNITUM_CSI_SOURCE` (issue #38: selecting a data source "injects `COGNITUM_CSI_SOURCE` (mapped to `--source esp32-udp=…` during transition)"). The cognitive-pipeline README says per-cog token issuance by the agent was "deferred" at the time of writing. | ADR-017; ADR-152; src/cogs/presence-field/src/main.rs lines 272-278; issues #38, #11 |
| Logs | The device API returns a JSON object with `output` and `errors` arrays for `GET /api/v1/apps/<id>/logs` (issue #2 shows `{output: [], errors: [...]}` and refers to the cog's `error.log`); ADR-152 refers to `output.log`. So stdout lines land in `output`/`output.log` and stderr lines in `errors`/`error.log`. | issue #2; ADR-152 |
| Concurrency cap | "per-seed resource budget (replace 3-cog count cap): deferred. Today's `if active_cogs < 3` fallback applies." ADR-017 likewise says the resource-budget check is "replacing the 3-cog count cap per seed ADR-095 §5". | src/cogs/cognitive-pipeline/README.md line 178; ADR-017 |
| Stop/restart | Restarting a cog that binds UDP can fail with `Address already in use` because "the old process's UDP socket isn't released before the new one binds"; the cross-reference names "the `/stop` no-`waitpid()` root cause" (seed#181) and crashed cogs appearing as `<defunct>`. | issue #38 |
| Zombie processes | "the cog also leaks 1 zombie process per install/uninstall cycle because the agent doesn't reap (cognitum-one/seed#17)". | issue #2 |
| Pre-installed cogs | health-monitor v1.0.0 was described as "featured, pre-installed" on a Seed at agent v0.20.1. | issue #3 |

Not established by this repo: the exact restart/backoff policy, whether the Seed agent enforces the `[console]` limits at runtime, the exact log file paths and rotation, and the user/sandbox the process runs under (ADR-018 says the tailscale wrapper runs `tailscaled` "as the seed's `genesis` user"). See U.

### L.3 Ports, loopback binding and network behaviour

| Port / address | Who uses it | Detail | Source |
|---|---|---|---|
| UDP `0.0.0.0:5006` | ESP32 CSI ingest port ("ADR-069 standard port"). Bound by whichever cog probes or listens first: `cog-sensor-sources` (2 s probe per cycle, or a persistent listener), `health-monitor` auto mode, `presence-field` default. | Unauthenticated; bound on all interfaces by default. Only one process can hold it at a time (issue #14). | crates/cog-sensor-sources/src/lib.rs lines 28, 35, 72-76; src/cogs/presence-field/src/main.rs line 278 |
| UDP `127.0.0.1:5106` | presence-field's default relay target for vitals/feature/fused packets. ADR-151's CLI synopsis says `127.0.0.1:5007` (see T.7). | A consumer must bind this port itself to receive (for example health-monitor with `--source esp32-udp=0.0.0.0:5106` in issue #38). | src/cogs/presence-field/src/main.rs line 298; ADR-151 |
| UDP 5005 | `swarm-edge-orchestrator` default (`--udp-port 5005`). Historical: `ruview-densepose` v1.0.0 used 5005 ("legacy CSI broadcast") before switching to 5006; a dead function `try_udp_csi()` still exists in that cog. | | src/cogs/swarm-edge-orchestrator/src/main.rs header; src/cogs/ruview-densepose/src/main.rs lines 30-32 |
| TCP `127.0.0.1:80` | The Seed agent's loopback HTTP API. Cogs use `GET /api/v1/sensor/stream`, `POST /api/v1/store/ingest`, and some `POST /api/v1/store/search` / `store/query`. HTTP/1.0, `Connection: close`, no TLS, no auth. | `cog-sensor-sources` allows overriding host:port with `COG_SENSOR_URL`; most cogs hard-code `127.0.0.1:80` for the store write. | ADR-001; crates/cog-sensor-sources/src/lib.rs lines 293-303 |
| TCP `127.0.0.1:8033` | `cognitive-pipeline` HTTP API (default `bind_port`). | Loopback only; agent proxies `/api/v1/cogs/cognitive-pipeline/<endpoint>`. | ADR-017 |
| TCP `127.0.0.1:8040` | `cloud-inference` HTTP API. | Loopback only; agent proxies `/api/v1/cogs/cloud-inference/*`. | ADR-152; src/cogs/cloud-inference/cog.toml |
| TCP `127.0.0.1:8044` | `tailscale` cog API. | Loopback only; agent proxies `/api/v1/cogs/tailscale/*`. | ADR-018 |
| Device API `169.254.42.1` | Used in repo examples as the Seed's USB address for `/api/v1/apps/...` and `/api/v1/cogs/...`. | The agent "auth gate (paired-only from WiFi; USB/loopback trusted) runs before the proxy forwards". | src/cogs/cognitive-pipeline/README.md; issue #2 |
| `169.254.42.2`, `169.254.42.3` | Example peer addresses in the `swarm-*` cogs' `allowed_commands`. | | src/cogs/swarm-*/cog.toml |

Loopback-only binding. "Cogs as API providers" (seed ADR-095, referenced by ADR-017, ADR-018, ADR-152) is the model for the three cogs that serve HTTP: the cog binds `127.0.0.1:<bind_port>`, declares `bind_loopback_only = true` in `[api]`, and is reachable only through the agent's `/api/v1/cogs/<id>/<endpoint>` proxy, which injects a per-cog bearer token that the cog validates. ADR-017's endpoint table for `cognitive-pipeline` (verbatim):

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/info` | open | cog status, model, memory, uptime |
| GET | `/models` | open | list available GGUFs, ready state, sha |
| POST | `/generate` | paired | inference (OpenAI-style request body) |
| POST | `/oai_chat` | paired | OpenAI chat-completions compatible |
| GET | `/pipeline/events?since=&limit=` | paired | cognitive event ring (delta-sync) |
| DELETE | `/pipeline/events` | paired | flush ring |

ADR-018's table for `tailscale` (verbatim):

| Method | Path | Purpose |
|---|---|---|
| GET | `/status` | tailscale status JSON + cog_state (redacts AuthURL) |
| GET | `/health` | 200 only if tailscaled socket responds |
| GET | `/peers` | peers section of status |
| POST | `/up` | re-auth with current config |
| POST | `/logout` | drop the device from the tailnet |

None of the presence, occupancy or vitals cogs serves HTTP. They have no listening TCP port; their only outputs are stdout JSON lines (retrievable through the agent's logs endpoint), vectors posted to the store, and, for `presence-field`, a JSON file and relayed UDP packets. The UDP ingest sockets are the exception to "loopback only": they bind `0.0.0.0` unless `COG_CSI_BIND` or a flag says otherwise, and the code itself calls this "an unauthenticated network boundary (`0.0.0.0:5006`)".

Source: as cited per row; crates/cog-sensor-sources/src/lib.rs lines 72-76.

### L.4 Sandbox / isolation limits: `[console]`, cog-runner, issues #60 and #62

Every `cog.toml` has a `[console]` block with three limits. Distribution across the 108 manifests: `max_runtime_secs` is 15 in 105 cogs, 30 in 2 (`cognitive-pipeline`, `tailscale`), 10 in 1 (`presence-field`); `output_limit_bytes` is 65536 in 107 and 32768 in 1 (`cloud-inference`).

```toml
[console]
allowed_commands = ["--once", "--once --interval 5", "--help"]
max_runtime_secs = 15
output_limit_bytes = 65536
```

These limits govern the per-cog "Console" in the Seed UI (ADR-017: "`--once` and `--info` are listed in `cog.toml [console] allowed_commands` so the seed UI's per-cog Console can call them safely"). They are not a description of how the long-running cog process is confined.

Issue #60 (author ruvnet, closed) established that until 2026-07-28 nothing in this repository enforced them:

| | count |
|---|---|
| `cog.toml` declaring `max_runtime_secs` | **109** |
| occurrences in `.rs` / `.py` / `.sh` / `.ts` anywhere in the repo | **0** |
| cogs depending on `agentvm` | **0** |
| control: same term in `.toml` | 109 ✓ |

`crates/cog-runner` was added to enforce them at spawn time and produce evidence. Its rationale (crate docs): `allowed_commands` and `output_limit_bytes` cannot be enforced by the cog itself ("a process cannot restrict how it was invoked"; "the writer cannot bound what the reader accepts"), and `max_runtime_secs` should not be ("a cog enforcing its own `max_runtime_secs` is self-attestation").

CLI:

```
cog-runner --cog-toml src/cogs/<id>/cog.toml --binary <path> --command "--once"
```

Arguments: `--cog-toml` (required), `--binary` (required), `--command` (default `--once`), `--cog-id` (default `unknown`). Exit codes: 0 all limits held; 1 a limit was breached (evidence still printed); 2 missing argument; 3 policy refused (unreadable/unparseable manifest, no `[console]` block, or a zero limit); 4 command refused (not in the allowlist) or spawn failure.

Behaviour (`crates/cog-runner/src/lib.rs`):

- Fail closed: no `[console]` block is refused; `max_runtime_secs == 0` or `output_limit_bytes == 0` is refused; an empty `allowed_commands` permits nothing.
- The command must match an allowlist entry exactly (string equality, not prefix). `--once --interval 5` is allowed only if that exact string is listed.
- The command string is split on whitespace and passed as argv to the binary; the child is polled every 25 ms and killed at `max_runtime_secs`.
- Output is read up to `output_limit_bytes + 1` (stdout first, then stderr with whatever budget remains) so truncation is a recorded fact.

Evidence JSON (`RunEvidence`): `cog_id`, `command`, `exit_code`, `killed_at_deadline`, `elapsed_ms`, `max_runtime_secs`, `output_bytes`, `output_limit_bytes`, `output_truncated`, `within_runtime_limit`, `within_output_limit`. Example from issue #62 (a cog that ignored `--help`):

```json
{
  "command": "--help",
  "exit_code": null,
  "killed_at_deadline": true,
  "elapsed_ms": 15011,
  "max_runtime_secs": 15,
  "within_runtime_limit": false
}
```

Issue #62 (closed): 107 cogs listed `--help` in `allowed_commands` and only one implemented it; the others fell through into the normal sensor loop and ran until killed at 15 s. Fixed by a shared helper in `cog-sensor-sources` (`handle_help`), which prints the cog's own `[console].allowed_commands` and exits 0 before any sensor work. At this commit 106 cogs call it. The help text it prints has this form (from `help_text`):

```
<bin_name> <version>

Commands the Cognitum console may invoke (cog.toml [console].allowed_commands):

  <bin_name> --once
  <bin_name> --once --interval 5
  <bin_name> --help

Run with no arguments to stream continuously.
```

Limits of this isolation, as stated by the maintainer in issue #60: "`runOnTarget: false` travels inside the evidence. The published artifact is cross-compiled for armhf/aarch64 and cannot execute on the runner, so the limits are proven against a native build of the same source at the same commit. Read it as 'the policy binds for this code', not 'the policy binds on a Seed'. Running on real hardware is the remaining gap." `cog-runner` is a build-pipeline tool; nothing in this repo shows it running on a Seed. There is also a Python equivalent, `scripts/cog_isolation.py`, with hard caps of 32 commands, 300 s runtime and 1 MiB output.

Beyond `[console]`, the repo declares the following isolation-related facts for one cog only, in `src/cogs/anomaly-detect/release-policy.json`: `"tenancyMode": "single-tenant-device"`, `"statePolicy": "none"`, `"networkPolicy": {"egressPolicy": "allowlist", "egressAllowlist": ["127.0.0.1"]}`. These are release-record declarations, not an enforcement mechanism in this repo. Issue #64 records a static audit (run from the website repo) that flags `health-monitor`, `presence-field` and `ruview-densepose` as "network_listen" cogs whose behaviour contradicts a naive single-tenant classification (they bind UDP sockets).

Source: cognitum-one/cogs crates/cog-runner/src/lib.rs, src/main.rs, tests/enforcement.rs; crates/cog-sensor-sources/src/lib.rs lines 476-564; scripts/cog_isolation.py; src/cogs/anomaly-detect/release-policy.json; cogs issues #60, #62, #64.

### L.5 Lifecycle as observed in issues

- ADR-019 (Stage B, on a V0 appliance cluster) describes the lifecycle used for validation as "install → configure (from `cog.toml`) → start → assert running + structured output/metrics → stop → remove", through "cognitum-cog-gateway `cog_ops` — the ADR-220 lifecycle: install → configure → run → status → logs → remove". That is the v0 appliance supervisor, not the Seed agent.
- On a Seed, issue #2 shows install by `POST /api/v1/apps/install` followed by reading `/api/v1/apps/<id>/logs`; issue #11 shows restart "via `POST /api/v1/apps/health-monitor/start`"; `swarm-deploy` uninstalls with `DELETE /api/v1/apps/{id}`.
- A cog that exits immediately (presence-field without a baseline, exit code 5) shows up as a defunct process (issue #38).
- A cog whose input is missing keeps running in a degraded mode rather than failing: issue #58 (health-monitor serving synthetic data for weeks) and the 6 "honest residuals" in ADR-019 ("`gait-analysis` (needs ESP32 UDP :5006 sensor feed, none live) ... These light up once their real input is present").

Source: cognitum-one/cogs docs/adrs/ADR-019-integrate-make-workspace-functional.md; cogs issues #2, #11, #38, #58; src/cogs/swarm-deploy/src/main.rs.

### L.6 CSI fan-out: `cognitum-csi-relay`, `COG_CSI_BIND`, `csi_packet_types`

The problem: every sensor cog wants UDP 5006, and only one process can bind it (issue #14, section R.4). The repository shows three generations of answer.

1. Per-cycle probe (original `cog-sensor-sources` behaviour). Each cog binds 5006 for up to 2 s per cycle, then releases it. Two cogs collide "roughly 60 % of the time" (reporter's estimate, issue #14).
2. presence-field as broker (ADR-151). "The cog **owns UDP 5006** (the ESP32 ingest port) and **relays** the vitals/feature packets to a loopback port, so a vitals cog (Health Monitor) can coexist on the same node feed without contending for :5006." The relay forwards packets whose magic is `0xC5110002`, `0xC5110003` or `0xC5110004` to `--relay` (default `127.0.0.1:5106`). Other cogs are pointed at the relay port with `COG_CSI_BIND` (crate doc: "override with `COG_CSI_BIND` when running behind the `presence-field` broker, which owns 5006 and relays vitals/feature packets to a loopback port (e.g. `0.0.0.0:5106`). Lets multiple cogs coexist.").
3. A dedicated relay in the Seed firmware (seed ADR-104 P2), referred to in this repo only through comments. `presence-field/src/main.rs` lines 272-275: "Under ADR-104 P2 the cognitum-csi-relay is the single binder on :5006 and the agent sets COG_CSI_BIND to this cog's loopback fan-out port, so presence-field becomes a relay consumer instead of binding the data port itself." Three manifests declare which packet types they want from that relay:

| Cog | `csi_packet_types` | Manifest comment |
|---|---|---|
| `presence-field` | `["raw"]` | "seed#213: consumes the raw CSI feed (0xC5110001). Declared for precision — the relay should not also fan vitals/feature packets at this cog." |
| `health-monitor` | `["vitals"]` | "seed#213: this cog consumes only the ESP32 vitals packet (0xC5110002), not the raw-CSI firehose. The agent turns this into a packet-type allowlist in the csi-relay routes so the relay stops flooding our receive socket." |
| `ruview-densepose` | `["feature"]` | "seed#213: consumes only the ESP32 feature packet (0xC5110003), so the csi-relay should not fan the raw-CSI firehose at this cog." |

Issue #38 describes the design intent of seed ADR-104 (at that time "pending review, not yet merged"): a store install/start modal with a "Data source" dropdown defaulting to "Synthetic (built-in)", a liveness scan of ESP32 streams, injection of `COGNITUM_CSI_SOURCE`, and in phase 2 "the relay as single binder + per-source fan-out to loopback cogs". Issue #11's last comment shows the v0-appliance equivalent in operation: `COG_CSI_BIND=127.0.0.1:51220` "and a valid relay route forwarding the ESP32's frames there".

Whether firmware 0.22.5 includes `cognitum-csi-relay`, which fan-out ports it assigns, and whether it sets `COG_CSI_BIND` for each cog is not stated anywhere in this repository (see U).

Analysis: `health-monitor` declares `csi_packet_types = ["vitals"]` but its code also consumes feature packets (`0xC5110003`) when no vitals packet is in the drain. If the relay honours the allowlist, health-monitor behind the relay receives only vitals packets and its feature-DSP path is never exercised.

Source: cognitum-one/cogs docs/adrs/ADR-151-presence-field.md; crates/cog-sensor-sources/src/lib.rs lines 31-37; src/cogs/presence-field/src/main.rs lines 272-278, 295-300, 376-388; src/cogs/{presence-field,health-monitor,ruview-densepose}/cog.toml; cogs issues #11, #14, #38.

### L.7 How RuView data is said to reach a cog

`docs/adrs/RUVIEW-CAPABILITY-MATRIX.md` gives this path (verbatim):

```
ESP32 (RuView firmware v0.6.3+)
    │  WiFi-CSI features extracted onboard
    │  packed into ADR-069 MAGIC_FEATURES UDP packet (8 LE-f32 features)
    ▼
seed agent (LAN UDP listener on :5006)
    │  re-packs into /api/v1/sensor/stream JSON shape
    ▼
cog (calls cog_sensor_sources::fetch_sensors())
    │  reads `samples[].value` array
    ▼
cog interpretation:
  - non-ruview cogs: treat as raw amplitudes
  - ruview cogs: interpret as 8 subcarrier amplitudes / pose proxies
```

It adds: "The same UDP magic packet feeds all cogs. Whether a cog 'uses ruview' is purely a matter of how it interprets the 8 features — there's no separate UDP channel." and "RuView features ... need ESP32 firmware **v0.6.3-esp32** or later. ... Cogs do not detect ESP32 firmware version; users must verify."

This diagram does not match the code in `cog-sensor-sources`, where the cog itself binds UDP 5006 and re-packs packets, and the agent's `/api/v1/sensor/stream` is only the fallback (see T.8). The three integration modes it defines (verbatim):

| Mode         | Behavior                                                                        |
| ------------ | ------------------------------------------------------------------------------- |
| **none**     | Cog ignores CSI specifics; uses raw amplitudes and variances only.              |
| **optional** | Cog has a `--ruview-mode` flag. When set, adds CSI-derived signals as evidence. Without the flag, falls back to non-CSI inputs. |
| **required** | Cog refuses to run without CSI input. Uses CSI subcarrier-amplitude shifts as primary signal. |

Per-cog matrix (verbatim):

| ADR  | Cog                       | Mode      | What CSI adds (when used)                                                |
| ---- | ------------------------- | --------- | ------------------------------------------------------------------------ |
| 002  | `fall-detect`             | optional  | Head-height proxy (drop > 75% reinforces impact stage; +20% confidence)  |
| 003  | `cough-detect`            | none      | -                                                                        |
| 004  | `baby-cry`                | none      | -                                                                        |
| 005  | `snore-monitor`           | none      | -                                                                        |
| 006  | `glass-break`             | none      | -                                                                        |
| 007  | `gunshot-detect`          | optional  | Post-peak CSI variance drop (people freezing) raises confidence +25%     |
| 008  | `package-detect`          | required  | Subcarrier-shift = primary signal for static-object presence            |
| 009  | `ppe-compliance`          | required* | Reads `ruview-densepose` skeleton output via store/search composition   |
| 010  | `slip-fall-zone`          | optional  | Cautious-gait CSI score (slow step rate proxy) joins risk fusion        |
| 011  | `water-leak`              | none      | -                                                                        |
| 012  | `smoke-fire`              | optional  | Plume signature (ratio of recent vs. early variance) as 3rd signal      |
| 013  | `frost-warning`           | none      | -                                                                        |
| 014  | `beehive-monitor`         | none      | -                                                                        |
| 015  | `predictive-maintenance`  | none      | -                                                                        |
| 016  | `parking-occupancy`       | required  | Per-zone subcarrier-amplitude is primary signal                         |

The `--ruview-mode` flag exists in exactly four cogs (`fall-detect`, `gunshot-detect`, `slip-fall-zone`, `smoke-fire`); it is a runtime flag, not a Cargo feature ("because the same binary handles both modes", ADR-002), even though ADR-001 describes declaring a `ruview` Cargo feature. No cog's `Cargo.toml` declares a `ruview` feature.

Source: cognitum-one/cogs docs/adrs/RUVIEW-CAPABILITY-MATRIX.md; docs/adrs/ADR-001, ADR-002; script search for `--ruview-mode` and `[features]`.

### L.8 ADR index (reproduced from `docs/adrs/README.md`)

Foundational:

| #   | Title                                              | Status   |
| --- | -------------------------------------------------- | -------- |
| 001 | Cogs as plugins | Accepted |
| 020 | Cog build & publish pipeline (dual-arch, hardware-gated) | Accepted |
| 153 | Optional runtime integration manifests | Accepted |
| 154 | Canonical Ed25519 Cog release records | Accepted |
| 155 | Signed runtime integration release binding | Accepted |
| 156 | Quorum-rooted release authority and separated staging custody | Superseded for routine releases |

New practical capability cogs (2026-04 wave):

| #   | Title                                   | Category   | RuView mode |
| --- | --------------------------------------- | ---------- | ----------- |
| 002 | Fall detection                          | health     | optional    |
| 003 | Cough detection                         | health     | -           |
| 004 | Baby cry detection                      | health     | -           |
| 005 | Snore monitor                           | health     | -           |
| 006 | Glass-break detection                   | security   | -           |
| 007 | Gunshot detection                       | security   | optional    |
| 008 | Package arrival detection               | retail     | required    |
| 009 | PPE compliance                          | industrial | required    |
| 010 | Slip / wet-floor zone                   | industrial | optional    |
| 011 | Water-leak detection                    | building   | -           |
| 012 | Smoke / fire detection                  | building   | optional    |
| 013 | Frost warning                           | agriculture| -           |
| 014 | Beehive monitor                         | agriculture| -           |
| 015 | Predictive maintenance (vibration FFT)  | industrial | -           |
| 016 | Parking occupancy                       | retail     | required    |

ADRs present in the directory but missing from that index: ADR-017 (Cognitive Pipeline cog, Proposed, 2026-05-07), ADR-018 (Tailscale Mesh VPN cog, Proposed, 2026-05-13, "Proposed for v0.22.5"), ADR-019 (Integrate the migrated cog workspace, Proposed but annotated "ADR-019 complete"), ADR-151 (Multi-node field-model presence cog, "Proposed (WIP — still-person detection pending, see Limitations)", 2026-06-15), ADR-152 (Cloud-inference provider cog, Proposed, 2026-07-17).

The categories in the index ("agriculture") do not all match the manifests: there is no `agriculture` category in any `cog.toml` (see section O for the actual categories).

Source: cognitum-one/cogs docs/adrs/README.md and the ADR files' header blocks.

## M. Manifest format (cog.toml)

There is no JSON Schema or written specification for `cog.toml` itself in this repository (issue #64: "this repo contains no `cognitum.cog.v1` contract schema. `cog.toml` carries `[cog]`, `[config]` and `[console]` and stops there."). The field reference below was built by parsing all 108 manifests with a script and counting which keys occur; meanings come from manifest comments, ADRs and the code that reads the fields.

### M.1 Top-level tables

| Table | Present in | Purpose |
|---|---|---|
| `[cog]` | 108 | Identity, catalog metadata, target hardware. |
| `[config]` and `[config.<key>]` | 108 | Typed configuration knobs "surfaced to the seed UI" (ADR-001), each mapped to a CLI flag. |
| `[console]` | 108 | Allowlisted one-shot commands and limits for the per-cog console. |
| `[api]` | 3 (`cloud-inference`, `cognitive-pipeline`, `tailscale`) | Loopback HTTP API that the agent proxies (seed ADR-095 §1). |
| `[mcp]` | 2 (`cloud-inference`, `cognitive-pipeline`) | MCP tools to register at the Seed's `/mcp` endpoint. |
| `[resources]` | 2 (`cloud-inference`, `cognitive-pipeline`) | RAM/CPU budget. |
| `[mesh]` | 1 (`cognitive-pipeline`) | Mesh permissions. |
| `[[assets]]` | 1 cog, 4 entries (`cognitive-pipeline`) | Sidecar files downloaded at install. |
| `[upstream]` | 1 (`tailscale`) | Pinned upstream version (`tailscale_version = "1.98.8"`), used by `publish-extra.sh`. |
| `[integrations.website]`, `[integrations.tailscale]`, `[integrations.web_mcp]` | 0 at this commit | Optional runtime integrations (ADR-153). Absent means disabled. |

### M.2 `[cog]` fields

| Field | Type | Present in | Meaning / allowed values |
|---|---|---|---|
| `id` | string | 108 | Cog id. Must equal the directory name (`ci.yml`). Pattern used by the tooling: `^[a-z0-9]+(?:-[a-z0-9]+)*$`. |
| `name` | string | 108 | Display name, e.g. "Presence Field". |
| `version` | string | 108 | Manifest version. Differs from `Cargo.toml`'s `[package].version` in 83 of 108 cogs at this commit (issue #65 counted 85 of 109). The Cargo version is the one compiled into the binary and printed by `--help`. `publish-cog.yml` refuses to publish when they disagree. The integration schema requires the form `^\d+\.\d+\.\d+$`. |
| `category` | string | 108 | Observed values and counts: `ai` 16, `health` 15, `security` 14, `research` 12, `building` 11, `swarm` 11, `developer` 7, `industrial` 7, `retail` 7, `signal` 6, `presence` 1, `network` 1. |
| `description` | string | 108 | One-line catalog description. |
| `binary` | string | 108 | Deployed file name, always `cog-<id>-arm` (the local Cargo bin is `cog-<id>`; renamed at publish time, ADR-018). The aarch64 build is named by replacing `-arm` with `-aarch64` (`build-all-arm64.sh`); `release-policy.json` for anomaly-detect names the aarch64 artifact `cog-anomaly-detect-arm64` instead (see T.9). |
| `hardware_requirement` | list of strings (a bare string is accepted) | 108 | Devices the cog builds for and may be installed on. Allowed: `pi-zero-2w`, `v0-appliance`. 107 cogs declare both; `tailscale` declares only `["pi-zero-2w"]`. CI fails if missing or unknown. |
| `hardware_override_allowed` | bool | 1 (`cognitive-pipeline`) | "alpha + dev seeds opt-in via `force_hardware: true`" (install-time override; ADR-017). |
| `csi_packet_types` | list of strings | 3 | Packet-type allowlist for the csi-relay. Observed values: `"raw"` (0xC5110001), `"vitals"` (0xC5110002), `"feature"` (0xC5110003). See L.6. |

ADR-017 and the cognitive-pipeline README spell the hardware key `hardware_requirements` (plural); every manifest, CI and `cog-targets.py` use `hardware_requirement` (singular). See T.10.

### M.3 `[config.<key>]` fields

199 config entries exist across the 108 manifests.

| Field | Type | Count | Meaning |
|---|---|---|---|
| `type` | string | 199 | Observed: `integer` (137), `float` (36), `string` (19), `boolean` (5), `number` (1, presence-field `thresh`), `select` (1, swarm-backup-restore `mode`). |
| `label` | string | 199 | UI label. |
| `description` | string | 160 | UI help text. |
| `default` | typed | 199 | Default value. |
| `min`, `max` | number | 174 each | Bounds for numeric types. |
| `step` | number | 27 | UI step for floats. |
| `unit` | string | 133 | Observed: `seconds` (121), `Hz` (5), `C` (2), `BPM` (2), `hours`, `ms`, `minutes` (1 each). |
| `cli_arg` | string | 199 | The command-line flag the value is passed as, e.g. `--interval`. 104 cogs expose `--interval`. |
| `advanced` | bool | 9 | Marks an advanced setting (e.g. anomaly-detect `cusum_threshold`). |
| `allowed` | list | 1 | Allowed string values (cognitive-pipeline `model_id`: `["smollm2-135m", "qwen2.5-0.5b-q4"]`). |
| `options` | list | 1 | Options for `type = "select"` (swarm-backup-restore: `["backup", "restore"]`). |
| `secret` | bool | 1 | tailscale `auth_key`: "marked `secret = true` per ADR-095. The agent's pairing-required input flow handles it". |

A manifest `cli_arg` is not a guarantee that the binary parses that flag. A script comparison of manifest `cli_arg` values against string literals in each cog's source found flags declared but never parsed in `intrusion` (`--detection-threshold`, `--trigger-count`), `anomaly-detect` (`--cusum-threshold`, `--cusum-drift`) and `vital-trend` (`--breathing-low`, `--breathing-high`, `--hr-low`, `--hr-high`, `--tachypnea-threshold`, `--tachycardia-threshold`). In those cases the corresponding values are hard-coded in the source and changing them in the UI has no effect (see T.11). The same comparison flagged `cloud-inference`, `cognitive-pipeline` and `tailscale`, but I did not verify those three (they may use a derive-style argument parser whose flag names are not string literals).

Conversely, flags a binary accepts are often not in its manifest: presence-field accepts `--bind`, `--relay`, `--baseline`, `--presence-file`, `--calibrate`, `--window`, `--breath-secs`, `--breath-snr`, `--breath-stable`, none of which is exposed; health-monitor and ruview-densepose accept `--source` and `--window-ms`, not exposed (issue #38).

### M.4 `[console]` fields

| Field | Type | Meaning |
|---|---|---|
| `allowed_commands` | list of strings | Exact argument strings the console may invoke. Matched by exact string equality in `cog-runner`. 31 cogs use `["--once", "--once --interval 5", "--help"]`. |
| `max_runtime_secs` | integer > 0 | Kill deadline for a console invocation. 15 (105 cogs), 30 (2), 10 (1). |
| `output_limit_bytes` | integer > 0 | Output cap. 65536 (107 cogs), 32768 (1). |

Two cogs do not list `--help`: `anomaly-detect` (`["--once", "--once --threshold 1.5", "--once --threshold 3.0"]`) and `intrusion` (`["--once", "--once --arm-after 5"]`); the other 106 do. presence-field lists only `["--help"]`, so it cannot be run or calibrated from the console at all.

### M.5 `[api]`, `[mcp]`, `[resources]`, `[mesh]`, `[[assets]]`

| Table.field | Meaning (from manifest comments and ADR-017) |
|---|---|
| `api.bind_loopback_only` (bool) | Cog binds 127.0.0.1 only; agent proxies `/api/v1/cogs/<id>/<endpoint>` to `http://127.0.0.1:<bind_port>/<endpoint>` with the per-cog bearer token. |
| `api.bind_port` (int) | Loopback port (`cloud-inference` 8040, `tailscale` 8044). `cognitive-pipeline` sets it via `config.bind_port` (default 8033, min 8001, max 9999) instead. The cloud-inference manifest comments that without `[api].bind_port` the agent's lookup "returns None and /api/v1/cogs/cloud-inference/* 404s". |
| `api.endpoints` (list of `{path, methods, auth}`) | Declared HTTP surface. `auth` is `"open"` or `"paired"`. |
| `mcp.tools` (list of `{name, endpoint, description}`) | MCP tool registrations, names of the form `seed.cog.<id>.<tool>`. The cognitive-pipeline README says install-time registration at the Seed's `/mcp` endpoint was deferred. |
| `resources.ram_mb`, `resources.cpu_pct` | Per-cog budget (cognitive-pipeline 200 / 80; cloud-inference 32 / 20). |
| `mesh.permissions` (list) | e.g. `["mesh.read"]`. |
| `assets[].id`, `filename`, `size_bytes`, `sha256`, `gcs_path`, `required_when` | Sidecar files the agent downloads from `gs://cognitum-apps/cogs/arm/<gcs_path>` at install, sha256-verifies and places under `<COG_DATA_DIR>/<filename>`. `required_when` is an expression over the user's config, e.g. `"config.model_id == 'smollm2-135m'"`. |

### M.6 Complete real manifests (verbatim)

`src/cogs/presence-field/cog.toml`:

```toml
[cog]
id = "presence-field"
name = "Presence Field"
version = "0.1.1"
category = "presence"
description = "Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Consumes raw CSI from the seed csi-relay (ADR-104 P2) on its fan-out port and publishes a presence file that vitals cogs read."
binary = "cog-presence-field-arm"
hardware_requirement = ["pi-zero-2w", "v0-appliance"]
# seed#213: consumes the raw CSI feed (0xC5110001). Declared for precision —
# the relay should not also fan vitals/feature packets at this cog.
csi_packet_types = ["raw"]

[config]

[config.thresh]
type = "number"
label = "Presence threshold"
description = "Residual energy multiple over the empty-room floor required to declare a person present. On-seed testing read lower than the 4.0 default, so this is tunable per site."
default = 4.0
min = 1.0
max = 100.0
cli_arg = "--thresh"

[config.quorum]
type = "integer"
label = "Node quorum"
description = "Number of nodes whose residual must exceed the threshold to declare presence (multi-node fusion). 1 = any node; 2+ = robust medical-grade N-of-M gate that rejects a single through-wall node."
default = 1
min = 1
max = 8
cli_arg = "--quorum"

[config.modes]
type = "integer"
label = "Environmental modes"
description = "Number of top environmental eigenmodes projected out of the signal, per node."
default = 8
min = 1
max = 32
cli_arg = "--modes"

[config.hold]
type = "integer"
label = "Presence hold"
description = "Seconds to keep presence latched true after the last detection."
default = 5
min = 1
max = 120
unit = "seconds"
cli_arg = "--hold"

[config.interval]
type = "integer"
label = "Evaluation interval"
description = "Seconds between presence evaluations."
default = 1
min = 1
max = 60
unit = "seconds"
cli_arg = "--interval"

[console]
allowed_commands = ["--help"]
max_runtime_secs = 10
output_limit_bytes = 65536
```

`src/cogs/health-monitor/cog.toml`:

```toml
[cog]
id = "health-monitor"
name = "Health Monitor"
version = "1.2.4"
category = "health"
description = "Combined vital signs dashboard with heart rate, breathing, presence, and apnea detection in one process"
binary = "cog-health-monitor-arm"
hardware_requirement = ["pi-zero-2w", "v0-appliance"]
# seed#213: this cog consumes only the ESP32 vitals packet (0xC5110002), not
# the raw-CSI firehose. The agent turns this into a packet-type allowlist in
# the csi-relay routes so the relay stops flooding our receive socket.
csi_packet_types = ["vitals"]

[config]

[config.interval]
type = "integer"
label = "Sampling interval"
description = "Seconds between measurements"
default = 10
min = 1
max = 3600
unit = "seconds"
cli_arg = "--interval"

[console]
allowed_commands = ["--once", "--once --interval 5", "--help"]
max_runtime_secs = 15
output_limit_bytes = 65536
```

`src/cogs/hvac-presence/cog.toml` (the minimal shape shared by most sensor cogs):

```toml
[cog]
id = "hvac-presence"
name = "HVAC Presence"
version = "1.0.0"
category = "building"
description = "Arrival/departure detection with debounce timers for HVAC control and schedule pattern tracking"
binary = "cog-hvac-presence-arm"
hardware_requirement = ["pi-zero-2w", "v0-appliance"]

[config]

[config.interval]
type = "integer"
label = "Sampling interval"
description = "Seconds between measurements"
default = 10
min = 1
max = 3600
unit = "seconds"
cli_arg = "--interval"

[console]
allowed_commands = ["--once", "--once --interval 5", "--help"]
max_runtime_secs = 15
output_limit_bytes = 65536
```

`src/cogs/cognitive-pipeline/cog.toml` (the only manifest that uses every optional table):

```toml
[cog]
id = "cognitive-pipeline"
name = "Cognitive Pipeline (FastGRNN + SmolLM2)"
version = "0.1.1"
category = "ai"
description = "FastGRNN anomaly gate + SmolLM2 sparse-LLM inference for on-device Pi Zero 2W cognitive events"
binary = "cog-cognitive-pipeline-arm"
hardware_requirement = ["pi-zero-2w", "v0-appliance"]

# ADR-095: list, not single string. ADR-094 hardware envelope says Pi Zero 2W
# is the canonical target; v0-appliance (Pi 5) can also run this comfortably.
hardware_override_allowed = true   # alpha + dev seeds opt-in via `force_hardware: true`

# ADR-095 §5: per-cog memory budget — counts against the seed's RAM envelope
# instead of just the 3-active-cogs cap. Sparse-LLM peak is ~180 MB on Pi Zero,
# rounding up for FastGRNN + cognitive ring overhead.
[resources]
ram_mb = 200
cpu_pct = 80

[config.model_id]
type = "string"
label = "GGUF model"
description = "Which model to load. smollm2-135m fits Pi Zero comfortably; qwen2.5-0.5b-q4 is tight."
default = "smollm2-135m"
allowed = ["smollm2-135m", "qwen2.5-0.5b-q4"]
cli_arg = "--model"

[config.bind_port]
type = "integer"
label = "HTTP bind port (loopback only — agent proxies)"
description = "Cog binds 127.0.0.1:<this>; agent forwards /api/v1/cogs/cognitive-pipeline/* to here."
default = 8033
min = 8001
max = 9999
cli_arg = "--port"

[config.deadline_secs]
type = "integer"
label = "Decode wall-clock deadline"
description = "Max seconds the cog will spend on a single /generate call before returning truncated."
default = 90
min = 5
max = 600
unit = "seconds"
cli_arg = "--deadline-secs"

[config.gate_threshold]
type = "float"
label = "FastGRNN anomaly threshold"
description = "Anomaly score above which the gate triggers SmolLM2 inference. Lower = more events, higher = fewer."
default = 1.0
min = 0.1
max = 10.0
step = 0.1
cli_arg = "--gate-threshold"

[config.event_ring_cap]
type = "integer"
label = "Cognitive event ring buffer size"
description = "How many cognitive events to keep in memory. Older events are evicted; ring persisted to JSONL."
default = 100
min = 10
max = 10000
cli_arg = "--ring-cap"

# ADR-095 §1: declared HTTP API surface — agent proxies /api/v1/cogs/<id>/<endpoint>
# to http://127.0.0.1:<bind_port>/<endpoint> with the per-cog bearer token.
[api]
bind_loopback_only = true
endpoints = [
  { path = "/info",            methods = ["GET"],    auth = "open" },
  { path = "/models",          methods = ["GET"],    auth = "open" },
  { path = "/generate",        methods = ["POST"],   auth = "paired" },
  { path = "/oai_chat",        methods = ["POST"],   auth = "paired" },
  { path = "/pipeline/events", methods = ["GET"],    auth = "paired" },
  { path = "/pipeline/events", methods = ["DELETE"], auth = "paired" },
]

# ADR-095 §1 + ADR-092: registers MCP tools at the seed's /mcp endpoint, so
# Claude users get this cog's capabilities in their tool palette without
# wrapping the HTTP API by hand.
[mcp]
tools = [
  { name = "seed.cog.cognitive-pipeline.info",     endpoint = "/info",            description = "Cognitive pipeline status + model + memory" },
  { name = "seed.cog.cognitive-pipeline.models",   endpoint = "/models",          description = "List available GGUF models" },
  { name = "seed.cog.cognitive-pipeline.generate", endpoint = "/generate",        description = "Run text generation against the loaded model" },
  { name = "seed.cog.cognitive-pipeline.events",   endpoint = "/pipeline/events", description = "Read cognitive events ring (delta-sync supported via ?since=)" },
]

[mesh]
permissions = ["mesh.read"]   # cognitive-event delta-sync needs to enumerate peers; no outbound send

# ADR-095 §4: sidecar GGUF model files. Agent fetches from gs://cognitum-apps/cogs/arm/<gcs_path>
# during install, sha256-verifies, places under <COG_DATA_DIR>/<filename>.
# `required_when` is evaluated against the user's config.json — only the model they selected
# is downloaded; switching models later re-runs the install flow for the new asset.
#
# `filename` includes a `<model-id>/` prefix because the cog code looks up models at
# `<COG_DATA_DIR>/<model-id>/{model.gguf,tokenizer.json}` (constructed in
# sparse_llm_api.rs::handle_sparse_generate). Agent must `mkdir -p` the parent before save.
#
# 2026-05-11 publish state: all four assets uploaded to GCS with real SHAs
# (smollm2 verified end-to-end on seed 1c2650b4; qwen verified via install-
# time fit check returning 409 on Pi Zero, fits on v0-appliance per sparse_llm.rs
# `DeviceClass::max_model_bytes`).
[[assets]]
id = "smollm2-135m"
filename = "smollm2-135m/model.gguf"
size_bytes = 105_454_144
sha256 = "8030f04528538d47bda434f6f0bdf3952c40a58123e4d5e755332f23731a8684"
gcs_path = "models/smollm2-135m-q4_k_m.gguf"
required_when = "config.model_id == 'smollm2-135m'"

[[assets]]
id = "smollm2-135m-tokenizer"
filename = "smollm2-135m/tokenizer.json"
size_bytes = 2_104_556
sha256 = "9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c"
gcs_path = "models/smollm2-135m-tokenizer.json"
required_when = "config.model_id == 'smollm2-135m'"

# Qwen2.5-0.5B-Instruct Q4_K_M is too big for Pi Zero (469 MB > 320 MB cap)
# but fits comfortably on v0-appliance (Pi 5, 8 GB). The agent's install
# handler runs a per-device size pre-check (`max_model_bytes_for_current_device`)
# and returns 409 Conflict on Pi Zero with a precise error before any
# download starts.
[[assets]]
id = "qwen2.5-0.5b-q4"
filename = "qwen2.5-0.5b-q4/model.gguf"
size_bytes = 491_400_032
sha256 = "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db"
gcs_path = "models/qwen2.5-0.5b-q4_k_m.gguf"
required_when = "config.model_id == 'qwen2.5-0.5b-q4'"

[[assets]]
id = "qwen2.5-0.5b-q4-tokenizer"
filename = "qwen2.5-0.5b-q4/tokenizer.json"
size_bytes = 7_031_645
sha256 = "c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539"
gcs_path = "models/qwen2.5-0.5b-tokenizer.json"
required_when = "config.model_id == 'qwen2.5-0.5b-q4'"

[console]
allowed_commands = ["--help", "--once", "--info"]
max_runtime_secs = 30
output_limit_bytes = 65536
```

Source: cognitum-one/cogs src/cogs/*/cog.toml (all 108 parsed by script); docs/adrs/ADR-001, ADR-017, ADR-018; .github/workflows/ci.yml; crates/cog-runner/src/lib.rs; cogs issues #38, #64, #65.

### M.7 Optional runtime integrations (ADR-153) and their JSON Schema

ADR-153 allows three optional tables, all default off:

```toml
[integrations.website]
enabled = false

[integrations.tailscale]
enabled = false

[integrations.web_mcp]
enabled = false
```

"An absent integration table normalizes to `{ "enabled": false }`. A disabled table may contain no other key. Enabled tables are independently validated; unknown fields fail the release." Source keys are snake_case; the emitted JSON is camelCase. `scripts/cog_integrations.py` is the validator and canonical emitter (`python3 scripts/cog_integrations_cli.py validate --all`). No cog at this commit enables any integration (no manifest has an `[integrations]` table), so every cog emits the all-disabled document.

Every build emits the canonical document, named `cog-<id>-integrations-v1-sha256-<hex>.json`. The top-level schema (`schemas/cog-integrations.v1.schema.json`), core part verbatim:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://cognitum.one/schemas/cog-integrations.v1.schema.json",
  "title": "Cognitum Cog Runtime Integrations v1",
  "description": "Canonical release projection of optional website, Tailscale attachment, and web MCP interfaces.",
  "type": "object",
  "required": [
    "schemaVersion",
    "cog",
    "integrations"
  ],
  "additionalProperties": false,
  "properties": {
    "schemaVersion": {
      "const": "cognitum.cog.integrations.v1"
    },
    "cog": {
      "type": "object",
      "required": [
        "id",
        "version"
      ],
      "additionalProperties": false,
      "properties": {
        "id": {
          "type": "string",
          "pattern": "^[a-z0-9]+(?:-[a-z0-9]+)*$"
        },
        "version": {
          "type": "string",
          "pattern": "^\\d+\\.\\d+\\.\\d+$"
        }
      }
    },
    "integrations": {
      "type": "object",
      "required": [
        "website",
        "tailscale",
        "webMcp"
      ],
      "additionalProperties": false
    }
  }
}
```

(The schema additionally defines each integration as either `{"enabled": false}` or a reference to the per-integration schema, and requires `tailscale.enabled = true` whenever an enabled website or web MCP declares `ingress = "tailscale"`.)

Required properties of the enabled forms:

| Schema | Required properties |
|---|---|
| `cog-integrations.website.v1.schema.json` | `enabled`, `artifact`, `port`, `basePath`, `healthCheck`, `auth`, `exposure`, `ingress` (optional `publicAccessApproval`) |
| `cog-integrations.tailscale.v1.schema.json` | `enabled`, `tailnet`, `hostname`, `tags`, `ephemeral`, `keyExpirySeconds`, `credentialBinding` |
| `cog-integrations.web-mcp.v1.schema.json` | `enabled`, `transport`, `protocolVersion`, `endpointPath`, `healthCheck`, `auth`, `allowedTools`, `scopes`, `cors`, `rateLimit`, `exposure`, `ingress` (optional `legacySseAcknowledged`, `publicAccessApproval`) |

ADR-153 is explicit that the per-deployment Tailscale attachment "is a different feature" from the `tailscale` cog a user installs on a Seed.

Source: cognitum-one/cogs docs/adrs/ADR-153-optional-runtime-integration-manifests.md; schemas/cog-integrations*.schema.json; scripts/cog_integrations.py.

### M.8 Release / registry contract fields (issues #64, #65; ADR-154 to ADR-156)

Issue #64 (open, author ruvnet) states that the website's release registry (`cognitum-one/website` `src/lib/cog-releases.schema.json`) requires 16 fields per release, that the pipeline produced 8 of them, and that the other 8 "are declared **nowhere**":

| required field | source today |
|---|---|
| `packaging` | — |
| `deploymentDriver` | — |
| `tenancyMode` | — |
| `statePolicy` | — |
| `stateSchemaVersion` | — |
| `rollbackCompatibility` | — |
| `networkPolicy.egressPolicy` | — |
| `residency.allowedRegions` / `residency.dataResidency` | — |

The issue proposed a `[contract]` block in `cog.toml`. What exists at this commit instead is a per-cog `release-policy.json` file (ADR-154 §2 "Operator declarations are source-controlled release policy"), and exactly one cog has one: `src/cogs/anomaly-detect/release-policy.json`, reproduced verbatim:

```json
{
  "schema": "cognitum.cog.release-policy.v1",
  "cogId": "anomaly-detect",
  "blueprintId": "anomaly-detect",
  "blueprintDigest": "sha256:1e54d94bb09b9f3e08cd7bc27e3d56a5a36e899e18a4e3963ca080e8842e6a69",
  "runtimeContractVersion": "cognitum.cog.v1",
  "packaging": "edge-cli-binary",
  "deploymentDriver": "edge-dispatch",
  "artifacts": {
    "armhf": {
      "binaryName": "cog-anomaly-detect-arm",
      "targetHardware": [
        "pi-zero-2w"
      ]
    },
    "aarch64": {
      "binaryName": "cog-anomaly-detect-arm64",
      "targetHardware": [
        "v0-appliance"
      ]
    }
  },
  "tenancyMode": "single-tenant-device",
  "statePolicy": "none",
  "stateSchemaVersion": "1",
  "rollbackCompatibility": {
    "compatibleWith": [],
    "migrationsReversible": true
  },
  "networkPolicy": {
    "egressPolicy": "allowlist",
    "egressAllowlist": [
      "127.0.0.1"
    ]
  },
  "runtimeIntegrations": {
    "manifest": {
      "schemaVersion": "cognitum.cog.integrations.v1",
      "cog": {
        "id": "anomaly-detect",
        "version": "1.2.0"
      },
      "integrations": {
        "website": {
          "enabled": false
        },
        "tailscale": {
          "enabled": false
        },
        "webMcp": {
          "enabled": false
        }
      }
    },
    "manifestDigest": "sha256:bf9d66ef9a79481c6353e1095bcb0365115aba52e1204474b2477294d42ba260",
    "staticWebsiteBundleDigest": null
  },
  "residency": {
    "allowedRegions": [
      "on-device"
    ],
    "dataResidency": "on-device"
  },
  "lifecycle": "available",
  "ratifiedBy": "operator-decision:2026-07-29"
}
```

`schemas/cognitum.cog.release-policy.v1.schema.json` requires: `schema`, `cogId`, `blueprintId`, `blueprintDigest`, `runtimeContractVersion`, `packaging`, `deploymentDriver`, `artifacts`, `tenancyMode`, `statePolicy`, `stateSchemaVersion`, `rollbackCompatibility`, `networkPolicy`, `runtimeIntegrations`, `residency`, `lifecycle`, `ratifiedBy`. Constants and enums in that schema: `schema` = `cognitum.cog.release-policy.v1`; `runtimeContractVersion` = `cognitum.cog.v1`; `packaging` = `edge-cli-binary`; `deploymentDriver` = `edge-dispatch`; `tenancyMode` = `single-tenant-device`; `statePolicy` in `none | ephemeral | persistent`; `networkPolicy.egressPolicy` in `deny-all | allowlist`; `lifecycle` = `available`.

`schemas/cognitum.cog.release-record.v1.schema.json` ("Complete signed Cog release record v1") requires: `cogId`, `blueprintId`, `blueprintDigest`, `version`, `releaseDigest`, `sourceCommit`, `runtimeContractVersion`, `packaging`, `deploymentDriver`, `artifactRef`, `tenancyMode`, `statePolicy`, `stateSchemaVersion`, `rollbackCompatibility`, `networkPolicy`, `runtimeIntegrations`, `provenance`, `securityAttestation`, `residency`, `lifecycle`.

The other release schemas (title, required properties):

| Schema file | Title | Required |
|---|---|---|
| `cognitum.cog.release-provenance.v1` | Cog release detached signature v1 | `schema`, `algorithm`, `keyId`, `payloadDigest`, `signature` |
| `cognitum.cog.release-validity.v1` | Signed bounded Cog release validity v1 | `schema`, `releaseDigest`, `releasePayloadDigest`, `cogId`, `issuedAt`, `signedAt`, `notBefore`, `expiresAt`, `detachedSignature` |
| `cognitum.cog.release-withdrawal.v1` | Immutable signed Cog release withdrawal v1 | `schema`, `releaseDigest`, `releasePayloadDigest`, `cogId`, `action`, `reasonCode`, `issuedAt`, `effectiveAt`, `issuer`, `detachedSignature` (optional `seededAt`) |
| `cognitum.cog.release-evidence-locations.v1` | Protected Cog release evidence locations v1 | `schema`, `bucket`, `integrity`, `objects` |
| `cognitum.cog.release-runtime-cache-policy.v1` | Cog release runtime cache outage policy v1 | `schema`, `clockSkewSeconds`, `negativeWithdrawalTtlSeconds`, `sources`, `onRefreshFailure` |
| `cognitum.cog.trust-bootstrap.v1` | Source-pinned 2-of-3 Cog trust bootstrap v1 | `schema`, `threshold`, `roots` |
| `cognitum.cog.trust-registry.v3` | Quorum-signed Cog trust registry v3 | `schema`, `sequence`, `previousRegistryDigest`, `issuedAt`, `notBefore`, `expiresAt`, `releases`, `withdrawals`, `signatures` |

Release evidence produced by `publish-cog.yml` for `anomaly-detect` (issue #60, maintainer comment), showing the evidence field names:

```json
"artifactDigest":           "sha256:42154913cbb57fd58e010548a833221a2afe73cf1768aa1e0ab00e9441d6cb25",
"dependencyLockDigest":     "sha256:e06a46cb…",
"sbomDigest":               "sha256:55e52bb1…",
"vulnerabilityScanDigest":  "sha256:f755b8a6…",
"signatureFormat":          "sigstore-bundle",
"signingToolVersion":       "cosign@v3.1.2",
"signatureVerified":        true,
"isolationEvidenceDigest":  "sha256:1cff79ea…",
"isolationPassed":          true
```

Issue #65 (open): because `publish-cog.yml` read the version from `cog.toml`, two runs "produced a **signed** `release-evidence.json` recording `"version": "1.0.0"` for a binary reporting 1.2.0", and "the store currently shows 1.0.0 for cogs that report 1.2.0". The maintainer's stated fix is to bump `[cog].version` in the disagreeing manifests; at this commit 83 manifests still disagree, so those cogs cannot be published by the refusing workflow.

Status of the signing design: ADR-154 (Ed25519 signature over the complete release record, via Google Cloud KMS `EC_SIGN_ED25519`, alongside but not replaced by cosign keyless evidence) and ADR-155 (binds the exact integration manifest and website bundle digest into the signed record; "production stays frozen") are Accepted. ADR-156 (2-of-3 quorum root, separated custody) is "Superseded for routine releases" as of 2026-08-31, with "Production deployment: NOT approved" in its header.

Source: cognitum-one/cogs issues #60, #64, #65; schemas/cognitum.cog.*.schema.json (required lists extracted by script); src/cogs/anomaly-detect/release-policy.json; docs/adrs/ADR-154, ADR-155, ADR-156 header blocks; config/cog-trust-bootstrap.v1.json.

## N. Installing and managing cogs

This repository does not document the Seed's app-management API. The agent that implements it is in `cognitum-one/seed`. What follows is every install/manage route that appears in this repo or its issues, with the evidence for each. Anything not listed in N.1 as "shown" should be treated as not documented here.

### N.1 Device API routes that appear in this repository

| Route | Shown? | Where and how |
|---|---|---|
| `POST /api/v1/apps/install` | Shown | Issue #2 reproduction; cognitive-pipeline README; `swarm-deploy` source. |
| `GET /api/v1/apps/<id>/logs` | Shown | Issue #2; cognitive-pipeline README ("visible via `GET /api/v1/apps/cognitive-pipeline/logs`"). |
| `POST /api/v1/apps/<id>/start` | Shown (one mention) | Issue #11: "restart via `POST /api/v1/apps/health-monitor/start`". |
| `DELETE /api/v1/apps/<id>` | Shown (in code) | `swarm-deploy/src/main.rs`: uninstall on a peer with `DELETE /api/v1/apps/{cog_id}`. |
| `/api/v1/cogs/<id>/<endpoint>` (proxy to a cog's loopback API) | Shown | ADR-017, ADR-018, ADR-152; cognitive-pipeline README. Only for cogs with an `[api]` table. |
| `GET /api/v1/sensor/stream` | Shown | Used by every sensor cog as fallback; issue #2 shows the response head. |
| `POST /api/v1/store/ingest` | Shown | Used by 104 cogs. |
| `POST /api/v1/store/query`, `POST /api/v1/store/search` | Shown | Issue #12 (`store/query` kNN result shape); `ppe-compliance` (`store/search` with `{"tag":..,"limit":..}`). |
| `GET /api/v1/apps`, `/api/v1/apps/installed`, `/api/v1/apps/available` | Not found in this repo | No occurrence in source, ADRs or issues. |
| `POST /api/v1/apps/<id>/stop` | Not found as a URL | Issue #38 discusses "the agent's stop→start" and "the `/stop` no-`waitpid()` root cause" but gives no full path. |
| `/api/v1/apps/<id>/data-source`, `/api/v1/apps/<id>/config` | Not found in this repo | Issue #38 describes a planned "Data source" dropdown in the store install/start modal (seed ADR-104); no endpoint is named. |

Exact examples that the repository contains (reproduced verbatim).

Install and read logs (issue #2, on "a freshly flashed v0.10.11.5 seed"):

```bash
# Install and run
curl -s -X POST http://169.254.42.1/api/v1/apps/install \
  -H 'Content-Type: application/json' -d '{"id":"ruview-densepose"}'

# Wait 30 s, then check logs
curl -sf http://169.254.42.1/api/v1/apps/ruview-densepose/logs
# Expected: output=[], errors contain "read: Resource temporarily unavailable (os error 11)"

# Confirm the endpoint itself works (from anywhere that can reach the seed)
curl -sf http://169.254.42.1/api/v1/sensor/stream | jq .samples | head
# Returns 6-channel samples array — proves /sensor/stream is healthy
```

Logs response shape, as filtered in issue #2:

```bash
$ curl -sf --interface en6 http://169.254.42.1/api/v1/apps/ruview-densepose/logs | jq '{output: .output | length, errors: .errors | length, last_err: .errors[-1]}'
{
  "output": 0,
  "errors": 10,
  "last_err": "[cog-ruview-densepose] error: read: Resource temporarily unavailable (os error 11)"
}
```

Install with configuration (cognitive-pipeline README, "On the seed (paired)"):

```bash
curl -XPOST http://169.254.42.1/api/v1/apps/install \
  -d '{"id":"cognitive-pipeline","config":{"model_id":"smollm2-135m"}}'
```

The README describes the handler: "The agent's install handler (ADR-095 §4, implemented in cognitum-one/seed#136) fetches the binary, evaluates each asset's `required_when` against the supplied config, downloads required assets from GCS, sha256-verifies, and reports per-asset progress in the install response." It also returns `409 Conflict` when a model is too large for the device (manifest comment).

Install body used by `swarm-deploy` when installing on a peer Seed (from source; the body is JSON `{"id": <cog>, "name": <cog>, "source": "swarm-deploy"}` sent to `<peer>:80`):

```rust
"install" => {
    let payload = serde_json::json!({
        "id": cog_id,
        "name": cog_id,
        "source": "swarm-deploy"
    });
    let body = serde_json::to_vec(&payload).unwrap_or_default();
    ("POST", "/api/v1/apps/install".to_string(), Some(body))
}
"uninstall" => {
    ("DELETE", format!("/api/v1/apps/{cog_id}"), None)
}
```

Calling a cog's proxied API (cognitive-pipeline README):

```bash
curl http://169.254.42.1/api/v1/cogs/cognitive-pipeline/models  # ready=true
curl -XPOST http://169.254.42.1/api/v1/cogs/cognitive-pipeline/generate \
  -d '{"prompt":"hello","max_tokens":5}'
```

Inferred (not shown as commands in this repo): a start call would be `curl -X POST http://169.254.42.1/api/v1/apps/<id>/start` and an uninstall `curl -X DELETE http://169.254.42.1/api/v1/apps/<id>`; the paths are attested (issue #11, `swarm-deploy`) but no curl form, request body, required headers or pairing/auth requirement for them is given here.

Authentication: the cognitive-pipeline README says of the agent, "The agent's auth gate (paired-only from WiFi; USB/loopback trusted) runs before the proxy forwards", and labels the install example "On the seed (paired)". No further detail about pairing is in this repo.

Source: cognitum-one/cogs issues #2, #11, #12, #38; src/cogs/cognitive-pipeline/README.md lines 104-147; src/cogs/swarm-deploy/src/main.rs lines 79-97; src/cogs/ppe-compliance/src/main.rs.

### N.2 Configuration and arguments

- Each `[config.<key>]` entry with a `cli_arg` is the mechanism by which a UI setting becomes a command-line flag (M.3). ADR-019 describes "configure (from `cog.toml`)" as a lifecycle step.
- A store start of health-monitor passes `args:[]` (issue #38), so only manifest-exposed config can change behaviour; flags not in the manifest (`--source`, `--calibrate`, ...) cannot be set from the store.
- The tailscale cog "Reads `<app_dir>/config.json` (auth_key, hostname, serve_agent, advertise_tags)" and honours `COG_APP_DIR`; the cognitive-pipeline manifest says `required_when` "is evaluated against the user's config.json". So an installed cog has a `config.json` in its app directory. Whether the agent turns `config.json` values into `cli_arg` flags for the other cogs at start is not shown in this repo.
- Console commands: only the exact strings in `[console].allowed_commands` (M.4).

Source: cognitum-one/cogs src/cogs/tailscale/README.md; src/cogs/cognitive-pipeline/cog.toml; issue #38; ADR-019.

### N.3 Store UI

- `https://seed.cognitum.one/store` is linked from `ui-templates/cogs-health-monitor-ui.html` ("Back to Cog Store", and `https://seed.cognitum.one/store#health`), and the other templates say their design tokens were "lifted verbatim from seed.cognitum.one/store".
- Issue #46 refers to "the public 89-cog catalog" with **Get** / **Deploy** buttons; issue #11 says "103 cogs in the registry" were tested on 2026-05-05; issue #65 says the marketplace detail modal renders the `version` field from `cog.toml`-derived data ("the store currently shows 1.0.0 for cogs that report 1.2.0"); issue #38 quotes registry rows with `has_binary:true`.
- Issue #38 is the key statement about the store's limits for presence detection: "The presence + real-vitals loop (presence-field + Health Monitor) **cannot be brought up through the cog store alone** — it requires out-of-band SSH steps." (section R.6).
- A device-local `/store` page and `http://<appliance>:9000/cogs` are not mentioned anywhere in this repository. The only references to port 9000 are for the v0 appliance: the cog supervisor "cognitum-cog-gateway :9000" (`.claude/workflows/integrate-cogs-appliance.js`), `http://127.0.0.1:9000/api/v1/v0/system/csi-events` (issue #26), `COG_SENSOR_URL=127.0.0.1:9000` (issue #11) and `POST /api/v1/v0/system/cogs/local/install {"cog_id":"sparse-llm"}` (issue #46).

Source: cognitum-one/cogs ui-templates/cogs-health-monitor-ui.html lines 190, 227-229; issues #11, #26, #38, #46, #65.

### N.4 Registry and binary URLs

| Item | Value | Source |
|---|---|---|
| Install catalog | `app-registry.json`, "lives in **cognitum-one/seed**; bump it by hand from a publish run's immutable URI + sha256 summary". Also referred to as `gs://cognitum-apps/app-registry.json` and `scripts/cognitum/app-registry.json`. | README.md; ADR-020 §3; cognitive-pipeline README line 117; tailscale README line 35 |
| Legacy binary objects (Seed, armhf) | `gs://cognitum-apps/cogs/arm/cog-<id>-arm` ("latest pointer") and `gs://cognitum-apps/cogs/arm/cog-<id>-v<ver>-arm` (versioned) | issue #11 |
| Legacy binary objects (v0, aarch64) | `gs://cognitum-apps/cogs/arm64/cog-<id>-aarch64`; HTTP form `https://storage.googleapis.com/cognitum-apps/cogs/arm64/cog-sparse-llm-aarch64` | ADR-020; issue #46 |
| Assets | `gs://cognitum-apps/cogs/arm/models/...`, `gs://cognitum-apps/cogs/arm/tailscale/0.1.0/tailscaled-armhf` | ADR-017; ADR-018 |
| New immutable layout (ADR-153) | `gs://cognitum-apps/cogs/releases/<id>/<version>/<arch>/<kind>/sha256/<digest>/<name>` and `gs://cognitum-apps/staging/cogs/releases/...`; `kind` is `binary`, `integrations`, `website` or `assets`; create-only (`--if-generation-match=0`) | ADR-153 §5 |
| Evidence by digest | `gs://cognitum-apps/cogs/by-digest/42154913…/release-evidence.json` | issue #60 |
| Registry row fields mentioned | `version`, `sha` (sha256), `source_sha`; `has_binary`; `targets.appliance.binary`, `size_kb`; `binary_url` (per-install override on the v0 supervisor) | release health-monitor-v1.2.3; issues #38, #46; ADR-019 |

Issue #11 reports that the "latest pointer" and the versioned object for health-monitor v1.2.0 were "**different binaries with different shas** — `b370fef6` vs `1d69c086`", i.e. the mutable alias was overwritten after the version was cut. ADR-153 later forbids writing mutable aliases for new releases.

The only GitHub release in the repo, `health-monitor-v1.2.3` (published 2026-06-19 by proffesor-for-testing), carries one asset, `cog-health-monitor-arm`, and states:

```
Version-only bump (1.2.1→1.2.3, no code change) to close a registry/source drift: the fleet shipped **1.2.2** with no committed source. This release marks a **reproducible** armv7 build whose bytes match the published store binary.

**Artifact** (also at `gs://cognitum-apps/cogs/arm/cog-health-monitor-arm`)
- `cog-health-monitor-arm` · armv7-unknown-linux-gnueabihf · `cargo zigbuild`
- SHA-256: `877eefe71535163049b2e0b566c7cb6abb7c5cd7a90e81c82f27d22baea45b78`
- source_sha: `72e2b8403b7cfb77f80b8105b4b388b1dc3c8770`

**Verified**: seed-only install on bench seed `b9a065a9` → agent reports `v=1.2.3 running`, on-disk sha == built sha. Fleet registry updated (version/sha/source_sha).
```

Source: as cited per row; _api/cogs-release-health-monitor-v1.2.3.md.

### N.5 Signing and provenance

- The agent verifies sha256 for `[[assets]]` after download (ci.yml comment: "asset sha256 in cog.toml is what the agent's install handler verifies after the GCS download"). Whether and how the agent verifies the cog binary's hash or signature at install is not described in this repo, beyond the registry carrying a sha256.
- The publish pipeline generates, per build: sha256, dependency-lock digest, `cargo audit` result, CycloneDX SBOM, a cosign keyless Sigstore bundle (`<binary>.sigstore.json`), SLSA build provenance in GitHub's attestation store, isolation evidence, and a policy-decision record with gates labelled A2 (provenance), A3 (reproducibility), A4 (SBOM), A5 (vulnerability scan), A6 (isolation), A7 (signature), A8 (policy decision).
- A second, non-interchangeable signature (Ed25519 over the complete release record) is specified by ADR-154/155 and is staging-only. Production publication from `publish-cog.yml` is frozen (K.6).
- `config/cog-trust-bootstrap.v1.json` pins three Ed25519 root public keys (roles `security-custodian`, `platform-custodian`, `independent-auditor`), threshold 2.
- Nothing in this repo shows a Seed verifying any of these signatures. The consumer named throughout is the website / control-plane release gate ("`cognitum-one/website`'s release gate (ADR-113 §12)").

Source: cognitum-one/cogs .github/workflows/publish-cog.yml (step names); .github/workflows/ci.yml lines 300-310; docs/adrs/ADR-154, ADR-155; config/cog-trust-bootstrap.v1.json; issue #60.

### N.6 Sideloading your own cog

There is no documented, supported procedure in this repository for installing a self-built cog on a Seed. What the repo does show:

1. Replace an installed binary in place (requires shell access and root on the Seed). Issue #11, reporter's steps: "I cross-compiled `src/cogs/health-monitor` from current `main` ... and deployed via `sudo cp` to `/var/lib/cognitum/apps/health-monitor/cog-health-monitor-arm` on the seed", then "restart via `POST /api/v1/apps/health-monitor/start`".
2. Local binary cache hint. cognitive-pipeline README: "scp into `/var/lib/cognitum/cog-binaries/cog-cognitive-pipeline-arm` as a local-cache hint to `/api/v1/apps/install`". No further explanation of the cache semantics is given.
3. Run the binary by hand, unmanaged. Issue #37: "Cogs were run ad-hoc for the test; not installed as managed apps." Issue #38 lists "hand-run binaries" and SSH as the current workaround for presence-field calibration.
4. On the v0 appliance supervisor only: a per-install `binary_url` override (ADR-019).
5. Aspirational statement in ADR-001: "A vendor publishes a cog binary + `cog.toml` to the cog store; the seed pulls and runs it. No firmware fork." No third-party publishing flow exists in this repo; the registry is hand-edited in the seed repo.

All three practical routes (1 to 3) require SSH access to the Seed, which this repo neither documents nor gives credentials for.

Source: cognitum-one/cogs issues #11, #37, #38; src/cogs/cognitive-pipeline/README.md; docs/adrs/ADR-001, ADR-019.

## O. Cog catalog

The table is generated by script from the 108 `cog.toml` and `Cargo.toml` files and from a scan of each cog's source for the sensor entry point it calls. Checks performed: 108 rows; every `id` equals its directory name; categories sum to 108 (ai 16, health 15, security 14, research 12, building 11, swarm 11, developer 7, industrial 7, retail 7, signal 6, presence 1, network 1); 83 rows show two versions.

Column notes:

- Version: one value means `cog.toml` and `Cargo.toml` agree; `a / b` means `cog.toml` says `a` and `Cargo.toml` (the compiled-in version) says `b`.
- Sensor / data source: what the code calls, not what the description claims. "`fetch_sensors()`" means the shared 2-second UDP 5006 probe with fallback to the agent's `/api/v1/sensor/stream` (section Q).
- Every cog has `hardware_requirement = ["pi-zero-2w", "v0-appliance"]` except `tailscale` (`["pi-zero-2w"]`).
- Presence relevance is my classification: "yes" means the cog emits a presence, occupancy or people-count field; "related" means motion, vitals or pose signals that depend on a person being present; "no" otherwise. 22 cogs are "yes", 15 "related".

| id | version (cog.toml / Cargo.toml if different) | category | description (cog.toml) | sensor / data source (from source code) | manifest config (cli_arg=default) | presence / occupancy relevance |
|---|---|---|---|---|---|---|
| `adversarial` | 1.0.0 / 1.2.0 | developer | Detect tampered/spoofed signals via statistical tests for artificial regularity and temporal inconsistencies | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `air-quality-index` | 1.0.0 / 1.2.0 | health | AQI from PM2.5/CO2 proxy using EPA breakpoint formulas with Welford online statistics | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=30 | no |
| `anomaly-attractor` | 1.0.0 / 1.2.0 | ai | Strange attractor analysis via delay embedding, Lyapunov exponent estimation, and chaos detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `anomaly-detect` | 1.2.0 | health | Welford online statistics + CUSUM drift detection on sensor streams | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --threshold=2.5, --cusum-threshold=5.0, --cusum-drift=0.5 | related (generic signal anomaly) |
| `audit-logger` | 1.0.0 / 1.2.0 | security | Tamper-proof event logging with hash-chain and witness attestation, optional cloud forwarding | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5, --cloud="" | no |
| `baby-cry` | 1.0.0 | health | Sustained mid-band energy detector for nursery / infant monitoring. Audio-only, no camera. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --cry-z=2.5, --cry-min-secs=2, --cooldown=15 | no |
| `beehive-monitor` | 1.0.0 | building | Acoustic hive state classifier. Detects healthy / chaotic / queenless / swarming / robbing via hum-band energy + chaos + piping autocorr. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --chaos-z=1.5, --robbing-z=3.0 | no |
| `behavioral-profiler` | 1.0.0 / 1.2.0 | security | Online k-means codebook of normal signal patterns with anomaly flagging at >2.5 sigma | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | no |
| `breathing-sync` | 1.0.0 / 1.2.0 | health | Cross-correlation and phase coherence between sensor channels to detect synchronized breathing | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | related (vitals) |
| `cardiac-arrhythmia` | 1.2.1 | health | HRV analysis using RMSSD and pNN50 from bandpass-filtered heart rate signal for arrhythmia detection | `fetch_sensors_persistent()` (persistent UDP 5006 listener, else seed-stream) | --interval=5 | related (vitals) |
| `clean-room` | 1.0.0 / 1.2.0 | industrial | Enforce maximum headcount in controlled environments via simultaneous presence counting | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=3, --max-occupancy=4 | yes (headcount) |
| `cloud-inference` | 0.1.1 | ai | Forwards OpenAI-compat /v1/chat/completions to the metered meta-llm gateway (cognitum-auto). Standalone provider cog per ADR-090 §e — the seed reaches Tier-3 cloud inference through this cog. | none (does not call cog-sensor-sources fetch) | --port=8040, --inference-base-url="https://api.cognitum.one", --timeout-secs=60 | no |
| `cognitive-pipeline` | 0.1.1 | ai | FastGRNN anomaly gate + SmolLM2 sparse-LLM inference for on-device Pi Zero 2W cognitive events | none (does not call cog-sensor-sources fetch) | --model="smollm2-135m", --port=8033, --deadline-secs=90, --gate-threshold=1.0, --ring-cap=100 | no |
| `coherence` | 1.0.0 / 1.2.0 | developer | Signal quality monitor with per-channel coherence metrics, quality scores, and noise floor estimation | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `coherence-gate` | 1.0.0 / 1.2.0 | signal | Filter signals by channel-pair coherence, only passing clean data above threshold with SNR estimation | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --threshold=0.7 | no |
| `confined-space` | 1.0.0 / 1.2.0 | industrial | Monitor workers in confined spaces with presence duration tracking, breathing analysis, and inactivity alerts | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=2 | yes (worker_present) |
| `cough-detect` | 1.0.0 | health | Acoustic transient + spectral cough detector with 30s cluster aggregation. Early-warning signal for respiratory illness. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --transient-z=3.0, --cluster-window=30, --alert-count=3 | no |
| `customer-flow` | 1.0.0 / 1.2.0 | retail | Count entries/exits using directional detection with hourly traffic and conversion ratio reporting | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (entries/exits, inside count) |
| `dream-stage` | 1.0.0 / 1.2.0 | health | Sleep stage classification (deep, REM, light, wake) from movement and breathing patterns | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=60 | no |
| `dtw-gesture-learn` | 1.0.0 / 1.2.0 | ai | Dynamic Time Warping gesture recognition — record templates and match new signals with confidence scoring | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `dwell-heatmap` | 1.0.0 / 1.2.0 | retail | Track dwell time per zone with rolling 1-hour window heatmap and top zones reporting | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (per-zone dwell) |
| `elevator-count` | 1.0.0 / 1.2.0 | building | Count people by signal disruption intensity with online linear regression calibration | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (people count from variance) |
| `emotion-detect` | 1.0.0 / 1.2.0 | research | Arousal/valence estimation from body movement patterns using the Russell circumplex model | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `energy-audit` | 1.0.0 / 1.2.0 | building | Learn daily usage patterns with hourly Welford statistics, detect wasted energy and report savings estimates | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=60 | yes (presence vs schedule) |
| `energy-harvester` | 1.0.0 / 1.2.0 | research | Monitor power metrics, track solar input vs battery drain, compute energy balance and duty cycle recommendations | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `ewc-lifelong` | 1.0.0 / 1.2.0 | ai | Elastic Weight Consolidation to prevent catastrophic forgetting of learned baselines | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `fall-detect` | 1.0.0 | health | Two-stage impact + stillness fall detector over ambient feature stream (ESP32 motion / mic). Optional ruview-mode for CSI-based pose reinforcement. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --impact-threshold=6.0, --stillness-window=8, --cooldown=30, --ruview-mode=False | related (motion/stillness event) |
| `federated-learning` | 1.0.0 / 1.2.0 | ai | Cross-seed model averaging via federated parameter aggregation weighted by sample count | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=30 | no |
| `flash-attention` | 1.0.0 / 1.2.0 | signal | Adaptive sensing that focuses processing on highest-information channels by variance and entropy ranking | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --top-k=4 | no |
| `fleet-auth` | 1.0.0 / 1.2.0 | security | Device fleet authentication with Ed25519 keypairs, challenge-response, and device registry | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=30 | no |
| `forklift-proximity` | 1.0.0 / 1.2.0 | industrial | Detect large moving objects via strong multi-channel signal disruption with rapid approach alerting | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1 | related (large-object motion) |
| `frost-warning` | 1.0.0 | building | Predicts frost 6 hours ahead via temperature trend + dewpoint-depression gate. Field/orchard agriculture. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --frost-threshold=2.0, --projection-hours=6, --dewpoint-min-depression=3.0 | no |
| `gait-analysis` | 1.0.0 / 1.2.0 | health | Walking cadence, symmetry ratio, regularity index, and fall risk scoring via autocorrelation | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | related (walking_detected) |
| `gesture` | 1.0.0 / 1.2.0 | developer | Core gesture recognition building block using template-based DTW matching | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | no |
| `gesture-language` | 1.0.0 / 1.2.0 | research | Recognize predefined gesture patterns using Dynamic Time Warping against stored templates | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `ghost-hunter` | 1.0.0 / 1.2.0 | research | Detect unexplained environmental anomalies via multi-channel correlation breakdown | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `glass-break` | 1.0.0 | security | Two-phase bang + shatter acoustic detector. Distinguishes glass break from ordinary impulse noise. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --bang-z=5.0, --shatter-window-ms=500, --cooldown=30 | no |
| `goap-autonomy` | 1.0.0 / 1.2.0 | ai | Goal-Oriented Action Planning for autonomous action sequence planning and execution | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `gunshot-detect` | 1.0.0 | security | Saturating peak + exponential decay acoustic detector with optional ruview CSI motion-drop reinforcement. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --peak-threshold=0.95, --decay-frames=4, --cooldown=30, --ruview-mode=False | no |
| `happiness-score` | 1.0.0 / 1.2.0 | research | Composite well-being score from movement, breathing regularity, and activity on a 0-100 scale | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `health-monitor` | 1.2.4 | health | Combined vital signs dashboard with heart rate, breathing, presence, and apnea detection in one process | `--source auto` (persistent UDP listener: vitals 0xC5110002 / features 0xC5110003, else seed-stream); also seed-stream, esp32-udp=, esp32-uart= | --interval=10 | yes (presence_detected + vitals) |
| `hvac-presence` | 1.0.0 / 1.2.0 | building | Arrival/departure detection with debounce timers for HVAC control and schedule pattern tracking | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | yes (present, arrival/departure) |
| `hyperbolic-space` | 1.0.0 / 1.2.0 | research | Map signal vectors into the Poincare ball model for hierarchical relationship analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `interference-search` | 1.0.0 / 1.2.0 | developer | Grover-inspired amplitude amplification for rapid anomaly detection in large feature spaces | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `intrusion` | 1.0.0 / 1.2.0 | security | Baseline learning + combined z-score alerting for unauthorized presence | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=3, --arm-after=60, --detection-threshold=3.0, --trigger-count=2 | yes (entry vs learned baseline) |
| `intrusion-detect-ml` | 1.0.0 / 1.2.0 | security | Online learning with Welford stats and nearest-neighbor classification against baseline vectors | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=3 | yes (entry vs baseline vectors) |
| `lighting-zones` | 1.0.0 / 1.2.0 | building | Movement-based zone lighting control with auto-off timeout as people move between rooms | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (per-zone presence -> lights) |
| `livestock-monitor` | 1.0.0 / 1.2.0 | industrial | Detect animal activity patterns, distress signals, and escape events via CSI analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | related (animal_present) |
| `loitering` | 1.0.0 / 1.2.0 | security | State machine that detects stationary presence beyond a configurable time threshold | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --loiter-time=120 | yes (presence + stationarity) |
| `meeting-room` | 1.0.0 / 1.2.0 | building | Binary occupied/free status with confidence, meeting duration, and utilization tracking | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | yes (occupied/free) |
| `meta-adapt` | 1.0.0 / 1.2.0 | ai | Self-tuning cog that auto-adjusts thresholds via golden section search optimization | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `micro-hnsw` | 1.0.0 / 1.2.0 | ai | Hierarchical Navigable Small World graph for fast on-device fingerprint matching and classification | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `music-conductor` | 1.0.0 / 1.2.0 | research | Extract tempo from periodic arm gestures via autocorrelation for conductor gesture reading | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --sample-rate=100.0 | no |
| `network-firewall` | 1.0.0 / 1.2.0 | security | Monitor and block unauthorized outbound network connections per cog | none (does not call cog-sensor-sources fetch) | --interval=10 | no |
| `neural-trader` | 1.0.0 / 1.2.0 | ai | Market data analysis with OHLCV embedding, pattern matching, and trend detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=60 | no |
| `occupancy-zones` | 1.0.0 / 1.2.0 | building | Count people per zone using variance-above-threshold presence detection per channel | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (per-zone occupancy) |
| `optimal-transport` | 1.0.0 / 1.2.0 | signal | Wasserstein distance between signal distributions over time for shape-aware motion measurement | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `package-detect` | 1.0.0 | retail | Sustained CSI-shift detector for porch / loading bay package arrivals and departures. Requires ESP32 CSI ruview input. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=2, --persistence=30, --shift-z=2.5 | related (static-object presence) |
| `pagerank-influence` | 1.0.0 / 1.2.0 | ai | Graph-based influence detection using channel correlation PageRank to find the most influential person | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `panic-motion` | 1.0.0 / 1.2.0 | security | Detect sudden panicked or erratic movement via high-frequency energy and jerk analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1 | related (motion) |
| `parking-occupancy` | 1.0.0 | retail | Per-zone parking occupancy via ESP32 CSI subcarrier-amplitude shift. Tracks utilization and churn-per-hour. Requires ruview. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5, --zones=4, --threshold=0.4 | yes (zone occupancy; vehicles) |
| `pattern-sequence` | 1.0.0 / 1.2.0 | ai | Daily routine detection via hourly pattern matching and deviation scoring | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=60 | no |
| `perimeter-breach` | 1.0.0 / 1.2.0 | security | Multi-zone perimeter monitoring with entry direction detection via zone trigger sequence | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=2, --threshold=3.0 | yes (per-zone breach) |
| `person-matching` | 1.0.0 / 1.2.0 | signal | Distinguish multiple people in the same room via signal feature clustering | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --max-people=5 | yes (distinct-people clustering) |
| `plant-growth` | 1.0.0 / 1.2.0 | research | Track plant growth rate, day/night cycles, and rolling 24-hour statistics | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=300 | no |
| `ppe-compliance` | 1.0.0 | industrial | Cog-composition layer: alerts when ruview-densepose detects presence in a restricted zone without an accompanying PPE-camera-cog confirmation vector. | no sensor read; `POST /api/v1/store/search` on the Seed store | --interval=5, --zone="restricted", --confirmation-window=60 | related (uses densepose vectors as presence proxy) |
| `predictive-maintenance` | 1.0.0 | building | Vibration harmonic analyzer for rotating equipment. Tracks F1 / 2×F1 / high-order / sideband energy to score degradation severity. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --baseline-mins=5, --severity-warn=0.4, --severity-alarm=0.7 | no |
| `presence-field` | 0.1.1 | presence | Multi-node WiFi-CSI presence via field-model residual (ADR-151). Learns an empty-room baseline per node, then detects a person as the residual after projecting out environmental modes, maxed across nodes. Consumes raw CSI from the seed csi-relay (ADR-104 P2) on its fan-out port and publishes a presence file that vitals cogs read. | own UDP socket: raw CSI 0xC5110001 (`--bind` > `COG_CSI_BIND` > 0.0.0.0:5006) | --thresh=4.0, --quorum=1, --modes=8, --hold=5, --interval=1 | yes (core: multi-node presence, raw CSI) |
| `prompt-shield` | 1.0.0 / 1.2.0 | security | Signal replay and injection attack detector via fingerprint matching and anomaly detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=2 | no |
| `psycho-symbolic` | 1.0.0 / 1.2.0 | developer | Hybrid reasoning over knowledge graphs with entity-relation event detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `quantum-coherence` | 1.0.0 / 1.2.0 | developer | Quantum-inspired signal processing with superposition state detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `queue-length` | 1.0.0 / 1.2.0 | retail | Estimate queue length by counting distinct presence zones and tracking wait time | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (occupied positions) |
| `rag-local` | 1.0.0 / 1.2.0 | ai | Local retrieval-augmented generation via trigram embedding similarity search on the seed | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `rain-detect` | 1.0.0 / 1.2.0 | research | Broadband amplitude analysis for precipitation classification — start, stop, and intensity | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=30 | no |
| `respiratory-distress` | 1.2.1 | health | Breathing rate, effort, and Cheyne-Stokes pattern detection for respiratory distress monitoring | `fetch_sensors_persistent()` (persistent UDP 5006 listener, else seed-stream) + `latest_vitals()` | --interval=5 | related (vitals; reads device vitals) |
| `ruview-densepose` | 1.2.2 | research | ESP32 CSI to 17-keypoint skeleton proxy via Hampel outlier rejection and phase sanitization | `--source auto` via `fetch_sensors_persistent()`; also esp32-udp=, esp32-uart= | --interval=1 | related (pose proxy; feeds ppe-compliance) |
| `seizure-detect` | 1.0.0 / 1.2.0 | health | Detect seizures via high-frequency burst energy ratio and post-ictal suppression analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=3 | no |
| `self-healing-mesh` | 1.0.0 / 1.2.0 | developer | Sensor mesh health monitor with dropped node detection and automatic redistribution | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `shelf-engagement` | 1.0.0 / 1.2.0 | retail | Detect brief customer interactions near zones — short dwell (5-30s) indicates product engagement | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | yes (zone dwell classes) |
| `sleep-apnea` | 1.2.1 | health | Detect breathing cessation during sleep via variance spike analysis and CUSUM drift detection | `fetch_sensors_persistent()` (persistent UDP 5006 listener, else seed-stream) | --interval=5 | related (vitals) |
| `slip-fall-zone` | 1.0.0 | industrial | Pre-fall risk detector. Fires when motion-variance drop, splash audio, and optional cautious-gait CSI all signal elevated slip risk. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --motion-drop-z=1.5, --splash-z=3.0, --cooldown=600, --ruview-mode=False | no |
| `smoke-fire` | 1.0.0 | building | Multi-signal smoke and fire detector. Fuses acoustic crackle, thermal drift proxy, and optional ruview CSI plume signature. Not a UL-listed replacement for code-required smoke alarms. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --crackle-z=2.5, --thermal-drift-z=1.5, --cooldown=60, --ruview-mode=False | no |
| `snore-monitor` | 1.0.0 | health | Periodic low-band energy tracker for sleep-quality / apnea-risk trending. Companion to sleep-apnea cog. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --burst-z=2.0, --minimum-rate-hz=1.5, --maximum-rate-hz=4.0 | no |
| `sound-classifier` | 1.0.0 / 1.2.0 | research | Classify sounds like glass break, alarm, or baby cry from signal modulation patterns | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | no |
| `sparse-recovery` | 1.0.0 / 1.2.0 | signal | Estimate missing channel data via regression from correlated channels | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `spiking-tracker` | 1.0.0 / 1.2.0 | ai | Brain-inspired leaky integrate-and-fire spiking neural network for movement detection | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `structural-vibration` | 1.0.0 / 1.2.0 | industrial | Detect dangerous vibrations in buildings or machines via high-pass filter and RMS energy analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1, --threshold=50.0 | no |
| `swarm-backup-restore` | 1.0.0 / 1.2.0 | swarm | Replicate local vector store to peer seed with lag tracking and failure recovery | none (does not call cog-sensor-sources fetch) | --interval=120, --peer="169.254.42.1", --mode="backup" | no |
| `swarm-cluster-monitor` | 1.0.0 / 1.2.0 | swarm | Poll peer seeds for health status and aggregate cluster-wide metrics | none (does not call cog-sensor-sources fetch) | --interval=15, --peers="" | no |
| `swarm-consensus` | 1.0.0 / 1.2.0 | swarm | Multi-seed voting protocol with simple 2-phase commit for coordinated decisions | none (does not call cog-sensor-sources fetch) | --interval=60, --peers="", --propose="" | no |
| `swarm-delta-sync` | 1.0.0 / 1.2.0 | swarm | Bi-directional vector sync between seeds with epoch tracking — only sends changes | none (does not call cog-sensor-sources fetch) | --interval=60, --peer="169.254.42.1" | no |
| `swarm-deploy` | 1.0.0 / 1.2.0 | swarm | Install or remove cogs on peer seeds via apps API fan-out | none (does not call cog-sensor-sources fetch) | --peers="", --install="", --uninstall="" | no |
| `swarm-distributed-store` | 1.0.0 / 1.2.0 | swarm | Distribute vectors across seeds with hash partitioning and fan-out query | none (does not call cog-sensor-sources fetch) | --interval=10, --peers="" | no |
| `swarm-edge-orchestrator` | 1.0.0 / 1.2.0 | swarm | Manage ESP32 sensor nodes via UDP CSI and serial proxy | own UDP socket (default port 5005, `--udp-port`) | --interval=2, --udp-port=5005 | related (ESP32 node inventory, UDP 5005) |
| `swarm-load-balancer` | 1.0.0 / 1.2.0 | swarm | Distribute queries across seeds based on load metrics so no single one overloads | none (does not call cog-sensor-sources fetch) | --interval=5, --peers="" | no |
| `swarm-mesh-manager` | 1.0.0 / 1.2.0 | swarm | Discover peer seeds via subnet scan and build mesh topology registry | none (does not call cog-sensor-sources fetch) | --interval=30 | no |
| `swarm-mqtt-bridge` | 1.0.0 / 1.2.0 | swarm | Lightweight TCP-based pub/sub event sharing between seeds | none (does not call cog-sensor-sources fetch) | --interval=5, --peers="" | no |
| `swarm-witness-federation` | 1.0.0 / 1.2.0 | swarm | Share and cross-attest witness chain entries between seeds for tamper detection | none (does not call cog-sensor-sources fetch) | --interval=30, --peers="" | no |
| `table-turnover` | 1.0.0 / 1.2.0 | retail | Track table occupancy cycles — sit-down, meal duration, departure, and turnover rate | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | yes (table occupancy) |
| `tailgating` | 1.0.0 / 1.2.0 | security | Detect double-presence pattern in doorway monitoring to catch unauthorized entry | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1 | yes (double-presence at door) |
| `tailscale` | 0.1.0 | network | Reach the seed from anywhere via a private Tailscale network (WireGuard). Userspace mode — no root, no kernel routing. | none (does not call cog-sensor-sources fetch) | --auth-key="", --hostname="", --serve-agent=True, --advertise-tags="" | no |
| `temporal-compress` | 1.0.0 / 1.2.0 | signal | Downsample old data to save memory while keeping recent data at full resolution | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `temporal-logic` | 1.0.0 / 1.2.0 | ai | LTL-like temporal logic monitoring to enforce safety rules on live event streams | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=5 | no |
| `time-crystal` | 1.0.0 / 1.2.0 | research | Detect repeating temporal symmetry patterns via multi-lag autocorrelation analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `time-series-forecast` | 1.0.0 / 1.2.0 | ai | Holt-Winters exponential smoothing for sensor value forecasting and trend prediction | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10 | no |
| `vital-trend` | 1.0.0 / 1.2.0 | health | Tracks breathing and heart rate trends using bandpass filtering and zero-crossing BPM | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=10, --breathing-low=0.1, --breathing-high=0.5, --hr-low=0.8, --hr-high=2.0, --tachypnea-threshold=30.0, --tachycardia-threshold=100.0 | related (vitals, no presence gate) |
| `water-leak` | 1.0.0 | building | Persistent low-amplitude hiss + periodic drip acoustic detector with multi-minute persistence gate. Two-stage likely → confirmed. | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=2, --hiss-z=1.5, --persistence=300 | no |
| `weapon-detect` | 1.0.0 / 1.2.0 | security | Detect concealed metal objects on a person via signal absorption pattern analysis | `fetch_sensors()` (2 s UDP 5006 probe, else seed-stream) | --interval=1 | no |

Source: cognitum-one/cogs src/cogs/*/cog.toml, src/cogs/*/Cargo.toml, src/cogs/*/src/*.rs (script-generated).

## P. Presence, occupancy and sensing cogs in depth

### P.0 Things that are true of all of them

Read this first; it applies to every cog in this section except where stated.

1. Input shape. Except `presence-field` (raw CSI) and `health-monitor` (device vitals packet), every cog here consumes a flat list of numbers `samples[].value` from `cog_sensor_sources`. On the ESP32 path those numbers are the 8 float features of each `0xC5110003` packet received in a 2-second window, each clamped to `[-1.0, 1.0]`, concatenated (up to 256 values), and labelled with unique channel names `ch0`, `ch1`, ... `chN` (one name per value). On the fallback path they are whatever the Seed agent's `/api/v1/sensor/stream` returns, which several comments and issues describe as synthetic (issue #3: "`/api/v1/sensor/stream` returns `sensor:"synthetic"` sine-wave feeds"; issue #2 shows 6 samples at `sample_rate_hz` 10).
2. No calibration and no persistence. Apart from `presence-field` (baseline file), none of these cogs stores state on disk. Baselines are learned in memory from the first samples after start and are lost on restart. With `--once` the process exits after one cycle, so any multi-cycle logic (debounce, learning, state machines) never progresses in console runs.
3. Output. One JSON object per cycle on stdout; alerts as `[cog-<id>] ALERT: ...` lines on stderr.
4. Store writes. Each cycle posts one 8-dimensional vector: `POST /api/v1/store/ingest` to `127.0.0.1:80` with body `{"vectors": [[<id>, [8 floats]]], "dedup": true}`. The first element is `0` in 86 cogs; a few of the 2026-04 wave use other numbers (`fall-detect` uses `2`, `ppe-compliance` uses `9`; one each of 3 to 16 exists across the catalog). `ppe-compliance` treats that number as a "prefix-byte tag" when searching. No metadata is written (issue #12).
5. No HTTP endpoints. None of these cogs listens on TCP.
6. Hard-coded thresholds. Most "presence" cogs compare a variance against a hard-coded `10.0` that is not configurable.

Analysis (my reading of the code, not tested, and not stated by the repository): the `10.0` variance threshold cannot be reached on the ESP32 UDP path. Values are clamped to `[-1, 1]`, so the sample variance of a batch is at most 2 (two values) and about 1 for larger batches; `variance > 10.0` is never true. For the cogs that compute variance per channel (`occupancy-zones`, `lighting-zones`, `dwell-heatmap` and the similar retail cogs), each channel name carries exactly one value on the UDP path, and their `WelfordStats::variance()` returns `0.0` when `count < 2`. So on real ESP32 feature data these cogs would report "not present" permanently. On the seed-stream path the outcome depends on the magnitude of the agent's `value` field, which this repo does not specify; the only observed numbers are `signal_variance` of 0.117 to 0.204 from health-monitor on synthetic data (issue #3), also far below 10. Treat the threshold-10 cogs as unvalidated for real presence detection until tested on hardware. The z-score based cogs (`intrusion`, `fall-detect`, `tailgating`, `perimeter-breach`, `anomaly-detect`) are scale-free and do not have this problem.

Source: cognitum-one/cogs crates/cog-sensor-sources/src/lib.rs lines 120-158, 333-356; src/cogs/*/src/main.rs as cited below; issues #2, #3, #12.

### P.1 presence-field

Identity: `cog.toml` id `presence-field`, version 0.1.1 (both files), category `presence`, binary `cog-presence-field-arm`, `csi_packet_types = ["raw"]`. Design record: ADR-151, status "Proposed (WIP — still-person detection pending, see Limitations)". Source is one file, 565 lines.

What it is for (ADR-151): single-node CSI presence "only fires on motion or arrival, and drops a quietly resting occupant to `present=false`"; presence-field uses "a **field-model residual** across ≥2 CSI nodes".

#### CLI flags (from `src/main.rs` lines 268-300)

| Flag | Default | Meaning | In manifest? |
|---|---|---|---|
| `--bind <addr>` | `COG_CSI_BIND` env if set and non-empty, else `0.0.0.0:5006` | UDP address to receive raw CSI on. Precedence: `--bind` > `COG_CSI_BIND` > default. | no |
| `--modes <n>` | 8 | Number of top environmental eigenmodes projected out per node. | yes (`modes`, 1..32) |
| `--thresh <x>` | 4.0 | Residual-energy multiple over the empty-room floor needed to count a node as "over". | yes (`thresh`, 1.0..100.0) |
| `--hold <s>` | 5 | Seconds presence stays latched after the last detection. | yes (`hold`, 1..120) |
| `--interval <s>` | 1 | Seconds between evaluations/reports. | yes (`interval`, 1..60) |
| `--window <n>` | 20 | Number of most recent frames per node averaged for the residual. This is a frame count, not milliseconds. | no |
| `--quorum <n>` | 1 (minimum 1) | Number of nodes that must exceed `thresh`. | yes (`quorum`, 1..8) |
| `--breath-secs <s>` | 45 | Length of residual history kept for the breathing-band detector. | no |
| `--breath-snr <x>` | 4.0 | Peak-over-median power ratio required for a breathing peak. | no |
| `--breath-stable <n>` | 3 | Consecutive in-band evaluations required. | no |
| `--baseline <path>` | `/var/lib/cognitum/apps/presence-field/baseline.json` | Baseline file. | no |
| `--calibrate <secs>` | off | Run an empty-room calibration for that many seconds, save, then continue into the live loop. | no |
| `--relay <addr>` | `127.0.0.1:5106` | Where vitals/feature/fused packets are forwarded. | no |
| `--presence-file <path>` | `/tmp/cognitum-presence.json` | File rewritten every interval for other cogs to read. | no |
| `--help`, `-h` | | Print the console command list and exit 0. | console only |

There is no `--once`. The manifest's console allows only `--help` with a 10-second runtime cap.

Usage lines from the source header:

```
cog-presence-field --calibrate 120     # learn empty room (LEAVE the room), save, then run
cog-presence-field                     # load saved baseline, run live presence
cog-presence-field --bind 0.0.0.0:5006 --modes 8 --thresh 4.0 --hold 5 --interval 1
```

#### Input packet

```rust
const CSI_MAGIC: u32 = 0xC511_0001;
const VITALS_MAGIC: u32 = 0xC511_0002;
const FEATURE_MAGIC: u32 = 0xC511_0003;
const FUSED_MAGIC: u32 = 0xC511_0004;
const N_SUB: usize = 64; // subcarriers (ESP32-S3 single antenna)
```

Decoding (`decode_csi`): a datagram of at least 20 bytes whose first 4 bytes are the little-endian magic `0xC5110001`; byte 4 is `node_id`; bytes 20 onward are signed 8-bit I/Q pairs. Up to 64 subcarriers are used; amplitude per subcarrier is `sqrt(i*i + q*q)`; missing subcarriers are 0. Bytes 5 to 19 are not interpreted by this cog. Nodes are separated purely by `node_id`.

```rust
fn decode_csi(d: &[u8]) -> Option<(u8, Vec<f64>)> {
    if d.len() < 20 { return None; }
    let magic = u32::from_le_bytes([d[0], d[1], d[2], d[3]]);
    if magic != CSI_MAGIC { return None; }
    let node_id = d[4];
    let iq = &d[20..];
    let n = (iq.len() / 2).min(N_SUB);
    let mut amp = vec![0.0; N_SUB];
    for k in 0..n {
        let i = iq[2 * k] as i8 as f64;
        let q = iq[2 * k + 1] as i8 as f64;
        amp[k] = (i * i + q * q).sqrt();
    }
    Some((node_id, amp))
}
```

#### Calibration procedure

Calibration is command-line only (ADR-151: "Calibration is launch-time `--calibrate` only. A runtime trigger + drift recalibration is a follow-up").

1. Start the binary with `--calibrate <secs>` (the source header suggests 120) and leave the room. Log line: `[presence-field] CALIBRATING {secs}s — LEAVE THE ROOM (learning empty baseline)…`.
2. For that duration every raw CSI frame is collected per node.
3. Per node, `compute_model` requires at least 30 frames (otherwise `node{nid}: too few frames ({n}), skipped`). It computes the per-subcarrier mean, the 64x64 covariance (divided by `t - 1`), a Jacobi eigendecomposition (up to 100 sweeps, stops when off-diagonal energy < 1e-12), keeps the top `--modes` eigenvectors, and sets `floor` to the mean in-sample residual energy (minimum 1e-6).
4. If no node produced a model: `calibration FAILED — no CSI received`, exit code 3.
5. Quality guard: for each node the calibration residual series is scanned for a respiration-band peak; if SNR >= `--breath-snr` and the rate is within 6 to 30 bpm it logs: `⚠ node{nid}: empty baseline shows a respiration band ({bpm} bpm, snr {snr}) — the room may NOT have been empty. RE-CALIBRATE with the room truly clear or detection will be degraded.` The comment explains: "A contaminated baseline silently destroys later detection — bench-verified 2026-06-15, where the still-person ratio collapsed from ~6x to ~2x until the baseline was re-taken clean." This is only a warning; the baseline is still saved.
6. The baseline is written as pretty JSON to `--baseline` (parent directory created): `baseline saved -> {path} ({n} nodes)`. Failure to write is exit code 4.
7. The process then continues: it loads the baseline it just wrote and enters the live loop.

Baseline file structure (from the `Baseline` and `NodeModel` structs):

```rust
struct NodeModel {
    mean: Vec<f64>,          // [N_SUB]
    modes: Vec<Vec<f64>>,    // K eigenvectors, each [N_SUB] (top environmental modes)
    floor: f64,              // mean empty-room residual energy (threshold anchor)
}

struct Baseline {
    n_modes: usize,
    nodes: HashMap<u8, NodeModel>,
}
```

i.e. `{"n_modes": 8, "nodes": {"<node_id>": {"mean": [64 numbers], "modes": [[64 numbers] x K], "floor": <number>}}}`.

Starting without a usable baseline prints a typed error on stderr and exits with code 5:

```rust
fn calibration_error(path: &str, reason: &str) -> serde_json::Value {
    let baseline = std::path::Path::new(path)
        .file_name()
        .and_then(|value| value.to_str())
        .unwrap_or("baseline.json");
    serde_json::json!({
        "error": "calibration_required",
        "baseline": baseline,
        "reason": reason,
        "recoverable": true,
    })
}

fn calibration_required(path: &str, reason: &str) -> ! {
    eprintln!("{}", calibration_error(path, reason));
    std::process::exit(5)
}
```

`reason` is one of `baseline_missing`, `baseline_unreadable`, `baseline_invalid`, `baseline_empty`. (Issue #38 quotes the older message `no baseline … run with --calibrate <secs> first`.)

Exit codes: 2 cannot bind the UDP address (`FATAL: cannot bind {bind}: {e} (another CSI cog may hold it)`); 3 calibration received no CSI; 4 cannot save baseline; 5 calibration required.

Because calibration needs about 120 s and a flag the manifest does not expose, and the console is limited to `--help` for 10 s, calibration cannot be done from the store or the console (issue #38, open).

#### Algorithm

Header comment:

```
    residual = (obs - mean) - Vk·Vkᵀ·(obs - mean)
    presence = max_over_nodes( ‖residual‖² / empty_floor ) > THRESH
```

Per received raw frame from a calibrated node: `e = residual_energy(amplitudes, model)` (subtract the mean, subtract the projection onto each stored mode, sum of squares). `e` is pushed into a per-node ring of the last `--window` (20) values and into a time-stamped history trimmed to `--breath-secs` (45 s). Frames from nodes that are not in the baseline are ignored.

Every `--interval` seconds:

```rust
        // presence = max over nodes of (avg residual / empty floor)
        let mut best_ratio = 0.0f64;
        let mut nodes_over = 0usize; // nodes whose residual ratio clears thresh (for quorum fusion)
        let mut per_node = serde_json::Map::new();
        for (nid, m) in &base.nodes {
            let avg = ring.get(nid).filter(|q| !q.is_empty())
                .map(|q| q.iter().sum::<f64>() / q.len() as f64).unwrap_or(0.0);
            let ratio = avg / m.floor;
            per_node.insert(format!("node{nid}"), serde_json::json!((ratio * 10.0).round() / 10.0));
            if ratio > best_ratio { best_ratio = ratio; }
            if ratio > thresh { nodes_over += 1; }
        }
```

- `ratio` per node = mean of the ring / that node's `floor`.
- `nodes_over` = number of nodes with `ratio > thresh`.
- `detected = nodes_over >= quorum`.
- `present = detected || (now - last_present < hold)`.
- `method` is `"field-residual"` when detected this cycle, `"hold"` when only the latch keeps it true, `"none"` otherwise.

Breathing-band detector (advisory only). Constants: `RESP_LO_HZ = 0.10` (6 bpm), `RESP_HI_HZ = 0.50` (30 bpm), `RESP_MIN_SAMPLES = 24`, frequency grid step 0.005 Hz. For each node with at least 24 history samples spanning more than 1 s, the sample rate is estimated as `(n-1)/span`, the mean is removed, single-frequency power is computed across the band, and the result is the peak frequency (as bpm) and `snr = peak power / median band power`. The best node wins. `breathing_advisory` becomes true only when `--breath-stable` (3) consecutive evaluations are in band with SNR >= `--breath-snr` (4.0) and their rates differ by at most 4 bpm. The code is explicit that this never changes `presence_detected`:

```rust
        // Breathing-band is ADVISORY-ONLY liveness — it never gates presence.
        // On real data the empty-room respiration SNR (WiFi-CSI sees through
        // walls → family/pets elsewhere in the home) can equal or exceed the
        // still-person SNR, so an in-band peak alone cannot confirm an occupant
        // *in this room*. It is reported to corroborate a residual-energy lock.
        let breath_advisory = breath_present;
```

Analysis (not stated in the repo): the per-node ring is only updated when a frame arrives; it is never aged out. If a node stops sending, its last 20 residuals keep producing the same ratio, so `presence_detected` can stay frozen at its last value with a fresh `timestamp`. There is no stale-input indicator in the output.

#### Outputs

1. stdout, one line per interval. Field names from the code:

```rust
        let report = serde_json::json!({
            "presence_detected": present,
            "score": (best_ratio * 10.0).round() / 10.0,   // residual ratio over empty baseline
            "threshold": thresh,
            "nodes_over_thresh": nodes_over,
            "quorum": quorum,
            "per_node_ratio": per_node,
            "breathing_advisory": breath_advisory,         // liveness hint only — does NOT gate presence
            "breathing_bpm": (breath_bpm * 10.0).round() / 10.0,
            "breathing_snr": (breath_snr_best * 10.0).round() / 10.0,
            "nodes": base.nodes.len(),
            "method": method,
            "timestamp": ts,
        });
        println!("{}", serde_json::to_string(&report).unwrap_or_default());
```

Illustrative shape (field names and types are from the code above; the values are made up for illustration, with `per_node_ratio` keys of the form `node<id>`):

```json
{"presence_detected":true,"score":12.0,"threshold":4.0,"nodes_over_thresh":1,"quorum":1,"per_node_ratio":{"node1":12.0},"breathing_advisory":false,"breathing_bpm":6.3,"breathing_snr":2.1,"nodes":1,"method":"field-residual","timestamp":1781862805}
```

The only real reading quoted in the repo is in issue #38: "presence-field itself works correctly once calibrated (live: `present:true, score 12, breathing 6.3 bpm`)".

ADR-151 documents a different output shape, which the code does not emit (see T.7):

```json
{
  "presence_detected": false,
  "presence_score": 1.7,
  "node_count": 2,
  "thresh": 4.0,
  "source": "field-model-residual"
}
```

2. Presence file, rewritten every interval at `--presence-file` (default `/tmp/cognitum-presence.json`):

```rust
        let pj = serde_json::json!({
            "present": present,
            "score": (best_ratio * 10.0).round() / 10.0,
            "method": method,
            "nodes_over_thresh": nodes_over,
            "quorum": quorum,
            "breathing_advisory": breath_advisory,
            "breathing_bpm": (breath_bpm * 10.0).round() / 10.0,
            "nodes": base.nodes.len(),
            "ts": ts,
        });
        let _ = std::fs::write(&presence_file, serde_json::to_vec(&pj).unwrap_or_default());
```

health-monitor reads this file and uses `present` if `ts` is at most 8 seconds old (P.2).

3. UDP relay. Every received datagram whose magic is `0xC5110002` (vitals), `0xC5110003` (features) or `0xC5110004` (fused) is forwarded unchanged to `--relay` (default `127.0.0.1:5106`) from an ephemeral socket. Raw CSI (`0xC5110001`) is not relayed. Issue #37 measured `{vitals:9, feature:9}` over 18 s (about 1 Hz each) on the relay with one node at `edge_tier 1`.

4. Vector store. Each interval, best effort, with a 300 ms connect timeout so the loop is not blocked:

```rust
let vector = vec![if present { 1.0 } else { 0.0 }, (score / 100.0).min(1.0), 0.0, 0.0, 0.0, 0.0, 0.0, 0.0];
let payload = serde_json::json!({ "vectors": [[0, vector]], "dedup": true });
```

`score` here is the best ratio. So the stored vector is `[present, min(best_ratio/100, 1), 0, 0, 0, 0, 0, 0]`.

No HTTP endpoints. No Cargo features. Depends on `cog-sensor-sources` only for `handle_help`.

#### Reported performance and limitations

Statements in the repository do not agree with each other on still-person detection (see T.7):

- Source header: "Verified: still person ≈10×, moving ≈60× the empty baseline (single node ≈1× — undetectable)."
- Source comment at the quorum logic: "Bench-validated (2026-06-15, 3× ESP32-S3, clean empty calibration): a still person reads 10-68x the empty floor on every node".
- ADR-151 Limitations: "**Still-person detection is not solved yet.** The residual as computed is a *motion* measure; a motionless body still fades toward the empty baseline, so a person holding still reads below threshold (device-verified on cognitum-8b40: seated person ~1.2-1.9×, below the 4.0 default; 14/14 reads `present=false` after ~15 s of stillness)."
- Manifest `thresh` description: "On-seed testing read lower than the 4.0 default, so this is tunable per site."
- Source comment on the breathing detector: "On real data the empty-room respiration SNR (WiFi-CSI sees through walls → family/pets elsewhere in the home) can equal or exceed the still-person SNR, so an in-band peak alone cannot confirm an occupant *in this room*."
- ADR-151: "**Single-node `hd_distance` is unusable** — the single-node report carries no real distance field (reads 0 always)".

Node requirements from the issues: presence-field needs raw CSI packets, which ESP32 nodes send at every `edge_tier` according to the firmware investigation in issue #37 (maintainer-side reporter comment; that corrects the issue's original premise). At `edge_tier 0` nodes send only raw CSI; at `edge_tier 1` they also send vitals and feature packets, which is what lets health-monitor work alongside (R.5).

Known issues: #37 (closed), #38 (open: calibration UI, restart bind race), #75 (open: lifecycle contract), and it is named in #58's work items for a synthetic-fallback review and in #64 as a "network_listen" cog.

Source: cognitum-one/cogs src/cogs/presence-field/src/main.rs; src/cogs/presence-field/cog.toml; src/cogs/presence-field/Cargo.toml; docs/adrs/ADR-151-presence-field.md; cogs issues #37, #38, #58, #64, #75.

### P.2 health-monitor

Identity: id `health-monitor`, version 1.2.4 (both files), category `health`, binary `cog-health-monitor-arm`, `csi_packet_types = ["vitals"]`. One source file, 1034 lines. Manifest config exposes only `--interval` (default 10 s, 1..3600). Console: `--once`, `--once --interval 5`, `--help`; 15 s; 65536 bytes.

Description (manifest): "Combined vital signs dashboard with heart rate, breathing, presence, and apnea detection in one process".

#### CLI flags

| Flag | Default | Meaning |
|---|---|---|
| `--once` | off | One cycle then exit. |
| `--interval <s>` | 10 | Cycle period. |
| `--source <spec>` | `auto` | `auto`, `seed-stream`, `esp32-uart=<path>`, `esp32-udp=<host:port>`. Unknown spec: error on stderr and exit code 2. |
| `--window-ms <ms>` | 1000 | Listen window for the explicit `esp32-uart=` / `esp32-udp=` sources. |
| `--help`, `-h` | | Console command list, exit 0. |

Source header (verbatim):

```
//! Sources (--source):
//!   auto                   (default — ~800ms probe on UDP :5006 (ADR-069);
//!                          if no packets, fall back to seed-stream)
//!   seed-stream            agent's /api/v1/sensor/stream over loopback
//!   esp32-uart=<path>      ESP32 serial port; <path> = "COM8" / "/dev/ttyACM0"
//!                          Build with --features esp32-uart.
//!   esp32-udp=<host:port>  Bind UDP, parse ADR-069 packets (0xC5110003).
//!                          Build with --features esp32-udp.
```

(The "~800ms" in that comment does not match the code, where the probe constant is 2000 ms and the main auto path is a persistent listener.)

Environment variables: `COG_CSI_BIND` (bind address for `auto`, default `0.0.0.0:5006`), `COG_PRESENCE_FILE` (default `/tmp/cognitum-presence.json`). Its own seed-stream reader hard-codes `127.0.0.1:80` and does not honour `COG_SENSOR_URL`.

Build features: `default = ["esp32-udp"]`; `esp32-uart` is opt-in (pulls in the `serialport` crate). Without `esp32-udp`, an explicit `--source esp32-udp=...` returns `--source esp32-udp not enabled in this build (rebuild with --features esp32-udp)`; without `esp32-uart`, `--source esp32-uart=...` returns the corresponding message. `auto` no longer depends on either feature because it uses the always-compiled listener in `cog-sensor-sources` (comment at lines 332-341; history in R.3).

#### Data acquisition per cycle

`auto` (default). At startup the cog binds one persistent `Esp32UdpListener` on `csi_bind_addr()`. Each cycle it drains the socket (up to 256 feature values) and chooses, in order:

1. A vitals packet (`0xC5110002`) was received: use the device-computed presence flag, heart rate and breathing rate. Source tag `auto:esp32-vitals`.
2. Otherwise feature packets (`0xC5110003`) were received: run the cog's own DSP on the features. Source tag `auto:esp32-udp`.
3. Otherwise, if ESP32 data has been seen and fewer than `ESP32_GAP_TOLERANCE = 3` consecutive empty cycles have passed: skip the cycle and print nothing.
4. Otherwise: read the agent's `/api/v1/sensor/stream` (up to 256 values) and run the DSP on that. Source tag `auto:seed-stream`.

```rust
        let acquired: Result<Option<Acquired>, String> = match udp_listener.as_ref() {
            Some(listener) => {
                let frame = listener.drain(256);
                if let Some(v) = frame.vitals {
                    // Preferred: device already computed presence + vitals.
                    esp32_seen = true;
                    gap_streak = 0;
                    Ok(Some(Acquired::Vitals(v)))
                } else if !frame.features.is_empty() {
                    esp32_seen = true;
                    gap_streak = 0;
                    Ok(Some(Acquired::Samples { amps: frame.features, source_tag: "auto:esp32-udp" }))
                } else if esp32_seen && gap_streak < ESP32_GAP_TOLERANCE {
                    gap_streak += 1;
                    Ok(None) // brief gap in a live feed — skip, keep DSP clean
                } else {
                    // No ESP32 yet (synthetic-only seed) or feed gone for a while:
                    // fall back to seed-stream so the cog still produces output.
                    esp32_seen = false;
                    gap_streak = gap_streak.saturating_add(1);
                    fetch_from_seed_stream(256).map(|b| {
                        Some(Acquired::Samples { amps: b.amplitudes, source_tag: "auto:seed-stream" })
                    })
                }
            }
            None => fetch_batch(&source, window_ms, 256)
                .map(|b| Some(Acquired::Samples { amps: b.amplitudes, source_tag: b.source_tag })),
        };
```

If the startup bind fails, the cog logs the following and continues without a persistent listener:

```
[cog-health-monitor] WARNING: cannot bind 0.0.0.0:5006 (<error>); another CSI cog likely holds it — serving synthetic until it frees
```

The address in that message is the hard-coded constant `AUTO_UDP_BIND`, not the address actually attempted (issue #58, item 2). In that state each cycle goes through `fetch_batch(Source::Auto)`, which tries a fresh 2-second `fetch_from_udp_window` on the same address and otherwise reads seed-stream (tag `auto:seed-stream`). Analysis: that per-cycle window can pick up feature packets if the port later becomes free, but it never reads vitals packets, so the `auto:esp32-vitals` path cannot be reached without restarting the cog. Issue #58 describes this as "It never retries the bind"; the observed symptom there was `auto:seed-stream` for the life of the process.

Explicit sources: `seed-stream` reads `/api/v1/sensor/stream` each cycle (tag `seed-stream`); `esp32-udp=<addr>` binds that address for `--window-ms` each cycle and decodes only feature packets (tag `esp32-udp`); `esp32-uart=<path>` opens the serial port at 115200 8N1 for `--window-ms` and extracts every `rssi=<int>` token from ESP32 log lines such as `I (12345) csi_collector: CSI cb #800: len=128 rssi=-51 ch=5`, normalising with `((dbm + 65.0) / 35.0).clamp(-1.0, 1.0)` (tag `esp32-uart`). Note that explicit `esp32-udp=` never uses the device vitals packet; only `auto` does.

#### Algorithm

Vitals path (device packet): `breathing_bpm` and `heart_rate_bpm` come straight from the packet; presence is the device flag with a "latch on immediately, clear after `PRESENCE_CLEAR_AFTER = 3` absent frames" hysteresis; `signal_variance` is set to the packet's `presence_score`; apnea is a present person with `breathing_bpm < APNEA_BREATH_MIN_BPM (5.0)` for `APNEA_CONFIRM_CYCLES = 3` consecutive cycles.

Samples path (features or seed-stream), with `sample_rate = 10.0` assumed:

- Presence: `PresenceDetector` with `threshold: 10.0` on the batch variance, `debounce_on: 3`, `debounce_off: 5`.
- Breathing: 2-pole band-pass 0.1 to 0.5 Hz, then zero-crossing rate converted to bpm.
- Heart rate: band-pass 0.8 to 2.0 Hz, then zero-crossing rate.
- Apnea: `ApneaDetector` learns a baseline breathing amplitude over 30 cycles, then flags a drop greater than 50% sustained for 3 cycles.

Then, for both paths:

- Field-presence override: if the presence file exists and its `ts` is no more than 8 s old, `presence_detected` is replaced by the file's `present`, and apnea is cleared when it is false.

```rust
fn read_field_presence() -> Option<bool> {
    let path = std::env::var("COG_PRESENCE_FILE")
        .unwrap_or_else(|_| "/tmp/cognitum-presence.json".to_string());
    let data = std::fs::read(&path).ok()?;
    let v: serde_json::Value = serde_json::from_slice(&data).ok()?;
    let ts = v.get("ts")?.as_u64()?;
    let now = std::time::SystemTime::now()
        .duration_since(std::time::UNIX_EPOCH)
        .ok()?
        .as_secs();
    if now.saturating_sub(ts) > 8 {
        return None; // stale — broker stopped; fall back to HM's own presence
    }
    v.get("present")?.as_bool()
}
```

- Median smoothing over `VITALS_SMOOTH_WINDOW = 5` cycles of the published rates while present; cleared on absence.
- Alerts, only while present, each requiring 3 consecutive cycles: `TACHYPNEA` (`breathing_bpm > 30.0`), `TACHYCARDIA` (`heart_rate_bpm > 100.0`), `BRADYCARDIA` (`0 < heart_rate_bpm < 50.0`); `VITAL_ANOMALY` when the breathing z-score exceeds 2.5 after more than 5 readings; `APNEA: breathing drop=NN%`.
- `overall_status`: `critical` if an APNEA alert, `alert` if any other alert, `normal` if none.

Evidence gating (added by PR #77, issue #75). This is the most important behaviour at this commit:

```rust
fn source_evidence(source: &str) -> (&'static str, &'static str) {
    if matches!(source, "auto:esp32-vitals" | "esp32-vitals") {
        ("transport_observed", "unauthenticated device-computed ESP32 vitals packet")
    } else if matches!(source, "auto:esp32-udp" | "esp32-udp") {
        ("transport_observed", "unauthenticated live ESP32 feature packet")
    } else if matches!(source, "auto:seed-stream" | "seed-stream") {
        ("unverified", "seed stream provenance is synthetic or unspecified")
    } else {
        ("unverified", "source provenance is not independently verified")
    }
}
```

`source_evidence` never returns `"verified"` for any source. The main loop then does:

```rust
                    let (evidence_state, evidence_reason) = source_evidence(r.source_tag);
                    let verified = evidence_state == "verified";
                    if !verified {
                        // Demo/synthetic data must never raise a physiological
                        // alarm or claim a normal patient state. Reset every
                        // clinical accumulator after this demo calculation so
                        // synthetic history cannot prime the next verified
                        // packet's alert decision.
                        suppress_unverified_signals(
                            &mut r.apnea_detected,
                            &mut r.drop_pct,
                            &mut alerts,
                        );
                        breathing_filter = BandpassFilter::new(0.1, 0.5, sample_rate);
                        hr_filter = BandpassFilter::new(0.8, 2.0, sample_rate);
                        presence = PresenceDetector::new();
                        apnea = ApneaDetector::new();
                        vital_stats = WelfordStats::new();
                        presence_sticky = false;
                        presence_absent_streak = 0;
                        low_breath_streak = 0;
                        reset_alert_streaks(
                            &mut high_breath_streak,
                            &mut high_hr_streak,
                            &mut low_hr_streak,
                        );
                        breath_smooth.clear();
                        hr_smooth.clear();
                    }
                    let overall = if !verified {
                        "unverified"
                    } else if alerts.iter().any(|a| a.starts_with("APNEA")) {
                        "critical"
                    } else if alerts.is_empty() {
                        "normal"
                    } else {
                        "alert"
                    };
```

Consequences at this commit, for every source including a real ESP32:

- `overall_status` is always `"unverified"`.
- `alerts` is always `[]`, `apnea_detected` always `false`, `breathing_drop_pct` always `0.0`.
- Nothing is written to the vector store; stderr gets `[cog-health-monitor] unverified report not written to physiological store`.
- All filters, detectors, streaks and the smoothing window are reset every cycle. Analysis: this means the hysteresis and median smoothing described above have no effect; on the vitals path `presence_detected` equals the device flag of the current packet (or the presence-file value), and the bpm values are the device values unsmoothed; on the samples path the 3-cycle presence debounce can never complete, so `presence_detected` from the cog's own detector is always false.

The maintainer-side statement in issue #75 confirms this is deliberate: "current direct ESP32 inputs are `transport_observed`, never authenticated `verified`" and "Current intentional behavior is fail-closed: no source reaches `verified`."

`presence_detected`, `breathing_bpm`, `heart_rate_bpm` and `signal_variance` are still reported, so the cog remains usable as a presence/vitals reader; what is disabled is alerting, status and storage.

#### Output JSON

Fields (struct `HealthReport`, in serialisation order): `breathing_bpm`, `heart_rate_bpm`, `presence_detected`, `signal_variance`, `apnea_detected`, `breathing_drop_pct`, `overall_status`, `alerts`, `timestamp`, `source`, `evidence_state`, `evidence_reason`.

`source` values: `auto:esp32-vitals`, `auto:esp32-udp`, `auto:seed-stream`, `seed-stream`, `esp32-udp`, `esp32-uart`.

`evidence_state` / `evidence_reason` values: `transport_observed` / `unauthenticated device-computed ESP32 vitals packet`; `transport_observed` / `unauthenticated live ESP32 feature packet`; `unverified` / `seed stream provenance is synthetic or unspecified`; `unverified` / `source provenance is not independently verified`.

Illustrative shape at this commit (field names, order and the fixed values of `overall_status`, `alerts`, `apnea_detected`, `breathing_drop_pct` follow from the code; the numeric readings are made up):

```json
{"breathing_bpm":15.0,"heart_rate_bpm":72.0,"presence_detected":true,"signal_variance":12.5,"apnea_detected":false,"breathing_drop_pct":0.0,"overall_status":"unverified","alerts":[],"timestamp":1785750000,"source":"auto:esp32-vitals","evidence_state":"transport_observed","evidence_reason":"unauthenticated device-computed ESP32 vitals packet"}
```

Real outputs quoted in the issues, all from earlier builds (note the fields that did not exist yet):

v1.0.0 on synthetic data, empty room (issue #3):

```json
{"breathing_bpm":100.0,"heart_rate_bpm":100.0,"presence_detected":false,"signal_variance":0.204,"apnea_detected":false,"breathing_drop_pct":0.085,"overall_status":"alert","alerts":["TACHYPNEA: 100 bpm"],"timestamp":1777016485}
{"breathing_bpm":50.0,"heart_rate_bpm":100.0,"presence_detected":false,"signal_variance":0.148,"apnea_detected":false,"breathing_drop_pct":0.097,"overall_status":"alert","alerts":["TACHYPNEA: 50 bpm"],"timestamp":1777016495}
```

v1.2.4 as published on 2026-07-27, CSI bind failed (issue #58):

```
{"breathing_bpm":50.0,"heart_rate_bpm":100.0,"presence_detected":false,
 "apnea_detected":false,"overall_status":"normal","alerts":[],
 "source":"auto:seed-stream"}
```

v1.2.2 store start, no data source selected (issue #38): `{"heart_rate_bpm":100.0,"source":"auto:seed-stream"}`. One node at `edge_tier 1` through the presence-field relay (issue #37): `{"heart_rate_bpm":75.0,"breathing_bpm":75.0,"presence_detected":...,"source":"esp32-udp"}`.

A way to recognise synthetic data from the numbers (reporter's observation in issue #11): on the synthetic stream `breathing_bpm` and `heart_rate_bpm` take only the values `{50.0, 100.0, 150.0, 200.0}`; on real feature data they were fractional (`{37.5, 56.25, 75.0, 93.75}`).

#### Vector store

`store_report` posts `[breathing_bpm/40, heart_rate_bpm/200, present(0|1), min(signal_variance,100)/100, apnea(0|1), breathing_drop_pct, status_code, alerts.len()/5]` with status code `normal` 0.0, `alert` 0.7, `critical` 1.0, anything else 0.3, as `{"vectors": [[0, vector]], "dedup": true}`. At this commit it is only called when `verified`, i.e. never.

#### Known bugs and status

| Issue | State | Subject | Status in the source at this commit |
|---|---|---|---|
| #3 | closed | Alerts fired while `presence_detected:false` | Fixed (alerts inside `if r.is_present`). |
| #11 | open | Published binaries built without `esp32-udp` | `esp32-udp` is now a default feature and `auto` uses the shared crate. Published-binary state unknown. |
| #15 | open | `breathing_bpm: 100` "looks like a sentinel/clamp" | No clamp added. Analysis: 100 is what zero-crossing counting yields on the synthetic stream. |
| #38 | open | Store start cannot select the ESP32 source; restart bind race | Manifest still exposes only `--interval`. |
| #41 | closed | Noisy rates and false TACHYPNEA | Median(5) + 3-cycle gates added (v1.2.4), then neutralised by the per-cycle reset described above. |
| #44 | open | No sensor-stale / signal-lost state | Still true: a gap cycle prints nothing. |
| #45 | open | Alarm-quality follow-ups (BRADYPNEA, gate unification, flicker) | Not addressed. |
| #58 | open | Fabricated "normal" vitals when the bind fails; no retry; wrong address in warning | `normal` can no longer be claimed (`unverified`); no persistent-listener retry; warning text unchanged. |
| #75 | open | Fail-honest source and calibration lifecycle | Foundation merged (#77); alerts/storage intentionally disabled. |

Source: cognitum-one/cogs src/cogs/health-monitor/src/main.rs; src/cogs/health-monitor/cog.toml; src/cogs/health-monitor/Cargo.toml; crates/cog-sensor-sources/src/lib.rs; cogs issues #3, #11, #15, #37, #38, #41, #44, #45, #58, #75.

### P.3 hvac-presence

Identity: id `hvac-presence`, `cog.toml` 1.0.0 / `Cargo.toml` 1.2.0, category `building`. Manifest: `--interval` (default 10). Console: `--once`, `--once --interval 5`, `--help`.

Flags parsed: `--once`, `--interval` (default 10). Nothing else is configurable.

Data source: `cog_sensor_sources::fetch_sensors()`; takes up to 256 `value`s; needs at least 2 or it returns `insufficient sensor data`.

Algorithm: batch variance (Welford, n-1) compared with a hard-coded threshold. `HvacController::new(10.0, 900)` sets variance threshold 10.0 and departure timeout 900 s (15 minutes); `debounce_on: 3`, `debounce_off: 5` cycles. Arrival after 3 consecutive cycles above threshold; departure after 5 consecutive below. HVAC command: `heat_on` on arrival if off; `off` once absent for at least 900 s after the departure; otherwise `hold`. Arrivals are tallied per hour of day using `(now % 86400) / 3600`, i.e. UTC hours. See the P.0 analysis about the 10.0 threshold.

Output struct:

```rust
#[derive(serde::Serialize)]
struct HvacReport {
    present: bool,
    hvac_state: bool,
    command: String,
    event: String,
    signal_variance: f64,
    arrival_count: u64,
    departure_count: u64,
    peak_arrival_hour: u32,
    timestamp: u64,
}
```

Illustrative shape (values made up): `{"present":false,"hvac_state":false,"command":"hold","event":"none","signal_variance":0.12,"arrival_count":0,"departure_count":0,"peak_arrival_hour":0,"timestamp":1785750000}`. `command` is `heat_on`, `off` or `hold`; `event` is `arrival`, `departure` or `none`. Stderr on a command: `[cog-hvac-presence] ALERT: HVAC command=heat_on`.

Store vector: `[present, hvac_state, command(1 / -1 / 0), signal_variance/100, arrival_count, departure_count, peak_arrival_hour/24, 0]`.

The cog only emits the command string; nothing in this repo actuates an HVAC system. No calibration. No issues filed against it.

Source: cognitum-one/cogs src/cogs/hvac-presence/src/main.rs; src/cogs/hvac-presence/cog.toml.

### P.4 occupancy-zones

Identity: id `occupancy-zones`, 1.0.0 / 1.2.0, category `building`. Manifest: `--interval` (default 5). Console: `--once`, `--once --interval 2`, `--help`.

Header: "Counts people per zone using per-channel signal variance. Each sensor channel = one zone. Presence is detected when variance exceeds a calibrated threshold." There is no calibration in the code; the threshold is the constant `ZoneTracker::new(10.0)`.

Algorithm: group `samples` by their `channel` string; for each channel compute the variance of that channel's values in this batch; a zone is occupied if `variance > 10.0`. A per-channel baseline is updated but never used in the decision. It reports zones, not a people count.

Output structs:

```rust
struct ZoneDetail { zone: String, variance: f64, present: bool }
struct ZoneReport {
    total_zones: u32,
    occupied_zones: u32,
    zone_details: Vec<ZoneDetail>,
    occupancy_ratio: f64,
    timestamp: u64,
}
```

`zone_details` lists only occupied zones. Illustrative shape: `{"total_zones":16,"occupied_zones":0,"zone_details":[],"occupancy_ratio":0.0,"timestamp":1785750000}`. Stderr: `[cog-occupancy-zones] ALERT: {n}/{m} zones occupied`.

Store vector: `[occupied_zones, total_zones, occupancy_ratio, 0, 0, 0, 0, 0]`.

Analysis: on the ESP32 UDP path every value has its own channel name, so each zone has one value and variance 0; `total_zones` then simply equals the number of feature values received (issue #14 lists `total_zones` as this cog's de-facto "how many CSI features did I get" indicator). The same applies to P.6 and P.8.

Issue #26 (closed, moved to the support repo) reported `occupancy-zones` and `ruview-densepose` crash-looping on a v0 appliance with `connect: Connection refused (os error 111)`; that is a v0 packaging issue.

Source: cognitum-one/cogs src/cogs/occupancy-zones/src/main.rs; cogs issues #14, #26.

### P.5 meeting-room

Identity: id `meeting-room`, 1.0.0 / 1.2.0, category `building`. Manifest: `--interval` (default 10). Console: `--once`, `--once --interval 5`, `--help`.

Algorithm: batch variance vs `MeetingTracker::new(10.0, now)`; `debounce_on: 3`, `debounce_off: 8` ("Higher debounce-off for meeting rooms (people shift in chairs)"). A meeting starts after 3 cycles above threshold and ends after 8 below. `confidence` is derived from `signal_variance / baseline_variance` where the baseline is the variance of the variances seen while unoccupied: when occupied `(ratio - 1).clamp(0, 1)`, otherwise `(1 - min(ratio, 1)).max(0)`. `utilization_pct` is occupied seconds over tracked seconds, rounded.

Output struct:

```rust
struct MeetingReport {
    occupied: bool,
    confidence: f64,
    event: String,
    current_duration_secs: u64,
    last_meeting_duration_secs: u64,
    meeting_count: u64,
    utilization_pct: f64,
    signal_variance: f64,
    timestamp: u64,
}
```

`event` is `meeting_start`, `meeting_end` or `none`. Store vector: `[occupied, confidence, current_duration_secs/3600, utilization_pct/100, meeting_count, signal_variance/100, 0, 0]`. Same threshold caveat as P.3.

Source: cognitum-one/cogs src/cogs/meeting-room/src/main.rs.

### P.6 lighting-zones

Identity: id `lighting-zones`, 1.0.0 / 1.2.0, category `building`. Manifest: `--interval` (default 5). Console: `--once`, `--once --interval 2`, `--help`.

Algorithm: per-channel variance vs `LightingController::new(10.0, 300)`: threshold 10.0, auto-off 300 s (5 minutes). A zone with variance above threshold emits `lights_on` (once, when it was off); a lit zone with no presence for 300 s emits `lights_off`. `zone_transitions` counts changes of the most recently activated zone.

Output:

```rust
struct LightCommand { zone: String, action: String }
struct LightingReport {
    active_zones: Vec<String>,
    lit_zones: u32,
    commands: Vec<LightCommand>,
    zone_transitions: u64,
    timestamp: u64,
}
```

Store vector: `[active_zones.len(), lit_zones, commands.len(), zone_transitions, 0, 0, 0, 0]`. Stderr: `[cog-lighting-zones] ALERT: {zone} -> {action}`. Per-channel caveat as in P.4. Nothing actuates lights.

Source: cognitum-one/cogs src/cogs/lighting-zones/src/main.rs.

### P.7 loitering

Identity: id `loitering`, 1.0.0 / 1.2.0, category `security`. Manifest: `--interval` (default 10), `--loiter-time` (default 120 s, 10..3600). Console: `--once`, `--once --loiter-time 30`, `--once --loiter-time 300`, `--help`.

Algorithm: presence is batch variance (population, divide by n) `> 10.0` (`presence_threshold`). Motion is the mean absolute difference between this batch and the previous batch when they have the same length, compared with `motion_threshold: 5.0`. State machine: not present gives `empty`; present and moving gives `moving`; present and not moving gives `stationary`, and after `--loiter-time` seconds of continuous `stationary` gives `LOITERING` (alert count incremented once on entry).

Output:

```rust
struct LoiterReport {
    state: String,
    loitering: bool,
    loiter_duration_secs: Option<u64>,
    alert_count: u64,
    motion_level: f64,
    timestamp: u64,
}
```

`state` is `empty`, `moving`, `stationary` or `LOITERING`; `loiter_duration_secs` is `null` unless loitering. Store vector: `[loitering, loiter_duration_secs/600, motion_level/100, alert_count/100, 0, 0, 0, 0]`.

Analysis: `motion_level` in the report is computed after the detector has already replaced its stored previous batch with the current one, so it compares the batch with itself and is always 0.0. Both thresholds (10.0 variance, 5.0 mean difference) are out of range for values clamped to `[-1, 1]`.

Source: cognitum-one/cogs src/cogs/loitering/src/main.rs lines 43-94, 154-178.

### P.8 dwell-heatmap

Identity: id `dwell-heatmap`, 1.0.0 / 1.2.0, category `retail`. Manifest: `--interval` (default 5). Console: `--once`, `--once --interval 2`, `--help`.

Algorithm: per-channel variance vs `DwellTracker::new(10.0, 3600)`: threshold 10.0, rolling window 3600 s. When a zone becomes present its start time is recorded; when it stops, a dwell event of `now - start` seconds is stored. Events older than the window are pruned. The report sums completed dwell in the window plus any ongoing dwell per zone, sorted descending.

Output:

```rust
struct ZoneHeat { zone: String, dwell_secs: u64, events: u32, active: bool }
struct DwellReport {
    zone_heatmap: Vec<ZoneHeat>,
    top_zone: String,
    total_dwell_secs: u64,
    active_zones: u32,
    window_secs: u64,
    timestamp: u64,
}
```

Illustrative empty shape: `{"zone_heatmap":[],"top_zone":"","total_dwell_secs":0,"active_zones":0,"window_secs":3600,"timestamp":1785750000}`. Store vector: `[active_zones, total_dwell_secs/3600, top_dwell/3600, zone_heatmap.len(), 0, 0, 0, 0]`. Per-channel caveat as in P.4.

Source: cognitum-one/cogs src/cogs/dwell-heatmap/src/main.rs.

### P.9 intrusion

Identity: id `intrusion`, 1.0.0 / 1.2.0, category `security`. Manifest config: `--interval` (default 3, 1..60), `--arm-after` (default 60 s, 10..600), `--detection-threshold` (default 3.0), `--trigger-count` (default 2). Console: `--once`, `--once --arm-after 5` (no `--help` entry, though the binary handles `--help`).

Flags actually parsed: `--once`, `--interval` (default 3), `--arm-after` (default 60). `--detection-threshold` and `--trigger-count` are not read; the detector is constructed with `detection_threshold: 3.0` and `trigger_threshold: 2` hard-coded (T.11).

Algorithm (scale-free): each cycle computes the batch mean and population variance. States:

- Learning (for `--arm-after` seconds from start): both values feed running baselines. Status `learning (NN%)`.
- Armed: `z_amp` and `z_var` are z-scores against the baselines; `combined = (|z_amp| + |z_var|) / 2`. If `combined > 3.0` for 2 consecutive cycles the state becomes Alarm and `total_alarms` increments; a single exceedance reports `suspicious (x.x)`. Otherwise `clear`, and the baselines keep adapting.
- Alarm: stays `INTRUSION` until `combined < 1.5` (half the threshold), then returns to Armed.

`confidence = min(combined / 5, 1)`.

Output:

```rust
struct IntrusionReport {
    status: String,
    armed: bool,
    intrusion_detected: bool,
    confidence: f64,
    z_amplitude: f64,
    z_variance: f64,
    total_alarms: u64,
    timestamp: u64,
}
```

`status` values: `learning (NN%)`, `armed`, `clear`, `suspicious (S.S)`, `INTRUSION`. Illustrative shape: `{"status":"clear","armed":true,"intrusion_detected":false,"confidence":0.0,"z_amplitude":0.0,"z_variance":0.0,"total_alarms":0,"timestamp":1785750000}`. Stderr: `[cog-intrusion] ALARM: intrusion detected (confidence=NN%)`.

Store vector: `[intrusion_detected, confidence, |z_amplitude|/5, |z_variance|/5, total_alarms/100, armed, 0, 0]`.

"Calibration" is the learning window: the monitored space must be empty for the first `--arm-after` seconds after every start, because the baseline is not persisted. A console `--once` run always reports `learning (0%)`. The header mentions "scheduled arming and multi-zone monitoring via multiple ESP32 nodes"; neither exists in the code (T.12).

Source: cognitum-one/cogs src/cogs/intrusion/src/main.rs; src/cogs/intrusion/cog.toml.

### P.10 fall-detect

Identity: id `fall-detect`, version 1.0.0 (both files), category `health`. Design record: ADR-002 (Accepted). Manifest config: `--interval` (default 1, 1..10), `--impact-threshold` (6.0, 3.0..12.0), `--stillness-window` (8 s, 3..30), `--cooldown` (30 s, 5..600), `--ruview-mode` (boolean, default false). Console: `--once`, `--once --interval 1`, `--once --ruview-mode`, `--help`. All five flags are parsed.

Algorithm ("Two-stage impact + stillness detector"): per cycle, mean and population variance of the batch. Running baselines for amplitude and variance are updated when the frame is "quiet" (`|z_var| < 1.5` and variance below `max(0.001, 3 x baseline mean)`) or during the first 30 frames.

- Quiet to Monitoring: `z_var > impact_threshold` and `|z_amp| > impact_threshold * 0.5`, or a RuView head-height drop.
- Monitoring (for `--stillness-window` seconds): a frame is "still" when `variance < 0.3 x baseline variance mean`; 5 consecutive still frames fire `FALL_DETECTED`, with `confidence = clamp(z / 10, 0, 1)` (+0.2 if the RuView drop is present), then Cooldown for `--cooldown` seconds.
- With `--ruview-mode`, the "head-height proxy" is simply the absolute value of the first sample (`amps.first().map(|v| v.abs())`); a drop below 25% of its baseline mean (after more than 10 baseline samples) counts as an impact trigger.

ADR-002 says the cog "runs at 5 Hz"; the code's default interval is 1 second and the manifest minimum is 1 second (T.13).

Output (struct `Report`): `status`, `fall_detected`, `confidence`, `z_impact`, `stillness_pct`, `total_falls`, `timestamp`. ADR-002's sample:

```json
{
  "status": "quiet|impact|monitoring|FALL_DETECTED|cooldown",
  "fall_detected": false,
  "confidence": 0.0,
  "z_impact": 0.0,
  "stillness_pct": 0.0,
  "total_falls": 0,
  "timestamp": 1730000000
}
```

The code also emits the status `impact+ruview`. Store vector: `[fall_detected, confidence, min(|z_impact|/10, 1), stillness_pct, total_falls/100, 0, 0, 0]` with id/tag `2`: `{"vectors": [[2, v]], "dedup": true}`.

It has the only per-cog integration test in the catalog (`tests/detector_test.rs`), which runs the binary with `COG_SENSOR_URL` pointed at a stub HTTP server.

Source: cognitum-one/cogs src/cogs/fall-detect/src/main.rs; src/cogs/fall-detect/cog.toml; docs/adrs/ADR-002-fall-detect.md.

### P.11 person-matching

Identity: id `person-matching`, 1.0.0 / 1.2.0, category `signal`. Manifest: `--interval` (default 10), `--max-people` (default 5, 2..20). Console: `--once`, `--once --max-people 3`, `--once --max-people 10`, `--help`.

Algorithm: from each batch a 4-feature vector is extracted and squashed:

```rust
    [
        (mean / 100.0).tanh(),
        (std_dev / 50.0).tanh(),
        (hf / 100.0).tanh(),
        (skew / 2.0).tanh(),
    ]
```

where `hf` is the mean squared first difference. The vector is assigned by online k-means: nearest centroid by Euclidean distance; if the distance is below `merge_threshold: 0.3` or the cluster count has reached `--max-people`, the centroid is updated (running mean); otherwise a new cluster ("person") is created. `num_people` is simply the number of clusters created since the process started; clusters are never removed. `confidence` per profile is its share of all observations.

Output:

```rust
struct PersonReport {
    num_people: usize,
    current_person: usize,
    distance_to_match: f64,
    profiles: Vec<PersonProfile>,
    features: [f64; FEATURE_DIM],
    timestamp: u64,
}
struct PersonProfile { id: usize, observations: u64, confidence: f64, centroid: [f64; FEATURE_DIM] }
```

Store vector: `[num_people/10, current_person/10, distance, f0, f1, f2, f3, confidence_of_current]`. Stderr when `num_people > 1`: `[cog-person-matching] ALERT: {n} distinct people detected`.

Analysis: this is clustering of whole-batch signal statistics over time, not a count of people simultaneously in the room, and there is no presence gate (an empty room also produces a cluster). The divisors 100 and 50 assume input magnitudes far larger than the `[-1, 1]` feature range, so on ESP32 feature data the first three features are near zero and only skewness separates clusters.

Source: cognitum-one/cogs src/cogs/person-matching/src/main.rs.

### P.12 anomaly-detect

Identity: id `anomaly-detect`, version 1.2.0 (both files), category `health`. It is the reference cog for the release pipeline (the only one with `release-policy.json`). Manifest config: `--interval` (10), `--threshold` (2.5, 1.0..5.0), `--cusum-threshold` (5.0, advanced), `--cusum-drift` (0.5, advanced). Console: `--once`, `--once --threshold 1.5`, `--once --threshold 3.0`.

Flags parsed: `--once`, `--interval` (default 10), `--threshold` (default 2.5). The CUSUM parameters are hard-coded: `Cusum::new(5.0, 0.5)` (T.11).

Algorithm: within one batch of up to 256 values, compute mean and standard deviation; any value with `|z| > threshold` is a `SPIKE` (positive) or `DROP` (negative) anomaly for that sample index. Across cycles, a CUSUM on the batch mean against an expected value of 0.0 (drift allowance 0.5, alarm threshold 5.0) adds a `DRIFT` anomaly and then resets. If the batch standard deviation is below 1e-6 with more than 4 values, a `FLATLINE` anomaly ("All channels identical — possible sensor failure") is added.

Output:

```rust
struct AnomalyReport { anomalies: Vec<Anomaly>, stats: ChannelStats, timestamp: u64 }
struct Anomaly {
    #[serde(rename = "type")]
    anomaly_type: String,
    channel: usize,
    value: f64,
    z_score: f64,
    description: String,
}
struct ChannelStats { num_channels: usize, mean_amplitude: f64, max_z_score: f64, cusum_drift_detected: bool }
```

Illustrative shape: `{"anomalies":[],"stats":{"num_channels":16,"mean_amplitude":0.02,"max_z_score":1.8,"cusum_drift_detected":false},"timestamp":1785750000}`. Anomaly `type` is `SPIKE`, `DROP`, `DRIFT` or `FLATLINE`.

Store vector: `[mean_amplitude/100, max_z_score/5, drift(0|1), anomalies.len()/10, 0, 0, 0, 0]`.

Relevance to presence: it is a generic statistical detector over one batch, with no notion of presence or of a learned empty-room baseline.

Source: cognitum-one/cogs src/cogs/anomaly-detect/src/main.rs; src/cogs/anomaly-detect/cog.toml; src/cogs/anomaly-detect/release-policy.json.

### P.13 ruview-densepose

Identity: id `ruview-densepose`, version 1.2.2 (both files), category `research`, name "RuView WiFi DensePose", `csi_packet_types = ["feature"]`. Manifest: `--interval` (default 1, 1..60). Console: `--once`, `--once --interval 1`, `--help`. Features: `default = ["esp32-udp"]`, optional `esp32-uart`.

What this repository says it is: the source header calls it a "Full RuView integration stub" that "runs Hampel filter + phase sanitization, outputting a 17-keypoint skeleton proxy from processed CSI features", and the keypoint function is commented "This is a proxy mapping — real DensePose would use a trained neural net."

Flags: `--once`, `--interval` (default 1), `--source` (default `auto`; `auto | seed-stream | esp32-uart=PATH | esp32-udp=HOST:PORT`; unknown value exits with code 2), `--window-ms` (default 1000).

Data sources: `auto` calls `cog_sensor_sources::fetch_sensors_persistent()` and labels the result `auto:esp32-udp` when the first sample's `sensor` field is `"esp32-udp"`, otherwise `auto:seed-stream`. `seed-stream` calls the same `fetch_sensors_persistent()` function and labels the result `sensor_api`. Analysis: so `--source seed-stream` also tries UDP 5006 first; it does not force the HTTP stream. `esp32-udp=<addr>` binds per cycle for `--window-ms` and decodes `0xC5110003` packets (48 bytes minimum, 8 little-endian f32 at offset 16, clamped to `[-1, 1]`). `esp32-uart=<path>` parses `rssi=` tokens as in health-monitor. A legacy function `try_udp_csi()` (JSON `subcarriers` array or a 10-byte-header binary format on port 5006) remains in the file but is not called.

Algorithm: each feature index keeps a buffer of its last 64 values; a Hampel filter (window 7, threshold 3.0 scaled MAD) replaces outliers; the latest filtered value per index goes through a phase-unwrap step; the resulting vector is min-max normalised and sliced into 17 consecutive groups, one per COCO keypoint. `x` is the mean of even-indexed values in the slice, `y` of odd-indexed, `confidence = min(sqrt(mean of squares), 1)`.

Output:

```rust
#[derive(serde::Serialize)]
struct DensePoseReport {
    keypoints: Vec<Keypoint>,
    num_keypoints: usize,
    avg_confidence: f64,
    source: String,   // "sensor_api" or "udp_csi"
    raw_features: usize,
    hampel_corrections: usize,
    timestamp: u64,
}
```

with `Keypoint { name, x, y, confidence }` and names `nose, left_eye, right_eye, left_ear, right_ear, left_shoulder, right_shoulder, left_elbow, right_elbow, left_wrist, right_wrist, left_hip, right_hip, left_knee, right_knee, left_ankle, right_ankle`. Real output excerpt from issue #12:

```json
{"keypoints":[{"name":"nose","x":0.366,"y":0.732,"confidence":0.732}, ...17 entries...],
 "num_keypoints":17, "avg_confidence":0.69, "raw_features":48, ...}
```

Store vector: the first 8 filtered feature values, L2-normalised, `{"vectors": [[0, vec8]], "dedup": true}`. The keypoints are not stored (issue #12, open).

It does not output presence. `ppe-compliance` treats the existence of any recent vector tagged `0` in the store as "presence in scene" (and since 86 cogs write with `0`, that is not specific to this cog; Analysis).

Known bugs:

- #2 (closed, fixed in v1.2.2): the HTTP fallback failed with `read: Resource temporarily unavailable (os error 11)` every tick and the cog produced no output for 14 hours.
- #12 (open): keypoints computed but never written to the store.
- #13 (open): `right_wrist` and `left_knee` always report `confidence = 0.816...` (`1/sqrt(1.5)`) with zero variance. Analysis: with min-max normalisation and tiny slices this is an artefact of the proxy mapping; the mapping code is unchanged at this commit. A comment on the same issue reports the `source` tag saying `auto:seed-stream` while `raw_features: 32` proved UDP capture; the tag derivation was since rewritten to read the data's own `sensor` field.
- #26 (closed, moved): crash loop on a v0 appliance without `ruview-mcp-brain-mini`.

Source: cognitum-one/cogs src/cogs/ruview-densepose/src/main.rs; src/cogs/ruview-densepose/cog.toml; src/cogs/ruview-densepose/Cargo.toml; cogs issues #2, #12, #13, #26.

### P.14 Other cogs that mention presence, occupancy, CSI or ESP32

These were not read line by line. The summaries come from each file's header comment, the constants and the serialised output struct (extracted by script), plus targeted reading where noted. All use `fetch_sensors()` and only `--once` / `--interval` unless stated.

| Cog | What the header says it does | Hard-coded parameters seen | Output fields |
|---|---|---|---|
| `customer-flow` | "Counts entries/exits using directional detection. Which channel triggers first indicates direction (ch0 then ch1 = entry, ch1 then ch0 = exit)." | `FlowTracker::new(10.0)` | `event`, `total_entries`, `total_exits`, `current_inside`, `conversion_ratio`, `hourly_entries`, `hourly_exits`, `current_hour`, `timestamp` |
| `queue-length` | "Estimates queue by counting distinct presence zones in a line." | `QueueTracker::new(10.0)` | `current_length`, `occupied_positions`, `avg_wait_secs`, `longest_current_wait_secs`, `total_served`, `peak_length`, `timestamp` |
| `table-turnover` | "Tracks table occupancy cycles per zone." | `TurnoverTracker::new(10.0, ..)`; only meals longer than 60 s count | `occupied_tables`, `total_tables`, `total_turnovers`, `turnover_rate_per_hour`, `avg_meal_duration_secs`, `events`, `table_stats`, `timestamp` |
| `shelf-engagement` | "Short dwell (5-30s) near a channel = engagement event ... pass-through (<5s), engagement (5-30s), and lingering (>30s)." | `ShelfTracker::new(10.0)` | `events`, `zone_summary`, `top_engagement_zone`, `overall_engagement_rate`, `total_engagements`, `total_visits`, `active_zones`, `timestamp` |
| `energy-audit` | "Detects wasted energy when presence=0 but scheduled HVAC/lights would be on." | `EnergyAuditor::new(10.0)` | `current_present`, `current_hour`, `in_schedule`, `is_waste`, `waste_pct`, `estimated_waste_hours_per_day`, `after_hours_activity`, `hourly_profile`, `total_readings`, `signal_variance`, `timestamp` |
| `elevator-count` | "Counts people by signal disruption intensity ... Uses online linear regression (variance vs known occupancy) to calibrate. Initializes with default scale, learns over time." | `LinearRegressor::new(0.2, 0.0)`, `empty_threshold: 5.0`; alert when count > 8. An `add_calibration_point` function exists; no CLI flag feeds it known counts (not verified further). | `estimated_count`, `raw_estimate`, `signal_variance`, `baseline_variance`, `excess_variance`, `confidence`, `peak_count`, `calibration_points`, `timestamp` |
| `clean-room` | "Counts simultaneous presences via independent signal clusters. Alerts when headcount exceeds configurable limit." Flag `--max-occupancy` (manifest default 4). | active channel = `\|v - mean\| > 1.0` | `estimated_occupancy`, `max_occupancy`, `over_limit`, `headroom`, `alert`, `signal_clusters`, `active_channels`, `total_channels`, `timestamp` |
| `confined-space` | "Tracks presence duration and breathing-rate proxy ... Alerts if no movement for >60s or breathing anomaly detected." | `INACTIVITY_THRESHOLD_SECS = 60`, `BREATHING_LOW_BPM = 8.0`, `BREATHING_HIGH_BPM = 30.0`, `MOVEMENT_THRESHOLD = 2.0`; `worker_present = power > 1.0` | `worker_present`, `presence_duration_secs`, `inactivity_secs`, `estimated_breathing_bpm`, `breathing_normal`, `movement_detected`, `alert`, `alert_reason`, `timestamp` |
| `tailgating` | "Detects two people passing through a doorway by monitoring for double-presence pattern: first presence spike, brief gap, second spike within 5-10s window." | `presence_threshold: 2.5` (z-score) | `status`, `tailgate_detected`, `confidence`, `gap_ms`, `entry_count`, `tailgate_count`, `badge_events`, `entry_badge_mismatch`, `timestamp` |
| `perimeter-breach` | "Tracks signal patterns per channel as 'zones'. Detects entry direction by which zone triggers first. Uses Welford baseline per zone with z-score alerting." Flag `--threshold`. | `MAX_ZONES = 16` | `status`, `breach_detected`, `entry_zone`, `exit_zone`, `direction`, `confidence`, `active_zones`, `triggered_zones`, `total_breaches`, `timestamp` |
| `intrusion-detect-ml` | "classifies via nearest-neighbor against known-good baseline vectors stored in the RVF store." | `FEATURE_DIM = 8`, `WINDOW_SIZE = 20`, `BASELINE_SAMPLES = 60`, `ANOMALY_THRESHOLD = 2.5`, `MAX_BASELINES = 100` | `status`, `intrusion_detected`, `anomaly_score`, `nearest_distance`, `best_similarity`, `confidence`, `baseline_vectors`, `total_intrusions`, `total_samples`, `store_corroborated`, `timestamp` |
| `parking-occupancy` (ADR-016) | "Per-zone CSI subcarrier-energy occupancy tracking. Each zone is a disjoint subset of the feature-stream channels. Hysteresis prevents flicker." Flags `--zones` (ADR default 4), `--threshold` (ADR default 0.4). | Read in full: channels are split evenly among zones; zone energy is mean absolute value; baseline learned over the first 30 cycles then slow EMA (alpha 0.05) while free; occupied when `(energy - baseline)/baseline > threshold`, released below `threshold * 0.5`. Relative threshold, so it is scale-free. | `status`, `occupied_count`, `total_zones`, `utilization_pct`, `churn_per_hour`, `zone_states`, `timestamp` |
| `package-detect` (ADR-008) | "Tracks sustained CSI subcarrier-variance shifts to detect new static objects (packages)". Flags `--persistence`, `--shift-z`. | | `status`, `package_present`, `persistence_secs`, `shift_z`, `session_arrivals`, `session_departures`, `timestamp` |
| `ppe-compliance` (ADR-009) | "Cog-composition layer: fuses ruview-densepose presence detection with PPE-camera-cog confirmation vectors." Flags `--zone` (parsed, unused), `--confirmation-window` (default 60 s). Read in full. | Reads the store with `POST /api/v1/store/search` body `{"tag": <byte>, "limit": 1}`; presence = any result for tag `0`; PPE confirmation = any result for tag `90`. Writes with tag `9`. Honours `COG_SENSOR_URL` for the store address. | `status` (`compliant`, `NON_COMPLIANT`, `warning`), `violations_session`, `presence_in_zone`, `ppe_confirmed`, `since_confirmation_secs`, `timestamp` |
| `livestock-monitor` | "Detects animal activity patterns from CSI ... Alerts on distress (erratic movement) or escape (sudden absence after sustained presence)." | `PRESENCE_THRESHOLD = 3.0`, `DISTRESS_VARIANCE_RATIO = 5.0`, `ESCAPE_ABSENCE_FRAMES = 6` | `animal_present`, `activity_level`, `signal_variance`, `baseline_variance`, `variance_ratio`, `distress_detected`, `escape_detected`, `presence_streak`, `alert`, `alert_reason`, `timestamp` |
| `respiratory-distress` | Breathing rate and effort, band-pass 0.1 to 0.8 Hz; alerts on tachypnea (>25 bpm), apnea (<4 bpm), Cheyne-Stokes. Uses `fetch_sensors_persistent()` and `latest_vitals()` to prefer the device breathing rate. | | `breathing_rate_bpm`, `breathing_rate_source`, `breathing_effort`, `amplitude_mean`, `cheyne_stokes_detected`, `modulation_depth`, `status`, `alerts`, `timestamp` |
| `vital-trend` | Breathing and heart rate "from the seed's sensor stream" (band-pass + zero-crossing). Alert thresholds in code: breathing < 4.0 or > 30.0, heart rate > 100.0 or < 50.0, z > 2.5. The six filter/threshold flags in its manifest are not parsed (T.11). No presence gate. | | `breathing_bpm`, `breathing_confidence`, `heart_rate_bpm`, `heart_rate_confidence`, `breathing_status`, `heart_rate_status`, `anomalies`, `timestamp` |
| `sleep-apnea`, `cardiac-arrhythmia` | Vitals cogs using `fetch_sensors_persistent()`. Not read. | | (`sleep-apnea`) `status`, `severity`, `breathing_drop_pct`, `event_duration_secs`, `apnea_events`, `hypopnea_events`, `ahi`, `ahi_severity`, `timestamp` |
| `swarm-edge-orchestrator` | "Manages ESP32 sensor nodes. Queries local UDP port 5005 for CSI data. Configures ESP32 parameters via serial proxy." Flag `--udp-port` (default 5005). | `UDP_TIMEOUT = 500 ms` | `esp32_nodes`, `total_frames`, `avg_rssi`, `channels_active`, `timestamp`; per node `mac`, `rssi`, `channel`, `subcarrier_count`, `last_seen_ms` |

ADR-008 and ADR-016 say `package-detect` and `parking-occupancy` are "ruview-required" and "refuse to run without ESP32 CSI input". In the `parking-occupancy` code I read, there is no such refusal: it calls `fetch_sensors()` and processes whatever comes back, including the seed-stream fallback (T.14). I did not read `package-detect` in full.

Source: cognitum-one/cogs src/cogs/<each>/src/main.rs (headers, constants and structs extracted by script; `parking-occupancy` and `ppe-compliance` read in full); docs/adrs/ADR-008, ADR-009, ADR-016.

## Q. Sensor data sources (cog-sensor-sources)

`crates/cog-sensor-sources` (version 0.1.1, MIT, one file `src/lib.rs`, 624 lines, only dependency `serde_json`) is how almost every cog obtains sensor data. Its description: "Shared self-contained sensor sources for cogs (ADR-091)". 90 cogs define a one-line `fetch_sensors()` wrapper around it.

### Q.1 Module documentation (verbatim)

```rust
//! ADR-091: shared self-contained sensor sources for cogs.
//!
//! Provides one function: [`fetch_sensors`] which returns the same JSON
//! shape every cog's existing `fetch_sensors()` did (a `serde_json::Value`
//! with `"samples": [{"value": f}, ...]`), but with a smarter source-
//! selection strategy:
//!
//!   1. Try a UDP probe on `0.0.0.0:5006` (ADR-069 MAGIC_FEATURES) for
//!      2s. If any packets arrive, decode their 8 LE-f32 features into
//!      a synthetic samples array tagged `sensor: "esp32-udp"`.
//!   2. Otherwise fall back to `GET 127.0.0.1:80/api/v1/sensor/stream`.
//!
//! The probe runs once per call. For cogs that read at 1 Hz this is
//! fine; cogs that need lower latency should latch the source at
//! startup with [`probe_source`] + [`fetch_from_seed_stream`] /
//! [`fetch_from_udp_window`] directly.
//!
//! No `--source` flag here. Cogs that want explicit control still
//! parse `--source` themselves and call [`fetch_from_seed_stream`]
//! / [`fetch_from_udp_window`] directly.

use std::io::{Read, Write};
use std::net::{TcpStream, UdpSocket};
use std::time::{Duration, Instant};

const MAGIC_FEATURES: u32 = 0xC511_0003;
const FEATURE_PKT_SIZE: usize = 48;
const DEFAULT_UDP_BIND: &str = "0.0.0.0:5006";
const DEFAULT_PROBE_MS: u64 = 2000;
```

### Q.2 Public API

| Item | Signature | Behaviour |
|---|---|---|
| `csi_bind_addr` | `pub fn csi_bind_addr() -> String` | Returns `COG_CSI_BIND` if set, else `"0.0.0.0:5006"`. |
| `Esp32Vitals` | `pub struct { presence: bool, heart_rate_bpm: f64, breathing_bpm: f64, n_persons: u8, presence_score: f32, motion_energy: f32 }` | Decoded device vitals packet. |
| `Esp32Frame` | `pub struct { features: Vec<f64>, vitals: Option<Esp32Vitals> }` | One drain cycle. |
| `fetch_sensors` | `pub fn fetch_sensors() -> Result<serde_json::Value, String>` | Opens a UDP socket on `csi_bind_addr()` for up to 2000 ms; if any feature values arrived returns them tagged `esp32-udp`; otherwise calls `fetch_from_seed_stream()`. |
| `fetch_from_udp_window` | `pub fn fetch_from_udp_window(bind: &str, window_ms: u64) -> Result<Vec<f64>, String>` | Binds, reads feature packets until the window ends or 256 values are collected, then closes the socket. Error if nothing valid arrived or the bind failed. |
| `Esp32UdpListener::bind` | `pub fn bind(addr: &str) -> Result<Self, String>` | Binds once, non-blocking, and keeps the socket for the process lifetime. |
| `Esp32UdpListener::drain` | `pub fn drain(&self, max: usize) -> Esp32Frame` | Reads everything currently buffered: feature values (up to `max`) and the latest valid vitals packet. Never substitutes synthetic data. |
| `fetch_sensors_persistent` | `pub fn fetch_sensors_persistent() -> Result<serde_json::Value, String>` | Like `fetch_sensors` but backed by one process-wide persistent listener; falls back to seed-stream when the bind failed or the drain returned no features. |
| `latest_vitals` | `pub fn latest_vitals() -> Option<Esp32Vitals>` | The vitals packet seen in the most recent `fetch_sensors_persistent()` drain, or `None`. |
| `fetch_from_seed_stream` | `pub fn fetch_from_seed_stream() -> Result<serde_json::Value, String>` | HTTP/1.0 `GET /api/v1/sensor/stream` to `COG_SENSOR_URL` (default `127.0.0.1:80`); returns the parsed JSON body unchanged. |
| `help_text` | `pub fn help_text(bin_name: &str, version: &str, cog_toml: &str) -> String` | Builds the `--help` text from `[console].allowed_commands`. |
| `handle_help` | `pub fn handle_help(args: &[String], bin_name: &str, version: &str, cog_toml: &str)` | If `--help` or `-h` is present, prints the help text and exits 0. |

Private helpers: `decode_vitals`, `udp_values_to_json`, `last_vitals_cell`, `console_allowed_commands`.

### Q.3 Environment variables

| Variable | Read by | Default | Effect |
|---|---|---|---|
| `COG_CSI_BIND` | `csi_bind_addr()` (so `fetch_sensors`, `fetch_sensors_persistent`, health-monitor auto mode); also read directly by presence-field | `0.0.0.0:5006` | UDP address to bind for ESP32 packets. Intended to point a cog at a relay fan-out port. |
| `COG_SENSOR_URL` | `fetch_from_seed_stream()`; also `ppe-compliance` | `127.0.0.1:80` | `host:port` (no scheme, no path) of the agent API. Documented as "for off-device validation"; the v0 appliance sets it to `127.0.0.1:9000` (issue #11). |
| `COG_PRESENCE_FILE` | health-monitor only | `/tmp/cognitum-presence.json` | Presence file published by presence-field. |

There is no `--source` flag in the crate: "Cogs that want explicit control still parse `--source` themselves". Only `health-monitor` and `ruview-densepose` do.

### Q.4 Packet formats

Feature packet ("ADR-069 MAGIC_FEATURES"), as decoded here:

```rust
const MAGIC_FEATURES: u32 = 0xC511_0003;
const FEATURE_PKT_SIZE: usize = 48;
```

- Minimum length 48 bytes. health-monitor's copy of the constant annotates the layout as `// 4 + 1 + 1 + 2 + 8 + 8*4`.
- Bytes 0..4: magic, little-endian `0xC5110003`.
- Bytes 4..16: header, not interpreted by this crate (no node id, no sequence, no timestamp is read).
- Bytes 16..48: eight little-endian `f32` features. Non-finite values are dropped; each value is clamped to `[-1.0, 1.0]`.

Vitals packet (`edge_vitals_pkt_t`, "32 bytes, `__attribute__((packed))`, little-endian"):

```rust
fn decode_vitals(pkt: &[u8]) -> Option<Esp32Vitals> {
    // 0:magic u32  4:node_id u8  5:flags u8  6:breathing_rate u16 (bpm*100)
    // 8:heartrate u32 (bpm*10000)  12:rssi i8  13:n_persons u8  14:reserved[2]
    // 16:motion_energy f32  20:presence_score f32  24:timestamp_ms u32  (32 bytes)
    let flags = *pkt.get(5)?;
    let breathing_bpm = u16::from_le_bytes([*pkt.get(6)?, *pkt.get(7)?]) as f64 / 100.0;
    let heart_rate_bpm =
        u32::from_le_bytes([*pkt.get(8)?, *pkt.get(9)?, *pkt.get(10)?, *pkt.get(11)?]) as f64
            / 10000.0;
    let n_persons = *pkt.get(13)?;
    // Optional trailing fields — present in the full 32-byte packet, defaulted
    // to 0.0 if a shorter (but still valid) packet omits them.
    let motion_energy = match (pkt.get(16), pkt.get(19)) {
        (Some(_), Some(_)) => f32::from_le_bytes([pkt[16], pkt[17], pkt[18], pkt[19]]),
        _ => 0.0,
    };
    let presence_score = match (pkt.get(20), pkt.get(23)) {
        (Some(_), Some(_)) => f32::from_le_bytes([pkt[20], pkt[21], pkt[22], pkt[23]]),
        _ => 0.0,
    };
    Some(Esp32Vitals {
        presence: flags & 0x01 != 0,
        heart_rate_bpm,
        breathing_bpm,
        n_persons,
        presence_score,
        motion_energy,
    })
}
```

| Offset | Type | Field | Decoding |
|---|---|---|---|
| 0 | u32 | magic | `0xC5110002` |
| 4 | u8 | node_id | not used by the decoder |
| 5 | u8 | flags | bit 0 = presence |
| 6 | u16 | breathing_rate | bpm x 100 |
| 8 | u32 | heartrate | bpm x 10000 |
| 12 | i8 | rssi | not used |
| 13 | u8 | n_persons | |
| 14 | 2 bytes | reserved | |
| 16 | f32 | motion_energy | optional; 0.0 if the packet is shorter |
| 20 | f32 | presence_score | optional; 0.0 if shorter |
| 24 | u32 | timestamp_ms | not used |

A packet shorter than 14 bytes decodes to `None`. The doc comment says the device estimate was "fixed and Apple-Watch-validated in firmware v0.7.1", "so cogs should prefer this over re-deriving vitals from the raw feature packet".

Raw CSI (`0xC5110001`) is not handled by this crate at all; only presence-field decodes it (P.1).

The full magic table, as corrected from firmware by the reporter in issue #37 (verbatim):

| magic | meaning | ADR |
|---|---|---|
| `0xC5110001` | raw CSI | 018 |
| `0xC5110002` | **vitals** | 039 |
| `0xC5110003` | **feature vector** (what HM's `esp32-udp` source actually consumes) | 069 |
| `0xC5110004` | fused vitals (CSI+mmWave) | 063 |
| `0xC5110005` | compressed CSI (reassigned from 0003) | 069 |

(The "ADR" numbers in that table are RuView/seed ADR numbers; "ADR-018" there is not this repo's ADR-018, which is the Tailscale cog.)

### Q.5 Source selection logic

`fetch_sensors()` (86 cogs):

```rust
/// Drop-in replacement for the per-cog `fetch_sensors()` function.
/// Tries ESP32 UDP first, falls back to seed-stream. Returns the same
/// `{"samples": [{"value": f, ...}, ...]}` shape so cogs need no other
/// changes.
pub fn fetch_sensors() -> Result<serde_json::Value, String> {
    match fetch_from_udp_window(&csi_bind_addr(), DEFAULT_PROBE_MS) {
        Ok(values) if !values.is_empty() => Ok(udp_values_to_json(&values, "esp32-udp")),
        _ => fetch_from_seed_stream(),
    }
}

/// Bind UDP, accept ADR-069 MAGIC_FEATURES packets up to `window_ms`,
/// return the decoded f64 features.
pub fn fetch_from_udp_window(bind: &str, window_ms: u64) -> Result<Vec<f64>, String> {
    let socket = UdpSocket::bind(bind).map_err(|e| format!("bind {}: {}", bind, e))?;
    socket
        .set_read_timeout(Some(Duration::from_millis(window_ms.min(2000))))
        .map_err(|e| format!("set timeout: {}", e))?;

    let mut amps: Vec<f64> = Vec::new();
    let deadline = Instant::now() + Duration::from_millis(window_ms);
    let mut pkt = [0u8; 256];
    while Instant::now() < deadline && amps.len() < 256 {
        match socket.recv_from(&mut pkt) {
            Ok((n, _)) if n >= FEATURE_PKT_SIZE => {
                let magic = u32::from_le_bytes([pkt[0], pkt[1], pkt[2], pkt[3]]);
                if magic != MAGIC_FEATURES {
                    continue;
                }
                for i in 0..8 {
                    let off = 16 + i * 4;
                    if off + 4 > n {
                        break;
                    }
                    let f = f32::from_le_bytes([pkt[off], pkt[off + 1], pkt[off + 2], pkt[off + 3]]);
                    if f.is_finite() {
                        amps.push((f as f64).clamp(-1.0, 1.0));
                    }
                }
            }
            Ok(_) => continue,
            Err(ref e) if e.kind() == std::io::ErrorKind::TimedOut => break,
            Err(ref e) if e.kind() == std::io::ErrorKind::WouldBlock => break,
            Err(e) => return Err(format!("udp recv: {}", e)),
        }
    }
    if amps.is_empty() {
        Err(format!("no ADR-069 packets on {} within {}ms", bind, window_ms))
    } else {
        Ok(amps)
    }
}
```

Key consequences:

- The socket is opened and closed on every call. The crate's own comment on the persistent listener explains the cost: "any packet that arrives while the socket is closed (between a cog's read cycles) is dropped by the OS. At a multi-second cog interval that drops ~half the windows, which forces a synthetic fall-back and interleaves fake frames into stateful DSP."
- When ESP32 feature packets are flowing, the call blocks for the full 2 seconds (or until 256 values) on every cycle.
- Any failure (bind error because another process holds the port, no packets, non-feature packets only) silently becomes a call to `fetch_from_seed_stream()`. Nothing is logged and the returned JSON has the same shape, so the cog cannot tell unless it inspects `samples[0].sensor`. Of the cogs read for this part only `ruview-densepose` and `health-monitor` report the source.
- Only feature packets count. A node that sends only raw CSI (or only vitals) yields no values here, so the cog falls back to seed-stream.
- Analysis: feature values from all nodes are concatenated in arrival order with no node separation, since the header (including any node id) is ignored.

`fetch_sensors_persistent()` (4 cogs):

```rust
pub fn fetch_sensors_persistent() -> Result<serde_json::Value, String> {
    static LISTENER: std::sync::OnceLock<Option<Esp32UdpListener>> = std::sync::OnceLock::new();
    let listener = LISTENER.get_or_init(|| match Esp32UdpListener::bind(&csi_bind_addr()) {
        Ok(l) => Some(l),
        Err(e) => {
            // Loud, once: a busy 5006 means another CSI cog holds it and this cog
            // will silently serve synthetic — exactly the symptom we just fixed.
            eprintln!(
                "[cog-sensor-sources] WARNING: cannot bind {DEFAULT_UDP_BIND} ({e}); \
                 another CSI cog likely holds it — serving seed-stream (synthetic) data"
            );
            None
        }
    });
    if let Some(l) = listener {
        let frame = l.drain(256);
        // Record this cycle's vitals (or None) so latest_vitals() reflects the
        // current drain, never a stale packet.
        if let Ok(mut g) = last_vitals_cell().lock() {
            *g = frame.vitals.clone();
        }
        if !frame.features.is_empty() {
            return Ok(udp_values_to_json(&frame.features, "esp32-udp"));
        }
    }
    fetch_from_seed_stream()
}
```

Note the warning text interpolates the constant `DEFAULT_UDP_BIND` rather than the address actually attempted, the same defect issue #58 reports for health-monitor. Analysis: unlike health-monitor's own loop there is no gap tolerance here; any cycle whose drain contains no feature values immediately returns seed-stream data.

`Esp32UdpListener::drain`:

```rust
    pub fn drain(&self, max: usize) -> Esp32Frame {
        let mut features: Vec<f64> = Vec::new();
        let mut vitals: Option<Esp32Vitals> = None;
        let mut pkt = [0u8; 256];
        loop {
            match self.socket.recv_from(&mut pkt) {
                Ok((n, _)) if n >= 4 => {
                    let magic = u32::from_le_bytes([pkt[0], pkt[1], pkt[2], pkt[3]]);
                    if magic == MAGIC_FEATURES && n >= FEATURE_PKT_SIZE {
                        if features.len() < max {
                            for i in 0..8 {
                                let off = 16 + i * 4;
                                if off + 4 > n {
                                    break;
                                }
                                let f = f32::from_le_bytes([
                                    pkt[off],
                                    pkt[off + 1],
                                    pkt[off + 2],
                                    pkt[off + 3],
                                ]);
                                if f.is_finite() {
                                    features.push((f as f64).clamp(-1.0, 1.0));
                                }
                            }
                        }
                    } else if magic == MAGIC_VITALS {
                        // Keep the freshest *valid* vitals packet from this drain;
                        // decode bounds-checks against the received length.
                        if let Some(v) = decode_vitals(&pkt[..n]) {
                            vitals = Some(v);
                        }
                    }
                }
                Ok(_) => continue,
                Err(ref e) if e.kind() == std::io::ErrorKind::WouldBlock => break,
                Err(ref e) if e.kind() == std::io::ErrorKind::TimedOut => break,
                Err(_) => break,
            }
        }
        Esp32Frame { features, vitals }
    }
```

### Q.6 The seed-stream fallback

```rust
/// Original behavior: HTTP GET against the agent's loopback sensor stream.
///
/// Honors the `COG_SENSOR_URL` env var for off-device validation. Defaults
/// to `127.0.0.1:80` (loopback) when unset, matching original behavior.
/// Format: `host:port` (no scheme, no path — path is always
/// `/api/v1/sensor/stream`).
pub fn fetch_from_seed_stream() -> Result<serde_json::Value, String> {
    let target = std::env::var("COG_SENSOR_URL").unwrap_or_else(|_| "127.0.0.1:80".to_string());
    let host = target.split(':').next().unwrap_or("127.0.0.1").to_string();
    let mut conn = TcpStream::connect(&target).map_err(|e| format!("connect {target}: {e}"))?;
    conn.set_read_timeout(Some(Duration::from_secs(5))).ok();
    conn.set_write_timeout(Some(Duration::from_secs(5))).ok();
    write!(
        conn,
        "GET /api/v1/sensor/stream HTTP/1.0\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    )
    .map_err(|e| format!("write: {e}"))?;
    let mut buf = Vec::with_capacity(8192);
    let mut tmp = [0u8; 4096];
    loop {
        match conn.read(&mut tmp) {
            Ok(0) => break,
            Ok(n) => {
                buf.extend_from_slice(&tmp[..n]);
                if buf.len() > 262144 {
                    break;
                }
            }
            Err(e)
                if e.kind() == std::io::ErrorKind::WouldBlock
                    || e.kind() == std::io::ErrorKind::TimedOut =>
            {
                break
            }
            Err(_) if !buf.is_empty() => break,
            Err(e) => return Err(format!("read: {e}")),
        }
    }
    let body = String::from_utf8_lossy(&buf);
    let json_start = body.find('{').ok_or("no JSON")?;
    serde_json::from_str(&body[json_start..]).map_err(|e| format!("parse: {e}"))
}
```

- Reads until EOF, 262144 bytes, or a timeout (`WouldBlock`/`TimedOut` are treated as end of response, which is what removed the `os error 11` failure of issue #2). The JSON body is located by the first `{`.
- The result is passed through unmodified. The agent's response head as captured in issue #2:

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 1061
Connection: close

{"healthy":true,"sample_count":6,"sample_rate_hz":10,"samples":[{"channel":"ch0","normalized":-0.5937...
```

- Whether that stream is real or synthetic is decided by the Seed agent, not by this crate. Statements in this repo: "the agent's (often-synthetic) sensor stream" (health-monitor comment); "`/api/v1/sensor/stream` returns `sensor:"synthetic"` sine-wave feeds per `repos/seed/src/cognitum-agent/src/sensor_config.rs:267`" (issue #3); "The store just can't pass it ... `auto:seed-stream` (synthetic)" (issue #38). The crate's own warning calls it "seed-stream (synthetic) data".

### Q.7 Shape returned for UDP data

```rust
/// Dump UDP-derived features into the same `{"samples": [...]}` shape
/// the agent's `/api/v1/sensor/stream` returns, so existing cog DSP
/// code can consume it unchanged.
fn udp_values_to_json(values: &[f64], sensor_tag: &str) -> serde_json::Value {
    let samples: Vec<serde_json::Value> = values
        .iter()
        .enumerate()
        .map(|(i, v)| {
            serde_json::json!({
                "channel": format!("ch{}", i),
                "value": v,
                "normalized": v,
                "quality": 0,
                "quality_label": "good",
                "sensor": sensor_tag,
                "timestamp_us": 0u64,
            })
        })
        .collect();
    serde_json::json!({
        "healthy": true,
        "sample_count": samples.len(),
        "sample_rate_hz": 10,
        "total_channels": samples.len(),
        "samples": samples,
    })
}
```

So a UDP-sourced result is `{"healthy": true, "sample_count": N, "sample_rate_hz": 10, "total_channels": N, "samples": [{"channel": "ch0", "value": v, "normalized": v, "quality": 0, "quality_label": "good", "sensor": "esp32-udp", "timestamp_us": 0}, ...]}`. `sample_rate_hz` is the constant 10 regardless of the real packet rate, every sample has a distinct `channel` name, and `timestamp_us` is always 0.

`RUVIEW-CAPABILITY-MATRIX.md` says a cog can detect real data "by checking `sensors["samples"][0]["sensor"]` ... the `cog-sensor-sources` crate tags `"esp32-udp"` for ADR-069 packets and `"synthetic"` for fallback / loopback." The crate sets only `"esp32-udp"`; any `"synthetic"` tag comes from the agent's own response.

### Q.8 Tests and tooling

Unit tests in the crate cover: the JSON shape; rejection of non-magic packets; a golden vitals decode (breathing 15.00 bpm, HR 72.0000 bpm, 1 person, score 12.5); zero-breathing decode; short-packet safety; a drain that routes one vitals and one feature packet; an empty drain; and the `--help` manifest parser (single-line and multi-line arrays, scoping to `[console]`, stopping at the end of the array).

`scripts/migrate-cog-to-shared-sources.py` is the tool that moved cogs onto this crate: it adds the path dependency, replaces the body of `fn fetch_sensors()` with `cog_sensor_sources::fetch_sensors()`, and bumps `Cargo.toml` from 1.0.x/1.1.x to 1.2.0. That is why most cogs are at `Cargo.toml` 1.2.0 while `cog.toml` still says 1.0.0.

Source: cognitum-one/cogs crates/cog-sensor-sources/src/lib.rs; crates/cog-sensor-sources/Cargo.toml; scripts/migrate-cog-to-shared-sources.py; docs/adrs/RUVIEW-CAPABILITY-MATRIX.md; cogs issues #2, #3, #11, #37, #38, #58.

## R. Cogs issue tracker

24 issue threads were saved: 15 open, 9 closed. Who is speaking matters when weighing them:

- `ruvnet` is the code owner (`CODEOWNERS`) and authored #60, #62, #64, #65. His statements are maintainer statements.
- `proffesor-for-testing` authored 19 of the 24 issues, also posts the "Fixed in vX" closing comments and published the only GitHub release. Issue #10 describes this as a "QE engagement on this repo". I treat these as project-team QE reports: more than an outside user's claim, but they are test findings and proposals, not always confirmed by the code owner. Several were later corrected by the same author (#11, #37).
- `markt-heximal` (#26, #27) and `sarfaraz-king` (#56) are other reporters. No comment by `ruvnet` appears on any presence-related issue in these threads.

### R.1 All issues

| # | State | Labels | Author | Title | Gist |
|---|---|---|---|---|---|
| 2 | closed | bug, bug-major | proffesor-for-testing | `ruview-densepose`: fetch_sensors() fallback fails with EAGAIN on every tick — cog produces 0 output for 14h+ on v0.10.11.5 | HTTP fallback used `read_to_end`; fixed in v1.2.2 via the shared persistent listener. |
| 3 | closed | bug, bug-minor | proffesor-for-testing | health-monitor: TACHYPNEA/TACHYCARDIA/APNEA/BRADYCARDIA alerts fire while presence_detected:false | Alerts were not gated on presence; fixed in v1.2.4. |
| 10 | open | (none) | proffesor-for-testing | QE foundation rollout — implement test strategy, fix workspace build, ship regression suite (tracking) | Tracking issue: 0 of 90 cogs had tests, workspace did not build (2026-04-30). |
| 11 | open | enhancement | proffesor-for-testing | Production cog ARM binaries are missing --features esp32-udp / esp32-uart — auto mode silently falls back to seed-stream | Published health-monitor could not bind UDP 5006; diagnosis revised twice. |
| 12 | open | bug, bug-minor | proffesor-for-testing | ruview-densepose: keypoints computed every cycle but discarded — store_vector writes empty metadata | Store gets only the 8-dim vector. |
| 13 | open | bug, bug-major | proffesor-for-testing | ruview-densepose: right_wrist and left_knee always emit confidence=0.816 | Constant confidence for two keypoints; also a wrong `source` tag. |
| 14 | open | bug, bug-major | proffesor-for-testing | Sensor cogs starve each other on UDP :5006 at concurrency ≥ 2; unify discriminator field name | One sensor cog per Seed is the safe limit without a fan-out design. |
| 15 | open | bug, bug-minor | proffesor-for-testing | 3 published v1.2.0 cogs emit obviously-wrong values: solar_v == solar_i, breathing_bpm:100, since_confirmation:u64::MAX | Data-quality bugs in energy-harvester, health-monitor, ppe-compliance. |
| 24 | open | bug, bug-major, kind/bug | proffesor-for-testing | Security: residual cargo audit advisories after PR #22 | rsa, rustls-webpki, sqlx, rand, paste, rustls-pemfile advisories in the root workspace. |
| 26 | closed | (none) | markt-heximal | ruview-mcp-brain-mini (:9876) is a hard dependency but not packaged/installed — densepose & occupancy-zones cogs crash-loop | v0 appliance packaging; moved to support#41. |
| 27 | closed | (none) | markt-heximal | /cluster/csi-services lists 6 services 'not running' with no installed units or API to start them | v0 appliance; moved to support#42. |
| 37 | closed | enhancement, product/esp32, product/cogs | proffesor-for-testing | Design: real vitals + presence simultaneously while nodes are in raw-CSI mode | Resolved by setting nodes to `edge_tier 1`. |
| 38 | open | bug, product/cogs | proffesor-for-testing | Store-only deploy of presence-field + Health Monitor can't reach the real presence+vitals loop (calibration UI, HM source, restart race) | Three blockers to a no-SSH deployment. |
| 41 | closed | bug, bug-major, product/cogs | proffesor-for-testing | health-monitor: noisy breathing rate + false TACHYPNEA — add vitals smoothing & sustained alert gating | Median(5) + 3-cycle gates added. |
| 44 | open | bug, bug-major, product/cogs | proffesor-for-testing | Health Monitor: no sensor-stale / signal-lost state — a dead sensor is indistinguishable from a calm patient | No report on a gap; synthetic fallback looks normal. |
| 45 | open | bug, bug-minor, product/cogs | proffesor-for-testing | Health Monitor: alarm-quality follow-ups (BRADYPNEA, unify gates, presence-flicker, status flapping, latency) | Follow-ups to #41. |
| 46 | open | bug, bug-major, product/cogs, layer/compute | proffesor-for-testing | sparse-llm in catalog but appliance binary 404s — install fails for all users | Catalog entry without a published binary (v0). |
| 56 | closed | (none) | sarfaraz-king | How to solve this big | No content ("How to solve this bug / Hello give some help"); closed within seconds. |
| 58 | open | bug, bug-major, product/cogs | proffesor-for-testing | health-monitor serves fabricated 'normal' vitals when its CSI bind fails, and never retries | Bind collision leads to weeks of synthetic "normal" output. |
| 60 | closed | (none) | ruvnet | Console isolation limits are declared by all 109 cogs and enforced by nothing | Led to `cog-runner`. |
| 62 | closed | (none) | ruvnet | 106 cogs advertise --help in allowed_commands and never implement it — invoking it hangs until killed | Fixed with the shared `handle_help`. |
| 64 | open | (none) | ruvnet | Release registry cannot be populated: 8 required contract fields are declared by no cog | Governance fields missing; `[contract]` block proposed. |
| 65 | open | (none) | ruvnet | cog.toml and Cargo.toml versions disagree for 85 of 109 cogs — cog.toml is the stale one | Store shows stale versions; publish refuses on mismatch. |
| 75 | open | (none) | proffesor-for-testing | [Epic #291] Fail-honest sensor source and calibration lifecycle contract | Foundation merged (#77); alerts/storage disabled until sources can be verified. |

Source: cognitum-one/cogs issues #2 to #75 (saved threads).

### R.2 Issue #2: ruview-densepose produced no output (closed)

- Symptom (reporter, Seeds on image v0.10.11.5, cog registry version 0.5.0): `read: Resource temporarily unavailable (os error 11)` on every tick; `output: 0, errors: 10` in the logs endpoint after 14 hours, while `/api/v1/sensor/stream` itself was healthy and another cog (`adversarial`) read it fine.
- Root cause (reporter's hypothesis, three candidates; "Most likely #2"): the cog's raw-TCP HTTP client used `read_to_end` and depended on the server closing the connection; a 5-second `SO_RCVTIMEO` surfaces as `EAGAIN`. The UDP primary path listened on port 5005 while ESP32 data arrived on 5006.
- Also noted: "the cog also leaks 1 zombie process per install/uninstall cycle because the agent doesn't reap (cognitum-one/seed#17)"; ESP32-S3 on v0.6.1 "in both `--edge-tier 0` and `--edge-tier 1` modes — neither caused the cog to produce output".
- Resolution (closing comment by proffesor-for-testing): "**Fixed in v1.2.2.** `fetch_sensors()` now delegates to `cog_sensor_sources::fetch_sensors_persistent()` ... Commit b811d9f." The comment recommends "a quick on-seed log check" since the fix was verified by code reading.
- Status in source: confirmed; the shared reader also treats timeouts as end of body.

### R.3 Issue #11: published binaries could not read the ESP32 (open)

This thread changes its own conclusion twice; read all three stages.

1. Original report (2026-05-04): the published `cog-health-monitor v1.2.0` at `gs://cognitum-apps/cogs/arm/` was "cross-compiled **without** `--features esp32-udp`". Evidence: `strings` on the deployed binary (sha256 `b370fef6...`, 396368 bytes) contained `--source esp32-udp not enabled in this build (rebuild with --features esp32-udp)`. "The whole ADR-091 ESP32-CSI path is dark in production." A local rebuild with the features, copied onto the Seed, was seen binding the port: `UNCONN 0  0  0.0.0.0:5006  0.0.0.0:*  users:(("cog-health-moni",pid=8408,fd=3))`. With two ESP32-S3 nodes on RuView v0.6.3-esp32 sending to `192.168.1.95:5006`, outputs changed from the synthetic signature (`breathing_bpm` in `{50.0, 100.0, 150.0, 200.0}`) to fractional values.
2. Narrowing (2026-05-05, same author): after testing 103 registry cogs, "The 'rebuild with esp32-udp/-uart' framing was a misdiagnosis — `cog_sensor_sources::fetch_sensors()` (the shared crate) is the actual UDP path, and it's compiled in." "The published v1.2.0 binaries already do UDP probe correctly when nothing else owns `:5006`." The real split was migrated vs unmigrated cogs: 91 of 105 used the shared crate; `health-monitor` and `ppe-compliance` did not. "20 of 91 migrated cogs surface a real-CSI discriminator."
3. Re-confirmation on a v0 appliance (2026-06-19, same author): health-monitor with `COG_CSI_BIND=127.0.0.1:51220` "never binds `51220` (the UDP path is compiled out → no `esp32-udp` feature)" and loops on `connect(127.0.0.1:80)` refused. V0-side mitigation: the gateway now serves `GET /api/v1/sensor/stream` and `POST /api/v1/store/search` and injects `COG_SENSOR_URL=127.0.0.1:9000`.

Secondary finding: the "latest" object and the `v1.2.0` object were different binaries.

Workaround used by the reporter: build locally with the features and `sudo cp` the binary into `/var/lib/cognitum/apps/health-monitor/`, then `POST /api/v1/apps/health-monitor/start`.

Status in source at this commit: `health-monitor` and `ruview-densepose` have `default = ["esp32-udp"]`, and health-monitor's auto mode uses the always-compiled shared listener and honours `COG_CSI_BIND`. No build script passes `--features`, so `esp32-uart` is never included. The proposed post-build assertion (binary must contain `0.0.0.0:5006` and must not contain `not enabled in this build`) is not in the workflows; note that at this commit the uart stub string would still be present in a default build (Analysis). The issue is still open; whether the binary a given Seed installs was built from fixed source cannot be determined here.

Cross-reference in issue #38 (same author): "confirmed on hardware the binary *does* have `esp32-udp` (forcing `--source esp32-udp=:5106` yields real data), so for health-monitor the live cause is the `auto`-probe binding `:5006` and losing to presence-field ..., not a missing feature flag."

### R.4 Issue #14: sensor cogs starve each other on UDP 5006 (open)

- Finding F13 (reporter): "Even with no bridge running, two simultaneously-installed sensor cogs starve each other to mostly-synthetic outputs. Safe deployment is **1 sensor cog per seed** without an architectural change." Measurement: "4-cog concurrent install on a clean seed — counts dropped from isolated-baseline `32` to `16/16/6` (one starved entirely)"; "2-cog concurrent install — both cogs degraded, mix of `16/6` per cycle"; "Reproduced 3×".
- Root cause (reporter): "`cog_sensor_sources::fetch_sensors()` binds `0.0.0.0:5006` for up to 2 s per cycle, so any two cogs probing at the default 10 s interval will overlap roughly 60 % of the time and at most one wins the bind."
- Proposed designs: (A) an `/api/v1/sensor/inject` endpoint, (B) an `/api/v1/store/recent` endpoint with the agent owning 5006, (C) in-agent fan-out. Later threads (#38) say seed ADR-104 phase 2 (relay as single binder with per-cog loopback fan-out) is the chosen direction.
- Finding F19: 14 different output field names indicate "how many CSI features did I get" (for example `total_zones` in occupancy-zones, `raw_features` in ruview-densepose); a uniform `sensor_features` field was proposed. Not implemented at this commit.
- Status in source: the shared `fetch_sensors()` is unchanged (still a per-call bind). `COG_CSI_BIND` exists so that a relay can give each cog its own port. No maintainer comment.

### R.5 Issue #37: presence and real vitals at the same time (closed)

- Original premise (reporter): a node can serve either presence-field (raw CSI at `edge_tier 0`) or on-device vitals (`edge_tier 2`), not both; with nodes in raw mode the relay to `127.0.0.1:5106` is empty and health-monitor shows synthetic vitals. Three options were proposed (firmware dual-emit, cog-side vitals from CSI, split node roles).
- Correction (same author, after reading RuView firmware `esp32-csi-node` at `v0.8.1-esp32` and testing): "**The core assumption in this issue is wrong**". "Raw CSI (`0xC5110001`) is sent **unconditionally** in the CSI callback"; "`edge_tier 0` → 'raw passthrough (no DSP task)' — **no vitals at all** (this is the actual root cause of HM going synthetic)"; "`edge_tier ≥1` → raw CSI **plus** CSI-derived vitals/feature, to the same UDP target." "On-device HR/breathing come from a biquad bandpass on CSI phase (`edge_processing.c`, breathing 0.1–0.5 Hz / HR 0.8–2.0 Hz), independent of any MR60 sensor."
- Hardware evidence (same author; ESP32-S3-N16R8 on `v0.8.1-esp32`, one Seed at 192.168.1.15, cogs run by hand):

| `edge_tier` | presence (`:5006`) | relay to `:5106` | HM source |
|---|---|---|---|
| **0** | `present: true` ✅ | **NONE** | synthetic (no vitals arrive) — *reproduces this bug* |
| **1** | `present: true` ✅ | **`{vitals:9, feature:9}` over 18s (~1 Hz)** ✅ | **`"source":"esp32-udp"` (real)** ✅ |

- Also recorded: with firmware v0.8.1 the node's CSI yield "jumped **`len=128` / 9–10 pps → `len=384` / 43–47 pps**" (the "#1000 fix"); a stale target IP in the node config caused "permanent `sendto ENOMEM`" until repointed.
- Caveat stated by the reporter: "**Not validated:** CSI-derived HR was noisy on a single uncalibrated node (swung 37→112 bpm). Accuracy vs the on-device path is still a gate before medical use."
- Resolution: closed 2026-06-19 on "Option A′: just set the presence nodes to `edge_tier 1` (NVS config) — no firmware change ... no cog change."
- Analysis: in that test health-monitor ran with `--source esp32-udp=...:5106`. In the code, the explicit `esp32-udp=` source decodes only feature packets and runs the cog's zero-crossing DSP; only `auto` uses the device vitals packet. The sample in the issue (`"heart_rate_bpm":75.0,"breathing_bpm":75.0`) is therefore a feature-DSP result, not the device's vitals estimate.

### R.6 Issue #38: store-only deployment of presence-field + Health Monitor fails (open)

Reporter's summary: "The presence + real-vitals loop (presence-field + Health Monitor) **cannot be brought up through the cog store alone** — it requires out-of-band SSH steps." Bench: ESP32-S3 at `edge_tier 1`, Seed `b9a065a9` at 192.168.1.15, store-installed `presence-field` v0.1.0 and `health-monitor` v1.2.2.

Three gaps:

1. Calibration is unreachable. "`cog.toml`: `[console] allowed_commands = ["--help"]`, `max_runtime_secs = 10`. Calibration is `cog-presence-field --calibrate <secs>` (~120s, must leave room) — unreachable from the store." Without a baseline the cog exits ("seen as defunct procs"): "Store install → Start → immediate exit."
2. Health Monitor serves synthetic data. "Manifest config exposes only `--interval`. Store start = `args:[]` → HM `source` resolves to `auto:seed-stream` (synthetic), e.g. `{"heart_rate_bpm":100.0,"source":"auto:seed-stream"}`." The relay itself carried real packets (`{vitals:20, feature:20}` per 10 s); "Forcing `--source esp32-udp=0.0.0.0:5106` (manual) yields `source:"esp32-udp"` with real HR/breathing."
3. Racy restart. "`presence-field` restart: `FATAL: cannot bind 0.0.0.0:5006: Address already in use (os error 98)`. Same root cause as the 'port already taken' seen restarting Health Monitor on :5106."

Reporter's note: "presence-field itself works correctly once calibrated ... The gaps are in the **store/agent deployment surface**, not the sensing."

Proposed solution (reporter comment): seed ADR-104 "Seed cog data-source selector — liveness-gated, defaults synthetic" (then "pending review, not yet merged"), P1 = a Data source dropdown injecting `COGNITUM_CSI_SOURCE`, P2 = relay fan-out; "Calibration (gap #1): related but tracked as a separate work item here — not folded into ADR-104."

Status in source at this commit: gap 1 unchanged (console still `["--help"]`, 10 s; calibration still CLI only; the missing-baseline error is now a typed `calibration_required` JSON with exit code 5). Gap 2: the manifest still exposes only `--interval`; health-monitor now honours `COG_CSI_BIND` in auto mode, and both manifests carry `csi_packet_types` for the relay. Gap 3 is a seed-agent matter (seed#181, seed#281 per #58). No maintainer comment; issue open.

Workaround implied by the thread: SSH to the Seed, run `cog-presence-field --calibrate 120` by hand with the room empty, and start health-monitor by hand with an explicit `--source`.

### R.7 Issues #3, #41, #44, #45: health-monitor alert quality

- #3 (closed). Symptom: 20 samples in 3 min 20 s on an empty room, 10 `TACHYPNEA` alerts, all with `presence_detected:false`, on a Seed at v0.20.1 with health-monitor v1.0.0 reading synthetic data. Root cause (reporter): `is_present` was computed "but never consulted in the alert branch". Reporter rated impact "HIGH" although labelled bug-minor. Closing comment: "**Fixed in v1.2.4.** `is_present` now gates the entire vitals-alarm branch ... Commits b946801 + 76f587d + 2edef2e."
- #41 (closed). Symptom (from "a user"): on the `esp32-vitals` path breathing rate swings "~19 → 33 bpm within a minute on a resting subject" and single-cycle TACHYPNEA fires. Fix: median window and 3-cycle sustained gates (v1.2.4).
- #44 (open). "When the ESP32 feed gaps, the cog **skips the cycle and emits no report** — the dashboard simply freezes on the last reading with no staleness marker." and "After the ESP32 gap tolerance, the cog silently falls back to the synthetic seed-stream and keeps emitting `overall_status:"normal"` with plausible bpm." Requested: a `sensor_state: live | stale | lost` field. Not implemented; the "normal" part is superseded by the `unverified` status.
- #45 (open). Remaining items: no BRADYPNEA band (5 to 8 bpm reads normal), APNEA computed before smoothing while the other gates run after, a 1 to 2 cycle presence flicker resets streaks, `overall_status` flaps, and "worst-case high-rate alert latency is ~5 cycles ... ≈ 50-60 s at `--interval 10`".

### R.8 Issue #58: fabricated "normal" vitals when the CSI bind fails (open)

- Symptom (reporter, health-monitor v1.2.4, sha `6f98996f…`, "current live registry", bench Seed):

```
[cog-health-monitor] WARNING: cannot bind 0.0.0.0:5006
  (bind 0.0.0.0:5006: Address already in use (os error 98));
  another CSI cog likely holds it — serving synthetic until it frees

{"breathing_bpm":50.0,"heart_rate_bpm":100.0,"presence_detected":false,
 "apnea_detected":false,"overall_status":"normal","alerts":[],
 "source":"auto:seed-stream"}
```

- Impact (reporter): "A user submitted a report where this behaviour masked a configuration problem for weeks. The cog reported `"overall_status":"normal"` with a 100 bpm heart rate the entire time. The only indication anything was wrong was one line in `errors[]` and a `source` string buried in the JSON output."
- Root causes listed by the reporter: (1) "Latched failure" (listener bound once, `None` on error, no retry); (2) the warning prints the hard-coded `0.0.0.0:5006` rather than the address from `csi_bind_addr()`; (3) "No degraded signal in the payload."
- Seed-side cause of the collision: "cognitum-one/seed#281. Verified end-to-end on bench hardware — after a cog restart the same build reports real vitals (`auto:esp32-vitals`)."
- Workaround: restart the cog once the port is free (reporter); check the `source` field.
- Status in source: item 3 is addressed by `evidence_state` / `overall_status: "unverified"` (#75); items 1 and 2 are unchanged. The work item "Apply the same review to the other cogs consuming `cog-sensor-sources` (`presence-field`, `ruview-densepose`, and the health-train cogs)" is not visibly done: the generic `fetch_sensors()` fallback is still silent. No maintainer comment.

### R.9 Issue #75: fail-honest source and calibration lifecycle (open)

Body: "Unify source-reader lifecycle semantics so started means alive and consuming, missing baselines return calibration_required, and physiological/normal outputs are suppressed or explicitly unverified for stale, synthetic, undersized, or unverifiable windows." Parent: `cognitum-one/v0-appliance#291`.

Comment (proffesor-for-testing, 2026-08-03): "Fail-closed honesty foundation merged in #77 (`6c351d643fb4af6eb812a94a82d7218564750e46`)." Implemented: exact source tags, "current direct ESP32 inputs are `transport_observed`, never authenticated `verified`"; "synthetic/transport-only reports cannot claim `normal`, emit apnea/drop/alerts, or write the physiological store"; all clinical state resets on non-verified input; "presence baseline failures are typed `calibration_required` with missing/unreadable/invalid/empty reasons". Still required "before alerts/storage can be enabled or a cog release published": "authenticated SourceObservation propagation, launcher/UI readiness semantics, ARM package/install and Seed/V0 runtime checks". "Current intentional behavior is fail-closed: no source reaches `verified`."

This matches the source at this commit (P.1, P.2).

### R.10 Issues #12, #13, #15: ruview-densepose and data-quality bugs (open)

- #12: on Seed `c247b61d` (agent v0.21.11) about 742k vectors were collected in 24 h, none with pose metadata; `POST /api/v1/store/query` returns `{"id":2649516150355244704, "distance":0.0157, "metadata":[]}`. Proposed fix adds a `metadata` array of `{field_id, value}` pairs to the ingest payload. Not implemented.
- #13: per-keypoint statistics over 20 cycles show `right_wrist` and `left_knee` at 0.816 with standard deviation 0.000. Not fixed.
- #15: `health-monitor` `breathing_bpm: 100`; `ppe-compliance` `since_confirmation_secs: 9223372036854775807`; `energy-harvester` identical voltage and current. At this commit ppe-compliance emits `since_ppe.min(u64::MAX / 2)`, i.e. still a huge sentinel (4611686018427387903) when never confirmed.

### R.11 Issues #60, #62, #64, #65 (maintainer-authored)

Covered in L.4 (#60, #62) and M.8 (#64, #65). Additional point from #64 relevant to sensing cogs: the static audit lists `health-monitor` ("network_listen, loopback_connect, network_other, fs_read, env_access"), `presence-field` ("network_listen, network_other, network_dynamic_addr, fs_write, ...") and `ruview-densepose` among cogs whose behaviour contradicts a derived `single-tenant-device` classification, and proposes classing 99 cogs as "loopback-only" egress.

### R.12 Issues #10, #24, #26, #27, #46, #56

- #10 (open, tracking): at 2026-04-30 "0 of 90 cogs with any test", workspace failed `cargo check --workspace` on a missing `./migrations` directory. ADR-019 later reports "107/107" cross-compiled and "597/0" tests; at this commit the `migrations/` directory exists and several cogs have unit tests.
- #24 (open): `cargo audit` advisories in the root workspace dependencies (not the cog crates specifically).
- #26, #27 (closed, moved to `cognitum-one/support` #41 and #42): v0 appliance problems. They name v0-only components: `ruview-mcp-brain-mini` on port 9876, `COGNITUM_CSI_EVENTS_URL=http://127.0.0.1:9000/api/v1/v0/system/csi-events`, systemd units `cognitum-csi-capture`, `cognitum-csi-fanout`, `cog-rvcsi-pi`. None of these appear in the cog sources in this repository.
- #46 (open): `sparse-llm` listed in "the public 89-cog catalog" but its binaries 404 at `https://storage.googleapis.com/cognitum-apps/cogs/arm64/cog-sparse-llm-aarch64` and `.../cogs/arm/cog-sparse-llm-arm`. There is no `sparse-llm` directory under `src/cogs/` at this commit (the sparse-LLM code lives in `cognitive-pipeline`).
- #56 (closed): no content.

Source for R.2 to R.12: cognitum-one/cogs issues as numbered; status checks against src/cogs at commit 8970f99.

## S. Practical notes for presence detection with cogs

Each note is derived from the sources cited; "Analysis" marks my own reading of code.

1. The only cog designed for room presence from WiFi CSI is `presence-field`, and its ADR still marks it "Proposed (WIP — still-person detection pending)". Source: docs/adrs/ADR-151-presence-field.md.
2. presence-field needs raw CSI packets (`0xC5110001`) on UDP, identified per node by byte 4, with 64 subcarriers of int8 I/Q starting at byte 20. Feature or vitals packets alone do not drive it. Source: src/cogs/presence-field/src/main.rs lines 26-30, 206-220.
3. presence-field will not start without a baseline: it exits with code 5 and `{"error":"calibration_required",...}`. Calibration is `--calibrate <secs>` with the room empty, is not reachable from the store or console, and so currently requires shell access to the Seed. Source: src/cogs/presence-field/src/main.rs lines 230-246, 310-363; issue #38.
4. An occupied room during calibration silently degrades detection; the cog only logs a warning if it sees a respiration-band peak. Through-wall motion elsewhere can also contaminate the baseline. Source: src/cogs/presence-field/src/main.rs lines 328-344.
5. The default threshold `4.0` was reported too high on a real Seed for a seated person ("~1.2-1.9×"); the manifest says the value "is tunable per site" (`thresh`, range 1.0 to 100.0), and `quorum` (default 1) can require several nodes. Source: ADR-151 Limitations; src/cogs/presence-field/cog.toml.
6. `presence_detected` latches for `hold` seconds (default 5) after the last detection; `breathing_advisory` never affects it. Source: src/cogs/presence-field/src/main.rs lines 459-468.
7. presence-field publishes its result three ways: stdout JSON (read through the agent's logs endpoint), `/tmp/cognitum-presence.json`, and a store vector `[present, min(score/100,1), 0...]`. It has no HTTP endpoint. Source: src/cogs/presence-field/src/main.rs lines 248-265, 473-502.
8. Only one process can own UDP 5006. Running presence-field together with any other sensor cog requires either the firmware's csi-relay (setting `COG_CSI_BIND` per cog) or presence-field's built-in relay to `127.0.0.1:5106`. Without that, the reporter's guidance is "1 sensor cog per seed". Source: issue #14; src/cogs/presence-field/src/main.rs lines 272-278, 295-300.
9. ESP32 node tier matters: at `edge_tier 0` a node sends only raw CSI (enough for presence-field, nothing for vitals or the generic cogs); at `edge_tier 1` it sends raw CSI plus vitals and feature packets at about 1 Hz each. Firmware v0.8.1-esp32 raised CSI yield to 43 to 47 packets per second on the tested node. Source: issue #37 (reporter's firmware investigation and bench table).
10. Each ESP32 must target the Seed's IP on port 5006; a stale target IP produced "permanent `sendto ENOMEM`" on the node. Source: issue #37.
11. health-monitor can report presence without presence-field: in `auto` mode it uses the device's presence flag from the vitals packet (`0xC5110002`, flags bit 0). If presence-field is running it overrides that with the presence file when the file is at most 8 s old. Source: src/cogs/health-monitor/src/main.rs lines 504-518, 715-744, 796-799.
12. At this commit health-monitor never raises alerts, never reports `normal`, and never writes to the store, whatever the source; `overall_status` is always `unverified`. Use `presence_detected`, the bpm fields and `source`/`evidence_state` only. Source: src/cogs/health-monitor/src/main.rs lines 228-238, 847-884; issue #75.
13. Always check the `source` field. `auto:seed-stream` or `seed-stream` means the numbers are not from an ESP32. A flat `heart_rate_bpm: 100.0` / `breathing_bpm: 50.0` with integer-multiple values is the synthetic signature. Source: issues #11, #38, #58.
14. A store-installed health-monitor has been observed serving synthetic data because the store passes no `--source` and the bind lost to another cog; a failed bind is not retried for the vitals path until the cog is restarted. Source: issues #38, #58; src/cogs/health-monitor/src/main.rs lines 630-642.
15. The generic occupancy cogs (`hvac-presence`, `meeting-room`, `occupancy-zones`, `lighting-zones`, `dwell-heatmap`, `loitering`, and the retail cogs built the same way) decide presence with a hard-coded variance threshold of 10.0 that is not configurable. Analysis: with ESP32 feature values clamped to `[-1, 1]` that threshold is unreachable, and the per-channel cogs see one value per channel (variance 0). I found no test or issue showing any of them detecting a real person. Source: src/cogs/hvac-presence/src/main.rs line 226; meeting-room line 224; occupancy-zones line 177; lighting-zones line 204; dwell-heatmap line 232; loitering line 155; crates/cog-sensor-sources/src/lib.rs lines 120-158, 333-356.
16. Cogs built on `fetch_sensors()` fall back to the agent's sensor stream without logging when no ESP32 feature packets arrive (wrong tier, port busy, node offline), and most do not report which source they used. Source: crates/cog-sensor-sources/src/lib.rs lines 111-116.
17. `intrusion` is scale-free (z-scores) but learns its baseline during the first `--arm-after` seconds (default 60) after every start and does not persist it, so the space must be empty at each start; its `--detection-threshold` and `--trigger-count` settings are ignored. Source: src/cogs/intrusion/src/main.rs lines 60-73, 191-204.
18. Console `--once` runs are of little diagnostic value for stateful cogs: one cycle cannot complete a 3-cycle debounce or a learning window, and presence-field has no `--once`. Source: src/cogs/hvac-presence/src/main.rs; src/cogs/intrusion/src/main.rs; src/cogs/presence-field/cog.toml.
19. Cog versions shown in the store may be stale (`cog.toml`) relative to the binary (`Cargo.toml`); `<binary> --help` prints the compiled-in version. Source: issue #65; crates/cog-sensor-sources/src/lib.rs lines 539-564.
20. The agent applied a cap of 3 active cogs at the time the cognitive-pipeline README was written. Source: src/cogs/cognitive-pipeline/README.md line 178.
21. Stored vectors carry no metadata and most cogs write with the same leading id `0`, so vectors from different cogs are not distinguishable by tag in the store. Source: issue #12; script scan of `"vectors": [[N,` across src/cogs.
22. Restarting a UDP-binding cog can fail with `Address already in use` until the old process is gone; presence-field exits with code 2 in that case. Source: issue #38; src/cogs/presence-field/src/main.rs lines 302-305.

## T. Contradictions

T.1 Number of cogs. README: "105+"; CLAUDE.md: "90+" and "90 self-contained cog applications"; ADR-001: "90 cogs as of 2026-04-29"; ADR-017/018: "105"; ADR-019: "107"; ADR-020: "108"; issues #60/#62/#64/#65 and the crate comments: "109"; issue #46: "public 89-cog catalog"; issue #11: "103 cogs in the registry". The clone has 108 directories under `src/cogs/`. `cog-sensor-sources/src/lib.rs` says "107 of 109 cogs list `--help`"; at this commit 106 of 108 do.

T.2 Toolchain. `rust-toolchain.toml` pins 1.97.1; CLAUDE.md says "MSRV 1.75"; `Dockerfile.cog-batch` uses `rust:1.85-slim`; per-cog Dockerfiles use `rust:latest`.

T.3 Production publishing. README and CLAUDE.md say `publish-cog.yml` "publishes immutable production objects after the `cogs-production` environment gate" and is "the production publication surface". The workflow has no production environment or upload step and always ends with "production Cog publication is frozen until a separately ratified Ed25519 signing authority is implemented" (exit 1). README also says `build-all-cogs.yml` uploads on "`publish=true` / a `cogs-v*` tag"; the workflow has only a `workflow_dispatch` trigger and its `publish=true` path "fails closed under ADR-155". ADR-020 still describes uploads to `gs://cognitum-apps/cogs/{arm,arm64}/`.

T.4 CLAUDE.md describes "Rust workspace with 90+ self-contained WASM/Rust cog applications" and a "Cargo workspace". The root `Cargo.toml` is a single package, the cogs are separate crates outside it, and ADR-001 says "Cogs are Rust-only in v1 — WASM cogs deferred."

T.5 Packet magic for "vitals". Issue #37's body and (per that issue) ADR-151 call `0xC5110003` "on-device vitals"; the firmware table in the same issue, and the code, say `0xC5110002` is vitals and `0xC5110003` is the feature vector.

T.6 health-monitor 1.2.4 means two different behaviours. The published v1.2.4 observed on 2026-07-27 (issue #58) emitted `"overall_status":"normal"` on synthetic data and had no `evidence_state` field. The source at this commit is still version 1.2.4 but can never emit `normal` and adds `evidence_state`/`evidence_reason` (merged 2026-08-03 per issue #75). The version number alone does not identify the behaviour.

T.7 ADR-151 vs presence-field code. (a) Relay default: ADR `--relay 127.0.0.1:5007`; code `127.0.0.1:5106`. (b) ADR `--calibrate` with no argument; code requires `--calibrate <secs>`. (c) ADR `--window <ms>`; code treats `--window` as a frame count (default 20). (d) ADR output fields `presence_score`, `node_count`, `thresh`, `source`; code emits `score`, `nodes`, `threshold`, `method`, plus `nodes_over_thresh`, `quorum`, `per_node_ratio`, `breathing_*`, `timestamp`. (e) ADR omits `--quorum`, `--breath-secs`, `--breath-snr`, `--breath-stable`. (f) Still-person detection: ADR says "not solved yet" (seated person 1.2 to 1.9x, 14/14 reads false); the source header says "Verified: still person ≈10×" and a comment says "a still person reads 10-68x the empty floor on every node"; `Cargo.toml` says "Detects a still person where single-node phase-variance cannot." (g) ADR says the breathing-band detector is "the remaining work"; the code implements one but makes it advisory only.

T.8 How CSI reaches a cog. `RUVIEW-CAPABILITY-MATRIX.md` shows the Seed agent listening on UDP 5006 and re-packing into `/api/v1/sensor/stream`. In `cog-sensor-sources` the cog itself binds UDP 5006, and the agent's stream is the fallback, described in code and issues as synthetic. The matrix also says the crate tags fallback data `"synthetic"`; it does not.

T.9 aarch64 binary name: `-aarch64` (README, `cog-targets.py`, `build-all-arm64.sh`) vs `cog-anomaly-detect-arm64` in `release-policy.json`.

T.10 `hardware_requirements` (plural, ADR-017 and cognitive-pipeline README) vs `hardware_requirement` (singular, all manifests, CI and scripts).

T.11 Manifest settings that the binary ignores: `intrusion` (`--detection-threshold`, `--trigger-count`), `anomaly-detect` (`--cusum-threshold`, `--cusum-drift`), `vital-trend` (six flags). The values are hard-coded in the source.

T.12 `intrusion` header claims "Supports scheduled arming and multi-zone monitoring via multiple ESP32 nodes"; the code has neither (one timer-based learning phase, one aggregate signal).

T.13 ADR-002 says `fall-detect` "runs at 5 Hz"; the default and minimum interval is 1 second.

T.14 ADR-016 and the capability matrix say `parking-occupancy` "refuses to run without ESP32 CSI input"; the code processes whatever `fetch_sensors()` returns, including the seed-stream fallback.

T.15 health-monitor header says auto mode does an "~800ms probe"; the probe constant is 2000 ms and the main path is a persistent listener. The header also says `esp32-udp` needs "Build with --features esp32-udp" although it is now a default feature.

T.16 Issue #58 says the cog "never retries the bind". Analysis: when the persistent listener is missing, the code path `fetch_batch(Source::Auto)` attempts a fresh 2-second UDP window on every cycle; what is never retried is the persistent listener (and with it the vitals-packet path). The log message "serving synthetic until it frees" is therefore partly true for feature packets and false for vitals.

T.17 `health-monitor` declares `csi_packet_types = ["vitals"]` ("consumes only the ESP32 vitals packet") but its code also consumes feature packets when no vitals packet is present.

T.18 `occupancy-zones` header: "Counts people per zone ... variance exceeds a calibrated threshold." The code counts occupied zones, not people, against the constant 10.0, with no calibration.

T.19 ADR-001 says every cog "Supports `--once` and `--interval N`" and that optional RuView use is declared as a `ruview` Cargo feature. presence-field has no `--once`; no cog declares a `ruview` feature (ADR-002 explains it is a runtime flag).

T.20 Issue #11's diagnosis: "missing `--features esp32-udp`" (2026-05-04), then "a misdiagnosis" (2026-05-05), then "exactly this issue" again on a v0 appliance (2026-06-19), while issue #38 (same day) says the Seed binary "does have `esp32-udp`".

T.21 `ruview-densepose`: the struct comment says `source` is `"sensor_api" or "udp_csi"`; actual values are `auto:esp32-udp`, `auto:seed-stream`, `sensor_api`, `esp32-uart`, `esp32-udp`. Its `--source seed-stream` path calls the UDP-first persistent fetch rather than the HTTP stream only.

T.22 ADR index categories ("agriculture" for frost-warning and beehive-monitor) vs manifests (`building` for both; no `agriculture` category exists).

T.23 Tailscale version: ADR-018 "pinned to **1.98.1**"; `cog.toml [upstream]` 1.98.8; `src/main.rs` constant "1.78.1" (ADR-020 calls it "an unused placeholder"). The tailscale README still says "Draft, MVP scaffold complete, not yet cross-compiled or published" and refers to `Dockerfile.armhf`, which does not exist in the cog directory (there is a `Dockerfile`).

T.24 Issue #37 describes the relay-fed health-monitor output as "real vitals"; with `--source esp32-udp=` the code never reads the device vitals packet and derives rates from feature packets (see R.5 analysis).

T.25 `.gitignore` lists `integrate-cogs.js` and `integrate-cogs-appliance.js`, yet both are present under `.claude/workflows/` in the clone.

## U. Gaps / not found

Not found in `cognitum-one/cogs`, its saved issues or its release:

1. Which cogs and which versions a Seed on firmware 0.22.5 can install, or has pre-installed. The catalog (`app-registry.json`) is in `cognitum-one/seed`. The only tie to 0.22.5 is ADR-018: the tailscale cog was "Proposed for v0.22.5".
2. Whether firmware 0.22.5 contains `cognitum-csi-relay` / the seed ADR-104 data-source selector, which loopback ports it assigns, and whether it sets `COG_CSI_BIND` or `COGNITUM_CSI_SOURCE` for cogs.
3. Documentation of `GET /api/v1/apps`, `/api/v1/apps/installed`, `/api/v1/apps/available`, `/api/v1/apps/<id>/stop`, `/api/v1/apps/<id>/data-source`, `/api/v1/apps/<id>/config`: none of these strings occurs in the repo. Request/response schemas for `install`, `start`, `logs` and `DELETE` are not specified beyond the examples in N.1.
4. A device-local store page (`/store` on the Seed) and `http://<appliance>:9000/cogs`: not mentioned.
5. Any supported, documented way to sideload a self-built cog; SSH access details for a Seed.
6. Whether the Seed agent enforces `[console]` limits at runtime, its restart/backoff policy, resource limits, the user a cog runs as, and log file locations/rotation.
7. Whether the Seed verifies a cog binary's sha256 or signature at install (only `[[assets]]` sha256 verification is stated).
8. The format and content of the agent's `/api/v1/sensor/stream` beyond the 200-byte head in issue #2, and under what conditions it is real rather than synthetic.
9. The ADRs these cogs depend on but which live elsewhere: seed ADR-069 (feature packet), ADR-090, ADR-091 (sensor sources), ADR-095 (cogs as API providers), ADR-100, ADR-104; RuView ADR-018/039/063; v0-appliance ADR-253/255/256. The 12-byte header of the feature packet (bytes 4 to 16) and bytes 5 to 19 of the raw CSI packet are not described here.
10. READMEs for the presence cogs: only `cloud-inference`, `cognitive-pipeline` and `tailscale` have one. Everything about the other 105 cogs comes from manifests, source and ADRs.
11. Any accuracy figures, test data or hardware validation for `hvac-presence`, `occupancy-zones`, `meeting-room`, `lighting-zones`, `loitering`, `dwell-heatmap`, `person-matching` or `intrusion`. ADR-019's "101/107 functional" means install/start/emit-JSON/stop on a v0 cluster, not detection accuracy.
12. How `ui-templates/*.html` are served, whether the Seed ships them, and whether they show live cog data.
13. How presence-field should be calibrated in a store-only deployment (issue #38 is open with no resolution), and any drift re-calibration mechanism.
14. Recommended ESP32 node count, placement or spacing for presence-field. The only data points are "≥2 CSI nodes" (ADR-151), a 3-node bench and a 3-node design-partner unit.
15. Behaviour of sources I summarised rather than read line by line (P.14 table, and all cogs marked "no" in the catalog). Statements there are limited to header comments, constants and output struct fields.
16. I did not verify by building or running: every "Analysis" note (in particular the unreachable 10.0 threshold in P.0) is a code-reading inference.
17. The `ruvnet/RuView` repository itself was out of scope for this part; firmware statements here are only what the cogs issues say about it.

---

# Part 4 — Organization profile and other public repositories

## V. `cognitum-one/.github` and the rest of the organization

### V.1 Organization profile README (verbatim)

Source: `cognitum-one/.github` `profile/README.md` (commit `b144282`).

```markdown
<div align="center">

# Cognitum

### AI agent infrastructure platform.

**Deploy intelligent agents on the Seed hardware device, integrate via MCP protocol, and build with Rust, Node.js, and Python SDKs.**

[Website](https://cognitum.one) · [Pre-order Seed](https://cognitum.one/order) · [Support](https://github.com/cognitum-one/support) · [Releases](https://github.com/cognitum-one/support/releases)

[![Twitter](https://img.shields.io/badge/Twitter-%40Cognitum-1DA1F2)](https://twitter.com/Cognitum)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cognitum-0A66C2)](https://linkedin.com/company/cognitum)

---

</div>

## What is Cognitum?

Cognitum builds hardware and software that bring real-time learning to edge devices.

**Cognitum Seed** is an AI-powered hardware device with a WASM runtime, Ed25519 cryptographic identity, OTA firmware updates, on-device vector store, and MCP protocol integration. Build with Rust, Node.js, and Python SDKs.

Self-learning hardware that works without the cloud.

## Product decks

- **[Cognitum Seed](https://cognitum.one/seed)** — The hardware device
- **[V0 Appliance](https://cognitum.one/v0)** — Multi-seed coordinator
- **[Intro Deck](https://cognitum.one/intro)** — Platform overview
- **[Technical](https://cognitum.one/deck/technical)** · **[Security](https://cognitum.one/deck/security)** · **[Agentic OS](https://cognitum.one/deck/agentic-os)** · **[Enterprise](https://cognitum.one/deck/enterprise)**

## Get a Seed

**[Pre-order at cognitum.one/order](https://cognitum.one/order)** — $131 USD

## Support & community

All public resources live in **[cognitum-one/support](https://github.com/cognitum-one/support)**:

- [Firmware downloads](https://github.com/cognitum-one/support/releases) — gold images, upgrade scripts, SHA256 checksums
- [Documentation](https://github.com/cognitum-one/support#documentation) — getting started, API, troubleshooting
- [Report a bug](https://github.com/cognitum-one/support/issues/new?template=bug_report.yml)
- [Request a feature](https://github.com/cognitum-one/support/issues/new?template=feature_request.yml)

## Technical pillars

- **MCP protocol** — Standard interface for agent tool integration
- **WASM runtime** — Sandboxed execution for cogs (self-contained apps)
- **Ed25519 identity** — Cryptographic device identity per seed
- **On-device vector store** — Local semantic search, no round-trip to cloud
- **OTA updates** — Signed firmware over the air
- **Fleet management** — Multi-device coordination at scale

## Follow us

- Twitter: [@Cognitum](https://twitter.com/Cognitum)
- LinkedIn: [linkedin.com/company/cognitum](https://linkedin.com/company/cognitum)
- Website: [cognitum.one](https://cognitum.one)
- [Privacy policy](https://cognitum.one/privacy)
```

The rest of the `.github` repository (40 files) is shared CI and security tooling: `SECURITY-SCANNING.md`, `gitleaks.toml`, `security/*.py` (OSV dependency gate, security-policy and "static UI" release gates with their tests), reusable workflows under `.github/workflows/` and `workflow-templates/`. None of it concerns the Seed's behaviour; it was listed, not read in depth.

### V.2 All public repositories of the organization (2026-10-06)

From `gh api orgs/cognitum-one/repos?per_page=100`:

| Repository | Last push | Description (GitHub) | Relevant to the Seed? |
|---|---|---|---|
| `sdks` | 2026-09-29 | Official Node.js, Python, and Rust SDKs for the Cognitum agentic platform | Yes — docs 20 and 21 |
| `support` | 2026-09-10 | Cognitum community support — firmware releases, drivers, bug reports, feature requests | Yes — part 1 |
| `cognitum-claude-plugin` | 2026-09-10 | Cognitum Claude Code plugins (cognitum-mcp cloud + cognitum-seed local). Marketplace at https://cognitum.one/marketplace.json | Yes — part 2 |
| `cogs` | 2026-09-10 | Part of Cognitum platform (see cognitum-one/cognitum meta-repo) | Yes — part 3 |
| `.github` | 2026-09-28 | Cognitum organization profile | Profile only |
| `somatic-topology-engine` | 2026-08-01 | (none) | Not a Seed component, but a WiFi-CSI sensing project — see V.3 |
| `meta-llm-docs` | 2026-09-10 | Cognitum MetaHarness-as-a-Service — public docs & landing | No (cloud LLM API) |
| `meta-proxy-dist` | 2026-08-18 | Signed public binaries for Cognitum meta-proxy | No (its README: "The proxy **source is private**") |
| `harnessaas-live-verify-fixtures` | 2026-09-10 | Synthetic, zero-PII fixtures for HarnessaaS live-verify | No |
| `harnessaas-live-verify-migration-fixture` | 2026-09-10 | Synthetic, zero-PII fixture for HarnessaaS dependency-migration live-verify | No |
| `open-design` | 2026-07-17 | "The open-source Claude Design alternative ..." | No |

Not public (HTTP 404 from the GitHub API on 2026-10-06): `cognitum-one/seed`, `cognitum-one/cognitum` (the "meta-repo" named in the `cogs` description), `cognitum-one/optimizer`, `cognitum-one/meta-llm`, `ruvnet/cognitum`, `ruvnet/optimizer`.

### V.3 `cognitum-one/somatic-topology-engine`

Only the README was read (saved at `raw/github/_api/web/somatic-topology-engine-README.md`, 219 lines). It describes "an exocortex interface" that uses "Wi‑Fi Channel State Information (CSI)" to "observe occupancy, motion, and signal quality in a room", "Built to run on the CrowPi's onboard Raspberry Pi 4 hardware", written in Rust, MIT-licensed, with a local web console. Its release-status badge reads `NOT_APPROVED`. The README does not mention the Cognitum Seed, cogs, ESP32 nodes or RuView (no match for any of those words). It targets different hardware (Raspberry Pi 4 in a CrowPi kit, sensing with the Pi's own radio) and is therefore not part of the Seed product documentation; it is noted here because it is the organization's other public presence-sensing code base. The rest of that repository (`crates/`, `docs/`, `ui/`, `tests/`) was not read.

### V.4 Gaps / not found (organization level)

- No public repository contains the Seed firmware, its API reference, its security model or its RVF specification.
- The product decks linked from the profile (`cognitum.one/seed`, `/v0`, `/intro`, `/deck/technical`, `/deck/security`, `/deck/agentic-os`, `/deck/enterprise`) are website pages, outside the scope of this GitHub survey; they were not read.
- GitHub Discussions and the wiki are enabled on `cognitum-one/support` (`has_discussions: true`, `has_wiki: true`); their contents were not fetched.
