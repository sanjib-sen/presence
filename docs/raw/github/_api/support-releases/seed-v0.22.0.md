# Cognitum Seed Agent v0.22.0
tag: seed-v0.22.0
published: 2026-05-07T07:50:26Z
prerelease: false
assets:
  - cognitum-agent-v0.22.0-arm (6884664 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm
  - cognitum-agent-v0.22.0-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm.sha256
  - cognitum-agent-v0.22.0-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.0/cognitum-agent-v0.22.0-arm.sig

# Cognitum Seed Agent v0.22.0

## Headline features

### Pi Zero Sparse LLM COG (ADR-094)
First on-device transformer inference on the Pi Zero 2W. GGUF-format model loader with Q4_0 / Q4_K dequant, FastGRNN attention, KV-quantization, BPE tokenizer with Qwen merge rules, prefill + decode pipeline.

- HTTP API: `GET /api/v1/llm/sparse/info`, `GET /api/v1/llm/sparse/models`, `POST /api/v1/llm/sparse/generate`
- Bundled model slots: `smollm2-135m`, `qwen2.5-0.5b-q4` (download GGUF separately)
- Stub-mode generation for the model-less case (1 token / 1 ms on Pi Zero 2W)
- Showcase scripts under `docs/seed/sparse-llm-apps/`: sensor-classifier, log-annotator, edge-intent, mesh-narrator, anomaly-haiku

### Fleet self-heal (closes #129)
Existing seeds with the pre-ADR-090 `ota-update.sh` on disk now self-rescue on first restart of any agent ≥ v0.22.0 — no manual SSH sweep required.

- `bootstrap_helpers()` now invoked on every privileged startup (probe-based detection: `geteuid() == 0` + `/opt/cognitum/scripts` exists), not only via `--bootstrap-helpers` arg. Fixes the chicken-and-egg where the systemd drop-in was the only way to trigger the helper, but the drop-in itself was what the helper installed.
- New `write_privileged()` helper falls back to `systemd-run --service-type=oneshot --collect --wait` when the agent's `ProtectSystem=strict` sandbox blocks direct writes to `/etc` or `/opt`. Lets the helper land its files even on seeds running the older base unit (whose `ReadWritePaths` predates `/opt/cognitum`).
- `.gitattributes` pins `eol=lf` for all shell / service / timer / conf files so Windows hosts can't bake CRLF into the embedded `ota-update.sh` (previously caused `env: 'bash\r': No such file or directory` on every `cognitum-ota.service` run from a Windows-built binary).
- `ota-update.sh` heartbeat body now carries `public_key` so the cloud (cognitum-one/mesh PR #4) can TOFU-write the registry slot for any device record that landed without one (46 / 48 fleet seeds).

### Build fix
`Dockerfile.armhf` now builds with `--features mesh,sparse-llm`. Prior canonical builds shipped without sparse-llm despite the v0.22.0 headline implying otherwise.

## Verification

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

## Known issues

- cognitum-one/seed#134 — autonomous vector ingest stops after agent restart while the cognitive loop continues. Not a v0.22.0 regression (gate behavior is in `cognitive-container`, unchanged this release). Manual ingest unblocks. Investigation tracking the fleet impact.

## Artifacts

| Filename | sha256 |
|---|---|
| `cognitum-agent-v0.22.0-arm` | `f87dffb72e2c063d40761ec9e4661a060224e46f9552cb7d141bd005a931e67f` |

ARM 32-bit ELF, 6,884,664 bytes (stripped). Built via `Dockerfile.armhf` from commit `d202f31`.

## Related

- cognitum-one/seed#129 — root issue
- cognitum-one/seed#130 — agent-side fix (this release)
- cognitum-one/seed#132 — showcase scripts (this release)
- cognitum-one/seed#134 — autonomous-ingest investigation (open)
- cognitum-one/mesh PR #4 — Cloud Function patches (deployed 2026-05-06)

