# 21 — Cognitum Seed: architecture and wire protocol (as published in the SDK ADRs)

Scope: everything Cognitum publishes on GitHub that specifies how the Seed is structured and how a client talks to it. The primary source is the `cognitum-one/sdks` repository (`docs/adr/` and `docs/adr/ddd/seed-domain.md`). Where the ADR text is reproduced, it is reproduced verbatim (headings demoted so they nest under this document's sections) with the source file and line range given directly above or below the excerpt. Sections written by the author of this reference (not by Cognitum) are marked **[analysis]**.

Local copies of every source are under `/Users/sanjib/codes/cognitum/docs/raw/github/` (`sdks/` at commit `811cd958aba0aedd63317a550c121f7963dc792a`, dated 2026-09-21).

Contents

1. Read this first: provenance and how far to trust these documents
2. What the Seed is
3. Domain model: glossary, roles (custody / optimizer / delivery), bounded contexts, events, invariants
4. Wire protocol (ADR-0002): transport, URIs, methods, headers, status codes, error body, auth tiers and rate limits, pairing flow, 71-endpoint inventory, streaming, pagination
5. Endpoint inventory with auth tier per endpoint and SDK coverage [analysis]
6. Endpoints that exist on the device but are outside the 71 (collected from all public sources) [analysis]
7. Authentication and signing model (ADR-0003)
8. Error taxonomy (ADR-0004)
9. Retry, rate limiting and backoff (ADR-0005)
10. Security model: TLS, credentials, pairing safety, lockdown, trust score (ADR-0007)
11. Versioning and firmware compatibility (ADR-0006)
12. Cloud control plane versus Seed-direct, rollout phases (ADR-0011)
13. Mesh design (ADR-0016a, ADR-0016b, plan 0017)
14. RVF format: what is public
15. SD-card flashing tool (ADR-0018)
16. ADR index: Seed release audit log and open questions
17. Contradictions between sources
18. Gaps / not found

---

## 1. Read this first: provenance and how far to trust these documents [analysis]

- **The Seed firmware source and its own documentation are private.** The ADRs cite `seed/docs/seed/api-reference.md`, `seed/docs/seed/security-model.md`, `seed/docs/seed/rvf-format.md`, `seed/docs/seed/README.md`, `seed/docs/seed/sdk-guide.md` and Rust sources such as `seed/src/cognitum-agent/src/http.rs`, `api.rs`, `rate_limit.rs`, `discovery.rs`, `delta_sync.rs`, `mesh/mod.rs`. None of these are publicly reachable:
  - `gh api repos/cognitum-one/seed` returns `404 Not Found` (checked 2026-10-06); so do `cognitum-one/cognitum`, `cognitum-one/optimizer`, `ruvnet/cognitum` and `ruvnet/optimizer`.
  - `gh search code "api-reference.md" --owner cognitum-one` and `gh search code "rvf-format" --owner cognitum-one` return only the citations inside `cognitum-one/sdks`; the files themselves are not in any public repo of the organization.
  - `cognitum-one/support/README.md:3` states: "Source code lives in private repos".
  - `cognitum-one/sdks/CLAUDE.md` (section "Layout") states the SDK repo "used to carry the `seed` firmware repo as [a submodule] ... Removed in #35 ... Some ADRs still cite evidence at paths like `/home/ruvultra/projects/sdks/seed/...`; those are historical provenance pointers, not build inputs, and they do not resolve."
  - Consequence: every `seed/...:line` citation inside the ADR excerpts below is a pointer into a private repository. It cannot be checked. Treat the ADRs as the only public statement of the protocol.
- **The ADRs describe firmware v0.20.0.** ADR-0002 says "Synced to seed v0.20.0 (... tag `v0.20.0`, commit `5cd1e65`)" and the ADR index's "Seed release audit log" has no entry after `v0.20.0` (2026-04-22). The device this reference was written for runs firmware **0.22.5**; the newest release on `cognitum-one/support` is **0.24.3** (2026-08-13). No public document maps the ADR onto 0.22.x or 0.24.x. Differences that are visible from other public sources are collected in section 17.
- **The ADRs are normative for the SDKs, not a description of the device.** ADR-0002 itself says: "Where the seed's behavior and its docs disagree, the seed wins; where the seed's behavior and this ADR disagree, this ADR wins and the seed is a bug." Several statements are targets, not observations (for example the 501 streaming placeholders, see section 17).
- **The SDKs implement 16 of the 71 endpoints.** No published SDK wraps any sensor, coherence, thermal, optimizer-analysis, delivery, demo or cog (`/apps`) endpoint. For presence detection this means: the data path (ESP32 CSI, cogs, `/api/v1/apps/...`, `/api/v1/sensor/...`) must be driven with raw HTTP. See section 5 and doc `20-python-sdk.md`.

Source: `cognitum-one/sdks` `docs/adr/0002-seed-wire-protocol.md:23-26,159-163`; `docs/adr/README.md:187-196`; `CLAUDE.md`; `cognitum-one/support` `README.md:3`; `gh` probes run 2026-10-06.

---

## 2. What the Seed is

Statements made by Cognitum in public files:

- "the sealed, immutable Pi Zero 2 W appliance running `cognitum-agent`. Canonical source of truth for identity, vectors, and provenance." (`cognitum-one/sdks` `docs/adr/ddd/seed-domain.md:15`)
- "**Cognitum Seed** is an AI-powered hardware device with a WASM runtime, Ed25519 cryptographic identity, OTA firmware updates, on-device vector store, and MCP protocol integration. Build with Rust, Node.js, and Python SDKs." and "Self-learning hardware that works without the cloud." (`cognitum-one/.github` `profile/README.md`)
- Technical pillars listed in the organization profile: MCP protocol; WASM runtime ("Sandboxed execution for cogs (self-contained apps)"); Ed25519 identity; on-device vector store; OTA updates ("Signed firmware over the air"); fleet management. Price shown: "$131 USD" pre-order at `https://cognitum.one/order`. Related product: "V0 Appliance — Multi-seed coordinator". (`cognitum-one/.github` `profile/README.md`)
- The SDK README: "ship against the **Cognitum Seed** appliance (direct, over mDNS / USB gadget / LAN) or the **Cognitum Cloud** control plane (`api.cognitum.one`)." (`cognitum-one/sdks` `README.md:3-5`)
- The Seed advertises three roles in `GET /api/v1/status`: `roles: ["custody", "optimizer", "delivery"]` (`docs/adr/ddd/seed-domain.md:45-47`).
- Default addresses: `169.254.42.1` (USB gadget) or `cognitum.local` (mDNS); HTTPS with a self-signed certificate on port 8443; a plain-HTTP listener on port 80 "also serves the same router but MUST NOT be used by SDKs" (`docs/adr/0002-seed-wire-protocol.md:32-33`).

Note on "WASM runtime": the organization profile says cogs run in a WASM sandbox. The plugin repository says "The cog itself runs natively as an armhf binary on the Pi-class seed device" (`cognitum-one/cognitum-claude-plugin` `README.md:60-62`). This is recorded as a contradiction in section 17; cogs are covered in doc `22-support-firmware-plugin-cogs.md`.

---

## 3. Domain model (verbatim from `docs/adr/ddd/seed-domain.md`)

Source: `cognitum-one/sdks` `docs/adr/ddd/seed-domain.md:1-293`. The file introduces itself as "the canonical DDD model that the Node, Python, and Rust SDKs bind to."

### 1. Ubiquitous language (glossary)

Terms MUST be used verbatim in SDK code, tests, and docs. Internal synonyms
are allowed only when wrapping a legacy term.

| Term | Definition | Source |
|------|-----------|--------|
| **Seed** | The sealed, immutable Pi Zero 2 W appliance running `cognitum-agent`. Canonical source of truth for identity, vectors, and provenance. | `seed/docs/seed/README.md:1-7` |
| **Device ID** | UUIDv4 derived from DICE identity on first boot. Stable for firmware lifetime; regenerated on firmware update. | `seed/docs/seed/security-model.md:139-148` |
| **Custody** | The role that proves what the device witnessed — owns the witness chain, measured-boot attestation, and Ed25519 signing. | `seed/docs/seed/api-reference.md:168-206`, `seed/docs/seed/README.md:41` |
| **Optimizer** | The role that reshapes stored knowledge — runs kNN rebuild, MinCut boundary analysis, coherence recomputation. | `seed/docs/seed/api-reference.md:207-236` |
| **Delivery** | The role that packages and delivers optimized knowledge — delta streams, delivery images, firmware bundles. | `seed/docs/seed/api-reference.md:238-250` |
| **Pairing** | One-time binding of a client to a seed inside a 30-second window. Unlocks writes. | `seed/docs/seed/api-reference.md:61-87` |
| **Pairing token** | Opaque token returned from `POST /api/v1/pair`; carried in `X-Pairing-Token` header. Avoid the synonym "bearer token" — the wire is NOT RFC-6750 and ADR-0003 forbids `Authorization: Bearer` for seed. | `seed/docs/seed/api-reference.md:333-338` |
| **Lockdown** | One-way operational hardening: mTLS required, SFTP disabled, USB storage removed. | `seed/docs/seed/security-model.md:4-47` |
| **Epoch** | Monotonic counter over custody events. Every mutation bumps it. | `seed/docs/seed/api-reference.md:38` |
| **Vector** | Dense `f32` embedding of fixed `dimension` (default 8). Content-addressed by truncated SHA-256(dim + bytes). | `seed/docs/seed/rvf-format.md:39-47` |
| **Vector store** | Append-only RVF log with soft deletes; replayed on startup; indexed by HNSW when `foundation` feature is on. | `seed/docs/seed/rvf-format.md:50-58`, `seed/src/cognitum-agent/src/router.rs:1-17` |
| **Witness chain** | Append-only Ed25519-signed ledger of custody events. Parent-hashed for tamper evidence. | `seed/docs/seed/api-reference.md:149-165`, `seed/docs/seed/security-model.md:123-137` |
| **Measured boot** | Boot-time hash chain (kernel → slot → agent → store → API) exposed as `custody/attestation`. | `seed/docs/seed/security-model.md:125-137` |
| **DICE identity** | Device Compound Identifier — Ed25519 keypair KDF'd from `SHA-256(secret ‖ kernel ‖ slot)`. | `seed/docs/seed/security-model.md:139-148` |
| **RVF** | RuVector Format — binary container used for both the vector store file and firmware bundles. Magic `"RVF1"`. | `seed/docs/seed/rvf-format.md:14-36` |
| **Slot** | One of two A/B squashfs firmware images. Active slot is immutable. | `seed/docs/seed/README.md:109` |
| **Boundary** | MinCut partitioning of the vector graph; reports `fragility`, `cut_cost`, `partition_sizes`, `boundary_hash`, `boundary_epoch`. | `seed/docs/seed/api-reference.md:222-236` |
| **Temporal coherence** | 10-second slice window, recomputed every 5 slices, yielding `temporal_coherence`, `coherence_trend`, `phase_boundaries`, `global_rupture`. | `seed/docs/seed/api-reference.md:393-414` |
| **Phase boundary** | A detected rupture in the temporal coherence profile that survives persistence gating. | `seed/docs/seed/api-reference.md:421` |
| **Drift** | Statistical change detected by Page-Hinkley + ADWIN + Reservoir ESN over sensor embeddings. | `seed/docs/seed/api-reference.md:341-356` |
| **Reflex arc** | Per-rule safety-first automation (sensor-triggered actuator fires) with cooldowns. | `seed/docs/seed/api-reference.md:368-376` |
| **Actuator** | A named output (GPIO, LED, UART command) that the reflex arc or API can fire. Writes require pairing. | `seed/docs/seed/api-reference.md:359-366` |
| **Sensor embedding** | 45-dim vector: `5C + C*(C-1)/2` cross-correlations over the six synthetic channels. | `seed/docs/seed/api-reference.md:317-324` |
| **Thermal governor** | 1 Hz DVFS loop across 4 frequency steps (600/1000/1200/1300 MHz) with hysteresis. | `seed/docs/seed/api-reference.md:434-438` |
| **Trust score** | Per-IP credit adjusted by auth outcomes; 3 failures → 5-minute block. | `seed/docs/seed/security-model.md:173-177` |
| **Cloud control plane** | `https://api.cognitum.one` — orchestrates fleets, OTA, catalog, orders, brain. Not the Seed. | `sdks/node/src/client.ts:10-11` |
| **Brain** | Shared knowledge store at `https://pi.ruv.io` reachable through the cloud SDK. | `sdks/node/src/brain.ts:8` |

### 2. Bounded contexts

The Seed is naturally decomposed into the three roles it advertises in
`GET /api/v1/status` (`roles: ["custody", "optimizer", "delivery"]`) plus two
infrastructure contexts and one operator-facing context.

```
┌──────────────────────────────  Seed  ─────────────────────────────┐
│                                                                   │
│   ┌──────────────┐   ┌────────────────┐   ┌───────────────────┐   │
│   │   Custody    │   │   Optimizer    │   │     Delivery      │   │
│   │  (identity,  │──▶│  (knn, mincut, │──▶│ (delta, firmware, │   │
│   │   witness,   │   │   coherence,   │   │  image metadata)  │   │
│   │   signing)   │   │   drift)       │   │                   │   │
│   └──────┬───────┘   └───────┬────────┘   └─────────┬─────────┘   │
│          │                   │                      │             │
│   ┌──────▼───────────────────▼──────────────────────▼─────────┐   │
│   │            Platform (boot, thermal, gadget, TLS,          │   │
│   │            rate-limit, pairing, mTLS, seccomp)            │   │
│   └───────────────────────────────────────────────────────────┘   │
│                                                                   │
│   ┌───────────────────────────────────────────────────────────┐   │
│   │                    Sensing (ADR-041/042)                  │   │
│   │   sensor loop (10 Hz) → embedding (45-dim) → drift        │   │
│   │   → reflex arc → actuators                                │   │
│   └───────────────────────────────────────────────────────────┘   │
│                                                                   │
│   ┌───────────────────────────────────────────────────────────┐   │
│   │                  Operator (guide.html, /pair UI,          │   │
│   │                  /demo/*, /profiles)                      │   │
│   └───────────────────────────────────────────────────────────┘   │
└───────────────────────────────────────────────────────────────────┘
         ▲                                          ▲
         │ pairing / mTLS / rate limit              │ cloud OTA / fleet mgmt
         │                                          │
┌────────┴────────┐                       ┌─────────┴────────────┐
│   SDK Client    │                       │ Cloud Control Plane  │
│ (node/python/rs)│                       │  api.cognitum.one    │
└─────────────────┘                       └──────────────────────┘
```

#### 2.1 Custody context

Owns identity, signing, and the tamper-evident audit trail. The aggregate
root is the **Witness Chain**.

- **Aggregate: Witness Chain**
  - Root: the ordered chain itself, addressed by `witness_chain_length`.
  - Invariants:
    - Every new entry MUST parent-hash the previous entry.
    - Every entry MUST be Ed25519-signed by the device's DICE key.
    - `epoch` is monotonic; writes advance it exactly once.
  - Commands: `POST /api/v1/custody/witness`, `POST /api/v1/custody/sign`,
    `POST /api/v1/custody/verify`.
  - Queries: `GET /api/v1/custody/attestation`, `GET /api/v1/custody/epoch`,
    `GET /api/v1/witness/chain`, `POST /api/v1/witness/verify`.
- **Entity: Device Identity**
  - Identified by `device_id` (UUID); holds Ed25519 public key.
  - Regenerated when the slot hash changes → forward secrecy for sealed data.
  - Exposed via `GET /api/v1/identity`.
- **Value objects**: `Epoch`, `WitnessEntry { parent_hash, action_hash, signature }`,
  `AttestationChain` (list of `{stage, sha256}`), `Signature` (base64 Ed25519).
- **Domain events**: `WitnessEntryAppended`, `EpochAdvanced`, `IdentityRotated`
  (firmware update), `AttestationPublished`.

> **Used by:** ADR-0002 §"Endpoint inventory > Custody"; ADR-0011 §"Rollout
> phasing > Phase 1 > Custody"; per-SDK `custody` / `witness` / `status`
> resource modules (ADR-0015a §2, ADR-0013a §2.3, ADR-0014a §2.3).

#### 2.2 Optimizer context

Owns the vector store and the derived structure (kNN, boundary, coherence,
drift). Aggregate roots: **Vector Store** and **Coherence Profile**.

- **Aggregate: Vector Store**
  - Root: RVF file at `/var/lib/cognitum/rvf-store/`.
  - Invariants:
    - Vector IDs are content-addressed (`truncate_u64(SHA-256(dim‖bytes))`);
      ingesting the same vector twice is idempotent.
    - `dimension` is fixed per store and cannot change while entries exist.
    - Deletes are soft (`flags = 1`), preserving append-only history.
    - Batch ingest produces a single fsync.
  - Commands: `POST /api/v1/store/ingest`, `POST /api/v1/store/delete`,
    `POST /api/v1/store/sync`, `POST /api/v1/optimize/trigger`,
    `POST /api/v1/boundary/recompute`.
  - Queries: `POST /api/v1/store/query`, `GET /api/v1/store/status`,
    `GET /api/v1/store/sync`, `GET /api/v1/optimize/{status,metrics}`,
    `GET /api/v1/boundary`.
- **Aggregate: Coherence Profile**
  - Root: latest profile at `GET /api/v1/coherence/profile`.
  - Invariants: `slice_count > 0`; `is_partial = true` until 120 slices;
    updates only on every 5th slice.
  - Queries: `GET /api/v1/coherence/{profile,profile/history,phases,orphans}`.
  - Commands: `PUT /api/v1/coherence/config` (paired).
- **Entities**: `VectorEntry { id, values, metadata }`,
  `PhaseBoundary { epoch_range, persistence_score }`,
  `BoundaryReport { fragility, cut_cost, partition_sizes, boundary_hash, boundary_epoch }`.
- **Value objects**: `Dimension`, `DistanceMetric` (`cosine|euclidean|dot`),
  `QueryResult { id, distance, metadata }`, `DriftState { detected, severity }`.
- **Domain events**: `VectorsIngested`, `VectorsDeleted`, `OptimizerCycleCompleted`,
  `BoundaryRecomputed`, `CoherenceProfileUpdated`, `PhaseBoundaryDetected`,
  `DriftDetected`, `OrphanIdentified`.

> **Used by:** ADR-0002 §"Endpoint inventory > Optimizer (store + analysis)"
> and §"Temporal coherence"; ADR-0011 §"Rollout phasing > Phase 1 (store)
> and Phase 2 (analysis + coherence)"; per-SDK `store` / `optimize` /
> `boundary` / `coherence` modules.

#### 2.3 Delivery context

Owns distribution: delta streams of store changes, firmware OTA bundles,
"delivery image" metadata.

- **Aggregate: Delivery Image**
  - Queries: `GET /api/v1/delivery/image`, `GET /api/v1/delta/history`.
  - Streams (501 placeholder today): `GET /api/v1/delta/stream` (SSE).
- **Aggregate: Firmware Bundle** (RVF on the wire)
  - Segments: `MANIFEST_SEG`, `KERNEL_SEG?`, `WITNESS_SEG`, `CRYPTO_SEG`,
    `DATA_SEG`. `seed/docs/seed/rvf-format.md:85-113`
  - Invariants: signed by the build key (Ed25519); in lockdown, additionally
    signed by device-specific key.
- **Value objects**: `SlotHash`, `FirmwareVersion`, `BuildProvenance`.
- **Domain events**: `DeltaEmitted`, `FirmwarePublished`, `UpdateApplied`,
  `RollbackTriggered`.

> **Used by:** ADR-0002 §"Endpoint inventory > Delivery" and §"OTA /
> Firmware"; ADR-0011 §"Rollout phasing > Phase 2 (delivery + OTA read)"
> and §"Phase 3 (OTA write)"; per-SDK `delivery` / `delta` / OTA modules.

#### 2.4 Sensing context (supporting)

- **Aggregate: Sensor Loop** — 10 Hz sampling, six synthetic channels,
  45-dim embedding.
- **Aggregate: Reflex Arc** — safety-first rules with cooldowns.
- **Entities**: `Sensor`, `Actuator`, `ReflexRule`, `CoprocessorLink`.
- **Value objects**: `ChannelReading`, `SensorEmbedding`,
  `DriftDetectorState { page_hinkley, adwin, esn, hd_gate }`.
- **Commands (paired)**: `PUT /api/v1/sensor/embedding/config`,
  `POST /api/v1/sensor/actuator/fire/{name}`, `PUT /api/v1/sensor/reflex/rules`.
- **Domain events**: `SensorSampled`, `EmbeddingProduced`, `DriftTriggered`,
  `ActuatorFired`, `ReflexRuleUpdated`.

> **Used by:** ADR-0002 §"Endpoint inventory > Sensor"; ADR-0011 §"Rollout
> phasing > Phase 2 (read) / Phase 3 (actuator + reflex writes)"; per-SDK
> `sensor` modules.

#### 2.5 Platform context (generic)

- **Aggregate: Pairing Session** — window-bound (30 s), at most one open.
- **Aggregate: Rate-Limit Ledger** — GCRA per-IP, 256 IP LRU.
- **Aggregate: Thermal Governor** — DVFS state machine.
- **Aggregate: Boot Attestation** — immutable after first measurement.
- **Domain events**: `PairingOpened`, `PairingClosed`, `ClientPaired`,
  `ClientUnpaired`, `RateLimited`, `IpBlocked`, `ThermalZoneChanged`,
  `TurboBurstFired`, `LockdownActivated`.

> **Used by:** ADR-0003 §"Seed auth" (pairing), ADR-0005 §"429 handling"
> (rate-limit ledger), ADR-0007 §"Lockdown awareness" + §"Trust-score
> protection" (platform), ADR-0002 §"Authentication tiers" (rate-limit
> tiers). Phase 1 per-SDK `pair` modules; Phase 3 `thermal` modules.

#### 2.6 Operator context

- Guide HTML and demo routes (`/api/v1/demo/*`, `/api/v1/profiles`).
  Not safety-critical; SDKs MAY ignore.

> **Used by:** ADR-0002 §"Endpoint inventory > Demo / profiles"; ADR-0011
> §"Rollout phasing > Phase 3 (MAY be permanently omitted)". No SDK MUST
> implement these.

### 3. Context map (relationships)

| Upstream | Downstream | Relationship |
|----------|-----------|--------------|
| Custody | Optimizer | **Shared Kernel** — `epoch` and `WitnessChain` are both consumed by Optimizer (every ingest appends a witness). |
| Optimizer | Delivery | **Customer / Supplier** — Delivery reads optimized state but cannot mutate it. |
| Platform | All | **Conformist** — every context MUST accept pairing/rate-limit outcomes. |
| Sensing | Optimizer | **Published Language** — 45-dim sensor embedding is a first-class `Vector`. |
| Cloud control plane | Seed | **Anti-corruption layer** — OTA + fleet APIs translate between cloud vocabulary (`seedRegisterDevice`, `seedCheckUpdate`) and seed vocabulary (`identity`, `attestation`). SDK `devices.*` modules live on this layer. |
| SDK | Seed | **Conformist** — SDKs MUST use ubiquitous language verbatim. |

### 4. Domain-event catalog (for SDK observers)

Events the SDKs may wish to expose as typed callbacks or SSE stream records,
even when the seed returns 501 today.

| Event | When | Carrier today |
|-------|------|---------------|
| `VectorsIngested` | After `POST /store/ingest` | response JSON |
| `VectorsDeleted` | After `POST /store/delete` | response JSON |
| `OptimizerCycleCompleted` | Background after `POST /optimize/trigger` | `GET /optimize/metrics` |
| `BoundaryRecomputed` | Background after `POST /boundary/recompute` | `GET /boundary` |
| `CoherenceProfileUpdated` | Every 5 slices (~50 s) | `GET /coherence/profile` poll or SSE (501) |
| `DriftDetected` | Detector threshold crossed | `GET /sensor/drift/status` poll |
| `ThermalZoneChanged` | DVFS transition | `GET /thermal/state` poll |
| `PairingOpened` / `Closed` | `POST /pair`, window expiry | `GET /pair/status` |
| `WitnessEntryAppended` | After any write op | `GET /witness/chain` tail |
| `DeltaEmitted` | Every store mutation | `GET /delta/history`, SSE (501) |

### 5. Invariants the SDK MUST surface as types

These become type-level guarantees in each SDK:

1. `Dimension` is a positive integer equal to `store.status.dimension`; a
   query vector whose length differs MUST be rejected client-side with a
   `ValidationError` before the round-trip.
2. `Epoch` is monotonic; comparing epochs across responses is meaningful.
3. `DeviceId` is a UUIDv4; SDKs SHOULD treat it as opaque and never parse.
4. `VectorId` is a `u64` on the wire, NOT the user-supplied string ID. Two
   IDs are returned: the string `id` the user sent on ingest (echoed), and
   the numeric content-hash `id` returned on query.
5. `DistanceMetric`, `ThermalZone`, `OrderStatus`, `PairingState` are closed
   enums; unknown variants SHOULD round-trip as `Unknown(raw)` rather than
   error, so SDKs can coexist with newer seed firmware.

### 6. Anti-corruption surface

The SDK sits between two vocabularies:

- **Cloud control plane** uses camelCase, HTTPS-at-the-edge, and API-key auth
  (`/seedRegisterDevice`, `deviceId`, `firmwareVersion`, `clientSecret`).
- **Seed direct** uses snake_case, self-signed TLS, and pairing tokens
  (`device_id`, `total_vectors`, `temp_c`).

Every SDK MUST translate both into the ubiquitous language in §1 before the
type escapes the SDK boundary. Wire-format inconsistency is an ACL concern,
not a domain concern.

### 7. Non-goals of the domain model

The following are explicitly NOT part of the SDK domain and MUST NOT bleed
into public types:

- Cog runtime, WASM sandboxing, seccomp filters.
- Mesh transport and QUIC-lite.
- Silicon characterization, overclock profiles, turbo burst scheduler
  internals (SDKs read the state, they do not drive it).
- sql.js, AgentDB, HNSW, DiskANN implementation details on either side of
  the wire.
- Anything related to the legacy `sdk-typescript/` chip simulator (see
  ADR-0012).

Source for everything in section 3 above: `cognitum-one/sdks` `docs/adr/ddd/seed-domain.md:8-283`.

### Roles in one table [analysis]

Condensed from the excerpt above; nothing added.

| Role / context | Owns | Aggregate root(s) | Commands (writes) | Queries (reads) |
|---|---|---|---|---|
| Custody | identity, signing, tamper-evident audit trail | Witness Chain; entity Device Identity | `POST /custody/witness`, `POST /custody/sign`, `POST /custody/verify` | `GET /custody/attestation`, `GET /custody/epoch`, `GET /witness/chain`, `POST /witness/verify`, `GET /identity` |
| Optimizer | vector store and derived structure (kNN, boundary, coherence, drift) | Vector Store; Coherence Profile | `POST /store/ingest`, `POST /store/delete`, `POST /store/sync`, `POST /optimize/trigger`, `POST /boundary/recompute`, `PUT /coherence/config` | `POST /store/query`, `GET /store/status`, `GET /store/sync`, `GET /optimize/{status,metrics}`, `GET /boundary`, `GET /coherence/{profile,profile/history,phases,orphans}` |
| Delivery | distribution: delta streams, firmware OTA bundles, delivery-image metadata | Delivery Image; Firmware Bundle | (none listed) | `GET /delivery/image`, `GET /delta/history`, `GET /delta/stream` (SSE, 501 placeholder) |
| Sensing (supporting) | sensor loop (10 Hz), 45-dim embedding, drift, reflex arc, actuators | Sensor Loop; Reflex Arc | `PUT /sensor/embedding/config`, `POST /sensor/actuator/fire/{name}`, `PUT /sensor/reflex/rules` (all paired) | the `/sensor/*` GETs in section 4 |
| Platform (generic) | boot, thermal, gadget, TLS, rate-limit, pairing, mTLS, seccomp | Pairing Session; Rate-Limit Ledger; Thermal Governor; Boot Attestation | pairing, thermal writes | pairing status, thermal reads |
| Operator | guide HTML, `/pair` UI, `/demo/*`, `/profiles` | — | — | "Not safety-critical; SDKs MAY ignore." |

All paths are under `/api/v1`.

---

## 4. Wire protocol (verbatim from ADR-0002)

Source: `cognitum-one/sdks` `docs/adr/0002-seed-wire-protocol.md` — Status: Accepted, Date: 2026-04-22, Scope: cross-cutting (sdks/node, sdks/python, sdks/rust). Lines 7-308 follow.

### Context

All three SDKs need one canonical description of the HTTP contract exposed by
the Cognitum Seed so that the Node, Python, and Rust implementations stay in
lock-step. The seed code is the ground truth
(`seed/src/cognitum-agent/src/http.rs`,
`seed/src/cognitum-agent/src/rate_limit.rs`,
`seed/docs/seed/api-reference.md`), but nothing in the SDK tree currently
describes what the SDKs MUST implement.

As of today, **no SDK implements this protocol**. They implement the Cloud
control plane at `https://api.cognitum.one` (see ADR-0011). This ADR is the
target contract for the Seed-direct modules that each SDK MUST add.

### Decision

Every SDK that wants to talk to a Seed MUST conform to the protocol below
verbatim. Where the seed's behavior and its docs disagree, the seed wins;
where the seed's behavior and this ADR disagree, this ADR wins and the seed
is a bug.

#### Transport

| Aspect | Value | Source |
|--------|-------|--------|
| Scheme | `https` (self-signed TLS on port 8443). A plain HTTP listener on port 80 also serves the same router but MUST NOT be used by SDKs. | `seed/docs/seed/api-reference.md:3-4`, live probe on 169.254.42.1 |
| Default host | `169.254.42.1` (USB gadget) or `cognitum.local` (mDNS) | `seed/docs/seed/sdk-guide.md:9-13` |
| TLS verification | Disabled by default for `169.254.42.1` / `cognitum.local`; MUST be enabled when a custom `trust_root` is supplied. | `seed/docs/seed/api-reference.md:544-547` |
| HTTP version | HTTP/1.1, keep-alive on by default | `seed/src/cognitum-agent/src/http.rs:102-108` |
| Max request body | 64 KB for most endpoints, 16 MB for `/firmware/*` and `/upgrade/*` | `seed/src/cognitum-agent/src/http.rs:82-83` |
| Compression | None on either direction | implicit in `http.rs` |

#### Transport posture

Normalizes the intentional HTTP/2 divergence across SDKs. The seed itself
is HTTP/1.1 only (`seed/src/cognitum-agent/src/http.rs:102-108`); the
posture below governs SDK-side client construction for both seed and
cloud transports.

| Aspect | Canonical posture | SDK-specific note |
|--------|------------------|-------------------|
| HTTP/2 | Opt-in per-client. Default OFF to keep TLS handshake visible and interop with self-signed seed certs simple. | Node uses `undici.Agent({ allowH2: false })` by default; opt-in via `new Client({ http2: true })` (planned `src/seed/transport.ts`; current cloud client at `sdks/node/src/client.ts:67` uses bare `fetch` which is undici H1 in Node 20). Python uses `httpx.Client(http2=False)` by default (`sdks/python/cognitum/_http.py:64-72`); opt-in via `Client(http2=True)` (requires `h2` extra). Rust uses `reqwest::ClientBuilder::http2_prior_knowledge()` only when explicitly called; today `sdks/rust/src/client.rs:74-77` takes the reqwest default (HTTP/1.1 with h2 negotiated via ALPN if the server advertises it). |
| HTTP/1.1 keep-alive | ON | All three SDKs keep connection pools — Node via `undici.Agent`, Python via `httpx.Client` (`sdks/python/cognitum/_http.py:64`), Rust via `reqwest::Client` (`sdks/rust/src/client.rs:74`). No per-request tear-down. |
| Connection pooling | Per-client, not process-global | Per-client agent/limits — credential lifetime isolation (see cross-cutting ADR-0007). Today all three SDKs already construct one HTTP client per SDK instance: Node at `sdks/node/src/client.ts:16-32`, Python at `sdks/python/cognitum/_http.py:56-72`, Rust at `sdks/rust/src/client.rs:68-84`. |
| Timeouts | Connect 5s / read 30s / total 60s (streams uncapped) | All three SDKs expose these as a `timeouts: {connect, read, total}` builder arg. Today only a single total timeout is honored (Node `DEFAULT_TIMEOUT = 30_000` at `sdks/node/src/client.ts:12`; Python `timeout: float = 30.0` at `sdks/python/cognitum/_http.py:60`; Rust `DEFAULT_TIMEOUT_SECS: u64 = 30` at `sdks/rust/src/client.rs:19`); split phases are tracked for the 0.2 bump. |
| Retry on connect-fail | YES — counted as one attempt, respects the ADR-0005 budget | All three. Node retry loop at `sdks/node/src/client.ts:61-167`, Python at `sdks/python/cognitum/_http.py:82-121`, Rust retry in the shared request helper at `sdks/rust/src/client.rs:145-210`. |
| Redirects | Disabled (the seed never 3xx-redirects; a redirect indicates a misconfigured proxy) | All three SDKs set `max_redirects=0`. Node/undici rejects 3xx by default when `redirect` is unset on `fetch`; Python `httpx.Client(follow_redirects=False)` is the default (currently relied on implicitly at `sdks/python/cognitum/_http.py:64`); Rust MUST add `.redirect(reqwest::redirect::Policy::none())` to the builder at `sdks/rust/src/client.rs:74-77` (tracked — reqwest defaults to following up to 10 redirects). |

Rationale — HTTP/2 stays off by default because the seed's TLS
handshake is easier to inspect with curl/Wireshark when only one ALPN
protocol is on the wire, and because every SDK must interop with a
self-signed cert whose ALPN list is the easiest thing to get wrong. On
Rust the posture is `http2_prior_knowledge()`-only rather than "enable
H2" because reqwest's default H2 upgrade path requires the server to
advertise `h2` via ALPN; the seed's self-signed cert omits that, so the
only deterministic way to speak H2 to a seed is to skip negotiation
entirely — and we only do that when the caller explicitly asks.

#### URI structure

- Every Seed endpoint is under `/api/v1/`.
- Two free-form UIs are also served: `/` (device guide) and `/cog-store`.
  SDKs MUST NOT depend on the HTML pages.
- Path segments use snake_case for resources and lower-kebab for enums
  (`optimize`, `sensor`, `coherence`, `thermal`, `custody`, `witness`,
  `boundary`, `delivery`, `delta`, `pair`, `identity`, `status`).

#### Methods

| Method | Usage |
|--------|-------|
| `GET` | All queries. Idempotent, safe, cacheable by `Cache-Control` only when the seed sets it (it does not today). |
| `POST` | Command + mutation. Writes. |
| `PUT` | Replace a named config document (e.g. `/sensor/embedding/config`, `/thermal/config`, `/coherence/config`). |
| `DELETE` | Unpair (`DELETE /api/v1/pair/{client_name}`). |
| `OPTIONS` | CORS preflight, returns the headers below. |

#### Request headers

| Header | When | Value |
|--------|------|-------|
| `Content-Type` | Any body present | `application/json` (binary RVF only on `/store/sync` body) |
| `Accept` | Recommended | `application/json` |
| `X-Pairing-Token` | All writes and paired-tier reads | Opaque token returned by `POST /api/v1/pair`. `seed/docs/seed/api-reference.md:335` |
| `X-Signature` / `X-Signed` | Reserved for future request signing | Not used by any SDK today. Allowed by CORS at `seed/src/cognitum-agent/src/http.rs:148`. |
| Client cert | Lockdown only | mTLS; the seed matches on CN. `seed/src/cognitum-agent/src/http.rs:18-24` |

#### Response headers (always present)

```
Content-Type: application/json
Connection: keep-alive | close
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS
Access-Control-Allow-Headers: Content-Type, Authorization, X-Signature, X-Signed
```

`seed/src/cognitum-agent/src/http.rs:145-153`

#### Status codes (canonical mapping)

| Code | Meaning | SDK error (see ADR-0004) |
|------|---------|--------------------------|
| 200 | Success | — (returns `T`) |
| 202 | Accepted (async op started) | — (returns `T` or `()`) |
| 204 | No content | — (returns `()`) |
| 400 | Bad request / malformed JSON | `ValidationError` |
| 403 | Forbidden: `"not paired"` or pairing required or mTLS missing | `AuthError` |
| 404 | Unknown endpoint or resource | `NotFoundError` |
| 405 | Method not allowed | `ValidationError` |
| 429 | Rate limited (paced by GCRA; `retry_after_us` in body) | `RateLimitError` |
| 500 | Internal | retry, then `ApiError` |
| 501 | Not implemented (SSE placeholders) | `NotImplementedError` (new) |
| 503 | Service unavailable (lockdown in progress) | retry, then `ApiError` |

`seed/docs/seed/api-reference.md:526-536`.

#### Response envelope

There is **no** envelope. Successful responses are the resource JSON directly.
Error responses are always:

```json
{ "error": "short human-readable message" }
```

`seed/src/cognitum-agent/src/http.rs:136-137`.

#### Authentication tiers

| Tier | How to reach | Rate | Notes |
|------|-------------|------|-------|
| Unpaired | No pairing token | 10 burst / 2 sustained req/s | GETs under `/status`, `/identity`, most read endpoints |
| Paired | `X-Pairing-Token` header valid | 100 burst / 20 sustained req/s | Unlocks all writes except those gated by lockdown |
| Localhost | Source IP in `127.0.0.0/8` or `::1` | 1000 burst / 200 sustained req/s | Only reachable from the seed itself |
| Lockdown + mTLS | Valid client cert under lockdown | Same as paired | Required in lockdown; supplements (not replaces) pairing |

`seed/src/cognitum-agent/src/rate_limit.rs:27-40`,
`seed/docs/seed/security-model.md:165-171`.

#### Pairing flow

1. `GET /api/v1/pair/status` → `{paired, client_count, pairing_window_open, window_remaining_secs}`.
2. If not paired, `POST /api/v1/pair` with `{ "client_name": "..." }` within
   a 30-second window. Returns a token.
3. Subsequent writes send `X-Pairing-Token: <token>`.
4. `DELETE /api/v1/pair/{client_name}` to unpair.

`seed/docs/seed/api-reference.md:61-87`.

#### Endpoint inventory (71 SDK-facing endpoints — v0.20.0 stable surface)

> **Synced to seed v0.20.0** (`seed/src/cognitum-agent/Cargo.toml:3`, tag
> `v0.20.0`, commit `5cd1e65`). v0.20.0 adds `POST /api/v1/ota/check-now`
> and enumerates the previously undocumented OTA/Firmware group.
> The groups below sum to 71 (9+6+5+3+3+4+17+5+13+6). Earlier revisions
> of this ADR cited 69 and miscounted Custody as 8.

##### Endpoint-count methodology

The 71 count is the **SDK-facing stable surface**: endpoints SDKs MUST
expose typed helpers for. The seed dispatch table in
`seed/src/cognitum-agent/src/api.rs` carries ~78 statically-routed
entries plus dynamic patterns; the delta is intentional.

- **Excluded** (present in the seed, not SDK-facing): dynamic `/apps/*`
  paths, mesh admin paths (`/network/mesh/*` beyond `status`), wifi
  setup (`/wifi/*`), peer probes (`/peers`, `/swarm`, `/cluster`),
  per-client-name pair paths (`/pair/{name}` is counted once as a
  templated endpoint under Pairing), and free-form UI routes (`/`,
  `/cog-store`, `/guide`).
- **Recount procedure**: on every seed release, sum the per-group
  counts in this section. They MUST equal the headline (71 today)
  until a new endpoint or group is added.
- **New endpoint in an already-wrapped group**: increment that group's
  count AND the headline.
- **New group** (like OTA/Firmware in v0.20.0): decide case-by-case
  whether SDKs MUST wrap it. If yes, add a group subsection and bump
  the total; if no, record the exclusion in the list above.

SDKs MUST expose typed helpers for the endpoints listed below. Grouped by
bounded context (see `docs/adr/ddd/seed-domain.md`).

##### Custody (9)
- `GET /api/v1/status` (cross-cutting; also surfaces optimizer/delivery stats)
- `GET /api/v1/identity`
- `GET /api/v1/witness/chain`
- `POST /api/v1/witness/verify`
- `GET /api/v1/custody/epoch`
- `POST /api/v1/custody/witness`
- `POST /api/v1/custody/sign`
- `POST /api/v1/custody/verify`
- `GET /api/v1/custody/attestation`

##### Optimizer — vector store (6)
- `GET /api/v1/store/status`
- `POST /api/v1/store/ingest`
- `POST /api/v1/store/query`
- `POST /api/v1/store/delete`
- `GET /api/v1/store/sync` (binary RVF)
- `POST /api/v1/store/sync` (binary RVF push)

##### Optimizer — analysis (5)
- `GET /api/v1/optimize/status`
- `POST /api/v1/optimize/trigger`
- `GET /api/v1/optimize/metrics`
- `GET /api/v1/boundary`
- `POST /api/v1/boundary/recompute`

##### Delivery (3)
- `GET /api/v1/delivery/image`
- `GET /api/v1/delta/stream` (501 today)
- `GET /api/v1/delta/history`

##### Pairing (3)
- `GET /api/v1/pair/status`
- `POST /api/v1/pair`
- `DELETE /api/v1/pair/{client_name}`

##### Demo / profiles (4)
- `GET /api/v1/demo/coherence`
- `POST /api/v1/demo/ingest-sample`
- `GET /api/v1/profiles`
- `POST /api/v1/profiles`

##### Sensor (17) — ADR-041
- `GET /api/v1/sensor/list`
- `GET /api/v1/sensor/latest/{name}`
- `GET /api/v1/sensor/stream` (501 today)
- `GET /api/v1/sensor/store/status`
- `GET /api/v1/sensor/gpio/pins`
- `GET /api/v1/sensor/embedding/latest`
- `GET /api/v1/sensor/embedding/config`
- `PUT /api/v1/sensor/embedding/config` (paired)
- `GET /api/v1/sensor/drift/status`
- `GET /api/v1/sensor/drift/history`
- `GET /api/v1/sensor/actuators`
- `POST /api/v1/sensor/actuator/fire/{name}` (paired)
- `GET /api/v1/sensor/reflex/rules`
- `PUT /api/v1/sensor/reflex/rules` (paired)
- `GET /api/v1/sensor/coprocessor/status`
- `GET /api/v1/sensor/coprocessor/latest`
- plus device/channel probes not publicly catalogued yet

##### Temporal coherence (5) — ADR-042
- `GET /api/v1/coherence/profile`
- `GET /api/v1/coherence/profile/history`
- `GET /api/v1/coherence/phases`
- `GET /api/v1/coherence/orphans`
- `PUT /api/v1/coherence/config` (paired)

##### Thermal (13) — ADR-043
- `GET /api/v1/thermal/{state,governor,telemetry,silicon-profile,accuracy,dvfs-profile,turbo,coherence,config,stats}`
- `PUT /api/v1/thermal/config` (paired)
- `POST /api/v1/thermal/characterize` (paired)
- `POST /api/v1/thermal/boost` (paired)

##### OTA / Firmware (6) — v0.20.0
- `POST /api/v1/upgrade/apply` (paired; raw binary up to 16 MB)
- `GET  /api/v1/upgrade/check` (versions, capabilities, OTA config summary)
- `GET  /api/v1/ota/config`
- `POST /api/v1/ota/config` (paired; enable/disable, channel, interval)
- `POST /api/v1/ota/check-now` (paired; **new in v0.20.0**) — forces an
  immediate manifest fetch + apply check. Returns 200 immediately with
  `{triggered, message, check_interval_secs, channel}`. Returns 409 if
  `ota.config.enabled=false`. Runs asynchronously; poll
  `GET /api/v1/upgrade/check` for `last_check_epoch` / `last_update_version`.
  Ref: `seed/src/cognitum-agent/src/api.rs:4774-4804`.
- `GET  /api/v1/ota/log`

#### Streaming

Two endpoints (`/api/v1/delta/stream`, `/api/v1/sensor/stream`) advertise
Server-Sent Events but return 501 today. SDKs MUST ship typed stream handles
that raise `NotImplementedError` when the seed returns 501, so the call site
doesn't change when the seed ships SSE (tracked as OQ-3).

#### Pagination

None. Every list endpoint returns the full result. SDKs SHOULD document this
and NOT invent client-side paging.

### Consequences

#### Positive

- One table per resource, one source of truth.
- SDKs can generate code from this document (future: OpenAPI).
- Cross-SDK parity auditable via a single test vector list.

#### Negative

- Every new seed endpoint requires an update here and three SDK changes.
- The seed is allowed to evolve; this ADR needs a revision workflow.

### Alternatives considered

| Option | Why rejected |
|--------|--------------|
| Publish an OpenAPI spec in `seed/` | Out of scope for this work. Future ADR. |
| Let each SDK reverse-engineer the API | Guaranteed drift; already visible as Rust using Bearer while Node/Python use X-API-Key. |
| Generate SDKs from a single IDL | Good long-term, but premature. |

Source for everything in section 4 above: `cognitum-one/sdks` `docs/adr/0002-seed-wire-protocol.md:7-308`.

### 4.1 Quick reference distilled from ADR-0002 [analysis]

| Item | Value | ADR-0002 lines |
|---|---|---|
| Base URL (USB) | `https://169.254.42.1:8443/api/v1` | 30-33, 67 |
| Base URL (mDNS) | `https://cognitum.local:8443/api/v1` | 33 |
| Plain HTTP | port 80, same router, "MUST NOT be used by SDKs" | 32 |
| TLS | self-signed; verification disabled by default for `169.254.42.1` / `cognitum.local` | 34 |
| HTTP version | HTTP/1.1, keep-alive | 35 |
| Max request body | 64 KB; 16 MB for `/firmware/*` and `/upgrade/*` | 36 |
| Compression | none in either direction | 37 |
| Redirects | the seed never sends 3xx | 53 |
| Request content type | `application/json` (binary RVF only on `/store/sync`) | 88 |
| Auth header | `X-Pairing-Token: <token>` | 90 |
| CORS | `Access-Control-Allow-Origin: *`; allowed headers `Content-Type, Authorization, X-Signature, X-Signed` | 96-102 |
| Success body | the resource JSON directly, no envelope | 126 |
| Error body | `{ "error": "short human-readable message" }` | 127-131 |
| Rate limiter | GCRA per IP; 429 body may carry `retry_after_us` (microseconds) | 117, 137-145 |
| Pairing window | 30 seconds | 150 |
| Pagination | none | 286-287 |
| Streaming | `/delta/stream` and `/sensor/stream` advertise SSE, return 501 | 279-282 |

Observation: the CORS allow-list quoted at ADR-0002 lines 96-102 contains `Authorization` but not `X-Pairing-Token`, although `X-Pairing-Token` is the header the ADR tells SDKs to send. The ADR does not comment on this. See section 17 (item C-2) for the related `Authorization: Bearer` contradiction.

---

## 5. Endpoint inventory with auth tier and SDK coverage [analysis]

This table restates the 71-endpoint list of ADR-0002 (section 4) one endpoint per row and adds two columns. Nothing here is taken from the device.

How the "Auth" column was derived, and its limits:

- **allowlist** = the endpoint is in the "WiFi-read allowlist" table of ADR-0003 (section 7): readable on a paired seed from WiFi without a token. ADR-0003 calls `GET /api/v1/status` "always allowed".
- **paired** = ADR-0002 marks the endpoint "(paired)" explicitly, or it is a POST/PUT/DELETE and ADR-0002 says a paired token "Unlocks all writes" while ADR-0003 says "Any write (POST/PUT/DELETE) or any read not on this list still requires the pairing token on WiFi".
- **read** = a GET that is neither marked "(paired)" nor on the allowlist. ADR-0002 puts "most read endpoints" in the unpaired tier; ADR-0003 says such a read "still requires the pairing token on WiFi". The ADRs do not say what happens on the USB link (`169.254.42.1`), which ADR-0003 calls a "trusted path". So: expect it to work without a token over USB, and to need a token over WiFi — but this is an inference from two sentences, not a per-endpoint statement by Cognitum.
- The two POSTs that are semantically reads (`POST /store/query`, `POST /witness/verify`, `POST /custody/verify`) are marked "paired (POST)" because of the blanket write rule; the ADRs do not single them out.
- Under **lockdown** every paired call additionally needs an mTLS client certificate (ADR-0002 "Authentication tiers", ADR-0003).

"SDK" column: **yes** = wrapped by all three published SDKs (Node, Python, Rust) at v0.3.0/v0.4.0; **no** = not wrapped by any of them (verified by reading `sdks/python/cognitum/seed/resources/`, and by grepping `/api/v1` in `sdks/node/src/seed` and `sdks/rust/src/seed`).

| # | Group | Method | Path (under `/api/v1`) | Auth (derived) | SDK | Notes from the ADRs |
|---|---|---|---|---|---|---|
| 1 | Custody | GET | `/status` | allowlist ("always allowed") | yes (`client.status()`) | "cross-cutting; also surfaces optimizer/delivery stats"; returns `roles` |
| 2 | Custody | GET | `/identity` | allowlist (since v0.10.15) | yes (`client.identity()`) | device id + Ed25519 public key |
| 3 | Custody | GET | `/witness/chain` | allowlist | yes (`witness.chain()`) | "Read-only integrity log" |
| 4 | Custody | POST | `/witness/verify` | paired (POST) | no | |
| 5 | Custody | GET | `/custody/epoch` | allowlist | yes (`custody.epoch()`) | |
| 6 | Custody | POST | `/custody/witness` | paired | no | |
| 7 | Custody | POST | `/custody/sign` | paired | no | returns an Ed25519 signature (ADR-0007) |
| 8 | Custody | POST | `/custody/verify` | paired (POST) | no | |
| 9 | Custody | GET | `/custody/attestation` | read | no | measured-boot hash chain |
| 10 | Optimizer — store | GET | `/store/status` | allowlist ("Counters only, not contents") | yes (`store.status()`) | |
| 11 | Optimizer — store | POST | `/store/ingest` | paired | yes (`store.ingest()`) | never auto-retried |
| 12 | Optimizer — store | POST | `/store/query` | paired (POST) | yes (`store.query()`) | "a read with a body"; SDKs mark it idempotent |
| 13 | Optimizer — store | POST | `/store/delete` | paired | no | soft delete |
| 14 | Optimizer — store | GET | `/store/sync` | read | no | binary RVF; `?since_epoch=N` (ADR-0016a) |
| 15 | Optimizer — store | POST | `/store/sync` | paired | no | binary RVF push with `source_device_id`, `source_epoch` (ADR-0016a) |
| 16 | Optimizer — analysis | GET | `/optimize/status` | read | no | |
| 17 | Optimizer — analysis | POST | `/optimize/trigger` | paired | no | |
| 18 | Optimizer — analysis | GET | `/optimize/metrics` | read | no | |
| 19 | Optimizer — analysis | GET | `/boundary` | read | no | MinCut report |
| 20 | Optimizer — analysis | POST | `/boundary/recompute` | paired | no | |
| 21 | Delivery | GET | `/delivery/image` | read | no | |
| 22 | Delivery | GET | `/delta/stream` | read | no | "501 today"; but see section 17 C-6 |
| 23 | Delivery | GET | `/delta/history` | read | no | |
| 24 | Pairing | GET | `/pair/status` | allowlist (since v0.10.15) | yes (`pair.status()`) | |
| 25 | Pairing | POST | `/pair` | open pairing window required | yes (`pair.create()`) | body `{ "client_name": "..." }`; returns a token |
| 26 | Pairing | DELETE | `/pair/{client_name}` | paired | yes (`pair.delete()`) | unpair |
| 27 | Demo / profiles | GET | `/demo/coherence` | read | no | "SDKs MAY ignore" |
| 28 | Demo / profiles | POST | `/demo/ingest-sample` | paired | no | |
| 29 | Demo / profiles | GET | `/profiles` | read | no | |
| 30 | Demo / profiles | POST | `/profiles` | paired | no | |
| 31 | Sensor | GET | `/sensor/list` | read | no | ADR-041 (private) |
| 32 | Sensor | GET | `/sensor/latest/{name}` | read | no | |
| 33 | Sensor | GET | `/sensor/stream` | read | no | "501 today" |
| 34 | Sensor | GET | `/sensor/store/status` | read | no | |
| 35 | Sensor | GET | `/sensor/gpio/pins` | read | no | |
| 36 | Sensor | GET | `/sensor/embedding/latest` | read | no | 45-dim sensor embedding |
| 37 | Sensor | GET | `/sensor/embedding/config` | read | no | |
| 38 | Sensor | PUT | `/sensor/embedding/config` | paired (explicit) | no | |
| 39 | Sensor | GET | `/sensor/drift/status` | read | no | Page-Hinkley + ADWIN + Reservoir ESN |
| 40 | Sensor | GET | `/sensor/drift/history` | read | no | |
| 41 | Sensor | GET | `/sensor/actuators` | read | no | |
| 42 | Sensor | POST | `/sensor/actuator/fire/{name}` | paired (explicit) | no | |
| 43 | Sensor | GET | `/sensor/reflex/rules` | read | no | |
| 44 | Sensor | PUT | `/sensor/reflex/rules` | paired (explicit) | no | |
| 45 | Sensor | GET | `/sensor/coprocessor/status` | read | no | |
| 46 | Sensor | GET | `/sensor/coprocessor/latest` | read | no | |
| 47 | Sensor | — | "plus device/channel probes not publicly catalogued yet" | — | no | the ADR counts 17 but names 16 paths |
| 48 | Temporal coherence | GET | `/coherence/profile` | read | no | ADR-042 (private) |
| 49 | Temporal coherence | GET | `/coherence/profile/history` | read | no | |
| 50 | Temporal coherence | GET | `/coherence/phases` | read | no | |
| 51 | Temporal coherence | GET | `/coherence/orphans` | read | no | |
| 52 | Temporal coherence | PUT | `/coherence/config` | paired (explicit) | no | |
| 53-62 | Thermal | GET | `/thermal/state`, `/thermal/governor`, `/thermal/telemetry`, `/thermal/silicon-profile`, `/thermal/accuracy`, `/thermal/dvfs-profile`, `/thermal/turbo`, `/thermal/coherence`, `/thermal/config`, `/thermal/stats` | read | no | ADR-043 (private); ten GETs written as one brace-expansion in the ADR |
| 63 | Thermal | PUT | `/thermal/config` | paired (explicit) | no | |
| 64 | Thermal | POST | `/thermal/characterize` | paired (explicit) | no | |
| 65 | Thermal | POST | `/thermal/boost` | paired (explicit) | no | |
| 66 | OTA / Firmware | POST | `/upgrade/apply` | paired (explicit) | no | "raw binary up to 16 MB" |
| 67 | OTA / Firmware | GET | `/upgrade/check` | read | no | "versions, capabilities, OTA config summary"; exposes `last_check_epoch`, `last_update_version` |
| 68 | OTA / Firmware | GET | `/ota/config` | allowlist | yes (`ota.config()`) | |
| 69 | OTA / Firmware | POST | `/ota/config` | paired (explicit) | no | "enable/disable, channel, interval" |
| 70 | OTA / Firmware | POST | `/ota/check-now` | paired (explicit) | yes (`ota.check_now()`) | new in v0.20.0; 200 with `{triggered, message, check_interval_secs, channel}`; 409 if `ota.config.enabled=false`; asynchronous |
| 71 | OTA / Firmware | GET | `/ota/log` | allowlist | no | |

Mesh observability endpoints wrapped by the SDKs but **not** part of the 71 (ADR-0002 explicitly excludes "peer probes (`/peers`, `/swarm`, `/cluster`)" and mesh admin paths "beyond `status`"):

| Method | Path | Auth (derived) | SDK | Source |
|---|---|---|---|---|
| GET | `/network/mesh/status` | allowlist | yes (`mesh.status()`) | ADR-0003 allowlist; ADR-0016a §Context |
| GET | `/peers` (alias `/swarm/peers`) | not on the ADR-0003 allowlist; Python `resources/mesh.py:7-9` claims "All four endpoints are part of the seed's WiFi-read allowlist" | yes (`mesh.peers()`) | ADR-0016a §Context, §D8 |
| GET | `/swarm/status` | same remark | yes (`mesh.swarm_status()`) | ADR-0016a |
| GET | `/cluster/health` | same remark | yes (`mesh.cluster_health()`) | ADR-0016a |
| POST | `/peers/sync` | paired | no | ADR-0016a: "registers the caller as a peer" |

Count check: the ADR says the groups "sum to 71 (9+6+5+3+3+4+17+5+13+6)". Custody 9, store 6, analysis 5, delivery 3, pairing 3, demo 4, sensor 17 (16 named + unnamed probes), coherence 5, thermal 13 (10 GET + 3 writes), OTA 6 = 71.

---

## 6. Endpoints on the device that are outside the 71 [analysis]

ADR-0002 states the seed's dispatch table "carries ~78 statically-routed entries plus dynamic patterns" and lists what it deliberately leaves out: "dynamic `/apps/*` paths, mesh admin paths (`/network/mesh/*` beyond `status`), wifi setup (`/wifi/*`), peer probes (`/peers`, `/swarm`, `/cluster`), per-client-name pair paths ... and free-form UI routes (`/`, `/cog-store`, `/guide`)." The following paths are mentioned somewhere in Cognitum's public repositories. None of them has a public schema; the "Source" column says exactly where the path appears. Paths that appear only in user-filed issue reports are flagged as such.

| Path | Method(s) | What the source says | Source |
|---|---|---|---|
| `/` | GET | "device guide" HTML | sdks ADR-0002:68 |
| `/guide` | GET | first-run guide; "walks you through pairing the Seed with your local account" | support `README.md:43`, `docs/getting-started.md:15-21` |
| `/store` | GET | cog store UI | support `docs/getting-started.md:25` |
| `/cog-store` | GET | cog store UI (ADR name) | sdks ADR-0002:68 |
| `/mesh` | GET | UI to enable the local WiFi mesh | support `docs/getting-started.md:31` |
| `/ca.crt` | GET | the Seed's CA certificate (over HTTP) | support `docs/troubleshooting.md:20` |
| `/openapi.json` | GET | "Full OpenAPI spec: available at `http://169.254.42.1/openapi.json` on a running seed" | support `docs/api.md:26` |
| `/mcp` | (MCP over HTTP) | MCP server; USB `http://169.254.42.1/mcp`, WiFi `https://<seed-ip>:8443/mcp` | plugin `cognitum-seed/.mcp.json`, `cognitum-seed/README.md:38-49` |
| `/api/v1/apps` | GET | list installed cogs | sdks ADR-0003 allowlist; plugin `plugins/*/commands/*.md` |
| `/api/v1/apps/installed` | GET | "installed cogs" | support `docs/api.md:11` |
| `/api/v1/apps/available` | GET | "cogs in the store" | support `docs/api.md:12`; sdks ADR-0003 allowlist |
| `/api/v1/apps/install` | POST | body `{"id":"<cog-id>"}`; seed downloads the ARM binary | support `docs/api.md:13`, `docs/esp32-onboarding.md:140-141`; plugin |
| `/api/v1/apps/:id` | DELETE | uninstall | support `docs/api.md:14` |
| `/api/v1/apps/<id>/start`, `/stop` | POST | start / stop a cog | support `docs/esp32-onboarding.md:148-149`; plugin |
| `/api/v1/apps/<id>/logs` | GET | recent output; `?lines=N` | support `docs/esp32-onboarding.md:164`; plugin |
| `/api/v1/apps/<id>/data-source` | POST | body `{"source_id":"esp32-udp"}` | support `docs/esp32-onboarding.md:144-145` |
| `/api/v1/apps/<id>/console` | POST | body `{"command":"--once"}` | plugin `plugins/*/commands/*.md` |
| `/api/v1/apps/<id>/manifest` | GET | cog manifest | plugin |
| `/api/v1/apps/<id>/config` | GET, PUT | "keyed config knobs" | plugin |
| `/api/v1/pair/window` | POST | open a pairing window; trusted paths only, or an already-authed admin since v0.20.0 | sdks ADR-0003:93-105 |
| `/api/v1/pair/clients` | GET | list paired clients | plugin `cognitum-seed/README.md:67`, skill `seed-troubleshoot`; support issue #25 |
| `/api/v1/security/status` | GET | "auth posture" | plugin `cognitum-seed/README.md:68` |
| `/api/v1/boot/measurements` | GET | "measured boot chain" | plugin skill `seed-troubleshoot` |
| `/api/v1/wifi/status`, `/wifi/scan` | GET | WiFi state / scan | plugin `commands/seed-wifi.md`; support issue #61 (title) |
| `/api/v1/wifi/connect` | POST | plugin doc sends `{"ssid","psk"}`; a user report says the device expects `{"ssid","password"}` | plugin `commands/seed-wifi.md`; plugin issue #5 |
| `/api/v1/firmware/status` | GET | active slot (A/B), pending update | plugin `commands/seed-status.md`, `seed-ota.md` |
| `/api/v1/firmware/update` | POST | "start the download" | plugin `commands/seed-ota.md` |
| `/api/v1/upgrade/status` | GET | poll OTA progress | plugin `commands/seed-ota.md` |
| `/api/v1/thermal/turbo` | POST | body `{"enabled":true}` or `{"enabled":false}`; "Privileged" | plugin `commands/seed-thermal.md` (the ADR lists only `GET /thermal/turbo` and `POST /thermal/boost`) |
| `/api/v1/store/vectors/{id}` | GET | one vector with metadata | plugin `commands/seed-store.md` |
| `/api/v1/store/graph/neighbors/{id}` | GET | nearest neighbours | plugin `commands/seed-store.md` |
| `/api/v1/store/truncate-confirm` | POST | appears in an issue title only | support issue #13 (title) |
| `/api/v1/cognitive/snapshot`, `/cognitive/status` | GET | "cognitive container"; 404 if the build lacks the `cognitive-container` feature | plugin `commands/seed-snapshot.md` |
| `/api/v1/sync/stats` | GET | "sync delta counters" | plugin `commands/seed-cluster.md` |
| `/api/v1/peers/sync` | POST | paired; registers the caller as a peer | sdks ADR-0016a |
| `/api/v1/swarm/peers` | GET | alias of `/peers` | sdks ADR-0016a |
| `/api/v1/network/mesh/join`, `/password`, `/auto` | — | "SEED-side mesh join commands" | sdks ADR-0016a §D8 |
| `/api/v1/mesh/disable`, `/enable`, `/peers` | — | "overlay-control routes ... operator tooling" | sdks ADR-0016a §D8 |
| `/api/v1/mesh/status`, `/mesh/join` | GET, POST | "peer list, connectivity" / "join an existing mesh" | support `docs/api.md:18-19` |
| `/api/v1/mesh/send` | POST | appears in an issue title only | support issue #28 (title) |
| `/api/v1/factory-reset` | — | "Or use the `/api/v1/factory-reset` endpoint" (method not stated) | support `docs/faq.md:13` |
| `/firmware/*` | — | request bodies up to 16 MB | sdks ADR-0002:36 |

Source repositories: `cognitum-one/sdks`, `cognitum-one/support`, `cognitum-one/cognitum-claude-plugin`. The cog endpoints are documented in more depth in `22-support-firmware-plugin-cogs.md`.

---

## 7. Authentication and signing model (verbatim from ADR-0003)

Source: `cognitum-one/sdks` `docs/adr/0003-cross-cutting-auth-model.md` — Status: Accepted (with open question OQ-1), Date: 2026-04-22.

### Context

The SDKs speak to two endpoints:

1. **Cloud control plane** at `https://api.cognitum.one` (commerce, fleet,
   brain, MCP).
2. **Seed direct** at `https://<seed-host>:8443/api/v1/*`.

Each has a different auth model, and today the three SDKs disagree on how
to send the cloud key:

| SDK | File | Header used |
|-----|------|------------|
| Node | `sdks/node/src/client.ts:48` | `X-API-Key: <key>` |
| Python | `sdks/python/cognitum/_http.py:68` | `X-API-Key: <key>` |
| Rust | `sdks/rust/src/client.rs:161` | `Authorization: Bearer <key>` |

This is an inconsistency bug. This ADR locks the answer and specifies every
auth mode the SDKs MUST support.

### Decision

#### Cloud auth: `X-API-Key`

`X-API-Key: <key>` is canonical because:

- Two of three SDKs already implement it.
- The cloud API is served by Firebase Cloud Functions, which conventionally
  read custom headers server-side and would treat `Authorization: Bearer`
  differently from a static API key.
- `X-API-Key` cannot be accidentally forwarded by an HTTP proxy that strips
  `Authorization` headers.
- Flipping to `Authorization: Bearer` would imply RFC-6750 Bearer-Token
  semantics (JWT / OAuth scope) which the cloud API does not implement —
  a static API key masquerading as a Bearer token is a documentation and
  security-audit hazard.
- The seed uses a separate `X-Pairing-Token` header for its own auth, so
  the "one `Authorization` header" argument doesn't apply: the two surfaces
  already split cleanly.

**Action**: Rust SDK MUST switch to `X-API-Key` (`sdks/rust/src/client.rs:161`).
Keep Bearer support behind a configuration flag for a deprecation window
(2 minor releases).

#### Seed auth: pairing token, optionally mTLS

- **Unpaired read** — no auth header required for GET endpoints listed as
  public in ADR-0002.
- **Paired write** — `X-Pairing-Token: <token>`, obtained from
  `POST /api/v1/pair` inside a 30-second window.
- **Lockdown** — an mTLS client certificate is additionally required (the
  seed validates the CN, see `seed/src/cognitum-agent/src/http.rs:20-24`).
  The pairing token is still required on top of mTLS.

The SDK exposes three credential types:

| Credential | Carries | Required for |
|-----------|---------|--------------|
| `ApiKey(String)` | `X-API-Key` on cloud requests | cloud (all) |
| `PairingToken(String)` | `X-Pairing-Token` on seed requests | seed writes |
| `ClientCert { cert_pem, key_pem }` | TLS client auth | lockdown seed |

All three are opaque strings inside the SDK; we do not parse them.

##### WiFi-read allowlist (seed v0.20.0)

On a paired seed, the following endpoints are readable from WiFi **without**
a pairing token. SDKs MAY issue these from any network path without first
resolving credentials. Source:
`seed/src/cognitum-agent/src/api.rs:392-400`.

| Endpoint | Note |
|----------|------|
| `GET /api/v1/status` | Core health — always allowed |
| `GET /api/v1/identity` | Added in v0.10.15 (#39) |
| `GET /api/v1/pair/status` | Added in v0.10.15 (#39) |
| `GET /api/v1/witness/chain` | Read-only integrity log |
| `GET /api/v1/custody/epoch` | |
| `GET /api/v1/store/status` | Counters only, not contents |
| `GET /api/v1/apps` / `GET /api/v1/apps/available` | |
| `GET /api/v1/ota/config` / `GET /api/v1/ota/log` | |
| `GET /api/v1/network/mesh/status` | |

Any **write** (POST/PUT/DELETE) or any **read not on this list** still
requires the pairing token on WiFi.

##### `/pair/window` override (seed v0.20.0)

`POST /api/v1/pair/window` was historically restricted to trusted paths
(localhost, USB-Ethernet, Setup WiFi AP) or to LAN first-setup on unpaired
devices. v0.20.0 adds a third acceptance path: an **already-authed admin**
(valid bearer/pairing token or mTLS client cert) may open a new pairing
window from any network path, including regular WiFi. This lets a paired
client add another client without needing physical-layer access. Source:
`seed/src/cognitum-agent/src/api.rs:4452-4471`.

SDKs MUST NOT attempt to open a pairing window without either (a) being on
a trusted path or (b) presenting an existing admin credential. The seed's
403 error body distinguishes the two cases.

#### Request signing (`X-Signature` / `X-Signed`)

The seed already allows these headers via CORS
(`seed/src/cognitum-agent/src/http.rs:148`) but does not enforce them.
Reserved for a future ADR. SDKs MUST NOT set them.

#### Credential provisioning

SDKs MUST support the following resolution order for the cloud API key,
in this order:

1. Explicit `apiKey` / `api_key` / `ClientConfig.api_key` constructor arg.
2. `COGNITUM_API_KEY` environment variable.
3. Error (`AuthError(reason=no_credentials)` — see ADR-0004) before the
   first network call. MUST fail at client construction, never at first
   request.

For pairing tokens, the resolution order is:

1. Explicit `pairing_token` / `pairingToken` constructor arg.
2. `COGNITUM_SEED_TOKEN` environment variable (canonical spelling — SDKs
   MUST accept this). The legacy `COGNITUM_SEED_PAIRING_TOKEN` MAY be
   honoured as a soft alias for one MINOR release with a deprecation
   warning; remove in the following MINOR. Python ADR-0009 cites
   `COGNITUM_SEED_PAIRING_TOKEN`, Rust/Node implementations use
   `COGNITUM_SEED_TOKEN` — the latter is canonical; Python must migrate.
3. Pair at client-open time if `auto_pair = true` AND a fresh window is open.
   Otherwise leave `pairing_token = None` and let the first write fail with
   `AuthError(reason=not_paired)` so the caller can initiate pairing
   explicitly.

SDKs MUST NOT persist tokens to disk unless the caller opts in via a
`TokenStore` interface.

#### Redaction

Every log path in every SDK MUST redact:

- `X-API-Key`, `Authorization`, `X-Pairing-Token` header values.
- URL query parameters named `token`, `api_key`, `apiKey`.
- Response bodies that include `clientSecret` (Stripe, returned by
  `POST /orders`).

### Consequences

#### Positive

- A single conformance test vector can verify cloud auth across SDKs.
- Lockdown-capable mTLS is explicit and opt-in.

#### Negative

- Rust SDK needs a breaking (or deprecating) change.
- Implementing mTLS on Node requires `undici` agents; on Python, `httpx`
  supports it out of the box; on Rust, `reqwest` requires the
  `rustls-tls-manual-roots` or `native-tls` feature.

### Alternatives considered

| Option | Why rejected |
|--------|--------------|
| Standardise on `Authorization: Bearer` | Would require breaking Node + Python; cloud backend already reads `X-API-Key`. |
| Support both headers silently | Encourages drift; the ADR's job is to close it. |
| Derive a JWT per request | Cloud backend doesn't consume JWTs; out of scope. |

### Compliance

- Conformance test: call `/health` with each SDK and confirm the outbound
  request carries `X-API-Key`. Run in CI.
- Lint / grep rule: CI fails if `Authorization: Bearer` appears in SDK
  sources (with a narrow allow-list for deprecation path).

Source for section 7 above: `cognitum-one/sdks` `docs/adr/0003-cross-cutting-auth-model.md:7-177`.

### 7.1 Pairing and auth, step by step [analysis]

Assembled only from ADR-0002 "Pairing flow", ADR-0003 and ADR-0007; exact wire shapes come from the Python SDK tests (`sdks/python/tests/seed/unit/test_seed_client_loop.py:73-101`).

1. `GET /api/v1/pair/status` returns

   ```json
   {"paired": false, "client_count": 0, "pairing_window_open": true, "window_remaining_secs": 25}
   ```

2. A pairing window must be open. It lasts 30 seconds (ADR-0002, ADR-0003, ADR-0007, DDD glossary). `POST /api/v1/pair/window` opens one; it is accepted only from "trusted paths (localhost, USB-Ethernet, Setup WiFi AP)", from LAN during first setup on an unpaired device, or (since v0.20.0) from an already-authenticated admin on any path. The ADRs do not describe a physical button; the plugin documentation does (see section 17, C-3).
3. `POST /api/v1/pair` with body `{"client_name": "<name>"}` returns (shape used by the Python and Rust SDKs and their tests)

   ```json
   {"paired": true, "token": "tok", "client_name": "tester"}
   ```

4. Every later write carries `X-Pairing-Token: <token>`. Reads on the WiFi-read allowlist need no token.
5. `DELETE /api/v1/pair/{client_name}` unpairs (the Python test mocks a `204` response).
6. Three consecutive auth failures from one IP get that IP blocked for five minutes (trust score, section 10). SDKs stop at the third failure themselves.
7. In lockdown, an mTLS client certificate (matched on CN) is required in addition to the token.

---

## 8. Error taxonomy (verbatim from ADR-0004)

Source: `cognitum-one/sdks` `docs/adr/0004-cross-cutting-error-taxonomy.md` — Status: Accepted, Date: 2026-04-22.

### Context

Each SDK has diverged slightly in how it maps HTTP failures to exception /
result types:

| Concern | Node (`errors.ts`) | Python (`errors.py`) | Rust (`error.rs`) |
|---------|-------------------|----------------------|-------------------|
| Base type | `CognitumError extends Error` | `CognitumError(Exception)` | `enum Error` |
| Auth | `AuthError` (401/403) | `AuthError` (401/403) | `Error::Auth(String)` — UNAUTHORIZED only |
| Rate limit | `RateLimitError { retryAfterMs }` | `RateLimitError { retry_after_seconds }` | `Error::RateLimit { retry_after_ms }` |
| Validation | `ValidationError` (400/422) | `ValidationError` (400/422) | `Error::Validation(String)` |
| Not found | `NotFoundError` (404) | `NotFoundError` (404) | `Error::NotFound(String)` |
| Generic API | `CognitumError("SERVER_ERROR", status)` | `CognitumError("http_{status}")` | `Error::Api { code, message }` |
| Transport | `CognitumError("NETWORK_ERROR")` | `CognitumError("Transport error: …")` | `Error::Reqwest(reqwest::Error)` |
| Timeout | `CognitumError("TIMEOUT")` | (surfaced as transport) | (surfaced via reqwest) |

Gaps: Rust does not distinguish 403 from 401; no SDK defines a
`NotImplementedError` for the 501 seed streams (ADR-0002); no SDK distinguishes
a trust-score-blocked 403 from a permission-based 403.

### Decision

All three SDKs MUST expose the following closed taxonomy, named identically
modulo each language's conventions:

| SDK class / variant | HTTP trigger | Semantics |
|---------------------|--------------|-----------|
| `CognitumError` / `Error` (base) | — | Anything SDK-level. Always caught by `catch Error`. |
| `AuthError` / `Error::Auth { reason }` | 401, 403 "not paired", 403 pairing window closed | Caller must re-authenticate or re-pair. Carries a `reason` enum: `NoCredentials`, `InvalidCredentials`, `NotPaired`, `PairingWindowClosed`, `LockdownMTlsRequired`, `TrustScoreBlocked`. |
| `RateLimitError` / `Error::RateLimit { retry_after_ms, tier }` | 429 | `tier: "unpaired" \| "paired" \| "localhost" \| "lockdown"`; `retry_after_ms` always present (defaults 1000). |
| `ValidationError` / `Error::Validation { field?, message }` | 400, 405, 422 | Client-side issue. Optional `field` when the seed returns a structured body. |
| `NotFoundError` / `Error::NotFound { resource? }` | 404 | Unknown endpoint or missing resource. |
| `NotImplementedError` / `Error::NotImplemented { endpoint }` | 501 | SDK shim for SSE placeholder endpoints; carries the path. |
| `ConflictError` / `Error::Conflict` | 409 | **Reserved / future** — no seed endpoint produces 409 today (confirmed v0.20.0); cloud `POST /orders` is the expected first producer. SDKs MUST declare the class/variant so a future producer doesn't need a new taxonomy version, but MAY skip conformance tests until a producer exists. Trigger: first endpoint returning 409 in either the seed API reference or the cloud OpenAPI. |
| `ServiceUnavailableError` / `Error::Unavailable { retry_after_ms? }` | 503 | Transient; retriable per ADR-0005. |
| `ApiError` / `Error::Api { status, code?, message }` | any other 5xx / unknown 4xx | Generic pass-through with raw fields. |
| `NetworkError` / `Error::Network { cause }` | TCP / TLS / DNS / connection refused | Retriable per ADR-0005. |
| `TimeoutError` / `Error::Timeout { phase }` | Per-request timeout | `phase: "connect" \| "read" \| "total"`. Retriable. |
| `ParseError` / `Error::Parse { expected, got }` | JSON parse / schema mismatch | Never retriable. Always a bug on one side. |

`AuthError.reason` is a string enum so it crosses the wire
(logging, telemetry, CLI display) without language-specific reflection.

**Canonical names (all three SDKs MUST spell these identically, modulo
language case convention — Python uses `UPPER_SNAKE` enum members with
`str` values, Node uses `snake_case` string literals, Rust uses
`PascalCase` enum variants with `#[serde(rename_all = "snake_case")]`):**

| Reason (wire form) | Trigger | Reference |
|--------------------|---------|-----------|
| `no_credentials` | Missing API key / pairing token at construction | ADR-0003 §Credential provisioning |
| `invalid_credentials` | 401 or 403 with no more specific signal | seed 401 default |
| `not_paired` | 403 body contains "not paired" | seed 403 pairing check |
| `pairing_window_closed` | 403 body contains "window" | seed `/pair/window` gate |
| `lockdown_mtls_required` | 403 body contains "lockdown" or "mTLS" | ADR-0007 §Lockdown |
| `trust_score_blocked` | Client-side after 3 auth failures | ADR-0007 §Trust-score |

Cross-SDK conformance test (ADR-0003 §Compliance) MUST assert that all three
SDKs emit the same wire-form reason string for the same 403 body.

#### Payload extraction rules

- Error message MUST be the seed's `{"error":"..."}` body when present,
  else the HTTP reason phrase, else the status code.
- Preserve the raw response body at `error.rawBody` / `.raw_body` for
  troubleshooting.
- Preserve the request-local `correlation_id` (the SDK generates a UUIDv4
  per request if the server does not echo one) at `error.correlationId`.

#### Stacks and causes

- Node: `CognitumError` MUST set `cause` (ES2022) when wrapping another
  error, so `error.cause` is inspectable.
- Python: use `raise SDK_ERR from underlying_exc` (already done in
  `cognitum/_http.py:93`).
- Rust: use `#[source]` on the wrapped variant (Rust SDK uses `thiserror`).

#### Load-bearing check (OQ-7)

Every non-reserved variant has at least one producer today:

| Variant | Producer today | Verified |
|---------|----------------|---------|
| `AuthError` | seed 401/403, cloud 401 | yes |
| `RateLimitError` | seed 429 (GCRA), cloud 429 (Firebase) | yes |
| `ValidationError` | seed 400/405/422, cloud 400 | yes |
| `NotFoundError` | seed 404, cloud 404 | yes |
| `NotImplementedError` | seed 501 on SSE placeholders (version-dependent) | partial — v0.20.0 `/delta/stream` returns 200 JSON instead of 501 (see OQ-3) |
| `ConflictError` | **none today** — reserved for cloud `POST /orders` (see row above) | no |
| `ServiceUnavailableError` | seed 503 during lockdown activation | unverified in CI; exercised by integration only |
| `ApiError` | any other 5xx / unknown 4xx | yes (catch-all) |
| `NetworkError` | TCP/TLS/DNS/refused | yes |
| `TimeoutError` | per-request timeout | yes |
| `ParseError` | JSON decode failure | yes |

Variants with "no" / "unverified" are kept because the taxonomy is a
closed enum and adding one is a breaking change; the cost of defining
them up front is one extra class per SDK and zero runtime cost. Removing
`ConflictError` would require re-sequencing the enum when the cloud
`orders` endpoint lands.

#### What is NOT a distinct error type

- 2xx-with-error-body: if a seed endpoint ever returns 200 with
  `{"error":"..."}`, that is a seed bug, not an SDK error type.
- Retry exhaustion: surface the last underlying error (e.g. `RateLimitError`
  or `NetworkError`), NOT a wrapper "retries exhausted". The call site can
  tell from the number of attempts via telemetry / logs.

### Consequences

#### Positive

- Callers can write `catch RateLimitError` or `if let Error::RateLimit {..}`
  with identical semantics across languages.
- CLI and logging layers can render `auth.reason` uniformly.

#### Negative

- Rust `Error` gains new variants — breaking for consumers in public crates.
  Mitigation: mark enum `#[non_exhaustive]` from day one.
- Node `AuthError` gains a `reason` field — non-breaking addition.

### Compliance

- Cross-SDK conformance test: "fetch `/does-not-exist`" must yield
  `NotFoundError` in all three SDKs.
- Cross-SDK conformance test: "hit an unpaired write" must yield
  `AuthError(reason=NotPaired)`.
- Lint: forbid `throw new Error(...)` / `raise Exception(...)` / `panic!`
  in `client.ts|_http.py|client.rs` — everything must use the taxonomy.

Source for section 8 above: `cognitum-one/sdks` `docs/adr/0004-cross-cutting-error-taxonomy.md:7-137`.

Error body examples that appear in the SDK tests and in issue reports (the envelope is always `{"error": "..."}`):

```json
{"error": "not paired"}
{"error": "pairing window closed"}
{"error": "lockdown: mTLS required"}
{"error": "rate limited — retry after 1s"}
{"retry_after_us": 1500000}
{"error":"Bearer token required for WiFi access. Pair via USB first."}
```

The first five are fixtures in `cognitum-one/sdks` `sdks/python/tests/seed/unit/test_seed_errors.py:139-189` (they show the strings the SDK keys on, not captured device output). The last one is device output quoted in `cognitum-one/support` issue #26 (firmware 0.22.5 / 0.22.7, HTTP 401).

---

## 9. Retry, rate limiting and backoff (verbatim from ADR-0005)

Source: `cognitum-one/sdks` `docs/adr/0005-cross-cutting-retry-backoff.md` — Status: Accepted, Date: 2026-04-22.

### Context

The seed paces requests with GCRA
(`seed/src/cognitum-agent/src/rate_limit.rs:70-138`) and returns 429 with
`retry_after_us` in the body when the caller exceeds burst or sustained
rate. The cloud API uses a conventional `Retry-After` header.

Current SDK retry policies disagree in small but observable ways:

| SDK | Max retries | Base backoff | Jitter | Retry-After honoured? |
|-----|-------------|--------------|--------|-----------------------|
| Node | 3 | `1s * 2^attempt`, cap 16 s | no | yes (seconds or date, `client.ts:180-195`) |
| Python | 3 | `0.5s * 2^attempt`, cap 30 s | no | yes, `max(backoff, header)` (`_http.py:100-113`) |
| Rust | 3 | `500ms * 2^(attempt-1)` | no | yes, overrides backoff (`client.rs:197-215`) |

No SDK uses jitter, and the Node SDK's 1-second base will thunder-herd after
a brief outage.

### Decision

#### Retriable outcomes

| Outcome | Retriable? | Notes |
|---------|-----------|-------|
| `NetworkError` (DNS/TCP/TLS) | yes | |
| `TimeoutError` on connect | yes | |
| `TimeoutError` on read after body bytes received | **no** for non-idempotent methods | see below |
| 429 `RateLimitError` | yes, bounded by budget | |
| 500, 502, 503, 504 | yes | |
| 501 `NotImplementedError` | no | |
| Any `AuthError`, `ValidationError`, `NotFoundError`, `ConflictError`, `ParseError` | no | |

#### Idempotency rule

For `GET`, `HEAD`, `DELETE` and `PUT`, all failures above are retriable.
For `POST`, retry is allowed only when the failure occurred **before** the
request body was accepted (connection refused, TLS failure, write error) or
when the response is 429 or 503 with `Retry-After`. This matches Stripe's
idempotency philosophy and is the only safe default without idempotency keys.

#### Caller-attested idempotency (opt-in)

Some `POST` endpoints are semantically idempotent even though they're
POSTs (e.g. `POST /api/v1/store/query` — a read with a body). SDKs MUST
expose a per-request opt-in for the caller to attest this:

| SDK | Surface |
|-----|---------|
| Node | `client.post(path, body, { idempotent: true })` |
| Python | `http.request("POST", path, json=..., idempotent=True)` |
| Rust | `RequestBuilder::idempotent(true)` (or resource method attests internally, e.g. `store.query`) |

When `idempotent=true`, the retry loop treats the call like a `PUT` for
retry eligibility. SDKs MUST NOT default `idempotent=true` on any endpoint
that mutates state. Resource implementations MAY set `idempotent=true`
internally for known-safe POSTs (e.g. `store.query`); they MUST NOT do so
for `store.ingest`, `store.delete`, `pair`, or any other mutating call.

Server-side `Idempotency-Key` headers are out of scope until the seed or
cloud honours them (tracked OQ-10; resolved 2026-04-22 — deferred).

#### Backoff formula

```
delay_ms(attempt) = min(
    cap_ms,
    max(
        server_hint_ms,                     # Retry-After if present
        base_ms * 2 ** attempt + jitter
    )
)
```

- `base_ms = 500`
- `cap_ms = 30000` (30 s)
- `jitter = uniform(0, base_ms)` — equal-jitter
- `attempt` starts at 0

Rationale: 500 ms base + equal-jitter is AWS's standard recommendation; 30 s
cap matches Python's current behavior and is long enough to ride out a
lockdown activation but short enough to fail fast on real outages.

#### Budget

| Knob | Default | Rationale |
|------|---------|-----------|
| `maxRetries` | 3 | Node, Python, Rust all converge on 3 |
| `maxElapsedMs` | 60_000 | Hard ceiling; independent of `maxRetries` |
| `timeoutMs` | 30_000 | Single attempt |

SDKs MUST track total elapsed time across retries and stop once
`maxElapsedMs` is exceeded, even if `maxRetries` remain.

#### 429 handling (seed specific)

The seed returns JSON bodies on 429 containing either
`retry_after_us` (microseconds) or no hint; `Retry-After` header may or may
not be set. Resolution order for `server_hint_ms` (this is the canonical
contract; per-SDK ADRs MUST implement it verbatim — Node per ADR-0015b §6
`parseSeedRetryAfter`, Python per ADR-0013b §6 `parse_retry_after`, Rust
per ADR-0014b §6.3 `parse_retry_after_ms`):

1. `Retry-After` header in seconds (integer or float).
2. `Retry-After` header as HTTP-date — delta from now.
3. `retry_after_us / 1000` from JSON body.
4. Regex match `/retry after\s+([0-9]+(?:\.[0-9]+)?)\s*s/i` on JSON body's
   `error` field — captures the seed's english-language rate-limit message
   shape `"rate limited — retry after 1s"`.
5. Fall through to the computed exponential backoff.

Additionally, after 3 consecutive 429s on the same credential, the SDK
SHOULD surface a log-level warning: the seed is likely about to IP-block
the caller (see `seed/src/cognitum-agent/src/rate_limit.rs:140-178`).

#### Cloud control-plane 429

Cloud responses always set `Retry-After`. Treat as above, dropping the
JSON-body path.

#### Observability

Every retry MUST increment an internal counter and emit a log record at
`debug` level with: `attempt`, `next_delay_ms`, `reason`, `url`
(path only, never full URL because of query tokens).

### Consequences

#### Positive

- Cross-SDK behavior becomes predictable under load.
- Equal-jitter prevents synchronised reconnect storms after an outage.
- Idempotency rule closes the "retry double-charged order" foot-gun.

#### Negative

- Python SDK needs to widen its retriable set (currently only
  `{429, 500, 503}`, see `_http.py:18`); it should add 502 and 504.
- Node SDK needs to change base from 1 s to 500 ms.
- Rust SDK needs to add jitter.

### Alternatives considered

| Option | Why rejected |
|--------|--------------|
| Retry every POST unconditionally | Unsafe without idempotency keys on the server side. |
| Circuit breaker | Premature optimisation; SDK consumers rarely need it. |
| Full jitter (`uniform(0, backoff)`) | Saves no real traffic vs equal-jitter; marginally less predictable. |

### Compliance

- Unit test in each SDK: 10 parallel requests into a mock that returns 429
  must converge after bounded delay with variance consistent with
  equal-jitter.
- Conformance test: send an unauthenticated write to `/api/v1/store/ingest`
  and verify that no retries are attempted (AuthError is non-retriable).

Source for section 9 above: `cognitum-one/sdks` `docs/adr/0005-cross-cutting-retry-backoff.md:7-161`.

### 9.1 Rate-limit tiers in one place [analysis]

From ADR-0002 "Authentication tiers" (section 4) and the DDD model (section 3):

| Tier | How reached | Burst | Sustained | Notes |
|---|---|---|---|---|
| Unpaired | no pairing token | 10 | 2 req/s | |
| Paired | valid `X-Pairing-Token` | 100 | 20 req/s | |
| Localhost | source IP in `127.0.0.0/8` or `::1` | 1000 | 200 req/s | "Only reachable from the seed itself" |
| Lockdown + mTLS | valid client cert under lockdown | same as paired | same as paired | |

Algorithm: GCRA, per IP, "256 IP LRU" (DDD §2.5). A 429 body may carry `retry_after_us`. After 3 consecutive 429s on the same credential the SDK "SHOULD surface a log-level warning: the seed is likely about to IP-block the caller". The SDK's own live-test file paces itself at about one request per second "to respect the seed's 20/s sustained cap (polite, not a hard limit ...)" (`sdks/python/tests/seed/integration/test_seed_live.py:8-9`).

---

## 10. Security model (verbatim from ADR-0007)

Source: `cognitum-one/sdks` `docs/adr/0007-cross-cutting-security-model.md` — Status: Accepted, Date: 2026-04-22. The ADR describes itself as "the SDK-side half of the security contract; the seed-side half lives in `seed/docs/seed/security-model.md`" (private).

### Context

The seed documents a sophisticated defense model
(`seed/docs/seed/security-model.md`): immutable squashfs root, DICE identity,
measured-boot witness chain, GCRA rate limiting with trust score,
two-mode operation (dev / lockdown), Ed25519 OTA signing, behavioral
attestation. None of this is reflected in the SDKs.

We need to specify what the SDKs do (and do NOT do) on the user's behalf to
avoid undermining the seed's model. This ADR is the SDK-side half of the
security contract; the seed-side half lives in
`seed/docs/seed/security-model.md`.

### Decision

#### TLS

- Seed requests go over HTTPS to port 8443. The seed presents a self-signed
  cert today (`seed/docs/seed/api-reference.md:544-547`).
- SDKs MUST accept the self-signed cert for the **default** hosts
  `169.254.42.1`, `[fe80::...%*]`, `cognitum.local` and only those. For any
  other host, TLS verification MUST be on and the caller MUST supply a
  `trust_root: bytes | Path` of CA PEM material.
- "Just disable TLS verification" is NOT a public knob. A `dangerously_insecure`
  flag exists for local debugging and MUST log a warning on every request
  while active.
- mTLS is supported via `ClientCert { cert_pem, key_pem }` (see ADR-0003).

##### Common TLS-pinning interface (all SDKs)

Each SDK MUST expose a constructor surface that accepts the following five
inputs, named per language convention but semantically equivalent. The
mechanism (rustls verifier, undici `Agent.connect`, httpx `verify=` /
`SSLContext`) is per-SDK; the contract below is shared:

| Input | Type | Required when | Effect |
|-------|------|---------------|--------|
| `host` | string | always | Used to decide default-host-pinning. |
| `trust_root` | PEM bytes or path | non-default host | Builds a CA store for standard verification. |
| `client_cert` | `{cert_pem, key_pem}` | lockdown / mTLS | Attaches TLS client auth. |
| `pinned_sha256` (optional) | 32 bytes | caller pins a specific self-signed leaf | Enforced post-handshake via fingerprint comparison. |
| `dangerously_insecure` | bool | local debug only | Disables verification; MUST log a warning per request. |

**Fail-fast rule**: the SDK MUST refuse to build a client for a non-default
host with no `trust_root` and no `dangerously_insecure=true`. Failure MUST
surface as `ValidationError` / `ConfigError` at construction, NEVER at first
request. This preserves the "open-world unverified TLS can't happen by
accident" invariant.

Node-specific shape: `undici.Agent({ connect: { ca, checkServerIdentity, cert, key } })`.
Python-specific shape: `SeedPinnedVerifier(host, ca_bundle, pinned_sha256)`
feeding `httpx.Client(verify=...)`.
Rust-specific shape: custom `rustls::client::ServerCertVerifier`
(`PinnedSeedVerifier`) + `reqwest::Client::builder().use_preconfigured_tls(...)`.
See ADR-0015b §5, ADR-0013b §5.1, ADR-0014d §5.2–5.3 for the realisations.

#### Cloud TLS

The cloud plane uses a public CA, so no custom trust root is ever needed.
The SDK MUST NOT expose `dangerously_insecure` for `api.cognitum.one`.

#### Credentials in memory

- API keys, pairing tokens, and private key PEM material live in process
  memory only.
- SDKs MUST NOT log or print credential values.
- On Python, use `str` (immutable) — avoid passing credentials through
  mutable `bytearray`. On Rust, the key is `String` but MUST be wrapped in
  a newtype implementing `Debug` as `"<redacted>"` (e.g. `secrecy::SecretString`).
  On Node, typed getters MUST NOT serialize credentials through `JSON.stringify`.

##### Cross-SDK redaction contract

Every SDK MUST scrub the following from any log path, any `Error::Display` /
`Error.toString()`, any `Debug` / `repr()`:

1. Headers: `X-API-Key`, `Authorization`, `X-Pairing-Token`, `X-Signature`,
   `X-Signed`, `Cookie` — replace value with `<redacted>` (case-insensitive).
2. URL query params named `token`, `api_key`, `apiKey` — replace value.
3. Response-body keys: `clientSecret`, `client_secret` — replace value.
4. Any user-named env var ending in `_TOKEN`, `_KEY`, `_SECRET` that the SDK
   echoes during error surfacing.

Mechanism is per-SDK (Python uses regex, Node uses a `redactHeaders()`
helper + `Object.entries` walker, Rust uses `SecretString` + manual `Debug`
impls). A CI grep rule in each SDK MUST fail the build if any of these
fields escape unredacted via `console.log` / `print()` / `println!()` /
`JSON.stringify`. See ADR-0015b §7 (Node), ADR-0013b §7.1 (Python),
ADR-0014b §7 (Rust) for the realisations.

#### Pairing flow safety

- The seed's pairing window is 30 seconds — the SDK MUST NOT attempt to hold
  the window open by polling.
- The SDK MUST NOT auto-pair without a caller-provided `client_name`.
- On successful pairing, the token MUST be handed back to the caller via the
  return value. SDKs MUST NOT persist it.
- When `TokenStore` is opt-in, it receives `set(client_name, token)` /
  `get(client_name)` / `delete(client_name)` and the user-chosen backend
  (OS keychain, file, memory) owns persistence.

#### Signature verification (future)

The seed reserves `X-Signature` / `X-Signed` request headers
(`seed/src/cognitum-agent/src/http.rs:148`) but does not yet enforce them.
This ADR says:

- Today: SDKs do not sign requests.
- Future (out of scope): when the seed starts requiring request signing,
  SDKs will accept a `request_signer: fn(&Request) -> String` callback and
  attach `X-Signature` / `X-Signed`.

#### Response verification

- `POST /api/v1/custody/sign` returns an Ed25519 signature. The caller
  typically passes this back to `POST /api/v1/custody/verify`. SDKs
  SHOULD NOT reimplement verification locally — the witness chain is
  cross-checkable against `GET /api/v1/witness/chain`.
- When the cloud plane issues a Stripe `clientSecret`, the SDK MUST treat
  it as `X-API-Key`-tier sensitive (redact, no log, no `Debug`).

#### Lockdown awareness

- SDKs MAY call `GET /api/v1/status` on connect and expose
  `status.paired`, `status.roles` to the caller. There is no current
  `lockdown: bool` in `/status`; callers discover lockdown by the seed
  requiring mTLS on the next write.
- On failure with `AuthError(LockdownMTlsRequired)`, the SDK message MUST
  include the phrase "lockdown active" so users can search docs.

#### Trust-score protection

The seed blocks an IP after 3 auth failures for 5 minutes
(`seed/src/cognitum-agent/src/rate_limit.rs:140-178`). All three SDKs MUST:

- NOT retry past 2 auth failures on the same credential.
- Raise `AuthError(TrustScoreBlocked)` on the third.
- Log a hint: "trust-score block imminent; stop retrying".

State lives on the client instance (per-credential counter); the SDK MUST NOT
persist it across processes. Tracked OQ-9 — resolved 2026-04-22, closing; all
three SDKs MUST implement before 1.0 (ADR-0006 §"1.0 criteria").

#### What the SDK explicitly does NOT do

- Does not implement request signing (today).
- Does not verify the measured-boot chain locally.
- Does not validate OTA firmware bundles — that's the seed's job.
- Does not cache pairing tokens on disk.
- Does not trust `api.cognitum.one` to proxy to a seed — all seed-direct
  traffic is point-to-point.

### Consequences

#### Positive

- One rule set auditable across SDKs.
- Default-deny TLS for non-default hosts prevents accidental open-world
  unverified TLS.

#### Negative

- Supporting mTLS adds a per-language dependency footprint (see ADR-0010
  for Rust specifics).
- Telling callers "no disk persistence" irritates users who want
  drop-in tokens. `TokenStore` is the escape hatch.

### Compliance

- Grep rule in CI: `console.log(.*apiKey|api_key|token|signature)` and
  equivalents fail the build.
- Integration test: instantiate client with `host = "example.com"` and no
  `trust_root` → MUST raise a configuration error before the first request.

Source for section 10 above: `cognitum-one/sdks` `docs/adr/0007-cross-cutting-security-model.md:7-179`.

### 10.1 What is publicly known about the device-side security features [analysis]

Only the following fragments are public (all from the ADR set; the seed's own `security-model.md` is private):

| Feature | Public statement | Source |
|---|---|---|
| Immutable root | "immutable squashfs root"; "One of two A/B squashfs firmware images. Active slot is immutable." | ADR-0007:9-13; DDD glossary "Slot" |
| DICE identity | "Device Compound Identifier — Ed25519 keypair KDF'd from `SHA-256(secret ‖ kernel ‖ slot)`"; Device ID is a "UUIDv4 derived from DICE identity on first boot. Stable for firmware lifetime; regenerated on firmware update." | DDD glossary |
| Measured boot | "Boot-time hash chain (kernel → slot → agent → store → API) exposed as `custody/attestation`." | DDD glossary |
| Witness chain | "Append-only Ed25519-signed ledger of custody events. Parent-hashed for tamper evidence."; each seed has its own chain, not federated | DDD glossary; ADR-0016a §D4 |
| Rate limiting | GCRA per IP, tiers in section 9.1 | ADR-0002; DDD §2.5 |
| Trust score | "Per-IP credit adjusted by auth outcomes; 3 failures → 5-minute block." | DDD glossary; ADR-0007 |
| Two modes | "two-mode operation (dev / lockdown)" | ADR-0007:9-13 |
| Lockdown | "One-way operational hardening: mTLS required, SFTP disabled, USB storage removed."; 503 "Service unavailable (lockdown in progress)"; no `lockdown: bool` in `/status` — "callers discover lockdown by the seed requiring mTLS on the next write"; client cert matched on CN | DDD glossary; ADR-0002 status table; ADR-0007 "Lockdown awareness"; ADR-0003 |
| OTA signing | "Ed25519 OTA signing"; firmware bundle "signed by the build key (Ed25519); in lockdown, additionally signed by device-specific key" | ADR-0007:9-13; DDD §2.3 |
| Behavioural attestation | named only ("behavioral attestation") | ADR-0007:13 |
| Request signing | `X-Signature` / `X-Signed` reserved, not enforced, SDKs must not send them | ADR-0003; ADR-0007 |
| seccomp, WASM sandboxing | named as Platform concerns / non-goals of the SDK domain | DDD §2 diagram, §7 |

---

## 11. Versioning and firmware compatibility (verbatim from ADR-0006)

Source: `cognitum-one/sdks` `docs/adr/0006-cross-cutting-versioning.md` — Status: Accepted, Date: 2026-04-22.

### Context

Three moving parts, three release cadences:

| Artefact | Version today | Scheme | Source |
|---------|---------------|--------|--------|
| Node SDK | `0.1.3` | SemVer | `sdks/node/package.json:3` |
| Python SDK | `0.1.0` | SemVer | `sdks/python/pyproject.toml:8` |
| Rust SDK | `0.1.0` | SemVer | `sdks/rust/Cargo.toml:3` |
| Seed firmware | `v0.20.0` | SemVer | `seed/src/cognitum-agent/Cargo.toml:3` (authoritative; `seed/README.md:24` still advertises the older `v0.10.11.5` tag — known lag) |
| Wire API | `v1` via `/api/v1/*` | Major segment only | `seed/docs/seed/api-reference.md:3-5` |
| Cloud API | implicit `v1` (no prefix) | — | `sdks/node/src/client.ts:10-11` |

Without a written policy, SDK consumers cannot reason about
"does my SDK still work against firmware v0.11?".

### Decision

#### SDKs use SemVer 2.0.0 strictly

For each SDK, the version encodes the SDK's public API, not the server's:

- **MAJOR** — breaking change to a public SDK type or method.
- **MINOR** — additive SDK change, new resources, new optional fields.
- **PATCH** — bug fix, doc-only change, dependency bump with no API impact.

The SDK version in `package.json` / `pyproject.toml` / `Cargo.toml` MUST
advance together across the three SDKs for any cross-cutting ADR change.
Independent fixes bump independently.

Pre-1.0 (all three SDKs today): the "breaking change" promise is relaxed.
MINOR is allowed to break. First 1.0 release ships once the criteria below
are met.

#### 1.0 criteria (resolves OQ-8)

An SDK MAY cut a 1.0 release when all of the following are true. Each item
is a boolean gate; partial satisfaction is still pre-1.0:

1. **Seed-direct module shipped** — `SeedClient` / `seed` submodule / `seed`
   feature exists and covers the endpoints marked "Phase 1" in ADR-0011
   §"Rollout phasing". Cloud-only release is necessarily pre-1.0.
2. **Error taxonomy complete** — all non-reserved variants from ADR-0004
   are produced at least once by a conformance test; `AuthReason`
   enum is wired with the canonical names from ADR-0004.
3. **Cross-SDK conformance green** — the three SDKs pass the shared test
   vectors for: auth-header, 429 retry-after parsing (header + body),
   401/403 → `AuthError(reason=...)` mapping, 404 → `NotFoundError`,
   501 → `NotImplementedError`. Run in CI.
4. **TLS pinning contract** — ADR-0007 §"Common TLS-pinning interface"
   implemented, including the fail-fast rule for non-default hosts.
5. **Redaction contract** — ADR-0007 §"Cross-SDK redaction contract" test
   harness green; CI grep rules for `console.log(.*api_key)` /
   `println!.*token` / `print(.*api_key)` enforced.
6. **Trust-score protection** — ADR-0007 §"Trust-score protection"
   implemented in all three SDKs.
7. **Forward-compat round-trip** — unknown-field test: an extra JSON field
   on every response type survives round-trip via the SDK's `extras` /
   `Forward` / `#[serde(flatten)]` mechanism.
8. **Compatibility matrix published** — `README.md` of each SDK documents
   the seed firmware range tested against for that SDK version.
9. **No open MINOR-breaking fixes against a prior release** — i.e. the last
   0.x.y MINOR did NOT need a follow-up breaking fix within one month.
10. **Deprecation windows closed** — no `@deprecated` / `#[deprecated]` /
    `DeprecationWarning` symbols with a removal target earlier than 1.0.

OQ-3 (SSE streams) and OQ-5 (request signing) are explicitly NOT 1.0 gates;
both ship typed placeholders and are allowed to remain 501 / unused at 1.0.

#### Wire API uses URL-prefix major versioning

- Today: `/api/v1/*`.
- A breaking change to a seed endpoint MUST be introduced as a parallel
  `/api/v2/*` route and `/api/v1/*` MUST remain for at least one MINOR
  firmware release.
- SDKs hard-code the `v1` prefix inside transport code and expose
  `baseUrl` / `base_url` only down to the host:port level. The prefix is
  NOT user-configurable; changing it is an SDK MAJOR bump.

#### Cloud API follows the same rule

Paths on `api.cognitum.one` have no version prefix today, but any breaking
change MUST move to `/v2/*` and the SDK MUST gate it behind a MAJOR bump.

#### Firmware-compatibility matrix

Every SDK `README.md` MUST include a compatibility matrix of the form:

| SDK version | Seed firmware | Cloud API | Status |
|-------------|--------------|-----------|--------|
| 0.1.x | v0.10.x | any | supported |
| 0.2.x | v0.11.x | v1 | planned |

The matrix is maintained on PRs that touch `sdks/*/src/` or
`seed/docs/seed/api-reference.md`.

#### Server-side capability discovery

`GET /api/v1/status` returns `roles` and is effectively the capability
fingerprint today. SDKs MAY call it at client-open time to verify the seed
ships the roles the SDK expects. When the seed adds a `capabilities` array
in a future release, SDKs MUST prefer that to `roles`.

#### Deprecation process

A public SDK symbol or seed endpoint enters deprecation only when:

1. A replacement exists.
2. The deprecation is called out in the SDK `CHANGELOG.md`.
3. The symbol emits a runtime warning (once per process).
4. At least one MINOR release elapses before removal in the next MAJOR.

#### Unknown-field forward compatibility

All SDK response types MUST tolerate unknown JSON fields without failing:

- Node: `interface`s are already permissive.
- Python: dataclasses created via `typing.get_type_hints` + explicit `.get()`
  on the parse path; never `**kwargs` into a frozen class.
- Rust: `#[serde(default)]` + `#[serde(other)]` on catch-all fields; closed
  enums become `#[non_exhaustive]` with a `Unknown(String)` variant.

This means a seed that introduces `status.witness_chain_length` (as the live
device already does today — see live `/api/v1/status` response, which has
this field while `seed/docs/seed/api-reference.md:30-42` does not document
it) does NOT break any SDK.

### Consequences

#### Positive

- Consumers of the SDK can read `package.json` or `Cargo.toml` alone to
  predict breaking behavior.
- The seed team is free to evolve endpoints within `v1` as long as they
  stay additive.

#### Negative

- Three coordinated releases for cross-cutting changes. Mitigation: one
  PR touches all three.
- Unknown-field tolerance is easy to regress without a lint.

### Compliance

- CI: on every SDK PR, run `GET /api/v1/status` against a virtual seed and
  deserialize with all three SDKs. Any parse failure fails CI.
- CI: reject PRs that add a new top-level resource module without updating
  `README.md`'s compatibility matrix.

Source for section 11 above: `cognitum-one/sdks` `docs/adr/0006-cross-cutting-versioning.md:7-154`.

Notes [analysis]:

- The ADR requires every SDK README to contain a firmware-compatibility matrix. None of the three SDK READMEs (`sdks/python/README.md`, `sdks/node/README.md`, `sdks/rust/README.md`) contains one at commit `811cd95`. The only firmware statement is in `CHANGELOG.md:176-177`: v0.2.0 "Ships the full seed-client surface against seed firmware `v0.20.0`".
- The version numbers in the ADR's own table (Node `0.1.3`, Python `0.1.0`, Rust `0.1.0`) are historical; the repository is at `0.4.0` for all three, with `0.3.0`/`0.4.0` on the registries.
- The ADR notes that the private seed README "still advertises the older `v0.10.11.5` tag — known lag". The public `cognitum-one/support` bug-report template also still uses `v0.10.11.5` as its placeholder version.

---

## 12. Cloud control plane versus Seed-direct (verbatim from ADR-0011)

Source: `cognitum-one/sdks` `docs/adr/0011-sdk-scope-cloud-vs-seed.md` — Status: Proposed (addresses OQ-2), Date: 2026-04-22.

### Context

The three SDKs under `sdks/node|python|rust/` all target
`https://api.cognitum.one` (cloud control plane), exposing seven resources:
`catalog`, `orders`, `leads`, `contact`, `devices`, `mcp`, `brain`. The
`devices` module reaches the *cloud* fleet manager (`/seedRegisterDevice`,
`/seedCheckUpdate`, `/seedHeartbeat`), NOT the seed itself.

The **Cognitum Seed** appliance exposes 71 SDK-facing endpoints under
`https://<seed>:8443/api/v1/*` on v0.20.0 (see ADR-0002 §Endpoint
inventory). None of the SDKs implement any of them today. A user who
plugs a seed into their laptop can curl it but cannot use
`@cognitum/sdk`, `cognitum` (Python), or `cognitum-rs` to talk to it
directly.

This ADR decides how and where that gap is filled.

### Decision

#### Two packages, one family — shipped as subpaths (Node) / submodules (Python) / features (Rust), not separate crates/packages

##### Node: `@cognitum/sdk/seed` subpath export

- Cloud: `import { Cognitum } from '@cognitum/sdk'`
- Seed:  `import { SeedClient } from '@cognitum/sdk/seed'`
- `package.json` `exports` map adds:
  ```json
  "./seed": {
    "types": "./dist/seed/index.d.ts",
    "import": "./dist/seed/index.js",
    "require": "./dist/seed/index.cjs"
  }
  ```
- Tree-shakeable: consumers who only need one half import only that half.

##### Python: `cognitum.seed` submodule

- Cloud: `from cognitum import Cognitum, AsyncCognitum`
- Seed:  `from cognitum.seed import SeedClient, AsyncSeedClient`
- Single `pip install cognitum` pulls both; tree-shaking is not a concern
  in Python and lazy imports keep import cost down.

##### Rust: `cognitum_rs::seed` module behind `seed` feature

- Cloud: `use cognitum_rs::Client;`
- Seed:  `use cognitum_rs::seed::SeedClient;`
- `Cargo.toml`: `cognitum-rs = { version = "0.2", features = ["seed"] }`
- Feature-gated so cloud-only users pay no extra compile cost.

#### Why one family instead of two packages

| Factor | One family | Separate packages |
|--------|-----------|-------------------|
| Release coordination | Simpler | Harder |
| Discoverability | Users find both | Risk of parallel universes |
| Type-sharing (error model, URL helpers) | Free | Requires a third "common" crate |
| Node bundle size | Tree-shakeable subpath handles it | Minor win |
| Python import cost | Lazy imports handle it | Neutral |
| Rust compile time | Feature-gated handles it | Neutral |

One family wins on every axis except the last. Decision: one family.

#### Shared contract

- Both halves MUST share:
  - Error taxonomy (ADR-0004)
  - Retry/backoff (ADR-0005)
  - Versioning policy (ADR-0006)
  - Security rules (ADR-0007)
- Both halves MAY share:
  - Low-level HTTP plumbing (Node `HttpClient`, Python `_http.py`,
    Rust `request` helper), parameterized by the auth strategy.
  - CLI (see below).

#### CLI

Each SDK's CLI gains seed subcommands alongside cloud ones:

```
cognitum cloud catalog browse
cognitum cloud devices list
cognitum seed status
cognitum seed pair my-laptop
cognitum seed query --vector 0.1,0.2,... --k 5
cognitum seed thermal state
```

The default host for `cognitum seed ...` is `169.254.42.1:8443` and can be
overridden with `--host` or `COGNITUM_SEED_HOST`.

#### Capability probe

On `SeedClient` construction, do NOT auto-probe. Let the first real call
surface errors. Provide `seed.status()` as the canonical first-call the
user makes themselves; the roles array returned there lets the user decide
which methods to invoke.

#### Future: direct SDK from cloud-returned seed address

A seed paired via the cloud fleet API (`POST /seedRegisterDevice`) gets a
public-ish address (typically a Tailscale node on the operator's tailnet).
Future work: `cloud.devices.seed(device_id)` returns a `SeedClient`
pre-configured to the device's Tailscale address and the pairing token held
by the cloud. Tracked under OQ-2 but explicitly out of scope for 0.1.

#### Rollout phasing (closes the "OQ-2 answered but nothing ships" gap)

Implementing 71 endpoints × 3 SDKs in one PR is not realistic. Each SDK MUST
ship the seed-direct module in three phases. Phase 1 is the minimum viable
`SeedClient`; phases 2 and 3 may ship over subsequent MINOR releases.

**Phase 1 — MVP seed client (blocks 1.0; see ADR-0006 §"1.0 criteria" item 1):**

| Bounded context (DDD §2) | Endpoints |
|--------------------------|-----------|
| Custody — identity/status | `GET /api/v1/status`, `GET /api/v1/identity` |
| Pairing | `GET /api/v1/pair/status`, `POST /api/v1/pair`, `DELETE /api/v1/pair/{client_name}` |
| Optimizer — vector store | `GET /api/v1/store/status`, `POST /api/v1/store/ingest`, `POST /api/v1/store/query`, `POST /api/v1/store/delete` |
| Custody — witness/signing | `GET /api/v1/witness/chain`, `POST /api/v1/custody/sign`, `POST /api/v1/custody/verify`, `GET /api/v1/custody/attestation` |

Rationale: this covers the "ingest a vector, query it, prove custody" loop,
which is the primary user journey for Seed-direct.

##### Phase 1 — single-seed vs mesh

Phase 1 ships **single-seed mode only**. `SeedClient.new("https://host:8443")`
is the only supported constructor; `N=1` routing is trivially the one peer.
Mesh-of-seeds support (explicit peer list, session consistency, peer cycling
failover, per-peer `TokenBook`) lands as **Phase 1.5 ("mesh opt-in")** gated
on ADR-0016a/0016b. Phase 1.5 is additive — every Phase 1 call-site keeps
working unchanged because ADR-0016a §D9 commits to a single `SeedClient` type
whose constructor accepts both shapes.

Phase 1.5 adds to Phase 1's endpoint list these mesh-observability reads
(ADR-0016a §D8): `GET /api/v1/network/mesh/status`, `GET /api/v1/peers`
(alias `/swarm/peers`), `GET /api/v1/swarm/status`,
`GET /api/v1/cluster/health`.

**Phase 2 — observability + analysis (0.3.x):**

| Context | Endpoints |
|---------|-----------|
| Optimizer — analysis | `/optimize/*`, `/boundary`, `/boundary/recompute` |
| Temporal coherence | `/coherence/*` |
| Delivery | `/delivery/image`, `/delta/history`, `/delta/stream` (SSE placeholder) |
| Sensor — read-only | `/sensor/list`, `/sensor/latest/{name}`, `/sensor/drift/*`, `/sensor/embedding/*`, `/sensor/stream` (SSE placeholder) |
| OTA (read) | `/upgrade/check`, `/ota/config` (GET), `/ota/log` |

**Phase 3 — platform controls + writes (0.4.x+):**

| Context | Endpoints |
|---------|-----------|
| Thermal | all 13 `/thermal/*` routes |
| Sensor — writes | `/sensor/actuator/fire/{name}`, `/sensor/reflex/rules`, `/sensor/gpio/pins`, `/sensor/coprocessor/*` |
| OTA (write) | `/upgrade/apply`, `/ota/config` (POST), `/ota/check-now` |
| Demo / profiles | `/demo/*`, `/profiles` (MAY be permanently omitted as non-safety-critical per DDD §2.6) |

SDKs MUST NOT block a cross-cutting ADR change on phase-2/3 endpoints; a
PR that updates the retry policy or error taxonomy is expected to touch
only the endpoints the SDK has shipped.

### Consequences

#### Positive

- Users of the cognitum brand get both cloud and seed in one `npm install`
  / `pip install` / Cargo crate.
- Forces the shared contract (auth, errors, retry) to stay coherent —
  drift would be immediately visible in the same codebase.

#### Negative

- Every new cloud-only dependency leaks to seed-only users if we're not
  careful with subpaths/features. Hence the strict subpath/feature split.
- Three SDKs × two scopes = six surfaces to keep in parity. ADR-0006's
  compatibility matrix + conformance tests (ADR-0004) keep it honest.

### Alternatives considered

| Option | Why rejected |
|--------|--------------|
| Separate `@cognitum/seed` package | Fragmented brand; users confused about which to install. |
| Everything under one class | Couples cloud and seed credential lifecycles. |
| Seed support lives only in the seed repo as a Rust crate | Node/Python users left behind. |

### Compliance

- Conformance test suite contains one matrix: `(sdk_language) × (cloud, seed)`.
- Both halves MUST implement the same error taxonomy (unit-tested).
- Docs MUST include a "when to use cloud vs seed" decision tree in each
  SDK's `README.md`.

Source for section 12 above: `cognitum-one/sdks` `docs/adr/0011-sdk-scope-cloud-vs-seed.md:7-197`.

Status of that plan at commit `811cd95` [analysis]:

- Phase 1 as shipped is narrower than the Phase 1 table above: `POST /store/delete`, `POST /custody/sign`, `POST /custody/verify` and `GET /custody/attestation` are in the ADR's Phase 1 but are not implemented in any SDK. What shipped instead adds `GET /custody/epoch`, `GET /ota/config` and `POST /ota/check-now` (`sdks/python/docs/adr/0013a-python-sdk-module-layout-and-api.md:49-54`).
- Phase 1.5 (mesh reads) shipped. Phase 2 and Phase 3 endpoint groups (optimizer analysis, coherence, delivery, sensor, thermal, OTA writes) are not implemented, although the package versions named for them (0.3.x, 0.4.x) have been reached.
- The CLI subcommands `cognitum seed status`, `cognitum seed pair ...`, `cognitum seed query ...`, `cognitum seed thermal state` and the `COGNITUM_SEED_HOST` variable do not exist. The Node CLI (`sdks/node/src/cli.ts`) has only cloud commands (`health`, `catalog`, `tools`, `call`, `mcp`, `keys`); Python and Rust ship no CLI.
- The package names in the ADR (`@cognitum/sdk`, `cognitum`, `cognitum-rs`) were later renamed to `@cognitum-one/sdk`, `cognitum-sdk` (import `cognitum`) and `cognitum-one` (`CHANGELOG.md:156-166,140-154`).

---

## 13. Mesh design

### 13.1 ADR-0016a — decisions D1 to D9 (verbatim)

Source: `cognitum-one/sdks` `docs/adr/0016a-seed-client-configuration-single-and-mesh-decisions.md` — Status: Accepted, Date: 2026-04-22.

#### Context

Today none of the three SDKs implement the seed-direct surface at all.
They are cloud-only (`https://api.cognitum.one`) and have no
`SeedClient` type. This is tracked as `cognitum-one/sdks#2` and is the
1.0 blocker for Phase 1 of ADR-0011 §"Rollout phasing". A user who
plugs a seed into their laptop or runs a seed cluster on their tailnet
cannot use `@cognitum/sdk`, `cognitum` (Python), or `cognitum-rs` to
talk to it directly.

Seed v0.20.0 ships a peer-to-peer mesh with three layered mechanisms:

1. **mDNS discovery** (ADR-040) — each seed advertises
   `_cognitum._tcp.local` with `device_id`, `ip`, `port`, `epoch`,
   `vector_count`, `cert_fingerprint`
   (`seed/src/cognitum-agent/src/discovery.rs:99, 137-180`). Served on
   UDP 5353, parsed natively without external crates.
2. **Delta sync over HTTPS** (ADR-040 multi-seed clustering) — each
   seed is a client against other seeds' `/api/v1/store/sync` endpoint
   (GET with `?since_epoch=N` pulls, POST pushes with
   `source_device_id` and `source_epoch`;
   `seed/src/cognitum-agent/src/api.rs:1143-1144`,
   `seed/src/cognitum-agent/src/delta_sync.rs:24-48, 283-331`).
3. **Mesh overlay** (ADR-084) — encrypted UDP tunnels with mTLS, STUN
   NAT traversal, relay fallback via GCP control plane, max 20 peers
   per seed (`seed/src/cognitum-agent/src/mesh/mod.rs:1-25`,
   `seed/src/cognitum-agent/src/mesh/control_plane.rs`, relay ticket
   request at `mesh/mod.rs:1028-1073`).

The SDK-facing surface of the mesh is five HTTP endpoints:

- `GET  /api/v1/network/mesh/status` (unpaired — in the WiFi-read
  allowlist at `seed/src/cognitum-agent/src/api.rs:394-400`).
- `GET  /api/v1/peers` and `GET /api/v1/swarm/peers`
  (`api.rs:6943-6967`) — peer roster with per-peer `epoch`,
  `vector_count`, `sync_status ∈ {in_sync, behind}`.
- `GET  /api/v1/swarm/status` (`api.rs:6973-6987`) — this seed's view
  of the swarm.
- `GET  /api/v1/cluster/health` (`api.rs:7013-7043`) — aggregate health
  + last sync timestamp.
- `POST /api/v1/peers/sync` (`api.rs:7045-7082`, paired) — registers
  the caller as a peer.

**The open question this ADR closes:** does an SDK consumer connect to
ONE seed (which handles mesh internally — delta pull/push, mDNS,
overlay), or to MULTIPLE seeds with SDK-side routing? The answer
shapes every line of the Phase 1 seed-client implementation.

This ADR locks the configuration surface that all three SDKs MUST
expose so implementers can start Phase 1 without re-opening the shape
question.

#### Decision

Each of the nine decisions below is load-bearing. Rejected options are
listed per-decision and collected again in §Alternatives considered.

##### D1. Configuration API shape — explicit peer list

SDKs ship **one** `SeedClient` type. Its primary constructor takes
either a single `Endpoint` or a list of `Endpoint`s:

```
SeedClient.new(endpoints, *, auth, tls, routing, failover, health, token_book)
```

- **Single-seed** (N=1): `SeedClient.new("https://cognitum.local:8443")`.
  This is the default for laptop-plugged-in-USB (`169.254.42.1`) and
  single-seed tailnets. The URL form is identical to the single-cloud-
  endpoint construction in today's cloud client.
- **Mesh (explicit list)**:
  `SeedClient.new(["https://seed-a:8443", "https://seed-b:8443", ...])`.
  The caller owns the peer list. This is the canonical mesh form.
- **Mesh (discovery)**: same constructor with a `discovery` option
  replacing the explicit list — `SeedClient.new(discovery=Mdns)`. At
  client-open the SDK performs one mDNS query against
  `_cognitum._tcp.local`
  (`seed/src/cognitum-agent/src/discovery.rs:99`) and treats the result
  as the explicit list. Discovery is OPTIONAL in Phase 1 (see D6);
  explicit list is REQUIRED in Phase 1.

Rationale: explicit list is the smallest primitive that covers every
multi-seed deployment we have today (tailnet with 2-4 seeds, dev laptop
with one USB seed, CI test fixture with N virtual seeds in Docker).
mDNS is a convenience layer on top of it, not a replacement. Forcing
callers to construct the list themselves also keeps the SDK testable
without real network multicast.

**Rejected:**
- *Gateway seed that forwards to peers* — not a thing the seed
  supports. Every seed is peer-to-peer; there is no forwarding mode.
  `seed/src/cognitum-agent/src/main.rs:2712-2765` shows one seed's
  `peer_http_post` to another seed over HTTPS — that's peer-to-peer,
  not a gateway.
- *Discovery-only (no explicit list)* — mDNS requires real multicast;
  unit tests and Docker networks without multicast would be
  un-testable.
- *URL templating (`https://seed-{0..2}:8443`)* — cute, brittle, no
  real ops value.

##### D2. Routing policy — closest-first with read-any/write-pin

Default routing: **closest-first with sticky reads** when N > 1.

- **First request** picks the peer with the lowest observed connect
  latency; ties broken by list position.
- **Subsequent reads** stay sticky to the same peer for the life of a
  caller-visible *session handle* (see D9).
- **Writes** use the same peer as reads (session-pin); on peer failure,
  writes follow the failover rules in D3.
- **Per-call override**: callers MAY pass `peer: "<endpoint>"` or
  `prefer: "closest" | "round_robin" | "first_live"` on any call.

Rationale: the seed mesh is eventually consistent via binary RVF delta
sync (D4), so spraying reads across peers returns stale data.
Closest-first minimises latency; sticky reads give read-your-writes at
the session level for free (D4). Round-robin is available per-call but
not as a default.

Default policy in single-seed mode (N=1) degenerates to "use the one
peer".

**Rejected:**
- *Round-robin by default* — violates read-your-writes when the caller
  writes to peer A and reads from peer B before delta sync catches up.
- *Read-any/write-one (leader)* — there is no leader in the seed mesh;
  every peer is a write target. `delta_sync.rs:324-331` shows conflict
  resolution happens pairwise by `source_epoch` comparison with
  `source_device_id` tiebreak, not by leader vote.
- *Random* — non-deterministic tests.

##### D3. Failover — cycle peers, extend ADR-0005 retry budget

When the current peer returns a peer-level error, cycle to the next
peer. When every peer has been tried, fall through to ADR-0005's retry
budget. Peer-level errors:

| Outcome on peer P | Action |
|-------------------|--------|
| `NetworkError` (DNS/TCP/TLS/connect refused) | Mark P unhealthy, cycle to next peer, do **not** count against the per-attempt retry budget for the first pass |
| `TimeoutError` on connect | Same as above |
| `5xx` (500, 502, 504) | Mark P unhealthy, cycle to next peer |
| `503 Service Unavailable` | Lockdown-in-progress per `seed/docs/seed/security-model.md`. Cycle immediately; do NOT retry the same peer |
| `429 RateLimited` | **Do not** cycle — 429 is per-IP trust-score shaped (`seed/src/cognitum-agent/src/rate_limit.rs:140-178`); cycling burns three peers' budgets in a row. Apply ADR-0005 backoff on the same peer. Surface a log warning after 3 consecutive 429s on the same credential |
| `AuthError`, `ValidationError`, `NotFoundError` | Do **not** cycle. Surface immediately. These are non-transport errors. |

After one full pass of N peers without success, the SDK applies
ADR-0005's backoff formula (`500 ms * 2^attempt + equal-jitter`, cap
30 s, max 3 attempts, `maxElapsedMs=60 s`) against the full list
again. Peer marks clear after `health_interval` seconds (D7) OR after
a successful probe, whichever comes first.

`maxRetries` in ADR-0005 is the per-*request* budget — N peers × M
retries is NOT allowed. The total elapsed-time ceiling of 60 s is
authoritative.

**Rejected:**
- *Retry same peer first, cycle only on exhaustion* — makes outages
  feel like the whole cluster is down; 429 is the ONLY error type
  where that's correct, and it's handled.
- *Retry every peer, every attempt* — multiplicative; exceeds
  trust-score block threshold.
- *Fail fast, no cycle* — wastes a mesh.

##### D4. Consistency model — session consistency by default

Default: **session consistency** (a.k.a. read-your-writes within a
session). Mechanism: D2's sticky reads mean a session's writes AND
reads go to the same peer; the peer's own epoch is monotonic
(`seed/docs/seed/api-reference.md:38`, ADR-0002 §Endpoint inventory >
Custody), so the caller always observes their own writes.

When a session has to failover to a new peer (D3), the SDK MAY expose
the new peer's epoch to the caller via `session.epoch_hint()`. Callers
requiring strict read-your-writes across failover MUST pin to a
specific peer with `prefer: "first_live"` — the SDK will fail the call
rather than switch peers silently.

Per-call hint: `consistency: "eventual" | "session" | "strong"`.

| Hint | Behaviour |
|------|-----------|
| `session` (default) | Sticky reads. Single peer for session. Read-your-writes within session. |
| `eventual` | Any live peer. Round-robin. Useful for status dashboards, cluster health aggregations. |
| `strong` | Not supported today — returns `UnsupportedError` (see D8). Reserved for a future seed feature (Raft/Paxos write quorum). |

Rationale from seed code:

- Delta sync is pairwise pull/push
  (`seed/src/cognitum-agent/src/delta_sync.rs:193-277`). No global
  ordering. Two peers can have different `epoch` values at any
  instant; `handle_peers_list` at `api.rs:6946-6960` explicitly
  reports per-peer `sync_status` as either `in_sync` or `behind`.
- Witness chain is append-only and Ed25519-signed per device
  (`seed/docs/seed/api-reference.md:149-165`). Each seed has its OWN
  witness chain — they are not federated. A write to peer A bumps A's
  chain; peer B's chain is unaffected. Cross-peer read of witness
  chain is meaningful only if the caller knows which peer produced the
  entry.

The SDK MUST document this in the doc comment of the `witness` and
`custody` resource methods: "Witness chains are per-seed. When routing
across a mesh, the chain you observe is the chain of the peer that
handled the call."

**Rejected:**
- *Eventual by default* — silently violates the principle of least
  surprise. A caller who ingests then queries expects their vector
  back; delta sync has a non-zero RTT, so eventual default would
  flake.
- *Strong consistency* — the seed has no write quorum protocol. The
  delta sync in `delta_sync.rs:324-331` is last-writer-wins by epoch +
  device_id tiebreak, which is the opposite of strong.

##### D5. Credential scope — per-seed pairing tokens via TokenBook

Pairing is per-device. `seed/src/cognitum-agent/src/api.rs:17-156`
shows `PairedClient` is scoped to a single device's state; a
`DELETE /api/v1/pair/{client_name}` deletes one client on one seed.
There is no shared cluster-wide token.

SDKs MUST expose a **TokenBook** abstraction that maps peer URL to
pairing token:

```
trait TokenBook {
    fn get(peer_url: str) -> Option<PairingToken>;
    fn set(peer_url: str, token: PairingToken, client_name: str) -> None;
    fn delete(peer_url: str) -> None;
}
```

- **Default**: in-memory TokenBook seeded from the constructor's
  `auth` argument, which accepts either:
  - A single `PairingToken` — applied to EVERY peer (only valid when
    the caller asserts all peers share a token, e.g. a single seed
    with two URLs — loopback + tailscale).
  - A `dict`/`map`/`HashMap<String, PairingToken>` — explicit per-peer
    tokens.
  - A callable/closure `fn(peer_url) -> PairingToken` — lazy
    resolution (used by the Cloud-returned
    `cloud.devices.seed(device_id)` helper tracked in ADR-0011
    §"Future: direct SDK from cloud").
- **Opt-in persistence**: a `PersistentTokenBook` backed by the OS
  keychain or a file MAY be plugged in via constructor. Same shape as
  ADR-0007 §"Pairing flow safety".
- **Pair-time behaviour**: on successful `POST /api/v1/pair` against
  peer P, the SDK MUST call `tokenBook.set(P, token, client_name)`.
- **Unpair-time behaviour**: on `DELETE /api/v1/pair/{client_name}`
  against peer P, the SDK MUST call `tokenBook.delete(P)`.

The WiFi-read allowlist (ADR-0003 §"WiFi-read allowlist") applies
per-peer: `GET /api/v1/status` on any peer works without a token; any
write requires `tokenBook.get(P)` to return `Some`.

**Rejected:**
- *Cluster-wide token* — seed does not support it.
- *Pair once, share across peers* — violates per-device custody. If a
  caller wants one call to pair every peer in the mesh, the SDK ships
  a helper `seed.pair_all(client_name)` that iterates peers; each
  pairing is independent.

##### D6. Peer discovery — explicit list required, mDNS optional

Phase 1 REQUIRES explicit-list discovery; mDNS is a Phase 1.5 opt-in.

| Mode | Phase | Implementation notes |
|------|-------|---------------------|
| Explicit list | 1 (required) | Caller provides `[Endpoint]` to constructor |
| mDNS | 1.5 (optional) | One-shot query against `_cognitum._tcp.local` at client-open; parses TXT records for `device_id`, `port`, `epoch`, `vector_count`, `cert_fingerprint` per `seed/src/cognitum-agent/src/discovery.rs:137-180` |
| Cloud-fleet | 2+ (future) | `cloud.devices.seed(device_id)` returns a preconfigured `SeedClient` using the cloud fleet API's tailnet address — ADR-0011 §"Future" |
| Tailscale-native | deferred | Seed does not advertise tailnet name today — OQ-11 |

Discovery is pluggable: SDKs MUST accept a
`discovery: DiscoveryProvider` constructor arg that returns
`[Endpoint]`. The built-in providers are `Explicit(list)` and `Mdns`
(Phase 1.5); custom providers are a stable public interface.

**Rejected:**
- *mDNS required in Phase 1* — multicast is blocked on many corporate
  and Docker networks; would make the default case brittle.
- *Auto-discovery as default* — surprising; callers expect to list
  their seeds explicitly.

##### D7. Health tracking — opportunistic default, opt-in active probe

Default: **opportunistic**. The SDK observes request outcomes per D3
and marks peers healthy/unhealthy accordingly. No background traffic.

Opt-in: `health_interval: Duration` constructor arg enables an active
probe. When set, the SDK background-pings every peer with
`GET /api/v1/status` (allowlisted, no auth) on the interval. Default
`health_interval = None` (off).

Per-peer state:

```
PeerHealth {
    last_ok_at: Option<Instant>,
    last_fail_at: Option<Instant>,
    consecutive_failures: u32,
    status: Healthy | Degraded | Unhealthy,
}
```

- `Healthy`: last observation succeeded.
- `Degraded`: ≤2 consecutive failures. Still routable; closest-first
  (D2) still considers it.
- `Unhealthy`: ≥3 consecutive failures. Skipped by the routing policy
  until a successful observation (opportunistic probe on next request
  OR active probe if enabled).

SDKs expose `client.peers()` returning `[PeerHealth]` so callers can
render dashboards.

**Rejected:**
- *Active probe always on* — needlessly chews battery on laptops and
  contributes to the seed's rate-limit budget.
- *No health tracking at all* — every request would retry through
  known-dead peers.

##### D8. Phase 1 minimum-viable surface

Phase 1 `SeedClient` MUST wrap these endpoints. This is the MVP shape
that ships with the first seed-client release per SDK. It expands
ADR-0011 §"Rollout phasing > Phase 1" by adding the mesh-read
endpoints that make mesh mode observable.

| Bounded context | Endpoints |
|-----------------|-----------|
| Custody — identity/status | `GET /api/v1/status`, `GET /api/v1/identity` |
| Pairing | `GET /api/v1/pair/status`, `POST /api/v1/pair`, `DELETE /api/v1/pair/{client_name}` |
| Optimizer — vector store | `GET /api/v1/store/status`, `POST /api/v1/store/ingest`, `POST /api/v1/store/query`, `POST /api/v1/store/delete` |
| Custody — witness/signing | `GET /api/v1/witness/chain`, `POST /api/v1/custody/sign`, `POST /api/v1/custody/verify`, `GET /api/v1/custody/attestation` |
| **Mesh read (new)** | `GET /api/v1/network/mesh/status`, `GET /api/v1/peers` (alias `/swarm/peers`), `GET /api/v1/swarm/status`, `GET /api/v1/cluster/health` |

**Nice-to-have in Phase 1.5** (not blocking):

- `POST /api/v1/ota/check-now`
- `GET /api/v1/coherence/profile`
- `GET /api/v1/thermal/state`
- `POST /api/v1/peers/sync` — only needed by callers that want to
  register the SDK client as a participating peer, which Phase 1
  consumers don't.

**Out of Phase 1** (explicitly deferred):

- Binary RVF sync (`GET/POST /api/v1/store/sync`) — multi-MB payloads,
  different retry shape, only useful for seed-to-seed replication;
  SDK consumers call the JSON-based `/store/ingest`, `/store/delete`
  and let seeds sync among themselves over the overlay (ADR-084).
- `/api/v1/mesh/*` overlay-control routes (`mesh/disable`,
  `mesh/enable`, `mesh/peers`) — operator tooling, not SDK consumer
  surface.
- SSE streams (`/delta/stream`, `/sensor/stream`) — ADR-0002
  §Streaming keeps its 501 placeholder, out of scope.
- `/api/v1/network/mesh/join`, `/api/v1/network/mesh/password`,
  `/api/v1/network/mesh/auto` — these are SEED-side mesh join commands
  (seed A's SDK telling seed A to WiFi-join seed B). Not an SDK
  consumer workflow.

##### D9. Single vs mesh type split — one `SeedClient`, sessions for pinning

One concrete type, `SeedClient`, holding 1..N peers internally. `N=1`
degenerates to single mode with zero API change. Every method exists
on `SeedClient` regardless of mode; when `N=1` the per-call `peer:`
and `prefer:` args are no-ops.

Session handle:

```
let session = client.session();  // pins a peer via D2
session.store.query(q);          // sticky reads
session.witness.chain();         // same peer
drop(session);                    // unpins
```

Opening a session is optional. Stateless calls go through a per-call
session that ends with the call. Sessions are cheap (they hold a weak
ref to the client's peer table; no new connections).

Rationale:

- One type = one set of docs, one conformance test matrix, fewer
  "which do I import?" questions.
- Upgrading from single to mesh is a constructor change only.
- Callers that DON'T want routing knobs can ignore sessions entirely;
  default routing (D2) + opportunistic health (D7) is correct for 95 %
  of consumers.

**Rejected:**
- *Two types (`SeedClient` + `SeedMesh`)* — forces users to choose an
  abstraction at import time. Doubles the conformance suite. Makes
  the "upgrade from single seed to HA mesh" story require a code
  change where a config change would do.
- *Trait/interface-only* — Python and Node benefit from a concrete
  type for pickling/serialization (e.g. when handing a client to an
  async worker pool).

#### Alternatives considered

Collected from D1-D9 for grep-ability.

| Rejected option | Comes from | Why rejected |
|-----------------|-----------|--------------|
| Gateway-seed forwards to peers | D1 | Seed does not implement gateway mode |
| Discovery-only (no explicit list) | D1, D6 | Untestable on networks without multicast |
| Round-robin by default | D2 | Breaks read-your-writes |
| Leader-based (read-any/write-one) | D2 | No leader in seed mesh (last-writer-wins by epoch) |
| Retry same peer before cycling | D3 | Amplifies outages as N-way budget exhaustion |
| Eventual consistency by default | D4 | Surprising for ingest-then-query |
| Strong consistency today | D4 | Seed has no quorum protocol |
| Cluster-wide shared token | D5 | Seed pairing is per-device |
| mDNS required | D6 | Multicast unreliability on many LAN/WAN setups |
| Active probe always on | D7 | Wastes battery + rate-limit budget |
| Two types (`SeedClient` + `SeedMesh`)| D9 | Doubles surface, forces import-time decision |

#### Consequences

##### Positive

- One configuration shape, two use cases: adding a seed to a working
  setup is a constructor-arg change, not a code rewrite.
- Mesh failure modes are observable by construction — `client.peers()`
  + `client.mesh.peers()` give callers everything they need to build a
  dashboard.
- Session consistency matches user intent without requiring the seed
  to grow a quorum protocol.
- Per-peer TokenBook honours the seed's per-device custody model
  rather than papering over it.

##### Negative

- Per-peer credentials increase configuration burden — `pair_all`
  helper mitigates but doesn't eliminate.
- Session consistency can hide a mesh partition: if peer A is
  isolated, the session's reads look fine even though peer B is ahead.
  Callers querying `session.epoch_hint()` + `client.mesh.health()` can
  detect this; SDKs MUST document the pattern.
- Three SDKs × this ADR = three conformance test suites per ADR-0016b
  §Compliance.

##### Risks and mitigation

| Risk | Mitigation |
|------|------------|
| Callers assume strong consistency | Default hint name is `"session"`, not `"strong"`; docstrings reference this ADR |
| Peer list staleness (e.g. tailnet IP changes) | `rediscover()` is explicit; callers paged by error hint when every peer fails to resolve DNS |
| Trust-score block from 429 cycling | D3 explicitly pins 429 to the same peer with backoff; unit test per ADR-0016b §Compliance |
| mDNS multicast blocked on Docker networks | mDNS is opt-in (D6); explicit list is the required primitive |

Source for 13.1: `cognitum-one/sdks` `docs/adr/0016a-seed-client-configuration-single-and-mesh-decisions.md:10-459`.

### 13.2 ADR-0016b — signatures, lifecycle, compliance (verbatim)

Source: `cognitum-one/sdks` `docs/adr/0016b-seed-client-configuration-signatures-and-lifecycle.md` — Status: Accepted, Date: 2026-04-22.

#### Context

ADR-0016a locks nine decisions covering shape (D1), routing (D2),
failover (D3), consistency (D4), credentials (D5), discovery (D6),
health (D7), surface (D8), and type split (D9). This document (0016b)
is the contract implementers bind against: the language-agnostic
constructor and method signatures every SDK MUST expose, three
concrete per-language examples, the mesh lifecycle, and the
conformance test suite that proves each SDK implements ADR-0016a.

#### Decision

##### Language-agnostic signatures

Every SDK MUST expose a constructor and method set equivalent to the
signatures below. Names follow per-language convention; semantics are
identical across languages.

```
// Core
SeedClient.new(
    endpoints: Endpoint | [Endpoint],
    *,
    auth:        PairingToken | {Endpoint: PairingToken} | (Endpoint -> PairingToken) | None,
    tls:         TlsConfig | None,           // per ADR-0007
    timeouts:    Timeouts | None,            // per ADR-0002
    routing:     Routing = "session",        // "session" | "eventual" | "closest"
    failover:    Failover = Failover.default(),
    health:      Health = Health.opportunistic(),
    token_book:  TokenBook | None,           // default InMemoryTokenBook
    discovery:   Discovery | None,           // default: Explicit(endpoints)
) -> SeedClient

// Introspection
client.peers()                   -> [PeerHealth]       // SDK's view of configured peers
client.session(prefer: str | None = None) -> Session   // D9 session handle
client.rediscover()              -> ()                 // explicit, no scheduled rediscovery

// Resource methods (mirrored on Session with sticky pinning per D2/D4)
client.status()                  -> Status
client.identity()                -> Identity
client.pair.status()             -> PairStatus
client.pair.open(client_name)    -> PairingToken       // persists to TokenBook (D5)
client.pair.close(client_name)   -> ()                 // deletes from TokenBook (D5)
client.pair_all(client_name)     -> {Endpoint: PairingToken}  // iterates peers (D5)
client.store.status()            -> StoreStatus
client.store.ingest(vectors)     -> IngestResult
client.store.query(q)            -> [QueryResult]
client.store.delete(ids)         -> DeleteResult
client.witness.chain()           -> WitnessChain
client.custody.sign(payload)     -> Signature
client.custody.verify(sig, data) -> VerifyResult
client.custody.attestation()     -> Attestation

// Mesh observability (Phase 1 per D8)
client.mesh.status()     -> MeshStatus      // GET /api/v1/network/mesh/status
client.mesh.peers()      -> [Peer]          // GET /api/v1/peers
client.mesh.swarm()      -> SwarmStatus     // GET /api/v1/swarm/status
client.mesh.health()     -> ClusterHealth   // GET /api/v1/cluster/health
```

Note the two "peers" concepts:

- `client.peers()` is the SDK's local view of which configured
  endpoints are healthy (see ADR-0016a §D7).
- `client.mesh.peers()` is the seed's view of ITS peers on the
  overlay.

Both exist; they answer different questions. Naming MUST reflect the
difference in every SDK (Node `peers()` vs `mesh.peers()`, Python
`peers()` vs `mesh.peers()`, Rust `peers()` vs `mesh().peers()`).

##### Per-call knobs

Every resource method accepts an optional per-call options bag:

| Option | Type | Effect |
|--------|------|--------|
| `peer` | `str` endpoint | Pin this single call to the named peer. Overrides routing. |
| `prefer` | `"closest"` \| `"round_robin"` \| `"first_live"` | Override the client's routing for this call only. |
| `consistency` | `"session"` \| `"eventual"` \| `"strong"` | See ADR-0016a §D4. `"strong"` returns `UnsupportedError`. |
| `idempotent` | `bool` | Caller attestation per ADR-0005 §"Caller-attested idempotency". |

##### Node example

```ts
// Single
import { SeedClient } from '@cognitum/sdk/seed';

const seed = new SeedClient('https://cognitum.local:8443', {
  auth: { pairingToken: process.env.COGNITUM_SEED_TOKEN },
});
await seed.status();

// Mesh (explicit list)
const mesh = new SeedClient(
  [
    'https://seed-a.tailnet.ts.net:8443',
    'https://seed-b.tailnet.ts.net:8443',
    'https://seed-c.tailnet.ts.net:8443',
  ],
  {
    auth: {
      'https://seed-a.tailnet.ts.net:8443': tokens.a,
      'https://seed-b.tailnet.ts.net:8443': tokens.b,
      'https://seed-c.tailnet.ts.net:8443': tokens.c,
    },
    routing: 'session',                    // default, closest-first + sticky
    health: { interval: 30_000 },          // 30 s active probe
  },
);

const session = mesh.session();
await session.store.ingest(vectors);
await session.store.query({ vector, k: 5 });  // same peer as ingest
```

##### Python example

```python
# Single
from cognitum.seed import SeedClient, PairingToken

seed = SeedClient(
    "https://cognitum.local:8443",
    auth=PairingToken(os.environ["COGNITUM_SEED_TOKEN"]),
)
seed.status()

# Mesh (explicit list, async)
from cognitum.seed import AsyncSeedClient, Health

mesh = AsyncSeedClient(
    endpoints=[
        "https://seed-a.tailnet.ts.net:8443",
        "https://seed-b.tailnet.ts.net:8443",
    ],
    auth={
        "https://seed-a.tailnet.ts.net:8443": tokens["a"],
        "https://seed-b.tailnet.ts.net:8443": tokens["b"],
    },
    routing="session",
    health=Health(interval=30.0),
)

async with mesh.session() as s:
    await s.store.ingest(vectors)
    await s.store.query(vector=v, k=5)  # same peer
```

##### Rust example

```rust
// Single
use cognitum_rs::seed::{SeedClient, PairingToken};

let seed = SeedClient::builder()
    .endpoint("https://cognitum.local:8443")
    .auth(PairingToken::from_env("COGNITUM_SEED_TOKEN")?)
    .build()?;
seed.status().await?;

// Mesh (explicit list)
use cognitum_rs::seed::{SeedClient, TokenBook, Routing, Health};
use std::time::Duration;

let mesh = SeedClient::builder()
    .endpoints([
        "https://seed-a.tailnet.ts.net:8443",
        "https://seed-b.tailnet.ts.net:8443",
        "https://seed-c.tailnet.ts.net:8443",
    ])
    .token_book(TokenBook::from_map(tokens))
    .routing(Routing::Session)
    .health(Health::active(Duration::from_secs(30)))
    .build()?;

let session = mesh.session();
session.store().ingest(&vectors).await?;
session.store().query(&q).await?;
```

#### Mesh lifecycle

- **Open** — constructor resolves `discovery` to a peer list, builds a
  per-peer connection pool (ADR-0002 §Transport), loads auth from the
  TokenBook, optionally issues one active health probe per peer (only
  if `health.interval` is set), returns the client. A failed probe
  does NOT fail construction — the peer is marked `Unhealthy` and the
  client opens anyway (consistent with ADR-0007 "fail at first call,
  not at construction" for network problems; TLS misconfiguration is
  still fatal at construction per ADR-0007 §"Fail-fast rule").
- **Track** — opportunistic health per ADR-0016a §D7; optional active
  probe. No reshaping of the peer list.
- **Rebalance** — peer health state updates live per request outcome.
  The SDK does not re-run discovery during the client's lifetime
  unless the caller invokes `client.rediscover()` (explicit, no
  scheduled rediscovery in Phase 1). Adding or removing peers without
  rediscovery requires constructing a new client.
- **Close** — `client.close()` (or Python `__aexit__`, Rust `Drop`)
  drains in-flight requests, closes every connection pool, zeroes
  credential material in the TokenBook per ADR-0007 §"Credentials in
  memory".

#### Compliance

Each SDK MUST include an integration test suite under
`sdks/<lang>/tests/seed_mesh/` that demonstrates every decision in
ADR-0016a:

| Test | Asserts | Decision |
|------|---------|----------|
| `test_single_endpoint.py\|.rs\|.ts` | String URL in constructor works unchanged | D1, D9 |
| `test_explicit_mesh.*` | Three-peer list constructs a client; `peers()` shows three entries | D1 |
| `test_session_pinning.*` | Two reads after one write land on the same peer | D2, D4, D9 |
| `test_failover_cycles_peers.*` | Mock peer A 500s → request succeeds via peer B | D3 |
| `test_429_no_cycle.*` | 429 on peer A triggers ADR-0005 backoff, NOT peer cycling | D3 |
| `test_session_consistency.*` | Writes + reads in one session see the write | D4 |
| `test_per_peer_token_book.*` | Pair against A then against B → two entries in TokenBook | D5 |
| `test_discovery_explicit.*` | `Explicit(list)` provider returns exactly the list | D6 |
| `test_health_opportunistic.*` | Peer marked `Unhealthy` after 3 failed requests | D7 |
| `test_health_active.*` | `health.interval=1s` triggers `/status` pings on an idle mock | D7 |
| `test_mvp_surface.*` | All endpoints listed in D8 are exposed and typed | D8 |
| `test_mesh_observability.*` | `client.mesh.status/peers/swarm/health` round-trip against a live seed | D8 |

Conformance test suite MUST run against:

1. A single virtual seed (Docker; `mesh-peers.json` fallback per
   `seed/src/cognitum-agent/src/api.rs:5454-5460`).
2. A three-seed Docker mesh (virtual mode, shared `mesh-peers.json`).
3. The ruvultra live fixture via SSH tunnel (see `CLAUDE.local.md`
   §"Active path") — manual, run on demand.

CI lint: grep for `http://` literals under `src/seed/` or
`src/cognitum/seed/` — MUST fail (ADR-0002 §Transport).

Parity test across SDKs: the three per-SDK `test_mvp_surface` tests
MUST produce the same ordered list of method names (modulo casing
convention: Node `seed.store.ingest`, Python `seed.store.ingest`, Rust
`seed.store().ingest`). A CI job runs all three and diffs the lists.

#### Consequences

##### Positive

- One conformance matrix — twelve tests × three SDKs = 36 cases, all
  with a single source of truth (ADR-0016a + this doc).
- Three concrete per-language examples eliminate ambiguity about how
  the language-agnostic shape maps to each SDK's idiomatic style.
- Mesh lifecycle is explicit, so implementers don't need to invent
  answers to "what happens on construction if peer 2 is down?"
  (answer: client opens; peer 2 marked `Unhealthy`).

##### Negative

- The parity test is strict — adding a method to only one SDK will
  fail CI until all three catch up.
- `rediscover()` is explicit, so long-lived mesh clients on a tailnet
  where peers come and go will need an application-level scheduler.
  This is acceptable for Phase 1; automatic rediscovery is an
  ADR-0016c candidate if demand materialises.

Source for 13.2: `cognitum-one/sdks` `docs/adr/0016b-seed-client-configuration-signatures-and-lifecycle.md:11-271`.

### 13.3 Plan 0017 — Phase 1.5 mesh implementation plan (verbatim)

Source: `cognitum-one/sdks` `docs/adr/0017-phase-1-5-mesh-implementation-plan.md` — "Status: Plan (not an ADR — no decisions; executes ADR-0016a/b)", Date: 2026-04-22.

This document is a work plan, not a decision record. Each SDK's
implementer follows the same seven-step sequence; the cross-SDK
acceptance criteria in §5 are the definition of done.

#### 1. Mesh invariants (cross-SDK)

Every SDK MUST preserve these invariants (citation → ADR-0016a section).

| # | Invariant | Source |
|---|-----------|--------|
| I1 | One concrete `SeedClient` type; N=1 degenerates to single mode with zero API change | §D1, §D9 |
| I2 | 1..N endpoints accepted; explicit list is the required primitive | §D1, §D6 |
| I3 | Default routing = closest-first with session-sticky reads | §D2 |
| I4 | Default consistency = session (read-your-writes within a session) | §D4 |
| I5 | Failover cycles peers on NetworkError / TimeoutError / 5xx / 503 | §D3 |
| I6 | 429 pins to the same peer; ADR-0005 backoff applies; do NOT cycle | §D3 |
| I7 | AuthError / ValidationError / NotFoundError surface immediately, never cycle | §D3 |
| I8 | TokenBook is per-peer; `pair_all(client_name)` iterates peers | §D5 |
| I9 | Health tracking is opportunistic by default; active probe is opt-in via `health_interval` | §D7 |
| I10 | ADR-0005 retry budget is per-request (60 s `maxElapsedMs` ceiling); N peers × M retries is NOT allowed | §D3 |

#### 2. Data structures (per SDK)

Language-agnostic shapes. Each SDK renders them per local idiom
(Node: classes + interfaces; Python: dataclasses + Protocols; Rust:
structs + traits).

```
// §D7
Peer {
  url:            Endpoint
  state:          Healthy | Degraded | Unhealthy
  latency_ema_ms: f64              // exponential moving avg; seed initial from first probe
  last_used_at:   Option<Instant>
  consecutive_failures: u32
}

PeerSet {
  peers: Vec<Peer>                 // stable order from constructor
  // Sort key: (state rank, latency_ema_ms, list_index). Unhealthy skipped unless all unhealthy.
  fn pick(ctx: CallContext) -> &Peer
  fn next_after(failed: &Peer) -> Option<&Peer>
  fn record_outcome(peer, outcome: Ok{latency_ms} | Err{class}) -> ()
}

// §D5
TokenBook {                        // trait / interface / Protocol
  fn get(peer_url) -> Option<PairingToken>
  fn set(peer_url, token, client_name) -> ()
  fn delete(peer_url) -> ()
}
InMemoryTokenBook  // default impl; zeroes on drop per ADR-0007

// §D9
SessionHandle {
  pinned_peer: Endpoint
  client_ref:  WeakRef<SeedClient>
  fn epoch_hint() -> Option<u64>
  // resource accessors mirror client (store, witness, custody, pair, mesh)
}

// §D7
HealthMonitor {
  mode: Opportunistic | Active { interval: Duration }
  fn observe(peer, outcome) -> ()  // called from request pipeline
  fn probe_tick() -> ()            // Active mode only; pings GET /api/v1/status
}
```

#### 3. Implementation sequence (per SDK)

Each step is independently testable. Later steps can merge without
touching earlier step tests.

| Step | Deliverable | Scope | Est. |
|------|-------------|-------|------|
| S1 | `PeerSet` + `Peer` + latency-ordered sort | Pure data structure; no HTTP. Unit tests for ordering, next_after, unhealthy skip. | S |
| S2 | `TokenBook` trait + `InMemoryTokenBook` default | Trait/Protocol/interface + default. Unit tests for get/set/delete, zero-on-drop. | S |
| S3 | Wire into `SeedClient.request<T>()` | Replace single-peer call with `peer = PeerSet.pick(ctx)`; fetch token via `TokenBook.get(peer)`; record outcome. | M |
| S4 | Failover state machine | On Net/Timeout/5xx/503: cycle via `next_after`. On 429: pin + ADR-0005 backoff. On Auth/Validation/NotFound: propagate. Respect 60 s `maxElapsedMs` ceiling (I10). | M |
| S5 | `client.session()` + `SessionHandle` | Pins peer per §D2; mirrors resource methods; optional `prefer` argument. | M |
| S6 | Active health probe (opt-in) | Background task (tokio/asyncio/node timers) pings `GET /api/v1/status` every `health_interval`; updates `Peer.state`. Defaults off. | S |
| S7 | Integration tests | Wiremock/httpmock multi-peer fixtures covering §5 acceptance suite. | M |

Estimate key: S ≈ ≤0.5 day, M ≈ 0.5-1.5 day, L ≈ 2-3 day. Sum per
SDK below in §4.

#### 4. Work-unit estimates per SDK

Each SDK runs the same seven steps. Deltas reflect existing Phase 1
state and language ergonomics.

| SDK | S | M | L | Notes |
|-----|---|---|---|-------|
| Python | 3 (S1, S2, S6) | 4 (S3, S4, S5, S7) | 0 | Cleanest Phase 1 (9/9 live); `httpx` mocking via `respx` is well-known. |
| Node | 2 (S2, S6) | 4 (S3, S4, S5, S7) | 1 (S1 — redo once; see below) | Phase 1 had the URL-path bug; expect extra friction re-wiring `request()` without re-introducing it. Treat S1 as M on Node if the existing peer abstraction is stubbed. |
| Rust | 2 (S2, S6) | 3 (S1, S3, S5) | 2 (S4, S7) | Phase 1 had 0/12 live; async failover state machine + lifetime/borrow for `SessionHandle` elevate S4 + S7 to L. Wiremock-rs fixtures are verbose. |

Rough wall-clock budget (single implementer, uninterrupted): Python
~3-4 days, Node ~4-5 days, Rust ~6-8 days.

#### 5. Cross-SDK acceptance criteria

Language-agnostic pseudo-spec. Each SDK implements these under
`sdks/<lang>/tests/seed_mesh/phase_1_5/`. Fixture naming is
non-normative; behaviour is.

```
test_mesh_single_peer_behaves_like_single_mode
  given SeedClient(["https://seed-a:8443"])          // N=1
  when  client.status()
  then  request hits seed-a exactly once; no peer cycling; matches I1.

test_mesh_two_peers_round_robin_for_reads
  given SeedClient([a, b], routing="eventual")       // §D4 eventual hint
  when  10 x client.store.query(...) with consistency="eventual"
  then  both a and b receive at least 1 call (rough 50/50 tolerance).

test_mesh_cycles_on_5xx                              // §D3, I5
  given mock a -> 500, mock b -> 200
  when  client.store.query()
  then  one 500 on a, one 200 on b; total < 60 s; I10 budget respected.

test_mesh_pins_on_429                                // §D3, I6
  given mock a -> 429 (Retry-After: 1), then 200
  when  client.store.query()
  then  all retries land on a (never b); ADR-0005 backoff schedule
        observed; no peer cycling.

test_mesh_session_stickiness                         // §D2, §D4, I3, I4
  given SeedClient([a, b]).session()
  when  session.store.ingest(v); session.store.query(v)
  then  both requests land on the SAME peer (whichever pick chose first).

test_mesh_token_book_per_peer                        // §D5, I8
  given SeedClient([a, b])
  when  client.pair.open("cli") against a, then against b
  then  TokenBook has two distinct entries keyed by a, b;
        pair_all("cli") on a fresh client produces the same shape.

test_mesh_health_probe_degrades_unhealthy_peer       // §D7, I9
  given SeedClient([a, b], health_interval=100ms), mock a -> network error
  when  wait 500ms without any user request
  then  client.peers()[a].state == Unhealthy; subsequent user call picks b.
```

Minimum coverage: seven tests above. Each SDK MAY add more; parity
across SDKs is asserted by the ADR-0016b §Compliance parity test.

#### 6. Dependencies between SDKs

**None.** Each SDK ships Phase 1.5 independently. The only
cross-SDK artefact is the parity test from ADR-0016b §Compliance,
which already exists and will pick up new method names automatically.

Shared fixtures — not worth authoring once and vendoring across three
languages. Each ecosystem's mocking tool (`respx` / `nock` /
`wiremock-rs`) has its own fixture format, and the behaviour under
test is thin enough (status codes + Retry-After + body echoing) that
duplication costs less than maintaining a shared JSON schema. Skip.

#### 7. Rollout order recommendation

**Order: Rust → Python → Node.**

Rationale:

1. Rust had 0/12 live endpoints post-Phase-1; Phase 1.5 must NOT
   stack mesh complexity on a shaky Phase 1 base. Shipping Rust first
   forces the Phase 1 rework (if needed) and establishes the failover
   state machine in the language that has the strictest types — which
   tends to surface contract gaps early.
2. Python had the cleanest Phase 1 (9/9 live). Landing Python second
   lets us re-use Rust's test matrix as a reference implementation
   and mostly translate; risk of regressing live endpoints is lowest.
3. Node landed after Python because of the Phase 1 path bug; doing
   Node last means the fix is confirmed in production before mesh
   wiring.

Alternative order (Python → Node → Rust) is defensible if the
priority is "fastest user-visible mesh". Defer to the loop driver;
the dependency graph permits any permutation.

#### 8. Open questions from ADR-0016 — proposed defaults

Three items the architect flagged as open. Implementers should not
block on these; proceed with the defaults below until the architect
countermands.

| # | Question | Proposed default | Confirm? |
|---|----------|------------------|----------|
| OQ-A | Relay tickets (GCP control-plane, `mesh/mod.rs:1028-1073`) in SDK surface? | **Out of scope.** Seed-internal only; SDK never requests relay tickets. §D8 "Out of Phase 1" already excludes `/api/v1/mesh/*`. | Yes |
| OQ-B | Per-peer mesh-overlay mTLS in SDK? | **Out of scope.** SDK does TLS (ADR-0007); mesh-overlay mTLS (ADR-084) is seed-to-seed only. Lockdown mTLS (ADR-0007 §"Lockdown") is the only mTLS mode the SDK cares about. | Yes |
| OQ-C | `auto_pair` across the mesh at constructor time? | **No ctor arg.** §D5 `pair_all(client_name)` helper method only. A constructor flag would silently network-call during `new`, which violates ADR-0007 "fail at first call, not at construction". | Yes |

If the architect flips any of these, only the corresponding step in
§3 shifts (OQ-A/B would add endpoints to S3 surface; OQ-C would
inject an auto-pair call into the constructor path after S5).

Source for 13.3: `cognitum-one/sdks` `docs/adr/0017-phase-1-5-mesh-implementation-plan.md:9-206`.

### 13.4 Mesh facts in one place [analysis]

Everything below is restated from 13.1-13.3; the layer descriptions cite private seed ADRs (ADR-040, ADR-084) that are not public.

| Layer | What the ADR says |
|---|---|
| Discovery | mDNS: each seed advertises `_cognitum._tcp.local` on UDP 5353 with `device_id`, `ip`, `port`, `epoch`, `vector_count`, `cert_fingerprint` |
| Data sync | "Delta sync over HTTPS": each seed is a client of other seeds' `/api/v1/store/sync` (GET `?since_epoch=N` pulls; POST pushes with `source_device_id` and `source_epoch`). Pairwise, no global ordering, last-writer-wins by `source_epoch` with `source_device_id` tie-break. No leader, no quorum. |
| Overlay | "encrypted UDP tunnels with mTLS, STUN NAT traversal, relay fallback via GCP control plane, max 20 peers per seed" |
| SDK-facing surface | five HTTP endpoints: `GET /network/mesh/status`, `GET /peers` (= `/swarm/peers`), `GET /swarm/status`, `GET /cluster/health`, `POST /peers/sync` (paired) |
| Peer roster fields | per-peer `epoch`, `vector_count`, `sync_status ∈ {in_sync, behind}` |
| Credentials | pairing is per device; no cluster-wide token |
| Witness chains | per seed, not federated |
| SDK consistency | "session" (sticky peer) by default; "eventual" optional; "strong" unsupported |
| SDK failover | cycle peers on network error / timeout / 500 / 502 / 503 / 504; pin on 429; surface auth / validation / not-found immediately; one 60 s budget per request |

Wire shapes captured by the SDK authors from a live seed on v0.20.0 (2026-04-22), quoted in `sdks/python/cognitum/seed/_models/mesh.py:5-26`:

```
GET /api/v1/network/mesh/status
{"ap_active":true,"auto_mesh":false,"connected_to_seed":false,
 "device_id":"...","has_mesh_password":false,"peer_count":0,"peers":[]}

GET /api/v1/peers
{"count":0,"discovery_active":true,"peers":[]}

GET /api/v1/swarm/status
{"device_id":"...","discovery_active":true,"epoch":20564,
 "peer_count":0,"total_vectors":8460,"uptime_secs":23001}

GET /api/v1/cluster/health
{"auto_sync_interval_secs":60,"cluster_enabled":true,
 "discovery_active":true,"last_sync_attempt":1776906537,
 "peer_count":0,"peers":[]}
```

A single Seed on a USB cable is the N=1 case: none of the mesh machinery applies, and `client.mesh.*` simply reports zero peers.

---

## 14. RVF format: what is public [analysis]

The format specification (`seed/docs/seed/rvf-format.md`) is private. The public ADRs contain only these statements:

| Fact | Text | Source |
|---|---|---|
| Name | "RVF — RuVector Format — binary container used for both the vector store file and firmware bundles." | DDD glossary (`seed-domain.md:29`) |
| Magic | `"RVF1"` | DDD glossary |
| Vector | "Dense `f32` embedding of fixed `dimension` (default 8). Content-addressed by truncated SHA-256(dim + bytes)." | DDD glossary (`seed-domain.md:24`) |
| Vector ID | "`truncate_u64(SHA-256(dim‖bytes))`; ingesting the same vector twice is idempotent"; "`VectorId` is a `u64` on the wire, NOT the user-supplied string ID. Two IDs are returned: the string `id` the user sent on ingest (echoed), and the numeric content-hash `id` returned on query." | DDD §2.2, §5 |
| Store | "Append-only RVF log with soft deletes; replayed on startup; indexed by HNSW when `foundation` feature is on." | DDD glossary (`seed-domain.md:25`) |
| Location on device | "RVF file at `/var/lib/cognitum/rvf-store/`" | DDD §2.2 |
| Dimension | "fixed per store and cannot change while entries exist" | DDD §2.2 |
| Deletes | "soft (`flags = 1`), preserving append-only history" | DDD §2.2 |
| Durability | "Batch ingest produces a single fsync." | DDD §2.2 |
| Distance metrics | `cosine`, `euclidean`, `dot` | DDD §2.2 |
| On the wire | binary RVF is the body of `GET`/`POST /api/v1/store/sync` only; "multi-MB payloads" | ADR-0002:88,206-207; ADR-0016a §D8 |
| Firmware bundle | "Segments: `MANIFEST_SEG`, `KERNEL_SEG?`, `WITNESS_SEG`, `CRYPTO_SEG`, `DATA_SEG`."; signed by the build key (Ed25519), in lockdown additionally by a device-specific key | DDD §2.3 |

Not public: segment layouts, header fields beyond the magic, record encoding, endianness, checksums, metadata encoding, the HNSW index file format. The SDKs do not implement RVF parsing or `/store/sync` at all (ADR-0016a §D8: "Out of Phase 1").

Dimension values seen in public material differ: the DDD glossary says "default 8"; the SDK's status fixture uses `"dimension": 384` (`sdks/python/tests/seed/fixtures/seed/status_ok.json`), the mesh tests use `8`; the sensor embedding is described as 45-dimensional. The actual dimension of a given device is whatever `GET /api/v1/store/status` reports.

---

## 15. SD-card flashing tool (verbatim from ADR-0018)

Source: `cognitum-one/sdks` `docs/adr/0018-sd-card-flashing-tool.md` — the file header says "Status: Accepted", Date: 2026-04-23.

### Context

The seed-image release workflow (documented in the project `CLAUDE.md`
under **Cognitum Seed Release Build Process**) requires an operator to
flash a `.img.gz` to a 16 GB micro-SD card before every seed commission
or re-image. Today this is done manually with `dd` + `gunzip`, or with a
third-party tool like Raspberry Pi Imager. Both paths carry known foot-
guns the project has already hit (see the long list of "DO NOT" notes in
`CLAUDE.md:"Build SD Card Image — CORRECT APPROACH"`):

- Docker image patching corrupts networking.
- `debugfs` writes produce corrupt inodes on macOS.
- `create-release-image.sh` sanitisation breaks the seed.
- 64 GB cards fail capture; 16 GB is the proven target.
- Writing the wrong `/dev/disk*` node silently wipes the host filesystem.
- The SHA256 step is optional in manual flows and frequently skipped.

A named tool that codifies the proven workflow — picks the right image,
verifies the SHA256, refuses to target a non-removable disk, and reports
bytes written vs expected — would remove every one of these foot-guns
from the operator path and make a fresh commission a one-command
operation.

Repo context: the seed images live as release assets at
[`cognitum-one/seed`](https://github.com/cognitum-one/seed/releases)
(tag-per-image, with `.img.gz` + `.sha256` side-cars). The SDKs live
here. There is no existing first-party flashing tool.

### Decision

Ship a new first-party tool — **`cognitum-seed-flash`** — as a Rust
binary crate in this monorepo at `tools/seed-flash/`.

#### Delivery shape

```
tools/
└── seed-flash/
    ├── Cargo.toml             # name = "cognitum-seed-flash", bin target
    ├── README.md              # operator-facing quick-start
    └── src/
        ├── main.rs            # clap CLI entry
        ├── discover.rs        # gh release asset enumeration
        ├── download.rs        # resume-capable downloader
        ├── verify.rs          # SHA256 check against .sha256 sidecar
        ├── devices.rs         # platform-specific block-device enum
        ├── write.rs           # dd-style write w/ verification
        └── guard.rs           # "is this a removable disk?" checks
```

Separate crate, not part of the `cognitum-rs` SDK — flashing involves
raw block-device I/O and is a layering violation inside an HTTP client.
`cargo install cognitum-seed-flash` gives a single self-contained
binary users can run on Linux / macOS / Windows.

#### SDK helpers — thin, read-only

Each of the existing three SDKs (`@cognitum/sdk`, `cognitum`,
`cognitum-rs`) gets a new `seed.images.*` read-only resource that lets
the SDK user query "what seed images are available" without driving
a flash themselves:

```ts
// Node
const images = await client.seed.images.list();
// -> [{ tag: "v0.20.0", img_gz_url, sha256, size_bytes }, ...]
const latest = await client.seed.images.latest();
```

```python
# Python
images = client.seed.images.list()
latest = client.seed.images.latest()
```

```rust
// Rust
let images = client.seed().images().list().await?;
let latest = client.seed().images().latest().await?;
```

These helpers call the GitHub Releases API (`GET /repos/cognitum-one/
seed/releases`) and return typed metadata. **They do not write to
disk.** Writing is exclusively the dedicated CLI's job.

Rationale for the split: a typical consumer of the SDK is a dev-ops
script on a hub or an operator running automation. They need to
discover images via the same SDK they already use. They do not need the
SDK itself to escalate into raw-disk access — keeping that privilege
concentrated in one small, audited binary is safer.

#### CLI surface (v0.1.0)

```
cognitum-seed-flash --help
cognitum-seed-flash list                        # enumerate releases
cognitum-seed-flash describe v0.20.0            # show size/sha256/url
cognitum-seed-flash download v0.20.0 [--to DIR] # just fetch + verify
cognitum-seed-flash devices                     # list candidate disks
cognitum-seed-flash write v0.20.0 /dev/diskN    # the primary verb
      [--yes]                                   # skip interactive confirm
      [--verify]                                # default on — read-back
      [--no-unmount]                            # skip pre-unmount
      [--allow-non-removable]                   # safety override
cognitum-seed-flash doctor                      # platform preflight
```

#### Invariants the tool MUST enforce

1. **SHA256 verified before writing.** Abort if the sidecar is missing
   or the hash doesn't match. The sidecar path is the release asset
   named `<tag>.img.gz.sha256`.
2. **Target must be a removable disk by default.** Use platform APIs
   (`lsblk --json` on Linux, `diskutil info -plist` on macOS,
   `Get-Disk` on Windows). Require `--allow-non-removable` to override,
   and print the selected disk's vendor/model/size one more time with
   a 10-second countdown + typed confirmation before writing.
3. **Post-write read-back verification by default.** Re-read the first
   N MB (configurable) and compare to the source. `--verify=none` to
   skip for speed.
4. **Gzip-stream directly to block device.** Never stage an
   intermediate uncompressed image — the `.img.gz` decompresses on
   the fly, so 16 GB cards don't need 14 GB of free disk beforehand.
5. **Bytes-written progress, not "% complete".** Round-tripped through
   an atomic `fsync`; anything that can't fsync counts as write failed.

#### Release + versioning

- Initial version: `0.1.0`. Follows ADR-0006 §"pre-1.0 breaking changes
  allowed".
- Lives in the same monorepo as the SDKs but tagged independently
  (`cognitum-seed-flash-v0.1.0`, parallel to the `@cognitum/sdk-v0.2.0`
  / `cognitum-py-v0.2.0` / `cognitum-rs-v0.2.0` tag pattern).
- Publish to crates.io so `cargo install cognitum-seed-flash` Just
  Works. Keep pre-built binaries as GitHub release assets for
  Linux x86_64/aarch64, macOS arm64, and Windows x86_64.

#### Platform matrix

| Platform | Device enum | Write path | Unmount | CI |
|----------|-------------|-----------|---------|------|
| Linux | `lsblk --json` | raw `/dev/sdX` or `/dev/mmcblkN`, needs root or `cap_dac_override` | `umount` | ubuntu-latest |
| macOS | `diskutil info -plist` | raw `/dev/rdiskN`, needs `sudo` | `diskutil unmountDisk` | macos-latest |
| Windows | `Get-Disk` via PS | `\\.\PhysicalDriveN`, needs admin | `Dismount-Volume` | windows-latest |

The tool detects missing privilege and prints the exact elevation
command (e.g. `sudo cognitum-seed-flash write ...`) rather than
silently failing.

### Consequences

#### Positive

- One command replaces the ~20-line manual dd / sha / diskutil dance
  documented in `CLAUDE.md`.
- Every named "DO NOT" from `CLAUDE.md` is moved from operator memory
  into enforced code paths.
- Fresh operators get a working seed on their first try.
- The tool becomes the canonical reference flow; if the flash recipe
  needs to change (e.g. image format moves from `.img.gz` → `.zip`),
  one codebase updates, not dozens of docs.
- SDK users who want to list available images don't need to reach for
  the GitHub API themselves.

#### Negative

- New maintenance surface: a Rust binary with platform-specific
  branches and privilege elevation logic. Requires CI that actually
  exercises the write path against a loopback device or virtual disk.
- Users on very old distros may hit rustup / `sudo` / selinux corner
  cases the tool can't fully abstract away.
- Duplicates some logic available in Raspberry Pi Imager. The value is
  that it's opinionated for seed images specifically — not a general
  imaging tool.

#### Risks

- **Destroying the wrong disk.** Guarded by the removable-only default
  + typed confirmation + 10-second countdown + vendor/model echo. This
  is the primary risk class; designed around from day one.
- **Write-verify false negatives on cheap SD cards.** Some flash media
  drop writes then return stale reads. The verify pass catches exactly
  this. Low-quality cards fail the commissioning step; that's the
  intended behaviour.
- **CI coverage.** Can't cut an actual SD card in CI. Mitigation:
  loopback-mounted sparse files + a flag `--target-is-file` that skips
  the removable-disk guard for tests only.

### Alternatives considered

| Option | Why rejected |
|--------|--------------|
| Add `client.seed.flash(...)` to each SDK | Layering violation — HTTP client libraries should not perform raw block-device writes. SDKs don't ship `sudo` escalation either. |
| Use Raspberry Pi Imager's "custom image" URL feature | Works but leaves every "DO NOT" in the operator's lap. No SHA256 enforcement. No cognitum-aware disk guard. |
| Publish a shell script in the `seed` repo | Bash + `dd` + `diskutil` works on macOS / Linux but breaks on Windows. Hard to add SHA256 verification rigorously in bash without adding dependencies. |
| Embed the logic in a web-install flow (browser + WebUSB) | Would be the nicest UX but WebUSB block-device write is non-trivial and doesn't work on mobile Safari. Future work. |
| Put the tool inside `sdks/rust/` as a binary target | Conflates the library crate's versioning with the tool's. A separate `tools/seed-flash/` crate is cleaner and doesn't leak `sudo`-capable code into the SDK dependency tree. |

### Compliance

- **CLAUDE.md §"Build SD Card Image — CORRECT APPROACH"** — every
  numbered step from §1 "Flash v0.8.1 base image on 16GB SD card"
  through §8 "Flash to a DIFFERENT card and boot-test before
  publishing" maps to a CLI flag or subcommand.
- **ADR-0011** — the tool is a peer of the SDKs, not part of them, so
  the `cognitum-one/sdks` / `cognitum-one/seed` split doesn't need
  to change.
- **ADR-0007** — the SDK-level `client.seed.images.*` helpers are
  read-only and do not escalate privilege.
- **ADR-0006** — separate SemVer lane starting at `0.1.0`.

### References

- Project `CLAUDE.md` §"🏗️ Cognitum Seed Release Build Process" —
  the manual workflow this tool encodes.
- Seed images — [`cognitum-one/seed/releases`](https://github.com/cognitum-one/seed/releases)
- Related ADRs: 0006 (versioning), 0007 (security), 0011 (scope).
- Tracking issue: `cognitum-one/sdks` (to be filed alongside this ADR).

### Rollout plan

1. **ADR (this file)** — Proposed. Review + Accept.
2. **Issue** filed at `cognitum-one/sdks` covering the CLI spec +
   platform matrix + SDK helper shape.
3. **Phase 1 — CLI** (~2 weeks):
   - `tools/seed-flash/` scaffolded with `list` / `describe` /
     `download` / `devices` / `doctor` subcommands working (no write
     verb yet).
   - CI matrix: ubuntu / macos / windows running the non-privileged
     subcommands.
   - Release tag `cognitum-seed-flash-v0.1.0-alpha.1`.
4. **Phase 2 — Write verb** (~2 weeks):
   - `write` subcommand behind `--experimental` flag.
   - Loopback-disk CI test on Linux.
   - Manual testing on real SD cards against the live seed-fleet.
   - Alpha → Beta → 0.1.0 once Linux + macOS are solid.
5. **Phase 3 — SDK helpers** (~1 week):
   - `seed.images.list()` / `seed.images.latest()` added to all three
     SDKs. No new crate / npm / PyPI release gate — these wrap the
     GitHub API and land in the next SDK minor (`v0.3.0`).
6. **Phase 4 — Windows + install docs** (~1 week):
   - Windows Admin + `Dismount-Volume` path stabilised.
   - `cognitum.one/docs/flashing` operator doc.

Source for section 15 above: `cognitum-one/sdks` `docs/adr/0018-sd-card-flashing-tool.md:9-251`.

Implementation status [analysis]: **the tool does not exist in the public repository.** At commit `811cd95` there is no `tools/` directory in `cognitum-one/sdks`, no `cognitum-seed-flash` crate in the tree, and no `images` resource in any SDK's seed package (`grep -rn "images" sdks/python/cognitum/seed` returns nothing). The ADR index (`docs/adr/README.md`, reading-order item 14) labels ADR-0018 "**Proposed**" while the ADR file header says "Accepted". The ADR also points at `cognitum-one/seed/releases` for images; that repository is private, and the public images are on `cognitum-one/support` releases. The documented, working flashing procedure is the `dd` / Raspberry Pi Imager one in `cognitum-one/support/README.md` (see doc 22).

---

## 16. ADR index: Seed release audit log and open questions (verbatim)

Source: `cognitum-one/sdks` `docs/adr/README.md:159-223`.

### Scope

| In scope | Out of scope |
|----------|-------------|
| `sdks/node/`, `sdks/python/`, `sdks/rust/` | Chip simulator (ADR-0012 Executed) |
| Seed HTTP API at `https://169.254.42.1:8443/api/v1/*` | Direct mesh, cog runtime, OTA internals |
| Cloud control plane at `https://api.cognitum.one/*` | Stripe payments plumbing (sits behind `orders`) |
| Shared wire, auth, error, retry, versioning | Internal seed subsystems (see seed repo ADRs) |
| Direct Meta LLM serving and platform APIs | Meta LLM deployment or provider internals |
| Authenticated loopback Meta Proxy client and injected lifecycle provider | Treating Meta Proxy as a complete Meta LLM transport |
| Public OSS `metaharness` structured bridge and verified local execution | Private commercial MetaHarness composition |
| HarnessaaS jobs, approvals, artifacts, webhooks, receipts, and lineage | Process-only execution of untrusted customer commands |

### Seed release audit log

ADRs are synced to a specific seed firmware tag. When the seed ships a new
release, sync-check + update in place rather than forking a new ADR.

| Seed tag | Date | Impact on ADRs |
|----------|------|----------------|
| `v0.10.13` | 2026-04-22 | Initial ADR authoring baseline (submodule HEAD `76e5077`). |
| `v0.20.0`  | 2026-04-22 | Synced. Changes applied: ADR-0002 added OTA group (`/upgrade/apply`, `/upgrade/check`, `/ota/config` GET/POST, `/ota/log`, **`/ota/check-now`** new); ADR-0003 added WiFi-read allowlist + `/pair/window` authed-admin override (seed commits [#39](https://github.com/cognitum-one/seed/pull/39), [#43](https://github.com/cognitum-one/seed/pull/43)). SDK-facing endpoint count = 71 on v0.20.0 (see ADR-0002 §Endpoint inventory; earlier revisions cited 63/69). Hostname in seed examples moved `cognitum-v0.local` → `cognitum.local` (#37); no ADR used the old hostname so no change needed. Internal seed fixes (rustls `UnexpectedEof` tolerance #35, mesh `peer_id` dual-field #35) are transport-layer and do not impact SDK-facing contracts — reqwest handles the same rustls case internally. |
| `v0.20.0`  | 2026-04-22 | ADR-0016a/0016b authored. No new seed release; this ADR is the trigger for Phase 1 `SeedClient` implementation (issue `cognitum-one/sdks#2`). ADR-0011 Phase 1 rollout note patched to cite ADR-0016 as the mesh-support gate. |

### Open questions tracked across ADRs

Status legend: **Open** = active, owner must resolve; **Answered** = decision
locked in an ADR but implementation pending; **Resolved** = decision locked and
shipped/verified.

| # | Question | Owner | Status |
|---|----------|-------|--------|
| OQ-1 | Auth-header inconsistency: Node/Python use `X-API-Key`, Rust uses `Authorization: Bearer`. Which is canonical? | ADR-0003 + Rust impl (0014b) | **Answered 2026-04-22** — `X-API-Key` canonical (ADR-0003 §"Cloud auth"); Rust fix tracked at cognitum-one/sdks#10. Close once Rust 0.2.0 ships. |
| OQ-2 | No SDK currently implements the seed-direct API. Ship as submodule/subpath per SDK, or separate packages? | ADR-0011 | **Answered 2026-04-22** — one-family / subpath-per-SDK (ADR-0011 §Decision). Implementation phasing now in ADR-0011 §"Rollout phasing". Configuration shape for Phase 1 (single + mesh modes) locked in ADR-0016a/0016b. Close once each SDK ships Phase 1. |
| OQ-3 | `/api/v1/delta/stream` and `/api/v1/sensor/stream` return 501. When do SSE streams land? Ship placeholder stream types now? | ADR-0002 | **Open** — SDKs ship typed handles now and surface `NotImplementedError` on 501. Note: live v0.20.0 `/delta/stream` returns a 200 JSON snapshot (seed issue cognitum-one/seed#48), so the 501 path is seed-version-dependent; SDKs must handle both. |
| OQ-4 | `sdks/node/src/mcp-stdio.ts` + `mcp.ts` — split MCP transports (stdio local, HTTP cloud). Python/Rust only ship HTTP. Parity required? | Node/Python/Rust arch + impl ADRs | **Answered 2026-04-23** — Node ships both (ADR-0015c §9). **Rust**: stdio parity landed 2026-04-23 via `src/mcp/transport.rs` + `src/mcp/stdio.rs` (`Transport` trait, `HttpTransport`, `StdioTransport::builder()`, `McpClient`) with 5 green integration tests in `tests/mcp_stdio.rs` (ADR-0014c §"MCP stdio parity (OQ-4, 2026-04-23)"). **Python**: stdio parity landed 2026-04-23 via `cognitum/mcp/` package (`McpClient`, `StdioTransport`, `HttpTransport`, `Transport` Protocol) with 19 green tests in `tests/mcp/` (ADR-0013c §"MCP stdio parity (OQ-4, 2026-04-23)"). All three SDKs now ship both transports. |
| OQ-5 | `X-Signature` / `X-Signed` headers allowed by seed CORS (`seed/src/cognitum-agent/src/http.rs:148`) but no SDK signs requests. Signing scheme TBD. | ADR-0003 | **Open** — deferred. SDKs MUST NOT emit these headers until seed enforces them. Unblocks when the seed adds signature verification. |
| OQ-6 | `sdk-typescript/` package name `@ruv/cognitum-sdk` collided with `@cognitum/sdk`. | ADR-0012 | **Resolved 2026-04-22** — folder removed (ADR-0012 Executed). |
| OQ-7 | Error taxonomy: is every variant load-bearing? `ConflictError` / 409 has no seed producer today. | ADR-0004 | **Answered 2026-04-22** — kept as "reserved/future" in ADR-0004 (cloud orders will produce 409); no per-SDK test coverage required until a producer ships. |
| OQ-8 | 1.0 release criteria — when can SDKs drop the "pre-1.0 MINOR-breaking allowed" clause (ADR-0006)? | ADR-0006 | **Answered 2026-04-22** — criteria list added to ADR-0006 §"1.0 criteria". |
| OQ-9 | Cross-SDK trust-score protection: Python implements the 3-fail cutoff; do Node/Rust? | ADR-0007 | **Answered 2026-04-22** — ADR-0007 now MUST-requires all three SDKs to implement. Node per ADR-0015b §6; Rust per ADR-0014b §7.5; Python per ADR-0013b §6.1. |
| OQ-10 | POST idempotency surface: `idempotent=True` kwarg (Python) vs `Idempotency-Key` header. | ADR-0005 | **Answered 2026-04-22** — SDKs expose `idempotent` boolean opt-in per request (attestation); `Idempotency-Key` deferred until the seed or cloud honours it server-side. |
| OQ-11 | Tailscale-native peer discovery: should `DiscoveryProvider` include a built-in that reads the local tailnet (`tailscale status --json`) and filters for seeds? Seed does not advertise its tailnet name today. | ADR-0016a §D6 | **Answered 2026-04-23** — all three SDKs ship a `TailscaleDiscovery` provider that shells out to `tailscale status --json`, filters by a configurable hostname prefix (`cognitum-` default) or custom predicate, and maps each kept peer to `https://<DNSName>:<port>`. Stdlib-only (Node `child_process.execFile`; Python `subprocess.run`; Rust `std::process::Command` + `spawn_blocking`), no new deps, no feature flag. Tailnet carries no `device_id` / `tls_fingerprint` advertisements, so both stay `None`; callers wanting per-peer TLS pinning should combine with mDNS. Per-SDK impl notes: ADR-0015c §"Phase 3 — Tailscale discovery" (Node), ADR-0013c §"Phase 3 — Tailscale discovery" (Python), ADR-0014c §"Phase 3 — Tailscale discovery" (Rust). |
| OQ-12 | mDNS service type name: seed uses `_cognitum._tcp.local` (`seed/src/cognitum-agent/src/discovery.rs:99`). Is this the canonical SDK-facing service name, or should the SDK accept a configurable service type for air-gapped deployments that rename it? | ADR-0016a §D6 | **Open** — SDK ships `Mdns` provider with `service_type` as an optional override defaulting to `_cognitum._tcp.local`. No change needed unless an operator files a concrete use case. |
| OQ-13 | What are the production origins, exact protocol bundles, and stable operation inventories for Meta LLM and HarnessaaS? | Product owners + ADR-0020 | **Open** — SDKs require explicit origins and immutable reviewed bundles; no invented production default or GA claim. |
| OQ-14 | When will Meta LLM bind idempotency to the full ADR-0023 identity, persist complete replay results, and publish OAuth scope coverage per operation? | Meta LLM owner + ADR-0024a | **Open** — automatic POST replay remains disabled until conformance proves the corrected server contract. |
| OQ-15 | When will Meta Proxy publish one plane model, forwarding allowlist, authenticated selected-plane evidence, atomic ledger, and readiness challenge? | Meta Proxy owner + ADR-0025a/b | **Open** — affected routing, sponsored streaming, and lifecycle surfaces remain preview or blocked. |
| OQ-16 | Which exact OSS MetaHarness bridge distribution supersedes the npm `0.4.0` versus source `0.4.1` drift, and when will it publish complete JSONL schemas? | MetaHarness owner + ADR-0026a/b | **Open** — the SDK never parses human CLI prose or invokes mutable `npx` resolution internally. |
| OQ-17 | When will HarnessaaS publish durable asynchronous jobs, atomic submit idempotency, supported container or microVM isolation, signed evidence keys, and transactional webhooks? | HarnessaaS owner + ADR-0027a/b | **Open** — stable submit fails closed; legacy synchronous solve is preview-only and never executes untrusted commands through a process-only fallback. |
| OQ-18 | Which product revisions and live staging deployments are the first release candidates for the twelve-binding conformance matrix? | Release Engineering + ADR-0030a/b | **Open** — the signed release manifest must bind exact SDK artifacts, contract digests, product revisions, and deployment evidence before GA. |

ADR numbering note [analysis]: the cross-cutting ADRs relevant to the Seed are 0002, 0003, 0004, 0005, 0006, 0007, 0011, 0016a, 0016b, 0017, 0018 and `ddd/seed-domain.md`. ADR-0012 records the removal of an unrelated chip-simulator SDK. ADRs 0019-0030b concern the cloud "agentic" products (Meta LLM, Meta Proxy, MetaHarness, HarnessaaS) and say nothing about the Seed. Per-SDK ADRs: Node 0008, 0015a-c; Python 0009, 0013a-c; Rust 0010, 0014a-e (under `sdks/<lang>/docs/adr/`).

---

## 17. Contradictions between sources [analysis]

Each item names both sides and where each is stated. "Reporter" means an unverified user report in an issue; "maintainer" means a reply from a Cognitum organization member.

| # | Topic | Source A | Source B | Practical reading |
|---|---|---|---|---|
| C-1 | Firmware version the protocol describes | ADR-0002: "Synced to seed v0.20.0"; ADR index audit log ends at `v0.20.0` | The user's device runs 0.22.5; `cognitum-one/support` releases go up to `seed-v0.24.3` | The ADRs are at least two minor versions behind the device. No public changelog maps API changes between 0.20.0 and 0.22.5 onto the ADR. |
| C-2 | Auth header | ADR-0002/0003 and DDD glossary: token goes in `X-Pairing-Token`; "ADR-0003 forbids `Authorization: Bearer` for seed"; all three SDKs send `X-Pairing-Token` | Plugin (`cognitum-seed/README.md:51-61`, every `/seed-*` command): `Authorization: Bearer <token>`. support issues #25 and #26 show `curl -H "Authorization: Bearer <tok>"` working against firmware 0.22.7, and the device error text is "Bearer token required for WiFi access. Pair via USB first." A maintainer reply on #26 speaks of "bearer scheme parsing". | Firmware 0.22.x demonstrably accepts `Authorization: Bearer`. Whether it still accepts `X-Pairing-Token` is not stated anywhere public. If SDK writes fail with 401 on 0.22.5, this is the first thing to suspect. |
| C-3 | Pairing window length and how it opens | ADRs: 30-second window, opened via `POST /pair/window` from a trusted path | Plugin: "60-second window", "button hold for 3s, LED → blue" (`cognitum-seed/README.md:55`, `agents/seed-installer.md`, `skills/seed-troubleshoot/SKILL.md`) | Unresolved. support `docs/faq.md:13` speaks of "the reset button (if present on your model)", i.e. a button is not guaranteed. |
| C-4 | `POST /pair` request field | ADR-0002, all SDKs: `{"client_name": "..."}` | Plugin `commands/seed-pair.md` and `agents/seed-installer.md`: `{"clientName": "..."}` | The device response quoted in support issue #20 contains `"client_name"`, consistent with snake_case. |
| C-5 | `POST /pair` response field | Python and Rust SDKs read `token`; support issue #20 quotes the device body `{"client_name":...,"device_id":...,"paired":true,"token":"<REDACTED>"}` (fw 0.22.7) | Node SDK reads `pairing_token` (`sdks/node/src/seed/resources/pair.ts:27-31,93-101`) | On current firmware the field is `token`; the Node SDK would wrap an empty token. |
| C-6 | Streaming endpoints | ADR-0002: `/delta/stream` and `/sensor/stream` "return 501 today" | ADR-0004 load-bearing table and ADR index OQ-3: "live v0.20.0 `/delta/stream` returns a 200 JSON snapshot (seed issue cognitum-one/seed#48)" | Handle both 501 and 200-JSON. |
| C-7 | Endpoint count vs implementation | `sdks/README.md:96`: "71 seed endpoints typed and wrapped" | Per-SDK READMEs: "12 typed seed endpoints"; source: 12 + 4 mesh = 16; sdks issue #29 (reporter) "Root README overclaims endpoint count by ~4.5×" | 16 are implemented. |
| C-8 | Conflict status | ADR-0004: "no seed endpoint produces 409 today (confirmed v0.20.0)" | ADR-0002: `POST /ota/check-now` "Returns 409 if `ota.config.enabled=false`" | `ota.check_now()` can raise `ConflictError`. |
| C-9 | HTTP versus HTTPS | ADR-0002: HTTPS on 8443; plain HTTP "MUST NOT be used by SDKs"; ADR-0016b: CI must fail on `http://` literals | support docs use `http://169.254.42.1/` everywhere (`README.md:43`, `docs/api.md:3`); plugin default is `http://169.254.42.1/mcp`; support issue #14 (reporter, with maintainer agreement): "The seed's HTTPS endpoint (port 8443) is only active after WiFi setup → cert auto-provision (~2 min) → seed reboot. On first boot, only HTTP (port 80) is up" | On a Seed that has never been through WiFi setup, `https://169.254.42.1:8443` may refuse connections while `http://169.254.42.1` works. The SDK can be pointed at `http://169.254.42.1` (it accepts the `http` scheme, default port 80). |
| C-10 | No-auth over USB | ADR-0003: writes need a pairing token; only allowlisted reads are token-free | Plugin `cognitum-seed/README.md:44,61`: "USB gadget mode (port 80) requires no auth — physical cable counts as the trust anchor" | Unresolved; the plugin's claim is not in the ADRs. |
| C-11 | mDNS TXT keys | ADR-0016a: TXT carries `device_id`, `ip`, `port`, `epoch`, `vector_count`, `cert_fingerprint` | Python SDK reads keys `id` and `fp` (`discovery/mdns.py:7-11,208-209`); sdks issue #29 (reporter, quoting private seed source) says the seed publishes `fp=` truncated to 16 hex characters | See doc 20, TLS pinning caveat. |
| C-12 | Default-host TLS allowlist | ADR-0007: accept self-signed for `169.254.42.1`, `[fe80::...%*]`, `cognitum.local` "and only those" | Python ADR-0013a:63-65 also lists `localhost`; Python code allows `169.254.42.1`, `cognitum.local`, any `169.254.*`, any `fe80:*` and excludes localhost (`_transport.py:30,38-46`); Node and Rust have no host allowlist at all | See doc 20. |
| C-13 | WiFi-read allowlist membership of mesh reads | ADR-0003 allowlist names only `GET /network/mesh/status` among mesh endpoints | Python `resources/mesh.py:7-9`: "All four endpoints are part of the seed's WiFi-read allowlist" | Unresolved. |
| C-14 | `DELETE /pair/{client_name}` semantics | ADR-0002/0016a: deletes the named client | support issue #25 (reporter, confirmed by maintainer): the path argument is ignored; the call always unpairs the holder of the token used, then echoes the URL name | Calling `pair.delete("anything")` revokes your own token on fw 0.22.7. |
| C-15 | Cog runtime | Org profile: "WASM runtime — Sandboxed execution for cogs"; support `docs/getting-started.md:25`: "Cogs are small self-contained apps (Rust/WASM)" | Plugin `README.md:60-62`: cogs run "natively as an armhf binary" | See doc 22. |
| C-16 | ADR-0018 status | ADR file header: "Accepted" | ADR index: "**Proposed**"; nothing implemented | Not available. |
| C-17 | Where images are published | ADR-0018: `cognitum-one/seed/releases` | Actual public location: `cognitum-one/support/releases` | Use the support repo. |
| C-18 | Rate tier wording for unauthenticated reads | ADR-0002: unpaired tier covers "GETs under `/status`, `/identity`, most read endpoints" | ADR-0003: on WiFi "any read not on this list still requires the pairing token" | Reads off the allowlist need a token on WiFi; behaviour on USB is not spelled out. |
| C-19 | Thermal turbo write | ADR-0002 lists `GET /thermal/turbo` and `POST /thermal/boost` | Plugin `commands/seed-thermal.md`: `POST /api/v1/thermal/turbo` with `{"enabled":true}` | Unresolved. |
| C-20 | Sensor group count | ADR-0002 heading "Sensor (17)" | 16 concrete paths listed "plus device/channel probes not publicly catalogued yet" | One or more sensor paths are undocumented. |

---

## 18. Gaps / not found

- The Seed firmware repository (`cognitum-one/seed`) is private: no public `api-reference.md`, `security-model.md`, `rvf-format.md`, `sdk-guide.md`, seed `README.md`, or seed-side ADRs (ADR-040 clustering, ADR-041 sensor, ADR-042 coherence, ADR-043 thermal, ADR-048, ADR-084 mesh, ADR-091 cog sensor sources, ADR-092 MCP framework, ADR-095 loopback binding are all cited by number only).
- No request or response JSON schema is public for any sensor, coherence, thermal, optimizer-analysis, delivery, custody-sign/verify/attestation, witness-verify, store-delete, profiles, demo, wifi, firmware, cognitive or apps endpoint. The support docs point to `http://169.254.42.1/openapi.json` on a running device as the full spec; that file is not published anywhere on GitHub.
- No public statement of which headers firmware 0.22.x accepts for the pairing token (C-2), nor of the pairing-window duration on current firmware (C-3).
- No public description of lockdown activation, the mTLS certificate enrolment procedure, or how to obtain a client certificate.
- No public description of the trust-score formula beyond "3 failures → 5-minute block".
- No public RVF byte-level specification (section 14).
- No public list of the sensors a Seed has, of the "six synthetic channels" behind the 45-dim embedding, or of what `/sensor/list` returns. The word "synthetic" in the DDD model ("six synthetic channels") is not explained.
- No API change log between firmware 0.20.0 and 0.22.5/0.24.3 expressed in terms of endpoints (release notes are covered in doc 22).
- The ADR references to `CLAUDE.md` "Cognitum Seed Release Build Process" and `CLAUDE.local.md` (SSH tunnel fixture) point at files that are not in the public repository (the public `CLAUDE.md` has no such section).
- ADR-0002's "Sources" column cites a "live probe on 169.254.42.1"; the probe output is not published.
