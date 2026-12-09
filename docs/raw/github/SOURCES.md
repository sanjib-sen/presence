# Third-party repositories used as sources

These repositories were cloned here on 2026-10-06 and read to write `docs/20` to `docs/30`. The clones are not stored
in this repository. To restore one, clone it and check out the commit shown.

| Folder | Repository | Commit read |
|---|---|---|
| `RuView/` | https://github.com/ruvnet/RuView | `0b15c0ebc94766f5394f14e7f000d3b6b7e50fed` |
| `sdks/` | https://github.com/cognitum-one/sdks | `811cd958aba0aedd63317a550c121f7963dc792a` |
| `support/` | https://github.com/cognitum-one/support | `bf9af9c44b5b111da2b68086d11fd6213099b6c0` |
| `cogs/` | https://github.com/cognitum-one/cogs | `8970f99e27a62b35e1a2789af87a9be8232d5d56` |
| `cognitum-claude-plugin/` | https://github.com/cognitum-one/cognitum-claude-plugin | `83f7adb33194bed33ee552b24423e5117f527687` |
| `.github/` | https://github.com/cognitum-one/.github | `b1442828bc2e12240249a4108ebb75b25778bf91` |
| `RuView-latest/` (cloned 2026-12-06) | https://github.com/ruvnet/RuView | `ac573401e290f894bae13bf01d4b7cbda71b5995` |
| `esp32-wifi-radar/` (cloned 2026-12-06) | https://github.com/Sudhakaran7/esp32-wifi-radar | `5421b18817ce88727e04f363602d4d2dacddff1c` |

```bash
git clone https://github.com/ruvnet/RuView docs/raw/github/RuView
git -C docs/raw/github/RuView checkout 0b15c0ebc94766f5394f14e7f000d3b6b7e50fed
```

`provision.py`, used to configure the ESP32 boards, is at `RuView/firmware/esp32-csi-node/provision.py`.

The folders `_api/` and `_parts/` next to this file hold release notes, issue threads and extracts collected during
the research and are kept in this repository.
