title:	health-monitor v1.2.3 — reconcile registry/source drift
tag:	health-monitor-v1.2.3
draft:	false
prerelease:	false
immutable:	false
author:	proffesor-for-testing
created:	2026-06-19T11:43:39Z
published:	2026-06-19T11:44:06Z
url:	https://github.com/cognitum-one/cogs/releases/tag/health-monitor-v1.2.3
asset:	cog-health-monitor-arm
--
Version-only bump (1.2.1→1.2.3, no code change) to close a registry/source drift: the fleet shipped **1.2.2** with no committed source. This release marks a **reproducible** armv7 build whose bytes match the published store binary.

**Artifact** (also at `gs://cognitum-apps/cogs/arm/cog-health-monitor-arm`)
- `cog-health-monitor-arm` · armv7-unknown-linux-gnueabihf · `cargo zigbuild`
- SHA-256: `877eefe71535163049b2e0b566c7cb6abb7c5cd7a90e81c82f27d22baea45b78`
- source_sha: `72e2b8403b7cfb77f80b8105b4b388b1dc3c8770`

**Verified**: seed-only install on bench seed `b9a065a9` → agent reports `v=1.2.3 running`, on-disk sha == built sha. Fleet registry updated (version/sha/source_sha).

Prevention guards: seed#204 · context: cogs#38

🤖 Generated with Ruflo & AQE
