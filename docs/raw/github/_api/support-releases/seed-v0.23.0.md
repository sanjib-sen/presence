# Cognitum Seed Agent v0.23.0
tag: seed-v0.23.0
published: 2026-07-17T11:58:20Z
prerelease: false
assets:
  - cognitum-agent-v0.23.0-arm (7277912 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm
  - cognitum-agent-v0.23.0-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm.sha256
  - cognitum-agent-v0.23.0-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.23.0/cognitum-agent-v0.23.0-arm.sig

# Cognitum Seed v0.23.0

Cloud inference release. A seed can now answer with a full-size model instead of its on-device one, by forwarding to the metered Cognitum completions plane through the new `cloud-inference` provider cog. This is the first release where a seed reaches Tier-3, and the first where the seed carries an owner credential at all. Minor bump rather than a patch: this is new user-facing capability, not a fix. Lands under **ADR-106** (seed side) and **ADR-090 §e** (provider-cog model).

## Highlights

- **Tier-aware completion — the seed dispatches to Tier-3** (ADR-090 §e, PR #255, #268). `/api/v1/llm/route-complete` now decides between local and cloud from `X-Cognitum-Min-Tier` / `X-Cognitum-Max-Tier`, and forwards to the `cloud-inference` cog when cloud is asked for and the device is online. Offline with cloud requested degrades to local and says so (`downgraded: true`) rather than failing silently.

- **The dispatch actually ships now** (ADR-106 §2b, PR #268). `tier_router` was gated behind `#![cfg(all(feature = "agents", feature = "local-llm"))]`, and the canonical armhf release builds `--features mesh,sparse-llm` — so the module compiled out of every shipped binary. The routing code existed, was tested, and was dead on the fleet. It is now ungated and in the release build.

- **The local leg is honest** (ADR-106 §2b, PR #268). On a build with no on-device model, `local_complete` previously implied a local answer was possible. It now returns a `503` that states plainly that the seed has no on-device model and points at `X-Cognitum-Min-Tier: 3` for cloud. We do not claim inference we cannot perform.

- **Seed carries an owner `cog_` key, scoped to one cog** (ADR-106 §4, PR #269). New `POST/GET /api/v1/llm/cloud-key` plus a Cloud AI step in `/setup`. The key is validated for shape (`cog_` + 64 hex) at the boundary, stored `0600` via atomic tmp→rename, and surfaced only as a 12-char prefix — never echoed back. Least privilege is enforced by cog id: `env_for_app_dir` hands `COG_CLOUD_INFERENCE_KEY` to `cloud-inference` and to nothing else, because cogs are third-party code and no other cog has any business holding the owner's billing credential.

  The key is **pasted, not signed-in for**. A seed's primary surface is a network-isolated USB-gadget API, Firebase ID tokens live ~1h against a rotating JWKS, and someone standing at an offline seed cannot obtain one. Paste matches what the V0 wizard already does (ADR-258 §4).

## Also in this release

- **`app-registry.json` reconciled with the live fleet catalog** (PR #270). Both repo copies were pinned at v2.1.0 / 105 cogs while the catalog seeds actually read had moved on. The documented "bump it by hand and upload" path would have deleted `presence-field` from the live store and regressed `sha256` for six cogs including `health-monitor`. Now byte-identical to live v2.3.1.

## Validation

- **Host unit tests:** `cargo test (foundation)`, `cargo test (default-features)`, `cargo llvm-cov` all green on each merged PR (#255, #268, #269, #270). `cloud_key.rs` ships 7 tests covering shape validation, `0600` round-trip, rotation, absent/whitespace keys, prefix non-leakage, and the least-privilege matrix (only `cloud-inference` receives the key).
- **armhf cross-compile:** built via `Dockerfile.armhf` with the canonical `--features mesh,sparse-llm`.
- **On-hardware (cognitum-8b40, Pi Zero 2 W), 2026-07-17 — full flow end-to-end:**
  - `cloud-inference` installed from the live store; downloaded binary sha256 matched the published artifact byte-for-byte (`418b128f…`).
  - Key pasted via the API; stored `0600 root:root`; `GET` returned `{"configured":true,"prefix":"cog_b0610613"}` with no key tail in any response.
  - **Least privilege confirmed by reading `/proc/<pid>/environ` as root:** `cloud-inference` held `COG_CLOUD_INFERENCE_KEY`; the concurrently-running `health-monitor` did not.
  - **Tier-3 completion originated on the seed** → HTTP 200 → billed on the prod completions plane: `usage_ledger` row `085d4ccd-02d2-425f-a688-f9c9e3596788`, tier `low`, `z-ai/glm-5.2`, 63 tokens, $0.00012465, 1593 ms.
  - Malformed key rejected `400` at the boundary with a message pointing the owner at `cognitum.one/order`.

## Known issues / deferred

- **Local fallback is not a real answer on a stock seed.** The shipped build carries `sparse-llm`, whose `weight_mode` is `stub`; ADR-094 measures the gguf-tied path at 0.69–0.98 tok/s via a layer-0 attention + 29×FFN approximation, and full 30-layer inference does not fit the Pi Zero 2 W's 512 MB envelope. Tier-3 is therefore the only path to a genuine full-size answer today; offline degrade is honest about this rather than serving plausible garbage.
- **No CI check catches "module gated out of the shipped build"** — the class of defect #268 fixed. Nothing would fail today if a feature-gated module silently left the release binary again.
- **OAuth device onboarding** (ADR-259) remains Proposed/BLOCKED and post-launch; paste is the launch mechanism.
- Promo/sponsored allowances are a cloud-side concern on the owner's account (ADR-258 §6), not a device header. No device change is involved.

