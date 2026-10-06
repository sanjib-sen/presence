"""Build docs/01-device-rest-api-reference.md from captures taken on the device.

Inputs (all under docs/raw/):
  explorer_endpoints.json  endpoint list parsed from the Seed's API Explorer page
  api/, api2/              saved GET responses
  writes/log.json          logged write/read calls made during testing
  mcp/guide_endpoints.txt  the Seed's own endpoint index (REST path -> MCP tool, auth class)
"""
import json, os, re, base64

RAW = os.path.join(os.path.dirname(__file__), "..", "raw")
OUT = os.path.join(os.path.dirname(__file__), "..", "01-device-rest-api-reference.md")
TOKEN_RE = re.compile(r'("token":")[^"]+(")')


def load(p):
    return json.load(open(os.path.join(RAW, p)))


def read(p):
    fp = os.path.join(RAW, p)
    return open(fp, errors="replace").read() if os.path.exists(fp) else None


explorer = load("explorer_endpoints.json")
mcp_eps = {(e["method"], e["path"]): e for e in json.loads(read("mcp/guide_endpoints.txt"))["endpoints"]}
wlog = [e for e in load("writes/log.json")]

# ---------------------------------------------------------------- endpoints not in the explorer
# (method, path, category, short description, where it is documented)
EXTRA = [
    ("GET", "/api/v1/pair/clients", "Pairing", "List paired clients (name, created_at, last_seen)", "User Guide"),
    ("DELETE", "/api/v1/pair/{client_name}", "Pairing", "Unpair a client (self-unpair, requires bearer token)", "User Guide"),
    ("DELETE", "/api/v1/store/vectors", "Vector Store", "Batch delete (alias of POST /store/delete)", "User Guide"),
    ("POST", "/api/v1/store/truncate-confirm", "Vector Store", "Confirm a boot-time truncation and re-enable writes (discards the corrupt data)", "Device error message"),
    ("GET", "/api/v1/custody/proof-stats", "Custody", "Proof-gated operation statistics (tier counts, cache hits)", "User Guide"),
    ("GET", "/api/v1/sensor/latest/{name}", "Sensors", "Latest reading from a named sensor", "User Guide"),
    ("GET", "/api/v1/sensor/config", "Sensors", "Full sensor subsystem configuration", "User Guide"),
    ("GET", "/api/v1/sensor/coprocessor/latest", "Sensors", "Latest coprocessor reading", "User Guide"),
    ("PUT", "/api/v1/sensor/embedding/config", "Sensors", "Update embedding config", "User Guide"),
    ("PUT", "/api/v1/sensor/reflex/rules", "Sensors", "Update reflex rules", "User Guide"),
    ("POST", "/api/v1/sensor/actuator/fire/{n}", "Sensors", "Fire actuator N", "User Guide"),
    ("POST", "/api/v1/profiles", "Profiles", "Create a new profile", "User Guide"),
    ("POST", "/api/v1/ota/config", "Upgrade", "Change auto-update settings (disable or adjust interval)", "User Guide"),
    ("GET", "/api/v1/sync/delta", "Sync & Swarm", "ADR-040 delta pull: vectors/deletions since given epoch", "User Guide"),
    ("POST", "/api/v1/sync/delta", "Sync & Swarm", "ADR-040 delta push: send vectors + deletions to peer", "User Guide"),
    ("GET", "/api/v1/peers", "Sync & Swarm", "List known multi-seed peers with last-seen timestamps", "User Guide"),
    ("POST", "/api/v1/peers/sync", "Sync & Swarm", "Push vector sync to a peer seed", "User Guide"),
    ("GET", "/api/v1/sync/stats", "Sync & Swarm", "Delta sync bandwidth metrics (vectors sent/received, bytes)", "User Guide"),
    ("GET", "/api/v1/cluster/health", "Sync & Swarm", "Cluster status: peer count, sync age, discovery state", "User Guide"),
    ("POST", "/api/v1/wifi/disconnect", "WiFi", "Forget/disconnect a saved WiFi network", "User Guide page script"),
    ("GET", "/api/v1/network/status", "Network", "Combined network state: setup AP, USB, WiFi, internet", "User Guide page script"),
    ("GET", "/api/v1/network/internet-check", "Network", "Test internet connectivity (DNS + HTTP)", "User Guide"),
    ("GET", "/api/v1/network/setup-wifi/credentials", "Network", "SSID and password of the Setup WiFi access point", "User Guide"),
    ("POST", "/api/v1/network/setup-wifi/enable", "Network", "Start the Cognitum-Setup-XXXX access point", "User Guide"),
    ("POST", "/api/v1/network/setup-wifi/disable", "Network", "Stop the Setup access point", "User Guide page script"),
    ("GET", "/api/v1/network/mesh/status", "Network", "Local WiFi mesh state: auto-mesh, password set, peers", "User Guide page script"),
    ("GET", "/api/v1/network/mesh/discover", "Network", "Scan WiFi for nearby Seeds with Setup WiFi active", "User Guide page script"),
    ("POST", "/api/v1/network/mesh/join", "Network", "Join another Seed's mesh by SSID", "User Guide page script"),
    ("POST", "/api/v1/network/mesh/auto", "Network", "Enable or disable auto-mesh", "User Guide page script"),
    ("POST", "/api/v1/network/mesh/password", "Network", "Set the fleet (mesh) password", "User Guide page script"),
    ("POST", "/api/v1/mesh/enable", "Mesh Overlay", "Re-enable mesh at runtime (localhost only)", "User Guide"),
    ("POST", "/api/v1/mesh/send", "Mesh Overlay", "Send message to a remote peer (target + payload)", "User Guide"),
    ("GET", "/api/v1/mesh/resolve/{name}", "Mesh Overlay", "Resolve peer hostname to overlay IP", "User Guide"),
    ("POST", "/api/v1/apps/{id}/start", "Cog Store", "Start an installed cog", "Cog Store page script"),
    ("POST", "/api/v1/apps/{id}/stop", "Cog Store", "Stop a running cog", "Cog Store page script"),
    ("GET", "/api/v1/apps/{id}/config", "Cog Store", "Read a cog's effective configuration", "Cog Store page script"),
    ("PUT", "/api/v1/apps/{id}/config", "Cog Store", "Write configuration values for a cog", "MCP tool seed.cogs.config_set"),
    ("GET", "/api/v1/apps/{id}/logs", "Cog Store", "Recent stdout/stderr lines of a cog", "Cog Store page script"),
    ("POST", "/api/v1/apps/{id}/console", "Cog Store", "Run an allowed_commands entry on a cog", "MCP tool seed.cogs.console"),
    ("DELETE", "/api/v1/apps/{id}", "Cog Store", "Remove an installed cog", "Cog Store page script"),
    ("GET", "/api/v1/csi/nodes", "Cog Store", "List ESP32 CSI nodes connected to the Seed", "Cog Store page script (ESP32 wizard)"),
    ("GET", "/api/v1/framework/settings", "Framework", "Framework defaults: sensor source, pairing window, auto-update", "Framework page"),
    ("PUT", "/api/v1/framework/settings", "Framework", "Save framework defaults", "Framework page"),
]

# ---------------------------------------------------------------- endpoints deliberately not called
SKIPPED = {
    ("POST", "/api/v1/upgrade/apply"): "Replaces the running firmware binary and restarts the service.",
    ("POST", "/api/v1/firmware/update"): "Writes firmware to the inactive slot and reboots.",
    ("POST", "/api/v1/ota/check-now"): "Can download and apply a firmware update and restart the service.",
    ("POST", "/api/v1/security/build-key"): "Permanent: once a build key is set, all OTA updates must be signed with it.",
    ("POST", "/api/v1/thermal/characterize"): "Runs the CPU at each frequency step for ~30 s and persists the result; changes the governor's frequency cap.",
    ("POST", "/api/v1/wifi/connect"): "Needs your WiFi password and changes the device's network state.",
    ("POST", "/api/v1/wifi/disconnect"): "Would remove one of your saved networks.",
    ("POST", "/api/v1/mesh/disable"): "Changes networking state.",
    ("POST", "/api/v1/mesh/enable"): "Changes networking state.",
    ("POST", "/api/v1/mesh/send"): "No peers to send to; sends data off-device.",
    ("POST", "/api/v1/network/setup-wifi/enable"): "Starts a WiFi access point on the device.",
    ("POST", "/api/v1/network/setup-wifi/disable"): "Changes networking state.",
    ("POST", "/api/v1/network/mesh/join"): "Changes networking state.",
    ("POST", "/api/v1/network/mesh/auto"): "Changes networking state.",
    ("POST", "/api/v1/network/mesh/password"): "Sets a persistent fleet password.",
    ("PUT", "/api/v1/sensor/embedding/config"): "Rewrites the sensor pipeline configuration; a partial body could drop the configured drivers.",
    ("PUT", "/api/v1/sensor/reflex/rules"): "Rewrites the reflex rules that drive the GPIO outputs.",
    ("POST", "/api/v1/sensor/actuator/fire/{n}"): "Drives a GPIO output. One configured relay is on GPIO 27, which the hardware table lists as the factory-reset button line.",
    ("POST", "/api/v1/profiles"): "Creates a persistent profile and no delete endpoint is documented.",
    ("PUT", "/api/v1/apps/{id}/config"): "No cog is installed; would write config for a cog that does not exist.",
    ("POST", "/api/v1/apps/{id}/console"): "No cog is installed.",
    ("DELETE", "/api/v1/apps/{id}"): "No cog is installed.",
}

# ---------------------------------------------------------------- request details (from device text + tests)
REQUEST = {
    ("POST", "/api/v1/pair"): 'JSON body. `client_name` (string): a label for this client. Returns the bearer token once.',
    ("POST", "/api/v1/store/ingest"): 'JSON body. `vectors`: array of `[id, [f32, ...]]` pairs; `id` is a u64, and `0` means "derive the ID from the content hash". The inner array length must equal the store dimension (8 on this device). Optional `dedup` (bool): content-hash deduplication.',
    ("POST", "/api/v1/store/query"): 'JSON body. `vector` (array of f32, required, length = store dimension), `k` (integer), optional `metric`: `"cosine"` (default), `"l2"` or `"dot"`, optional `filter`: an **array** of `{"field_id": <int>, "op": "eq", "value": {"String": "..."}}` objects. The typed `value` must be one of `U64`, `I64`, `F64`, `String`, `Bytes`.',
    ("POST", "/api/v1/store/delete"): "JSON body. `ids`: array of u64 vector IDs.",
    ("DELETE", "/api/v1/store/vectors"): "JSON body. `ids`: array of u64 vector IDs (same as POST /store/delete).",
    ("GET", "/api/v1/store/vectors/{id}"): "Path parameter `id`: u64 vector ID.",
    ("GET", "/api/v1/store/graph/neighbors/{id}"): "Path parameter `id`: u64 vector ID.",
    ("PUT", "/api/v1/store/vectors/{id}/metadata"): 'Path parameter `id`. JSON body. `metadata`: array of `{"field_id": <int>, "value": {"String"|"U64"|"I64"|"F64"|"Bytes": ...}}`.',
    ("POST", "/api/v1/custody/witness"): 'JSON body. `payload` (string). The explorer\'s example body uses `event`, which this firmware rejects.',
    ("POST", "/api/v1/custody/sign"): "JSON body. `data` (string) to sign.",
    ("POST", "/api/v1/custody/verify"): "JSON body. `data` (string), `signature` (128 hex characters). The guide says an optional public key can be passed; the field name is not documented.",
    ("PUT", "/api/v1/coherence/config"): "JSON body with any of the coherence fields. The explorer names `slices_per_recompute`; the response shows the full field set (`alpha`, `sim_gate`, `max_slices`, `slice_mode`, `recompute_threshold`, ...). An empty object is accepted and returns the current config.",
    ("POST", "/api/v1/thermal/boost"): "JSON body. `ticks` (integer, 1 tick = 1 second, max 120).",
    ("PUT", "/api/v1/thermal/config"): "JSON body with any governor fields, for example `tick_ms`, `thermal_alpha`, `cooldown_ticks`, `demand_holdoff_ticks`, `max_turbo_duration_ticks`.",
    ("PUT", "/api/v1/cognitive/config"): "JSON body. All five fields are required on this firmware: `enabled` (bool), `tick_every_n_cycles` (int), `slab_size` (bytes), `max_receipts` (int), `total_ticks` (int).",
    ("POST", "/api/v1/store/import"): "JSON body. `path`: absolute path of an `.rvf` file already on the Seed's filesystem.",
    ("POST", "/api/v1/store/export"): "JSON body. `path`: absolute path on the Seed where the `.rvf` file should be written.",
    ("POST", "/api/v1/store/sync"): "JSON body. `vectors` (array of `[id, [f32...]]`), `deletions` (array of IDs), `source_device_id` (string), `source_epoch` (integer).",
    ("GET", "/api/v1/store/sync?since_epoch=N"): "Query parameter `since_epoch` (integer). Omit it for a full sync.",
    ("POST", "/api/v1/wifi/connect"): "JSON body. `ssid` (string), `password` (string).",
    ("POST", "/api/v1/wifi/disconnect"): "JSON body. `ssid` (string), as sent by the User Guide page.",
    ("POST", "/api/v1/apps/install"): 'JSON body. `id`: cog ID from the registry, for example `"presence"`.',
    ("POST", "/api/v1/upgrade/apply"): "Raw binary body, `Content-Type: application/octet-stream`, up to 16 MB.",
    ("POST", "/api/v1/firmware/update"): "Raw firmware binary body. Signature either in the `X-Signature` header (hex) or appended as the last 64 bytes with `X-Signed: true`.",
    ("POST", "/api/v1/security/build-key"): 'JSON body. `public_key_hex`: 64 hex characters (Ed25519 public key).',
    ("POST", "/api/v1/ota/config"): 'JSON body, for example `{"enabled": false}`. The guide says it can also adjust the check interval; the field name is not stated (the GET response calls it `check_interval_secs`).',
    ("PUT", "/api/v1/framework/settings"): "JSON body. `sensor_source` (`auto`, `seed-stream` or `esp32-udp`), `pair_window`, `auto_update` (bool), `esp32_udp_port` (integer).",
    ("PUT", "/api/v1/sensor/embedding/config"): 'JSON body. The guide\'s example: `{"drivers":[{"type":"bme280","bus":1,"address":"0x76"}]}`.',
    ("PUT", "/api/v1/sensor/reflex/rules"): "JSON body with reflex rules. See the rule structure in the User Guide (How-To: Configure Reflex Rules).",
    ("POST", "/api/v1/network/mesh/join"): "JSON body. `ssid` (string), as sent by the User Guide page.",
    ("POST", "/api/v1/network/mesh/auto"): "JSON body. `enabled` (bool), as sent by the User Guide page.",
    ("POST", "/api/v1/network/mesh/password"): "JSON body. `password` (string), as sent by the User Guide page.",
    ("POST", "/api/v1/sync/delta"): "JSON body. `source_device_id` is required (from the error message); the guide describes it as vectors + deletions.",
    ("POST", "/api/v1/peers/sync"): "JSON body. `device_id` is required (from the error message).",
    ("GET", "/api/v1/sensor/latest/{name}"): "Path parameter `name`: sensor name.",
    ("GET", "/api/v1/mesh/resolve/{name}"): "Path parameter `name`: peer hostname.",
    ("DELETE", "/api/v1/pair/{client_name}"): "Path parameter `client_name`. Requires `Authorization: Bearer <token>` even over USB.",
}

# ---------------------------------------------------------------- findings from testing, per endpoint
NOTES = {
    ("GET", "/api/v1/status"): "`epoch` and `witness_chain_length` are different numbers on this device, although the explorer's page header labels the epoch as \"Witness chain entries\".",
    ("GET", "/api/v1/identity"): "The `public_key` here (PEM) decodes to `92e26622...00f5`. The custody endpoints report a different Ed25519 key (`5d92072a...c396`). So the device exposes two distinct public keys; use the one from `/custody/sign` or `/custody/attestation` to check custody signatures.",
    ("POST", "/api/v1/pair/window"): "The window is 30 seconds. The framework setting `pair_window` reads `5m`, which does not match the observed `window_secs: 30`.",
    ("POST", "/api/v1/pair"): "Returns HTTP 201. Outside the window it returns 403. The token is shown once.",
    ("DELETE", "/api/v1/pair/{client_name}"): "This is the one endpoint that demanded a token over USB: without it the device answered 401.",
    ("GET", "/api/v1/pair/clients"): "Three entries share the name `guide-user` (created by the guide's Pair button). Names are not unique.",
    ("POST", "/api/v1/store/ingest"): "Over USB this succeeded without a token. The response always reported `\"verified\": false`, and the dimension error mentions a \"stub verifier\", so proof verification is not active on this firmware. Two identical vectors sent with `id: 0` and `dedup: true` were stored as one content-hash ID, yet the response reported `count: 2, deduped: 0`.",
    ("POST", "/api/v1/store/query"): "The User Guide's filter example (`\"filter\": {\"field_id\":0,\"op\":\"eq\",\"value\":\"sensor\"}`) is rejected with 400. The form that works is an array with a typed value, shown below. Results are sorted by ascending `distance`; for `dot` the distance is the negated dot product.",
    ("POST", "/api/v1/store/delete"): "Deleting an ID that does not exist still returns `deleted: 1` and adds that ID to the tombstone list.",
    ("POST", "/api/v1/store/truncate-confirm"): "Not listed in the explorer, the guide or the MCP index; the device names it in its own error message. Needed after the incident described under `POST /store/compact`. After confirming, `/witness/verify` failed on the first new entry until `POST /store/compact` was run once; after that, verification passed and stayed passing.",
    ("POST", "/api/v1/store/compact"): "**Warning: compaction was followed by loss of the whole store on the next restart.** After the compactions run on 2026-10-06, the Seed was power-cycled. On boot it reported `witness chain corrupted` at the first entry, truncated the store to 0 vectors and blocked all writes (HTTP 500) until `POST /store/truncate-confirm`. The stored head hash was exactly the one returned by the last compaction, and live verification had passed right after it, so the on-disk file written by compaction appears not to replay correctly on firmware 0.22.5. An unclean power-off cannot be ruled out as a contributor. Avoid compaction on a store whose contents matter until this is understood, and export first (`GET /store/sync`). After compaction `witness_chain_length` dropped to the live vector count (1775 to 1754), so compaction rewrites the chain rather than only appending to it.",
    ("GET", "/api/v1/store/sync"): "Returns every live vector as JSON (110 KB for 1,753 vectors). On this device 1,653 of them are all-zero entries. `/sync/delta` shows these carry metadata `cognitive:epoch=...,hash=...`: they are bookkeeping entries written by the cognitive container, not sensor data.",
    ("GET", "/api/v1/store/graph/stats"): "`orphan_count` 1653 matches the all-zero bookkeeping vectors; only the 100 demo vectors form a graph.",
    ("GET", "/api/v1/witness/chain"): "Returns only the head hash and depth, not the entries.",
    ("POST", "/api/v1/custody/witness"): "Body field is `payload`, not `event`.",
    ("POST", "/api/v1/optimize/trigger"): "The explorer text says the optimizer runs on a 10 s schedule; `/optimize/status` on this device reports `optimization_interval_secs: 3600`. With nothing to compact it answers `triggered: false`.",
    ("POST", "/api/v1/boundary/recompute"): "Returns HTTP 202 (queued).",
    ("GET", "/api/v1/boundary"): "`partitions` is a list of `[vector_id, side]` pairs.",
    ("GET", "/api/v1/sensor/list"): "This lists the *configured* sensors (reed switch, PIR, vibration, ADC, BME280). It does not prove any of them is attached: `/sensor/stream` on this device only produces `synthetic` samples.",
    ("GET", "/api/v1/sensor/stream"): "Every sample has `\"sensor\": \"synthetic\"`. `sample_count` is 6 while `total_channels` is 10.",
    ("GET", "/api/v1/sensor/latest/{name}"): "Only `synthetic` resolves. The names from `/sensor/list` (`pir-motion`, `reed-switch`, `env-sensor`) return 404.",
    ("GET", "/api/v1/sensor/coprocessor/status"): "`connected: false`: no ESP32 is attached. `/sensor/config` shows the expected device is `/dev/ttyACM0` at 115200 baud and that the coprocessor is disabled.",
    ("GET", "/api/v1/sensor/gpio/pins"): "The relays are assigned to GPIO 17 and GPIO 27. The User Guide's hardware table assigns GPIO 17 to the status LED and GPIO 27 to the factory-reset button. These two statements conflict.",
    ("GET", "/api/v1/sensor/drift/status"): "Drift detectors run on the synthetic channels too, so `detections_total` grows even with no real sensor.",
    ("GET", "/api/v1/thermal/governor"): "`steps_mhz` is `[600, 700, 800, 900, 1000]` with `max_stable_mhz: 1000`. The User Guide and explorer describe four steps `[600, 1000, 1200, 1300]`.",
    ("POST", "/api/v1/thermal/boost"): "During cooldown it returns 429. A request for 500 ticks was accepted and clamped to 120.",
    ("POST", "/api/v1/store/export"): "Every path tried was rejected with `Operation not permitted`, including `/tmp/...` (the documented example), `/home/genesis/`, and several directories under `/var/lib/cognitum/`. Export by path did not work on this firmware over the API. `GET /store/sync` still returns all vectors as JSON.",
    ("POST", "/api/v1/store/import"): "A path outside the allowlist returns 400 `invalid path`; a missing file returns 404.",
    ("POST", "/api/v1/demo/ingest-sample"): "Adds 100 **new** random vectors each time (IDs 3671000 to 3671099 in this run; an earlier run left 45000 to 45099). It does not overwrite the previous batch. No token needed.",
    ("GET", "/api/v1/delta/stream"): "Returns a JSON snapshot, not a stream.",
    ("GET", "/api/v1/upgrade/check"): "Shows the update manifest URL and that auto-update is enabled with a 6 hour interval. `network_available: true` was reported even though `/network/internet-check` says the device is offline.",
    ("GET", "/api/v1/security/status"): "`auth_method` is `pairing_flag`. Rate limits: unpaired 2 req/s (burst 10), paired 20 req/s (burst 100), localhost 200 req/s (burst 1000). Body limit 64 KB (16 MB for OTA).",
    ("GET", "/api/v1/boot/measurements"): "`rootfs_slot_a` is not measured (file not found) and `expected_hashes_available` is false, so the measured-boot chain cannot be checked against reference values on this unit.",
    ("GET", "/api/v1/firmware/status"): "Slot B does not exist and `squashfs_ota` is false on this unit.",
    ("GET", "/api/v1/wifi/status"): "The Seed is not connected to WiFi. Cog installation and firmware updates need it.",
    ("GET", "/api/v1/mesh/status"): "`registration: Failed`; consistent with the device having no internet.",
    ("POST", "/api/v1/apps/install"): "With no internet the device returns 503 and names the host it needs (`storage.googleapis.com`). Nothing is installed.",
    ("GET", "/api/v1/apps/available"): "Needs internet; offline it returns `could not fetch registry`.",
    ("GET", "/api/v1/apps/{id}/config"): "Returns the same default object for any ID, including IDs that do not exist.",
    ("POST", "/api/v1/apps/{id}/stop"): "Returns 200 `not_running` for a cog that is not installed.",
    ("GET", "/api/v1/csi/nodes"): "Returns 404 on this firmware, although the Cog Store's ESP32 wizard polls it. It may only exist once a CSI source or cog is running; this could not be determined.",
    ("PUT", "/api/v1/cognitive/config"): "The explorer's example body omits `total_ticks` and is rejected with 400.",
    ("PUT", "/api/v1/coherence/config"): "The response field is `recompute_threshold`; whether `slices_per_recompute` (the explorer's field name) maps to it was not verified because the value sent equalled the current one.",
    ("POST", "/api/v1/store/sync"): "An empty push still advanced the epoch and registered `docs-test` as a peer in `/sync/stats`.",
    ("GET", "/api/v1/network/internet-check"): "The device is offline (`reachable: false`).",
    ("GET", "/api/v1/network/setup-wifi/credentials"): "404 while the Setup access point is not active.",
    ("GET", "/api/v1/sync/delta"): "Unlike `/store/sync`, each vector is an object with `metadata` and `source_epoch` (398 KB for the full store).",
}


def norm_path(method, path):
    """Map a concrete call back to its documented template."""
    p = re.sub(r"\?.*", "", path)
    if not p.startswith("/api/v1"):
        p = "/api/v1" + p
    rules = [
        (r"^/api/v1/store/vectors/\d+/metadata$", "/api/v1/store/vectors/{id}/metadata"),
        (r"^/api/v1/store/vectors/\d+$", "/api/v1/store/vectors/{id}"),
        (r"^/api/v1/store/graph/neighbors/\d+$", "/api/v1/store/graph/neighbors/{id}"),
        (r"^/api/v1/pair/(?!status|window|clients)[^/]+$", "/api/v1/pair/{client_name}"),
        (r"^/api/v1/sensor/latest/[^/]+$", "/api/v1/sensor/latest/{name}"),
        (r"^/api/v1/mesh/resolve/[^/]+$", "/api/v1/mesh/resolve/{name}"),
        (r"^/api/v1/apps/(?!available|install)[^/]+/(start|stop|config|logs|console)$", r"/api/v1/apps/{id}/\1"),
    ]
    for rx, t in rules:
        if re.match(rx, p):
            return re.sub(rx, t, p)
    if p == "/api/v1/store/sync" and method == "GET" and "since_epoch" in path:
        return "/api/v1/store/sync?since_epoch=N"
    return p


def pretty(body, limit=1500):
    """Pretty-print JSON when it is small; otherwise show the start and say it was cut."""
    if body is None:
        return None, False
    body = TOKEN_RE.sub(r"\1<redacted>\2", body.strip())
    try:
        obj = json.loads(body)
        txt = json.dumps(obj, indent=2, ensure_ascii=False)
        if len(txt) <= limit:
            return txt, False
        compact = json.dumps(obj, ensure_ascii=False)
        return compact[:limit], True
    except Exception:
        return body[:limit], len(body) > limit


# ---------------------------------------------------------------- collect observations
obs = {}  # (method, template) -> list of dict(request, status, response, note, rawfile)


def add(method, template, concrete, body, status, response, note="", rawfile=None, auth=False):
    obs.setdefault((method, template), []).append(
        dict(path=concrete, body=body, status=status, response=response, note=note, rawfile=rawfile, auth=auth))


for p, meta, _secs in load("api/_get_sweep.json"):
    name = re.sub(r"[^a-z0-9]+", "_", p.replace("/api/v1/", "")).strip("_")
    status = meta.split()[0]
    add("GET", norm_path("GET", p), p, None, status, read(f"api/{name}.body"), rawfile=f"raw/api/{name}.body")

API2 = [
    "/api/v1/cluster/health", "/api/v1/csi/nodes", "/api/v1/custody/proof-stats", "/api/v1/framework/settings",
    "/api/v1/network/status", "/api/v1/network/internet-check", "/api/v1/network/mesh/status",
    "/api/v1/network/setup-wifi/credentials", "/api/v1/network/mesh/discover", "/api/v1/pair/clients", "/api/v1/peers",
    "/api/v1/sensor/config", "/api/v1/sensor/coprocessor/latest", "/api/v1/sensor/latest/pir-motion",
    "/api/v1/sync/delta", "/api/v1/sync/stats", "/api/v1/mesh/resolve/cognitum", "/api/v1/apps/presence/config",
    "/api/v1/apps/presence/logs", "/api/v1/store/vectors/45000", "/api/v1/store/vectors/1",
    "/api/v1/store/graph/neighbors/45000", "/api/v1/store/graph/neighbors/1",
]
API2_STATUS = {"/api/v1/csi/nodes": "404", "/api/v1/network/setup-wifi/credentials": "404",
               "/api/v1/sensor/latest/pir-motion": "404", "/api/v1/store/vectors/1": "404",
               "/api/v1/store/graph/neighbors/1": "404"}
for p in API2:
    fn = re.sub(r"[^a-zA-Z0-9]", "_", p)
    add("GET", norm_path("GET", p), p, None, API2_STATUS.get(p, "200"), read(f"api2/{fn}.body"), rawfile=f"raw/api2/{fn}.body")

for e in wlog:
    t = norm_path(e["method"], e["path"])
    key = (e["method"], t)
    # keep reads from the write log only where they show a state change worth documenting
    if e["method"] == "GET" and key in obs and not e.get("note") and t not in (
            "/api/v1/store/vectors/{id}", "/api/v1/store/deleted", "/api/v1/pair/status", "/api/v1/sync/stats"):
        continue
    add(e["method"], t, "/api/v1" + e["path"], e["body"], e["status"], e["response"], e.get("note", ""), auth=e.get("auth", False))


def short_cat(c):
    return re.split(r" - | \(ADR| • ", c)[0].strip()


# ---------------------------------------------------------------- assemble endpoint list
entries = []
for e in explorer:
    entries.append(dict(method=e["method"], path=e["path"], cat=short_cat(e["cat"]), cat_full=e["cat"], short=e["short"],
                        desc=" ".join(e["desc"]), example=(e["body"][0] if e["body"] else None),
                        badge=("AUTH+LOCAL" if "AUTH+LOCAL" in e["other"] else "AUTH" if "AUTH" in e["other"] else ""),
                        source="API Explorer"))
for m, p, c, s, src in EXTRA:
    entries.append(dict(method=m, path=p, cat=c, cat_full=c, short=s, desc="", example=None, badge="", source=src))

CAT_ORDER = []
CAT_FULL = {}
for e in entries:
    if e["cat"] not in CAT_ORDER:
        CAT_ORDER.append(e["cat"])
        CAT_FULL[e["cat"]] = e["cat_full"]
# merge the explorer's two store-related tails into sensible positions
for e in entries:
    if e["cat"] == "Sensors (ADR-041)":
        e["cat"] = "Sensors"
CAT_ORDER = [c for c in CAT_ORDER if c != "Sensors (ADR-041)"]
if "Sensors" not in CAT_ORDER:
    CAT_ORDER.insert(8, "Sensors")
CAT_FULL.setdefault("Sensors", "Sensors (ADR-041) - 6-channel sensor pipeline")
for e in explorer:
    if short_cat(e["cat"]).startswith("Sensors"):
        CAT_FULL["Sensors"] = e["cat"]
        break


def auth_text(e):
    key = (e["method"], re.sub(r"\?.*", "", e["path"]))
    m = mcp_eps.get(key)
    parts = []
    if e["badge"] == "AUTH+LOCAL":
        parts.append("write endpoint: bearer token **and** local (USB/localhost) access")
    elif e["badge"] == "AUTH":
        parts.append("write endpoint: bearer token (not enforced over USB, see Authentication)")
    elif e["source"] == "API Explorer":
        parts.append("none")
    if m:
        parts.append(f"MCP tool `{m['mcpTool']}` (auth class `{m['authClass']}`)")
    return "; ".join(parts) if parts else "not stated"


def curl_for(o):
    base = "https://169.254.42.1:8443"
    cmd = f"curl -sk -X {o['method']} {base}{o['path']}" if o["method"] != "GET" else f"curl -sk '{base}{o['path']}'"
    if o.get("auth"):
        cmd += " \\\n  -H 'Authorization: Bearer $SEED_TOKEN'"
    if o["body"] is not None:
        b = o["body"] if isinstance(o["body"], str) else json.dumps(o["body"])
        if len(b) > 400:
            b = b[:400] + " ...(shortened)"
        cmd += " \\\n  -H 'Content-Type: application/json' \\\n  -d '" + b + "'"
    return cmd


def anchor(e):
    return re.sub(r"[^a-z0-9]+", "-", (e["method"] + " " + e["path"]).lower()).strip("-")


L = []
w = L.append
snap = json.loads(read("api/status.body"))
ident = json.loads(read("api/identity.body"))

w("# Cognitum Seed: device REST API reference\n")
w("Every endpoint the Seed serves, with the device's own description, the request format, and the real response "
  "captured from this unit. Built from calls made over USB on 2026-10-06.\n")
w(f"- **Device:** `{snap['device_id']}`, hostname `cognitum-cfe3`, firmware `{ident['firmware_version']}`")
w("- **Sources:** the Seed's API Explorer page (`/`), its User Guide (`/guide`), Framework page (`/framework`), "
  "Cog Store page (`/store`), its MCP documentation tools, and direct calls")
w("- **Raw captures:** `docs/raw/api/`, `docs/raw/api2/`, `docs/raw/writes/log.json`\n")

n_total = len(entries)
n_tested = sum(1 for e in entries if (e["method"], e["path"]) in obs)
n_skip = sum(1 for e in entries if (e["method"], e["path"]) in SKIPPED)
w(f"**Coverage:** {n_total} endpoints documented; {n_tested} called on the device; {n_skip} deliberately not called "
  "(listed with the reason); the rest have no captured response and are marked as such.\n")

w("## Contents\n")
w("- [Base URLs and transports](#base-urls-and-transports)")
w("- [Authentication as it actually behaves](#authentication-as-it-actually-behaves)")
w("- [Conventions, limits and errors](#conventions-limits-and-errors)")
w("- [Where the documentation and this firmware disagree](#where-the-documentation-and-this-firmware-disagree)")
w("- [Endpoint index](#endpoint-index)")
for c in CAT_ORDER:
    w(f"- [{c}](#{re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-')})")
w("- [Endpoints that were not called](#endpoints-that-were-not-called)")
w("- [Non-API pages served by the device](#non-api-pages-served-by-the-device)\n")

w("## Base URLs and transports\n")
w("| Transport | Base URL | Notes |")
w("|---|---|---|")
w("| HTTPS over USB | `https://169.254.42.1:8443/api/v1` | Certificate is signed by a per-device local CA, so use `curl -k` or install the CA from the `COGNITUM` USB drive (`trust/`). |")
w("| HTTP over USB | `http://169.254.42.1/api/v1` | Port 80. The device's STATUS.txt says this is exposed on the USB interface only. |")
w("| mDNS | `https://cognitum-cfe3.local:8443`, `cognitum.local` | Advertised as `_cognitum._tcp` (\"Cognitum Seed on cognitum-cfe3\"). |")
w("| WiFi | `https://<wifi-ip>:8443` | Only after the Seed joins a network. Bearer token required. |")
w("| MCP | `POST http://169.254.42.1/mcp` or `https://169.254.42.1:8443/mcp` | JSON-RPC 2.0. See `03-device-mcp-reference.md`. |")
w("| SSH | `ssh genesis@169.254.42.1` | Port 22 is open. The guide states the default password is `cognitum`. Not used for this document. |\n")
w("Open TCP ports found on the USB interface: 22, 80, 8443. Ports 443, 8080, 8444, 9000 and 5006 were closed.\n")
w("TLS certificate presented on 8443: subject `CN=cognitum-cfe3.local, O=Cognitum Seed`, issuer "
  "`CN=Cognitum Device Local CA (cognitum-3ffe), O=Cognitum Seed (local fallback)`, valid 2026-05-15 to 2036-05-12, "
  "SANs `cognitum-cfe3.local`, `cognitum.local`, `169.254.42.1`, `127.0.0.1`, `192.168.4.1`.\n")

w("## Authentication as it actually behaves\n")
w("The documentation describes a pairing flow that issues a bearer token for write endpoints. Tested behaviour on this unit:\n")
w("1. **Reads need nothing.** Every GET endpoint answered without a token.")
w("2. **Over USB, writes need nothing either.** `POST /store/ingest` succeeded with no `Authorization` header. "
  "The User Guide confirms this: USB (`169.254.x.x`), localhost, IPv6 link-local and the Setup WiFi AP (`192.168.4.x`) are "
  "\"trust-bypassed\", and STATUS.txt says \"USB interface is implicitly trusted (ADR-057)\".")
w("3. **The exception is unpairing.** `DELETE /pair/{client_name}` returned 401 without a token, even over USB.")
w("4. **Over WiFi a token is required** for write endpoints (per the guide; not tested, because the Seed is not on WiFi).")
w("5. **A revoked token is not rejected over USB**, because the token is not checked there.\n")
w("Pairing flow, as run on this device:\n")
w("```bash\n# 1. open the 30-second window (USB, localhost or Setup WiFi only once the device is paired)\n"
  "curl -sk -X POST https://169.254.42.1:8443/api/v1/pair/window\n"
  "# -> 200 {\"expires_at\":1778830423,\"window_open\":true,\"window_secs\":30}\n\n"
  "# 2. pair within 30 s; the token is returned once\n"
  "curl -sk -X POST https://169.254.42.1:8443/api/v1/pair -H 'Content-Type: application/json' -d '{\"client_name\":\"my-laptop\"}'\n"
  "# -> 201 {\"client_name\":\"my-laptop\",\"device_id\":\"...\",\"paired\":true,\"token\":\"<43 characters>\"}\n\n"
  "# 3. use it\n"
  "curl -sk -X POST https://169.254.42.1:8443/api/v1/store/ingest -H \"Authorization: Bearer $SEED_TOKEN\" ...\n\n"
  "# 4. unpair (token required)\n"
  "curl -sk -X DELETE https://169.254.42.1:8443/api/v1/pair/my-laptop -H \"Authorization: Bearer $SEED_TOKEN\"\n```\n")
w("The device stores only the SHA-256 hash of each token, in `/var/lib/cognitum/clients.json` (per the guide). Tokens from one Seed do not work on another.\n")

w("## Conventions, limits and errors\n")
w("- **Content type:** JSON in and out. Firmware upload endpoints take a raw binary body.")
w("- **IDs are unsigned 64-bit integers.** Values such as `18446744073709551615` exceed what JavaScript numbers hold exactly; parse them as big integers.")
w("- **Vectors are 32-bit floats.** A value sent as `0.11` comes back as `0.10999999940395355` from `/store/sync` and as `0.11` from `/store/vectors/{id}`.")
w("- **Store dimension is fixed at 8** on this device (set by the first ingest).")
w("- **Timestamps** ending in `_us` are microseconds since boot. Unix timestamps (`created_at`, `computed_at`, `expires_at`) come from the device clock, "
  "which read mid-May 2026 during these calls made on 2026-10-06. The device has no internet connection, so its clock is not synchronised. Do not rely on its wall-clock time.")
w("- **Body size limit:** 64 KB (`http_body_limit_bytes: 65536`); 16 MB for OTA uploads.")
w("- **Rate limits** (from `/security/status`): unpaired 2 req/s sustained with a burst of 10; paired 20 req/s with a burst of 100; localhost 200 req/s with a burst of 1000. Max 32 connections.")
w("- **CORS:** `Access-Control-Allow-Origin: *`, methods `GET, POST, PUT, DELETE, OPTIONS`, headers `Content-Type, Authorization, X-Signature, X-Signed, Mcp-Session-Id, X-MCP-Session`.")
w("- **Errors** are always `{\"error\": \"<message>\"}`, sometimes with extra fields.\n")
w("Status codes observed:\n")
w("| Code | Meaning here | Example |")
w("|---|---|---|")
w("| 200 | OK | most calls |")
w("| 201 | Created | `POST /pair` |")
w("| 202 | Queued | `POST /boundary/recompute` |")
w("| 400 | Bad JSON, missing field, wrong dimension, bad path | `{\"error\":\"query dim mismatch: expected 8, got 2\"}` |")
w("| 401 | Token required | `DELETE /pair/{client_name}` without a token |")
w("| 403 | Pairing window closed | `POST /pair` outside the window |")
w("| 404 | Unknown path, unknown ID, file not found, cog not installed | `{\"error\":\"not found\"}` |")
w("| 429 | Turbo scheduler in cooldown | `POST /thermal/boost` |")
w("| 503 | Cloud unreachable | `POST /apps/install` while offline |\n")
w("A wrong HTTP method on a known path returns 404 `{\"error\":\"not found\"}`, not 405.\n")

w("## Where the documentation and this firmware disagree\n")
w("Found by testing firmware 0.22.5. Each item is detailed under its endpoint.\n")
w("| Topic | Documentation says | Device does |")
w("|---|---|---|")
w("| Query filter | `\"filter\": {\"field_id\":0,\"op\":\"eq\",\"value\":\"sensor\"}` | 400. Needs an array and a typed value: `\"filter\":[{\"field_id\":0,\"op\":\"eq\",\"value\":{\"String\":\"sensor\"}}]` |")
w("| `POST /custody/witness` body | `{\"event\":\"...\"}` | 400. Field is `payload` |")
w("| `PUT /cognitive/config` body | four fields | 400 unless `total_ticks` is also sent |")
w("| `POST /store/export` | example path `/tmp/export.rvf` | 400 `Operation not permitted` for every path tried |")
w("| Thermal frequency steps | 4 steps: 600, 1000, 1200, 1300 MHz | 5 steps: 600, 700, 800, 900, 1000 MHz; max 1000 |")
w("| Optimizer schedule | every 10 s | `optimization_interval_secs: 3600` |")
w("| GPIO 17 / GPIO 27 | status LED / factory-reset button | configured as relay outputs `fragility-cutoff` / `alarm` |")
w("| Sensors | list shows PIR, reed switch, BME280, ADC | only `synthetic` data is produced; `/sensor/latest/<listed name>` is 404 |")
w("| `/api/v1/csi/nodes` | polled by the ESP32 setup wizard | 404 |")
w("| Endpoint count | \"98\", \"90\", \"100+\", \"105+\" in different places | 99 explorer entries plus 42 more found in the guide and page scripts |")
w("| MCP tool count | 114 tools (\"12 tools\" in older text) | `tools/list` returns 130 at full scope, 40 at default, 34 at minimal |")
w("| Public key | one device key | `/identity` and `/custody/*` report two different Ed25519 keys |")
w("| Pairing window | `pair_window: \"5m\"` in framework settings | `window_secs: 30` |")
w("| Compaction | reclaims space | the store failed its integrity check on the next restart and was emptied; see `POST /store/compact` |\n")

w("## Endpoint index\n")
w("| Method | Path | Summary | Called? |")
w("|---|---|---|---|")
for c in CAT_ORDER:
    for e in [x for x in entries if x["cat"] == c]:
        key = (e["method"], e["path"])
        st = "yes" if key in obs else ("no (see reason)" if key in SKIPPED else "no")
        w(f"| {e['method']} | [`{e['path']}`](#{anchor(e)}) | {e['short']} | {st} |")
w("")

for c in CAT_ORDER:
    w(f"## {c}\n")
    full = CAT_FULL.get(c, c)
    if full != c:
        w(f"*Explorer heading: {full}*\n")
    for e in [x for x in entries if x["cat"] == c]:
        key = (e["method"], e["path"])
        w(f"### {e['method']} {e['path']}\n")
        w(f"**{e['short']}**\n")
        w(f"- Documented in: {e['source']}")
        w(f"- Auth: {auth_text(e)}")
        if e["desc"]:
            w(f"\n{e['desc']}\n")
        else:
            w("")
        if key in REQUEST:
            w(f"**Request:** {REQUEST[key]}\n")
        if e["example"]:
            w("Example body from the explorer:\n")
            w("```json\n" + e["example"] + "\n```\n")
        if key in NOTES:
            w(f"**Finding:** {NOTES[key]}\n")
        if key in SKIPPED:
            w(f"**Not called.** {SKIPPED[key]}\n")
        olist = obs.get(key, [])
        if olist:
            w("**Captured on this device:**\n")
            for o in olist[:14]:
                o = dict(o, method=e["method"])
                label = f" ({o['note']})" if o["note"] else ""
                w(f"Request{label}:\n")
                w("```bash\n" + curl_for(o) + "\n```\n")
                txt, cut = pretty(o["response"])
                w(f"Response: HTTP {o['status']}\n")
                w("```json\n" + (txt or "") + "\n```\n")
                if cut:
                    where = f" Full response: `docs/{o['rawfile']}`." if o.get("rawfile") else ""
                    w(f"*Shortened to 1,500 characters.*{where}\n")
        elif key not in SKIPPED:
            w("*No response captured for this endpoint.*\n")

w("## Endpoints that were not called\n")
w("Requests over USB run without authentication, so these would have taken effect immediately. They are documented above from the device's own text.\n")
w("| Method | Path | Why it was not called |")
w("|---|---|---|")
for (m, p), why in SKIPPED.items():
    w(f"| {m} | `{p}` | {why} |")
w("")

w("## Non-API pages served by the device\n")
w("| Path | Content |")
w("|---|---|")
w("| `/` | API Explorer (99 endpoint cards with Send buttons). Unknown non-API paths also return this page. |")
w("| `/guide` | User Guide, 207 KB. Converted to Markdown in `02-device-user-guide.md`. |")
w("| `/framework` | Framework page: identity card, MCP connection helper, ESP32 firmware link, mesh and OTA status, WASM demos, settings. |")
w("| `/store`, `/cogs` | Cog Store with the embedded 80-entry catalog and the ESP32 setup wizard. See `04-cog-store-and-esp32.md`. |")
w("| `/mcp` | GET returns a JSON hint; POST is the MCP JSON-RPC endpoint. |")
w("| `/static/wasm/rvlite.js`, `rvlite_bg.wasm`, `rulake_wasm.js`, `rulake_wasm_bg.wasm` | Browser WASM modules (vector DB and brute-force kNN with witnesses). |")
w("| `/favicon.svg` | Icon. |")
w("| `/health`, `/metrics`, `/api/v1`, `/api/v1/` | 404. |\n")
w("`https://seed.cognitum.one/` serves a static copy of these same pages; its scripts redirect API calls to `http://169.254.42.1`.\n")

open(OUT, "w").write("\n".join(L))
print("wrote", OUT, len("\n".join(L)), "chars;", n_total, "endpoints;", n_tested, "called;", n_skip, "skipped")
missing = [(e["method"], e["path"]) for e in entries if (e["method"], e["path"]) not in obs and (e["method"], e["path"]) not in SKIPPED]
print("no capture:", missing)
unused = [k for k in obs if k not in {(e["method"], e["path"]) for e in entries}]
print("observations without an entry:", unused)
