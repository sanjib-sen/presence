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
