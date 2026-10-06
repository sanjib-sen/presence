# Cognitum Seed Agent v0.22.1
tag: seed-v0.22.1
published: 2026-05-12T13:50:10Z
prerelease: false
assets:
  - cognitum-agent-v0.22.1-arm (6950208 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm
  - cognitum-agent-v0.22.1-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm.sha256
  - cognitum-agent-v0.22.1-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.1/cognitum-agent-v0.22.1-arm.sig

## [0.22.1] — 2026-05-12

Cognitive-pipeline cog ships as a first-class GCS-installable app. ADR-095
§§1, 3, 4, 6 implementations land; the lifted PR #133 sparse-LLM modules
are now packaged as `cognitum-one/cogs#17`'s `cognitive-pipeline` cog
(SmolLM2-135M + Qwen2.5-0.5B-Instruct Q4_K_M).

### Fixed (post-canary blockers — 2026-05-12)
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

### Fixed (SSE proxy + Windows-host gadget — 2026-05-12)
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

### Fixed (cogs-side sibling — packaged with this release)
- **`/api/v1/llm/sparse/tokenize` honors real BPE when tokenizer is on
  disk.** Previously fell back to the byte-level stub whenever the cache
  was cold (i.e. no preceding `/generate` call). Now loads
  `<COG_DATA_DIR>/<model>/tokenizer.json` directly if present, matching
  the BPE that `/generate` already uses. Lives in `repos/cogs` PR #17.

### Added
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

### Fixed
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

### Added (cog lifecycle hardening — completes ADR-095 §1 v1 hardening track)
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

### Changed
- **Agent OTA + install handler are now streaming end-to-end.** Both the
  proxy forward path (`cog_proxy::stream_request`) and the asset
  download path (`auto_update::http_get_to_file`) hold at most one
  ~64 KB or 8 KB chunk in memory respectively. Combined, the agent
  survives 100+ MB transfers on a 512 MB Pi Zero — previously OOM-killed
  during the asset download phase of a fresh `cognitive-pipeline`
  install.

### Sibling release: `cognitum-one/cogs#17` cognitive-pipeline cog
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

### Models published to `gs://cognitum-apps/`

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

### Known constraint (not a regression — pre-existing issue)
- `cognitum-one/seed#61` — long-running seeds accumulate unbounded RVF
  state in `/var/lib/cognitum/rvf-store/memopt.rvf`. Measured on the
  verification seed `1c2650b4` after ~6 days of uptime: 1,723,597
  witness chain entries, 209 MB on disk, 81 s agent cold-start. Not
  addressed in v0.22.1; tracked separately. Operators can reflash to
  reset; `POST /api/v1/store/compact` is the documented compactor but
  is broken per `cognitum-one/seed#123`.

### Test surface
- Agent: **896 unit tests** (was 878 pre-0.22.0). New: 10 `cog_proxy`,
  13 `stream_body`, 9 `cog_tokens`, 15 `adr_095_asset_tests`, 3 `device`.
- Cog: **130 unit tests** (`cognitum-one/cogs#17`).

### Verified on-hardware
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

### Pull requests
- `cognitum-one/seed#136` — agent-side changes (cog proxy, install handler,
  per-cog tokens, device-aware fit check, ADR-094 revision + ADR-095).
- `cognitum-one/cogs#17` — cognitive-pipeline cog with lifted sparse-LLM
  modules, streaming PUT, device-aware model cap.

[0.22.1]: https://github.com/cognitum-one/seed/releases/tag/v0.22.1

