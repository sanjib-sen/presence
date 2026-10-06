# Cognitum Seed Agent v0.22.21
tag: seed-v0.22.21
published: 2026-07-06T11:30:39Z
prerelease: false
assets:
  - cognitum-agent-v0.22.21-arm (7277904 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm
  - cognitum-agent-v0.22.21-arm.sha256 (94 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm.sha256
  - cognitum-agent-v0.22.21-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.21/cognitum-agent-v0.22.21-arm.sig

# Cognitum Seed v0.22.21

Forces re-issuance of TLS leaf certificates signed under the pre-v0.22.20 5-year (1825-day) policy. Binary-compatible with paired clients and existing cog manifests.

## Fixed — old 5-year certs never self-corrected, breaking Safari indefinitely

v0.22.20 reduced device leaf certificate validity to 825 days (Apple's browser-trusted TLS cap) and fixed the corresponding source in the `cognitum-cert-signer` Cloud Function. That fix was merged but the live Cloud Function was never actually redeployed until today — every cert issued between the merge and the redeploy (and every cert issued before it) was still a 5-year cert, confirmed live on a fielded test seed that connected to WiFi for the first time today and received a fresh 1825-day certificate from the not-yet-redeployed function.

Separately, and more durably: the existing renewal checks (`auto-ca-cert.sh`'s `-checkend` skip-check, and the agent's periodic `check_cert_renewal()`) only look at time-to-expiry. A 5-year cert with 4+ years left on it would never trigger renewal on its own, so simply redeploying the Cloud Function does nothing for certs already issued — they'd sit there, still breaking Safari, for years.

Added an independent check: total validity span (`notAfter - notBefore`), not time-to-expiry. Any cloud-issued leaf with more than 825 days of span is force-reissued, the same way the seed#197 CA-migration guard forces a re-issue on a bad CA. Convergent: a cert issued under the now-fixed policy already has <=825 days of span, so this check becomes a no-op from then on.

## Validation

- **Host:** `cargo check` clean, all 1051 unit tests pass; `bash -n` clean on the modified script.
- **On-hardware:** deployed the updated script to a fielded test seed carrying a live 1825-day cert issued earlier the same day. Confirmed it logged the pre-ADR-093-policy detection, force-reissued through the redeployed cert-signer, and the resulting cert measured exactly 825 days. A follow-up run against the fresh cert correctly skipped (idempotent). Agent health confirmed via `/api/v1/status` after restart.

## See also

- v0.22.20 (original 825-day validity fix + trust-install onboarding fix)
- platform-docs ADR-093

