"""Build 02 (device user guide), 03 (MCP reference) and 04 (Cog Store + ESP32) from docs/raw/."""
import json, os, re, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
from html2md import convert

D = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(D, "raw")
rd = lambda p: open(os.path.join(RAW, p), errors="replace").read()
js = lambda p: json.loads(rd(p))


def fence(txt, lang="json"):
    return f"```{lang}\n{txt.rstrip()}\n```\n"


def pj(txt, limit=4000):
    try:
        t = json.dumps(json.loads(txt), indent=2, ensure_ascii=False)
    except Exception:
        t = txt
    return t if len(t) <= limit else t[:limit] + "\n... (shortened)"


# ------------------------------------------------------------------ 02 user guide
g = convert(os.path.join(RAW, "dev_guide.html"))
g = g[g.index("## Welcome"):]
fw = convert(os.path.join(RAW, "dev_framework.html"))
fw = fw[fw.index("## Framework"):]
usb = convert(os.path.join(RAW, "usb-drive", "guide.html"))
usb_heads = set(re.findall(r"^#{2,4} .*$", usb, flags=re.M))
dev_heads = set(re.findall(r"^#{2,4} .*$", g, flags=re.M))
only_dev = sorted(dev_heads - usb_heads)
only_usb = sorted(usb_heads - dev_heads)

o = []
o.append("# Cognitum Seed: the device's own documentation\n")
o.append("This file reproduces, converted to Markdown, the documentation that ships **on the device itself**. "
         "Nothing here was rewritten: code samples, tables and wording are the vendor's. Interactive widgets "
         "(\"Run\", \"Get\", \"Pair\" buttons and live status cards) appear as their label text only.\n")
o.append("| Part | Source | Captured |")
o.append("|---|---|---|")
o.append("| 1. User Guide | `http://169.254.42.1/guide` (207 KB) | 2026-10-06, firmware 0.22.5 |")
o.append("| 2. Framework page | `http://169.254.42.1/framework` | same |")
o.append("| 3. `COGNITUM` USB drive | `/Volumes/COGNITUM` (README.txt, STATUS.txt, launchers, trust installer) | same |")
o.append("| 4. Older guide on the USB drive | `/Volumes/COGNITUM/guide.html` (171 KB) | heading-level differences listed |\n")
o.append("Where this guide disagrees with what the device actually does, see "
         "`01-device-rest-api-reference.md` (section \"Where the documentation and this firmware disagree\").\n")
o.append("---\n\n# Part 1. User Guide (served at /guide)\n")
o.append(g)
o.append("\n---\n\n# Part 2. Framework page (served at /framework)\n")
o.append("Values shown as `…` are filled in by the page's script at load time from `/api/v1/identity`, "
         "`/api/v1/firmware/status`, `/api/v1/network/mesh/status` and `/api/v1/framework/settings`.\n")
o.append(fw)
o.append("\n---\n\n# Part 3. Files on the COGNITUM USB drive\n")
o.append("The drive is a read-only 16 MB FAT32 volume (the device reports the backing image as "
         "`/opt/cognitum/gadget.img`, 33,554,432 bytes, label `COGNITUM`).\n")
o.append("| File | Size | Purpose |\n|---|---|---|")
for f, s, p in [("README.txt", 2851, "Overview and quick start"), ("STATUS.txt", 1642, "Device identity and hardware details"),
                ("guide.html", 170660, "Offline copy of the guide"), ("open.html", 8634, "Quick launcher page"),
                ("launch.command / launch.sh / launch.bat", "165 / 215 / 123", "Open guide.html on macOS / Linux / Windows"),
                ("autorun.inf", 73, "Windows autorun entry pointing at launch.bat"),
                ("trust/cognitum-ca.crt, cognitum-ca.pem", "1001 each", "The device's local CA certificate"),
                ("trust/install-trust.command / .sh / .bat", "185 / 2627 / 1103", "Install the CA into the OS trust store")]:
    o.append(f"| `{f}` | {s} | {p} |")
o.append("\n## README.txt\n")
o.append(fence(rd("usb-drive/README.txt"), "text"))
o.append("## STATUS.txt\n")
o.append(fence(rd("usb-drive/STATUS.txt"), "text"))
o.append("Notes on STATUS.txt for this unit: the architecture is reported as `armv7l` with a 32-bit kernel "
         "(`6.12.47+rpt-rpi-v7`), memory 474 MB, storage 14 GB with 4.2 GB used, and the agent version reads `unknown` "
         "(the API reports firmware 0.22.5). It states the MCP protocol version as 2025-03-26, while the device's "
         "`/mcp` endpoint reports 2025-11-25.\n")
o.append("## trust/install-trust.sh\n")
o.append(fence(rd("usb-drive/trust/install-trust.sh"), "bash"))
o.append("## launch.sh\n")
o.append(fence(rd("usb-drive/launch.sh"), "bash"))
o.append("\n---\n\n# Part 4. How the USB-drive guide differs from the live guide\n")
o.append("The copy on the USB drive is an older static build. Compared by section headings:\n")
o.append(f"**Headings only in the live guide ({len(only_dev)}):**\n")
o += [f"- {h.lstrip('# ')}" for h in only_dev] or ["- none"]
o.append(f"\n**Headings only in the USB-drive guide ({len(only_usb)}):**\n")
o += [f"- {h.lstrip('# ')}" for h in only_usb] or ["- none"]
o.append("")
open(os.path.join(D, "02-device-user-guide.md"), "w").write("\n".join(o))
print("02 written", len("\n".join(o)))

# ------------------------------------------------------------------ 03 MCP reference
tools = js("mcp/tools_list_full.json")["result"]["tools"]
tdef = {t["name"] for t in js("mcp/tools_list_default.json")["result"]["tools"]}
tmin = {t["name"] for t in js("mcp/tools_list_minimal.json")["result"]["tools"]}
eps = json.loads(rd("mcp/guide_endpoints.txt"))
ep_by_tool = {e["mcpTool"]: e for e in eps["endpoints"]}
results = js("mcp/tool_call_results.json")
overview = json.loads(rd("mcp/guide_overview.txt"))
groups = json.loads(rd("mcp/guide_groups.txt"))

m = []
m.append("# Cognitum Seed: on-device MCP server reference\n")
m.append("The Seed runs a Model Context Protocol server so AI assistants can call it directly. This file lists "
         "everything that server advertises, as returned by the device (firmware 0.22.5) on 2026-10-06, plus what "
         "happened when the read-only tools were actually called.\n")
m.append("## Summary\n")
m.append("- **Endpoint:** `POST http://169.254.42.1/mcp` (USB) or `POST https://169.254.42.1:8443/mcp`. JSON-RPC 2.0, \"Streamable HTTP\" transport.")
m.append("- **Protocol version reported:** `2025-11-25`. Server name `cognitum-seed`, version `0.22.5`.")
m.append("- **Session:** the `initialize` response sets an `Mcp-Session-Id` header (for example `mcp-f255f18e425f66e2`) that the client echoes on later requests.")
m.append(f"- **Tools advertised:** {len(tools)} at `full` scope, {len(tdef)} at `default`, {len(tmin)} at `minimal`. "
         "The device's own text says 114 / 24 / 18; the difference is the 16 `seed.cogs.*`, `seed.framework.*`, "
         "`seed.sensor.snapshot` and `seed.rvf.query` tools, which are advertised in every scope.")
m.append("- **Resources:** 9. **Resource templates:** 3. **Prompts:** 3.")
m.append("- **Important limitation found by testing:** of the 72 parameterless read-only tools called at full scope, "
         f"{sum(1 for v in results.values() if 'proxy_pending' in v['response'])} returned a placeholder "
         "(`\"status\":\"proxy_pending\"`) and "
         f"{sum(1 for v in results.values() if 'denied by policy' in v['response'])} were refused by policy. "
         "For sensor, coherence, thermal, cognitive, boundary and firmware data, use the REST API instead.\n")
m.append("## Connecting\n")
m.append("From Claude Code (the device's own recipe):\n")
m.append(fence('claude mcp add cognitum-seed --transport http \\\n  --header "Authorization: Bearer <token>" \\\n  http://169.254.42.1/mcp\nclaude mcp list', "bash"))
m.append("Raw handshake:\n")
m.append(fence('''# 1. initialize, choosing a tool scope (default | full | minimal)
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" \\
  -d '{"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"my-client","version":"1.0"},"capabilities":{"experimental":{"cognitum":{"toolScope":"full"}}}}}'
# 2. confirm
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id from step 1>" \\
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
# 3. list and call tools
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id>" \\
  -d '{"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}'
curl -s -X POST http://169.254.42.1/mcp -H "Content-Type: application/json" -H "Mcp-Session-Id: <id>" \\
  -d '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"seed.device.status","arguments":{}}}\'''', "bash"))
m.append("`initialize` response captured:\n")
m.append(fence(pj(rd("mcp/initialize_full.json"))))
m.append("`GET /mcp` returns a hint instead of an error:\n")
m.append(fence(pj(rd("api2/_mcp.body"))))
m.append("## Auth classes\n")
m.append("| Class | Meaning (device's text) |\n|---|---|")
for k, v in overview["authClasses"].items():
    m.append(f"| `{k}` | {v} |")
m.append("\nPolicy in force on this device (from `seed.device.security`):\n")
m.append(fence(pj(results["seed.device.security"]["response"])))
m.append("Tools outside `allowedGroups` are refused with JSON-RPC error `-32001` \"Tool denied by policy\", for example:\n")
den = next(v["response"] for v in results.values() if "denied by policy" in v["response"])
m.append(fence(pj(den)))
m.append("## Device description returned by `seed.guide.overview`\n")
m.append(fence(pj(rd("mcp/guide_overview.txt"), 6000)))
m.append("## Tool groups\n")
m.append("| Group | Label | Auth tier | Tools (full) | Tools (default) | Description |\n|---|---|---|---|---|---|")
for gr in groups["groups"]:
    m.append(f"| `{gr['group']}` | {gr['label']} | {gr['authTier']} | {gr['fullScopeTools']} | {gr['defaultScopeTools']} | {gr.get('description','')} |")
m.append("\nDeprecated aliases still listed by the device:\n")
m.append("| Legacy tool | Use instead |\n|---|---|")
for a in eps["deprecatedAliases"]:
    m.append(f"| `{a['legacyTool']}` | `{a['canonicalTool']}` |")

m.append("\n## All tools\n")
m.append("`Scopes` shows where the tool is advertised (F = full, D = default, M = minimal). `REST` is the endpoint the "
         "device says the tool maps to. `Result when called` is what the tool returned on this device with empty "
         "arguments; `-` means it was not called because it takes required arguments or changes state.\n")
bygroup = {}
for t in tools:
    bygroup.setdefault(".".join(t["name"].split(".")[:2]), []).append(t)
for gname, ts in bygroup.items():
    m.append(f"### {gname}.*\n")
    m.append("| Tool | Auth class | Read-only | Destructive | Scopes | REST | Description |\n|---|---|---|---|---|---|---|")
    for t in ts:
        a = t["annotations"]; e = ep_by_tool.get(t["name"], {})
        rest = f"`{e['method']} {e['path']}`" if e and e.get("method") not in (None, "--") else (re.search(r"mirrors ([^)]+)\)", t["description"]).group(1) if "mirrors" in t["description"] else "")
        if rest and not rest.startswith("`"):
            rest = f"`{rest}`"
        sc = "F" + ("D" if t["name"] in tdef else "") + ("M" if t["name"] in tmin else "")
        m.append(f"| `{t['name']}` | {a.get('authClass')} | {'yes' if a.get('readOnlyHint') else 'no'} | {'yes' if a.get('destructiveHint') else 'no'} | {sc} | {rest} | {t['description']} |")
    m.append("")
    for t in ts:
        props = t["inputSchema"].get("properties") or {}
        r = results.get(t["name"])
        if not props and not r:
            continue
        m.append(f"#### {t['name']}\n")
        if props:
            m.append("Input schema:\n")
            m.append(fence(json.dumps(t["inputSchema"], indent=2)))
        if r:
            resp = r["response"]
            kind = "placeholder (not implemented over MCP yet)" if "proxy_pending" in resp else "refused by policy" if "denied by policy" in resp else "result"
            m.append(f"Result when called with `{{}}` ({kind}):\n")
            m.append(fence(pj(resp, 1200)))
m.append("## Resources\n")
m.append("| URI | Name | Description |\n|---|---|---|")
for r in js("mcp/resources_full.json")["result"]["resources"]:
    m.append(f"| `{r['uri']}` | {r['name']} | {r['description']} |")
m.append("\nTemplates:\n\n| URI template | Name | Description |\n|---|---|---|")
for r in js("mcp/resource_templates_full.json")["result"]["resourceTemplates"]:
    m.append(f"| `{r['uriTemplate']}` | {r['name']} | {r['description']} |")
m.append("\nContents returned by `resources/read`:\n")
for f in sorted(glob.glob(os.path.join(RAW, "mcp", "resource_*.json"))):
    if "templates" in f or f.endswith("resources_full.json"):
        continue
    c = json.load(open(f))["result"]["contents"][0]
    m.append(f"`{c['uri']}`\n")
    m.append(fence(pj(c["text"], 1500)))
m.append("## Prompts\n")
m.append("| Prompt | Arguments | Description |\n|---|---|---|")
for p in js("mcp/prompts_full.json")["result"]["prompts"]:
    args = ", ".join(f"`{a['name']}`{' (required)' if a.get('required') else ''}: {a['description']}" for a in p["arguments"]) or "none"
    m.append(f"| `{p['name']}` | {args} | {p['description']} |")
m.append("\nText each prompt expands to (`prompts/get`):\n")
for f in sorted(glob.glob(os.path.join(RAW, "mcp", "prompt_*.json"))):
    r = json.load(open(f))["result"]
    m.append(f"- **{os.path.basename(f)[7:-5]}**: {r['messages'][0]['content']['text']}")
m.append("\n## Built-in tutorials (`seed.guide.tutorials`)\n")
m.append("The device ships step-by-step tool sequences for ten workflows. There is none for presence, cogs, WiFi, mesh or ESP32.\n")
for f in sorted(glob.glob(os.path.join(RAW, "mcp", "tutorial_*.txt"))):
    t = json.loads(open(f).read())
    name = os.path.basename(f)[9:-4]
    m.append(f"### Workflow: {name}\n")
    if t.get("description"):
        m.append(t["description"] + "\n")
    m.append("| Step | Tool | Arguments | Expected result | Notes |\n|---|---|---|---|---|")
    for s in t.get("steps", []):
        m.append(f"| {s['step']} | `{s['tool']}` | `{json.dumps(s['args'])}` | {s['expectedResult']} | {s['notes']} |")
    m.append("")
m.append("## Built-in concept explanations (`seed.guide.explain`)\n")
m.append("The device knows these 15 concepts. Asking about anything else (epoch, fragility, drift, presence, CSI, cog ...) returns `unknown_concept`.\n")
for f in sorted(glob.glob(os.path.join(RAW, "mcp", "explain_*.txt"))):
    t = json.loads(open(f).read())
    m.append(f"### {t['concept']}\n")
    m.append(t["explanation"] + "\n")
    m.append("Related tools: " + ", ".join(f"`{x}`" for x in t.get("relatedTools", [])) + "\n")
m.append("## Complete endpoint index returned by `seed.guide.endpoints`\n")
m.append("| # | Group | MCP tool | Method | Path | Auth class | Scope | Description |\n|---|---|---|---|---|---|---|---|")
for e in eps["endpoints"]:
    m.append(f"| {e['number']} | {e['group']} | `{e['mcpTool']}` | {e['method']} | `{e['path']}` | {e['authClass']} | {e['scope']} | {e['description']} |")
m.append("")
open(os.path.join(D, "03-device-mcp-reference.md"), "w").write("\n".join(m))
print("03 written", len("\n".join(m)))

# ------------------------------------------------------------------ 04 cog store + ESP32
cat = js("cogs_catalog.json")
cogs = cat["cogs"]
st = convert(os.path.join(RAW, "dev_store.html"))
wiz = st[st.index("ESP32 Hardware Setup"):] if "ESP32 Hardware Setup" in st else ""
c = []
c.append("# Cognitum Seed: Cog Store and ESP32 sensor setup\n")
c.append("\"Cogs\" are installable application modules that run on the Seed and consume its sensor stream. This file "
         "documents the Cog Store page served by the device (`/store`), the catalog embedded in it, the cog API, and the "
         "ESP32 setup wizard that the same page contains. Captured from firmware 0.22.5 on 2026-10-06.\n")
c.append("## What matters for presence detection\n")
c.append("- **Nearly every cog needs an ESP32-S3.** Of the 80 catalog entries, "
         f"{sum(1 for x in cogs if x['hw'].startswith('ESP32'))} list `ESP32-S3` as required hardware; "
         f"{sum(1 for x in cogs if not x['hw'].startswith('ESP32'))} need none (they work on the vector store or network).")
c.append("- **Cogs are downloaded from the cloud**, so the Seed must be on WiFi first. On this device `POST /apps/install` "
         "returned 503 because it has no internet.")
c.append("- **The cog to use is `presence-field`, not `presence`.** The catalog embedded in the device page has 80 entries "
         "and the live cloud registry has 107 (`https://storage.googleapis.com/cognitum-apps/app-registry.json`, saved in "
         "`docs/raw/website/gcs/`). Neither contains the ID `presence`, although the API explorer's install example and "
         "the wizard text both use it. The live registry does contain `presence-field` v0.1.1; its entry is reproduced below.")
c.append("- **No cog is installed on this device** (`GET /apps` returns an empty list).\n")
reg = json.load(open(os.path.join(RAW, "website", "gcs", "app-registry.json")))
pf = next(x for x in reg["cogs"] if x["id"] == "presence-field")
c.append("## The `presence-field` cog (from the live registry)\n")
c.append(f"Registry version `{reg.get('version')}`, updated `{reg.get('updated')}`, {len(reg['cogs'])} cogs. "
         "This entry is not in the catalog embedded in firmware 0.22.5's store page.\n")
c.append(f"- **Name:** {pf['name']}, version {pf['version']}, category `{pf['category']}`, difficulty {pf['difficulty']}")
c.append(f"- **Binary:** {pf['binary_size']:,} bytes, SHA-256 `{pf['sha256']}`")
c.append(f"- **CSI packet types consumed:** {', '.join(pf['csi_packet_types'])}")
c.append(f"- **Description:** {pf['description']}\n")
c.append("| Key | Label | Type | Default | Range | Description |\n|---|---|---|---|---|---|")
for f in pf["config"]:
    c.append(f"| `{f['key']}` | {f['label']} | {f['type']} | {f['default']} {f.get('unit','')} | {f.get('min','')} to {f.get('max','')} | {f['description']} |")
c.append("\nOther presence-related IDs in the live registry: " + ", ".join(f"`{x['id']}`" for x in reg["cogs"] if re.search("presen|occup", x["id"]) and x["id"] != "presence-field") + ".\n")
c.append("The full 107-cog registry with every config schema is reproduced in `10-website-seed-product.md` (Appendix K). "
         "Field reports and the cog's design notes are in `22-support-firmware-plugin-cogs.md`.\n")
c.append("## Cog API\n")
c.append("| Method | Path | Purpose | Observed on this device |\n|---|---|---|---|")
rows = [("GET", "/api/v1/apps", "List installed cogs with status and PID", '`{"installed":[],"count":0}`'),
        ("GET", "/api/v1/apps/available", "Browse the cloud registry", '`{"error":"could not fetch registry"}` (offline)'),
        ("POST", "/api/v1/apps/install", 'Install by ID, body `{"id":"<cog id>"}`. Saved to `/var/lib/cognitum/apps/{id}/`', "503, `binary:false`, DNS failure for `storage.googleapis.com`"),
        ("POST", "/api/v1/apps/{id}/start", "Start an installed cog", "404 `cog 'presence' not installed`"),
        ("POST", "/api/v1/apps/{id}/stop", "Stop a running cog", '200 `{"id":"presence","status":"not_running"}`'),
        ("GET", "/api/v1/apps/{id}/config", "Effective configuration", '`{"id":"presence","interval":10,"threshold":2.5,"enabled":true}` (same defaults for any ID)'),
        ("PUT", "/api/v1/apps/{id}/config", "Write configuration (from MCP tool `seed.cogs.config_set`)", "not called"),
        ("GET", "/api/v1/apps/{id}/logs", "Recent stdout/stderr lines", '`{"errors":[],"id":"presence","output":[]}`'),
        ("POST", "/api/v1/apps/{id}/console", "Run an `allowed_commands` entry (from MCP tool `seed.cogs.console`)", "not called"),
        ("DELETE", "/api/v1/apps/{id}", "Uninstall", "not called"),
        ("GET", "/api/v1/csi/nodes", "ESP32 CSI nodes seen by the Seed (polled by the wizard)", "404 on this firmware")]
for r in rows:
    c.append(f"| {r[0]} | `{r[1]}` | {r[2]} | {r[3]} |")
c.append("\nThe same operations exist as MCP tools `seed.cogs.list`, `available`, `install`, `start`, `stop`, `logs`, "
         "`config_get`, `config_set`, `console`, `uninstall`.\n")
c.append("Install logic in the page script, in order: (1) refuse if the ID is not in the registry, (2) check "
         "`/api/v1/wifi/status` and warn \"WiFi required to install cogs\" if not connected, (3) `POST /apps/install`, "
         "(4) treat `binary: false` or a non-200 status as failure and show the device's `error` and `reason`.\n")
c.append("Source code link pattern used by the page: `https://github.com/<repo>/tree/main/src/cogs/<id>` "
         "(all entries use repo `cognitum-one/cogs`).\n")
c.append("## Featured cogs on the store page\n")
c.append("| Cog | Description shown |\n|---|---|")
for x in cogs:
    if x["featured"]:
        c.append(f"| {x['name']} (`{x['id']}`) | {x['desc']} |")
c.append("\n## Catalog embedded in the page (80 entries)\n")
c.append("The page header says \"88 cogs\" for the cloud registry and \"Showing 66 cogs\" in its static markup; the embedded "
         "array has 80 entries, with `occupancy-zones` appearing twice (versions 2.1.0 and 1.8.0).\n")
labels = cat["CAT_TAB_LABELS"]
order = list(dict.fromkeys(x["cat"] for x in cogs))
for k in order:
    lst = [x for x in cogs if x["cat"] == k]
    c.append(f"### {labels.get(k, k)} ({len(lst)})\n")
    c.append("| ID | Name | Version | Size (KB) | Difficulty | Hardware | Input | Events emitted | Description |\n|---|---|---|---|---|---|---|---|---|")
    for x in lst:
        c.append(f"| `{x['id']}` | {x['name']} | {x['ver']} | {x['size']} | {x['diff']} | {x['hw']} | {x['input']} | {', '.join('`'+e+'`' for e in x['events'])} | {x['full']} |")
    c.append("")
c.append("## Cog configuration fields\n")
c.append("The \"Configure Cog\" dialog offers a fixed set of fields per category (from the page script):\n")
for k, fields in cat["CONFIG_FIELDS"].items():
    c.append(f"### {labels.get(k, k)}\n")
    c.append("| Key | Label | Type | Options / range | Default |\n|---|---|---|---|---|")
    for f in fields:
        rng = ", ".join(f["options"]) if "options" in f else (f"{f['min']} to {f['max']} step {f['step']}" if "min" in f else "")
        c.append(f"| `{f['key']}` | {f['label']} | {f['type']} | {rng} | {f['def']} |")
    c.append("")
c.append("## ESP32 Hardware Setup wizard (verbatim from the store page)\n")
c.append("The wizard has five steps: Hardware, Download, Install tools, Flash, Verify. Firmware links in the page:\n")
c.append("- 8 MB boards: <https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-v0.6.3.bin>")
c.append("- 4 MB boards: <https://storage.googleapis.com/cognitum-apps/firmware/esp32/v0.6.3/cognitum-esp32s3-4mb-v0.6.3.bin>")
c.append("- Browser flasher: <https://espressif.github.io/esptool-js/>")
c.append("- Upstream source: <https://github.com/ruvnet/RuView>\n")
c.append("The device's MCP resource `cognitum://firmware/esp32/latest` returns:\n")
c.append(fence(pj(json.load(open(os.path.join(RAW, "mcp", [f for f in os.listdir(os.path.join(RAW, "mcp")) if f.startswith("resource_cognitum_firmware")][0])))["result"]["contents"][0]["text"])))
c.append("Wizard text:\n")
wiz = re.sub(r"(?m)^(py -m pip .*|brew install .*|python3 -m pip .*|sudo usermod .*|esptool --chip .*)$", lambda mm: "```bash\n" + mm.group(1) + "\n```", wiz)
c.append(wiz)
c.append("\n## How the ESP32 reaches the Seed\n")
c.append("Three settings on the device describe the intended data path:\n")
c.append("- The wizard: the ESP32 \"ships every CSI frame it sees over UART (115200 baud) to the host (this seed)\"; "
         "\"Connect it to a USB port on the seed (or pipe over the network with `esp32-uart-to-udp-bridge.py` for development)\".")
c.append("- `GET /api/v1/sensor/config` on this unit: `\"coprocessor\":{\"baud_rate\":115200,\"device\":\"/dev/ttyACM0\",\"enabled\":false,\"expected_channels\":0}`.")
c.append("- `GET /api/v1/framework/settings`: `\"sensor_source\":\"auto\"` (\"probe UDP, fall back to seed-stream\") and `\"esp32_udp_port\":5006`.\n")
c.append("Practical consequence: the Seed (a Pi Zero 2 W) has one data USB port, and that port is the one plugged into "
         "your Mac. Attaching the ESP32 to the Seed's USB port therefore conflicts with using USB networking at the same "
         "time; the alternatives the device text gives are the UDP path on port 5006 or running the Seed over WiFi. "
         "Port 5006 was closed over TCP on the USB interface (UDP was not probed). Which arrangement Cognitum intends "
         "for a single-Seed setup is not stated on the device.\n")
open(os.path.join(D, "04-cog-store-and-esp32.md"), "w").write("\n".join(c))
print("04 written", len("\n".join(c)))
