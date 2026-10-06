# Cognitum Seed v0.24.3
tag: seed-v0.24.3
published: 2026-08-13T15:12:37Z
prerelease: false
assets:
  - cognitum-agent-v0.24.3-arm (9244608 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm
  - cognitum-agent-v0.24.3-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm.sha256
  - cognitum-agent-v0.24.3-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-agent-v0.24.3-arm.sig
  - cognitum-csi-relay-v0.24.3-arm (658592 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm
  - cognitum-csi-relay-v0.24.3-arm.sha256 (97 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm.sha256
  - cognitum-csi-relay-v0.24.3-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.3/cognitum-csi-relay-v0.24.3-arm.sig

# Cognitum Seed v0.24.3

Patch release reducing steady-state Mesh control-plane reads and hardening CSI accepted-packet state. It preserves the v0.24.2 on-device data, identity, pairing, and cog contracts.

## Changes since v0.24.2

- Replace unconditional Mesh peer, CRL, and ACL polling with protocol-v1 versioned snapshots. The Seed persists the last applied scope, versions, and payloads atomically; unchanged heartbeats fetch no snapshots, while legacy server responses remain supported during fleet adoption.
- Apply CRL snapshots before peers, remove revoked peers and routes immediately, retain the last valid same-scope CRL across snapshot failures, and retry missing, malformed, stale, or mismatched snapshots without discarding valid cached control state.
- Persist authoritative CSI accepted-packet state in the dedicated relay data directory. Packet-specific validation, replay high-water reservations, bounded source/type cursors, compatibility preflight, and fail-closed state handling prevent rejected traffic from refreshing data-source availability.
- Reconcile the Seed inference evidence contract with the accepted-packet authority; synthetic and unauthenticated compatibility paths remain explicitly distinguished from verified real-source evidence.

## Compatibility and rollout

- The Mesh server must remain in `MESH_LEGACY_HEARTBEAT_PAYLOAD=auto` while older Seeds are active. Setting it to `never` is not part of this release.
- OTA replaces only the agent binary. Device identity, TLS and pairing material, WiFi configuration, vector data, installed cogs, and the persisted Mesh control cache are preserved.
- The relay artifact and compatibility preflight are a separate Path-B OTA asset. A missing or incompatible relay update must not prevent the agent update, but ADR-108 relay claims require its signed artifact and hardware preflight to pass.
- Fleet rollout starts with one signed candidate OTA, advances through the supported percentage-gated Path-B channel, and promotes the public Path-A `latest.json` only after staged health evidence. Path A itself is not cohort-aware.

## Publication gates

- Required Seed CI and security checks pass on the exact release revision.
- The canonical `Dockerfile.armhf` build uses `mesh,sparse-llm`; the extracted ARM ELF reports `0.24.3`, and its SHA-256 matches every published target.
- The Ed25519 signature over the raw 32-byte SHA-256 digest verifies against the public key embedded in the agent before publication.
- A connected physical Seed performs the update through the OTA client—not a manual binary copy—and proves signature verification, atomic replacement, restart, exact hash, retained Mesh cache, protocol-v1 heartbeats, and an executable rollback artifact.
- The v0.24.2 manifests and immutable artifact hashes are preserved before any production pointer changes.
- Legacy Mesh payload retirement remains gated on seven consecutive days of full active-fleet protocol-v1 adoption and the remaining ADR-140 authentication and scope conditions.

