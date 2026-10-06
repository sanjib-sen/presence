# Cognitum Seed Agent v0.24.1
tag: seed-v0.24.1
published: 2026-07-31T14:03:16Z
prerelease: false
assets:
  - cognitum-agent-v0.24.1-arm (9048000 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm
  - cognitum-agent-v0.24.1-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm.sha256
  - cognitum-agent-v0.24.1-arm.sig (129 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.24.1/cognitum-agent-v0.24.1-arm.sig

# Cognitum Seed v0.24.1

Release candidate for standalone Seed ownership and account-backed cloud inference. It includes the v0.24.0 feature candidate plus the final authorization and operational-truthfulness fixes merged before canary verification.

## Changes since the v0.24.0 candidate

- Scope the USB-established `owner-browser` bearer to owner OAuth routes. It cannot authorize controller/admin endpoints; V0 controller pairing remains independent.
- Return `503 Service Unavailable` when the live cog registry cannot be fetched or parsed instead of returning a success response containing an error object.
- After applying cog configuration, verify that a restarted cog survives its initial startup window before reporting `restarted: true`.
- Log unsupported cog configuration types when their values are deliberately withheld from the command line.
- Report Cognitum account connection truthfully: account-backed Cloud AI additionally requires a compatible `cloud-inference` cog v0.1.1 or newer.
- Reap cog children after ordinary exit and use the same zombie-aware liveness predicate for app listing and restart decisions (#298).
- Distinguish a reachable Seed whose hub/provider cog failed from a genuinely offline Seed in Tier-3 failure messages.

## Verification required before publication

- All required CI lanes must pass on the exact release revision.
- Build the exact armhf artifact from that revision and record its SHA-256 digest.
- Retain and verify the v0.23.3 rollback artifact before canary installation.
- Install the exact candidate on the USB canary and verify reported version and executable digest.
- Verify USB owner claim, Cognitum sign-in state, account-dashboard link, logout, and absence of token material in browser-visible output.
- From LAN, verify the owner bearer can access owner OAuth status but cannot authorize a controller/admin endpoint.
- Verify V0 controller pairing remains independent.
- Verify cog-registry outage behavior and a representative cog configuration restart on the device.
- Do not publish account-backed Tier-3 capability until `cloud-inference` v0.1.1 or newer is production-published and verified separately.

