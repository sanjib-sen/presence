# Cognitum Seed Agent v0.22.20
tag: seed-v0.22.20
published: 2026-07-06T09:17:09Z
prerelease: false
assets:
  - cognitum-agent-v0.22.20-arm (7277912 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm
  - cognitum-agent-v0.22.20-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm.sha256
  - cognitum-agent-v0.22.20-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.20/cognitum-agent-v0.22.20-arm.sig

# Cognitum Seed v0.22.20

TLS trust-install onboarding fix + device leaf certificate validity reduction. Binary-compatible with paired clients and existing cog manifests.

## Fixed — browser "Not Secure" warning surfaced by an external contributor

An external contributor reported their Seed's `https://` link shows as "Not Secure" with no trust chain the browser recognizes. Investigation found the private CA architecture (ADR-061) works correctly, but two real defects were compounding the symptom — see platform-docs ADR-093 for the full writeup.

### 1. Trust-install onboarding regression
`auto-first-boot.sh`'s USB gadget `README.txt`/`STATUS.txt` generator had regressed the ADR-075 trust-install step (`trust/install-trust.*`) — never mentioned, omitted from the file listing — and leaked internal provisioning language ("TLS Status: TEMPORARY (run sign-device-cert.sh)") to customers. Every seed that had already completed first-boot carried this permanently, with no trigger to ever refresh it.

Fixed by extracting the generator into a new, idempotent `update-gadget-docs.sh` (doc-rev gated) embedded in the agent binary, so this OTA delivers the corrected README/STATUS to already-provisioned seeds via a one-time migration sentinel — no new SD image required. `guide.html`/`open.html` onboarding now leads with the on-drive `trust/` installer instead of a manual `ssh + cat ca.pem` workaround.

### 2. Leaf certificate validity exceeded Apple's browser cap
Device leaf certs were issued at 1825 days (5 years), exceeding Apple's 825-day maximum for browser-trusted TLS — Safari rejected the certificate even after a user correctly installed and trusted the Device CA. Reduced to 825 days across every issuance path (cloud cert-signer, local-CA fallback, legacy manual provisioning), with expiry-aware renewal (`openssl -checkend`) added to `auto-ca-cert.sh` and the agent's existing 6-hourly OTA-check loop, replacing the previous unconditional skip.

## Validation

- **Host:** `cargo check` clean, all 1051 existing unit tests pass; all modified/new shell scripts pass `bash -n`.
- **On-hardware (`cognitum-8b40`):** deployed the built binary, confirmed `bootstrap_helpers()` installed the new script + systemd unit and the migration fired — `README.txt`/`STATUS.txt` rewritten live, observed via the mounted USB drive; `guide.html` serves the corrected text; `/api/v1/status` healthy; the checkend-gated skip/renew logic validated against both the live cert and a synthetic near-expiry cert; a forced OTA loop iteration (`POST /api/v1/ota/check-now`) exercised the new renewal-check code path with no regression.

## See also

- platform-docs ADR-093 (full investigation + design rationale, including why a public-cert/ACME path was evaluated and rejected for the primary USB flow)
- cognitum-one/mesh#7 (matching `cognitum-cert-signer` validity fix)

