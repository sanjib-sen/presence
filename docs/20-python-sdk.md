# 20 — Cognitum Python SDK (`cognitum-sdk`, import name `cognitum`): complete reference

Scope: the official Python SDK published by Cognitum in `cognitum-one/sdks` (directory `sdks/python`), with the `cognitum.seed` package documented exhaustively and the cloud parts summarized. Everything below was taken from the SDK source, its tests, its ADRs and its changelogs; nothing was taken from a device. Statements that are the author's reading of the code rather than Cognitum's documentation are marked **[code reading]**.

Sources (local clones under `/Users/sanjib/codes/cognitum/docs/raw/github/sdks/`, commit `811cd958aba0aedd63317a550c121f7963dc792a`, 2026-09-21):

- `sdks/python/README.md`, `sdks/python/CHANGELOG.md`, `sdks/python/pyproject.toml`
- `sdks/python/cognitum/**` (source), `sdks/python/tests/**` (tests and fixtures)
- `sdks/python/docs/adr/0009`, `0013a`, `0013b`, `0013c`
- `README.md`, `CHANGELOG.md`, `capabilities/sdk-release.v1.json`, `docs/adr/*`
- The installed copy at `/Users/sanjib/codes/cognitum/.venv/lib/python3.13/site-packages/cognitum/` (version 0.3.0 from PyPI)

**How the examples were checked.** Every code example in sections 3 to 12 was executed on 2026-10-06 against the installed `cognitum-sdk` 0.3.0 with the HTTP layer replaced by an in-process `httpx.MockTransport` that returns the JSON shapes found in the SDK's own tests. The examples therefore are known to run and to produce the shown Python objects; they have **not** been run against a real Seed (the device was deliberately not contacted for this document). Where an example needs a real device to mean anything, that is said.

Contents

1. What the package is, versions, install (pip and uv)
2. The 60-second summary for a Seed on USB
3. `SeedClient` and `AsyncSeedClient`
4. Configuration types: `SeedAuth`, `SeedTLS`, `SeedFailover`, `SeedClientOptions`, `Endpoint`, `normalise_options`
5. Per-call options: `CallOptions`
6. Resources and models: status, identity, pair, store, custody, witness, ota, mesh
7. Sessions
8. Peers, routing, failover, health probe
9. Token book and secrets
10. Discovery: explicit, mDNS, Tailscale
11. Errors: hierarchy and triggers
12. Retry and backoff
13. TLS behaviour in detail
14. What the SDK does not cover (and how to reach those endpoints)
15. The non-seed parts of the package
16. How the Node and Rust SDKs differ
17. Contradictions between sources
18. Gaps / not found

---

## 1. Package, versions, install

### 1.1 Names and versions

| Item | Value | Source |
|---|---|---|
| PyPI distribution | `cognitum-sdk` | `sdks/python/pyproject.toml:6` |
| Import name | `cognitum` | `sdks/python/README.md:16-19` |
| Why they differ | "the project name `cognitum` on PyPI belongs to an unrelated third party" | `sdks/python/README.md:16-19`; `CHANGELOG.md:145-154` |
| Python | `>=3.10` | `pyproject.toml:11` |
| Runtime dependency | `httpx>=0.25.0` (only one) | `pyproject.toml:12` |
| Optional extra `mdns` | `zeroconf>=0.131` | `pyproject.toml:20` |
| Optional extra `dev` | `pytest>=8.0`, `pytest-asyncio>=0.23`, `pytest-cov>=5.0`, `respx>=0.21`, `ruff>=0.15`, `mypy>=1.13` | `pyproject.toml:21-28` |
| License | Apache-2.0 from 0.4.0; MIT up to and including 0.3.0 | `pyproject.toml:10`; `sdks/python/CHANGELOG.md:84-86`; installed 0.3.0 metadata says `License: MIT` |
| Typed | ships `py.typed` | `sdks/python/cognitum/py.typed` |
| Version in the repository | `0.4.0` | `pyproject.toml:7` |
| Version on PyPI | `0.3.0` according to `capabilities/sdk-release.v1.json` (`languages.python.registryVersion`, verified 2026-07-19); the root README says "published `0.3.0`; `0.4.0` prepared on `main`" | `capabilities/sdk-release.v1.json`; `README.md:12` |
| Version installed locally | `0.3.0` (`uv.lock` in `/Users/sanjib/codes/cognitum`, resolved 2026-09-29) | local `uv.lock`, `.venv` |
| Firmware it was verified against | "seed firmware `v0.20.0`" (release 0.2.0, 2026-04-23) | `CHANGELOG.md:176-177` |

The `cognitum.seed` package is byte-for-byte the same in the installed 0.3.0 and in the repository's 0.4.0 except for one error-message string in `seed/discovery/mdns.py` (0.3.0 says `pip install cognitum[mdns]`, 0.4.0 says `pip install cognitum-sdk[mdns]`). Verified with `diff -r`. Everything in sections 3 to 13 therefore applies to both.

`cognitum.__version__` is unreliable: the installed 0.3.0 reports `"0.1.0"`; the repository source says `"0.4.0"`. Use `importlib.metadata.version("cognitum-sdk")` instead. **[code reading]**

### 1.2 Install with pip

From `sdks/python/README.md:8-21`:

```bash
pip install cognitum-sdk
# optional: mDNS discovery
pip install "cognitum-sdk[mdns]"
```

### 1.3 Install with uv

Cognitum's documentation does not mention uv. The commands below are the ordinary uv equivalents of the pip commands above; the first is what the project in `/Users/sanjib/codes/cognitum` already uses (its `pyproject.toml` lists `cognitum-sdk>=0.3.0` and `uv.lock` pins `cognitum-sdk 0.3.0` plus `httpx`).

```bash
# inside a uv project (adds to pyproject.toml and uv.lock)
uv add cognitum-sdk
uv add "cognitum-sdk[mdns]"        # with mDNS discovery

# into an existing virtualenv, pip-style
uv pip install cognitum-sdk
uv pip install "cognitum-sdk[mdns]"

# run a script in the project environment
uv run seed_check.py
```

### 1.4 From source

From `cognitum-one/sdks` `CLAUDE.md` ("Build & test"):

```bash
cd sdks/python && pip install -e ".[dev]" && pytest && ruff check . && mypy
```

Set `SKIP_SEED_INTEGRATION=1` to make the live-device tests skip unconditionally. The live tests expect a Seed reachable at `https://localhost:18443` through an SSH tunnel (`sdks/python/tests/seed/integration/test_seed_live.py:1-10`).

### 1.5 Import map

```python
import cognitum                       # lazy top level (PEP 562); cheap
from cognitum.seed import SeedClient  # does not import any cloud module
from cognitum import SeedClient       # same class, resolved lazily
from cognitum import Cognitum         # cloud client (api.cognitum.one)
```

`cognitum/__init__.py` resolves these names lazily: `Cognitum`, `AsyncCognitum`, `SeedClient`, `AsyncSeedClient`, the error classes (`CognitumError`, `AuthError`, `AuthReason`, `RateLimitError`, `ValidationError`, `NotFoundError`, `NotImplementedError`, `ConflictError`, `ServiceUnavailableError`, `ApiError`, `NetworkError`, `TimeoutError`, `ParseError`, `ConfigError`) and the cloud types. Source: `sdks/python/cognitum/__init__.py:47-88`.

Everything exported by `cognitum.seed` (its `__all__`, `sdks/python/cognitum/seed/__init__.py:95-175`):

```
Clients:    SeedClient, AsyncSeedClient, SeedSession, AsyncSeedSession
Config:     Endpoint, Routing, SeedAuth, SeedClientOptions, SeedFailover, SeedTLS, normalise_options
Mesh:       Peer, PeerErrorClass, PeerSet, PeerState, TokenBook, InMemoryTokenBook, SecretString, pair_all
Discovery:  DiscoveredPeer, DiscoveryProvider, ExplicitDiscovery, TailscaleDiscovery
            (MdnsDiscovery is only in cognitum.seed.discovery, behind the mdns extra)
Per-call:   CallOptions, Consistency, DISABLE_RETRY, Prefer
TLS:        SeedPinnedVerifier
Retry:      RetryPolicy, compute_delay, compute_delay_ms, is_retriable, parse_retry_after
Errors:     ApiError, AuthError, AuthReason, CognitumError, ConfigError, ConflictError, NetworkError,
            NotFoundError, NotImplementedError, ParseError, RateLimitError, ServiceUnavailableError,
            TimeoutError, TlsPinError, TrustScoreBlockedError, UnsupportedError, ValidationError
Models:     ClusterHealth, Epoch, Identity, MeshPeer, MeshPeers, MeshStatus, OtaCheckNowResponse,
            OtaConfig, PairCreateResponse, PairStatus, QueryMatch, Status, StoreIngestRequest,
            StoreQueryResult, StoreStatus, SwarmStatus, VectorUpsert, WitnessChain
Diagnostic: map_error
```

Note that `cognitum.seed.NotImplementedError` and `cognitum.seed.TimeoutError` deliberately shadow the Python builtins of the same name; import them under an alias if you also need the builtins.

---

## 2. The 60-second summary for a Seed on USB

```python
from cognitum.seed import SeedClient, SeedAuth, SeedTLS

# No tls= argument: for 169.254.42.1 the SDK disables certificate verification
# on its own and emits one UserWarning. Passing tls=SeedTLS(insecure=True) does
# the same without the warning.
with SeedClient("https://169.254.42.1:8443") as seed:
    st = seed.status()                 # GET /api/v1/status
    print(st.device_id, st.epoch, st.total_vectors, st.dimension, st.paired)
    print(st.extra)                    # everything the SDK does not model, e.g. roles
    print(seed.identity().extra)       # GET /api/v1/identity
    print(seed.pair.status())          # GET /api/v1/pair/status
    print(seed.store.status())         # GET /api/v1/store/status
```

What to know before relying on it:

- The SDK wraps **16 endpoints** (12 "Phase 1" plus 4 mesh reads). It has **no** method for sensors, cogs (`/api/v1/apps/...`), coherence, thermal, WiFi or firmware upgrade. Presence detection needs those; use `httpx` directly for them (section 14).
- The SDK sends the pairing token as `X-Pairing-Token`. Other public sources show firmware 0.22.x being driven with `Authorization: Bearer <token>` (section 17, item 2). If paired calls return 401/403 on your firmware, that is the first thing to check.
- `https://169.254.42.1:8443` may refuse connections on a Seed that has not completed WiFi setup; a maintainer-acknowledged issue says only plain HTTP on port 80 is up at first boot (`cognitum-one/support` issue #14). `SeedClient("http://169.254.42.1")` is accepted by the SDK.
- Three consecutive 401/403 responses from the same endpoint make the SDK raise `TrustScoreBlockedError`; the device blocks an IP for five minutes after three auth failures (section 11.3).

---

## 3. `SeedClient` and `AsyncSeedClient`

Source: `sdks/python/cognitum/seed/_client.py:474-677`, `sdks/python/cognitum/seed/_async_client.py:359-577`.

### 3.1 Constructor

```python
SeedClient(
    endpoints: str | Sequence[str] | DiscoveryProvider,
    *,
    auth: SeedAuth | None = None,
    tls: SeedTLS | None = None,
    routing: str = "session",
    failover: SeedFailover | None = None,
    timeouts: tuple[float, float, float] = (5.0, 30.0, 60.0),
    max_retries: int = 3,
    max_elapsed_ms: int = 60_000,
    user_agent: str = "cognitum-python-seed/0.2.0",
    health_interval: float | None = None,
    token_book: TokenBook | None = None,
) -> None
```

`AsyncSeedClient` has the identical signature.

| Parameter | Default | Meaning | Validation / notes |
|---|---|---|---|
| `endpoints` (positional) | required | One URL, a list/tuple of URLs, or a `DiscoveryProvider`. `"host:port"` without a scheme becomes `https://host:port`. Port defaults to 8443 for `https`, 80 for `http`. | Empty string, empty list, unsupported scheme, unparseable host, wrong type, or a provider that returns no peers raise `ConfigError(field="endpoints")` at construction. |
| `auth` | `None` → `SeedAuth()` | Credentials. A `pairing_token` given here is copied into the token book for every endpoint that has no entry yet. | See 4.1. |
| `tls` | `None` | TLS trust configuration. `None` has a special meaning: the default-host allowlist applies (section 13). Passing any `SeedTLS(...)`, even an empty one, turns the allowlist off. | `ConfigError(field="tls")` at construction when no trust material is available for the host. |
| `routing` | `"session"` | One of `"session"`, `"pinned"`, `"round-robin"`, `"read-any-write-one"`. | Any other value → `ConfigError(field="routing")`. **Only stored; no code reads it.** The Python ADR says "only `session` is wired" (`0013c:666-667`). |
| `failover` | `None` | A `SeedFailover`. | **Only stored; no code reads it.** [code reading] |
| `timeouts` | `(5.0, 30.0, 60.0)` | `(connect, read, total)` seconds. Applied to httpx as `connect=connect, read=read, write=read, pool=connect`. | Must be 3 positive numbers, else `ConfigError(field="timeouts")`. The third value is validated but not passed to httpx; the overall budget is `max_elapsed_ms`. [code reading] |
| `max_retries` | `3` | Retries after the first attempt (so up to 4 attempts per retry round). | |
| `max_elapsed_ms` | `60_000` | Wall-clock budget for one call across all peers and retries. | Checked before each backoff sleep, not during it (section 12). |
| `user_agent` | `"cognitum-python-seed/0.2.0"` | `User-Agent` header. | The default string still says 0.2.0 in 0.3.0 and 0.4.0. |
| `health_interval` | `None` (off) | Seconds between background `GET /api/v1/status` probes of every endpoint. | Must be > 0, else `ConfigError(field="health_interval")`. Sync client: a daemon thread starts in the constructor. Async client: the probe task starts only in `__aenter__` (i.e. when used with `async with`). |
| `token_book` | `None` → new `InMemoryTokenBook()` | Per-endpoint pairing-token store. | See section 9. |

Construction never contacts the device, with one exception: a `DiscoveryProvider` passed as `endpoints` has its `discover()` called once in the constructor.

Headers sent on every request (`_transport.py:183-199`, `_client.py:295-299`):

```
Content-Type: application/json
Accept: application/json
User-Agent: cognitum-python-seed/0.2.0
X-Correlation-Id: <uuid4, new per call, same across retries of that call>
X-Pairing-Token: <token>          only when the token book has an entry for the endpoint
X-API-Key: <key>                  only when SeedAuth(api_key=...) was given
```

Connection settings (`_transport.py:202-221`): one `httpx.Client` per `SeedClient`, `max_connections=32`, `max_keepalive_connections=16`, `keepalive_expiry=30.0`, `follow_redirects=False`, `http2=False`. URLs are built as `<endpoint>/api/v1/...`.

Example (verified offline):

```python
from cognitum.seed import SeedClient, SeedAuth, SeedTLS

seed = SeedClient(
    "https://169.254.42.1:8443",
    auth=SeedAuth(pairing_token="tok-123"),
    tls=SeedTLS(insecure=True),
    timeouts=(5.0, 15.0, 30.0),
    max_retries=2,
    max_elapsed_ms=20_000,
)
print(seed.options.endpoints)   # (Endpoint(url='https://169.254.42.1:8443', host='169.254.42.1', port=8443, scheme='https'),)
print(seed.options.timeouts)    # (5.0, 15.0, 30.0)
print(repr(seed.options.auth))  # SeedAuth(pairing_token='<redacted>', api_key=None, token_book=<0 peers>)
seed.close()
```

### 3.2 Methods and attributes

| Member | Signature | Returns | HTTP | Notes |
|---|---|---|---|---|
| `status` | `status(*, options: CallOptions \| None = None)` | `Status` | `GET /api/v1/status` | |
| `identity` | `identity(*, options: CallOptions \| None = None)` | `Identity` | `GET /api/v1/identity` | |
| `pair` | attribute | `PairResource` | | section 6.3 |
| `store` | attribute | `StoreResource` | | section 6.4 |
| `custody` | attribute | `CustodyResource` | | section 6.5 |
| `witness` | attribute | `WitnessResource` | | section 6.6 |
| `ota` | attribute | `OtaResource` | | section 6.7 |
| `mesh` | attribute | `MeshResource` | | section 6.8. It is an attribute, not a method; the READMEs' "`client.mesh()`" spelling is the Rust form. |
| `options` | property | `SeedClientOptions` | | the normalised configuration |
| `peers` | `peers()` | `list[Peer]` | none | SDK-local view of the configured endpoints and their health (not the Seed's mesh peers) |
| `peers_snapshot` | `peers_snapshot()` | `list[Peer]` | none | same as `peers()` |
| `session` | `session()` | `SeedSession` | none | pins the currently best endpoint; section 7 |
| `rediscover` | `rediscover()` | `None` | none, unless a discovery provider is attached (then `discover()` runs) | resets peer health, latency averages and trust counters |
| `token_for_peer` | `token_for_peer(peer_url: str)` | `SecretString \| None` | none | look up the stored token |
| `reset_trust_score` | `reset_trust_score(peer_url: str \| None = None)` | `None` | none | documented as "Test-only"; clears the 401/403 counter for one endpoint or all |
| `close` | `close()` | `None` | none | idempotent; stops the health probe, closes the discovery provider and the HTTP client |
| `closed` | property | `bool` | | |
| context manager | `with SeedClient(...) as seed:` | | | calls `close()` on exit |

After `close()`, any call raises `RuntimeError("SeedClient is closed")` (async: `"AsyncSeedClient is closed"`).

`AsyncSeedClient` differences:

- `status`, `identity` and every resource method are coroutines.
- `close()` is a coroutine; `aclose()` is an alias.
- `async with AsyncSeedClient(...) as seed:` — `__aenter__` also starts the health probe when `health_interval` is set.
- `rediscover()` is synchronous (calls the provider's blocking `discover()`); `arediscover()` is the coroutine version (calls `adiscover()`).
- `session()` is synchronous and returns an `AsyncSeedSession` (use with `async with`).
- Resources are `AsyncPairResource`, `AsyncStoreResource`, `AsyncCustodyResource`, `AsyncWitnessResource`, `AsyncOtaResource`, `AsyncMeshResource`.

Example, sync (verified offline):

```python
from cognitum.seed import SeedClient

with SeedClient("https://169.254.42.1:8443") as seed:
    st = seed.status()
    print(st.device_id, st.epoch, st.dimension, st.paired)
    print(seed.peers())            # [Peer(list_index=0, endpoint=Endpoint(...), state=<PeerState.HEALTHY: 'healthy'>, latency_ema_ms=..., ...)]
    seed.rediscover()              # reset SDK-local peer bookkeeping
    print(seed.token_for_peer("https://169.254.42.1:8443"))   # None when unpaired
    print(seed.closed)             # False
print(seed.closed)                 # True
# seed.status() would now raise RuntimeError("SeedClient is closed")
```

Example, async (verified offline):

```python
import asyncio
from cognitum.seed import AsyncSeedClient, SeedTLS

async def main() -> None:
    async with AsyncSeedClient("https://169.254.42.1:8443", tls=SeedTLS(insecure=True)) as seed:
        st = await seed.status()
        hits = await seed.store.query(vector=[0.1] * st.dimension, k=1)
        async with seed.session() as s:
            mesh = await s.mesh.status()
        await seed.arediscover()
        print(st.epoch, len(hits.results), mesh.peer_count)

asyncio.run(main())
```

---

## 4. Configuration types

Source: `sdks/python/cognitum/seed/_config.py`.

### 4.1 `SeedAuth`

```python
@dataclass(slots=True, frozen=True, repr=False)
class SeedAuth:
    pairing_token: str | None = None
    api_key: str | None = None           # reserved for cloud / future
    token_book: Mapping[str, str] = field(default_factory=dict)
```

| Field | Default | Effect |
|---|---|---|
| `pairing_token` | `None` | Sent as `X-Pairing-Token` to every configured endpoint that has no token-book entry of its own. |
| `api_key` | `None` | If set, sent as `X-API-Key` on every seed request. The source comment says "reserved for cloud / future"; the Seed does not use it. |
| `token_book` | `{}` | Accepted "so the API shape matches ADR-0016". **No code reads this field** [code reading]; to give per-endpoint tokens use the client's `token_book=` argument (section 9). |

`repr()` and `str()` redact the token and key: `SeedAuth(pairing_token='<redacted>', api_key=None, token_book=<0 peers>)`. The attributes themselves hold the plain strings.

The SDK does **not** read any environment variable for the pairing token. The root README says it resolves "`pairingToken` arg, then `COGNITUM_SEED_TOKEN` env"; in Python that is not implemented (`grep -rn "environ\|getenv" sdks/python/cognitum/seed` finds nothing). Read it yourself:

```python
import os
from cognitum.seed import SeedClient, SeedAuth

seed = SeedClient(
    "https://169.254.42.1:8443",
    auth=SeedAuth(pairing_token=os.environ["COGNITUM_SEED_TOKEN"]),
)
```

### 4.2 `SeedTLS`

```python
@dataclass(slots=True, frozen=True)
class SeedTLS:
    ca_pem: bytes | str | None = None
    ca_path: Path | None = None
    verify: bool = True
    insecure: bool = False
    pinned_sha256: bytes | None = None
    client_cert: tuple[str, str] | None = None
```

| Field | Default | Effect |
|---|---|---|
| `ca_pem` | `None` | PEM text/bytes of the CA to trust. Builds an `ssl.SSLContext` that trusts only this material (default context, hostname checking on). |
| `ca_path` | `None` | Path to a CA file. With `ca_pem` unset it is passed straight to httpx as `verify="<path>"`. |
| `verify` | `True` | With no CA material: `True` → `ConfigError`; `False` → verification is switched off (same effect as `insecure=True`, without the name). [code reading, `_transport.py:172-180`] |
| `insecure` | `False` | `True` disables certificate and hostname verification. `normalise_options` forces `verify=False` when this is set. |
| `pinned_sha256` | `None` | **Accepted but not enforced.** It is stored on `SeedPinnedVerifier` and never compared with anything (`_transport.py:66-125`; the Python ADR says enforcement "lands in Phase 1.5", `0013a:147-149`). The only fingerprint pinning that works is the one fed by mDNS discovery (section 13.3). |
| `client_cert` | `None` | `(cert_file, key_file)` paths for mutual TLS; passed to httpx as `cert=`. Needed only in lockdown. |

The docstring says "Exactly one of `ca_pem` / `insecure` / `verify` / `pinned_sha256` should be meaningful at a time."

Examples (verified offline unless noted):

```python
from pathlib import Path
from cognitum.seed import SeedClient, SeedTLS

# 1. Nothing: allowed only for 169.254.*, fe80:* and cognitum.local; one UserWarning.
SeedClient("https://169.254.42.1:8443").close()

# 2. Explicitly insecure: any host, no SDK warning.
SeedClient("https://192.168.1.50:8443", tls=SeedTLS(insecure=True)).close()

# 3. Trust the Seed's CA (support docs: download it from http://169.254.42.1/ca.crt).
#    Not run for this document: needs the device's real CA file.
SeedClient("https://192.168.1.50:8443", tls=SeedTLS(ca_path=Path("seed-ca.crt"))).close()

# 4. Mutual TLS for a Seed in lockdown (paths are yours). Not run for this document.
SeedClient(
    "https://192.168.1.50:8443",
    tls=SeedTLS(ca_path=Path("seed-ca.crt"), client_cert=("client.crt", "client.key")),
).close()
```

### 4.3 `SeedFailover`

```python
@dataclass(slots=True, frozen=True)
class SeedFailover:
    health_check_interval_ms: int = 10_000
    unhealthy_threshold: int = 3
    healthy_threshold: int = 2
```

Docstring: "Failover tuning — Phase 1.5." No code reads these fields; the thresholds actually used are hard-coded in `PeerSet.mark_failure` (unhealthy at 3 consecutive failures, healthy again on the first success) and the probe interval comes from `health_interval`. [code reading]

```python
from cognitum.seed import SeedClient, SeedFailover, SeedTLS
seed = SeedClient("https://169.254.42.1:8443", tls=SeedTLS(insecure=True), failover=SeedFailover())
print(seed.options.failover)   # SeedFailover(health_check_interval_ms=10000, unhealthy_threshold=3, healthy_threshold=2)
seed.close()
```

### 4.4 `Endpoint`

```python
@dataclass(slots=True, frozen=True)
class Endpoint:
    url: str      # normalised "scheme://host:port"
    host: str
    port: int
    scheme: str

    @classmethod
    def parse(cls, raw: str) -> Endpoint: ...
```

```python
from cognitum.seed import Endpoint
Endpoint.parse("169.254.42.1:8443")     # Endpoint(url='https://169.254.42.1:8443', host='169.254.42.1', port=8443, scheme='https')
Endpoint.parse("http://169.254.42.1")   # Endpoint(url='http://169.254.42.1:80', host='169.254.42.1', port=80, scheme='http')
Endpoint.parse("https://cognitum.local")  # port defaults to 8443
```

Any path in the URL is dropped. `ConfigError(field="endpoints")` for an empty string, a scheme other than http/https, or no host.

### 4.5 `SeedClientOptions` and `normalise_options`

`normalise_options(endpoints, *, auth=None, tls=None, routing="session", failover=None, timeouts=(5.0, 30.0, 60.0), max_retries=3, max_elapsed_ms=60_000, user_agent="cognitum-python-seed/0.2.0", health_interval=None, token_book=None) -> SeedClientOptions` performs all the validation described in 3.1 and is what the constructors call.

`SeedClientOptions` fields (frozen dataclass):

| Field | Type | Default |
|---|---|---|
| `endpoints` | `tuple[Endpoint, ...]` | required |
| `auth` | `SeedAuth` | required |
| `tls` | `SeedTLS` | required |
| `routing` | `Routing` | `"session"` |
| `failover` | `SeedFailover \| None` | `None` |
| `timeouts` | `tuple[float, float, float]` | `(5.0, 30.0, 60.0)` |
| `max_retries` | `int` | `3` |
| `max_elapsed_ms` | `int` | `60_000` |
| `user_agent` | `str` | `"cognitum-python-seed/0.2.0"` |
| `health_interval` | `float \| None` | `None` |
| `token_book` | `TokenBook \| None` | `None` (filled with an `InMemoryTokenBook` by `normalise_options`) |
| `tls_explicit` | `bool` | `False`; `True` when the caller passed `tls=` |
| `fingerprints` | `Mapping[str, str]` | `{}`; endpoint URL → lower-case hex SHA-256, from discovery |
| `primary` (property) | `Endpoint` | first endpoint |
| `is_mesh` (property) | `bool` | more than one endpoint |

```python
from cognitum.seed import normalise_options, SeedTLS
opts = normalise_options("https://169.254.42.1:8443", tls=SeedTLS(insecure=True))
print(opts.primary.url, opts.is_mesh, opts.tls.verify, opts.tls_explicit)
# https://169.254.42.1:8443 False False True
```

`Routing` is `Literal["session", "pinned", "round-robin", "read-any-write-one"]`.

---

## 5. Per-call options: `CallOptions`

Source: `sdks/python/cognitum/seed/_call_options.py`.

```python
@dataclass(slots=True, frozen=True)
class CallOptions:
    peer: str | None = None
    prefer: Literal["closest", "local-first", "random", "any"] | None = None
    consistency: Literal["session", "eventual", "strong"] | None = None
    timeout: float | tuple[float, float, float] | None = None
    retries: int | None = None

DISABLE_RETRY: int = 0
```

Every resource method and `client.status()` / `client.identity()` accept `options=CallOptions(...)`. (`SeedSession.status()` and `SeedSession.identity()` do not take `options`.)

| Field | Effect | Errors |
|---|---|---|
| `peer` | Pin this one call to the named endpoint URL (trailing slash tolerated). | Not one of the configured endpoints → `ConfigError(field="options.peer")`. |
| `prefer` | **Validated but ignored** — "today the picker is unconditionally closest-first" (`0013c:721-724`). | Invalid value → `ConfigError(field="options.prefer")`. |
| `consistency` | `"session"` (default behaviour): keep a session's pinned endpoint. `"eventual"`: ignore the session pin for this call. `"strong"`: unsupported. | `"strong"` → `UnsupportedError(feature="consistency=strong")`; invalid value → `ConfigError(field="options.consistency")`. |
| `timeout` | A float sets every httpx phase (connect/read/write/pool) to that many seconds and makes it the wall-clock budget for the call. A 3-tuple `(connect, read, total)` sets connect, read (= write) and uses `total` as pool timeout and wall-clock budget. | Non-positive scalar or malformed tuple → `ConfigError(field="options.timeout")`. |
| `retries` | `None`: client default. `0` / `DISABLE_RETRY`: no backoff retries. `n >= 1`: at most n retries. | Negative → `ConfigError(field="options.retries")`. |

There is no `idempotent` field. The Python changelog lists `CallOptions(..., idempotent=)` (`sdks/python/CHANGELOG.md:160-162`), but the dataclass has no such field; idempotency is fixed per resource method (only `store.query` is marked idempotent).

Example (verified offline):

```python
from cognitum.seed import SeedClient, CallOptions, DISABLE_RETRY, UnsupportedError, ConfigError

SEED = "https://169.254.42.1:8443"
with SeedClient(SEED) as seed:
    seed.status(options=CallOptions(timeout=5.0, retries=DISABLE_RETRY))
    seed.status(options=CallOptions(peer=SEED, consistency="eventual",
                                    timeout=(2.0, 5.0, 10.0), retries=1))
    try:
        seed.status(options=CallOptions(consistency="strong"))
    except UnsupportedError as e:
        print(e.feature, e.code)          # consistency=strong unsupported
    try:
        seed.status(options=CallOptions(peer="https://other:8443"))
    except ConfigError as e:
        print(e.field)                    # options.peer
```

---

## 6. Resources and models

All read models are frozen, slotted dataclasses with an `extra: Mapping[str, Any]` field that receives every JSON key the SDK does not model, so new firmware fields are never lost (ADR-0006 "Unknown-field forward compatibility"). All fields have defaults, so a missing key never raises. Source: `sdks/python/cognitum/seed/_models/*.py`, `sdks/python/cognitum/seed/resources/*.py`.

Every method below also takes the keyword-only `options: CallOptions | None = None` (section 5); it is omitted from the signatures for brevity. The async classes have the same methods as coroutines.

### 6.1 `client.status()` → `Status`

`GET /api/v1/status`. On the WiFi-read allowlist (no token needed).

| Field | Type | Default |
|---|---|---|
| `device_id` | `str` | `""` |
| `uptime_secs` | `int` | `0` |
| `epoch` | `int` | `0` |
| `total_vectors` | `int` | `0` |
| `deleted_vectors` | `int` | `0` |
| `file_size_bytes` | `int` | `0` |
| `dimension` | `int` | `0` |
| `paired` | `bool` | `False` |
| `extra` | `Mapping[str, Any]` | `{}` |

Fixture used by the SDK's tests (`sdks/python/tests/seed/fixtures/seed/status_ok.json`; a test fixture, not a capture):

```json
{
  "device_id": "ad7d7e7b-56e7-4e03-b078-939209858144",
  "uptime_secs": 12345,
  "epoch": 42,
  "total_vectors": 1000,
  "deleted_vectors": 5,
  "file_size_bytes": 1048576,
  "dimension": 384,
  "paired": true,
  "witness_chain_length": 123,
  "optimizer_state": "idle"
}
```

`roles` (documented in the ADRs and typed in the Node SDK as `roles: string[]`) and `witness_chain_length` are not modelled in Python; they arrive in `extra`.

```python
with SeedClient("https://169.254.42.1:8443") as seed:
    st = seed.status()
    print(st.device_id, st.uptime_secs, st.epoch, st.total_vectors,
          st.deleted_vectors, st.file_size_bytes, st.dimension, st.paired)
    print(st.extra.get("roles"), st.extra.get("witness_chain_length"))
```

### 6.2 `client.identity()` → `Identity`

`GET /api/v1/identity`. On the WiFi-read allowlist.

| Field | Type | Default |
|---|---|---|
| `device_id` | `str` | `""` |
| `public_key` | `str` | `""` |
| `extra` | `Mapping[str, Any]` | `{}` |

Test shape: `{"device_id": "d", "public_key": "k"}`. The SDK does not model a firmware-version field; if the device returns one it is in `extra`.

```python
ident = seed.identity()
print(ident.device_id, ident.public_key, dict(ident.extra))
```

### 6.3 `client.pair` — `PairResource`

| Method | HTTP | Request body | Returns |
|---|---|---|---|
| `pair.status()` | `GET /api/v1/pair/status` | — | `PairStatus` |
| `pair.create(*, client_name: str)` | `POST /api/v1/pair` | `{"client_name": "<name>"}` | `PairCreateResponse` |
| `pair.delete(client_name: str)` | `DELETE /api/v1/pair/<url-quoted name>` | — | `None` |

`PairStatus`:

| Field | Type | Default |
|---|---|---|
| `paired` | `bool` | `False` |
| `client_count` | `int` | `0` |
| `pairing_window_open` | `bool` | `False` |
| `window_remaining_secs` | `int` | `0` |
| `extra` | `Mapping[str, Any]` | `{}` |

`PairCreateResponse`:

| Field | Type | Default | Notes |
|---|---|---|---|
| `paired` | `bool` | `False` | |
| `token` | `SecretString` | empty | read from the JSON key `token`; call `.as_str()` to get the string; `repr`/`str` are redacted |
| `client_name` | `str` | `""` | |
| `extra` | `Mapping[str, Any]` | `{}` | e.g. `device_id` on newer firmware (support issue #20 shows it in the body) |

Wire shapes from the tests (`tests/seed/unit/test_seed_client_loop.py:73-101`):

```json
GET  /api/v1/pair/status  -> {"paired": false, "client_count": 0, "pairing_window_open": true, "window_remaining_secs": 25}
POST /api/v1/pair         -> {"paired": true, "token": "tok", "client_name": "tester"}
DELETE /api/v1/pair/tester -> 204 (no body)
```

Important behaviours [code reading]:

- **`pair.create()` does not store the token.** It only returns it. The new token is put into the client's token book only by the helper `pair_all()` (section 9.3). After `pair.create()` you must either build a new client with `auth=SeedAuth(pairing_token=...)` or call `seed._transport._token_book.set(url, resp.token)` (private attribute) — otherwise later writes go out without a token.
- **`pair.delete()` does not remove the token from the token book** (ADR-0016a D5 says SDKs MUST do this; the Python code does not).
- There is **no `pair.window()`**. The changelog lists `pair.{status,create,delete,window}` (`CHANGELOG.md:183-185`, `sdks/python/CHANGELOG.md:152-155`) but no such method exists in any of the three SDKs. Opening a pairing window (`POST /api/v1/pair/window`) has to be done with raw HTTP or on the device's UI.
- `pair.create()` is a POST and is not retried on 500/502/504, but **is** retried on 429/503, on connection errors and on timeouts (section 12).
- A user report confirmed by a maintainer says that on firmware 0.22.7 `DELETE /api/v1/pair/{client_name}` ignores the name and unpairs whoever holds the token used for the request (`cognitum-one/support` issue #25). With this SDK that means `pair.delete("x")` revokes your own token.

Example (verified offline; against a device step 2 only works while a pairing window is open):

```python
from cognitum.seed import SeedClient, SeedAuth, AuthError, AuthReason

SEED = "https://169.254.42.1:8443"

with SeedClient(SEED) as seed:
    ps = seed.pair.status()
    print(ps.paired, ps.client_count, ps.pairing_window_open, ps.window_remaining_secs)
    try:
        resp = seed.pair.create(client_name="laptop")
    except AuthError as e:                 # 403: window closed, etc.
        raise SystemExit(f"pairing refused: {e.reason.value}: {e.message}")
    print(resp)                            # PairCreateResponse(paired=True, token=SecretString(<redacted, 7 bytes>), client_name='laptop', extra={})
    token = resp.token.as_str()            # keep this; the SDK will not persist it

with SeedClient(SEED, auth=SeedAuth(pairing_token=token)) as seed:
    seed.store.ingest(vectors=[{"id": "probe", "values": [0.0] * seed.status().dimension}])
    seed.pair.delete("laptop")             # unpair (see the firmware caveat above)
```

### 6.4 `client.store` — `StoreResource`

| Method | HTTP | Returns |
|---|---|---|
| `store.status()` | `GET /api/v1/store/status` | `StoreStatus` |
| `store.query(*, vector: Sequence[float], k: int = 10, metric: Literal["cosine","euclidean","dot"] = "cosine", filter: dict[str, Any] \| None = None)` | `POST /api/v1/store/query` | `StoreQueryResult` |
| `store.ingest(*, vectors: Sequence[VectorUpsert \| dict[str, Any]])` | `POST /api/v1/store/ingest` | `dict[str, Any]` (the raw response) |

There is no `store.delete()` and no `store.sync()` in the SDK.

`StoreStatus`: `total_vectors: int = 0`, `deleted_vectors: int = 0`, `dimension: int = 0`, `file_size_bytes: int = 0`, `epoch: int = 0`, `extra`.

`StoreQueryResult`: `results: tuple[QueryMatch, ...] = ()`, `query_ms: float = 0.0`, `extra`. The parser accepts the list under either `"results"` or `"matches"` ("seed may use "results" OR "matches" depending on version").

`QueryMatch`: `id: int | str = 0`, `distance: float = 0.0`, `metadata: Mapping[str, Any] = {}`, `extra`.

`VectorUpsert` (write side, strict, no `extra`): `id: str`, `values: tuple[float, ...]`, `metadata: Mapping[str, Any] | None = None`; `.to_wire()` → `{"id": ..., "values": [...], "metadata": {...}}` (metadata omitted when `None`).

`StoreIngestRequest`: `vectors: tuple[VectorUpsert, ...]`; `.to_wire()`; `StoreIngestRequest.from_any(items)` accepts `VectorUpsert` objects or dicts with keys `id`, `values`, optional `metadata` (a dict without `id` or `values` raises `KeyError`; another type raises `TypeError`).

Request bodies exactly as sent (captured from the mocked run):

```json
POST /api/v1/store/query
{"vector":[0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1],"k":3,"metric":"cosine"}

POST /api/v1/store/ingest
{"vectors":[{"id":"a","values":[0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1],"metadata":{"room":"lab"}},{"id":"b","values":[0.2,0.2,0.2,0.2,0.2,0.2,0.2,0.2]}]}
```

`"filter": {...}` is added to the query body only when `filter` is given. The SDK does not document the filter grammar; it is passed through unchanged.

Response shapes from the tests:

```json
GET  /api/v1/store/status -> {"total_vectors": 10, "deleted_vectors": 0, "dimension": 384, "file_size_bytes": 4096, "epoch": 1}
POST /api/v1/store/query  -> {"results": [{"id": 1, "distance": 0.1, "metadata": {"k": "v"}}, {"id": 2, "distance": 0.2, "metadata": {}}], "query_ms": 3.5}
POST /api/v1/store/ingest -> {"ingested": 1}
```

Client-side validation in `store.query` (raised before any request): `k <= 0` → `ValidationError("k must be >= 1", field="k")`; empty vector → `ValidationError("vector must not be empty", field="vector")`. The SDK does **not** check that the vector length equals the store's `dimension` (the domain model says SDKs must; the Python code does not) [code reading].

Notes from the domain model: the `id` returned by a query is the numeric content hash (`u64`), not the string `id` you sent on ingest; ingesting the same vector twice is idempotent; deletes are soft (`docs/adr/ddd/seed-domain.md` §2.2, §5).

`store.query` is the only POST the SDK marks idempotent, so it is retried on 500/502/504; `store.ingest` is not (section 12).

Example (verified offline):

```python
from cognitum.seed import SeedClient, SeedAuth, VectorUpsert, ValidationError

with SeedClient("https://169.254.42.1:8443", auth=SeedAuth(pairing_token=token)) as seed:
    info = seed.store.status()
    print(info.total_vectors, info.deleted_vectors, info.dimension, info.file_size_bytes, info.epoch)

    ack = seed.store.ingest(vectors=[
        VectorUpsert(id="a", values=(0.1,) * info.dimension, metadata={"room": "lab"}),
        {"id": "b", "values": [0.2] * info.dimension},
    ])
    print(ack)                                   # {'ingested': 1} in the SDK's test fixture

    res = seed.store.query(vector=[0.1] * info.dimension, k=3, metric="cosine")
    for m in res.results:
        print(m.id, m.distance, dict(m.metadata))
    print(res.query_ms)

    try:
        seed.store.query(vector=[], k=1)
    except ValidationError as e:
        print(e.field)                           # vector
```

### 6.5 `client.custody` — `CustodyResource`

| Method | HTTP | Returns |
|---|---|---|
| `custody.epoch()` | `GET /api/v1/custody/epoch` | `Epoch` |

`Epoch`: `epoch: int = 0`, `extra`. Test shape: `{"epoch": 7, "started_at": 123}` (`started_at` lands in `extra`). On the WiFi-read allowlist. `custody/sign`, `custody/verify`, `custody/witness`, `custody/attestation` are not wrapped.

```python
ep = seed.custody.epoch()
print(ep.epoch, ep.extra.get("started_at"))
```

### 6.6 `client.witness` — `WitnessResource`

| Method | HTTP | Returns |
|---|---|---|
| `witness.chain()` | `GET /api/v1/witness/chain` | `WitnessChain` |

`WitnessChain` has only `extra`; the whole response body is placed there. The tests say: "Live seed returns `{"depth": N, "epoch": N, "head_hash": "..."}` — none modeled as typed fields" (`tests/seed/unit/test_seed_models.py:94-101`). On the WiFi-read allowlist. `witness/verify` is not wrapped. ADR-0016a requires the note: "Witness chains are per-seed. When routing across a mesh, the chain you observe is the chain of the peer that handled the call."

```python
chain = seed.witness.chain()
print(chain.extra.get("depth"), chain.extra.get("epoch"), chain.extra.get("head_hash"))
```

### 6.7 `client.ota` — `OtaResource`

| Method | HTTP | Request body | Returns |
|---|---|---|---|
| `ota.config()` | `GET /api/v1/ota/config` | — | `OtaConfig` |
| `ota.check_now()` | `POST /api/v1/ota/check-now` | `{}` | `OtaCheckNowResponse` |

`OtaConfig`: `enabled: bool = False`, `channel: str = "stable"`, `check_interval_secs: int = 0`, `extra`.

`OtaCheckNowResponse`: `triggered: bool = False`, `message: str = ""`, `check_interval_secs: int = 0`, `channel: str = "stable"`, `extra`.

Test shapes:

```json
GET  /api/v1/ota/config    -> {"enabled": true, "channel": "stable", "check_interval_secs": 3600}
POST /api/v1/ota/check-now -> {"triggered": true, "message": "ok", "check_interval_secs": 3600, "channel": "stable"}
```

`ota.check_now()` needs a pairing token; it returns immediately and the check runs asynchronously on the device; the ADR says it returns 409 when OTA is disabled (→ `ConflictError`) and that firmware older than v0.20.0 does not have it (the SDK's live test tolerates `NotImplementedError` and `AuthError` here). `GET /upgrade/check`, `POST /upgrade/apply`, `POST /ota/config` and `GET /ota/log` are not wrapped. This call can start a firmware update; do not run it casually.

```python
from cognitum.seed import ConflictError, AuthError

cfg = seed.ota.config()
print(cfg.enabled, cfg.channel, cfg.check_interval_secs)
try:
    r = seed.ota.check_now()
    print(r.triggered, r.message, r.check_interval_secs, r.channel)
except ConflictError:
    print("OTA is disabled on the device")
except AuthError as e:
    print("needs pairing:", e.reason.value)
```

### 6.8 `client.mesh` — `MeshResource`

| Method | HTTP | Returns |
|---|---|---|
| `mesh.status()` | `GET /api/v1/network/mesh/status` | `MeshStatus` |
| `mesh.peers()` | `GET /api/v1/peers` | `MeshPeers` |
| `mesh.swarm_status()` | `GET /api/v1/swarm/status` | `SwarmStatus` |
| `mesh.cluster_health()` | `GET /api/v1/cluster/health` | `ClusterHealth` |

`MeshStatus`: `device_id: str = ""`, `ap_active: bool = False`, `auto_mesh: bool = False`, `connected_to_seed: bool = False`, `has_mesh_password: bool = False`, `peer_count: int = 0`, `peers: Sequence[MeshPeer] = ()`, `extra`.

`MeshPeers`: `count: int = 0`, `discovery_active: bool = False`, `peers: Sequence[MeshPeer] = ()`, `extra`.

`SwarmStatus`: `device_id: str = ""`, `discovery_active: bool = False`, `epoch: int = 0`, `peer_count: int = 0`, `total_vectors: int = 0`, `uptime_secs: int = 0`, `extra`.

`ClusterHealth`: `auto_sync_interval_secs: int = 0`, `cluster_enabled: bool = False`, `discovery_active: bool = False`, `last_sync_attempt: int | None = None`, `peer_count: int = 0`, `peers: Sequence[MeshPeer] = ()`, `extra`.

`MeshPeer`: `device_id: str = ""`, `endpoint: str = ""`, `status: str = ""`, `last_seen: float | int | None = None`, `extra`. The docstring says this shape "is the union of fields surfaced by the three endpoints that carry peer arrays"; the live captures all had empty peer lists, so the per-peer fields were not observed on a device by the SDK authors. A non-object list item becomes `MeshPeer(extra={"raw": item})`.

Wire shapes "captured from seed v0.20.0 on 2026-04-22" (`_models/mesh.py:5-26`):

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

`client.mesh.peers()` (the Seed's view of its mesh) is different from `client.peers()` (the SDK's view of the endpoints you configured).

```python
m = seed.mesh.status()
print(m.device_id, m.ap_active, m.auto_mesh, m.connected_to_seed, m.has_mesh_password, m.peer_count)
p = seed.mesh.peers();          print(p.count, p.discovery_active, [x.device_id for x in p.peers])
s = seed.mesh.swarm_status();   print(s.device_id, s.epoch, s.peer_count, s.total_vectors, s.uptime_secs)
h = seed.mesh.cluster_health(); print(h.cluster_enabled, h.auto_sync_interval_secs, h.last_sync_attempt, h.peer_count)
```

### 6.9 `WireModel`

`cognitum.seed._models.WireModel` is a base dataclass with a generic `from_wire` that routes unknown keys to `extra`. The shipped models implement their own `from_wire` and do not inherit from it; "It is kept for callers who want to introspect the taxonomy." Every model has `Model.from_wire(dict)`:

```python
from cognitum.seed import Status
st = Status.from_wire({"device_id": "d", "roles": ["custody"]})
print(st.device_id, st.extra)    # d {'roles': ['custody']}
```

---

## 7. Sessions

Source: `sdks/python/cognitum/seed/_session.py`.

`client.session()` returns a `SeedSession` (sync) or `AsyncSeedSession` (async) pinned to the endpoint that is currently ranked best. It exposes `pair`, `store`, `custody`, `witness`, `ota`, `mesh` (same methods as the client), plus `status()`, `identity()` (no `options` parameter), the property `pinned_peer` (URL), `close()` and context-manager support. The pin is "advisory, not a hard lock": if the pinned endpoint fails with a network error, timeout or 500/502/503/504 the call moves on to the next endpoint. Closing a session does nothing to the parent client. With one endpoint a session behaves exactly like the client.

```python
with SeedClient("https://169.254.42.1:8443") as seed:
    with seed.session() as s:
        print(s.pinned_peer)                 # https://169.254.42.1:8443
        s.store.ingest(vectors=[{"id": "a", "values": [0.1] * s.status().dimension}])
        s.store.query(vector=[0.1] * 8, k=1)  # same endpoint as the ingest
```

Async form: `async with seed.session() as s: await s.store.query(...)`.

---

## 8. Peers, routing, failover, health probe

Source: `sdks/python/cognitum/seed/_peers.py`, `_health.py`, `_client.py:171-453`. Irrelevant for a single Seed on USB except for the retry behaviour; included for completeness.

### 8.1 Types

`PeerState` (enum): `HEALTHY = "healthy"`, `DEGRADED = "degraded"`, `UNHEALTHY = "unhealthy"`; `.rank()` → 0 / 1 / 2.

`PeerErrorClass` (enum): `NETWORK = "network"`, `TIMEOUT = "timeout"`, `SERVER_5XX = "server_5xx"`, `SERVICE_UNAVAILABLE = "service_unavailable"`.

`Peer` (dataclass): `list_index: int`, `endpoint: Endpoint`, `state: PeerState = HEALTHY`, `latency_ema_ms: float | None = None`, `last_used_at: float | None = None` (monotonic seconds), `consecutive_failures: int = 0`; methods `key()` (URL without trailing slash) and `sort_key()` → `(state rank, latency in microseconds or a large sentinel when unknown, list_index)`.

`PeerSet` (dataclass, field `peers: list[Peer]`): `PeerSet.single(endpoint)`, `PeerSet.new(endpoints)` (empty → `ConfigError`), `len()`, iteration, `is_mesh`, `primary()`, `find_by_key(url)`, `snapshot()` (copies), `pick()` (lowest sort key), `next_after(failed)` (best peer other than the failed one, or `None`), `mark_success(peer_key, latency_s)` (EMA = 0.8·old + 0.2·new; resets failures; state HEALTHY), `mark_failure(peer_key, cls)` (`SERVICE_UNAVAILABLE` → UNHEALTHY at once; otherwise DEGRADED at 1-2 consecutive failures, UNHEALTHY at 3 or more).

```python
from cognitum.seed import PeerSet, Endpoint, PeerErrorClass
ps = PeerSet.new([Endpoint.parse("https://a:8443"), Endpoint.parse("https://b:8443")])
ps.mark_failure("https://a:8443", PeerErrorClass.NETWORK)
print(ps.pick().endpoint.url)                  # https://b:8443
print([(p.endpoint.host, p.state.value) for p in ps.snapshot()])   # [('a', 'degraded'), ('b', 'healthy')]
```

### 8.2 What the request loop does

For each call (`_SyncTransport.request`, same logic in the async transport):

1. Pick the endpoint: the per-call `peer`, else the session pin, else `PeerSet.pick()` (healthy before degraded before unhealthy, then lowest latency average, then list order).
2. Send. On success (< 400): record latency, reset that endpoint's auth-failure counter, decode (empty body → `{}`; non-JSON content type → text; JSON → parsed).
3. On `httpx.TimeoutException` or `httpx.TransportError`: mark the endpoint failed; if another endpoint has not been tried in this round, switch to it immediately (no sleep); otherwise go to the backoff step.
4. On 500/502/503/504: mark failed; cycle to the next endpoint the same way; when all have been tried go to the backoff step (subject to the retry rules in section 12).
5. On 429: stay on the same endpoint and go to the backoff step.
6. On any other 4xx and on 501: raise immediately. On the third consecutive 401/403 from the same endpoint raise `TrustScoreBlockedError` instead.
7. Backoff step: stop with the last error if `attempt >= max_retries` or the deadline has passed; else sleep `compute_delay_ms(...)` and start a new round.

### 8.3 Health probe

Off by default. `health_interval=<seconds>` starts `HealthProbe` (daemon thread named `cognitum-seed-health`) or `AsyncHealthProbe` (asyncio task; only when the client is entered with `async with`). Each tick it does `GET <endpoint>/api/v1/status` for every endpoint through the client's own HTTP client: status < 400 → success with the measured latency; 503 → `SERVICE_UNAVAILABLE`; 500/502/504 → `SERVER_5XX`; other 4xx → ignored ("the peer is up but refusing us"); timeout / transport error → failure. The probe request does not carry the pairing token or a correlation id. Known gap noted in the ADR: no separate degraded/unhealthy intervals.

```python
seed = SeedClient(["https://seed-a.local:8443", "https://seed-b.local:8443"],
                  tls=SeedTLS(insecure=True), health_interval=30.0)
# ... later
for p in seed.peers():
    print(p.endpoint.url, p.state.value, p.latency_ema_ms, p.consecutive_failures)
seed.close()        # stops the probe thread
```

---

## 9. Token book and secrets

Source: `sdks/python/cognitum/seed/_token_book.py`.

### 9.1 `SecretString`

Wraps a string so that `repr()` and `str()` print `SecretString(<redacted, N bytes>)`.

| Member | Behaviour |
|---|---|
| `SecretString(value: str)` | `TypeError` if not a `str` |
| `.as_str()` | the wrapped string |
| `.is_empty()`, `bool(s)`, `len(s)` | emptiness / length |
| `==`, `hash` | compare by value with another `SecretString` |
| `.clear()` | replaces the value with `""` (also called when the object is garbage-collected or replaced in a token book) |

```python
from cognitum.seed import SecretString
s = SecretString("abc")
print(s, repr(s), s.as_str(), len(s), bool(s))   # SecretString(<redacted, 3 bytes>) SecretString(<redacted, 3 bytes>) abc 3 True
```

Consequence of `.clear()` [code reading]: when a token book entry is overwritten or deleted, the old `SecretString` object is emptied in place; any other reference you hold to that same object becomes empty too. Keep the plain string (`.as_str()`) if you need it later.

### 9.2 `TokenBook` and `InMemoryTokenBook`

`TokenBook` is a runtime-checkable `Protocol`:

```python
class TokenBook(Protocol):
    def get(self, peer_url: str) -> SecretString | None: ...
    def set(self, peer_url: str, token: SecretString) -> None: ...
    def delete(self, peer_url: str) -> None: ...
```

Keys are endpoint URLs with any trailing slash removed. `InMemoryTokenBook(initial: Mapping[str, str] | Iterable[tuple[str, str]] | None = None)` is the default implementation: thread-safe, not persisted, supports `in`, `len()`, iteration over URLs, and a non-leaking `repr` (`InMemoryTokenBook(peers=N)`). `set()` requires a `SecretString` (`TypeError` otherwise). The SDK never writes tokens to disk; implement the protocol yourself to persist them.

```python
from cognitum.seed import SeedClient, InMemoryTokenBook, SecretString

SEED = "https://169.254.42.1:8443"
book = InMemoryTokenBook({SEED: "tok-123"})
with SeedClient(SEED, token_book=book) as seed:
    print(SEED in book, len(book), seed.token_for_peer(SEED))   # True 1 SecretString(<redacted, 7 bytes>)
    book.set(SEED, SecretString("tok-456"))                     # takes effect on the next request
    book.delete(SEED)                                           # later requests go out without a token
```

Caveat, verified offline [code reading]: the transport picks its book with `options.token_book or InMemoryTokenBook()`, and an **empty** `InMemoryTokenBook` is falsy (it defines `__len__`). If you pass an empty `InMemoryTokenBook()` as `token_book=` (and no `auth` token), the client silently uses a different, private book: tokens you `set()` on your object later are never sent, and `pair_all()` does not write into your object. For the same reason `client.options.token_book` is not the live book on a client built without any token. Either construct the book with at least one entry, pass the token through `auth=SeedAuth(pairing_token=...)`, use a book class without `__len__` (like the file-backed one below), or read tokens back with `client.token_for_peer(url)`.

A file-backed book (not part of the SDK; shown because the protocol is the documented extension point):

```python
import json, pathlib
from cognitum.seed import SecretString

class FileTokenBook:
    def __init__(self, path: str) -> None:
        self._p = pathlib.Path(path)
    def _load(self) -> dict[str, str]:
        return json.loads(self._p.read_text()) if self._p.exists() else {}
    def get(self, peer_url: str) -> SecretString | None:
        v = self._load().get(peer_url.rstrip("/"))
        return SecretString(v) if v else None
    def set(self, peer_url: str, token: SecretString) -> None:
        d = self._load(); d[peer_url.rstrip("/")] = token.as_str()
        self._p.write_text(json.dumps(d)); self._p.chmod(0o600)
    def delete(self, peer_url: str) -> None:
        d = self._load(); d.pop(peer_url.rstrip("/"), None); self._p.write_text(json.dumps(d))
```

### 9.3 `pair_all`

`pair_all(client, client_name: str) -> dict[str, SecretString | None]` calls `POST /api/v1/pair` with `{"client_name": client_name}` on every configured endpoint, stores each returned token in the client's token book, and returns `{endpoint_url: token_or_None}` (`None` for endpoints where pairing raised any exception; the exception is swallowed).

```python
from cognitum.seed import SeedClient, pair_all

with SeedClient("https://169.254.42.1:8443") as seed:
    result = pair_all(seed, "laptop")     # needs an open pairing window on the device
    token = result["https://169.254.42.1:8443"]
    if token is None:
        raise SystemExit("pairing failed (window closed?)")
    print(token.as_str())                 # save it; the token book is in-memory only
    seed.store.ingest(vectors=[...])      # the token is now sent automatically
```

This is the only code path in the SDK that stores a freshly issued token. It works with the **sync** client only: with an `AsyncSeedClient` the helper returns un-awaited coroutine objects and stores nothing (verified offline) [code reading]. For the async client call `await seed.pair.create(client_name=...)` and build a new client with the token.

---

## 10. Discovery

Source: `sdks/python/cognitum/seed/discovery/`.

### 10.1 Protocol

```python
@dataclass(slots=True, frozen=True)
class DiscoveredPeer:
    url: str
    device_id: str | None = None
    latency_ms: float | None = None
    tls_fingerprint: str | None = None     # lower-case hex SHA-256 of the cert (DER)

class DiscoveryProvider(Protocol):
    def discover(self) -> list[DiscoveredPeer]: ...
    async def adiscover(self) -> list[DiscoveredPeer]: ...
    def close(self) -> None: ...
```

A provider passed as `endpoints=` is resolved once in the constructor (zero peers → `ConfigError`), again on `rediscover()` / `arediscover()`, and closed by `client.close()`. Discovery is never re-run in the background.

Limitation [code reading]: `rediscover()` replaces the endpoint list but does not refresh `options.fingerprints` or the token book; fingerprints of newly discovered peers are not pinned and tokens are not propagated to them.

### 10.2 `ExplicitDiscovery`

`ExplicitDiscovery(endpoints: str | Sequence[str])` — a fixed list wrapped as a provider.

```python
from cognitum.seed import SeedClient, SeedTLS
from cognitum.seed.discovery import ExplicitDiscovery

with SeedClient(ExplicitDiscovery("https://169.254.42.1:8443"), tls=SeedTLS(insecure=True)) as seed:
    print(seed.status().epoch)
```

Note that passing a provider counts the same as passing a URL for TLS purposes: without `tls=` the default-host allowlist still applies.

### 10.3 `MdnsDiscovery` (extra `mdns`)

```python
MdnsDiscovery(*, service_type: str = "_cognitum._tcp.local.", timeout_s: float = 2.0,
              zeroconf: Zeroconf | None = None, scheme: str = "https")
```

Import it from `cognitum.seed.discovery` (not from `cognitum.seed`). Without the `zeroconf` package the import raises `ImportError` with an install hint. One browse per `discover()` call, waiting the full `timeout_s`; each announced service becomes `DiscoveredPeer(url="https://<first address>:<SRV port>", device_id=<TXT id>, tls_fingerprint=<TXT fp>)`. The TXT `fp` value is accepted only as `sha256:<64 hex>` (colons and case ignored); anything else is treated as "no fingerprint". An injected `Zeroconf` instance is not closed by the provider.

```python
# uv add "cognitum-sdk[mdns]"
from cognitum.seed import SeedClient, SeedTLS
from cognitum.seed.discovery import MdnsDiscovery

seed = SeedClient(MdnsDiscovery(timeout_s=3.0), tls=SeedTLS(insecure=True))
print([p.endpoint.url for p in seed.peers()])
seed.close()
```

Not run for this document (needs multicast and a device). Caveats: multicast is often blocked on corporate and Docker networks; the ADR text describes TXT keys `device_id`/`cert_fingerprint` while the code reads `id`/`fp`; and an unmerged audit thread claims the firmware publishes `fp=` truncated to 16 hex characters, which this parser would discard, leaving the peer unpinned (section 17, item 9).

### 10.4 `TailscaleDiscovery`

```python
TailscaleDiscovery(*, prefix: str = "cognitum-", port: int = 8443, scheme: str = "https",
                   command: str | Sequence[str] = "tailscale",
                   predicate: Callable[[dict], bool] | None = None,
                   runner: Callable[..., Any] | None = None,
                   arunner: Callable[..., Any] | None = None)
```

Runs `tailscale status --json` (10 s timeout), walks `Peer` and `Self`, keeps entries whose `HostName` (or `DNSName`) starts with `prefix` (case-insensitive) or for which `predicate(peer_dict)` is true, and emits `https://<DNSName without trailing dot>:<port>`. No device id and no fingerprint. Failures raise `ConfigError(field="command")`: binary missing ("not found on PATH"), non-zero exit ("exited N"), bad JSON ("failed to parse"), timeout ("timed out after 10s"). `port` outside 1..65535 → `ConfigError(field="port")`. `runner`/`arunner` are test hooks.

```python
import json
from cognitum.seed.discovery import TailscaleDiscovery

class FakeResult:            # stands in for subprocess.run(...) so the example runs anywhere
    returncode = 0; stderr = ""
    stdout = json.dumps({"Peer": {"k1": {"HostName": "cognitum-a1", "DNSName": "cognitum-a1.tail1234.ts.net."},
                                  "k2": {"HostName": "laptop", "DNSName": "laptop.tail1234.ts.net."}},
                         "Self": {"HostName": "me"}})

print(TailscaleDiscovery(runner=lambda argv, **kw: FakeResult()).discover())
# [DiscoveredPeer(url='https://cognitum-a1.tail1234.ts.net:8443', device_id=None, latency_ms=None, tls_fingerprint=None)]

# real use: SeedClient(TailscaleDiscovery(prefix="cognitum-"), tls=SeedTLS(insecure=True))
```

---

## 11. Errors

Source: `sdks/python/cognitum/_errors.py` (canonical), re-exported by `cognitum.errors`, `cognitum.seed._errors` and `cognitum.seed`; mapping in `sdks/python/cognitum/seed/_client.py:79-164`.

### 11.1 Hierarchy

```
Exception
└── CognitumError                      base; attributes below
    ├── AuthError                      401, 403                         .reason: AuthReason
    │   └── TrustScoreBlockedError     3rd consecutive 401/403 per endpoint   .peer_url
    ├── RateLimitError                 429                              .retry_after_ms, .retry_after_seconds, .tier
    ├── ValidationError                400, 405, 422, client-side checks      .field
    │   └── ConfigError                bad SDK configuration            .field
    ├── NotFoundError                  404                              .resource
    ├── NotImplementedError            501 (shadows the builtin)        .endpoint
    ├── ConflictError                  409
    ├── ServiceUnavailableError        503                              .retry_after_ms
    ├── ApiError                       any other status                 code "http_<status>"
    ├── NetworkError                   httpx.TransportError (DNS, TCP, TLS, refused)
    ├── TimeoutError                   httpx timeouts (shadows the builtin)   .phase
    ├── ParseError                     undecodable JSON body            .expected, .got
    ├── TlsPinError                    fingerprint pin mismatch         .peer_url, .expected, .actual
    └── UnsupportedError               feature the protocol cannot offer      .feature
```

Attributes on every `CognitumError`: `message`, `code`, `status_code`, `request_id`, `retriable`, `raw_body` (bytes of the response body or `None`), `correlation_id` (the `X-Correlation-Id` the SDK sent), and `__cause__` when wrapping another exception. `repr` shows class name, message, status code and correlation id.

### 11.2 Trigger table

| Exception | `code` | `retriable` | Raised when |
|---|---|---|---|
| `AuthError(reason=INVALID_CREDENTIALS)` | `auth_error` | `False` | HTTP 401; or 403 with no recognised phrase |
| `AuthError(reason=NOT_PAIRED)` | `auth_error` | `False` | 403 whose message contains `not paired` |
| `AuthError(reason=PAIRING_WINDOW_CLOSED)` | `auth_error` | `False` | 403 whose message contains `window` |
| `AuthError(reason=LOCKDOWN_MTLS_REQUIRED)` | `auth_error` | `False` | 403 whose message contains `lockdown` or `mtls` |
| `TrustScoreBlockedError` (`reason=TRUST_SCORE_BLOCKED`) | `trust_score_blocked` | `False` | third and every further consecutive 401/403 from one endpoint on one client; message "trust-score blocked: 3 consecutive auth failures" |
| `RateLimitError` | `rate_limited` | `True` | 429, after retries are exhausted; `retry_after_ms` from the server hint, default 1000; `tier` is always the default `"unpaired"` (the SDK never determines the tier) |
| `ValidationError` | `validation_error` | `False` | 400, 405, 422; `store.query` with `k <= 0` or empty vector |
| `ConfigError` | `config_error` | `False` | constructor / `CallOptions` / discovery misconfiguration (see sections 3-5, 10, 13) |
| `NotFoundError` | `not_found` | `False` | 404 |
| `ConflictError` | `conflict` | `False` | 409 (e.g. `ota.check_now()` with OTA disabled, per ADR-0002) |
| `NotImplementedError` | `not_implemented` | `False` | 501; `.endpoint` is the request path |
| `ServiceUnavailableError` | `service_unavailable` | `True` | 503 after cycling/retries; `retry_after_ms` may be `None` |
| `ApiError` | `http_<status>` | `status >= 500` | 500, 502, 504 after retries; any unmapped 4xx; also "seed: max retries exhausted" (`status_code=0`) as a fallback |
| `NetworkError` | `network_error` | `True` | connection refused, DNS failure, TLS handshake failure, reset — after retries |
| `TimeoutError` | `timeout` | `phase == "connect"` | `phase` is `connect` (ConnectTimeout), `read` (ReadTimeout, WriteTimeout) or `total` (PoolTimeout, or "seed: total deadline exceeded") — after retries |
| `ParseError` | `parse_error` | `False` | 2xx with a JSON content type whose body does not parse |
| `TlsPinError` | `tls_pin_error` | `False` | certificate fingerprint differs from the pinned one, or the certificate could not be fetched for the check |
| `UnsupportedError` | `unsupported` | `False` | `CallOptions(consistency="strong")` |
| `RuntimeError` (builtin) | — | — | any call on a closed client |
| `ImportError` (builtin) | — | — | importing `MdnsDiscovery` without `zeroconf` |

`AuthReason` is a `str` enum with the wire values `no_credentials`, `invalid_credentials`, `not_paired`, `pairing_window_closed`, `lockdown_mtls_required`, `trust_score_blocked`. `no_credentials` is declared but never raised by the seed client (a missing token is simply not sent). The 403 classification is a substring match on the lower-cased `error` text of the response; a device error string such as "Bearer token required for WiFi access. Pair via USB first." (HTTP 401, support issue #26) maps to `INVALID_CREDENTIALS`.

The error message is the response's `error` field, else its `message` field, else the body text, else `HTTP <status>`.

`map_error(response: httpx.Response, *, correlation_id=None, body=None) -> CognitumError` is exported for diagnostics:

```python
import httpx
from cognitum.seed import map_error

resp = httpx.Response(403, json={"error": "not paired"},
                      request=httpx.Request("POST", "https://169.254.42.1:8443/api/v1/store/ingest"))
err = map_error(resp)
print(type(err).__name__, err.reason.value, err.status_code, err.message)   # AuthError not_paired 403 not paired
```

### 11.3 Trust-score protection

The device blocks a source IP for five minutes after three auth failures (ADR-0007). The SDK keeps a counter of consecutive 401/403 responses per endpoint on each client instance: the first two raise `AuthError`; from the third on it raises `TrustScoreBlockedError`. Any response below 400 from that endpoint resets the counter; so do `reset_trust_score()` and `rediscover()`. The counter is not shared between client instances or processes.

[code reading] The check runs after the response arrives: once the counter is at 3, each further call still sends its request and then raises. The SDK therefore does not shield the device from additional failed attempts; stop calling when you see this exception.

Example (verified offline):

```python
from cognitum.seed import (SeedClient, AuthError, AuthReason, TrustScoreBlockedError,
                           RateLimitError, NotFoundError, ValidationError, ConflictError,
                           ServiceUnavailableError, NetworkError, ApiError, ParseError,
                           TlsPinError, CognitumError)
from cognitum.seed import TimeoutError as SeedTimeoutError
from cognitum.seed import NotImplementedError as SeedNotImplementedError

def ingest(seed, vectors):
    try:
        return seed.store.ingest(vectors=vectors)
    except TrustScoreBlockedError as e:
        raise SystemExit(f"stop: 3 auth failures on {e.peer_url}; the Seed blocks the IP for 5 minutes")
    except AuthError as e:
        if e.reason is AuthReason.NOT_PAIRED:
            print("pair first")
        elif e.reason is AuthReason.PAIRING_WINDOW_CLOSED:
            print("open the pairing window")
        elif e.reason is AuthReason.LOCKDOWN_MTLS_REQUIRED:
            print("lockdown active: client certificate required")
        else:
            print("token rejected:", e.message)
    except RateLimitError as e:
        print("rate limited; server asked for", e.retry_after_ms, "ms")
    except (ValidationError, NotFoundError, ConflictError, SeedNotImplementedError) as e:
        print("request problem:", e.status_code, e.message)
    except (ServiceUnavailableError, NetworkError, SeedTimeoutError, ApiError) as e:
        print("transient / transport:", type(e).__name__, e.message, "correlation", e.correlation_id)
    except (ParseError, TlsPinError) as e:
        print("do not retry:", e)
    except CognitumError as e:
        print("other SDK error:", e.code, e.message)
```

---

## 12. Retry and backoff

Source: `sdks/python/cognitum/seed/_retry.py`, `_client.py:255-452`; policy in ADR-0005 (reproduced in doc 21, section 9).

### 12.1 Policy object and helpers

```python
@dataclass(slots=True, frozen=True)
class RetryPolicy:
    max_retries: int = 3
    base_ms: int = 500
    cap_ms: int = 30_000
    max_elapsed_ms: int = 60_000
```

| Function | Signature | Behaviour |
|---|---|---|
| `compute_delay_ms` | `(*, attempt: int, policy: RetryPolicy = RetryPolicy(), server_hint_ms: int \| None = None, rng: random.Random \| None = None) -> int` | `min(cap_ms, max(server_hint_ms, min(cap_ms, base_ms * 2**attempt) + uniform(0, base_ms)))` |
| `compute_delay` | `(attempt: int, base: float = 0.5, cap: float = 30.0, *, rng=None) -> float` | seconds; `uniform(0, min(cap, base * 2**attempt))` (full jitter; not used by the request loop) |
| `parse_retry_after` | `(headers: Mapping[str,str] \| None, body: Mapping[str,object] \| None = None, *, now_unix: float \| None = None) -> int \| None` | server hint in ms: `Retry-After` header as seconds (int or float), else as an HTTP date, else body `retry_after_us / 1000`, else the regex `retry after\s+([0-9]+(?:\.[0-9]+)?)\s*s` on body `error`; `None` if no hint |
| `is_retriable` | `(*, method: str, status_code: int \| None, is_transport_error=False, is_timeout=False, timeout_phase=None, body_sent=False, idempotent=False) -> bool` | the decision table below |

Delays for the default policy: attempt 0 → 500-1000 ms, attempt 1 → 1000-1500 ms, attempt 2 → 2000-2500 ms, capped at 30 s; a server hint larger than the computed value wins (also capped at 30 s).

```python
import random
from cognitum.seed import RetryPolicy, compute_delay_ms, parse_retry_after, is_retriable

print(RetryPolicy())                                     # RetryPolicy(max_retries=3, base_ms=500, cap_ms=30000, max_elapsed_ms=60000)
print(compute_delay_ms(attempt=0, rng=random.Random(1))) # 567
print(compute_delay_ms(attempt=2, server_hint_ms=9000))  # 9000
print(compute_delay_ms(attempt=10))                      # 30000
print(parse_retry_after({"Retry-After": "2"}, None))                       # 2000
print(parse_retry_after(None, {"retry_after_us": 1_500_000}))              # 1500
print(parse_retry_after(None, {"error": "rate limited — retry after 1s"})) # 1000
print(parse_retry_after({"Retry-After": "3"}, {"retry_after_us": 1_000_000}))  # 3000 (header wins)
print(is_retriable(method="POST", status_code=500, body_sent=True))                    # False
print(is_retriable(method="POST", status_code=500, body_sent=True, idempotent=True))   # True
print(is_retriable(method="POST", status_code=429, body_sent=True))                    # True
print(is_retriable(method="GET", status_code=503))                                     # True
print(is_retriable(method="GET", status_code=401))                                     # False
```

### 12.2 What is retried, as implemented

| Outcome | GET / DELETE | POST `store.query` (idempotent) | other POSTs (`pair.create`, `store.ingest`, `ota.check_now`) |
|---|---|---|---|
| connection error (`NetworkError`) | retried | retried | retried |
| connect timeout | retried | retried | retried |
| read / write / pool timeout | retried | retried | **retried** [code reading: the loop passes `body_sent=False`, so the ADR's "no retry for a non-idempotent POST after the body was sent" rule does not take effect] |
| 429 | retried on the same endpoint | retried | retried |
| 503 | cycle endpoints, then retried | same | same |
| 500 / 502 / 504 | cycle endpoints, then retried | cycle, then retried | cycle endpoints (if more than one), then raised without a backoff retry |
| 401 / 403 / 400 / 404 / 405 / 409 / 422 / 501 / other 4xx | raised immediately | raised immediately | raised immediately |

Consequence worth knowing: a `store.ingest` or `pair.create` whose response is lost to a read timeout is sent again (up to `max_retries` times). Ingest is content-addressed and idempotent according to the domain model; a repeated `pair.create` may add another client entry on the device (`cognitum-one/support` issue #20 describes repeated pair calls each leaving a client entry behind). Use `options=CallOptions(retries=DISABLE_RETRY)` on such calls if that matters.

Budget: at most `max_retries` backoff rounds (default 3) and `max_elapsed_ms` (default 60 s) of wall-clock per call, shared across all endpoints. The deadline is tested before each sleep, not during it, so a call can overrun by up to one backoff delay (max 30 s) plus one request timeout [code reading; also reported in `cognitum-one/sdks` issue #29, closed without the fix being merged]. When retries are exhausted the last underlying error is raised (no "retries exhausted" wrapper).

Server hint precedence: the code prefers the `Retry-After` header over the body's `retry_after_us` (as ADR-0005 specifies). The README and changelogs say "body wins"; the code and its test `test_header_wins_over_body` say the opposite.

---

## 13. TLS behaviour in detail

Source: `sdks/python/cognitum/seed/_transport.py`; tests `tests/seed/unit/test_tls_localhost_strict.py`, `test_seed_config.py`, `test_transport_fp_pin.py`; ADR-0007.

### 13.1 Decision table

`build_verify(host, tls, *, tls_explicit)` is evaluated once, at construction, **for the first endpoint's host only**; the result is used for every endpoint of the client.

| Situation | Result |
|---|---|
| `tls.insecure=True` | verification off (httpx `verify=False`), any host |
| `tls.ca_path` set, `ca_pem` not set | httpx `verify="<path>"` |
| `tls.ca_pem` set | an `ssl.SSLContext` loaded with that PEM (hostname checking on) |
| no `tls=` argument at all, host is a "default host" | verification **off**: context with `check_hostname=False`, `verify_mode=CERT_NONE`; one `UserWarning` per host per process |
| `tls=SeedTLS()` passed explicitly (even with all defaults), no CA material | `ConfigError("TLS trust material required for host '<host>' (pass tls=SeedTLS(ca_pem=..., ca_path=...) or insecure=True)", field="tls")` — also for 169.254.42.1 |
| no `tls=`, host not a default host | the same `ConfigError` |
| `tls=SeedTLS(verify=False)`, no CA material | verification off |

The default-host allowlist (`_transport.py:30-46`):

```python
_DEFAULT_SEED_HOSTS = frozenset({"169.254.42.1", "cognitum.local"})

def _is_default_host(host: str) -> bool:
    low = host.lower()
    if low in _DEFAULT_SEED_HOSTS:
        return True
    if low.startswith("169.254."):
        return True
    if low.startswith("fe80:"):
        return True
    return False
```

So verification is silently disabled (with a warning) for `169.254.42.1`, `cognitum.local`, **every** IPv4 link-local address `169.254.*` and every IPv6 link-local address `fe80:*`. `localhost` and `127.0.0.1` are deliberately excluded ("general-purpose loopback addresses on shared dev boxes ... must not bypass verification by default"), which is why the SDK's own tunnel-based live test passes `tls=SeedTLS(insecure=True)`.

The warning text (verified):

```
SeedClient: TLS verification disabled for host '169.254.42.1' by default-host allowlist. Set tls=SeedTLS(ca_pem=...) or tls=SeedTLS(ca_path=...) for production.
```

It is issued through `warnings.warn(..., UserWarning)` once per host per process. To silence it either pass `tls=SeedTLS(insecure=True)` or filter it:

```python
import warnings
warnings.filterwarnings("ignore", message=".*TLS verification disabled.*")
```

Results of constructing a client with no `tls=` (verified offline):

| Endpoint | Outcome |
|---|---|
| `https://169.254.42.1:8443` | OK, warning |
| `https://cognitum.local:8443` | OK, warning |
| `https://169.254.7.7:8443` | OK, warning |
| `http://169.254.42.1` | OK (plain HTTP, port 80) |
| `https://localhost:8443`, `https://127.0.0.1:8443` | `ConfigError` |
| `https://192.168.1.50:8443` (a LAN address) | `ConfigError` |

For a Seed reached over WiFi/LAN by IP you must therefore pass `tls=SeedTLS(insecure=True)` or the Seed's CA. The support docs say the CA certificate can be fetched from `http://169.254.42.1/ca.crt` (`cognitum-one/support` `docs/troubleshooting.md:18-20`). Whether that certificate validates a connection made by IP address (subject alternative names) is not documented.

### 13.2 `SeedPinnedVerifier`

```python
SeedPinnedVerifier(*, host: str, ca_pem: bytes | str | None = None, ca_path: Path | str | None = None,
                   pinned_sha256: bytes | None = None, insecure: bool = False,
                   allow_default_host_fallback: bool = False)
verifier.to_ssl_context() -> ssl.SSLContext
```

Raises `ConfigError(field="tls")` at construction unless `insecure`, or CA material is given, or (`allow_default_host_fallback` and the host is a default host). `to_ssl_context()` returns a `CERT_NONE` context for `insecure` and for the default-host fallback (emitting the warning), otherwise a default context loaded with the CA. Despite the name it does not pin a fingerprint: `pinned_sha256` is stored and unused.

```python
from cognitum.seed import SeedPinnedVerifier
ctx = SeedPinnedVerifier(host="169.254.42.1", allow_default_host_fallback=True).to_ssl_context()
print(ctx.verify_mode)     # VerifyMode.CERT_NONE
```

### 13.3 Fingerprint pinning (mDNS only)

When a discovery provider returns `DiscoveredPeer.tls_fingerprint`, the client stores it in `options.fingerprints` and a `PinVerifier` checks it before the first request to that endpoint: it opens a separate TLS connection with `ssl.get_server_certificate` (no chain validation), hashes the DER certificate with SHA-256 and compares with the pin. Mismatch, or failure to fetch the certificate, raises `TlsPinError` — never retried, never failed over, and it overrides `insecure=True`. A successful check is cached for the life of the client.

Caveats:

- The check and the real request use different TLS handshakes (a time-of-check/time-of-use gap). This was reported as finding C2 in `cognitum-one/sdks` issue #29; a fix was written on a branch (`security/0.2.1-patch`, PR #30) but the PR was closed unmerged and the code at commit `811cd95` still has the pre-check design.
- There is no public API to supply a fingerprint by hand: `SeedTLS.pinned_sha256` is ignored and `normalise_options` only harvests fingerprints from a provider. A custom `DiscoveryProvider` returning `DiscoveredPeer(url=..., tls_fingerprint="<64 hex>")` is the way to pin [code reading]:

```python
from cognitum.seed import SeedClient, SeedTLS, TlsPinError
from cognitum.seed.discovery import DiscoveredPeer

class PinnedSeed:
    def __init__(self, url: str, sha256_hex: str) -> None:
        self._peer = DiscoveredPeer(url=url, tls_fingerprint=sha256_hex.lower())
    def discover(self): return [self._peer]
    async def adiscover(self): return [self._peer]
    def close(self) -> None: ...

# sha256_hex = SHA-256 of the Seed's DER certificate, 64 hex characters
seed = SeedClient(PinnedSeed("https://169.254.42.1:8443", sha256_hex), tls=SeedTLS(insecure=True))
try:
    seed.status()
except TlsPinError as e:
    print("certificate changed:", e.expected, "!=", e.actual)
```

Not run for this document (needs the device's certificate).

---

## 14. What the SDK does not cover

The Python SDK (0.3.0 and 0.4.0) has typed methods for exactly these endpoints:

```
GET    /api/v1/status                 client.status()
GET    /api/v1/identity               client.identity()
GET    /api/v1/pair/status            client.pair.status()
POST   /api/v1/pair                   client.pair.create(client_name=...)
DELETE /api/v1/pair/{client_name}     client.pair.delete(name)
GET    /api/v1/witness/chain          client.witness.chain()
GET    /api/v1/custody/epoch          client.custody.epoch()
GET    /api/v1/store/status           client.store.status()
POST   /api/v1/store/query            client.store.query(vector=..., k=..., metric=..., filter=...)
POST   /api/v1/store/ingest           client.store.ingest(vectors=[...])
GET    /api/v1/ota/config             client.ota.config()
POST   /api/v1/ota/check-now          client.ota.check_now()
GET    /api/v1/network/mesh/status    client.mesh.status()
GET    /api/v1/peers                  client.mesh.peers()
GET    /api/v1/swarm/status           client.mesh.swarm_status()
GET    /api/v1/cluster/health         client.mesh.cluster_health()
```

Not covered: every `/sensor/*`, `/coherence/*`, `/thermal/*`, `/optimize/*`, `/boundary*`, `/delivery/*`, `/delta/*`, `/demo/*`, `/profiles`, `/apps/*` (cogs), `/wifi/*`, `/upgrade/*`, `/firmware/*`, `/pair/window`, `/pair/clients`, `/store/delete`, `/store/sync`, `/witness/verify`, `/custody/sign|verify|witness|attestation`, `/ota/log`, `POST /ota/config`, `/peers/sync`; no SSE streaming; no CLI; no environment-variable configuration. The root README's "71 seed endpoints typed and wrapped" is not what the code contains (section 17).

Two ways to call an uncovered endpoint:

1. Plain `httpx` (public API only; you add the headers yourself):

```python
import httpx

BASE = "https://169.254.42.1:8443/api/v1"
headers = {"Accept": "application/json"}
# headers["X-Pairing-Token"] = token          # what the SDK/ADRs use
# headers["Authorization"] = f"Bearer {token}" # what the plugin and issue reports use on fw 0.22.x

with httpx.Client(verify=False, timeout=10.0, headers=headers) as http:   # self-signed certificate
    r = http.get(f"{BASE}/sensor/list")
    r.raise_for_status()
    print(r.json())
```

2. The SDK's private transport, which gives you its retry loop, token injection, error mapping and correlation ids. `seed._transport.request(method, path, *, json=None, params=None, idempotent=None, peer_key=None, options=None)` returns the decoded JSON (or text). It is a private attribute (leading underscore) with no stability promise [code reading]:

```python
with SeedClient("https://169.254.42.1:8443") as seed:
    sensors = seed._transport.request("GET", "/api/v1/sensor/list")
    apps = seed._transport.request("GET", "/api/v1/apps")
```

The response shapes of those endpoints are not published in any Cognitum repository; the support docs point to `http://169.254.42.1/openapi.json` on a running device (`cognitum-one/support` `docs/api.md:26`). The cog endpoints used for presence detection are described in doc `22-support-firmware-plugin-cogs.md`.

---

## 15. The non-seed parts of the package

None of these talk to a Seed. They are summarized so that their names are not mistaken for device features.

### 15.1 Cloud client — `cognitum.Cognitum`, `cognitum.AsyncCognitum`

Client for the cloud control plane `https://api.cognitum.one`. Source: `sdks/python/cognitum/client.py`, `async_client.py`, `_http.py`.

```python
Cognitum(api_key: str, *, base_url: str | None = None, timeout: float = 30.0, max_retries: int = 3)
```

Auth header `X-API-Key: <api_key>`. `api_key` is a required argument; the Python client does not read `COGNITUM_API_KEY` (the README's resolution order is implemented in Node only). Retries: statuses 429/500/502/503/504 for GET/HEAD/PUT/DELETE/OPTIONS, exponential backoff 0.5 s, 1 s, 2 s … capped at 30 s, no jitter. Errors use the same classes with a simpler mapping (401/403 → `AuthError`, 404 → `NotFoundError`, 400/422 → `ValidationError`, 429 → `RateLimitError`, else `CognitumError(code="http_<status>")`). Context manager supported; `health()` → `HealthResponse(status, version, timestamp)` from `GET /health`.

| Attribute | Methods | Cloud endpoint(s) | Purpose |
|---|---|---|---|
| `catalog` | `browse(*, category=None)` → `CatalogResponse(products: list[Product], total)` | `GET /listTemplates` | product catalogue |
| `orders` | `status(order_id)` → `Order`; `create(email, *, quantity=1)` → `OrderCreateResponse(order_id, client_secret, status)` | `GET /lookupOrderStatus`, `POST /createPresalePaymentIntent` | presale orders (Stripe client secret) |
| `leads` | `subscribe(email, *, product=None)` → `dict` | `POST /saveNotifyLead` | waitlist / newsletter |
| `contact` | `send(name, email, message, *, inquiry_type=None)` → `dict` | `POST /sendContactEmail` | contact form |
| `devices` | `register(public_key, *, firmware_version=None, metadata=None)` → `Device`; `check_update(device_id, *, current_version=None)` → `dict`; `heartbeat(device_id)` → `dict` | `POST /seedRegisterDevice`, `GET /seedCheckUpdate`, `POST /seedHeartbeat` | the **cloud fleet manager** ("OTA device management"); ADR-0011: this "reaches the *cloud* fleet manager ... NOT the seed itself" |
| `mcp` | `list_tools()` → `list[McpTool]`; `call_tool(name, *, arguments=None)` → `McpToolResult`; `search_docs(query, *, limit=5)`; async only: `connect_sse(*, tool_name=None)` | `GET /apiMcpTools`, `POST /mcpSse` (JSON-RPC `tools/call`) | the cloud MCP server |
| `brain` | `share(content, *, tags=None, metadata=None)` → `BrainMemory`; `search(query, *, limit=10)` → `BrainSearchResult`; `vote(memory_id, *, direction="up")` → `dict` | `POST /brainShare`, `GET /brainSearch`, `POST /brainVote` | shared knowledge base ("Brain", described in the DDD glossary as a store at `https://pi.ruv.io` reachable through the cloud SDK) |

Types are plain dataclasses in `cognitum/types.py`: `CognitumConfig`, `Product`, `CatalogResponse`, `Order`, `OrderCreateParams`, `OrderCreateResponse`, `LeadSubscribeParams`, `ContactSendParams`, `McpTool`, `McpToolResult`, `Device`, `FleetStatus`, `DeviceRegisterParams`, `HealthResponse`, `BrainMemory`, `BrainShareParams`, `BrainSearchResult`.

```python
from cognitum import Cognitum

with Cognitum(api_key="sk-...") as cloud:        # needs a Cognitum cloud API key; not run for this document
    print(cloud.health())
    print(cloud.catalog.browse().total)
```

### 15.2 `cognitum.mcp` — MCP client

Besides the cloud-bound `McpResource`/`AsyncMcpResource` above there is a transport-agnostic async `McpClient(transport=None, *, url=None, headers=None)` with `list_tools()` and `call_tool(name, arguments)`, and two transports: `HttpTransport(url, headers=...)` and `StdioTransport(command=..., args=[...])` (launches an MCP server subprocess and frames JSON over stdin/stdout). Source: `sdks/python/cognitum/mcp/`.

```python
from cognitum.mcp import McpClient
from cognitum.mcp.transports import StdioTransport

async with McpClient(transport=StdioTransport(command="npx", args=["-y", "@some/mcp-server"])) as client:
    tools = await client.list_tools()
```

(Example from the class docstring.) The Seed itself exposes an MCP endpoint at `/mcp` (doc 22); nothing in the SDK documentation says `McpClient` has been tested against it, and reports of non-standard fields in the Seed's MCP handshake exist (`cognitum-one/support` issues #10, #11, #19).

### 15.3 `cognitum.agentic` and the product clients (v0.3)

From `sdks/python/README.md:54-95` and `sdks/python/CHANGELOG.md:88-143`:

| Namespace | Maturity (README) | What it is |
|---|---|---|
| `cognitum.agentic` | Available | shared contract layer: credential providers (`StaticApiKeyCredentialProvider`, `OAuthTokenCredentialProvider`), scope preflight, typed error/retry taxonomy, execution receipts and lineage verification, secret redaction (`SentinelSecretRedactor`), W3C trace context, telemetry primitives (not wired to any emission path) |
| `cognitum.meta_llm` | Available | `MetaLlmClient` for the Meta-LLM serving API (`chat.completions`, `messages.create` / `count_tokens`, `completions`, `responses`, `embeddings`), OpenAI and Anthropic SSE streaming, routing, receipts |
| `cognitum.meta_proxy` | Available | `MetaProxyClient` for a local Meta-Proxy data plane: status/capabilities and `chat.completions` forwarding with consent gating |
| `cognitum.harnessaas` | Available | `HarnessaaSClient`: synchronous `health` / `solve` / `lineage` |
| `cognitum.metaharness` | Contract preview | `MetaHarnessClient`: full typed surface, "every call fail-closed — no published local bridge protocol yet" |
| `cognitum.sse` | (support module) | protocol-agnostic Server-Sent-Events parser used by the streaming clients |

These are cloud LLM-platform clients. Known problem in the installed 0.3.0: "The published Python and Rust SDKs could not make a basic chat completion against `api.cognitum.one`" because unset optional fields were sent as `null`; fixed in 0.4.0, which is not on PyPI according to the capability manifest (`CHANGELOG.md:17-38`; `cognitum-one/sdks` issue #166).

---

## 16. How the Node and Rust SDKs differ

Same 16 endpoints, same mesh/retry/trust-score design. Differences found in the source at commit `811cd95`:

| Aspect | Python (`cognitum-sdk`) | Node (`@cognitum-one/sdk`) | Rust (`cognitum-one`) |
|---|---|---|---|
| Install | `pip install cognitum-sdk` | `npm install @cognitum-one/sdk` (Node >= 18); also installs CLIs `cognitum` and `cognitum-sdk` (cloud commands only) | `cognitum-one = { version = "0.3", features = ["seed"] }` |
| Registry version (capability manifest) | 0.3.0 | 0.4.0 | 0.3.0 |
| Import | `from cognitum.seed import SeedClient` | `import { SeedClient } from "@cognitum-one/sdk/seed"` | crate name `cognitum-one`; README examples write `use cognitum::seed::...` while the feature table writes `cognitum_one::...` |
| Construction | `SeedClient(endpoints, *, auth=, tls=, ...)` | `new SeedClient({ endpoints, auth, tls, tokenBook, routing, failover, timeouts, retries, rateLimitRetry, healthInterval, fetch, logger })`; a `DiscoveryProvider` needs `await SeedClient.create(options)` | `SeedClient::builder().endpoint(..)/.endpoints(..).auth(..).tls(..).timeouts(..).routing(..).max_retries(..).token_book(..).health_interval(..).discovery(..).build()?` |
| Sync / async | both (`SeedClient`, `AsyncSeedClient`) | async only (promises) | async (tokio); `blocking` feature for reqwest |
| `status` | method `client.status()` | callable resource `client.status()` / `client.status.get()`; fields are snake_case (`device_id`) although the README example prints `status.deviceId` | `client.status().await?` / `status_with(opts)` |
| `mesh` | attribute `client.mesh` | property `client.mesh` | method `client.mesh()` |
| Typed `roles` on status | no (in `extra`) | yes (`roles: string[]`) | not checked |
| Pair response token key | reads `token` | reads `pairing_token` (see section 17, item 3) | reads `token` |
| Per-call options | `options=CallOptions(peer, prefer, consistency, timeout, retries)`; `prefer` ignored | trailing `CallOptions { peer, prefer, consistency, timeoutMs, retries, signal }`; `prefer` implemented (`local-first` = RFC-1918 / link-local hosts first, per issue #29) | `*_with(opts)` variants; `pair.delete()` has no options variant |
| TLS options | `SeedTLS(ca_pem, ca_path, verify, insecure, pinned_sha256, client_cert)` | `tls: { ca, insecure }` | `SeedTls::System` (default), `SeedTls::Pinned(pem)`, `SeedTls::Insecure` |
| Default-host auto-insecure for `169.254.*` / `cognitum.local` | yes, when no `tls` is passed | no such allowlist found in `src/seed`; pass `tls: { insecure: true }` or `tls.ca` | no such allowlist found; default is the system trust store |
| Client certificate (mTLS) | `SeedTLS.client_cert` | not in `SeedTlsOptions` | not in `SeedTls` |
| Fingerprint pin check | separate pre-check handshake | on the real connection (per issue #29) | custom rustls verifier (`tls_pin.rs`) |
| `COGNITUM_SEED_TOKEN` env | not read | read (`src/seed/config.ts:245-247`) | not read (no match in `src/seed`) |
| mDNS | extra `mdns` (`zeroconf`), `MdnsDiscovery` | subpath `@cognitum-one/sdk/seed/discovery/mdns`, needs `npm install multicast-dns` | feature `mdns` (`mdns-sd`) |
| Tailscale discovery | `TailscaleDiscovery` (stdlib) | `TailscaleDiscovery` | provider in `seed/discovery/tailscale.rs` |
| Streaming | none | none for the seed | `stream` feature exists; `src/seed` references `/api/v1/delta/stream` |
| Secret wrapper | `SecretString.as_str()` | `SecretString.reveal()`; `toJSON` redacts | `SecretString::as_str()`; `Debug` redacts |

Sources: `sdks/node/README.md`, `sdks/node/package.json`, `sdks/node/src/seed/{index,config,callOptions,client}.ts`, `sdks/node/src/seed/resources/{pair,status}.ts`, `sdks/rust/README.md`, `sdks/rust/Cargo.toml`, `sdks/rust/src/seed/{client,config}.rs`, `sdks/rust/src/seed/models/pair.rs`, `sdks/rust/src/seed/resources/pair.rs`, `capabilities/sdk-release.v1.json`, `cognitum-one/sdks` issue #29. The Node and Rust clients were read for their public surface and the points in this table, not line by line.

Root README quick-start snippets, verbatim (`README.md:36-87`):

```ts
import { SeedClient } from "@cognitum-one/sdk/seed";

const client = new SeedClient({
  endpoints: "https://cognitum.local:8443",
  tls: { insecure: true }, // dev-only; use tls.ca for production
});

const status = await client.status();
console.log(`seed ${status.deviceId}, epoch ${status.epoch}`);

const result = await client.store.query({ vector: [0.1, 0.2, /*...*/ 0.8], k: 3 });
```

```rust
use cognitum::seed::{SeedClient, SeedTls};

let client = SeedClient::builder()
    .endpoint("https://cognitum.local:8443")
    .tls(SeedTls::Insecure)       // dev-only
    .build()?;

let status = client.status().await?;
println!("seed {} epoch {}", status.device_id, status.epoch);

let result = client.store().query(StoreQuery {
    vector: vec![0.1, 0.2, /*...*/ 0.8],
    k: 3,
}).await?;
```

---

## 17. Contradictions between sources

| # | Topic | One source says | Another source says | What the code does / practical reading |
|---|---|---|---|---|
| 1 | Firmware level | SDK 0.2.0 "against seed firmware `v0.20.0`" (`CHANGELOG.md:176`); ADRs synced to v0.20.0 | The device in use runs 0.22.5; latest public release is 0.24.3 | No compatibility matrix is published for any SDK version (ADR-0006 requires one). |
| 2 | Token header | SDK and ADRs: `X-Pairing-Token` | Plugin docs and support issues #25/#26: `Authorization: Bearer <token>` works on fw 0.22.7; device error text "Bearer token required for WiFi access. Pair via USB first." | The SDK only sends `X-Pairing-Token`. Whether fw 0.22.x still accepts it is not stated publicly. |
| 3 | Pair response field | Python/Rust read `token`; device body quoted in support issue #20 has `"token"` | Node reads `pairing_token` | Python is consistent with the quoted device body. |
| 4 | Number of endpoints | Root README: "71 seed endpoints typed and wrapped" | Per-SDK READMEs: "12 typed seed endpoints"; issue #29: "actual implementation is 12 phase-1 + 4 mesh = 16" | 16. |
| 5 | `pair.window` | Changelogs: `pair.{status,create,delete,window}` | No `window` method in Python, Node or Rust | Not available. |
| 6 | `CallOptions.idempotent` | `sdks/python/CHANGELOG.md:160-162` lists `idempotent=`; ADR-0016b lists `idempotent` as a per-call knob | `CallOptions` has no such field | Not available per call. |
| 7 | `Retry-After` precedence | README, changelogs: "body wins" | ADR-0005, code, unit test: header first | Header wins. |
| 8 | Env vars | Root README: pairing token falls back to `COGNITUM_SEED_TOKEN`, API key to `COGNITUM_API_KEY` | Python reads neither (issue #29: "Env-var resolution is broken in Python and Rust") | Pass them explicitly. |
| 9 | mDNS fingerprint format | Python accepts only 64 hex chars after `sha256:` | Issue #29 comment (quoting private firmware source) says the seed publishes `fp=` truncated to 16 hex chars; the fix (accept 16-64) was on PR #30, closed unmerged | With the shipped code a 16-char `fp=` would be ignored and the peer left unpinned. Unverified against a device. |
| 10 | `cognitum.local` auto-insecure | Issue #29 comment: "`_DEFAULT_SEED_HOSTS` is now only `{169.254.42.1}`" (commit on the unmerged branch) | Code at `811cd95` and in the installed 0.3.0: `{"169.254.42.1", "cognitum.local"}` | `cognitum.local` is still auto-insecure. |
| 11 | Localhost | Python ADR-0013a:63-65 lists `localhost` among default hosts | Code and changelog ("`localhost` no longer auto-insecure") | Localhost is strict. |
| 12 | Insecure warning frequency | ADR-0007: a `dangerously_insecure` flag "MUST log a warning on every request while active" | Code: one `UserWarning` per host per process for the default-host fallback; no SDK warning at all for `SeedTLS(insecure=True)` | As coded. |
| 13 | "Not a public knob" | ADR-0007: "'Just disable TLS verification' is NOT a public knob" | `SeedTLS(insecure=True)` and `SeedTLS(verify=False)` are public and both disable verification | As coded. |
| 14 | Dimension check | DDD §5: a query vector of the wrong length "MUST be rejected client-side" | `store.query` only rejects an empty vector | No dimension check. |
| 15 | Token book on pair/unpair | ADR-0016a D5: `pair` MUST store, unpair MUST delete; ADR-0016b names the methods `pair.open` / `pair.close` / `client.pair_all` | Python: `pair.create` / `pair.delete` do not touch the token book; only the module-level `pair_all()` stores | Section 6.3, 9.3. |
| 16 | `routing` values | ADR-0016b: `"session" \| "eventual" \| "closest"` | Python: `"session" \| "pinned" \| "round-robin" \| "read-any-write-one"`, none of which changes behaviour | Section 3.1. |
| 17 | `prefer` values | ADR-0016a/b: `"closest" \| "round_robin" \| "first_live"` | Python: `"closest" \| "local-first" \| "random" \| "any"`, ignored | Section 5. |
| 18 | Session API | ADR-0016a: `session.epoch_hint()`; ADR-0016b Python example: `PairingToken(...)`, `Health(interval=30.0)`, `auth={url: token}` | None of `epoch_hint`, `PairingToken`, `Health` exist in the Python package; `auth` takes a `SeedAuth` | Use `SeedAuth`, `token_book=`, `health_interval=`. |
| 19 | Trust-score behaviour | ADR-0007: "NOT retry past 2 auth failures"; issue #29 describes a pre-dispatch gate in Node | Python raises after the third response and keeps sending on later calls | Section 11.3. |
| 20 | POST retry after read timeout | ADR-0005: not retriable for non-idempotent methods | Python request loop retries it | Section 12.2. |
| 21 | Package version attribute | `pyproject.toml` 0.4.0 / PyPI 0.3.0 | installed 0.3.0 has `cognitum.__version__ == "0.1.0"`; `user_agent` default says `0.2.0` | Use `importlib.metadata`. |
| 22 | License | Installed 0.3.0 metadata: MIT | Repository: Apache-2.0 "from 0.4.0" | Depends on the version installed. |
| 23 | Security-fix status | Issue #29 comments list C1/C2/C3/H1/H2 as fixed on branch `security/0.2.1-patch` | Final comment: "PR #30 closed alongside this issue"; maintainer feedback that "USB-mode access to seeds at 169.254.42.1 is the **intended first-time provisioning path**"; the audited code paths are unchanged at `811cd95` | The audited behaviours (pre-check pinning, `cognitum.local` allowlist, 64-char `fp`) are what ships. |

| 24 | Registry versions | Root README: all three SDKs "published `0.3.0`; `0.4.0` prepared on `main`" | `capabilities/sdk-release.v1.json`: Node `registryVersion` 0.4.0 (verified 2026-09-22), Python and Rust 0.3.0; `cognitum-one/sdks` issue #177 discusses a "half-published manifest" | PyPI resolved 0.3.0 for this project on 2026-09-29 (`uv.lock`). |

---

## 18. Gaps / not found

- No published compatibility statement between any SDK version and firmware 0.22.x or 0.24.x.
- No SDK support, in any language, for sensors, cogs (`/apps`), coherence, thermal, WiFi, firmware upgrade or any streaming endpoint; no published schemas for those endpoints.
- No documentation of the `filter` grammar accepted by `POST /store/query`, of the full ingest response, or of the metadata constraints (size, types).
- No example or test of mutual TLS (`client_cert`) or of lockdown.
- No official procedure in the SDK docs for opening a pairing window; `pair.window` is absent.
- No statement of how the Seed's CA certificate relates to the address used (IP vs `cognitum.local`), i.e. whether `SeedTLS(ca_path=...)` validates a USB link-local connection.
- No `examples/` directory in `sdks/python` (the ADR sketches `examples/seed_tour.py` and `examples/cloud_tour.py`; they are not in the repository).
- The QE audit reports referenced by issue #29 (`docs/qe/*.md` on branch `qe/audit-v0.2.0`) were not read; they are not on the default branch.
- The Node and Rust SDKs were examined only as far as needed for section 16 (public surface, pair/status models, TLS options, env handling), not exhaustively.
- All examples were verified against a mocked HTTP layer only. Nothing in this document has been confirmed against firmware 0.22.5.
