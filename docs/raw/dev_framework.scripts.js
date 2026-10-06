
// ── MCP client (Streamable HTTP) ────────────────────────────────────
const MCP_PATH = '/mcp';
let _rpcId = 1;
let _initialized = false;
// Captured from `initialize` response; echoed on every subsequent
// request per MCP Streamable HTTP, Session Management.
let _mcpSessionId = null;

function _mcpHeaders() {
  const h = { 'Content-Type': 'application/json' };
  if (_mcpSessionId) h['Mcp-Session-Id'] = _mcpSessionId;
  return h;
}

function _captureSession(r) {
  // Browser only exposes headers listed in Access-Control-Expose-Headers
  // (the seed sets that since v0.21.x). On same-origin fetches the
  // header is always readable. Accept the legacy alias too during the
  // v0.21.x deprecation window.
  const sid = r.headers.get('Mcp-Session-Id') || r.headers.get('X-MCP-Session');
  if (sid && !_mcpSessionId) _mcpSessionId = sid;
}

async function rpc(method, params) {
  const id = _rpcId++;
  const r = await fetch(MCP_PATH, {
    method: 'POST',
    headers: _mcpHeaders(),
    body: JSON.stringify({ jsonrpc: '2.0', id, method, params: params || {} }),
  });
  _captureSession(r);
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  const d = await r.json();
  if (d.error) throw new Error(d.error.message + ' (' + d.error.code + ')');
  return d.result;
}

async function notify(method, params) {
  const r = await fetch(MCP_PATH, {
    method: 'POST',
    headers: _mcpHeaders(),
    body: JSON.stringify({ jsonrpc: '2.0', method, params: params || {} }),
  });
  _captureSession(r);
}

async function ensureInit() {
  if (_initialized) return;
  await rpc('initialize', {
    protocolVersion: '2025-11-25',
    clientInfo: { name: 'cognitum-framework', version: '1.0' },
    capabilities: {},
  });
  await notify('notifications/initialized', {});
  _initialized = true;
}

async function callTool(name, args) {
  await ensureInit();
  const r = await rpc('tools/call', { name, arguments: args || {} });
  const t = r?.content?.[0]?.text;
  if (typeof t === 'string') {
    try { return JSON.parse(t); } catch { return { _raw: t }; }
  }
  return r;
}

// ── UI helpers ──────────────────────────────────────────────────────
function copyText(elId, btn) {
  const el = document.getElementById(elId);
  navigator.clipboard.writeText(el.textContent.trim()).then(() => {
    const old = btn.textContent;
    btn.textContent = 'Copied';
    setTimeout(() => { btn.textContent = old; }, 1200);
  });
}

function setDot(id, cls, label) {
  const wrap = document.getElementById(id);
  if (!wrap) return;
  const dot = wrap.querySelector('.dot');
  const txt = wrap.querySelector('span:last-child');
  dot.className = 'dot ' + cls;
  if (txt) txt.textContent = label;
}

function setVal(id, val) {
  const el = document.getElementById(id);
  if (el) el.textContent = (val == null || val === '') ? '—' : String(val);
}

// ── Boot ────────────────────────────────────────────────────────────
async function loadIdentity() {
  try {
    const id = await callTool('seed.framework.identity', {});
    setVal('kvDeviceId', id.device_id);
    setVal('kvFirmware', id.firmware_version);
    setVal('kvPaired', id.paired ? 'yes' : 'no');
    setVal('kvPubKey', (id.public_key || '').replace(/-----[^-]+-----/g, '').replace(/\s+/g, '').slice(0, 64) + (id.public_key && id.public_key.length > 64 ? '…' : ''));
    setVal('footerVer', 'firmware ' + (id.firmware_version || '?'));
  } catch (e) {
    setVal('kvDeviceId', '(error: ' + e.message + ')');
  }
}

async function loadEsp32() {
  try {
    const u = await callTool('seed.framework.esp32_flash_url', {});
    setVal('esp32Ver', u.version);
    const a = document.getElementById('esp32Url');
    a.href = u.url; a.textContent = u.url;
  } catch (e) {
    setVal('esp32Ver', '(error)');
  }
}

async function loadMesh() {
  try {
    const m = await callTool('seed.framework.mesh_status', {});
    setVal('meshAuto', m.auto_mesh ? 'on' : 'off');
    setVal('meshPeers', (m.peer_count != null ? m.peer_count : (m.peers || []).length));
    setVal('meshPass', m.has_mesh_password ? 'yes' : 'no');
  } catch (e) { setVal('meshAuto', '(error)'); }
}

async function loadFirmware() {
  try {
    const f = await callTool('seed.framework.firmware_status', {});
    setVal('fwVer', f.firmware_version);
    setVal('fwSlot', f.active_slot);
    setVal('fwBoot', f.boot_count);
  } catch (e) { setVal('fwVer', '(error)'); }
}

async function testMcp() {
  setDot('mcpStatus', '', 'testing…');
  const out = document.getElementById('testOut');
  out.style.display = 'block';
  out.textContent = '';
  try {
    await ensureInit();
    const r = await rpc('tools/list', {});
    const tools = r.tools || [];
    const cogs = tools.filter(t => t.name.startsWith('seed.cogs.')).length;
    const fw = tools.filter(t => t.name.startsWith('seed.framework.')).length;
    setDot('mcpStatus', 'good', `OK — ${tools.length} tools (${cogs} cogs, ${fw} framework)`);
    out.textContent = tools.map(t => `  ${t.name.padEnd(32)} ${t.description || ''}`).join('\n');
  } catch (e) {
    setDot('mcpStatus', 'bad', 'failed: ' + e.message);
  }
}

// ── rvlite demo ─────────────────────────────────────────────────────
let _rvliteMod = null;
async function loadRvlite() {
  if (_rvliteMod) return _rvliteMod;
  _rvliteMod = await import('/static/wasm/rvlite.js');
  if (typeof _rvliteMod.default === 'function') {
    await _rvliteMod.default('/static/wasm/rvlite_bg.wasm');
  }
  return _rvliteMod;
}

async function rvliteDemo() {
  setDot('rvliteStatus', '', 'loading…');
  const out = document.getElementById('rvliteOut');
  out.style.display = 'block';
  out.textContent = '';
  try {
    const mod = await loadRvlite();
    const summary = [];
    summary.push('rvlite WASM loaded — exports: ' + Object.keys(mod).filter(k => !k.startsWith('__')).join(', '));
    const RvLite = mod.RvLite;
    if (!RvLite) throw new Error('RvLite export missing');
    const cfg = new mod.RvLiteConfig(4);
    const db = new RvLite(cfg);
    summary.push('RvLite instance created');
    if (typeof db.init_storage === 'function') db.init_storage('cognitum-framework');
    summary.push('len before insert: ' + (typeof db.len === 'function' ? db.len() : '(no len)'));
    if (typeof db.insert_with_id === 'function') {
      db.insert_with_id('demo:1', new Float32Array([0.1, 0.2, 0.3, 0.4]));
      summary.push('inserted demo:1 (4-d)');
      summary.push('len after insert: ' + db.len());
      if (typeof db.search === 'function') {
        const hits = db.search(new Float32Array([0.1, 0.2, 0.3, 0.4]), 1);
        summary.push('search → ' + JSON.stringify(hits).slice(0, 240));
      }
    }
    if (typeof db.get_features === 'function') {
      summary.push('features: ' + JSON.stringify(db.get_features()).slice(0, 200));
    }
    if (typeof db.get_version === 'function') {
      summary.push('version: ' + db.get_version());
    }
    out.textContent = summary.join('\n');
    setDot('rvliteStatus', 'good', 'loaded · ready');
  } catch (e) {
    out.textContent = 'error: ' + e.message;
    setDot('rvliteStatus', 'bad', 'failed: ' + e.message);
  }
}

// ── rulake demo ─────────────────────────────────────────────────────
let _rulakeMod = null;
async function loadRulake() {
  if (_rulakeMod) return _rulakeMod;
  _rulakeMod = await import('/static/wasm/rulake_wasm.js');
  if (typeof _rulakeMod.default === 'function') {
    await _rulakeMod.default('/static/wasm/rulake_wasm_bg.wasm');
  }
  return _rulakeMod;
}

async function rulakeDemo() {
  setDot('rulakeStatus', '', 'loading…');
  const out = document.getElementById('rulakeOut');
  out.style.display = 'block';
  out.textContent = '';
  try {
    const m = await loadRulake();
    const summary = [];
    summary.push('rulake WASM loaded — exports: ' + Object.keys(m).filter(k => !k.startsWith('__')).join(', '));
    if (typeof m.buildInfo === 'function') summary.push('buildInfo: ' + m.buildInfo());
    if (typeof m.formatVersion === 'function') summary.push('formatVersion: ' + m.formatVersion());
    if (typeof m.searchBruteForceL2 === 'function') {
      const vectors = new Float32Array([0.1,0,0,0, 0,0.1,0,0, 0,0,0.1,0, 0,0,0,0.1]);
      const ids = new Float64Array([10, 20, 30, 40]);
      const query = new Float32Array([0, 0.1, 0, 0]);
      const hits = m.searchBruteForceL2(vectors, ids, 4, query, 2);
      summary.push('searchBruteForceL2 (exact, k=2): ' + JSON.stringify(hits).slice(0, 240));
    }
    if (typeof m.computeWitness === 'function') {
      const w = m.computeWitness('demo:bundle', 4, 0n, 1, { Num: 1 });
      summary.push('computeWitness("demo:bundle", dim=4, gen=Num(1)) → ' + w);
    }
    out.textContent = summary.join('\n');
    setDot('rulakeStatus', 'good', 'loaded · exact kNN + witnesses ready');
  } catch (e) {
    out.textContent = 'error: ' + e.message;
    setDot('rulakeStatus', 'bad', 'failed: ' + e.message);
  }
}

// ── Settings ────────────────────────────────────────────────────────
async function saveSettings() {
  const s = document.getElementById('settingsStatus');
  s.textContent = 'saving…';
  try {
    const payload = {
      sensor_source: document.getElementById('setSource').value,
      pair_window: document.getElementById('setPairWin').value,
      auto_update: document.getElementById('setAutoUpdate').value === 'true',
    };
    localStorage.setItem('cognitum.settings', JSON.stringify(payload));
    const r = await fetch('/api/v1/framework/settings', {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (r.ok) {
      const j = await r.json();
      s.textContent = 'saved → ' + (j.path || j.saved);
    } else if (r.status === 401) {
      s.textContent = 'saved locally — pair the seed to persist server-side';
    } else {
      s.textContent = `server returned ${r.status} (saved locally)`;
    }
  } catch (e) {
    s.textContent = 'error: ' + e.message;
  }
}

async function loadServerSettings() {
  try {
    const r = await fetch('/api/v1/framework/settings');
    if (!r.ok) return;
    const j = await r.json();
    if (j.sensor_source) document.getElementById('setSource').value = j.sensor_source;
    if (j.pair_window) document.getElementById('setPairWin').value = j.pair_window;
    if (j.auto_update != null) document.getElementById('setAutoUpdate').value = j.auto_update ? 'true' : 'false';
  } catch {}
}

document.getElementById('mcpUrl').textContent = `${location.origin}${MCP_PATH}`;

try {
  const sv = JSON.parse(localStorage.getItem('cognitum.settings') || '{}');
  if (sv.sensor_source) document.getElementById('setSource').value = sv.sensor_source;
  if (sv.pair_window) document.getElementById('setPairWin').value = sv.pair_window;
  if (sv.auto_update != null) document.getElementById('setAutoUpdate').value = sv.auto_update ? 'true' : 'false';
} catch {}

loadIdentity();
loadEsp32();
loadMesh();
loadFirmware();
loadServerSettings();
