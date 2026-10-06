# Cognitum Seed Agent v0.22.2
tag: seed-v0.22.2
published: 2026-05-12T14:31:39Z
prerelease: false
assets:
  - cognitum-agent-v0.22.2-arm (6950208 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm
  - cognitum-agent-v0.22.2-arm.sha256 (93 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm.sha256
  - cognitum-agent-v0.22.2-arm.sig (128 bytes) https://github.com/cognitum-one/support/releases/download/seed-v0.22.2/cognitum-agent-v0.22.2-arm.sig

## [0.22.2] — 2026-05-12

Onboarding bug-fix pack against @mondweep's report (cognitum-one/seed#137).
No new features; four shipping MCP clients that broke against v0.22.1 are
unblocked, the `/api/v1/store/truncate-confirm` EPERM is gone, and the
`@cognitum/cog-dev` npm references in the in-house pages are replaced
with the working manual recipe.

### Fixed (support#11 — HIGH)
- **MCP `initialize` + `tools/list` now negotiate per-client.** Pre-2025-11-25
  clients (Claude Desktop, Claude Code 2.1.x, mcp-remote, anything on
  `@modelcontextprotocol/sdk` that hasn't shipped 2025-11-25 support)
  Zod-rejected the seed's response because the seed unconditionally
  emitted `capabilities.tasks` and per-tool `execution` plus non-standard
  annotation keys (`authClass`, `scope`, `group`, `relatedTools`). The
  agent now inspects `clientInfo.protocolVersion` from `initialize`:
  - Modern clients (>= 2025-11-25) see the full payload unchanged.
  - Legacy clients see `protocolVersion: 2024-11-05`, no
    `capabilities.tasks`, and a sanitized tool list — `execution` is
    dropped, the non-standard annotation keys move under
    `annotations.experimental`.
- Internal test helper `init_server()` mirrors a modern handshake so
  contract tests that bypass `handle_initialize` keep asserting the
  modern shape.

### Fixed (support#13 — MEDIUM)
- `POST /api/v1/store/truncate-confirm` no longer returns EPERM. The
  underlying `set_len()` on a live fd was failing when an upstream
  `rvf-runtime::RvfStore` mmap on the same path held the inode. Switched
  to the atomic-replace pattern (write tmp + fsync + `rename(2)` +
  reopen). Strictly more robust — the new inode replaces the old one,
  the old inode is released when its last reference is dropped.

### Fixed (support#12 — MEDIUM, doc)
- Removed `npx -y @cognitum/cog-dev mcp connect ...` references from
  `guide.html` and `framework.html` (the npm package does not exist —
  404 on `https://registry.npmjs.org/@cognitum/cog-dev`). Replaced with
  the manual `claude mcp add cognitum-seed --transport http --header
  "Authorization: Bearer <token>" http://169.254.42.1/mcp` recipe, which
  works for legacy clients once support#11 lands (this release).

### Documented (cognitum-one/seed#128)
- ADR-047 §2.1 records the dual-emit/dual-accept `Mcp-Session-Id`
  contract introduced in v0.21.12. The `X-MCP-Session` legacy alias
  removal is tracked separately in seed#148.
- ADR-037 §1.1 codifies the RVF file-header witness anchor invariant:
  32 bytes at offset `0x10` are the chain's *starting* anchor (all
  zeros), not the current head. Concrete correctness target for #123.
- ADR-092 documents the canonical browser MCP handshake (capture
  `Mcp-Session-Id` from `initialize`, echo on every subsequent fetch).
- `docs/seed/release-process.md` (NEW) — dual-publish convention
  (Path A `gs://cognitum-apps/` + Path B `gs://cognitum-firmware/` +
  GitHub seed + GitHub support), end-to-end manual flow, asset naming,
  monitoring + rollback.

### Verified on hardware
- cognitum-8b40 (Pi Zero 2 W, sideloaded v0.22.2-rc): all 4 MCP
  cases pass (legacy initialize / legacy tools/list / modern
  initialize / modern tools/list).
- Local: 995/995 tests pass.

### Side action — v0.22.1 publish completed retroactively
Per the new release-process.md "all four targets" rule, v0.22.1 had
only shipped to Path A + GitHub tag (no assets). Backfilled Path B
(signed binary + `cognitum-agent.sig`), GitHub seed asset attachments,
and `cognitum-one/support seed-v0.22.1` before tagging this version.

[0.22.2]: https://github.com/cognitum-one/seed/releases/tag/v0.22.2


