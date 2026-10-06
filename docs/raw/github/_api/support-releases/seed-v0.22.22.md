# Cognitum Seed Agent v0.22.22
tag: seed-v0.22.22
published: 2026-07-06T12:21:02Z
prerelease: false
assets:
  - cognitum-agent-v0.22.22-arm (7277904 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm
  - cognitum-agent-v0.22.22-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm.sha256
  - cognitum-agent-v0.22.22-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.22/cognitum-agent-v0.22.22-arm.sig

# Cognitum Seed v0.22.22

Fixes FAT corruption of the USB trust certificate file, which is very likely the actual root cause of the original "Not Secure" browser report — the trust installer was silently failing on macOS even when a customer ran it correctly.

## Fixed — trust/cognitum-ca.pem corrupted by an unsafe gadget-image write

`sync_ca_to_gadget()` (`auto-ca-cert.sh`) loop-mounted `gadget.img` read-write while `cognitum-gadget.service` still had it bound as the active USB mass-storage backing file — the exact FAT corruption pattern seed#244 already identified and worked around in `auto-first-boot.sh` and `update-gadget-docs.sh`, but `sync_ca_to_gadget()` never got the same fix.

Confirmed on hardware: a device's `trust/cognitum-ca.pem` had 163 trailing NULL bytes appended after a valid PEM footer (785 bytes of real content in a 948-byte file). `openssl` silently ignores the trailing garbage and reports the certificate as fine — which is why every fingerprint check earlier in this investigation looked correct — but macOS's Security framework rejects the whole file outright (`SecCertificateCreateFromData: Unknown format in import`), so `security add-trusted-cert` fails with no visible error. This means the trust-install step could fail silently for any customer, independent of the onboarding-instructions fix shipped in v0.22.20.

- `sync_ca_to_gadget()` now uses the same stop-service/mount/write/unmount/restart-service pattern as the other two gadget writers.
- `update-gadget-docs.sh` (doc-rev 2 → 3): while already safely mounted for the README/STATUS rewrite, compares `trust/cognitum-ca.pem` against the source `/var/lib/cognitum/tls/ca.pem` byte-for-byte and repairs it if different — this is what actually fixes already-corrupted files on the fleet without waiting for a fresh cert issuance.
- Migration sentinel bumped to v3 so devices already migrated to rev 2 (from v0.22.20/v0.22.21) get re-triggered for this repair too.

## Validation

- **Host:** `cargo check` clean, all 1051 unit tests pass; `bash -n` clean on both modified scripts.
- **On-hardware:** confirmed the corruption directly (948-byte file, 785 bytes of valid PEM, 163 trailing NULL bytes) on a fielded test seed, then verified the repaired `sync_ca_to_gadget()` and the doc-rev 3 migration against it.

## See also

- v0.22.20 (trust-install onboarding regression fix)
- v0.22.21 (force re-issue of old 1825-day-validity certs)
- platform-docs ADR-093

