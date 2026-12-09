// Escritório dos Agentes + Funil de Corretores do Felipe.
// Zero dependências: só o Node nativo. Roda local, nada sai do PC.
const http = require('http');
const fs = require('fs');
const path = require('path');
const os = require('os');
const { exec } = require('child_process');

const SESS_DIR = path.join(os.homedir(), '.claude', 'sessions');
const FUNIL_FILE = path.join(__dirname, 'funil.json');
const PORT = 4848;

// ---------- ESCRITÓRIO (leitura das sessões) ----------
function alive(pid) { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } }
function room(cwd) {
  if (!cwd) return { sala: 'Sem projeto', cor: '#64748b' };
  const c = cwd.replace(/\\/g, '/');
  if (/Editony/i.test(c)) return { sala: 'Editony — agência', cor: '#0ea5a4' };
  if (/DojoApp/i.test(c)) return { sala: 'Dojo App', cor: '#8b5cf6' };
  if (/NICOLE-AGENT/i.test(c)) return { sala: 'Nicole (agente)', cor: '#ec4899' };
  if (/scratch-workspaces/i.test(c)) return { sala: 'Rascunhos', cor: '#64748b' };
  if (/TUDO DE IA\/?$/i.test(c)) return { sala: 'TUDO DE IA — geral', cor: '#f59e0b' };
  return { sala: c.split('/').filter(Boolean).pop() || c, cor: '#60a5fa' };
}
function readSessions() {
  let files = [];
  try { files = fs.readdirSync(SESS_DIR).filter(f => f.endsWith('.json')); } catch (e) { return []; }
  const out = [];
  for (const f of files) {
    try {
      const j = JSON.parse(fs.readFileSync(path.join(SESS_DIR, f), 'utf8'));
      if (!j.pid) continue;
      const r = room(j.cwd);
      out.push({ pid: j.pid, name: j.name || '(sem nome)', sala: r.sala, cor: r.cor,
        status: (j.status || '?').toLowerCase(),
        updatedAt: j.updatedAt || j.statusUpdatedAt || j.startedAt || 0, live: alive(j.pid) });
    } catch (e) {}
  }
  return out;
}

// ---------- FUNIL (armazenamento local) ----------
const ESTAGIOS = ['alvo', 'isca', 'respondeu', 'conversa', 'fechou'];
function loadFunil() {
  try { const o = JSON.parse(fs.readFileSync(FUNIL_FILE, 'utf8')); if (Array.isArray(o.corretores)) return o; } catch (e) {}
  return { corretores: [] };
}
function saveFunil(o) { try { fs.writeFileSync(FUNIL_FILE, JSON.stringify(o, null, 2)); } catch (e) {} }
function funilAction(a) {
  const d = loadFunil();
  const now = Date.now();
  if (a.op === 'add') {
    d.corretores.push({ id: 'c' + now + Math.floor(Math.random() * 1000),
      nome: (a.nome || '').trim() || '(sem nome)', handle: (a.handle || '').replace(/^@/, '').trim(),
      empreendimento: (a.empreendimento || '').trim(), nota: (a.nota || '').trim(),
      estagio: 'alvo', expos: false, criadoEm: now, atualizadoEm: now });
  } else {
    const c = d.corretores.find(x => x.id === a.id);
    if (c) {
      if (a.op === 'move') { const i = ESTAGIOS.indexOf(c.estagio); const ni = Math.max(0, Math.min(ESTAGIOS.length - 1, i + a.dir)); c.estagio = ESTAGIOS[ni]; }
      if (a.op === 'expos') c.expos = !c.expos;
      if (a.op === 'nota') c.nota = (a.nota || '').trim();
      if (a.op === 'del') d.corretores = d.corretores.filter(x => x.id !== a.id);
      if (c) c.atualizadoEm = now;
    }
  }
  saveFunil(d);
  return d;
}

// ---------- PÁGINAS ----------
const NAV = `<div class="nav"><a href="/" id="n1">🏢 Escritório</a><a href="/funil" id="n2">📋 Funil de corretores</a></div>`;
const CSS_BASE = `
  :root{--bg:#0c0f14;--floor:#12161d;--room:#161b23;--line:#262d38;--tx:#eef2f8;--mut:#8a96a8;
    --busy:#34d399;--idle:#f6c344;--accent:#60a5fa;}
  *{box-sizing:border-box}
  body{margin:0;color:var(--tx);font:15px/1.45 -apple-system,Segoe UI,Roboto,sans-serif;
    background:radial-gradient(1200px 500px at 50% -200px,rgba(96,165,250,.07),transparent),
      repeating-linear-gradient(0deg,transparent 0 38px,rgba(255,255,255,.012) 38px 39px),
      repeating-linear-gradient(90deg,transparent 0 38px,rgba(255,255,255,.012) 38px 39px),var(--bg);
    padding:20px 16px 70px;min-height:100vh}
  .wrap{max-width:1100px;margin:0 auto}
  .nav{display:flex;gap:8px;margin-bottom:18px}
  .nav a{color:var(--mut);text-decoration:none;font-size:13px;font-weight:600;padding:6px 13px;
    border:1px solid var(--line);border-radius:20px;background:#12161d}
  .nav a.on{color:var(--tx);border-color:#36506e;background:#16202c}
  h1{font-size:21px;margin:0}
  code{color:#6b7585}
  .foot{color:#4a525f;font-size:11px;margin-top:30px;text-align:center}`;

const PAGE = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Escritório dos Agentes</title>
<style>${CSS_BASE}
  .top{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:4px}
  .live{font-size:13px;color:var(--mut)} .live b{color:var(--busy)}
  .sub{color:var(--mut);font-size:12px;margin-bottom:22px}
  .rooms{display:grid;grid-template-columns:1fr;gap:16px}
  @media(min-width:720px){.rooms{grid-template-columns:1fr 1fr}}
  .room{background:var(--room);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
  .door{display:flex;align-items:center;gap:10px;padding:12px 15px;background:linear-gradient(180deg,rgba(255,255,255,.03),transparent);border-bottom:1px solid var(--line)}
  .door .ic{width:10px;height:10px;border-radius:3px;flex:none}
  .door .rn{font-weight:700;font-size:14px} .door .cnt{margin-left:auto;font-size:11px;color:var(--mut);background:#0d1118;border:1px solid var(--line);border-radius:20px;padding:2px 9px}
  .floor{padding:10px 12px 13px;display:flex;flex-direction:column;gap:8px;background:var(--floor);min-height:66px}
  .desk{display:flex;align-items:center;gap:11px;background:#0f141b;border:1px solid var(--line);border-radius:10px;padding:9px 11px;transition:transform .12s,border-color .2s}
  .desk.busy{border-color:#1f5641}
  .av{width:34px;height:34px;border-radius:9px;flex:none;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:15px;color:#0b0f14;position:relative}
  .av .pin{position:absolute;right:-3px;bottom:-3px;width:11px;height:11px;border-radius:50%;border:2px solid #0f141b}
  .pin.busy{background:var(--busy);animation:pulse 1.4s infinite} .pin.idle{background:var(--idle)}
  @keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}
  .who{flex:1;min-width:0} .nm{font-weight:600;font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ac{font-size:12px;color:var(--mut);margin-top:1px} .ac.busy{color:var(--busy)}
  .tm{font-size:11px;color:#5b6472;flex:none} .vazia{color:#5b6472;font-size:13px;padding:6px 2px;font-style:italic}
</style></head><body><div class="wrap">${NAV}
  <div class="top"><h1>🏢 Escritório dos Agentes</h1><span class="live" id="live">conectando…</span></div>
  <div class="sub">Cada projeto é uma sala · cada sessão aberta é uma pessoa · atualiza sozinho</div>
  <div class="rooms" id="rooms"></div>
  <div class="foot">Lê <code>~/.claude/sessions</code> · roda local · atualiza a cada 2s</div>
</div>
<script>
document.getElementById('n1').classList.add('on');
const REL=(ms)=>{if(!ms)return'';const s=(Date.now()-ms)/1000;if(s<60)return Math.max(1,Math.round(s))+'s';if(s<3600)return Math.round(s/60)+'min';if(s<86400)return Math.round(s/3600)+'h';return Math.round(s/86400)+'d';};
const esc=s=>(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function initial(n){const m=(n||'').trim().replace(/^[^\\p{L}]+/u,'');return (m[0]||'?').toUpperCase();}
function desk(a){const busy=a.status==='busy';const ac=busy?'trabalhando agora':'parado · esperando você';
  return '<div class="desk '+(busy?'busy':'')+'"><div class="av" style="background:'+a.cor+'">'+esc(initial(a.name))+'<span class="pin '+(busy?'busy':'idle')+'"></span></div><div class="who"><div class="nm">'+esc(a.name)+'</div><div class="ac '+(busy?'busy':'')+'">'+ac+'</div></div><div class="tm">'+REL(a.updatedAt)+'</div></div>';}
async function tick(){let d;try{d=await (await fetch('/api')).json();}catch(e){document.getElementById('live').textContent='servidor parado';return;}
  const live=d.filter(a=>a.live);const busy=live.filter(a=>a.status==='busy').length;
  const byRoom=new Map();for(const a of live){if(!byRoom.has(a.sala))byRoom.set(a.sala,{cor:a.cor,gente:[]});byRoom.get(a.sala).gente.push(a);}
  const salas=[...byRoom.entries()].sort((x,y)=>{const bx=x[1].gente.some(p=>p.status==='busy'),by=y[1].gente.some(p=>p.status==='busy');return (by-bx)||(y[1].gente.length-x[1].gente.length)||x[0].localeCompare(y[0]);});
  document.getElementById('live').innerHTML='<b>'+busy+' trabalhando</b> · '+live.length+' pessoa(s) · '+salas.length+' sala(s)';
  let h='';for(const [sala,info] of salas){info.gente.sort((p,q)=>((q.status==='busy')-(p.status==='busy'))||(q.updatedAt-p.updatedAt));
    h+='<div class="room"><div class="door"><span class="ic" style="background:'+info.cor+'"></span><span class="rn">'+esc(sala)+'</span><span class="cnt">'+info.gente.length+' aberta(s)</span></div><div class="floor">'+info.gente.map(desk).join('')+'</div></div>';}
  if(!salas.length)h='<div class="room"><div class="floor"><div class="vazia">Nenhuma sessão aberta no momento.</div></div></div>';
  document.getElementById('rooms').innerHTML=h;}
tick();setInterval(tick,2000);
</script></body></html>`;

const FUNIL_PAGE = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Funil de Corretores</title>
<style>${CSS_BASE}
  .add{display:flex;gap:8px;flex-wrap:wrap;background:var(--room);border:1px solid var(--line);border-radius:12px;padding:12px;margin-bottom:16px}
  .add input{background:#0f141b;border:1px solid var(--line);border-radius:8px;color:var(--tx);padding:9px 11px;font-size:13px}
  .add input#nome{flex:1 1 150px} .add input#handle{flex:1 1 120px} .add input#emp{flex:1 1 150px} .add input#nota{flex:2 1 200px}
  .add button{background:#1f6feb;border:0;color:#fff;font-weight:700;border-radius:8px;padding:9px 16px;cursor:pointer;font-size:13px}
  .board{display:grid;grid-template-columns:repeat(5,minmax(185px,1fr));gap:12px;overflow-x:auto;padding-bottom:8px}
  .col{background:var(--room);border:1px solid var(--line);border-radius:12px;display:flex;flex-direction:column;min-height:120px}
  .colh{display:flex;align-items:center;gap:8px;padding:11px 12px;border-bottom:1px solid var(--line);font-weight:700;font-size:13px}
  .colh .ic{width:9px;height:9px;border-radius:50%} .colh .cc{margin-left:auto;font-size:11px;color:var(--mut)}
  .cards{padding:9px;display:flex;flex-direction:column;gap:8px;flex:1}
  .card{background:#0f141b;border:1px solid var(--line);border-radius:10px;padding:10px}
  .card .cn{font-weight:700;font-size:14px;display:flex;align-items:center;gap:6px}
  .card .star{cursor:pointer;filter:grayscale(1);opacity:.5} .card .star.on{filter:none;opacity:1}
  .card a{color:var(--accent);text-decoration:none;font-size:12px} .card .emp{color:var(--mut);font-size:12px;margin-top:2px}
  .card .nota{color:#aeb7c4;font-size:12px;margin-top:6px;white-space:pre-wrap;cursor:text}
  .card .row{display:flex;align-items:center;gap:6px;margin-top:9px}
  .card button{background:#1a202a;border:1px solid var(--line);color:var(--tx);border-radius:7px;padding:4px 9px;cursor:pointer;font-size:13px;line-height:1}
  .card button:hover{border-color:#3a4553} .card .del{margin-left:auto;color:#e06c6c}
  .empty{color:#5b6472;font-size:12px;font-style:italic;padding:6px 2px}
</style></head><body><div class="wrap">${NAV}
  <div class="top" style="margin-bottom:14px"><h1>📋 Funil de Corretores</h1></div>
  <div class="add">
    <input id="nome" placeholder="Nome do corretor" />
    <input id="handle" placeholder="@instagram" />
    <input id="emp" placeholder="Empreendimento / vídeo" />
    <input id="nota" placeholder="Nota (opcional)" />
    <button onclick="add()">+ Adicionar alvo</button>
  </div>
  <div class="board" id="board"></div>
  <div class="foot">Salvo local em <code>funil.json</code> · ⭐ = antes/depois foi pro seu perfil</div>
</div>
<script>
document.getElementById('n2').classList.add('on');
const ST=[['alvo','Alvo','#64748b'],['isca','Isca enviada','#60a5fa'],['respondeu','Respondeu','#f59e0b'],['conversa','Conversa','#a78bfa'],['fechou','Fechou','#34d399']];
const esc=s=>(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
let DATA={corretores:[]};
async function load(){DATA=await (await fetch('/funil/api')).json();render();}
async function act(body){DATA=await (await fetch('/funil/api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})).json();render();}
function add(){const nome=document.getElementById('nome').value;if(!nome.trim())return;
  act({op:'add',nome,handle:document.getElementById('handle').value,empreendimento:document.getElementById('emp').value,nota:document.getElementById('nota').value});
  for(const id of ['nome','handle','emp','nota'])document.getElementById(id).value='';}
function editNota(id,atual){const n=prompt('Nota:',atual||'');if(n!==null)act({op:'nota',id,nota:n});}
function card(c,idx){
  const h=c.handle?'<a href="https://instagram.com/'+encodeURIComponent(c.handle)+'" target="_blank">@'+esc(c.handle)+'</a>':'';
  const left=idx>0?'<button onclick="act({op:\\'move\\',id:\\''+c.id+'\\',dir:-1})" title="voltar">←</button>':'';
  const right=idx<4?'<button onclick="act({op:\\'move\\',id:\\''+c.id+'\\',dir:1})" title="avançar">→</button>':'🎉';
  return '<div class="card"><div class="cn">'+esc(c.nome)+' <span class="star '+(c.expos?'on':'')+'" title="saiu no seu perfil?" onclick="act({op:\\'expos\\',id:\\''+c.id+'\\'})">⭐</span></div>'
    +h+(c.empreendimento?'<div class="emp">'+esc(c.empreendimento)+'</div>':'')
    +'<div class="nota" onclick="editNota(\\''+c.id+'\\',this.dataset.n)" data-n="'+esc(c.nota)+'">'+(c.nota?esc(c.nota):'<span style=\\'color:#5b6472\\'>+ nota</span>')+'</div>'
    +'<div class="row">'+left+right+'<button class="del" onclick="if(confirm(\\'Remover?\\'))act({op:\\'del\\',id:\\''+c.id+'\\'})">🗑</button></div></div>';
}
function render(){let h='';for(let i=0;i<ST.length;i++){const [k,t,cor]=ST[i];
  const lista=DATA.corretores.filter(c=>c.estagio===k).sort((a,b)=>b.atualizadoEm-a.atualizadoEm);
  h+='<div class="col"><div class="colh"><span class="ic" style="background:'+cor+'"></span>'+t+'<span class="cc">'+lista.length+'</span></div><div class="cards">'
    +(lista.length?lista.map(c=>card(c,i)).join(''):'<div class="empty">vazio</div>')+'</div></div>';}
  document.getElementById('board').innerHTML=h;}
load();setInterval(load,5000);
</script></body></html>`;

// ---------- SERVIDOR ----------
function body(req) { return new Promise(r => { let b = ''; req.on('data', c => b += c); req.on('end', () => r(b)); }); }
const server = http.createServer(async (req, res) => {
  const u = req.url.split('?')[0];
  if (u === '/api') { res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }); return res.end(JSON.stringify(readSessions())); }
  if (u === '/funil/api') {
    if (req.method === 'POST') { let a = {}; try { a = JSON.parse(await body(req)); } catch (e) {} res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' }); return res.end(JSON.stringify(funilAction(a))); }
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }); return res.end(JSON.stringify(loadFunil()));
  }
  if (u === '/funil') { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return res.end(FUNIL_PAGE); }
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(PAGE);
});
server.on('error', (e) => { if (e.code === 'EADDRINUSE') { console.error('Porta ' + PORT + ' já em uso.'); process.exit(1); } throw e; });
server.listen(PORT, '127.0.0.1', () => {
  console.log('Escritório + Funil em http://localhost:' + PORT);
  if (!process.env.PANEL_NO_OPEN) exec('start "" http://localhost:' + PORT);
});
