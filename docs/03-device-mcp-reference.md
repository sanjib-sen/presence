# Cognitum Seed: on-device MCP server reference

The Seed runs a Model Context Protocol server so AI assistants can call it directly. This file lists everything that server advertises, as returned by the device (firmware 0.22.5) on 2026-10-06, plus what happened when the read-only tools were actually called.

## Summary

- **Endpoint:** `POST http://169.254.42.1/mcp` (USB) or `POST https://169.254.42.1:8443/mcp`. JSON-RPC 2.0, "Streamable HTTP" transport.
- **Protocol version reported:** `2025-11-25`. Server name `cognitum-seed`, version `0.22.5`.
- **Session:** the `initialize` response sets an `Mcp-Session-Id` header (for example `mcp-f255f18e425f66e2`) that the client echoes on later requests.
- **Tools advertised:** 130 at `full` scope, 40 at `default`, 34 at `minimal`. The device's own text says 114 / 24 / 18; the difference is the 16 `seed.cogs.*`, `seed.framework.*`, `seed.sensor.snapshot` and `seed.rvf.query` tools, which are advertised in every scope.
- **Resources:** 9. **Resource templates:** 3. **Prompts:** 3.
- **Important limitation found by testing:** of the 72 parameterless read-only tools called at full scope, 18 returned a placeholder (`"status":"proxy_pending"`) and 30 were refused by policy. For sensor, coherence, thermal, cognitive, boundary and firmware data, use the REST API instead.

## Connecting

From Claude Code (the device's own recipe):

```bash
claude mcp add cognitum-seed --transport http \
  --header "Authorization: Bearer <token>" \
  http://169.254.42.1/mcp
claude mcp list
```

Raw handshake:

```bash
# 1. initialize, choosing a tool scope (default | full | minimal)
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"my-client","version":"1.0"},"capabilities":{"experimental":{"cognitum":{"toolScope":"full"}}}}}'
# 2. confirm
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id from step 1>" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
# 3. list and call tools
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id>" \
  -d '{"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}'
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id>" \
  -d '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}'
```

`initialize` response captured:

```json
{
  "jsonrpc": "2.0",
  "result": {
    "capabilities": {
      "completion": {},
      "experimental": {
        "cognitum": {
          "toolScope": "full"
        }
      },
      "logging": {},
      "prompts": {
        "listChanged": false
      },
      "resources": {
        "listChanged": false,
        "subscribe": true
      },
      "tasks": {
        "cancel": true,
        "get": true,
        "list": true
      },
      "tools": {
        "listChanged": false
      }
    },
    "protocolVersion": "2025-11-25",
    "serverInfo": {
      "name": "cognitum-seed",
      "version": "0.22.5"
    }
  },
  "id": 1
}
```

`GET /mcp` returns a hint instead of an error:

```json
{
  "endpoint": "/mcp",
  "hint": "POST a JSON-RPC 2.0 'initialize' request to this URL. See /framework for the browser UI.",
  "method": "POST",
  "name": "cognitum-seed",
  "protocolVersion": "2025-11-25",
  "transport": "streamable-http",
  "version": "0.22.5"
}
```

## Auth classes

| Class | Meaning (device's text) |
|---|---|
| `dangerous` | Requires pairing + grant + human confirmation prompt |
| `paired` | Requires active pairing (bearer token on WiFi, implicit on USB) |
| `privileged` | Requires pairing + explicit policy grant |
| `public` | Always allowed, no auth needed (e.g. seed.guide.*, seed.device.status) |

Policy in force on this device (from `seed.device.security`):

```json
{
  "epoch": 3665,
  "policy": {
    "allowedGroups": [
      "observe",
      "witness",
      "swarm",
      "custody",
      "rvf",
      "device",
      "sensor",
      "coherence",
      "cogs",
      "store",
      "guide",
      "memory"
    ],
    "allowedTools": [],
    "gpioPins": [],
    "maxCpuMs": 5000,
    "maxMemBytes": 67108864,
    "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5"
  },
  "witnessHead": "253f560ebedc7f8c6a850cc6943779f739d8039fdf5fd36390ce4bf78771096d"
}
```

Tools outside `allowedGroups` are refused with JSON-RPC error `-32001` "Tool denied by policy", for example:

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.state' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.state"
    }
  },
  "id": 9
}
```

## Device description returned by `seed.guide.overview`

```json
{
  "authClasses": {
    "dangerous": "Requires pairing + grant + human confirmation prompt",
    "paired": "Requires active pairing (bearer token on WiFi, implicit on USB)",
    "privileged": "Requires pairing + explicit policy grant",
    "public": "Always allowed, no auth needed (e.g. seed.guide.*, seed.device.status)"
  },
  "currentScope": "full",
  "device": {
    "connectivity": [
      "USB 2.0 OTG (gadget mode)",
      "802.11 b/g/n WiFi",
      "Bluetooth 4.2 BLE"
    ],
    "cpu": "ARM Cortex-A53 (quad-core, 1 GHz)",
    "model": "Raspberry Pi Zero 2 W",
    "ram": "512 MB LPDDR2",
    "soc": "BCM2710A1",
    "storage": "microSD (OS + RVF store)"
  },
  "firmware": {
    "agent": "cognitum-agent",
    "binarySize": "~1.4 MB (stripped ARM ELF)",
    "language": "Rust (no_std friendly, ring crypto)",
    "rssMemory": "~4.5 MB (20k vectors, dim=8)"
  },
  "groups": [
    {
      "authTier": "public",
      "defaultScopeTools": 6,
      "fullScopeTools": 6,
      "group": "seed.guide.*",
      "label": "Guidance & Discovery"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 4,
      "fullScopeTools": 5,
      "group": "seed.device.*",
      "label": "Device Status & Identity"
    },
    {
      "authTier": "paired",
      "defaultScopeTools": 3,
      "fullScopeTools": 3,
      "group": "seed.witness.*",
      "label": "Witness Chain"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 3,
      "fullScopeTools": 6,
      "group": "seed.custody.*",
      "label": "Custody & Attestation"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 1,
      "fullScopeTools": 2,
      "group": "seed.memory.*",
      "label": "Vector Store & Search"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 2,
      "fullScopeTools": 5,
      "group": "seed.rvf.*",
      "label": "RuVector Format"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 1,
      "fullScopeTools": 12,
      "group": "seed.store.*",
      "label": "Low-Level Vector Store"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 1,
      "fullScopeTools": 17,
      "group": "seed.sensor.*",
      "label": "Sensors & GPIO"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 13,
      "group": "seed.thermal.*",
      "label": "Thermal & Performance"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 1,
      "fullScopeTools": 5,
      "group": "seed.coherence.*",
      "label": "Temporal Coherence"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 7,
      "group": "seed.cognitive.*",
      "label": "Cognitive Engine"
    },
    {
      "authTier": "dangerous",
      "defaultScopeTools": 0,
      "fullScopeTools": 4,
      "group": "seed.pair.*",
      "label": "Pairing & Auth"
    },
    {
      "authTier": "dangerous",
      "defaultScopeTools": 0,
      "fullScopeTools": 6,
      "group": "seed.firmware.*",
      "label": "Firmware & OTA"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 3,
      "group": "seed.wifi.*",
      "label": "WiFi Configuration"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 0,
      "group": "seed.gpio.*",
      "label": "Deprecated GPIO Aliases"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 2,
      "fullScopeTools": 5,
      "group": "seed.swarm.*",
      "label": "Swarm & Peers"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 3,
      "group": "seed.optimize.*",
      "label": "Optimization"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 2,
      "group": "seed.boundary.*",
      "label": "Boundary Analysis"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 4,
      "group": "seed.delta.*",
      "label": "Delta Stream & Sync"
    },
    {
      "authTier": "paired",
      "defaultScopeTools": 0,
      "fullScopeTools": 1,
      "group": "seed.delivery.*",
      "label": "Data Delivery"
    },
    {
      "authTier": "mixed",
      "defaultScopeTools": 0,
      "fullScopeTools": 5,
      "group": "seed.admin.*",
      "label": "Administration & Demo"
    }
  ],
  "mcpServer": {
    "httpProxy": "POST /api/v1/mcp",
    "protocolVersion": "2025-11-25",
    "transport": "stdio (JSON-RPC 2.0)"
  },
  "quickStart": [
    {
      "args": {},
      "task": "Check device health",
      "tool": "seed.device.status"
    },
    {
      "args": {
        "k": 5,
        "query": "your search text"
      },
      "task": "Search vector memory",
      "tool": "seed.memory.query"
    },
    {
      "args": {},
      "task": "View witness chain",
      "tool": "seed.witness.chain"
    },
    {
      "args": {},
      "task": "List sensors",
      "tool": "seed.sensor.list"
    },
    {
      "args": {
        "query": "your keyword"
      },
      "task": "Explore all tools",
      "tool": "seed.guide.search"
    }
  ],
  "scopeSummary": {
    "default": "24 essential tools for AI assistant use",
    "full": "114 canonical tools (100 proxied + 5 bridge + 8 synthetic + 1 compat alias)",
    "minimal": "18 tools (12 legacy + 6 guide, backward compatible)"
  }
}
```

## Tool groups

| Group | Label | Auth tier | Tools (full) | Tools (default) | Description |
|---|---|---|---|---|---|
| `seed.guide.*` | Guidance & Discovery | public | 6 | 6 | Synthetic documentation tools, always available |
| `seed.device.*` | Device Status & Identity | mixed | 5 | 4 | Hardware info, identity, security posture, cluster health |
| `seed.witness.*` | Witness Chain | paired | 3 | 3 | Append-only hash chain for provenance and audit |
| `seed.custody.*` | Custody & Attestation | mixed | 6 | 3 | Custody epochs, attestation, proof chains, signing |
| `seed.memory.*` | Vector Store & Search | mixed | 2 | 1 | High-level semantic search with witness tracking |
| `seed.rvf.*` | RuVector Format | mixed | 5 | 2 | RVF containers, kernels, exploration, inspection |
| `seed.store.*` | Low-Level Vector Store | mixed | 12 | 1 | Direct store access: ingest, delete, query, sync, import/export |
| `seed.sensor.*` | Sensors & GPIO | mixed | 17 | 1 | Sensor data, GPIO pins, embeddings, drift, actuators, reflexes |
| `seed.thermal.*` | Thermal & Performance | mixed | 13 | 0 | CPU thermal state, DVFS, turbo boost, characterization |
| `seed.coherence.*` | Temporal Coherence | mixed | 5 | 1 | Temporal coherence profiles, phases, orphan recovery |
| `seed.cognitive.*` | Cognitive Engine | mixed | 7 | 0 | Cognitive loop status, snapshots, witness chain, config |
| `seed.pair.*` | Pairing & Auth | dangerous | 4 | 0 | Client pairing handshake and window management |
| `seed.firmware.*` | Firmware & OTA | dangerous | 6 | 0 | Firmware status, OTA updates, measured boot |
| `seed.wifi.*` | WiFi Configuration | mixed | 3 | 0 | WiFi status, scanning, and connection |
| `seed.gpio.*` | Deprecated GPIO Aliases | mixed | 0 | 0 | Legacy GPIO aliases (minimal scope only) |
| `seed.swarm.*` | Swarm & Peers | mixed | 5 | 2 | Multi-seed swarm status, peer discovery, sync |
| `seed.optimize.*` | Optimization | mixed | 3 | 0 | Store optimization and metrics |
| `seed.boundary.*` | Boundary Analysis | mixed | 2 | 0 | Cluster boundary detection and anomaly scoring |
| `seed.delta.*` | Delta Stream & Sync | mixed | 4 | 0 | Delta event streaming and multi-seed sync |
| `seed.delivery.*` | Data Delivery | paired | 1 | 0 | Delivery image retrieval |
| `seed.admin.*` | Administration & Demo | mixed | 5 | 0 | Build key provisioning, profiles, demo data |

Deprecated aliases still listed by the device:

| Legacy tool | Use instead |
|---|---|
| `seed.status.get` | `seed.device.status` |
| `seed.policy.get` | `seed.device.security` |
| `seed.gpio.read` | `seed.sensor.gpio_read` |
| `seed.gpio.write` | `seed.sensor.gpio_write` |

## All tools

`Scopes` shows where the tool is advertised (F = full, D = default, M = minimal). `REST` is the endpoint the device says the tool maps to. `Result when called` is what the tool returned on this device with empty arguments; `-` means it was not called because it takes required arguments or changes state.

### seed.guide.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.guide.overview` | public | yes | no | FDM |  | System overview: architecture, capabilities, hardware, all groups with counts |
| `seed.guide.groups` | public | yes | no | FDM |  | List tool groups with auth class, tool count, default/full membership |
| `seed.guide.endpoints` | public | yes | no | FDM |  | List all API endpoints with method, path, MCP tool name, auth class |
| `seed.guide.search` | public | yes | no | FDM |  | Search tools by keyword across all groups, ranked by relevance |
| `seed.guide.explain` | public | yes | no | FDM |  | Explain a Cognitum concept (witness chain, RVF, boundary, coherence, DVFS, NCM, etc.) |
| `seed.guide.tutorials` | public | yes | no | FDM |  | Step-by-step MCP tool call sequences for common tasks |

#### seed.guide.groups

Input schema:

```json
{
  "properties": {
    "scope": {
      "enum": [
        "default",
        "full"
      ],
      "type": "string"
    }
  },
  "type": "object"
}
```

#### seed.guide.endpoints

Input schema:

```json
{
  "properties": {
    "group": {
      "description": "Filter by group name",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### seed.guide.search

Input schema:

```json
{
  "properties": {
    "query": {
      "description": "Search query",
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "type": "object"
}
```

#### seed.guide.explain

Input schema:

```json
{
  "properties": {
    "concept": {
      "description": "Concept name to explain",
      "type": "string"
    }
  },
  "required": [
    "concept"
  ],
  "type": "object"
}
```

#### seed.guide.tutorials

Input schema:

```json
{
  "properties": {
    "workflow": {
      "description": "Workflow name (pair, query, ingest, witness, gpio, ota, sensor, thermal, cognitive, rvf)",
      "type": "string"
    }
  },
  "required": [
    "workflow"
  ],
  "type": "object"
}
```

### seed.device.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.device.status` | public | yes | no | FD | `GET /api/v1/status` | Hardware info, firmware version, uptime, store stats |
| `seed.device.identity` | paired | yes | no | FD | `GET /api/v1/identity` | Device UUID, public key, certificate fingerprint |
| `seed.device.security` | paired | yes | no | FD | `GET /api/v1/security/status` | Security posture: TLS, auth, rate limits |
| `seed.device.build_key` | paired | yes | no | F | `GET /api/v1/security/build-key` | Build key status |
| `seed.device.cluster_health` | paired | yes | no | FD | `GET /api/v1/cluster/health` | Cluster health (multi-seed) |

#### seed.device.status

Result when called with `{}` (result):

```json
{
  "deletedVectors": 0,
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "dimension": 8,
  "epoch": 3665,
  "fileSizeBytes": 349439,
  "paired": true,
  "roles": [
    "custody",
    "optimizer",
    "delivery"
  ],
  "totalVectors": 1754,
  "uptimeSecs": 2321,
  "witnessChainLength": 1755
}
```

#### seed.device.identity

Result when called with `{}` (result):

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "paired": true,
  "publicKey": "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAkuJmIsZOHg9rUdntYTuSeM8K+LAw5DY6hQ2B0mLxAPU=\n-----END PUBLIC KEY-----"
}
```

#### seed.device.security

Result when called with `{}` (result):

```json
{
  "epoch": 3665,
  "policy": {
    "allowedGroups": [
      "observe",
      "witness",
      "swarm",
      "custody",
      "rvf",
      "device",
      "sensor",
      "coherence",
      "cogs",
      "store",
      "guide",
      "memory"
    ],
    "allowedTools": [],
    "gpioPins": [],
    "maxCpuMs": 5000,
    "maxMemBytes": 67108864,
    "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5"
  },
  "witnessHead": "253f560ebedc7f8c6a850cc6943779f739d8039fdf5fd36390ce4bf78771096d"
}
```

#### seed.device.build_key

Result when called with `{}` (result):

```json
{
  "hasBuildKey": false
}
```

#### seed.device.cluster_health

Result when called with `{}` (result):

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "discoveryActive": false,
  "healthy": true,
  "peerCount": 0
}
```

### seed.witness.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.witness.chain` | paired | yes | no | FD | `GET /api/v1/witness/chain` | Get witness chain entries |
| `seed.witness.verify` | paired | yes | no | FD | `POST /api/v1/witness/verify` | Verify a witness entry |
| `seed.witness.get` | paired | yes | no | FDM |  | Single-entry lookup by witnessId (backward compat) |

#### seed.witness.chain

Result when called with `{}` (result):

```json
{
  "depth": 1755,
  "epoch": 3665,
  "headHash": "253f560ebedc7f8c6a850cc6943779f739d8039fdf5fd36390ce4bf78771096d"
}
```

#### seed.witness.verify

Input schema:

```json
{
  "properties": {
    "entry": {
      "type": "object"
    },
    "witnessId": {
      "type": "string"
    }
  },
  "required": [
    "witnessId"
  ],
  "type": "object"
}
```

#### seed.witness.get

Input schema:

```json
{
  "properties": {
    "witnessId": {
      "type": "string"
    }
  },
  "required": [
    "witnessId"
  ],
  "type": "object"
}
```

### seed.custody.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.custody.epoch` | paired | yes | no | FD | `GET /api/v1/custody/epoch` | Current custody epoch |
| `seed.custody.attestation` | paired | yes | no | FD | `GET /api/v1/custody/attestation` | Attestation report |
| `seed.custody.proof_stats` | paired | yes | no | FD | `GET /api/v1/custody/proof-stats` | Proof chain statistics |
| `seed.custody.witness` | privileged | no | no | F | `POST /api/v1/custody/witness` | Create custody witness |
| `seed.custody.sign` | privileged | yes | no | F | `POST /api/v1/custody/sign` | Sign data with device key |
| `seed.custody.verify` | paired | yes | no | F | `POST /api/v1/custody/verify` | Verify custody signature |

#### seed.custody.epoch

Result when called with `{}` (result):

```json
{
  "epoch": 3665
}
```

#### seed.custody.attestation

Result when called with `{}` (result):

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "epoch": 3665,
  "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
  "uptimeSecs": 2321,
  "witnessHead": "253f560ebedc7f8c6a850cc6943779f739d8039fdf5fd36390ce4bf78771096d"
}
```

#### seed.custody.proof_stats

Result when called with `{}` (result):

```json
{
  "epoch": 3665,
  "totalVectors": 1754,
  "witnessChainLength": 1755
}
```

#### seed.custody.witness

Input schema:

```json
{
  "properties": {
    "data": {
      "type": "object"
    },
    "epoch": {
      "type": "integer"
    }
  },
  "required": [
    "data"
  ],
  "type": "object"
}
```

#### seed.custody.sign

Input schema:

```json
{
  "properties": {
    "payload": {
      "description": "Base64-encoded payload to sign",
      "type": "string"
    }
  },
  "required": [
    "payload"
  ],
  "type": "object"
}
```

#### seed.custody.verify

Input schema:

```json
{
  "properties": {
    "payload": {
      "type": "string"
    },
    "publicKey": {
      "type": "string"
    },
    "signature": {
      "type": "string"
    }
  },
  "required": [
    "payload",
    "signature"
  ],
  "type": "object"
}
```

### seed.memory.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.memory.query` | paired | yes | no | FDM | `POST /api/v1/store/query` | Semantic search with filters, witness tracking, snippets |
| `seed.memory.upsert` | privileged | no | no | FM | `POST /api/v1/store/ingest` | Insert or update vectors (requires explicit policy grant) |

#### seed.memory.query

Input schema:

```json
{
  "properties": {
    "collection": {
      "description": "Restrict to a named collection",
      "type": "string"
    },
    "filters": {
      "description": "Metadata filter predicates",
      "items": {
        "properties": {
          "field_id": {
            "type": "integer"
          },
          "op": {
            "enum": [
              "eq",
              "neq",
              "gt",
              "lt",
              "gte",
              "lte",
              "contains"
            ],
            "type": "string"
          },
          "value": {}
        },
        "required": [
          "field_id",
          "op",
          "value"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "includeSnippets": {
      "default": true,
      "type": "boolean"
    },
    "includeWitness": {
      "default": true,
      "type": "boolean"
    },
    "k": {
      "default": 10,
      "description": "Number of results to return",
      "type": "integer"
    },
    "query": {
      "description": "Natural language or vector query string",
      "type": "string"
    }
  },
  "required": [
    "query"
  ],
  "type": "object"
}
```

#### seed.memory.upsert

Input schema:

```json
{
  "properties": {
    "collection": {
      "type": "string"
    },
    "documentText": {
      "description": "Text to embed",
      "type": "string"
    },
    "embedding": {
      "description": "Pre-computed embedding vector",
      "items": {
        "type": "number"
      },
      "type": "array"
    },
    "id": {
      "description": "Vector/document ID (auto-generated if omitted)",
      "type": "string"
    },
    "metadata": {
      "description": "Key-value metadata",
      "type": "object"
    },
    "writeMode": {
      "default": "upsert",
      "enum": [
        "create",
        "update",
        "upsert"
      ],
      "type": "string"
    }
  },
  "required": [
    "collection"
  ],
  "type": "object"
}
```

### seed.rvf.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.rvf.container.list` | paired | yes | no | FDM |  | List mounted RVF containers |
| `seed.rvf.kernel.list` | paired | yes | no | FDM |  | List available kernels |
| `seed.rvf.kernel.call` | privileged | no | yes | FM |  | Execute RVF kernel with explicit budgets (async task, requires scope grant) |
| `seed.rvf.explore` | public | yes | no | F |  | Explore RVF internals by aspect (store, encryption, hybrid, compute, witness, patterns, temporal_graph, boundary, knn, lsh_attention) |
| `seed.rvf.inspect` | paired | yes | no | F |  | Inspect specific RVF entry: binary header, witness, metadata |
| `seed.rvf.query` | paired | yes | no | FDM | `POST /api/v1/store/query` | kNN search over the RVF vector store (mirrors POST /api/v1/store/query) |

#### seed.rvf.container.list

Input schema:

```json
{
  "properties": {
    "cursor": {
      "type": "string"
    }
  },
  "type": "object"
}
```

Result when called with `{}` (result):

```json
{
  "containers": [
    {
      "dimension": 8,
      "epoch": 3665,
      "fileSizeBytes": 349439,
      "id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
      "name": "local-rvf-store",
      "totalVectors": 1754
    }
  ],
  "count": 1
}
```

#### seed.rvf.kernel.list

Input schema:

```json
{
  "properties": {
    "containerId": {
      "type": "string"
    }
  },
  "type": "object"
}
```

Result when called with `{}` (result):

```json
{
  "count": 1,
  "kernels": [
    {
      "containerId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
      "description": "Triggers compaction and boundary analysis.",
      "id": "optimize",
      "name": "Vector Optimization",
      "parameters": {
        "properties": {},
        "type": "object"
      }
    }
  ]
}
```

#### seed.rvf.kernel.call

Input schema:

```json
{
  "properties": {
    "args": {
      "type": "object"
    },
    "budget": {
      "properties": {
        "cpuMs": {
          "description": "CPU time budget in milliseconds",
          "maximum": 5000,
          "type": "integer"
        },
        "memBytes": {
          "description": "Memory budget in bytes",
          "maximum": 67108864,
          "type": "integer"
        }
      },
      "required": [
        "cpuMs",
        "memBytes"
      ],
      "type": "object"
    },
    "inputResources": {
      "description": "URIs of input resources",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "kernelId": {
      "type": "string"
    },
    "outputAsResources": {
      "default": true,
      "type": "boolean"
    }
  },
  "required": [
    "kernelId",
    "args",
    "budget"
  ],
  "type": "object"
}
```

#### seed.rvf.explore

Input schema:

```json
{
  "properties": {
    "aspect": {
      "enum": [
        "store",
        "encryption",
        "hybrid",
        "compute",
        "witness",
        "patterns",
        "temporal_graph",
        "boundary",
        "knn",
        "lsh_attention"
      ],
      "type": "string"
    }
  },
  "required": [
    "aspect"
  ],
  "type": "object"
}
```

#### seed.rvf.inspect

Input schema:

```json
{
  "properties": {
    "entryId": {
      "description": "RVF entry identifier",
      "type": "string"
    },
    "section": {
      "default": "all",
      "enum": [
        "header",
        "witness",
        "metadata",
        "all"
      ],
      "type": "string"
    }
  },
  "required": [
    "entryId"
  ],
  "type": "object"
}
```

#### seed.rvf.query

Input schema:

```json
{
  "properties": {
    "k": {
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
    },
    "vector": {
      "items": {
        "type": "number"
      },
      "type": "array"
    }
  },
  "required": [
    "vector"
  ],
  "type": "object"
}
```

### seed.store.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.store.status` | paired | yes | no | FD | `GET /api/v1/store/status` | Store stats: count, dimensions, disk |
| `seed.store.ingest` | privileged | no | no | F | `POST /api/v1/store/ingest` | Raw vector ingest |
| `seed.store.delete` | privileged | no | yes | F | `POST /api/v1/store/delete` | Delete vectors by ID or filter |
| `seed.store.query` | paired | yes | no | F | `POST /api/v1/store/query` | Direct vector query (no witness tracking) |
| `seed.store.compact` | privileged | no | no | F | `POST /api/v1/store/compact` | Trigger compaction |
| `seed.store.deleted` | paired | yes | no | F | `GET /api/v1/store/deleted` | List tombstoned entries |
| `seed.store.graph_stats` | paired | yes | no | F | `GET /api/v1/store/graph/stats` | Graph structure statistics |
| `seed.store.sync_pull` | paired | yes | no | F | `GET /api/v1/store/sync` | Pull sync state |
| `seed.store.sync_push` | privileged | no | no | F | `POST /api/v1/store/sync` | Push sync data |
| `seed.store.import` | privileged | no | no | F | `POST /api/v1/store/import` | Import from CSV/JSON/JSONL |
| `seed.store.export` | paired | yes | no | F | `POST /api/v1/store/export` | Export to CSV/JSON/JSONL |
| `seed.store.import_formats` | paired | yes | no | F | `GET /api/v1/store/import/formats` | List supported import formats |

#### seed.store.status

Result when called with `{}` (result):

```json
{
  "deletedVectors": 0,
  "dimension": 8,
  "epoch": 3665,
  "fileSizeBytes": 349439,
  "totalVectors": 1754,
  "witnessChainLength": 1755
}
```

#### seed.store.ingest

Input schema:

```json
{
  "properties": {
    "collection": {
      "type": "string"
    },
    "dedup": {
      "type": "boolean"
    },
    "embedding": {
      "items": {
        "type": "number"
      },
      "type": "array"
    },
    "id": {
      "type": "integer"
    },
    "metadata": {
      "type": "object"
    }
  },
  "required": [
    "embedding"
  ],
  "type": "object"
}
```

#### seed.store.delete

Input schema:

```json
{
  "properties": {
    "filter": {
      "type": "object"
    },
    "ids": {
      "items": {
        "type": "integer"
      },
      "type": "array"
    }
  },
  "type": "object"
}
```

#### seed.store.query

Input schema:

```json
{
  "properties": {
    "collection": {
      "type": "string"
    },
    "k": {
      "maximum": 100,
      "minimum": 1,
      "type": "integer"
    },
    "query": {
      "items": {
        "type": "number"
      },
      "type": "array"
    }
  },
  "required": [
    "query",
    "k"
  ],
  "type": "object"
}
```

#### seed.store.graph_stats

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "endpoint": "GET /api/v1/store/graph/stats",
  "note": "Tool 'seed.store.graph_stats' maps to GET /api/v1/store/graph/stats -- HTTP proxy bridge in progress",
  "status": "proxy_pending",
  "tool": "seed.store.graph_stats"
}
```

#### seed.store.sync_pull

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "endpoint": "GET /api/v1/store/sync",
  "note": "Tool 'seed.store.sync_pull' maps to GET /api/v1/store/sync -- HTTP proxy bridge in progress",
  "status": "proxy_pending",
  "tool": "seed.store.sync_pull"
}
```

#### seed.store.sync_push

Input schema:

```json
{
  "properties": {
    "data": {
      "type": "object"
    }
  },
  "required": [
    "data"
  ],
  "type": "object"
}
```

#### seed.store.import

Input schema:

```json
{
  "properties": {
    "collection": {
      "type": "string"
    },
    "data": {
      "description": "Inline data or URI",
      "type": "string"
    },
    "format": {
      "enum": [
        "csv",
        "json",
        "jsonl"
      ],
      "type": "string"
    }
  },
  "required": [
    "format",
    "data"
  ],
  "type": "object"
}
```

#### seed.store.export

Input schema:

```json
{
  "properties": {
    "collection": {
      "type": "string"
    },
    "format": {
      "enum": [
        "csv",
        "json",
        "jsonl"
      ],
      "type": "string"
    }
  },
  "required": [
    "format"
  ],
  "type": "object"
}
```

### seed.sensor.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.sensor.list` | paired | yes | no | FD | `GET /api/v1/sensor/list` | List connected sensors |
| `seed.sensor.gpio_pins` | paired | yes | no | F | `GET /api/v1/sensor/gpio/pins` | GPIO pin map |
| `seed.sensor.gpio_read` | privileged | yes | no | F |  | Read GPIO pin (policy allowlist enforced) |
| `seed.sensor.gpio_write` | dangerous | no | yes | F |  | Write GPIO pin (allowlist + grant + confirm) |
| `seed.sensor.stream` | paired | yes | no | F | `GET /api/v1/sensor/stream` | Live sensor data stream |
| `seed.sensor.store_status` | paired | yes | no | F | `GET /api/v1/sensor/store/status` | Sensor store status |
| `seed.sensor.embedding_latest` | paired | yes | no | F | `GET /api/v1/sensor/embedding/latest` | Latest sensor embedding |
| `seed.sensor.embedding_config_get` | paired | yes | no | F | `GET /api/v1/sensor/embedding/config` | Embedding config |
| `seed.sensor.embedding_config_set` | privileged | no | no | F | `PUT /api/v1/sensor/embedding/config` | Update embedding config |
| `seed.sensor.drift_status` | paired | yes | no | F | `GET /api/v1/sensor/drift/status` | Drift detection status |
| `seed.sensor.drift_history` | paired | yes | no | F | `GET /api/v1/sensor/drift/history` | Drift history |
| `seed.sensor.actuators` | paired | yes | no | F | `GET /api/v1/sensor/actuators` | List actuators |
| `seed.sensor.reflex_rules_get` | paired | yes | no | F | `GET /api/v1/sensor/reflex/rules` | Reflex rules |
| `seed.sensor.reflex_rules_set` | privileged | no | no | F | `PUT /api/v1/sensor/reflex/rules` | Update reflex rules |
| `seed.sensor.coprocessor_status` | paired | yes | no | F | `GET /api/v1/sensor/coprocessor/status` | Coprocessor status |
| `seed.sensor.coprocessor_latest` | paired | yes | no | F | `GET /api/v1/sensor/coprocessor/latest` | Latest coprocessor output |
| `seed.sensor.config` | paired | yes | no | F | `GET /api/v1/sensor/config` | Sensor subsystem config |
| `seed.sensor.snapshot` | paired | yes | no | FDM | `GET /api/v1/sensor/stream` | Get the most recent sensor frame (mirrors GET /api/v1/sensor/stream) |

#### seed.sensor.list

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.list' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.list"
}
```

#### seed.sensor.gpio_pins

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.gpio_pins' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.gpio_pins"
}
```

#### seed.sensor.gpio_read

Input schema:

```json
{
  "properties": {
    "mode": {
      "enum": [
        "digital",
        "analog"
      ],
      "type": "string"
    },
    "pin": {
      "description": "GPIO pin number (must be in allowlist)",
      "type": "integer"
    },
    "sampleMs": {
      "description": "Sampling duration in ms",
      "type": "integer"
    }
  },
  "required": [
    "pin",
    "mode"
  ],
  "type": "object"
}
```

#### seed.sensor.gpio_write

Input schema:

```json
{
  "properties": {
    "mode": {
      "enum": [
        "digital",
        "pwm"
      ],
      "type": "string"
    },
    "pin": {
      "type": "integer"
    },
    "pwmHz": {
      "description": "PWM frequency (required for pwm mode)",
      "type": "integer"
    },
    "value": {
      "type": "number"
    }
  },
  "required": [
    "pin",
    "mode",
    "value"
  ],
  "type": "object"
}
```

#### seed.sensor.stream

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.stream' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.stream"
}
```

#### seed.sensor.store_status

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.store_status' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.store_status"
}
```

#### seed.sensor.embedding_latest

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.embedding_latest' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.embedding_latest"
}
```

#### seed.sensor.embedding_config_get

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.embedding_config_get' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.embedding_config_get"
}
```

#### seed.sensor.embedding_config_set

Input schema:

```json
{
  "properties": {
    "config": {
      "type": "object"
    }
  },
  "required": [
    "config"
  ],
  "type": "object"
}
```

#### seed.sensor.drift_status

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.drift_status' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.drift_status"
}
```

#### seed.sensor.drift_history

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.drift_history' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.drift_history"
}
```

#### seed.sensor.actuators

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.actuators' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.actuators"
}
```

#### seed.sensor.reflex_rules_get

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.reflex_rules_get' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.reflex_rules_get"
}
```

#### seed.sensor.reflex_rules_set

Input schema:

```json
{
  "properties": {
    "rules": {
      "items": {
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "rules"
  ],
  "type": "object"
}
```

#### seed.sensor.coprocessor_status

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.coprocessor_status' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.coprocessor_status"
}
```

#### seed.sensor.coprocessor_latest

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.sensor.coprocessor_latest' -- subsystem 'sensor' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "sensor",
  "tool": "seed.sensor.coprocessor_latest"
}
```

#### seed.sensor.config

Result when called with `{}` (result):

```json
{
  "actuators": {
    "pwm": [
      {
        "channel": 0,
        "default_duty": 0.0,
        "frequency_hz": 1000,
        "name": "indicator-brightness"
      }
    ],
    "relays": [
      {
        "active_high": true,
        "default_state": false,
        "name": "fragility-cutoff",
        "pin": 17
      },
      {
        "active_high": true,
        "default_state": false,
        "name": "alarm",
        "pin": 27
      }
    ]
  },
  "anti_spoofing": {
    "action": "warn",
    "enabled": true,
    "min_entropy_bits": 0.5,
    "streak_threshold": 3
  },
  "coprocessor": {
    "baud_rate": 115200,
    "device": "/dev/ttyACM0",
    "enabled": false,
    "expected_channels": 0
  },
  "enabled": true,
  "features": {
    "basic": true,
    "cross_channel": false,
    "spectral": false,
    "temporal": true
  },
  "gpio_sensors": [
    {
      "debounce_ms": 50,
      "edge": "both",
      "invert": false,
      "name": "reed-switch",
      "pin": 5
    },
    {
      "debounce_ms": 200,
      "edge": "rising",
      "invert": false,
      "name": "pir-motion",
      "pin": 6
    },
    {
      "debounce_ms": 10,
      "edge": "both",
      "invert": false,
      "name
... (shortened)
```

#### seed.sensor.snapshot

Result when called with `{}` (result):

```json
{
  "healthy": true,
  "sample_count": 6,
  "sample_rate_hz": 10,
  "samples": [
    {
      "channel": "ch0",
      "normalized": 0.6743800044059753,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2322629298,
      "value": 0.6743800044059753
    },
    {
      "channel": "ch1",
      "normalized": 0.062284816056489944,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2322629298,
      "value": 0.062284816056489944
    },
    {
      "channel": "ch2",
      "normalized": 0.8479098081588745,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2322629298,
      "value": 0.8479098081588745
    },
    {
      "channel": "ch3",
      "normalized": -0.8269124031066895,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2322629298,
      "value": -0.8269124031066895
    },
    {
      "channel": "ch4",
      "normalized": -0.5698790550231934,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2322629298,
      "value": -0.5698790550
... (shortened)
```

### seed.thermal.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.thermal.state` | paired | yes | no | F | `GET /api/v1/thermal/state` | CPU temp, throttle status, thermal zone |
| `seed.thermal.governor` | paired | yes | no | F | `GET /api/v1/thermal/governor` | CPU frequency governor |
| `seed.thermal.telemetry` | paired | yes | no | F | `GET /api/v1/thermal/telemetry` | Historical thermal telemetry |
| `seed.thermal.silicon_profile` | paired | yes | no | F | `GET /api/v1/thermal/silicon-profile` | Silicon characterization |
| `seed.thermal.characterize` | privileged | no | no | F | `POST /api/v1/thermal/characterize` | Run characterization |
| `seed.thermal.accuracy` | paired | yes | no | F | `GET /api/v1/thermal/accuracy` | Thermal model accuracy |
| `seed.thermal.dvfs_profile` | paired | yes | no | F | `GET /api/v1/thermal/dvfs-profile` | DVFS frequency/voltage profile |
| `seed.thermal.turbo` | paired | yes | no | F | `GET /api/v1/thermal/turbo` | Turbo boost state |
| `seed.thermal.boost` | privileged | no | no | F | `POST /api/v1/thermal/boost` | Trigger turbo boost |
| `seed.thermal.coherence` | paired | yes | no | F | `GET /api/v1/thermal/coherence` | Thermal-compute coherence |
| `seed.thermal.config_get` | paired | yes | no | F | `GET /api/v1/thermal/config` | Thermal config |
| `seed.thermal.config_set` | privileged | no | no | F | `PUT /api/v1/thermal/config` | Update thermal config |
| `seed.thermal.stats` | paired | yes | no | F | `GET /api/v1/thermal/stats` | Thermal statistics |

#### seed.thermal.state

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.state' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.state"
    }
  },
  "id": 9
}
```

#### seed.thermal.governor

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.governor' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.governor"
    }
  },
  "id": 9
}
```

#### seed.thermal.telemetry

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.telemetry' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.telemetry"
    }
  },
  "id": 9
}
```

#### seed.thermal.silicon_profile

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.silicon_profile' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.silicon_profile"
    }
  },
  "id": 9
}
```

#### seed.thermal.accuracy

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.accuracy' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.accuracy"
    }
  },
  "id": 9
}
```

#### seed.thermal.dvfs_profile

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.dvfs_profile' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.dvfs_profile"
    }
  },
  "id": 9
}
```

#### seed.thermal.turbo

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.turbo' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.turbo"
    }
  },
  "id": 9
}
```

#### seed.thermal.coherence

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.coherence' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.coherence"
    }
  },
  "id": 9
}
```

#### seed.thermal.config_get

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.config_get' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.config_get"
    }
  },
  "id": 9
}
```

#### seed.thermal.config_set

Input schema:

```json
{
  "properties": {
    "config": {
      "type": "object"
    }
  },
  "required": [
    "config"
  ],
  "type": "object"
}
```

#### seed.thermal.stats

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.thermal.stats' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.thermal.stats"
    }
  },
  "id": 9
}
```

### seed.coherence.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.coherence.profile` | paired | yes | no | FD | `GET /api/v1/coherence/profile` | Current coherence profile |
| `seed.coherence.history` | paired | yes | no | F | `GET /api/v1/coherence/profile/history` | Profile history |
| `seed.coherence.phases` | paired | yes | no | F | `GET /api/v1/coherence/phases` | Active phases |
| `seed.coherence.orphans` | paired | yes | no | F | `GET /api/v1/coherence/orphans` | Orphaned temporal nodes |
| `seed.coherence.config` | privileged | no | no | F | `PUT /api/v1/coherence/config` | Update coherence config |

#### seed.coherence.profile

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.coherence.profile' -- subsystem 'temporal' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "temporal",
  "tool": "seed.coherence.profile"
}
```

#### seed.coherence.history

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.coherence.history' -- subsystem 'temporal' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "temporal",
  "tool": "seed.coherence.history"
}
```

#### seed.coherence.phases

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.coherence.phases' -- subsystem 'temporal' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "temporal",
  "tool": "seed.coherence.phases"
}
```

#### seed.coherence.orphans

Result when called with `{}` (placeholder (not implemented over MCP yet)):

```json
{
  "note": "Tool 'seed.coherence.orphans' -- subsystem 'temporal' available, handler bridge in progress",
  "status": "proxy_pending",
  "subsystem": "temporal",
  "tool": "seed.coherence.orphans"
}
```

#### seed.coherence.config

Input schema:

```json
{
  "properties": {
    "config": {
      "type": "object"
    }
  },
  "required": [
    "config"
  ],
  "type": "object"
}
```

### seed.cognitive.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.cognitive.status` | paired | yes | no | F | `GET /api/v1/cognitive/status` | Cognitive engine status |
| `seed.cognitive.snapshot` | paired | yes | no | F | `GET /api/v1/cognitive/snapshot` | Current cognitive snapshot |
| `seed.cognitive.witness` | paired | yes | no | F | `GET /api/v1/cognitive/witness` | Cognitive witness entry |
| `seed.cognitive.witness_chain` | paired | yes | no | F | `GET /api/v1/cognitive/witness/chain` | Full cognitive witness chain |
| `seed.cognitive.tick` | privileged | no | no | F | `POST /api/v1/cognitive/tick` | Trigger cognitive tick |
| `seed.cognitive.config_get` | paired | yes | no | F | `GET /api/v1/cognitive/config` | Cognitive config |
| `seed.cognitive.config_set` | privileged | no | no | F | `PUT /api/v1/cognitive/config` | Update cognitive config |

#### seed.cognitive.status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.cognitive.status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.cognitive.status"
    }
  },
  "id": 9
}
```

#### seed.cognitive.snapshot

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.cognitive.snapshot' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.cognitive.snapshot"
    }
  },
  "id": 9
}
```

#### seed.cognitive.witness_chain

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.cognitive.witness_chain' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.cognitive.witness_chain"
    }
  },
  "id": 9
}
```

#### seed.cognitive.config_get

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.cognitive.config_get' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.cognitive.config_get"
    }
  },
  "id": 9
}
```

#### seed.cognitive.config_set

Input schema:

```json
{
  "properties": {
    "config": {
      "type": "object"
    }
  },
  "required": [
    "config"
  ],
  "type": "object"
}
```

### seed.pair.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.pair.status` | paired | yes | no | F | `GET /api/v1/pair/status` | Pairing state, window status |
| `seed.pair.clients` | paired | yes | no | F | `GET /api/v1/pair/clients` | List paired clients |
| `seed.pair.initiate` | dangerous | no | no | F | `POST /api/v1/pair` | Begin pairing handshake |
| `seed.pair.window` | dangerous | no | no | F | `POST /api/v1/pair/window` | Open/close pairing window |

#### seed.pair.status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.pair.status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.pair.status"
    }
  },
  "id": 9
}
```

#### seed.pair.clients

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.pair.clients' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.pair.clients"
    }
  },
  "id": 9
}
```

#### seed.pair.initiate

Input schema:

```json
{
  "properties": {
    "clientName": {
      "type": "string"
    },
    "clientPublicKey": {
      "type": "string"
    }
  },
  "required": [
    "clientName"
  ],
  "type": "object"
}
```

#### seed.pair.window

Input schema:

```json
{
  "properties": {
    "action": {
      "enum": [
        "open",
        "close"
      ],
      "type": "string"
    },
    "durationSec": {
      "maximum": 300,
      "minimum": 10,
      "type": "integer"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

### seed.firmware.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.firmware.status` | paired | yes | no | F | `GET /api/v1/firmware/status` | Current firmware info |
| `seed.firmware.update` | dangerous | no | yes | F | `POST /api/v1/firmware/update` | Apply firmware update |
| `seed.firmware.upgrade_status` | paired | yes | no | F | `GET /api/v1/upgrade/status` | Upgrade check status |
| `seed.firmware.upgrade_check` | paired | yes | no | F | `GET /api/v1/upgrade/check` | Check for available updates |
| `seed.firmware.upgrade_apply` | dangerous | no | yes | F | `POST /api/v1/upgrade/apply` | Apply upgrade |
| `seed.firmware.boot_measurements` | paired | yes | no | F | `GET /api/v1/boot/measurements` | Measured boot chain |

#### seed.firmware.status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.firmware.status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.firmware.status"
    }
  },
  "id": 9
}
```

#### seed.firmware.update

Input schema:

```json
{
  "properties": {
    "sha256": {
      "type": "string"
    },
    "signature": {
      "type": "string"
    },
    "url": {
      "type": "string"
    },
    "version": {
      "type": "string"
    }
  },
  "required": [
    "version",
    "sha256",
    "signature"
  ],
  "type": "object"
}
```

#### seed.firmware.upgrade_status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.firmware.upgrade_status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.firmware.upgrade_status"
    }
  },
  "id": 9
}
```

#### seed.firmware.upgrade_apply

Input schema:

```json
{
  "properties": {
    "version": {
      "type": "string"
    }
  },
  "required": [
    "version"
  ],
  "type": "object"
}
```

#### seed.firmware.boot_measurements

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.firmware.boot_measurements' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.firmware.boot_measurements"
    }
  },
  "id": 9
}
```

### seed.wifi.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.wifi.status` | paired | yes | no | F | `GET /api/v1/wifi/status` | WiFi connection status |
| `seed.wifi.scan` | privileged | yes | no | F | `GET /api/v1/wifi/scan` | Scan for WiFi networks |
| `seed.wifi.connect` | dangerous | no | yes | F | `POST /api/v1/wifi/connect` | Connect to WiFi |

#### seed.wifi.status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.wifi.status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.wifi.status"
    }
  },
  "id": 9
}
```

#### seed.wifi.scan

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.wifi.scan' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.wifi.scan"
    }
  },
  "id": 9
}
```

#### seed.wifi.connect

Input schema:

```json
{
  "properties": {
    "password": {
      "type": "string"
    },
    "security": {
      "enum": [
        "wpa2",
        "wpa3",
        "open"
      ],
      "type": "string"
    },
    "ssid": {
      "type": "string"
    }
  },
  "required": [
    "ssid"
  ],
  "type": "object"
}
```

### seed.swarm.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.swarm.status` | paired | yes | no | FDM | `GET /api/v1/swarm/status` | Swarm mode status |
| `seed.swarm.peers.list` | paired | yes | no | FDM | `GET /api/v1/swarm/peers` | Connected swarm peers |
| `seed.swarm.peers.detail` | paired | yes | no | F | `GET /api/v1/peers` | Detailed peer list |
| `seed.swarm.peers.sync` | privileged | no | no | F | `POST /api/v1/peers/sync` | Sync with peer |
| `seed.swarm.sync_stats` | paired | yes | no | F | `GET /api/v1/sync/stats` | Sync statistics |

#### seed.swarm.status

Result when called with `{}` (result):

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "discoveryActive": false,
  "epoch": 3665,
  "peerCount": 0,
  "totalVectors": 1754,
  "uptimeSecs": 2322
}
```

#### seed.swarm.peers.list

Input schema:

```json
{
  "properties": {
    "cursor": {
      "type": "string"
    }
  },
  "type": "object"
}
```

Result when called with `{}` (result):

```json
{
  "count": 0,
  "peers": []
}
```

#### seed.swarm.peers.detail

Result when called with `{}` (result):

```json
{
  "count": 0,
  "peers": []
}
```

#### seed.swarm.peers.sync

Input schema:

```json
{
  "properties": {
    "peerId": {
      "type": "string"
    }
  },
  "required": [
    "peerId"
  ],
  "type": "object"
}
```

#### seed.swarm.sync_stats

Result when called with `{}` (result):

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "syncEnabled": true
}
```

### seed.optimize.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.optimize.status` | paired | yes | no | F | `GET /api/v1/optimize/status` | Optimizer status |
| `seed.optimize.trigger` | privileged | no | no | F | `POST /api/v1/optimize/trigger` | Trigger optimization |
| `seed.optimize.metrics` | paired | yes | no | F | `GET /api/v1/optimize/metrics` | Optimization metrics |

#### seed.optimize.status

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.optimize.status' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.optimize.status"
    }
  },
  "id": 9
}
```

#### seed.optimize.metrics

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.optimize.metrics' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.optimize.metrics"
    }
  },
  "id": 9
}
```

### seed.boundary.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.boundary.get` | paired | yes | no | F | `GET /api/v1/boundary` | Current boundary state |
| `seed.boundary.recompute` | privileged | no | no | F | `POST /api/v1/boundary/recompute` | Trigger recompute |

#### seed.boundary.get

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.boundary.get' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.boundary.get"
    }
  },
  "id": 9
}
```

### seed.delta.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.delta.stream` | paired | yes | no | F | `GET /api/v1/delta/stream` | Delta event stream |
| `seed.delta.history` | paired | yes | no | F | `GET /api/v1/delta/history` | Delta history |
| `seed.delta.sync_pull` | paired | yes | no | F | `GET /api/v1/sync/delta` | Pull delta sync |
| `seed.delta.sync_push` | privileged | no | no | F | `POST /api/v1/sync/delta` | Push delta sync |

#### seed.delta.stream

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.delta.stream' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.delta.stream"
    }
  },
  "id": 9
}
```

#### seed.delta.history

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.delta.history' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.delta.history"
    }
  },
  "id": 9
}
```

#### seed.delta.sync_pull

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.delta.sync_pull' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.delta.sync_pull"
    }
  },
  "id": 9
}
```

#### seed.delta.sync_push

Input schema:

```json
{
  "properties": {
    "data": {
      "type": "object"
    }
  },
  "required": [
    "data"
  ],
  "type": "object"
}
```

### seed.delivery.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.delivery.image` | paired | yes | no | F | `GET /api/v1/delivery/image` | Get delivery image |

#### seed.delivery.image

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.delivery.image' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.delivery.image"
    }
  },
  "id": 9
}
```

### seed.admin.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.admin.build_key_provision` | dangerous | no | yes | F | `POST /api/v1/security/build-key` | Provision build key |
| `seed.admin.profiles_list` | paired | yes | no | F | `GET /api/v1/profiles` | List user profiles |
| `seed.admin.profiles_create` | privileged | no | no | F | `POST /api/v1/profiles` | Create user profile |
| `seed.admin.demo_coherence` | paired | yes | no | F | `GET /api/v1/demo/coherence` | Demo coherence data |
| `seed.admin.demo_ingest` | privileged | no | no | F | `POST /api/v1/demo/ingest-sample` | Ingest sample data |

#### seed.admin.build_key_provision

Input schema:

```json
{
  "properties": {
    "key": {
      "description": "Build key material",
      "type": "string"
    }
  },
  "required": [
    "key"
  ],
  "type": "object"
}
```

#### seed.admin.profiles_list

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.admin.profiles_list' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.admin.profiles_list"
    }
  },
  "id": 9
}
```

#### seed.admin.profiles_create

Input schema:

```json
{
  "properties": {
    "name": {
      "type": "string"
    },
    "role": {
      "enum": [
        "viewer",
        "operator",
        "admin"
      ],
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

#### seed.admin.demo_coherence

Result when called with `{}` (refused by policy):

```json
{
  "jsonrpc": "2.0",
  "error": {
    "code": -32001,
    "message": "Tool denied by policy",
    "data": {
      "policyHash": "949e14c6077494766663fd75e0c512fbdc7d8841c5deea508e7e514cef587ec5",
      "reason": "Tool 'seed.admin.demo_coherence' requires a scope that is not granted. Use seed.policy.get to inspect permissions.",
      "tool": "seed.admin.demo_coherence"
    }
  },
  "id": 9
}
```

### seed.cogs.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.cogs.list` | public | yes | no | FDM | `GET /api/v1/apps` | List installed cogs with running state and PID (mirrors GET /api/v1/apps) |
| `seed.cogs.available` | public | yes | no | FDM | `GET /api/v1/apps/available` | Browse the cloud cog registry (mirrors GET /api/v1/apps/available) |
| `seed.cogs.install` | paired | no | no | FDM | `POST /api/v1/apps/install` | Download and install a cog from the cloud registry (mirrors POST /api/v1/apps/install) |
| `seed.cogs.start` | paired | no | no | FDM | `POST /api/v1/apps/{id}/start` | Start an installed cog (mirrors POST /api/v1/apps/{id}/start) |
| `seed.cogs.stop` | paired | yes | no | FDM | `POST /api/v1/apps/{id}/stop` | Stop a running cog (mirrors POST /api/v1/apps/{id}/stop) |
| `seed.cogs.logs` | paired | yes | no | FDM | `GET /api/v1/apps/{id}/logs` | Get recent stdout/stderr lines (mirrors GET /api/v1/apps/{id}/logs) |
| `seed.cogs.config_get` | paired | yes | no | FDM | `GET /api/v1/apps/{id}/config` | Read a cog's effective configuration values (mirrors GET /api/v1/apps/{id}/config) |
| `seed.cogs.config_set` | paired | no | no | FDM | `PUT /api/v1/apps/{id}/config` | Write configuration values for a cog (mirrors PUT /api/v1/apps/{id}/config) |
| `seed.cogs.uninstall` | paired | no | yes | FDM | `DELETE /api/v1/apps/{id}` | Remove an installed cog (mirrors DELETE /api/v1/apps/{id}) |
| `seed.cogs.console` | paired | no | no | FDM | `POST /api/v1/apps/{id}/console` | Run an allowed_commands entry on a cog (mirrors POST /api/v1/apps/{id}/console) |

#### seed.cogs.list

Result when called with `{}` (result):

```json
{
  "count": 0,
  "installed": []
}
```

#### seed.cogs.available

Result when called with `{}` (result):

```json
{
  "error": "could not fetch registry"
}
```

#### seed.cogs.install

Input schema:

```json
{
  "properties": {
    "id": {
      "description": "Cog id (e.g. \"presence\")",
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.start

Input schema:

```json
{
  "properties": {
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.stop

Input schema:

```json
{
  "properties": {
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.logs

Input schema:

```json
{
  "properties": {
    "id": {
      "type": "string"
    },
    "lines": {
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.config_get

Input schema:

```json
{
  "properties": {
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.config_set

Input schema:

```json
{
  "properties": {
    "config": {
      "type": "object"
    },
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id",
    "config"
  ],
  "type": "object"
}
```

#### seed.cogs.uninstall

Input schema:

```json
{
  "properties": {
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

#### seed.cogs.console

Input schema:

```json
{
  "properties": {
    "command": {
      "type": "string"
    },
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id",
    "command"
  ],
  "type": "object"
}
```

### seed.framework.*

| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |
|---|---|---|---|---|---|---|
| `seed.framework.identity` | public | yes | no | FDM | `GET /api/v1/identity` | Seed identity card: device UUID, public key, paired status (mirrors GET /api/v1/identity) |
| `seed.framework.firmware_status` | public | yes | no | FDM | `GET /api/v1/firmware/status` | Current firmware version + OTA channel (mirrors GET /api/v1/firmware/status) |
| `seed.framework.mesh_status` | public | yes | no | FDM | `GET /api/v1/network/mesh/status` | Mesh overlay status: peers, encryption, auto-mesh (mirrors GET /api/v1/network/mesh/status) |
| `seed.framework.esp32_flash_url` | public | yes | no | FDM |  | Cognitum-branded ESP32 firmware download URL (constant; ADR-092 Phase 1) |

#### seed.framework.identity

Result when called with `{}` (result):

```json
{
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "dimension": 8,
  "epoch": 3665,
  "firmware_version": "0.22.5",
  "public_key": "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAkuJmIsZOHg9rUdntYTuSeM8K+LAw5DY6hQ2B0mLxAPU=\n-----END PUBLIC KEY-----"
}
```

#### seed.framework.firmware_status

Result when called with `{}` (result):

```json
{
  "active_slot": "a",
  "boot_cfg_format": "json",
  "boot_cfg_present": true,
  "boot_count": 0,
  "dm_verity": false,
  "dm_verity_configured": false,
  "firmware_version": "0.22.5",
  "inactive_slot": "b",
  "last_good_slot": "a",
  "max_boot_attempts": 3,
  "rollback_pending": false,
  "slot_a_device": "/dev/mmcblk0p2",
  "slot_a_exists": true,
  "slot_a_hash": "",
  "slot_a_verity_root": "",
  "slot_b_device": "/dev/mmcblk0p3",
  "slot_b_exists": false,
  "slot_b_hash": "",
  "slot_b_verity_root": "",
  "squashfs_ota": false
}
```

#### seed.framework.mesh_status

Result when called with `{}` (result):

```json
{
  "ap_active": false,
  "auto_mesh": false,
  "connected_to_seed": false,
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "has_mesh_password": false,
  "peer_count": 0,
  "peers": []
}
```

#### seed.framework.esp32_flash_url

Result when called with `{}` (result):

```json
{
  "latest": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/cognitum-esp32s3-latest.bin",
  "sha256_url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin.sha256",
  "url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin",
  "version": "0.6.3"
}
```

## Resources

| URI | Name | Description |
|---|---|---|
| `cognitum://registry` | Cog Registry | Live 88-cog catalog from cloud (mirrors /api/v1/apps/available). |
| `cognitum://identity` | Seed Identity | Device UUID, public key, paired status, firmware version. |
| `cognitum://sensor/stream/snapshot` | Sensor Snapshot | Most recent sensor frame from cog-sensor-sources. |
| `cognitum://rvf/witness/head` | Witness Chain Head | Current witness chain head + length. |
| `cognitum://firmware/esp32/latest` | ESP32 Firmware | Cognitum-branded ESP32 firmware metadata + URL. |
| `seed://7935e77c-d7dc-4a68-8dad-60cc8eae4682/status` | Device Status | Real-time device status and metrics. |
| `rvf://7935e77c-d7dc-4a68-8dad-60cc8eae4682/store` | RVF Vector Store | Vector store: epoch, vectors, dimension. |
| `witness://7935e77c-d7dc-4a68-8dad-60cc8eae4682/chain` | Witness Chain | Tamper-evident witness chain head and depth. |
| `telemetry://7935e77c-d7dc-4a68-8dad-60cc8eae4682/thermal` | Thermal Telemetry | Thermal governor state and temperature. |

Templates:

| URI template | Name | Description |
|---|---|---|
| `seed://{deviceId}/status` | Device Status | Status by device ID. |
| `rvf://{deviceId}/store` | RVF Store | Vector store by device ID. |
| `witness://{deviceId}/chain` | Witness Chain | Witness chain by device ID. |

Contents returned by `resources/read`:

`cognitum://firmware/esp32/latest`

```json
{
  "latest": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/cognitum-esp32s3-latest.bin",
  "sha256_url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin.sha256",
  "upstream": "ruvnet/RuView v0.6.3-esp32 (mirrored — SPI cache crash fix)",
  "url": "https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin",
  "version": "0.6.3"
}
```

`cognitum://identity`

```json
{
  "device_id": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "dimension": 8,
  "epoch": 3651,
  "firmware_version": "0.22.5",
  "public_key": "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAkuJmIsZOHg9rUdntYTuSeM8K+LAw5DY6hQ2B0mLxAPU=\n-----END PUBLIC KEY-----"
}
```

`cognitum://registry`

```json
{
  "error": "could not fetch registry"
}
```

`cognitum://rvf/witness/head`

```json
{
  "depth": 1765,
  "epoch": 3651,
  "headHash": "e33522518d57f0ec5498a6b2a4c654982ec8cb18a5374123579092a83693d80d"
}
```

`cognitum://sensor/stream/snapshot`

```json
{
  "healthy": true,
  "sample_count": 6,
  "sample_rate_hz": 10,
  "samples": [
    {
      "channel": "ch0",
      "normalized": -0.8158321380615234,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": -0.8158321380615234
    },
    {
      "channel": "ch1",
      "normalized": 0.008588474243879318,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": 0.008588474243879318
    },
    {
      "channel": "ch2",
      "normalized": 0.8080319166183472,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": 0.8080319166183472
    },
    {
      "channel": "ch3",
      "normalized": -0.9743698239326476,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": -0.9743698239326476
    },
    {
      "channel": "ch4",
      "normalized": -0.5604523420333862,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": -0.5604523420333862
    },
    {
      "channel": "ch5",
      "normalized": -0.4548797011375427,
      "quality": 0,
      "quality_label": "good",
      "sensor": "synthetic",
      "timestamp_us": 2152682216,
      "value": -0.4548797011375427
    }
  ],
  "total_channels": 10
}
```

`rvf://7935e77c-d7dc-4a68-8dad-60cc8eae4682/store`

```json
{
  "deletedVectors": 0,
  "dimension": 8,
  "epoch": 3651,
  "fileSizeBytes": 350572,
  "totalVectors": 1753
}
```

`seed://7935e77c-d7dc-4a68-8dad-60cc8eae4682/status`

```json
{
  "deviceId": "7935e77c-d7dc-4a68-8dad-60cc8eae4682",
  "epoch": 3651,
  "paired": true,
  "totalVectors": 1753,
  "uptimeSecs": 2152
}
```

`telemetry://7935e77c-d7dc-4a68-8dad-60cc8eae4682/thermal`

```json
{
  "available": true,
  "note": "Use seed.status.get for thermal data."
}
```

`witness://7935e77c-d7dc-4a68-8dad-60cc8eae4682/chain`

```json
{
  "depth": 1765,
  "epoch": 3651,
  "headHash": "e33522518d57f0ec5498a6b2a4c654982ec8cb18a5374123579092a83693d80d"
}
```

## Prompts

| Prompt | Arguments | Description |
|---|---|---|
| `seed_diagnose` | none | Diagnose seed health: status, witness, thermal, store. |
| `seed_safe_gpio_setup` | `pin` (required): GPIO pin number, `direction` (required): Pin direction: in or out | Guide for safely configuring GPIO pins. |
| `seed_run_kernel` | `kernelId`: Kernel ID (default: optimize) | Run an RVF optimization kernel with safety checks. |

Text each prompt expands to (`prompts/get`):

- **seed_diagnose**: Diagnose this Cognitum seed: 1) status+uptime, 2) witness chain (verify=true), 3) store health, 4) thermal state. Report anomalies.
- **seed_run_kernel**: Run 'optimize' kernel: check status, verify paired+non-empty, invoke kernel.call, monitor task, interpret results.
- **seed_safe_gpio_setup**: Configure GPIO pin 6 as 'in' on Pi Zero 2 W. Check allowlist, reserved pins, pullup/pulldown, current limits. Verify with seed.gpio.read.

## Built-in tutorials (`seed.guide.tutorials`)

The device ships step-by-step tool sequences for ten workflows. There is none for presence, cogs, WiFi, mesh or ESP32.

### Workflow: cognitive

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.cognitive.status` | `{}` | Cognitive engine status (enabled/disabled, tick count) | Check if the cognitive container feature is enabled |
| 2 | `seed.cognitive.snapshot` | `{}` | Current cognitive state snapshot | View the current cognitive model state |
| 3 | `seed.cognitive.witness` | `{}` | Latest cognitive witness entry | See the most recent cognitive event in the witness chain |
| 4 | `seed.cognitive.tick` | `{}` | Tick executed, new witness entry | PRIVILEGED: trigger a cognitive processing tick manually |
| 5 | `seed.cognitive.witness_chain` | `{}` | Full cognitive witness chain | Review the complete history of cognitive events |

### Workflow: gpio

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.device.security` | `{}` | Security status including GPIO allowlist | Verify which GPIO pins are in the policy allowlist |
| 2 | `seed.sensor.gpio_pins` | `{}` | Pin map with current states | See all available GPIO pins and their current configuration |
| 3 | `seed.sensor.gpio_read` | `{"mode": "digital", "pin": 17}` | Pin value (0 or 1) | PRIVILEGED: read a digital pin. Pin must be in allowlist. |
| 4 | `seed.sensor.gpio_write` | `{"mode": "digital", "pin": 17, "value": 1}` | Pin set confirmation | DANGEROUS: requires human confirmation. Write to a GPIO pin. |

### Workflow: ingest

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.store.status` | `{}` | Current store stats | Check current vector count and dimensions before ingesting |
| 2 | `seed.memory.upsert` | `{"collection": "my-data", "documentText": "Document content to embed", "metadata": {"source": "manual"}}` | Vector ID and witness entry | PRIVILEGED: requires policy grant. The device generates the embedding. |
| 3 | `seed.store.status` | `{}` | Updated vector count | Verify the new vector was added |
| 4 | `seed.memory.query` | `{"k": 1, "query": "Document content"}` | The just-ingested vector as top match | Verify the vector is searchable |

### Workflow: ota

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.firmware.status` | `{}` | Current firmware version, build hash | Check what version is currently running |
| 2 | `seed.firmware.upgrade_check` | `{}` | Available update info or 'up to date' | Query the OTA server for available updates |
| 3 | `seed.firmware.boot_measurements` | `{}` | Measured boot chain hashes | Verify boot integrity before applying update |
| 4 | `seed.firmware.update` | `{"version": "<version-from-step-2>"}` | Update applied, reboot pending | DANGEROUS: requires human confirmation. This replaces the agent binary. Only the binary is replaced; data, keys, and config are preserved. |
| 5 | `seed.firmware.upgrade_status` | `{}` | Update status (pending reboot or applied) | Check the result of the update |

### Workflow: pair

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.device.status` | `{}` | Device info with paired: false | Verify device is reachable and unpaired |
| 2 | `seed.pair.window` | `{"action": "open", "durationSecs": 120}` | Pairing window opened | DANGEROUS: requires human confirmation. Opens a 2-minute window for pairing. |
| 3 | `seed.pair.initiate` | `{"clientName": "my-assistant"}` | Bearer token returned | DANGEROUS: requires human confirmation. Save the returned token securely -- it will not be shown again. |
| 4 | `seed.device.identity` | `{}` | Device UUID, public key | Now accessible because you are paired. Verify device identity. |

### Workflow: query

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.store.status` | `{}` | Store stats with vector count > 0 | Verify the store has data to query |
| 2 | `seed.memory.query` | `{"includeSnippets": true, "includeWitness": true, "k": 5, "query": "your search text"}` | Array of matched vectors with similarity scores | Semantic search with witness tracking. Adjust k for more/fewer results. |
| 3 | `seed.witness.chain` | `{}` | Recent witness entries including query event | Verify the query was logged in the witness chain |

### Workflow: rvf

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.rvf.container.list` | `{}` | List of mounted RVF containers | See what RVF containers are loaded |
| 2 | `seed.rvf.kernel.list` | `{}` | Available compute kernels | See what operations can be performed on vectors |
| 3 | `seed.rvf.explore` | `{"aspect": "store"}` | Store architecture details | Learn about the flat Vec<f32> buffer, pre-computed norms, BinaryHeap k-NN |
| 4 | `seed.rvf.explore` | `{"aspect": "compute"}` | Kernel execution architecture | Learn about budget enforcement, NEON on ARM, watchdog |
| 5 | `seed.rvf.inspect` | `{"entryId": "<id>"}` | Binary header, witness link, metadata | Inspect a specific vector entry's RVF binary layout |

### Workflow: sensor

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.sensor.list` | `{}` | List of connected sensors with types | Discover which sensors are available |
| 2 | `seed.sensor.config` | `{}` | Sensor subsystem configuration | Check sampling rates, enabled sensors |
| 3 | `seed.sensor.embedding_latest` | `{}` | Latest sensor embedding vector | Get the most recent sensor data as an embedding |
| 4 | `seed.sensor.drift_status` | `{}` | Drift detection status | Check if sensor readings are drifting from calibration |

### Workflow: thermal

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.thermal.state` | `{}` | CPU temperature, throttle status | Check current thermal conditions |
| 2 | `seed.thermal.governor` | `{}` | Current CPU governor (ondemand/performance/powersave) | See the current frequency scaling policy |
| 3 | `seed.thermal.dvfs_profile` | `{}` | Frequency/voltage operating points | See available DVFS states |
| 4 | `seed.thermal.telemetry` | `{}` | Historical temperature time series | View temperature trends over time |
| 5 | `seed.thermal.coherence` | `{}` | Thermal-compute coherence score | Check how thermal conditions are affecting compute performance |

### Workflow: witness

| Step | Tool | Arguments | Expected result | Notes |
|---|---|---|---|---|
| 1 | `seed.witness.chain` | `{}` | Array of witness entries with hashes | Get the full chain or recent entries |
| 2 | `seed.witness.get` | `{"witnessId": "<id-from-step-1>"}` | Single witness entry with hash, prev_hash, data | Look up a specific entry by ID |
| 3 | `seed.witness.verify` | `{"witnessId": "<id-from-step-1>"}` | Verification result: valid/invalid with chain integrity | Cryptographically verify the entry's hash links |
| 4 | `seed.custody.attestation` | `{}` | Attestation report covering the verified period | Get a signed attestation of the current custody epoch |

## Built-in concept explanations (`seed.guide.explain`)

The device knows these 15 concepts. Asking about anything else (epoch, fragility, drift, presence, CSI, cog ...) returns `unknown_concept`.

### DVFS

DVFS (Dynamic Voltage and Frequency Scaling) is the mechanism by which the Pi Zero's CPU adjusts its clock speed and voltage based on thermal and workload conditions. The Cognitum agent monitors DVFS state to optimize query scheduling: heavy kNN searches are deferred when the CPU is thermally throttled. The turbo boost feature temporarily raises the clock for burst workloads, with automatic fallback when temperature exceeds safe limits.

Related tools: `seed.thermal.dvfs_profile`, `seed.thermal.turbo`, `seed.thermal.boost`, `seed.thermal.governor`, `seed.thermal.state`

### LSH attention

LSH (Locality-Sensitive Hashing) attention is a sublinear kNN algorithm designed for the Pi Zero's resource constraints (ADR-053). Instead of computing distances to all vectors (O(n)), it hashes vectors into buckets using random hyperplanes. Queries only compare against vectors in matching buckets, achieving O(n/B) where B is bucket count. On ARM Cortex-A53, it uses NEON SIMD for the hash computation. Trade-off: approximate results (may miss some neighbors) in exchange for dramatically lower compute.

Related tools: `seed.memory.query`, `seed.store.query`

### MCP

MCP (Model Context Protocol) is the protocol that enables AI assistants like Claude to interact with the Cognitum Seed. It uses JSON-RPC 2.0 over stdio or HTTP proxy. The server exposes tools (callable functions), resources (readable data), and prompts (guided workflows). Tools are organized into groups with auth classes controlling access. The scope system (default/full/minimal) controls which tools are advertised to the client.

Related tools: `seed.guide.overview`, `seed.guide.groups`, `seed.guide.endpoints`, `seed.guide.search`, `seed.guide.explain`, `seed.guide.tutorials`

### NCM

NCM (Network Control Model) is the USB networking protocol used by the Cognitum Seed. Windows 11 dropped RNDIS driver support, and macOS/Linux never had great ECM support. CDC NCM works natively on all modern operating systems: Windows 11 uses UsbNcm.sys, macOS/Linux use the cdc_ncm kernel module. The device appears as a USB Ethernet adapter at 169.254.42.1 with RNDIS kept as fallback for Windows 10.

Related tools: `seed.device.status`, `seed.wifi.status`

### NEON

ARM NEON is the SIMD (Single Instruction, Multiple Data) instruction set on the Cortex-A53. The cognitum-agent uses 4-wide loop unrolling that LLVM auto-vectorizes to NEON instructions for distance computations. This provides significant speedup for kNN queries on 32-bit ARM. The flat Vec<f32> buffer layout is specifically designed to be NEON-friendly, with contiguous memory access patterns that map well to vector load instructions.

Related tools: `seed.thermal.dvfs_profile`, `seed.store.query`, `seed.memory.query`

### RVF

RuVector Format (RVF) is the binary container format for vector data, metadata, and compute kernels. It uses a flat Vec<f32> buffer with pre-computed L2 norms for cache-line friendly access on ARM. RVF containers bundle vectors with their associated kernels, enabling portable compute. The format supports AES-256-GCM encryption at rest, witness chain integration, and hot/warm/cold data tiering.

Related tools: `seed.rvf.container.list`, `seed.rvf.kernel.list`, `seed.rvf.kernel.call`, `seed.rvf.explore`, `seed.rvf.inspect`

### boundary

Boundary analysis detects cluster boundaries and anomalies in the vector space. It computes decision boundaries between clusters, identifies outliers, and scores new vectors against existing boundaries. Recomputation is event-gated: it only triggers after a threshold of ingest/delete changes to avoid wasting CPU on the resource-constrained Pi Zero.

Related tools: `seed.boundary.get`, `seed.boundary.recompute`

### coherence

Temporal coherence tracks the consistency of the vector store over time. It detects phases (periods of consistent data patterns), identifies orphaned temporal nodes (entries that lost their temporal edges), and maintains a coherence profile describing the overall health of temporal relationships. High coherence means the data is temporally consistent; low coherence suggests drift or data corruption.

Related tools: `seed.coherence.profile`, `seed.coherence.history`, `seed.coherence.phases`, `seed.coherence.orphans`, `seed.coherence.config`

### custody

The custody system provides cryptographic proof of data provenance. Each custody epoch represents a period during which the device maintained unbroken control of its data. Attestation reports prove the device's state at a point in time. The device can sign arbitrary data with its Ed25519 key, and third parties can verify signatures using the device's public key.

Related tools: `seed.custody.epoch`, `seed.custody.attestation`, `seed.custody.proof_stats`, `seed.custody.sign`, `seed.custody.verify`

### gadget mode

USB gadget mode allows the Pi Zero to act as a USB device when plugged into a host computer. The Cognitum Seed uses a USB composite gadget with three functions: (1) mass storage presenting a 16 MB FAT32 image labeled COGNITUM with launchers and documentation, (2) CDC NCM network providing Ethernet at 169.254.42.1, and (3) RNDIS fallback for Windows 10. The gadget is configured via Linux configfs and activated by the dwc2 kernel module.

Related tools: `seed.device.status`, `seed.device.identity`

### hybrid store

The hybrid store uses hot/warm/cold tiering to manage memory on the 512 MB Pi Zero. Hot data (recently accessed vectors) stays in RAM for fast kNN queries. Warm data is memory-mapped from disk, providing fast reads without consuming RSS. Cold data is fully on disk and loaded on demand. Compaction moves tombstoned entries out and reorganizes the storage layout. This achieves ~4.5 MB RSS for 20k vectors.

Related tools: `seed.store.status`, `seed.store.compact`, `seed.store.query`, `seed.memory.query`

### pairing

Pairing establishes a trust relationship between an AI client and the Cognitum Seed. On USB, pairing is implicit (physical access = trust). On WiFi, clients must exchange a bearer token during a time-limited pairing window. Tokens are stored as SHA-256 hashes and validated on each request. Unpaired clients can only access public-class tools. Dangerous operations (firmware update, GPIO write) require explicit human confirmation even for paired clients.

Related tools: `seed.pair.initiate`, `seed.pair.window`, `seed.pair.status`, `seed.pair.clients`

### seccomp

Seccomp (Secure Computing Mode) is a Linux kernel feature that restricts the system calls available to the cognitum-agent process. The agent uses a strict allowlist of ~50 syscalls. On 32-bit ARM, the rseq (398) and clone3 (435) syscalls need raw numbers since the libc crate does not define them. glibc 2.35+ requires rseq for pthread_create, so it must be in the allowlist even though the agent does not use it directly.

Related tools: `seed.device.security`, `seed.firmware.boot_measurements`

### temporal coherence

Temporal coherence tracks the consistency of the vector store over time. It detects phases (periods of consistent data patterns), identifies orphaned temporal nodes (entries that lost their temporal edges), and maintains a coherence profile describing the overall health of temporal relationships. High coherence means the data is temporally consistent; low coherence suggests drift or data corruption.

Related tools: `seed.coherence.profile`, `seed.coherence.history`, `seed.coherence.phases`, `seed.coherence.orphans`, `seed.coherence.config`

### temporal graph

The temporal graph tracks how vectors relate to each other over time. Each vector can have temporal edges connecting it to vectors from previous and subsequent time periods. Phase detection identifies stable periods vs. transitions. Orphan recovery finds and reconnects nodes that lost their temporal links due to deletions or compaction.

Related tools: `seed.coherence.profile`, `seed.coherence.phases`, `seed.coherence.orphans`, `seed.cognitive.witness_chain`

### witness chain

An append-only hash chain that records every significant event on the device. Each entry contains a SHA-256 hash linking to the previous entry, creating an immutable audit trail. Every vector ingest, kernel execution, and custody operation generates a witness entry. The chain can be independently verified by any party with access to the device's public key.

Related tools: `seed.witness.chain`, `seed.witness.verify`, `seed.witness.get`, `seed.custody.witness`, `seed.cognitive.witness_chain`

## Complete endpoint index returned by `seed.guide.endpoints`

| # | Group | MCP tool | Method | Path | Auth class | Scope | Description |
|---|---|---|---|---|---|---|---|
| 1 | guide | `seed.guide.overview` | -- | `(synthetic)` | public | default | System overview: architecture, capabilities, hardware, all groups with counts |
| 2 | guide | `seed.guide.groups` | -- | `(synthetic)` | public | default | List tool groups with auth class, tool count, default/full membership |
| 3 | guide | `seed.guide.endpoints` | -- | `(synthetic)` | public | default | List all API endpoints with method, path, MCP tool name, auth class |
| 4 | guide | `seed.guide.search` | -- | `(synthetic)` | public | default | Search tools by keyword across all groups, ranked by relevance |
| 5 | guide | `seed.guide.explain` | -- | `(synthetic)` | public | default | Explain a Cognitum concept (witness chain, RVF, boundary, coherence, DVFS, NCM, etc.) |
| 6 | guide | `seed.guide.tutorials` | -- | `(synthetic)` | public | default | Step-by-step MCP tool call sequences for common tasks |
| 7 | device | `seed.device.status` | GET | `/api/v1/status` | public | default | Hardware info, firmware version, uptime, store stats |
| 8 | device | `seed.device.identity` | GET | `/api/v1/identity` | paired | default | Device UUID, public key, certificate fingerprint |
| 9 | device | `seed.device.security` | GET | `/api/v1/security/status` | paired | default | Security posture: TLS, auth, rate limits |
| 10 | device | `seed.device.build_key` | GET | `/api/v1/security/build-key` | paired | full | Build key status |
| 11 | device | `seed.device.cluster_health` | GET | `/api/v1/cluster/health` | paired | default | Cluster health (multi-seed) |
| 12 | witness | `seed.witness.chain` | GET | `/api/v1/witness/chain` | paired | default | Get witness chain entries |
| 13 | witness | `seed.witness.verify` | POST | `/api/v1/witness/verify` | paired | default | Verify a witness entry |
| 14 | witness | `seed.witness.get` | -- | `(alias for chain + filter)` | paired | default | Single-entry lookup by witnessId (backward compat) |
| 15 | custody | `seed.custody.epoch` | GET | `/api/v1/custody/epoch` | paired | default | Current custody epoch |
| 16 | custody | `seed.custody.attestation` | GET | `/api/v1/custody/attestation` | paired | default | Attestation report |
| 17 | custody | `seed.custody.proof_stats` | GET | `/api/v1/custody/proof-stats` | paired | default | Proof chain statistics |
| 18 | custody | `seed.custody.witness` | POST | `/api/v1/custody/witness` | privileged | full | Create custody witness |
| 19 | custody | `seed.custody.sign` | POST | `/api/v1/custody/sign` | privileged | full | Sign data with device key |
| 20 | custody | `seed.custody.verify` | POST | `/api/v1/custody/verify` | paired | full | Verify custody signature |
| 21 | memory | `seed.memory.query` | POST | `/api/v1/store/query` | paired | default | Semantic search with filters, witness tracking, snippets |
| 22 | memory | `seed.memory.upsert` | POST | `/api/v1/store/ingest` | privileged | full | Insert/update vectors |
| 23 | rvf | `seed.rvf.container.list` | -- | `(internal)` | paired | default | List mounted RVF containers |
| 24 | rvf | `seed.rvf.kernel.list` | -- | `(internal)` | paired | default | List available kernels |
| 25 | rvf | `seed.rvf.kernel.call` | -- | `(internal)` | privileged | full | Execute RVF kernel (dynamic auth: privileged for read-only, dangerous for mutating) |
| 26 | rvf | `seed.rvf.explore` | -- | `(synthetic)` | public | full | Explore RVF internals by aspect |
| 27 | rvf | `seed.rvf.inspect` | -- | `(synthetic)` | paired | full | Inspect specific RVF entry: binary header, witness, metadata |
| 28 | store | `seed.store.status` | GET | `/api/v1/store/status` | paired | default | Store stats: count, dimensions, disk |
| 29 | store | `seed.store.ingest` | POST | `/api/v1/store/ingest` | privileged | full | Raw vector ingest |
| 30 | store | `seed.store.delete` | POST | `/api/v1/store/delete` | privileged | full | Delete vectors by ID or filter |
| 31 | store | `seed.store.query` | POST | `/api/v1/store/query` | paired | full | Direct vector query (no witness tracking) |
| 32 | store | `seed.store.compact` | POST | `/api/v1/store/compact` | privileged | full | Trigger compaction |
| 33 | store | `seed.store.deleted` | GET | `/api/v1/store/deleted` | paired | full | List tombstoned entries |
| 34 | store | `seed.store.graph_stats` | GET | `/api/v1/store/graph/stats` | paired | full | Graph structure statistics |
| 35 | store | `seed.store.sync_pull` | GET | `/api/v1/store/sync` | paired | full | Pull sync state |
| 36 | store | `seed.store.sync_push` | POST | `/api/v1/store/sync` | privileged | full | Push sync data |
| 37 | store | `seed.store.import` | POST | `/api/v1/store/import` | privileged | full | Import from CSV/JSON/JSONL |
| 38 | store | `seed.store.export` | POST | `/api/v1/store/export` | paired | full | Export to CSV/JSON/JSONL |
| 39 | store | `seed.store.import_formats` | GET | `/api/v1/store/import/formats` | paired | full | List supported import formats |
| 40 | sensor | `seed.sensor.list` | GET | `/api/v1/sensor/list` | paired | default | List connected sensors |
| 41 | sensor | `seed.sensor.gpio_pins` | GET | `/api/v1/sensor/gpio/pins` | paired | full | GPIO pin map |
| 42 | sensor | `seed.sensor.gpio_read` | -- | `(sensor GPIO)` | privileged | full | Read GPIO pin (policy allowlist enforced) |
| 43 | sensor | `seed.sensor.gpio_write` | -- | `(sensor GPIO)` | dangerous | full | Write GPIO pin (allowlist + grant + confirm) |
| 44 | sensor | `seed.sensor.stream` | GET | `/api/v1/sensor/stream` | paired | full | Live sensor data stream |
| 45 | sensor | `seed.sensor.store_status` | GET | `/api/v1/sensor/store/status` | paired | full | Sensor store status |
| 46 | sensor | `seed.sensor.embedding_latest` | GET | `/api/v1/sensor/embedding/latest` | paired | full | Latest sensor embedding |
| 47 | sensor | `seed.sensor.embedding_config_get` | GET | `/api/v1/sensor/embedding/config` | paired | full | Embedding config |
| 48 | sensor | `seed.sensor.embedding_config_set` | PUT | `/api/v1/sensor/embedding/config` | privileged | full | Update embedding config |
| 49 | sensor | `seed.sensor.drift_status` | GET | `/api/v1/sensor/drift/status` | paired | full | Drift detection status |
| 50 | sensor | `seed.sensor.drift_history` | GET | `/api/v1/sensor/drift/history` | paired | full | Drift history |
| 51 | sensor | `seed.sensor.actuators` | GET | `/api/v1/sensor/actuators` | paired | full | List actuators |
| 52 | sensor | `seed.sensor.reflex_rules_get` | GET | `/api/v1/sensor/reflex/rules` | paired | full | Reflex rules |
| 53 | sensor | `seed.sensor.reflex_rules_set` | PUT | `/api/v1/sensor/reflex/rules` | privileged | full | Update reflex rules |
| 54 | sensor | `seed.sensor.coprocessor_status` | GET | `/api/v1/sensor/coprocessor/status` | paired | full | Coprocessor status |
| 55 | sensor | `seed.sensor.coprocessor_latest` | GET | `/api/v1/sensor/coprocessor/latest` | paired | full | Latest coprocessor output |
| 56 | sensor | `seed.sensor.config` | GET | `/api/v1/sensor/config` | paired | full | Sensor subsystem config |
| 57 | thermal | `seed.thermal.state` | GET | `/api/v1/thermal/state` | paired | full | CPU temp, throttle status, thermal zone |
| 58 | thermal | `seed.thermal.governor` | GET | `/api/v1/thermal/governor` | paired | full | CPU frequency governor |
| 59 | thermal | `seed.thermal.telemetry` | GET | `/api/v1/thermal/telemetry` | paired | full | Historical thermal telemetry |
| 60 | thermal | `seed.thermal.silicon_profile` | GET | `/api/v1/thermal/silicon-profile` | paired | full | Silicon characterization |
| 61 | thermal | `seed.thermal.characterize` | POST | `/api/v1/thermal/characterize` | privileged | full | Run characterization |
| 62 | thermal | `seed.thermal.accuracy` | GET | `/api/v1/thermal/accuracy` | paired | full | Thermal model accuracy |
| 63 | thermal | `seed.thermal.dvfs_profile` | GET | `/api/v1/thermal/dvfs-profile` | paired | full | DVFS frequency/voltage profile |
| 64 | thermal | `seed.thermal.turbo` | GET | `/api/v1/thermal/turbo` | paired | full | Turbo boost state |
| 65 | thermal | `seed.thermal.boost` | POST | `/api/v1/thermal/boost` | privileged | full | Trigger turbo boost |
| 66 | thermal | `seed.thermal.coherence` | GET | `/api/v1/thermal/coherence` | paired | full | Thermal-compute coherence |
| 67 | thermal | `seed.thermal.config_get` | GET | `/api/v1/thermal/config` | paired | full | Thermal config |
| 68 | thermal | `seed.thermal.config_set` | PUT | `/api/v1/thermal/config` | privileged | full | Update thermal config |
| 69 | thermal | `seed.thermal.stats` | GET | `/api/v1/thermal/stats` | paired | full | Thermal statistics |
| 70 | coherence | `seed.coherence.profile` | GET | `/api/v1/coherence/profile` | paired | default | Current coherence profile |
| 71 | coherence | `seed.coherence.history` | GET | `/api/v1/coherence/profile/history` | paired | full | Profile history |
| 72 | coherence | `seed.coherence.phases` | GET | `/api/v1/coherence/phases` | paired | full | Active phases |
| 73 | coherence | `seed.coherence.orphans` | GET | `/api/v1/coherence/orphans` | paired | full | Orphaned temporal nodes |
| 74 | coherence | `seed.coherence.config` | PUT | `/api/v1/coherence/config` | privileged | full | Update coherence config |
| 75 | cognitive | `seed.cognitive.status` | GET | `/api/v1/cognitive/status` | paired | full | Cognitive engine status |
| 76 | cognitive | `seed.cognitive.snapshot` | GET | `/api/v1/cognitive/snapshot` | paired | full | Current cognitive snapshot |
| 77 | cognitive | `seed.cognitive.witness` | GET | `/api/v1/cognitive/witness` | paired | full | Cognitive witness entry |
| 78 | cognitive | `seed.cognitive.witness_chain` | GET | `/api/v1/cognitive/witness/chain` | paired | full | Full cognitive witness chain |
| 79 | cognitive | `seed.cognitive.tick` | POST | `/api/v1/cognitive/tick` | privileged | full | Trigger cognitive tick |
| 80 | cognitive | `seed.cognitive.config_get` | GET | `/api/v1/cognitive/config` | paired | full | Cognitive config |
| 81 | cognitive | `seed.cognitive.config_set` | PUT | `/api/v1/cognitive/config` | privileged | full | Update cognitive config |
| 82 | pair | `seed.pair.status` | GET | `/api/v1/pair/status` | paired | full | Pairing state, window status |
| 83 | pair | `seed.pair.clients` | GET | `/api/v1/pair/clients` | paired | full | List paired clients |
| 84 | pair | `seed.pair.initiate` | POST | `/api/v1/pair` | dangerous | full | Begin pairing handshake |
| 85 | pair | `seed.pair.window` | POST | `/api/v1/pair/window` | dangerous | full | Open/close pairing window |
| 86 | firmware | `seed.firmware.status` | GET | `/api/v1/firmware/status` | paired | full | Current firmware info |
| 87 | firmware | `seed.firmware.update` | POST | `/api/v1/firmware/update` | dangerous | full | Apply firmware update |
| 88 | firmware | `seed.firmware.upgrade_status` | GET | `/api/v1/upgrade/status` | paired | full | Upgrade check status |
| 89 | firmware | `seed.firmware.upgrade_check` | GET | `/api/v1/upgrade/check` | paired | full | Check for available updates |
| 90 | firmware | `seed.firmware.upgrade_apply` | POST | `/api/v1/upgrade/apply` | dangerous | full | Apply upgrade |
| 91 | firmware | `seed.firmware.boot_measurements` | GET | `/api/v1/boot/measurements` | paired | full | Measured boot chain |
| 92 | wifi | `seed.wifi.status` | GET | `/api/v1/wifi/status` | paired | full | WiFi connection status |
| 93 | wifi | `seed.wifi.scan` | GET | `/api/v1/wifi/scan` | privileged | full | Scan for WiFi networks |
| 94 | wifi | `seed.wifi.connect` | POST | `/api/v1/wifi/connect` | dangerous | full | Connect to WiFi |
| 95 | swarm | `seed.swarm.status` | GET | `/api/v1/swarm/status` | paired | default | Swarm mode status |
| 96 | swarm | `seed.swarm.peers.list` | GET | `/api/v1/swarm/peers` | paired | default | Connected swarm peers |
| 97 | swarm | `seed.swarm.peers.detail` | GET | `/api/v1/peers` | paired | full | Detailed peer list |
| 98 | swarm | `seed.swarm.peers.sync` | POST | `/api/v1/peers/sync` | privileged | full | Sync with peer |
| 99 | swarm | `seed.swarm.sync_stats` | GET | `/api/v1/sync/stats` | paired | full | Sync statistics |
| 100 | optimize | `seed.optimize.status` | GET | `/api/v1/optimize/status` | paired | full | Optimizer status |
| 101 | optimize | `seed.optimize.trigger` | POST | `/api/v1/optimize/trigger` | privileged | full | Trigger optimization |
| 102 | optimize | `seed.optimize.metrics` | GET | `/api/v1/optimize/metrics` | paired | full | Optimization metrics |
| 103 | boundary | `seed.boundary.get` | GET | `/api/v1/boundary` | paired | full | Current boundary state |
| 104 | boundary | `seed.boundary.recompute` | POST | `/api/v1/boundary/recompute` | privileged | full | Trigger recompute |
| 105 | delta | `seed.delta.stream` | GET | `/api/v1/delta/stream` | paired | full | Delta event stream |
| 106 | delta | `seed.delta.history` | GET | `/api/v1/delta/history` | paired | full | Delta history |
| 107 | delta | `seed.delta.sync_pull` | GET | `/api/v1/sync/delta` | paired | full | Pull delta sync |
| 108 | delta | `seed.delta.sync_push` | POST | `/api/v1/sync/delta` | privileged | full | Push delta sync |
| 109 | delivery | `seed.delivery.image` | GET | `/api/v1/delivery/image` | paired | full | Get delivery image |
| 110 | admin | `seed.admin.build_key_provision` | POST | `/api/v1/security/build-key` | dangerous | full | Provision build key |
| 111 | admin | `seed.admin.profiles_list` | GET | `/api/v1/profiles` | paired | full | List user profiles |
| 112 | admin | `seed.admin.profiles_create` | POST | `/api/v1/profiles` | privileged | full | Create user profile |
| 113 | admin | `seed.admin.demo_coherence` | GET | `/api/v1/demo/coherence` | paired | full | Demo coherence data |
| 114 | admin | `seed.admin.demo_ingest` | POST | `/api/v1/demo/ingest-sample` | privileged | full | Ingest sample data |
