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
| `clean-room` | "Counts simultaneous presences via independent signal clusters. Alerts when headcount exceeds configurable limit." Flag `--max-occupancy` (manifest default 4). | active channel = `|v - mean| > 1.0` | `estimated_occupancy`, `max_occupancy`, `over_limit`, `headroom`, `alert`, `signal_clusters`, `active_channels`, `total_channels`, `timestamp` |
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
