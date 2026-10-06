
if(typeof BASE==='undefined')var BASE='';
function netHdr(){var h={};var tk=localStorage.getItem('cognitum_token');if(tk)h['Authorization']='Bearer '+tk;return h;}
function netFetch(path,opts){var o=opts||{};o.headers=Object.assign(netHdr(),o.headers||{});return fetch(BASE+path,o);}
async function netRefreshAll(){
  try{
    const r=await netFetch('/api/v1/network/status');const d=await r.json();
    // AP
    const apOn=d.setup_wifi&&d.setup_wifi.active;
    document.getElementById('noBadgeAp').textContent=apOn?'Active':'Inactive';
    document.getElementById('noBadgeAp').style.background=apOn?'var(--green-d)':'var(--amber-d)';
    document.getElementById('noBadgeAp').style.color=apOn?'var(--green)':'var(--amber)';
    document.getElementById('noApDetail').textContent=apOn?'Broadcasting on 192.168.4.1':'Not running';
    document.getElementById('noApEnableBtn').style.display=apOn?'none':'';
    document.getElementById('noApDisableBtn').style.display=apOn?'':'none';
    // WiFi
    const wOn=d.wifi&&d.wifi.connected;
    document.getElementById('noBadgeWifi').textContent=wOn?'Connected':'Disconnected';
    document.getElementById('noBadgeWifi').style.background=wOn?'var(--green-d)':'var(--red-d)';
    document.getElementById('noBadgeWifi').style.color=wOn?'var(--green)':'var(--red)';
    document.getElementById('noWifiDetail').textContent=wOn?(d.wifi.ssid+' ('+d.wifi.ip+')'):'Not connected';
    // USB
    const uOn=d.usb&&d.usb.connected;
    document.getElementById('noBadgeUsb').textContent=uOn?'Connected':'Disconnected';
    document.getElementById('noBadgeUsb').style.background=uOn?'var(--green-d)':'var(--red-d)';
    document.getElementById('noBadgeUsb').style.color=uOn?'var(--green)':'var(--red)';
    document.getElementById('noUsbDetail').textContent=uOn?d.usb.ip:'Cable not detected';
    // Internet — API check is unreliable (DNS resolver may be missing).
    // Infer: if WiFi connected to a real network (not our own AP IP), likely has internet.
    let iOn=d.internet;
    if(!iOn&&wOn&&d.wifi.ip&&!d.wifi.ip.startsWith('192.168.4.')){iOn=true;}
    document.getElementById('noBadgeInet').textContent=iOn?'Online':'Offline';
    document.getElementById('noBadgeInet').style.background=iOn?'var(--green-d)':'var(--red-d)';
    document.getElementById('noBadgeInet').style.color=iOn?'var(--green)':'var(--red)';
    document.getElementById('noInetDetail').textContent=iOn?(wOn?'Via '+d.wifi.ssid:'Connected'):'No internet access';
  }catch(e){}
  // Mesh status
  try{
    const mr=await netFetch('/api/v1/network/mesh/status');const md=await mr.json();
    document.getElementById('noMeshStatus').textContent=md.peer_count>0?('In mesh with '+md.peer_count+' peer(s)'):'Not in a mesh';
    document.getElementById('noMeshAutoBtn').textContent=md.auto_mesh?'Disable Auto-Mesh':'Enable Auto-Mesh';
  }catch(e){}
}
async function noApToggle(action){
  const btn=document.getElementById(action==='enable'?'noApEnableBtn':'noApDisableBtn');
  const detail=document.getElementById('noApDetail');
  const origText=btn.textContent;
  btn.textContent=action==='enable'?'Starting AP...':'Stopping AP...';
  btn.style.opacity='0.6';btn.disabled=true;
  detail.textContent=action==='enable'?'Starting hostapd + dnsmasq...':'Shutting down AP...';
  var failed=false;
  try{
    const r=await netFetch('/api/v1/network/setup-wifi/'+action,{method:'POST'});
    const d=await r.json();
    if(!r.ok){
      failed=true;
      var msg=d.error||'Failed';
      if(r.status===401||r.status===403)msg='Not paired. Connect via USB (169.254.42.1) and pair first, or click Pair in the Pairing section.';
      detail.innerHTML='<span style="color:var(--red);font-size:13px">'+msg+'</span>';
    }
  }catch(e){failed=true;detail.innerHTML='<span style="color:var(--red);font-size:13px">Connection failed: '+e.message+'</span>';}
  btn.textContent=origText;btn.style.opacity='1';btn.disabled=false;
  if(!failed)netRefreshAll();
}
async function noApShowPw(){
  const el=document.getElementById('noApCreds');
  el.style.display=el.style.display==='none'?'block':'none';
  try{const r=await netFetch('/api/v1/network/setup-wifi/credentials');const d=await r.json();
    document.getElementById('noApSSID').textContent=d.ssid||'Enable AP first';
    document.getElementById('noApPW').textContent=d.password||'--';
  }catch(e){document.getElementById('noApSSID').textContent='Enable AP first'}
}
async function noMeshDiscover(){
  document.getElementById('noSeedSummary').textContent='Scanning WiFi for nearby seeds...';
  try{
    const r=await netFetch('/api/v1/network/mesh/discover');const d=await r.json();
    document.getElementById('noSeedCount').textContent=d.count+' seed'+(d.count!==1?'s':'');
    if(d.count>0){
      document.getElementById('noSeedSummary').textContent=d.count+' Cognitum seed'+(d.count!==1?'s':'')+' found nearby';
      const tbl=document.getElementById('noSeedTable');tbl.style.display='';
      tbl.innerHTML='<tr><th style="text-align:left;padding:8px 12px;color:var(--t3);font-size:11px;text-transform:uppercase;letter-spacing:1px">Seed</th><th style="text-align:left;padding:8px 12px;color:var(--t3);font-size:11px;text-transform:uppercase;letter-spacing:1px">Signal</th><th style="padding:8px 12px"></th></tr>';
      d.seeds.forEach(function(s){
        const pct=s.signal_pct||s.signal||'--';
        const bar='<span style="display:inline-block;width:40px;height:8px;background:var(--border);border-radius:4px;margin-right:6px;vertical-align:middle"><span style="display:block;width:'+(typeof pct==='number'?pct:50)+'%;height:100%;background:var(--cyan);border-radius:4px"></span></span>';
        const row=tbl.insertRow();
        row.innerHTML='<td style="padding:10px 12px;font-size:13px">'+(s.ssid||s.device_id||'Unknown')+'</td><td style="padding:10px 12px;font-size:13px">'+bar+(typeof pct==='number'?pct+'%':pct)+'</td><td style="padding:10px 12px;text-align:right">'+(s.joined?'<span style="color:var(--green)">Joined</span>':'<button class="btn btn-sm btn-p" onclick="noMeshJoin(\''+s.ssid+'\')">Join</button>')+'</td>';
      });
    }else{
      document.getElementById('noSeedSummary').textContent='No nearby seeds detected';
      document.getElementById('noSeedTable').style.display='none';
    }
  }catch(e){document.getElementById('noSeedSummary').textContent='Scan failed: '+e.message}
}
async function noMeshJoin(ssid){
  try{await netFetch('/api/v1/network/mesh/join',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ssid:ssid})});noMeshDiscover();netRefreshAll();}catch(e){}
}
async function noMeshAutoToggle(){
  const btn=document.getElementById('noMeshAutoBtn');
  const enabling=btn.textContent.indexOf('Enable')>=0;
  try{await netFetch('/api/v1/network/mesh/auto',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({enabled:enabling})});netRefreshAll();}catch(e){}
}
function noMeshPwToggle(){
  const el=document.getElementById('noMeshPwForm');el.style.display=el.style.display==='none'?'flex':'none';
}
async function noMeshPwSet(){
  const pw=document.getElementById('noMeshPwInput').value;const el=document.getElementById('noMeshPwResult');
  if(!pw){el.style.display='block';el.style.background='var(--red-d)';el.style.color='var(--red)';el.textContent='Enter a password';return}
  try{const r=await netFetch('/api/v1/network/mesh/password',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:pw})});
    el.style.display='block';
    if(r.ok){el.style.background='var(--green-d)';el.style.color='var(--green)';el.textContent='Fleet password set';document.getElementById('noMeshPwForm').style.display='none';}
    else{const d=await r.json();el.style.background='var(--red-d)';el.style.color='var(--red)';el.textContent=d.error||'Failed';}
  }catch(e){el.style.display='block';el.style.background='var(--red-d)';el.style.color='var(--red)';el.textContent='Error: '+e.message}
}
// Auto-refresh after BASE is defined (it's at the bottom of the page)
window.addEventListener('load',function(){setTimeout(netRefreshAll,500);setTimeout(noMeshDiscover,1500);});
document.addEventListener('click',function(e){if(e.target&&e.target.href&&e.target.href.indexOf('network-overview')>=0){setTimeout(netRefreshAll,300);}});

//-----

var BASE='';
var dot=document.getElementById('statusDot');
var txt=document.getElementById('statusText');
var baseInput=document.getElementById('baseInput');
var WIFI_ADDRS=[/*__WIFI_ADDRS__*/];

var CANDIDATES=[];
// HTTP probes first (no cert issues — works on macOS where USB Ethernet may not configure)
CANDIDATES.push({url:'http://169.254.42.1',proto:'http'});
CANDIDATES.push({url:'http://cognitum.local',proto:'http'});
WIFI_ADDRS.forEach(function(ip){CANDIDATES.push({url:'http://'+ip,proto:'http'})});
// HTTPS fallbacks (require cert acceptance)
WIFI_ADDRS.forEach(function(ip){CANDIDATES.push({url:'https://'+ip+':8443',proto:'https'})});
CANDIDATES.push({url:'https://169.254.42.1:8443',proto:'https'});
CANDIDATES.push({url:'https://cognitum.local:8443',proto:'https'});

// When the guide is served from a public origin (e.g., seed.cognitum.one)
// instead of from a seed itself, default the API base + nav links to the
// canonical local seed at http://169.254.42.1. The user can still override
// via the Connect input. Detection: non-private hostname + not localhost.
var __hn=location.hostname;
var __IS_SEED_ORIGIN=(/^169\.254\./.test(__hn)||/^192\.168\./.test(__hn)||/^10\./.test(__hn)||/^172\.(1[6-9]|2[0-9]|3[01])\./.test(__hn)||__hn==='localhost'||__hn==='127.0.0.1'||__hn.endsWith('.local'));
if(!__IS_SEED_ORIGIN){
  var __SEED='http://169.254.42.1';
  document.querySelectorAll('a[href]').forEach(function(a){
    var p=a.getAttribute('href');
    if(!p||p.charAt(0)!=='/'||p.indexOf('//')===0)return;
    a.href=__SEED+p;
  });
  BASE=__SEED;baseInput.value='169.254.42.1';
  dot.className='dot';txt.textContent='Default seed (169.254.42.1) — attach via USB or change above';
  refreshDashboard();
}else if(window.location.protocol==='https:'||window.location.protocol==='http:'){
  BASE=window.location.origin;baseInput.value=window.location.host;
  dot.className='dot on';txt.textContent='Connected';refreshDashboard();
}else{
  txt.textContent='Searching...';var found=false;var probesDone=0;
  function probeGuide(c){var start=Date.now();var done=false;var img=new Image();
    var timer=setTimeout(function(){if(done)return;done=true;probesDone++;
      if(probesDone>=CANDIDATES.length&&!found){dot.className='dot off';txt.textContent='Not found \u2014 enter IP';}},4000);
    img.onload=function(){if(done)return;done=true;clearTimeout(timer);if(!found){found=true;connectWith(c.url);}};
    img.onerror=function(){if(done)return;done=true;clearTimeout(timer);
      if(c.proto==='http'&&Date.now()-start<1500&&!found){found=true;connectWith(c.url);return;}
      probesDone++;if(probesDone>=CANDIDATES.length&&!found){dot.className='dot off';txt.textContent='Not found \u2014 enter IP';}};
    img.src=c.url+'/api/v1/status?_cb='+Date.now();
  }
  CANDIDATES.forEach(probeGuide);
  var retryCount=0;var retryInterval=setInterval(function(){
    if(found||retryCount>=12){clearInterval(retryInterval);return;}retryCount++;probesDone=0;
    CANDIDATES.forEach(function(c){if(c.proto==='http')probeGuide(c);else probesDone++;});
  },5000);
}

function connectWith(url){BASE=url;baseInput.value=url.replace(/^https?:\/\//,'');dot.className='dot on';txt.textContent='Connected';refreshDashboard();}
function connectTo(){var addr=baseInput.value.trim();if(!addr)return;
  if(addr.indexOf('://')===-1)addr='http://'+addr;if(addr.match(/^https:\/\/[^:\/]+$/))addr+=':8443';
  BASE=addr;dot.className='dot';txt.textContent='Connecting...';
  var img=new Image();var start=Date.now();var done=false;
  var timer=setTimeout(function(){if(done)return;done=true;dot.className='dot off';txt.textContent='Timeout';},5000);
  img.onload=function(){if(done)return;done=true;clearTimeout(timer);dot.className='dot on';txt.textContent='Connected';refreshDashboard();};
  img.onerror=function(){if(done)return;done=true;clearTimeout(timer);
    if(Date.now()-start<1500){dot.className='dot on';txt.textContent='Connected';refreshDashboard();}
    else{dot.className='dot off';txt.textContent='Failed \u2014 check IP or accept cert';}};
  img.src=BASE+'/api/v1/status?_cb='+Date.now();
}
baseInput.addEventListener('keydown',function(e){if(e.key==='Enter')connectTo();});

function setActive(el){document.querySelectorAll('.nav-link').forEach(function(n){n.classList.remove('active')});el.classList.add('active');}
function toggleTry(h){h.nextElementSibling.classList.toggle('open');h.classList.toggle('open');}
function openTry(btn){var h=btn.closest('.try-h');if(h){var b=h.nextElementSibling;if(b&&!b.classList.contains('open')){b.classList.add('open');h.classList.add('open');}}}

function apiCall(path,outId,method,body){
  var el=document.getElementById(outId);
  if(!BASE){el.className='try-out error';el.textContent='Not connected. Enter IP in the top bar and click Connect.';return;}
  el.className='try-out loading';el.textContent='Loading...';
  var xhr=new XMLHttpRequest();xhr.timeout=10000;xhr.open(method||'GET',BASE+path,true);
  if(body)xhr.setRequestHeader('Content-Type','application/json');
  var token=localStorage.getItem('cognitum_token');
  if(token)xhr.setRequestHeader('Authorization','Bearer '+token);
  xhr.onload=function(){
    if(xhr.status===401){el.className='try-out error';el.textContent='401 Unauthorized \u2014 pair first (Pairing section).\n\n'+xhr.responseText;return;}
    try{el.className='try-out';el.textContent=JSON.stringify(JSON.parse(xhr.responseText),null,2);}catch(e){el.className='try-out';el.textContent=xhr.responseText;}};
  xhr.onerror=function(){el.className='try-out error';el.textContent='Connection failed.\nUsing: '+BASE+'\nAccept the self-signed cert first: open '+BASE+'/api/v1/status in a new tab.';};
  xhr.ontimeout=function(){el.className='try-out error';el.textContent='Timed out.\nUsing: '+BASE;};
  xhr.send(body?JSON.stringify(body):null);
}

function fmtUp(s){if(s<60)return s+'s';if(s<3600)return Math.floor(s/60)+'m';if(s<86400)return Math.floor(s/3600)+'h '+Math.floor((s%3600)/60)+'m';return Math.floor(s/86400)+'d '+Math.floor((s%86400)/3600)+'h';}
function fmtB(b){if(b<1024)return b+' B';if(b<1048576)return(b/1024).toFixed(1)+' KB';return(b/1048576).toFixed(2)+' MB';}

function xhrGet(url,cb){var x=new XMLHttpRequest();x.timeout=5000;x.open('GET',url,true);var tk=localStorage.getItem('cognitum_token');if(tk)x.setRequestHeader('Authorization','Bearer '+tk);x.onload=function(){try{cb(JSON.parse(x.responseText));}catch(e){cb(null);}};x.onerror=x.ontimeout=function(){cb(null);};x.send();}

function refreshDashboard(){
  if(!BASE)return;var results=[null,null,null,null];var done=0;
  ['/api/v1/status','/api/v1/thermal/state','/api/v1/coherence/profile','/api/v1/sensor/drift/status'].forEach(function(p,i){
    xhrGet(BASE+p,function(d){results[i]=d;done++;if(done===4)processDash(results);});
  });
}
function processDash(r){
  var s=r[0],th=r[1],co=r[2],dr=r[3];
  if(s){dot.className='dot on';txt.textContent='Connected';document.getElementById('liveStatus').style.display='block';
    document.getElementById('cardVectors').innerHTML=s.total_vectors.toLocaleString();
    document.getElementById('cardEpoch').innerHTML=s.epoch;
    document.getElementById('cardUptime').innerHTML=fmtUp(s.uptime_secs);
    document.getElementById('lsDeviceId').textContent=s.device_id;
    document.getElementById('lsDimension').textContent=s.dimension;
    document.getElementById('lsStoreSize').textContent=fmtB(s.file_size_bytes);
    document.getElementById('lsPaired').textContent=s.paired?'Yes':'No';
    document.getElementById('lsPaired').className='val '+(s.paired?'good':'');
    // Auto-pair: if device reachable but no token saved, pair automatically
    if(!localStorage.getItem('cognitum_token')&&!window._autoPairAttempted){
      window._autoPairAttempted=true;
      setTimeout(function(){doPair();},500);
    }
  }
  if(th){document.getElementById('cardTemp').innerHTML=th.temp_c.toFixed(1)+'\u00B0C <small>'+th.zone+'</small>';
    document.getElementById('lsFreq').textContent=th.freq_mhz+' MHz';
    var z=document.getElementById('lsZone');z.textContent=th.zone+' ('+th.temp_c.toFixed(1)+'\u00B0C)';
    z.className='val '+(th.zone==='Cool'?'good':th.zone==='Warm'?'warn':'bad');}
  if(co&&co.temporal_coherence!=null)document.getElementById('lsCoherence').textContent=co.temporal_coherence.toFixed(3);
  if(dr){var d=document.getElementById('lsDrift');d.textContent=dr.drift_detected?'DETECTED':'None';d.className='val '+(dr.drift_detected?'bad':'good');}
  if(!s){dot.className='dot off';txt.textContent='Not connected';}
}
setInterval(refreshDashboard,5000);

// Search
function filterSections(){
  var q=document.getElementById('searchBox').value.toLowerCase().trim();
  document.querySelectorAll('.section').forEach(function(sec){
    if(!q){sec.classList.remove('hidden');return;}
    sec.classList.toggle('hidden',sec.textContent.toLowerCase().indexOf(q)===-1);
  });
  document.querySelectorAll('.nav-link').forEach(function(n){
    var href=n.getAttribute('href');if(!href)return;
    var sec=document.querySelector(href);
    if(sec)n.style.display=sec.classList.contains('hidden')?'none':'';
  });
}

// Scroll highlight
var sections=document.querySelectorAll('.section');
window.addEventListener('scroll',function(){
  var sp=window.scrollY;sections.forEach(function(sec){
    if(sp>=sec.offsetTop-100&&sp<sec.offsetTop+sec.offsetHeight){
      document.querySelectorAll('.nav-link').forEach(function(n){n.classList.remove('active')});
      var l=document.querySelector('.nav-link[href="#'+sec.id+'"]');if(l)l.classList.add('active');
    }
  });
},true);

// WiFi
var _wifiSSID='';
function wifiScan(){if(!BASE){alert('Connect first');return;}
  var btn=document.getElementById('wifiScanBtn');var st=document.getElementById('wifiScanStatus');
  btn.disabled=true;st.textContent='Scanning...';
  var hdr={};var _t=localStorage.getItem('cognitum_token');if(_t)hdr['Authorization']='Bearer '+_t;
  fetch(BASE+'/api/v1/wifi/scan',{headers:hdr}).then(function(r){return r.json()}).then(function(d){
    btn.disabled=false;if(d.error){st.textContent='Error: '+d.error;return;}
    st.textContent=(d.count||0)+' networks';var t=document.getElementById('wifiTable');
    while(t.rows.length>1)t.deleteRow(1);(d.networks||[]).sort(function(a,b){return b.signal-a.signal}).forEach(function(n){
      var r=t.insertRow();r.insertCell().textContent=n.ssid;
      r.insertCell().innerHTML='<span style="font-family:var(--mono);font-size:11px">'+(n.signal>=75?'\u2588\u2588\u2588\u2588':n.signal>=50?'\u2588\u2588\u2588\u2591':n.signal>=25?'\u2588\u2588\u2591\u2591':'\u2588\u2591\u2591\u2591')+'</span> '+n.signal+'%';
      r.insertCell().textContent=n.security||'Open';var c=r.insertCell();var b=document.createElement('button');
      b.className='btn btn-sm btn-p';b.textContent='Select';b.onclick=(function(s){return function(){wifiSelect(s)};})(n.ssid);c.appendChild(b);
    });document.getElementById('wifiNetworks').style.display='block';wifiLoadStatus();
  }).catch(function(e){btn.disabled=false;st.textContent='Failed: '+e.message;});
}
function wifiSelect(s){_wifiSSID=s;document.getElementById('wifiSelectedSSID').textContent=s;
  document.getElementById('wifiConnectForm').style.display='block';document.getElementById('wifiPassword').value='';
  document.getElementById('wifiPassword').focus();document.getElementById('wifiResult').style.display='none';}
function wifiConnect(){if(!_wifiSSID)return;var pw=document.getElementById('wifiPassword').value;
  var r=document.getElementById('wifiResult');r.style.display='block';r.style.background='var(--cyan-d)';r.textContent='Connecting to '+_wifiSSID+'...';
  var wh={'Content-Type':'application/json'};var _wt=localStorage.getItem('cognitum_token');if(_wt)wh['Authorization']='Bearer '+_wt;
  fetch(BASE+'/api/v1/wifi/connect',{method:'POST',headers:wh,body:JSON.stringify({ssid:_wifiSSID,password:pw})})
  .then(function(r){return r.json()}).then(function(d){
    if(d.connected){r.style.background='rgba(107,203,119,0.15)';r.style.color='#6bcb77';
      r.innerHTML='Connected to <strong>'+d.ssid+'</strong>'+(d.ip_address?' \u2014 IP: <code>'+d.ip_address+'</code>':'');
      document.getElementById('wifiConnectForm').style.display='none';wifiLoadStatus();
    }else{r.style.background='rgba(231,76,60,0.15)';r.style.color='#e74c3c';r.textContent='Failed: '+(d.error||'unknown');}
  }).catch(function(e){r.style.background='rgba(231,76,60,0.15)';r.style.color='#e74c3c';r.textContent='Error: '+e.message;});
}
function wifiLoadStatus(){if(!BASE)return;var _wsh={};var _wst=localStorage.getItem('cognitum_token');if(_wst)_wsh['Authorization']='Bearer '+_wst;fetch(BASE+'/api/v1/wifi/status',{headers:_wsh}).then(function(r){return r.json()}).then(function(d){
  var el=document.getElementById('wifiCurrentStatus');
  if(d.error){el.innerHTML='<div style="padding:10px;background:rgba(240,165,0,0.1);border-radius:6px;font-size:13px"><strong style="color:#f0a500">WiFi API not available</strong> \u2014 update firmware for browser WiFi setup.</div>';return;}
  if(d.state==='connected'){el.innerHTML='<div style="padding:10px;background:rgba(107,203,119,0.1);border-radius:6px;font-size:13px"><strong style="color:#6bcb77">Connected:</strong> '+(d.connection||'?')+(d.ip_address?' \u2014 <code>'+d.ip_address+'</code>':'')+'</div>';}
  else{el.innerHTML='<div style="padding:10px;background:rgba(240,165,0,0.1);border-radius:6px;font-size:13px"><strong style="color:#f0a500">Not connected</strong> \u2014 scan and select a network above</div>';}
  // Populate saved networks
  var sn=document.getElementById('wifiSavedNetworks');if(!sn)return;
  var nets=d.saved_networks||[];
  if(nets.length===0){sn.innerHTML='<div style="color:var(--t3);font-size:13px">No saved networks</div>';return;}
  var html='<table style="width:100%;font-size:13px"><tr><th style="text-align:left">Network</th><th style="text-align:left">Status</th><th></th></tr>';
  nets.forEach(function(n){
    var active=d.connection===n;
    html+='<tr><td><code>'+n+'</code></td><td>'+(active?'<span style="color:var(--green)">Connected</span>':'Saved')+'</td>';
    html+='<td><button class="btn btn-sm" style="background:var(--red-d);color:var(--red);border:1px solid var(--red)" onclick="wifiForget(\''+n.replace(/'/g,"\\'")+'\')">Forget</button></td></tr>';
  });
  html+='</table>';sn.innerHTML=html;
}).catch(function(){});}
function wifiForget(ssid){if(!confirm('Forget network "'+ssid+'"?'))return;
  var wh={'Content-Type':'application/json'};var _wt=localStorage.getItem('cognitum_token');if(_wt)wh['Authorization']='Bearer '+_wt;
  fetch(BASE+'/api/v1/wifi/disconnect',{method:'POST',headers:wh,body:JSON.stringify({ssid:ssid})})
  .then(function(r){return r.json()}).then(function(d){wifiLoadStatus();})
  .catch(function(e){alert('Failed: '+e.message);});}

// === Tabs ===
function showTab(group,idx,el){
  var tabs=el.parentElement.querySelectorAll('.tab');
  tabs.forEach(function(t){t.classList.remove('active')});el.classList.add('active');
  var contents=el.closest('.section').querySelectorAll('.tab-content.'+group);
  contents.forEach(function(c,i){c.classList.toggle('active',i===idx)});
}

// === File Transfer ===
function doUpload(){
  var st=document.getElementById('uploadStatus');var out=document.getElementById('uploadResult');
  var raw=document.getElementById('uploadVectors').value.trim();
  if(!raw){st.textContent='';out.style.display='block';out.className='try-out error';out.textContent='Textarea is empty. Click "Load Sample" first or paste vector JSON.';return;}
  try{
    var arr=JSON.parse(raw);
    var dedup=document.getElementById('uploadDedup').checked;
    var body={vectors:arr};if(dedup)body.dedup=true;
    st.textContent='Ingesting '+arr.length+' vectors...';out.style.display='block';out.className='try-out loading';out.textContent='Sending...';
    apiCallRaw('/api/v1/store/ingest','POST',body,function(ok,data){
      st.textContent=ok?'Done':'Failed';out.className='try-out'+(ok?'':' error');out.textContent=data;});
  }catch(e){st.textContent='';out.style.display='block';out.className='try-out error';out.textContent='Invalid JSON: '+e.message;}
}
function loadSampleVectors(){
  var vectors=[];for(var i=0;i<100;i++){var v=[];for(var j=0;j<8;j++)v.push(Math.round(Math.random()*1000)/1000);vectors.push([0,v]);}
  document.getElementById('uploadVectors').value=JSON.stringify(vectors);
  document.getElementById('uploadStatus').textContent='Loaded 100 vectors — click Ingest to send';
}
function doDownload(){
  var st=document.getElementById('downloadStatus');var out=document.getElementById('downloadResult');
  if(!BASE){st.textContent='Not connected';return;}
  st.textContent='Fetching...';
  xhrGet(BASE+'/api/v1/store/sync',function(d){
    if(!d){st.textContent='Failed';out.style.display='block';out.className='try-out error';out.textContent='Could not fetch vectors';return;}
    var blob=new Blob([JSON.stringify(d,null,2)],{type:'application/json'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='cognitum-vectors-'+Date.now()+'.json';a.click();
    st.textContent='Downloaded';out.style.display='block';out.className='try-out';out.textContent='Saved '+JSON.stringify(d).length+' bytes';
  });
}
function doExportRvf(){
  var path=document.getElementById('exportPath').value.trim();
  var st=document.getElementById('downloadStatus');var out=document.getElementById('downloadResult');
  if(!path){st.textContent='Enter a path';return;}
  st.textContent='Exporting...';out.style.display='block';out.className='try-out loading';out.textContent='Exporting to '+path+'...';
  apiCallRaw('/api/v1/store/export','POST',{path:path},function(ok,data){
    st.textContent=ok?'Exported':'Failed';out.className='try-out'+(ok?'':' error');out.textContent=data;});
}
function updateScpCommands(){
  var f=document.getElementById('scpLocalPath').value.trim()||'myfile.rvf';
  var h=document.getElementById('scpHost').value.trim()||'169.254.42.1';
  var r=document.getElementById('scpRemotePath').value.trim()||'/home/genesis/';
  var fname=f.split('/').pop().split('\\').pop();
  var rpath=r.endsWith('/')?r+fname:r;
  document.getElementById('scpCommands').innerHTML=
    '<span class="c"># 1. Copy file to Seed</span>\nscp '+f+' genesis@'+h+':'+r+'\n\n'+
    '<span class="c"># 2. Import via API</span>\ncurl -sk -X POST https://'+h+':8443/api/v1/store/import \\\n'+
    '  -H \'Content-Type: application/json\' \\\n  -d \'{"path":"'+rpath+'"}\'\n\n'+
    '<span class="c"># 3. Verify</span>\ncurl -sk https://'+h+':8443/api/v1/store/status';
}

// === Store Operations ===
function doQuery(){
  var raw=document.getElementById('qVector').value.trim();
  var k=parseInt(document.getElementById('qK').value)||10;
  var metric=document.getElementById('qMetric').value;
  var out=document.getElementById('queryResult');
  try{var vec=raw.split(',').map(function(s){return parseFloat(s.trim())});
    if(vec.some(isNaN)){out.style.display='block';out.className='try-out error';out.textContent='Invalid vector components';return;}
    var body={vector:vec,k:k};if(metric!=='cosine')body.metric=metric;
    out.style.display='block';out.className='try-out loading';out.textContent='Searching...';
    apiCallRaw('/api/v1/store/query','POST',body,function(ok,data){out.className='try-out'+(ok?'':' error');out.textContent=data;});
  }catch(e){out.style.display='block';out.className='try-out error';out.textContent='Error: '+e.message;}
}
function doLookup(){
  var id=document.getElementById('lookupId').value.trim();
  var out=document.getElementById('lookupResult');
  if(!id){out.style.display='block';out.className='try-out error';out.textContent='Enter a vector ID';return;}
  out.style.display='block';out.className='try-out loading';out.textContent='Looking up...';
  apiCallRaw('/api/v1/store/vectors/'+id,'GET',null,function(ok,data){out.className='try-out'+(ok?'':' error');out.textContent=data;});
}
function doNeighbors(){
  var id=document.getElementById('lookupId').value.trim();
  var out=document.getElementById('lookupResult');
  if(!id){out.style.display='block';out.className='try-out error';out.textContent='Enter a vector ID';return;}
  out.style.display='block';out.className='try-out loading';out.textContent='Fetching neighbors...';
  apiCallRaw('/api/v1/store/graph/neighbors/'+id,'GET',null,function(ok,data){out.className='try-out'+(ok?'':' error');out.textContent=data;});
}
function doDelete(){
  var raw=document.getElementById('deleteIds').value.trim();
  var out=document.getElementById('deleteResult');
  if(!raw){out.style.display='block';out.className='try-out error';out.textContent='Enter vector IDs';return;}
  var ids=raw.split(',').map(function(s){return parseInt(s.trim())}).filter(function(n){return !isNaN(n)});
  if(!ids.length){out.style.display='block';out.className='try-out error';out.textContent='No valid IDs';return;}
  if(!confirm('Delete '+ids.length+' vector(s)?'))return;
  out.style.display='block';out.className='try-out loading';out.textContent='Deleting...';
  apiCallRaw('/api/v1/store/delete','POST',{ids:ids},function(ok,data){out.className='try-out'+(ok?'':' error');out.textContent=data;});
}

// === API helper ===
function apiCallRaw(path,method,body,cb){
  if(!BASE){cb(false,'Not connected. Enter IP in the top bar and click Connect.');return;}
  var xhr=new XMLHttpRequest();xhr.timeout=15000;xhr.open(method||'GET',BASE+path,true);
  if(body)xhr.setRequestHeader('Content-Type','application/json');
  var token=localStorage.getItem('cognitum_token');
  if(token)xhr.setRequestHeader('Authorization','Bearer '+token);
  xhr.onload=function(){
    if(xhr.status===401){cb(false,'401 Unauthorized \u2014 pair first (Pairing section).\n\n'+xhr.responseText);return;}
    try{cb(xhr.status<400,JSON.stringify(JSON.parse(xhr.responseText),null,2));}catch(e){cb(xhr.status<400,xhr.responseText);}};
  xhr.onerror=function(){cb(false,'Connection failed.\nUsing: '+BASE+'\nAccept the self-signed cert first.');};
  xhr.ontimeout=function(){cb(false,'Timed out (15s).');};
  xhr.send(body?JSON.stringify(body):null);
}
function apiAction(path,outId,method){
  var out=document.getElementById(outId);out.style.display='block';out.className='try-out loading';out.textContent='Loading...';
  apiCallRaw(path,method||'GET',null,function(ok,data){out.className='try-out'+(ok?'':' error');out.textContent=data;});
}

// === Auth status ===
function updateAuthStatus(){
  var el=document.getElementById('authStatus');if(!el)return;
  var btn=document.getElementById('pairBtn');
  var token=localStorage.getItem('cognitum_token');
  if(token){
    el.innerHTML='<span style="color:var(--green);font-size:11px">\u25CF Paired</span>';
    if(btn)btn.style.display='none';
  }else{
    el.innerHTML='<span style="color:var(--amber);font-size:11px">\u25CB Not paired</span>';
    if(btn)btn.style.display='inline-block';
  }
}
updateAuthStatus();

// === Pairing (ADR-048) ===
function doPair(){
  var out=document.getElementById('pairOutput');
  if(!BASE){out.className='try-out error';out.textContent='Not connected. Enter IP in the top bar and click Connect.';return;}
  out.className='try-out loading';out.textContent='Opening pairing window...';
  function tryPair(){
    out.textContent='Pairing...';
    apiCallRaw('/api/v1/pair','POST',{client_name:'guide-user'},function(ok2,pairResp){
      out.className='try-out'+(ok2?'':' error');
      if(ok2){
        try{
          var data=JSON.parse(pairResp);
          if(data.token){
            localStorage.setItem('cognitum_token',data.token);
            out.innerHTML='<strong style="color:var(--green)">Paired!</strong> Token saved to browser.\n\n'+
              '<code style="word-break:break-all;user-select:all;display:block;margin:8px 0;padding:8px;background:var(--bg);border:1px solid var(--border);border-radius:4px">'+data.token+'</code>'+
              '<small style="color:var(--amber)">Save this token \u2014 it will not be shown again.</small>';
            updateAuthStatus();
          }else{out.textContent=pairResp;}
        }catch(e){out.textContent=pairResp;}
      }else{
        if(pairResp.indexOf('window closed')!==-1||pairResp.indexOf('localhost')!==-1){
          out.innerHTML='<strong>Pairing window is closed.</strong>\n\nThis device is already paired. To re-pair, open the window via SSH:\n'+
            '<code style="display:block;margin:8px 0;padding:8px;background:var(--bg);border:1px solid var(--border);border-radius:4px;user-select:all">'+
            'ssh genesis@cognitum.local "curl -s -X POST http://localhost/api/v1/pair/window"</code>'+
            'Then click <strong>Pair</strong> again within 30 seconds.';
        }else{out.textContent=pairResp;}
      }
    });
  }
  apiCallRaw('/api/v1/pair/window','POST',{},function(ok,windowResp){
    if(ok){out.textContent='Window open \u2014 pairing...';tryPair();}
    else{out.textContent='Window call failed (WiFi?) \u2014 trying to pair directly...';tryPair();}
  });
}

function doUnpair(){
  var out=document.getElementById('pairOutput');
  if(!BASE){out.className='try-out error';out.textContent='Not connected.';return;}
  var token=localStorage.getItem('cognitum_token');
  if(!token){out.className='try-out error';out.textContent='No token saved \u2014 not paired from this browser.';return;}
  out.className='try-out loading';out.textContent='Unpairing...';
  var xhr=new XMLHttpRequest();xhr.timeout=10000;
  xhr.open('DELETE',BASE+'/api/v1/pair/guide-user',true);
  xhr.setRequestHeader('Authorization','Bearer '+token);
  xhr.onload=function(){
    if(xhr.status>=200&&xhr.status<400){
      localStorage.removeItem('cognitum_token');
      out.className='try-out';out.innerHTML='<strong style="color:var(--green)">Unpaired.</strong> Token removed from browser.';
      updateAuthStatus();
    }else{out.className='try-out error';out.textContent='Unpair failed ('+xhr.status+'):\n'+xhr.responseText;}
  };
  xhr.onerror=function(){out.className='try-out error';out.textContent='Network error';};
  xhr.ontimeout=function(){out.className='try-out error';out.textContent='Timed out';};
  xhr.send();
}

function loadPairedClients(){
  var out=document.getElementById('clientsOutput');
  if(!BASE){out.className='try-out error';out.textContent='Not connected.';return;}
  out.className='try-out loading';out.textContent='Loading...';
  apiCallRaw('/api/v1/pair/clients','GET',null,function(ok,data){
    if(!ok){out.className='try-out error';out.textContent=data;return;}
    try{
      var resp=JSON.parse(data);
      var clients=resp.clients||resp;
      if(!Array.isArray(clients)){out.className='try-out';out.textContent=data;return;}
      if(clients.length===0){out.className='try-out';out.textContent='No paired clients.';return;}
      var lines=['Paired clients ('+clients.length+'):\n'];
      clients.forEach(function(c,i){
        var created=c.created_at?new Date(c.created_at*1000).toLocaleString():'?';
        var seen=c.last_seen?new Date(c.last_seen*1000).toLocaleString():'never';
        lines.push((i+1)+'. '+(c.client_name||'unnamed')+'  (created: '+created+', last seen: '+seen+')');
      });
      out.className='try-out';out.textContent=lines.join('\n');
    }catch(e){out.className='try-out';out.textContent=data;}
  });
}

// === Config panels ===
function toggleCfg(header){header.nextElementSibling.classList.toggle('open');}
function loadCfg(type){
  var paths={thermal:'/api/v1/thermal/config',temporal:'/api/v1/coherence/config',cognitive:'/api/v1/cognitive/config',sensor:'/api/v1/sensor/embedding/config'};
  var st=document.getElementById('cfg'+type.charAt(0).toUpperCase()+type.slice(1)+'Status');
  st.textContent='Loading...';
  if(!BASE){st.textContent='Not connected';return;}
  xhrGet(BASE+paths[type],function(d){
    if(!d){st.textContent='Failed';return;}
    st.textContent='Loaded';
    if(type==='thermal'){
      if(d.max_step!=null)document.getElementById('cfgMaxStep').value=d.max_step;
      if(d.demand_holdoff!=null)document.getElementById('cfgHoldoff').value=d.demand_holdoff;
      if(d.turbo_max_duration_secs!=null)document.getElementById('cfgTurboMax').value=d.turbo_max_duration_secs;
      if(d.turbo_cooldown_secs!=null)document.getElementById('cfgTurboCool').value=d.turbo_cooldown_secs;
    }else if(type==='temporal'){
      if(d.alpha!=null)document.getElementById('cfgAlpha').value=d.alpha;
      if(d.sim_gate!=null)document.getElementById('cfgSimGate').value=d.sim_gate;
      if(d.max_slices!=null)document.getElementById('cfgMaxSlices').value=d.max_slices;
      if(d.slice_mode!=null)document.getElementById('cfgSliceMode').value=d.slice_mode;
    }else if(type==='cognitive'){
      if(d.tick_every_n_cycles!=null)document.getElementById('cfgTickEvery').value=d.tick_every_n_cycles;
      if(d.slab_size_kb!=null)document.getElementById('cfgSlab').value=d.slab_size_kb;
      if(d.max_receipts!=null)document.getElementById('cfgMaxReceipts').value=d.max_receipts;
      if(d.enabled!=null)document.getElementById('cfgCogEnabled').value=d.enabled?'true':'false';
    }else if(type==='sensor'){
      document.getElementById('cfgSensorOut').textContent=JSON.stringify(d,null,2);
    }
  });
}
function saveCfg(type){
  var paths={thermal:'/api/v1/thermal/config',temporal:'/api/v1/coherence/config',cognitive:'/api/v1/cognitive/config'};
  var outId='cfg'+type.charAt(0).toUpperCase()+type.slice(1)+'Out';
  var out=document.getElementById(outId);out.style.display='block';
  var body={};
  if(type==='thermal'){
    body.max_step=parseInt(document.getElementById('cfgMaxStep').value);
    body.demand_holdoff=parseInt(document.getElementById('cfgHoldoff').value);
    body.turbo_max_duration_secs=parseInt(document.getElementById('cfgTurboMax').value);
    body.turbo_cooldown_secs=parseInt(document.getElementById('cfgTurboCool').value);
  }else if(type==='temporal'){
    body.alpha=parseFloat(document.getElementById('cfgAlpha').value);
    body.sim_gate=parseFloat(document.getElementById('cfgSimGate').value);
    body.max_slices=parseInt(document.getElementById('cfgMaxSlices').value);
    body.slice_mode=document.getElementById('cfgSliceMode').value;
  }else if(type==='cognitive'){
    body.tick_every_n_cycles=parseInt(document.getElementById('cfgTickEvery').value);
    body.slab_size_kb=parseInt(document.getElementById('cfgSlab').value);
    body.max_receipts=parseInt(document.getElementById('cfgMaxReceipts').value);
    body.enabled=document.getElementById('cfgCogEnabled').value==='true';
  }
  apiCallRaw(paths[type],'PUT',body,function(ok,data){
    out.className='try-out'+(ok?'':' error');out.textContent=ok?'Saved successfully.\n\n'+data:'Save failed (paired?).\n\n'+data;
  });
}

// ── MCP Proxy try-it functions ──────────────────────────────
function mcpBase(){
  if(!BASE)return null;
  // MCP is proxied through the main API at /mcp (same origin, no port change).
  // Strip any trailing /api/v1 path component.
  return BASE.replace(/\/api\/v1$/,'')+'/mcp';
}

function mcpCall(body,outId,cb){
  var el=document.getElementById(outId);
  var url=mcpBase();
  if(!url){el.className='try-out error';el.textContent='Not connected. Enter IP in the top bar and click Connect.';return;}
  el.className='try-out loading';el.textContent='Loading...';
  var xhr=new XMLHttpRequest();xhr.timeout=10000;
  xhr.open('POST',url,true);
  xhr.setRequestHeader('Content-Type','application/json');
  xhr.onload=function(){
    try{var d=JSON.parse(xhr.responseText);if(cb)cb(d,el);else{el.className='try-out';el.textContent=JSON.stringify(d,null,2);}}
    catch(e){el.className='try-out';el.textContent=xhr.responseText;}
  };
  xhr.onerror=function(){el.className='try-out error';el.textContent='MCP connection failed.\nUsing: '+url+'\nMCP runs on port 8444 (plain HTTP). Make sure the Seed is running the MCP-enabled firmware.';};
  xhr.ontimeout=function(){el.className='try-out error';el.textContent='MCP request timed out.\nUsing: '+url;};
  xhr.send(JSON.stringify(body));
}

function tryMcpInit(){
  // Batch: initialize + notification + status tool call
  var batch=[
    {"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"guide","version":"1.0"}}},
    {"jsonrpc":"2.0","method":"notifications/initialized"},
    {"jsonrpc":"2.0","method":"tools/call","id":2,"params":{"name":"seed.status.get","arguments":{}}}
  ];
  mcpCall(batch,'mcpOutput',function(d,el){
    el.className='try-out';
    if(Array.isArray(d)){
      var parts=[];
      d.forEach(function(r,i){
        if(r.result&&r.result.serverInfo)parts.push('Session initialized: '+r.result.serverInfo.name+' v'+r.result.serverInfo.version+'\nProtocol: '+r.result.protocolVersion);
        else if(r.result&&r.result.content)try{parts.push('Status:\n'+JSON.stringify(JSON.parse(r.result.content[0].text),null,2));}catch(e){parts.push(JSON.stringify(r.result,null,2));}
        else parts.push(JSON.stringify(r,null,2));
      });
      el.textContent=parts.join('\n\n');
    }else el.textContent=JSON.stringify(d,null,2);
  });
}

function tryMcpToolsList(){
  var batch=[
    {"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"guide"}}},
    {"jsonrpc":"2.0","method":"notifications/initialized"},
    {"jsonrpc":"2.0","method":"tools/list","id":2,"params":{}}
  ];
  mcpCall(batch,'mcpToolsOutput',function(d,el){
    el.className='try-out';
    if(Array.isArray(d)){
      var toolsResp=d.find(function(r){return r.result&&r.result.tools;});
      if(toolsResp){
        var lines=toolsResp.result.tools.map(function(t){
          var task=t.annotations&&t.annotations.taskRequired?' [TASK]':'';
          return t.name+task+'\n  '+t.description;
        });
        el.textContent=lines.length+' MCP Tools:\n\n'+lines.join('\n\n');
      }else el.textContent=JSON.stringify(d,null,2);
    }else el.textContent=JSON.stringify(d,null,2);
  });
}

function tryMcpQuery(){
  var vec=[];for(var i=0;i<8;i++)vec.push(parseFloat((Math.random()*2-1).toFixed(4)));
  var batch=[
    {"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","clientInfo":{"name":"guide"}}},
    {"jsonrpc":"2.0","method":"notifications/initialized"},
    {"jsonrpc":"2.0","method":"tools/call","id":2,"params":{"name":"seed.memory.query","arguments":{"query":vec,"k":5}}}
  ];
  mcpCall(batch,'mcpQueryOutput',function(d,el){
    el.className='try-out';
    if(Array.isArray(d)){
      var qResp=d.find(function(r){return r.id===2;});
      if(qResp&&qResp.result&&qResp.result.content){
        try{
          var data=JSON.parse(qResp.result.content[0].text);
          var lines=['Query vector: ['+vec.join(', ')+']','','Results ('+data.count+' of k='+data.k+'):'];
          (data.results||[]).forEach(function(r,i){lines.push((i+1)+'. ID='+r.id+'  distance='+r.distance.toFixed(6));});
          el.textContent=lines.join('\n');
        }catch(e){el.textContent=JSON.stringify(qResp,null,2);}
      }else if(qResp&&qResp.error){el.className='try-out error';el.textContent='Error: '+qResp.error.message;}
      else el.textContent=JSON.stringify(d,null,2);
    }else el.textContent=JSON.stringify(d,null,2);
  });
}
