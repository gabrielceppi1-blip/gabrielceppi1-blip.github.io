'use strict';
/* ================= État et règles du jeu ================= */
let G = null; // sauvegarde
const W = { road: new Uint8Array(N * N), occ: new Int32Array(N * N), tree: new Uint8Array(N * N), blocks: new Uint8Array(NB * NB), bld: [], visit: null, ver: 0, conn: new Uint8Array(N * N) };
const CITY = { pop: 0, happy: 1, rate: 0, cap: 0, util: {}, maxRes: 0, nRes: 0 };
const HOOK = {};
const on = (n, f) => (HOOK[n] = HOOK[n] || []).push(f);
const emit = (n, d) => (HOOK[n] || []).forEach(f => { try { f(d); } catch (e) { console.error(n, e); } });

const idx = (x, y) => y * N + x;
const inMap = (x, y) => x >= 0 && y >= 0 && x < N && y < N;
const blockOf = (x, y) => Math.floor(y / BS) * NB + Math.floor(x / BS);
const tileOpen = (x, y) => inMap(x, y) && W.blocks[blockOf(x, y)] === 1;
function hash2(x, y, s) { let h = (x * 374761393 + y * 668265263 + (s || 0) * 362437) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }
const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const dur = s => s * 1000 / SPEED; // durée réelle en ms
const R = Math.random, pick = a => a[Math.floor(R() * a.length)], clamp = (v, a, b) => v < a ? a : v > b ? b : v;
function fmt(n) {
  n = Math.floor(Math.max(0, n));
  if (n < 10000) return n.toLocaleString('fr-FR');
  for (const [v, s] of [[1e9, ' Md'], [1e6, ' M'], [1e3, ' k']]) if (n >= v) { const x = n / v; return (x < 10 ? x.toFixed(1) : x < 100 ? x.toFixed(1) : Math.round(x)).toString().replace('.', ',').replace(',0', '') + s; }
  return String(n);
}
function fmtT(ms) {
  let s = Math.max(0, Math.ceil(ms / 1000));
  const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); s %= 60;
  if (h) return h + ' h ' + String(m).padStart(2, '0');
  if (m) return m + ' min ' + String(s).padStart(2, '0');
  return s + ' s';
}

/* ---------- nouvelle partie ---------- */
function newGame() {
  G = {
    v: 1, t0: now(), last: now(), coins: 3000, gems: 30, xp: 0, lvl: 1, name: 'Ma Cité', mayor: '',
    items: { pierre: 2 }, st: 0, land: 0, blocks: [], roads: [], trees: [], bld: [], nid: 1, tax: 0,
    mk: { slots: MARKET_SLOTS, list: [] }, port: { offers: [], next: 0 }, orders: [], daily: null,
    gift: { last: '', streak: 0 }, stats: {}, obj: 0, set: { snd: 1, mus: 1, night: 'ville' },
    shop: { starter: 0, deal: '', chest: 0 }, seenLvl: 1, ov: 4, zn: ''
  };
  START_BLOCKS.forEach(([bx, by]) => G.blocks.push(by * NB + bx));
  for (let x = 16; x < 32; x++) G.roads.push(idx(x, 23));
  for (let y = 16; y < 32; y++) if (y !== 23) G.roads.push(idx(23, y));
  rebuildWorld();
  addB('mairie', 24, 20, true); addB('entrepot', 20, 21, true); addB('usine', 24, 24, true); addB('panneau', 22, 24, true);
  for (let y = 16; y < 32; y++) for (let x = 16; x < 32; x++) {
    const i = idx(x, y);
    if (!W.road[i] && !W.occ[i] && hash2(x, y, 7) < .1 && Math.abs(x - 23) > 2 && Math.abs(y - 23) > 2) { W.tree[i] = 1 + (hash2(x, y, 8) * 3 | 0); }
  }
  syncTrees(); recalc();
}
function syncTrees() { G.trees = []; for (let i = 0; i < N * N; i++) if (W.tree[i] && W.blocks[blockOf(i % N, i / N | 0)]) G.trees.push(i * 4 + W.tree[i] - 1); }

/* reconstruit les grilles à partir de la sauvegarde */
function rebuildWorld() {
  W.road.fill(0); W.occ.fill(0); W.tree.fill(0); W.blocks.fill(0); W.visit = null;
  G.blocks.forEach(b => W.blocks[b] = 1);
  G.roads.forEach(i => W.road[i] = 1);
  for (let x = 0; x < 16; x++) W.road[idx(x, 23)] = 1; // l'autoroute
  G.trees.forEach(v => W.tree[v >> 2] = (v & 3) + 1);
  W.bld = G.bld;
  W.bld.forEach(b => stamp(b, b.id));
  zoneLoad();
  W.ver++;
}
function stamp(b, v) { const d = BT[b.t]; for (let y = b.y; y < b.y + d.d; y++) for (let x = b.x; x < b.x + d.w; x++) W.occ[idx(x, y)] = v; }
const byId = id => W.bld.find(b => b.id === id);
const countT = t => G.bld.filter(b => b.t === t).length;
const countCat = c => G.bld.filter(b => BT[b.t].cat === c).length;

/* ---------- coûts et limites ---------- */
function costOf(t) {
  const d = BT[t], n = countT(t);
  if (t === 'maison') return Math.round(d.c * Math.pow(n + 1, 1.35) / 10) * 10;
  if (t === 'usine') return [0, 600, 4000, 12000, 30000, 60000, 90000][n] || 99999;
  return Math.round(d.c * Math.pow(d.inc || 1, n) / 10) * 10;
}
function maxOf(t) {
  const d = BT[t];
  if (t === 'maison') return resMaxCount(G.lvl);
  if (t === 'usine') return factMaxCount(G.lvl);
  if (d.cat === 'com' || d.max || d.fixed) return 1;
  return 99;
}

/* commerces : le premier est libre, les suivants demandent des habitants (la « demande » de la ville) */
const COM_POP = 100;
function comNeed() { return G.bld.filter(b => BT[b.t] && BT[b.t].cat === 'com').length * COM_POP; }
function comDem() { return (CITY.pop || 0) >= comNeed(); }

/* ---------- pose et déplacement ---------- */
function canPlace(t, x, y, ignore) {
  const d = BT[t];
  for (let j = y; j < y + d.d; j++) for (let i = x; i < x + d.w; i++) {
    if (!tileOpen(i, j)) return false;
    const k = idx(i, j);
    if (W.road[k]) return false;
    if (W.occ[k] && W.occ[k] !== ignore) return false;
  }
  return true;
}
function addB(t, x, y, instant) {
  const d = BT[t], b = { id: G.nid++, t, x, y };
  if (d.cat === 'res') { b.lvl = 0; b.v = Math.floor(R() * 4096); b.up = { s: now(), e: now() + (instant ? 0 : dur(6)), to: 1 }; }
  else if (!instant) b.bt = now() + 2500;
  if (d.cat === 'ind') { b.ns = 2; b.sl = [null, null]; }
  if (d.cat === 'com') { b.nq = 2; b.q = []; b.dn = []; }
  G.bld.push(b);
  for (let j = y; j < y + d.d; j++) for (let i = x; i < x + d.w; i++) W.tree[idx(i, j)] = 0;
  stamp(b, b.id); W.ver++;
  return b;
}
function buyBuilding(t, x, y) {
  const c = costOf(t);
  if (G.coins < c) return false;
  if (countT(t) >= maxOf(t) || BT[t].l > G.lvl || !canPlace(t, x, y)) return false;
  if (BT[t].cat === 'com' && !comDem()) return false;
  G.coins -= c;
  const b = addB(t, x, y);
  syncTrees(); recalc(); addXP(Math.max(2, Math.round(Math.sqrt(c) / 3)));
  bump('build'); ev('build');
  save(); emit('built', b);
  return b;
}
function moveB(b, x, y) {
  if (!canPlace(b.t, x, y, b.id)) return false;
  stamp(b, 0); b.x = x; b.y = y;
  const d = BT[b.t];
  for (let j = y; j < y + d.d; j++) for (let i = x; i < x + d.w; i++) W.tree[idx(i, j)] = 0;
  stamp(b, b.id); syncTrees(); W.ver++; recalc(); save(); return true;
}
function demolish(b) {
  const d = BT[b.t]; if (d.fixed) return false;
  stamp(b, 0); G.bld.splice(G.bld.indexOf(b), 1); W.ver++;
  G.coins += Math.round(costOf(b.t) * .25);
  recalc(); save(); return true;
}
function setRoad(x, y, on) {
  if (!tileOpen(x, y)) return false;
  const i = idx(x, y);
  if (on) {
    if (W.road[i] || W.occ[i]) return false;
    if (G.coins < 10) { emit('toast', 'Pas assez de pièces'); return false; }
    G.coins -= 10; W.road[i] = 1; W.tree[i] = 0; G.roads.push(i); bump('road'); ev('road');
  } else {
    if (!W.road[i] || isHW(x, y)) return false;
    W.road[i] = 0; G.roads.splice(G.roads.indexOf(i), 1);
  }
  W.ver++; return true;
}
function cutTree(x, y) {
  const i = idx(x, y); if (!W.tree[i] || !tileOpen(x, y)) return false;
  W.tree[i] = 0; syncTrees(); W.ver++; addXP(1);
  const sp = rollDrop(.05); save(); return sp || true;
}

/* ---------- objets et entrepôt ---------- */
const has = id => G.items[id] || 0;
function addItem(id, n) { G.items[id] = (G.items[id] || 0) + n; }
function storageUsed() { let s = 0; for (const k in G.items) if (IT[k] && IT[k].cat !== 'sp') s += G.items[k]; return s; }
const storageCap = () => storeCap(G.st);
const storeFree = () => storageCap() - storageUsed();
function hasAll(rec, mult) { for (const k in rec) if (has(k) < rec[k] * (mult || 1)) return false; return true; }
function take(rec) { for (const k in rec) G.items[k] -= rec[k]; }
function missing(rec) { const m = {}; for (const k in rec) { const d = rec[k] - has(k); if (d > 0) m[k] = d; } return m; }
function gemsForMissing(m) { let g = 0; for (const k in m) g += missingGems(k) * m[k]; return g; }
function upgradeStorage() {
  const n = storeNeed(G.st), rec = { etagere: n, palette: n, cadenas: n };
  if (!hasAll(rec)) return false;
  take(rec); G.st++; addXP(20 + G.st * 5); save(); return true;
}
function rollDrop(p) {
  if (R() >= p) return null;
  const full = storageUsed() >= storageCap() * .7;
  const pool = full ? ['etagere', 'palette', 'cadenas', 'etagere', 'palette', 'cadenas', 'piquet', 'plan', 'pioche'] : ['etagere', 'palette', 'cadenas', 'piquet', 'plan', 'pioche'];
  const id = pick(pool); addItem(id, 1); bump('drop');
  return id;
}

/* ---------- terrains ---------- */
function blockBuyable(k) {
  if (W.blocks[k]) return false;
  const bx = k % NB, by = k / NB | 0;
  return [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([a, b]) => { const x = bx + a, y = by + b; return x >= 0 && y >= 0 && x < NB && y < NB && W.blocks[y * NB + x]; });
}
function landRec() { const n = landNeed(G.land); return { piquet: n, plan: n, pioche: n }; }
function buyLand(k) {
  const c = landCost(G.land), rec = landRec();
  if (!blockBuyable(k) || G.coins < c || !hasAll(rec)) return false;
  G.coins -= c; take(rec); G.land++; G.blocks.push(k); W.blocks[k] = 1;
  const bx = (k % NB) * BS, by = (k / NB | 0) * BS;
  for (let y = by; y < by + BS; y++) for (let x = bx; x < bx + BS; x++) { const i = idx(x, y); W.tree[i] = hash2(x, y, 1) < .16 ? 1 + (hash2(x, y, 2) * 3 | 0) : 0; }
  syncTrees(); W.ver++; addXP(40 + G.land * 10); recalc(); save(); return true;
}

/* ---------- usines ---------- */
function factoryAdd(b, it) {
  const i = b.sl.findIndex(s => !s);
  if (i < 0) return false;
  b.sl[i] = { it, e: now() + dur(IT[it].t) };
  bump('start'); save(); return true;
}
function factoryReady(b) { return b.sl ? b.sl.filter(s => s && s.e <= now()) : []; }
function collectFactory(b) {
  const out = []; let blocked = false;
  b.sl.forEach((s, i) => {
    if (!s || s.e > now()) return;
    if (storeFree() < 1) { blocked = true; return; }
    addItem(s.it, 1); out.push(s.it); b.sl[i] = null;
    bump('raw'); bump('p_' + s.it); ev('raw'); addXP(1);
  });
  if (out.length) { b.sl.sort((a, c) => (a ? 1 : 2) - (c ? 1 : 2)); }
  const sp = out.length ? rollDrop(.05) : null;
  if (out.length) save();
  return { out, sp, blocked };
}
function factorySlotCost(b) { return FACT_SLOT_COST[b.ns + 1]; }
function factoryAddSlot(b) {
  const c = factorySlotCost(b); if (!c) return false;
  if (b.ns + 1 >= 5) { if (G.gems < c) return false; G.gems -= c; } else { if (G.coins < c) return false; G.coins -= c; }
  b.ns++; b.sl.push(null); save(); return true;
}

/* ---------- commerces ---------- */
function shopAdd(b, it) {
  const d = IT[it];
  if (b.q.length >= b.nq || !hasAll(d.rec)) return false;
  take(d.rec);
  const last = b.q.length ? b.q[b.q.length - 1].e : now();
  b.q.push({ it, e: Math.max(now(), last) + dur(d.t) });
  save(); return true;
}
function shopTick(b) { let ch = false; while (b.q.length && b.q[0].e <= now()) { b.dn.push(b.q.shift().it); ch = true; } return ch; }
function collectShop(b) {
  const out = []; let blocked = false;
  while (b.dn.length) {
    if (storeFree() < 1) { blocked = true; break; }
    const it = b.dn.shift(); addItem(it, 1); out.push(it);
    bump('good'); bump('p_' + it); ev('good'); addXP(Math.max(2, Math.round(IT[it].v / 25)));
  }
  const sp = out.length ? rollDrop(.09) : null;
  if (out.length) save();
  return { out, sp, blocked };
}
function shopSlotCost(b) { return SHOP_Q_COST[b.nq + 1] || 0; }
function shopAddSlot(b) { const c = shopSlotCost(b); if (!c || G.gems < c) return false; G.gems -= c; b.nq++; save(); return true; }
function speedCost(e) { return gemsFor((e - now()) / 1000 * SPEED); }
function speedFactory(b, i) {
  const s = b.sl[i]; if (!s || s.e <= now()) return false;
  const c = speedCost(s.e); if (G.gems < c) return false;
  G.gems -= c; s.e = now(); save(); return true;
}
function speedShop(b) {
  if (!b.q.length) return false;
  const c = speedCost(b.q[0].e); if (G.gems < c) return false;
  G.gems -= c; const dt = b.q[0].e - now(); b.q.forEach(q => q.e -= dt); shopTick(b); save(); return true;
}
function adSkip(e, ms) { return e - ms; }

/* ---------- maisons ---------- */
function genReq(to) {
  const pool = Object.values(IT).filter(i => i.cat !== 'sp' && i.lvl <= G.lvl && (to > 2 || i.cat === 'raw'));
  let k = to <= 2 ? 1 + (R() < .6) : to <= 4 ? 2 + (R() < .4) : to <= 7 ? 3 : 3 + (R() < .6);
  if (to >= 10) k = 4 + (R() < .4);
  k = Math.min(k, pool.length);
  const req = {}, used = new Set();
  for (let n = 0; n < k; n++) {
    let tot = 0; const ws = pool.map(i => { const w = used.has(i.id) ? 0 : (1 + (i.lvl >= G.lvl - 3 ? 2 : 0) + (i.cat === 'good' && to > 3 ? 1 : 0)); tot += w; return w; });
    let r = R() * tot, j = 0; while (j < pool.length - 1 && (r -= ws[j]) > 0) j++;
    const it = pool[j]; used.add(it.id);
    const q = it.v < 25 ? 1 + Math.floor(R() * (2 + to / 3)) : it.v < 80 ? 1 + Math.floor(R() * (1 + to / 4)) : 1 + (R() < to / 14 ? 1 : 0);
    req[it.id] = Math.max(1, Math.min(q, 6));
  }
  return req;
}
function resBlockers(b) { // raisons qui empêchent d'améliorer
  const r = [], to = b.lvl + 1, s = b.st || {};
  if (b.lvl >= RES_MAX) return [{ k: 'max', t: 'Niveau maximum atteint !' }];
  if (!s.conn) r.push({ k: 'road', t: 'Relie la maison à une route.' });
  ['elec', 'eau', 'dech'].forEach(u => { if (s.lack && s.lack[u]) r.push({ k: u, t: { elec: 'Il manque de l\'électricité.', eau: 'Il manque de l\'eau.', dech: 'Les déchets ne sont pas ramassés.' }[u] }); });
  for (const sv in SVC_NEED) if (to > SVC_NEED[sv] && !(s.cov && s.cov[sv])) r.push({ k: sv, t: { feu: 'Il faut une caserne de pompiers à côté.', pol: 'Il faut un commissariat à côté.', san: 'Il faut une clinique à côté.' }[sv] + svcLock(sv) });
  if ((s.tier || 0) < LAND_NEED[to]) r.push({ k: 'land', t: 'Embellis le quartier avec des parcs (valeur du terrain ' + LAND_NEED[to] + ' requise).' });
  return r;
}
function svcLock(sv) { const t = { feu: 'pompiers', pol: 'police', san: 'clinique' }[sv]; return BT[t].l > G.lvl ? ' (débloquée au niveau ' + BT[t].l + ')' : ''; }
function upgradeRes(b, useGems) {
  if (b.up || b.pend || b.lvl >= RES_MAX || resBlockers(b).length) return false;
  if (!b.req) b.req = genReq(b.lvl + 1);
  const m = missing(b.req);
  if (Object.keys(m).length) {
    if (!useGems) return false;
    const g = gemsForMissing(m); if (G.gems < g) return false;
    G.gems -= g; for (const k in m) addItem(k, m[k]);
  }
  let val = 0; for (const k in b.req) val += IT[k].v * b.req[k];
  take(b.req);
  const to = b.lvl + 1;
  b.up = { s: now(), e: now() + dur(5), to, c: Math.round(val * 1.25 + RES_POP[to] * 2), x: Math.round(val / 5 + to * 6) };
  b.req = null; bump('up'); ev('up'); save(); return true;
}
function collectRes(b) {
  if (!b.pend) return null;
  const p = b.pend; b.pend = null;
  G.coins += p.c; addXP(p.x);
  const sp = rollDrop(.22); save();
  return { c: p.c, x: p.x, sp };
}
function resTick(b) {
  if (b.up && b.up.e <= now()) {
    const u = b.up; b.lvl = u.to; b.up = null;
    if (u.c) b.pend = { c: u.c, x: u.x };
    if (b.lvl < RES_MAX) b.req = genReq(b.lvl + 1);
    return true;
  }
  return false;
}

/* ---------- calcul de la ville (routes, services, population) ---------- */
function recalc() {
  const conn = W.conn; conn.fill(0);
  const hall = G.bld.find(b => b.t === 'mairie');
  const st = [];
  const perim = (b, f) => { const d = BT[b.t]; for (let x = b.x - 1; x <= b.x + d.w; x++) for (let y = b.y - 1; y <= b.y + d.d; y++) { const ins = x >= b.x && x < b.x + d.w && y >= b.y && y < b.y + d.d; const corner = (x < b.x || x >= b.x + d.w) && (y < b.y || y >= b.y + d.d); if (!ins && !corner && inMap(x, y)) f(x, y); } };
  if (hall) perim(hall, (x, y) => { const i = idx(x, y); if (W.road[i] && !conn[i]) { conn[i] = 1; st.push(i); } });
  while (st.length) { const i = st.pop(), x = i % N, y = i / N | 0; [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([a, c]) => { const X = x + a, Y = y + c; if (inMap(X, Y)) { const j = idx(X, Y); if (W.road[j] && !conn[j]) { conn[j] = 1; st.push(j); } } }); }
  G.bld.forEach(b => { let ok = b.t === 'mairie'; if (!ok) perim(b, (x, y) => { if (conn[idx(x, y)]) ok = true; }); b.st = b.st || {}; b.st.conn = ok; });
  // services publics
  const util = { elec: { s: 0, d: 0, on: G.lvl >= UTIL_LVL.elec }, eau: { s: 0, d: 0, on: G.lvl >= UTIL_LVL.eau }, dech: { s: 0, d: 0, on: G.lvl >= UTIL_LVL.dech } };
  G.bld.forEach(b => { const d = BT[b.t]; if (d.cat === 'util' && b.st.conn && !b.bt && !isDmg(b)) util[d.u].s += Math.round(d.cap * capK()); });
  const homes = G.bld.filter(b => b.t === 'maison').sort((a, c) => a.id - c.id);
  const cx = b => b.x + BT[b.t].w / 2, cy = b => b.y + BT[b.t].d / 2;
  const svcs = G.bld.filter(b => BT[b.t].cat === 'svc' && b.st.conn && !isDmg(b));
  const cult = b => BT[b.t].cat === 'cult' && b.st.conn && !b.bt && !isDmg(b);
  const parks = G.bld.filter(b => (BT[b.t].cat === 'parc' && !isDmg(b)) || cult(b));
  let pop = 0, hap = 0, nh = 0, maxL = 0;
  homes.forEach(b => {
    const s = b.st; s.lack = {}; s.cov = {}; let beauty = 0;
    const lv = Math.max(b.lvl, 1);
    for (const u in util) if (util[u].on) { const need = resNeed(lv) * needK(u); if (s.conn && util[u].s - util[u].d >= need) util[u].d += need; else { s.lack[u] = 1; if (s.conn) util[u].d += need; } }
    svcs.forEach(v => { const d = BT[v.t]; if (Math.hypot(cx(v) - cx(b), cy(v) - cy(b)) <= svcR(d)) s.cov[d.s] = 1; });
    parks.forEach(p => { const d = BT[p.t]; if (Math.hypot(cx(p) - cx(b), cy(p) - cy(b)) <= d.r + 1) beauty += d.b * parcK(); });
    s.beauty = beauty; s.tier = beauty >= LAND_STEP[2] ? 3 : beauty >= LAND_STEP[1] ? 2 : beauty >= LAND_STEP[0] ? 1 : 0;
    if (b.lvl > 0) {
      const ok = s.conn && !Object.keys(s.lack).length;
      const p = isDmg(b) ? 0 : RES_POP[b.lvl] * (1 + .2 * s.tier) * (ok ? 1 : s.conn ? .5 : 0);
      s.pop = Math.round(p); pop += s.pop;
      let sv = 0, ns = 0;
      for (const k in SVC_NEED) { const t = { feu: 'pompiers', pol: 'police', san: 'clinique' }[k]; if (BT[t].l <= G.lvl) { ns++; if (s.cov[k]) sv++; } }
      let h = ns ? .4 + .6 * sv / ns : 1; if (!ok) h *= .5; h = Math.min(1, h + .05 * s.tier); s.hap = h;
      hap += h; nh++; maxL = Math.max(maxL, b.lvl);
    } else s.pop = 0;
  });
  const zc = zoneCity(util, svcs, parks, cx, cy); // les zones peintes
  CITY.popH = pop; pop += zc.pop; hap += zc.hap; nh += zc.nh; CITY.popZ = zc.pop;
  CITY.pop = pop; CITY.happy = clamp((nh ? hap / nh : 1) + cityHappyAdj(), 0, 1); CITY.util = util; CITY.maxRes = maxL; CITY.nRes = homes.length;
  zoneDemand(pop, zc.jc, zc.ji, CITY.happy); cityDemAdj(CITY.dem);
  CITY.bonus = Math.min(.5, G.bld.reduce((a, b) => a + (cult(b) ? BT[b.t].tx / 100 : 0), 0)); // écoles, cinémas, musées, stades
  cityMoney(pop, CITY.happy, zc.jc, zc.ji); // pièces par heure : impôts moins entretien et règles
  CITY.cap = Math.max(300, CITY.rate * 4);
  W.ver++;
  emit('city');
}

/* ---------- impôts ---------- */
function collectTax() {
  const c = Math.floor(G.tax); if (c < 1) return 0;
  G.coins += c; G.tax -= c; bump('tax'); ev('tax'); addXP(Math.max(1, Math.round(c / 150))); save(); return c;
}

/* ---------- expérience et niveaux ---------- */
function addXP(n) {
  G.xp += n;
  while (G.xp >= xpNext(G.lvl)) {
    G.xp -= xpNext(G.lvl); G.lvl++;
    const gems = G.lvl % 5 === 0 ? 8 : 3, coins = 150 * G.lvl;
    G.gems += gems; G.coins += coins;
    recalc();
    if (G.orders.length < orderSlots()) fillOrders();
    emit('levelup', { lvl: G.lvl, gems, coins });
  }
}
function bump(k, n) { G.stats[k] = (G.stats[k] || 0) + (n || 1); }
const stat = k => G.stats[k] || 0;

/* ---------- marché (mon étal) ---------- */
function marketList(it, n, p) {
  if (G.mk.list.length >= G.mk.slots || has(it) < n || n < 1) return false;
  G.items[it] -= n;
  const l = { id: G.nid++, it, n, p: Math.max(1, Math.round(p)), ts: now(), sold: 0 };
  G.mk.list.push(l); bump('list'); save(); emit('listed', l); return l;
}
function marketCollect(l) {
  if (!l.sold) return 0;
  G.mk.list.splice(G.mk.list.indexOf(l), 1);
  G.coins += l.p; addXP(Math.max(1, Math.round(l.p / 100))); bump('sold'); ev('sell', l.n); save(); return l.p;
}
function marketCancel(l) {
  if (l.sold) return false;
  G.mk.list.splice(G.mk.list.indexOf(l), 1); addItem(l.it, l.n); save(); return true;
}
function marketSlotCost() { return 10 + (G.mk.slots - MARKET_SLOTS) * 10; }
function npcBuyers(dtMs) { // des marchands achètent les objets à bon prix
  G.mk.list.forEach(l => {
    if (l.sold || l.pend || now() - l.ts < 20000 / SPEED) return;
    const ratio = l.p / (IT[l.it].v * l.n);
    const perMin = .22 * clamp(1.75 - ratio, .04, 1.1);
    if (R() < perMin * dtMs / 60000 * SPEED) {
      if (l.oid && typeof NET !== 'undefined' && NET.on) NET.npcSell(l); else { l.sold = 1; l.by = pick(NPC_NAMES); emit('sold', l); }
    }
  });
}
const NPC_NAMES = ['Le cargo Azur', 'Marchand du port', 'La coopérative', 'Le grossiste', 'Brocante Martin', 'Bazar de la gare', 'Le cargo Boréal', 'Épicerie Lumière'];

/* ---------- marché mondial (achats) ---------- */
function portRefresh(force) {
  if (!force && G.port.next > now()) return false;
  const pool = Object.values(IT).filter(i => i.cat !== 'sp' && i.lvl <= G.lvl);
  G.port.offers = [];
  for (let i = 0; i < 9; i++) {
    const sp = R() < .22, it = sp ? pick(SPECIAL)[0] : pick(pool).id;
    const n = sp ? 1 : IT[it].v < 30 ? 2 + Math.floor(R() * 6) : 1 + Math.floor(R() * 3);
    const p = Math.round(IT[it].v * n * (sp ? 1.3 + R() * .9 : 1.05 + R() * .5));
    G.port.offers.push({ it, n, p, s: pick(NPC_NAMES), sold: 0 });
  }
  G.port.next = now() + 5 * 60000; save(); return true;
}
function buyOffer(o) {
  if (o.sold || G.coins < o.p) return false;
  if (IT[o.it].cat !== 'sp' && storeFree() < o.n) return 'full';
  G.coins -= o.p; addItem(o.it, o.n); o.sold = 1; bump('buy'); ev('buy'); save(); return true;
}

/* ---------- commandes du port ---------- */
const orderSlots = () => G.lvl >= 15 ? 5 : G.lvl >= 10 ? 4 : 3;
function genOrder() {
  const pool = Object.values(IT).filter(i => i.cat !== 'sp' && i.lvl <= G.lvl);
  const k = Math.min(pool.length, 1 + Math.floor(R() * Math.min(3, 1 + G.lvl / 5)));
  const need = {}; let val = 0;
  for (let n = 0; n < k; n++) { let it; do it = pick(pool); while (need[it.id]); const q = it.v < 30 ? 2 + Math.floor(R() * 4) : 1 + Math.floor(R() * 3); need[it.id] = q; val += it.v * q; }
  return { need, c: Math.round(val * 1.6 + 40), x: Math.round(val / 4 + 10), sp: R() < .35 ? pick(SPECIAL)[0] : null, wait: 0 };
}
function fillOrders() { while (G.orders.length < orderSlots()) G.orders.push(genOrder()); }
function deliverOrder(o) {
  if (o.wait > now() || !hasAll(o.need)) return false;
  take(o.need); G.coins += o.c; addXP(o.x);
  if (o.sp) addItem(o.sp, 1);
  const r = { c: o.c, x: o.x, sp: o.sp };
  Object.assign(o, genOrder(), { wait: now() + 60000 / Math.min(SPEED, 30) });
  bump('order'); ev('order'); save(); return r;
}
function skipOrder(o) { Object.assign(o, genOrder(), { wait: now() + 180000 / Math.min(SPEED, 30) }); save(); }

/* ---------- missions du jour ---------- */
const DM = [
  { k: 'raw', t: n => `Produis ${n} matières à l'usine`, n: () => 8 + G.lvl * 2 },
  { k: 'good', t: n => `Fabrique ${n} produits`, n: () => 2 + Math.ceil(G.lvl / 2), l: 3 },
  { k: 'up', t: n => `Améliore ${n} maison${n > 1 ? 's' : ''}`, n: () => 2 + Math.floor(G.lvl / 6) },
  { k: 'tax', t: n => `Récolte ${n} fois les impôts`, n: () => 3 },
  { k: 'sell', t: n => `Vends ${n} objets au marché`, n: () => 3 + Math.floor(G.lvl / 5), l: 4 },
  { k: 'buy', t: n => `Achète ${n} offre${n > 1 ? 's' : ''} au marché mondial`, n: () => 1 + (G.lvl > 10), l: 4 },
  { k: 'order', t: n => `Livre ${n} commandes au port`, n: () => 2, l: 5 },
  { k: 'road', t: n => `Construis ${n} routes`, n: () => 4 },
  { k: 'build', t: n => `Construis ${n} bâtiment${n > 1 ? 's' : ''}`, n: () => 1 }
];
function dailyCheck() {
  const d = today();
  if (G.daily && G.daily.d === d) return false;
  const pool = DM.filter(m => !m.l || m.l <= G.lvl), ms = [];
  while (ms.length < 3 && pool.length) { const m = pool.splice(Math.floor(R() * pool.length), 1)[0]; const n = m.n(); ms.push({ k: m.k, n, p: 0, t: m.t(n), r: dailyReward(ms.length) }); }
  G.daily = { d, m: ms, chest: 0 };
  return true;
}
function dailyReward(i) { return i === 0 ? { c: 300 + G.lvl * 90 } : i === 1 ? { g: 2 + (G.lvl > 10) } : { sp: 1 }; }
function ev(k, n) {
  wkEv(k, n || 1);
  if (!G.daily) return;
  G.daily.m.forEach(m => { if (m.k === k && m.p < m.n) { m.p = Math.min(m.n, m.p + (n || 1)); if (m.p >= m.n) emit('daily', m); } });
}
function giveReward(r) {
  const got = [];
  if (r.c) { G.coins += r.c; got.push(['coin', r.c]); }
  if (r.g) { G.gems += r.g; got.push(['gem', r.g]); }
  if (r.x) { addXP(r.x); got.push(['xp', r.x]); }
  if (r.sp) for (let i = 0; i < r.sp; i++) { const id = pick(SPECIAL)[0]; addItem(id, 1); got.push([id, 1]); }
  if (r.it) for (const k in r.it) { addItem(k, r.it[k]); got.push([k, r.it[k]]); }
  save(); return got;
}
function claimDaily(m) { if (m.p < m.n || m.ok) return null; m.ok = 1; passAdd(15); return giveReward(m.r); }
function claimDailyChest() { if (!G.daily || G.daily.chest || G.daily.m.some(m => !m.ok)) return null; G.daily.chest = 1; return giveReward({ g: 5, sp: 2, c: 500 + G.lvl * 100 }); }

/* ---------- cadeau du jour ---------- */
function giftReady() { return G.gift.last !== today(); }
function claimGift(double) {
  if (!giftReady()) return null;
  const y = new Date(Date.now() - 864e5), yd = y.getFullYear() + '-' + String(y.getMonth() + 1).padStart(2, '0') + '-' + String(y.getDate()).padStart(2, '0');
  G.gift.streak = G.gift.last === yd ? (G.gift.streak + 1) % 7 : 0;
  G.gift.last = today();
  const base = DAILY_GIFT[G.gift.streak], r = {};
  if (base.c) r.c = Math.round(base.c * (1 + G.lvl / 10)) * (double ? 2 : 1);
  if (base.g) r.g = base.g * (double ? 2 : 1);
  if (base.sp) r.sp = base.sp * (double ? 2 : 1);
  return giveReward(r);
}

/* ---------- objectifs (le fil conducteur) ---------- */
const OBJ = [
  { t: 'Construis ta première maison', h: 'Touche « Construire », puis choisis une maison et pose-la près d\'une route.', ok: () => countT('maison') >= 1, r: { c: 150 }, hint: 'bBuild', ty: 'maison' },
  { t: 'Produis du bois à l\'usine', h: 'Touche l\'usine, puis le bois.', ok: () => stat('start') >= 1, r: { c: 100 }, hint: 'usine', sel: '[data-a=fprod][data-p=bois]' },
  { t: 'Récolte ce que l\'usine a produit', h: 'Quand c\'est prêt, une bulle apparaît au-dessus de l\'usine : touche-la.', ok: () => stat('raw') >= 1, r: { x: 10 }, hint: 'usine', sel: '[data-a=fcol]' },
  { t: 'Améliore ta maison', h: 'Touche la maison : elle demande des matières. Donne-les-lui pour qu\'elle grandisse.', ok: () => stat('up') >= 1, r: { c: 300, g: 2 }, hint: 'maison', sel: '[data-a=rup]:not([disabled])' },
  { t: 'Récolte les impôts à la mairie', h: 'Tes habitants paient des impôts : touche la mairie.', ok: () => stat('tax') >= 1, r: { c: 200 }, hint: 'mairie', sel: '[data-a=tax]:not([disabled])' },
  { t: 'Construis 2 autres maisons', ok: () => countT('maison') >= 3, r: { c: 300 }, hint: 'bBuild', ty: 'maison' },
  { t: 'Améliore 4 fois tes maisons', ok: () => stat('up') >= 4, r: { g: 3 }, hint: 'maison', sel: '[data-a=rup]:not([disabled])' },
  { t: 'Construis une centrale électrique', l: 2, h: 'Tes maisons ont besoin d\'électricité pour grandir.', ok: () => countT('centrale') >= 1, r: { c: 500 }, hint: 'bBuild', ty: 'centrale' },
  { t: 'Construis 5 routes', h: 'Touche « Routes » puis glisse le doigt sur la carte.', ok: () => stat('road') >= 5, r: { c: 250 }, hint: 'bRoad' },
  { t: 'Construis 4 maisons', h: 'Chaque maison posée amène des habitants (et des impôts).', ok: () => countT('maison') >= 4, r: { c: 400 }, hint: 'bBuild', ty: 'maison' },
  { t: 'Fais monter une maison au niveau 3', h: 'Plus tes maisons sont grandes, plus ta ville réclame de commerces.', ok: () => CITY.maxRes >= 3, r: { c: 500, g: 2 }, hint: 'maison', sel: '[data-a=rup]:not([disabled])' },
  { t: 'Atteins 150 habitants', h: 'Pose et agrandis tes maisons.', ok: () => CITY.pop >= 150, r: { g: 3 } },
  { t: 'Construis l\'atelier', l: 3, h: 'L\'atelier transforme tes matières en produits.', ok: () => countT('atelier') >= 1, r: { c: 500 }, hint: 'bBuild', ty: 'atelier' },
  { t: 'Fabrique 2 planches', h: 'Touche l\'atelier, puis la planche.', ok: () => stat('p_planche') >= 2, r: { x: 30 }, hint: 'atelier', sel: '[data-a=sq][data-p=planche]' },
  { t: 'Construis un château d\'eau', l: 3, ok: () => countT('chateau') >= 1, r: { c: 600 }, hint: 'bBuild', ty: 'chateau' },
  { t: 'Construis une caserne de pompiers', l: 4, h: 'Sans pompiers, tes maisons restent au niveau 3.', ok: () => countT('pompiers') >= 1, r: { g: 3 }, hint: 'bBuild', ty: 'pompiers' },
  { t: 'Ouvre ton marché', l: 4, ok: () => countT('marche') >= 1, r: { c: 600 }, hint: 'bBuild', ty: 'marche' },
  { t: 'Mets un objet en vente au marché', h: 'Touche le marché, puis une case libre.', ok: () => stat('list') >= 1, r: { c: 300 }, hint: 'marche', sel: '[data-a=mkNew],[data-a=mkPick],[data-a=mkSell]' },
  { t: 'Pose un parc', h: 'Les parcs font monter la valeur du terrain.', ok: () => countCat('parc') >= 1, r: { c: 400 }, hint: 'bBuild', ty: 'banc' },
  { t: 'Construis le port de commerce', l: 5, ok: () => countT('gare') >= 1, r: { g: 4 }, hint: 'bBuild', ty: 'gare' },
  { t: 'Livre une commande au port', ok: () => stat('order') >= 1, r: { c: 800 }, hint: 'gare', sel: '[data-a=ord]:not([disabled])' },
  { t: 'Agrandis l\'entrepôt', h: 'Il faut des étagères, palettes et cadenas : on les trouve au hasard en récoltant, ou au marché mondial.', ok: () => G.st >= 1, r: { g: 5 }, hint: 'entrepot' },
  { t: 'Achète un nouveau terrain', h: 'Touche un panneau « À vendre » au bord de ta ville.', ok: () => G.land >= 1, r: { g: 5 } },
  { t: 'Atteins 1 000 habitants', ok: () => CITY.pop >= 1000, r: { c: 2000 } },
  { t: 'Construis un commissariat', l: 6, ok: () => countT('police') >= 1, r: { g: 4 }, hint: 'bBuild', ty: 'police' },
  { t: 'Fais monter une maison au niveau 6', ok: () => CITY.maxRes >= 6, r: { g: 5 } },
  { t: 'Construis une clinique', l: 8, ok: () => countT('clinique') >= 1, r: { g: 5 }, hint: 'bBuild', ty: 'clinique' },
  { t: 'Atteins 5 000 habitants', ok: () => CITY.pop >= 5000, r: { c: 8000, g: 5 } },
  { t: 'Construis une école', l: 7, h: 'Onglet « Loisirs » : plus de beauté et plus d\'impôts.', ok: () => countT('ecole') >= 1, r: { g: 5 }, hint: 'bBuild', ty: 'ecole' },
  { t: 'Construis l\'aéroport', l: 12, h: 'Remplis l\'avion cargo pour de grosses récompenses.', ok: () => countT('aeroport') >= 1, r: { g: 8 }, hint: 'bBuild', ty: 'aeroport' },
  { t: 'Fais monter une maison au niveau 9', ok: () => CITY.maxRes >= 9, r: { g: 10 } },
  { t: 'Atteins 15 000 habitants', ok: () => CITY.pop >= 15000, r: { c: 25000, g: 10 } },
  { t: 'Construis la grande roue', l: 16, ok: () => countT('granderoue') >= 1, r: { g: 15 } },
  { t: 'Construis la Tour Lumière', l: 20, ok: () => countT('tour') >= 1, r: { g: 25 } },
  { t: 'Fais monter une maison au niveau 12', ok: () => CITY.maxRes >= 12, r: { g: 30 } },
  { t: 'Atteins 50 000 habitants', ok: () => CITY.pop >= 50000, r: { g: 50 } }
];
function curObj() { return OBJ[G.obj] || null; }
function claimObj() { const o = curObj(); if (!o || (o.l && G.lvl < o.l) || !o.ok()) return null; G.obj++; return giveReward(o.r); }

/* ---------- boutique ---------- */
const PACKS = [
  { id: 'gems_30', g: 30, p: '0,99 €' }, { id: 'gems_80', g: 80, p: '1,99 €', tag: '+15 %' },
  { id: 'gems_220', g: 220, p: '4,99 €', tag: '+30 %' }, { id: 'gems_480', g: 480, p: '9,99 €', tag: 'Populaire', hot: 1 },
  { id: 'gems_1050', g: 1050, p: '19,99 €', tag: '+60 %' }, { id: 'gems_2800', g: 2800, p: '49,99 €', tag: 'Meilleure offre', hot: 1 }
];
const STARTER = { id: 'starter', p: '1,99 €', g: 120, c: 15000, sp: { etagere: 2, palette: 2, cadenas: 2, piquet: 2, plan: 2, pioche: 2 } };
function coinPacks() { const b = 2000 + G.lvl * 900; return [{ g: 20, c: b }, { g: 90, c: Math.round(b * 5) }, { g: 250, c: Math.round(b * 15) }]; }
function dealOfDay() {
  const d = today(); let h = 0; for (const ch of d) h = (h * 31 + ch.charCodeAt(0)) | 0;
  const r = rng(h), sp = {};
  for (let i = 0; i < 4; i++) { const id = SPECIAL[Math.floor(r() * 6)][0]; sp[id] = (sp[id] || 0) + 1; }
  return { sp, g: 24, d };
}
function grantProduct(id) {
  const p = PACKS.find(x => x.id === id);
  if (p) { G.gems += p.g; save(); return [['gem', p.g]]; }
  if (id === 'starter') { G.shop.starter = 1; G.gems += STARTER.g; G.coins += STARTER.c; for (const k in STARTER.sp) addItem(k, STARTER.sp[k]); save(); return [['gem', STARTER.g], ['coin', STARTER.c]]; }
  return null;
}
const CHEST_EVERY = 4 * 3600e3;
const chestReady = () => now() - (G.shop.chest || 0) >= CHEST_EVERY;
function openChest() {
  if (!chestReady()) return null; G.shop.chest = now();
  const r = { c: 200 + G.lvl * 120 }; if (R() < .35) r.g = 1 + Math.floor(R() * 3); if (R() < .5) r.sp = 1;
  return giveReward(r);
}

/* ---------- boucle de temps ---------- */
let lastT = now();
function tick() {
  const t = now(), dt = Math.min(t - lastT, 1000 * 3600 * 48); lastT = t;
  let ch = false;
  const done = [];
  G.bld.forEach(b => {
    if (b.bt && b.bt <= t) { b.bt = 0; ch = true; done.push(b); }
    if (b.q && shopTick(b)) ch = true;
    if (b.t === 'maison' && resTick(b)) { ch = true; done.push(b); }
  });
  if (done.length) { recalc(); done.forEach(b => { if (BT[b.t].z) addXP(1); emit('done', b); }); }
  if (CITY.rate) G.tax = Math.min(CITY.cap, G.tax + CITY.rate * dt / 3600e3 * SPEED);
  if (zoneTick(dt)) ch = true;
  clockTick(dt); const fm = feedTick(dt); if (fm) emit('feed', fm);
  npcBuyers(dt);
  if (dailyCheck()) emit('newday');
  if (disCheck()) ch = true;
  G.bld.forEach(b => { if (b.dmg && !b.dmg.on && b.dmg.t <= t) { b.dmg.on = 1; ch = true; recalc(); } });
  if (G.air && G.air.back && G.air.back <= t) { G.air = genAir(); emit('airBack'); ch = true; }
  wkCheck();
  G.last = t;
  return ch;
}
function catchUp() { // progression pendant l'absence
  const away = now() - (G.last || now());
  lastT = G.last || now();
  G.bld.forEach(b => { if (b.q) shopTick(b); if (b.t === 'maison') resTick(b); if (b.bt && b.bt <= now()) b.bt = 0; });
  recalc(); tick();
  return away;
}

/* ---------- sauvegarde ---------- */
const SAVE_KEY = 'citeLumiere.v1';
let saveT = 0;
function save(force) {
  if (W.visit) return;
  const t = now(); if (!force && t - saveT < 1500) { saveT = saveT || t; clearTimeout(save.tm); save.tm = setTimeout(() => save(true), 1600); return; }
  saveT = t;
  try {
    const bl = G.bld.map(b => { const o = Object.assign({}, b); delete o.st; return o; });
    localStorage.setItem(SAVE_KEY, JSON.stringify(Object.assign({}, G, { bld: bl })));
  } catch (e) { console.warn('save', e); }
}
function load() {
  try {
    const s = localStorage.getItem(SAVE_KEY);
    if (!s) return false;
    const g = JSON.parse(s);
    if (!g || g.v !== 1 || !Array.isArray(g.bld)) return false;
    G = g; G.bld.forEach(b => b.st = {});
    G.set = Object.assign({ snd: 1, mus: 1, night: 'auto' }, G.set || {});
    G.shop = Object.assign({ starter: 0, deal: '', chest: 0 }, G.shop || {});
    if (!G.ov) { if (G.obj > 8) G.obj += 3; G.ov = 2; } // 5.0 : trois objectifs « zones » ajoutés après les routes
    if (G.ov < 3) { if (G.set.night === 'auto') G.set.night = 'ville'; G.ov = 3; } // 5.0 : le jour et la nuit suivent l'heure de la ville
    if (G.ov < 4) { G.bld = G.bld.filter(b => BT[b.t] && !BT[b.t].z); G.zn = ''; G.ov = 4; } // 5.7 : plus de bâtiments qui poussent tout seuls
    rebuildWorld(); return true;
  } catch (e) { console.warn('load', e); return false; }
}
function resetGame() { try { localStorage.removeItem(SAVE_KEY); } catch (e) { } newGame(); save(true); }

/* ---------- ville en visite (mode en ligne) ---------- */
const TYPES = Object.keys(BT);
function encodeCity() {
  const bits = new Uint8Array(N * N / 8); G.roads.forEach(i => bits[i >> 3] |= 1 << (i & 7));
  let r = ''; bits.forEach(v => r += String.fromCharCode(v));
  return JSON.stringify({ b: G.bld.map(b => [TYPES.indexOf(b.t), b.x, b.y, b.lvl || 0, b.v || 0, (b.st && b.st.tier) || 0]), r: btoa(r), k: G.blocks, n: G.name, l: G.lvl, p: CITY.pop });
}
function decodeCity(s) {
  const o = JSON.parse(s), w = { road: new Uint8Array(N * N), occ: new Int32Array(N * N), tree: new Uint8Array(N * N), blocks: new Uint8Array(NB * NB), bld: [], conn: new Uint8Array(N * N) };
  (o.k || []).forEach(k => { if (k >= 0 && k < NB * NB) w.blocks[k] = 1; });
  const r = atob(o.r || ''); for (let i = 0; i < r.length && i < N * N / 8; i++) { const v = r.charCodeAt(i); for (let j = 0; j < 8; j++) if (v & (1 << j)) w.road[i * 8 + j] = 1; }
  let id = 1;
  (o.b || []).forEach(a => {
    const t = TYPES[a[0]]; if (!t) return; const d = BT[t];
    const b = { id: id++, t, x: a[1] | 0, y: a[2] | 0, lvl: clamp(a[3] | 0, 0, RES_MAX), v: a[4] | 0, st: { tier: clamp(a[5] | 0, 0, 3), conn: 1 } };
    if (!inMap(b.x, b.y) || !inMap(b.x + d.w - 1, b.y + d.d - 1)) return;
    w.bld.push(b); for (let y = b.y; y < b.y + d.d; y++) for (let x = b.x; x < b.x + d.w; x++) w.occ[idx(x, y)] = b.id;
  });
  for (let i = 0; i < N * N; i++) { const x = i % N, y = i / N | 0; if (w.blocks[blockOf(x, y)] && !w.road[i] && !w.occ[i] && hash2(x, y, 9) < .06) w.tree[i] = 1; }
  return { w, name: String(o.n || 'Ville').slice(0, 40), lvl: o.l | 0, pop: o.p | 0 };
}

/* ================= Coups durs : incendie, tempête, tornade ================= */
const DIS_LVL = 8, AIR_LVL = 12;
const DIS = { feu: { n: 'Incendie', ic: 'feu', v: 'a brûlé' }, tempete: { n: 'Tempête', ic: 'storm', v: 'a été abîmé par la tempête' }, tornade: { n: 'Tornade', ic: 'tornado', v: 'a été touché par la tornade' } };
const isDmg = b => !!(b.dmg && b.dmg.t <= now());
function coveredBy(b, s) { // le bâtiment est-il protégé par ce service ?
  const d = BT[b.t], cx = b.x + d.w / 2, cy = b.y + d.d / 2;
  return G.bld.some(v => { const e = BT[v.t]; return e.cat === 'svc' && e.s === s && v.st && v.st.conn && !isDmg(v) && Math.hypot(v.x + e.w / 2 - cx, v.y + e.d / 2 - cy) <= svcR(e); });
}
function dmgNeed() {
  const pool = Object.values(IT).filter(i => i.cat !== 'sp' && i.lvl <= Math.max(3, G.lvl - 3)), need = {};
  for (let n = 0; n < 2; n++) { const it = pick(pool); need[it.id] = (need[it.id] || 0) + (it.v < 30 ? 2 + Math.floor(R() * 3) : 1 + Math.floor(R() * 2)); }
  return need;
}
function damage(b, k, delay) {
  b.dmg = { k, t: now() + delay, need: dmgNeed(), r: { c: 250 + G.lvl * 80, x: 15 + G.lvl * 2, g: R() < .35 ? 1 + Math.floor(R() * 2) : 0 } };
}
function disCheck(force) {
  if (W.visit || (G.lvl < DIS_LVL && !force)) return false;
  if (!G.dis) { G.dis = { next: now() + 25 * 60000 / SPEED, n: 0 }; return false; }
  if (!force && now() < G.dis.next) return false;
  G.dis.next = now() + (2.5 + R() * 2.5) * 3600e3 / SPEED;
  if (G.bld.filter(b => b.dmg).length >= 4) return false;
  const pool = G.bld.filter(b => { const d = BT[b.t]; return !d.fixed && !d.z && !b.bt && !b.up && !b.dmg && d.cat !== 'parc' && b.t !== 'aeroport'; });
  if (!pool.length) return false;
  const k = typeof force === 'string' ? force : pick(['feu', 'feu', 'tempete', 'tornade']), ev2 = { k, list: [], saved: null };
  if (k === 'feu') {
    const b = pick(pool);
    if (coveredBy(b, 'feu')) { ev2.saved = b; addXP(10 + G.lvl); }
    else if (polOn('alarme') && R() < .5) { ev2.saved = b; ev2.alarm = 1; addXP(5); }
    else { damage(b, k, 7000); ev2.list.push(b); }
  } else if (k === 'tempete') {
    const n = Math.min(pool.length, 2 + (R() < .4)); for (let i = 0; i < n; i++) { const b = pool.splice(Math.floor(R() * pool.length), 1)[0]; damage(b, k, 2500 + i * 1800); ev2.list.push(b); }
  } else {
    const c = pick(pool), cx = c.x + BT[c.t].w / 2, cy = c.y + BT[c.t].d / 2, a = R() * Math.PI * 2, dx = Math.cos(a), dy = Math.sin(a), L = 14;
    ev2.path = [cx - dx * L, cy - dy * L, cx + dx * L, cy + dy * L]; ev2.dur = 12000;
    const hits = pool.map(b => { const ex = b.x + BT[b.t].w / 2 - (cx - dx * L), ey = b.y + BT[b.t].d / 2 - (cy - dy * L), u = ex * dx + ey * dy; return { b, u, d: Math.abs(ex * dy - ey * dx) }; })
      .filter(h => h.d < 2 && h.u > 0 && h.u < 2 * L).sort((p, q) => p.d - q.d).slice(0, 3);
    hits.forEach(h => { damage(h.b, k, h.u / (2 * L) * ev2.dur); ev2.list.push(h.b); });
  }
  G.dis.n++; save(); emit('disaster', ev2); return true;
}
function repairGems(b) { return Math.max(3, Math.ceil(G.lvl / 3)); }
function repairB(b, gems) {
  if (!b.dmg) return null;
  if (gems) { const g = repairGems(b); if (G.gems < g) return null; G.gems -= g; }
  else { if (!hasAll(b.dmg.need)) return null; take(b.dmg.need); }
  const r = b.dmg.r; delete b.dmg; recalc();
  bump('repair'); ev('repair'); passAdd(15); const got = giveReward(r); save(); return got;
}

/* ================= Défi de la semaine ================= */
const WK_TASKS = [
  { k: 'raw', t: 'Produis des matières', n: 20, p: 20 },
  { k: 'good', t: 'Fabrique des produits', n: 8, p: 30, l: 3 },
  { k: 'up', t: 'Améliore des maisons', n: 3, p: 40 },
  { k: 'tax', t: 'Récolte les impôts', n: 5, p: 20 },
  { k: 'sell', t: 'Vends des objets au marché', n: 5, p: 30, l: 4 },
  { k: 'order', t: 'Livre des commandes au port', n: 3, p: 40, l: 5 },
  { k: 'build', t: 'Construis des bâtiments', n: 3, p: 25 },
  { k: 'road', t: 'Construis des routes', n: 15, p: 15 },
  { k: 'repair', t: 'Répare des bâtiments', n: 2, p: 50, l: DIS_LVL },
  { k: 'fly', t: 'Fais décoller l\'avion cargo', n: 1, p: 60, l: AIR_LVL }
];
const WK_TIERS = 3, WEEK = 7 * 864e5;
const wkTarget = (t, tier) => Math.ceil(t.n * (1 + tier * .6));
const wkPts = (t, tier) => Math.round(t.p * (1 + tier * .5));
const WK_MAX = WK_TASKS.reduce((a, t) => { for (let i = 0; i < WK_TIERS; i++) a += wkPts(t, i); return a; }, 0);
const RIVALS = ['Port-Soleil', 'Belle-Rive', 'Val-Doré', 'Cap-Azur', 'Mont-Clair', 'Les Tilleuls', 'Bois-Joli', 'Roche-Blanche', 'Pré-Fleuri'];
function weekStart(t) { const d = new Date(t || now()); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() - (d.getDay() + 6) % 7); return d.getTime(); }
function wkReward(rank) { const c = 2000 + G.lvl * 400; return rank === 1 ? { g: 40, c: c * 3 } : rank === 2 ? { g: 25, c: c * 2 } : rank === 3 ? { g: 15, c: c * 2 } : rank <= 5 ? { g: 8, c } : { g: 3, c: Math.round(c / 2) }; }
function wkBoard(w) { // classement : les autres villes avancent au fil de la semaine
  w = w || G.wk; const r = rng(w.s / 864e5 | 0), k = clamp((now() - w.s) / WEEK, 0, 1), lv = Math.min(1, .35 + G.lvl / 30);
  const rows = RIVALS.map((n, i) => { const fin = WK_MAX * lv * (1.02 - i * .1) * (.85 + r() * .3); return { n, p: Math.round(fin * Math.pow(k, .85) * (.92 + .08 * Math.sin(k * 20 + i))) }; });
  rows.push({ n: G.name || 'Ma Cité', p: w.pts, me: 1 }); rows.sort((a, b) => b.p - a.p || (a.me ? -1 : 1));
  return rows;
}
const wkRank = w => wkBoard(w).findIndex(r => r.me) + 1;
function wkCheck() {
  const s = weekStart();
  if (G.wk && G.wk.s === s) return;
  if (G.wk && G.wk.pts > 0) { const rk = wkRank(Object.assign({}, G.wk, { s: G.wk.s })); G.wkPrev = { rank: rk, pts: G.wk.pts, r: wkReward(rk) }; }
  G.wk = { s, pts: 0, prog: {}, tier: {} };
}
function wkEv(k, n) {
  if (!G.wk || W.visit) return; const t = WK_TASKS.find(x => x.k === k); if (!t || (t.l && t.l > G.lvl)) return;
  G.wk.prog[k] = (G.wk.prog[k] || 0) + n;
  let tier = G.wk.tier[k] || 0;
  while (tier < WK_TIERS && G.wk.prog[k] >= wkTarget(t, tier)) { G.wk.prog[k] -= wkTarget(t, tier); const p = wkPts(t, tier); G.wk.pts += p; passAdd(p); tier++; G.wk.tier[k] = tier; emit('wkTask', { t, p, tier }); }
}
function wkClaimPrev() { const p = G.wkPrev; if (!p) return null; G.wkPrev = null; const got = giveReward(p.r); save(); return got; }

/* ================= Pass du maire (une saison par mois) ================= */
const PASS_N = 25, PASS_STEP = 120, PASS_GOLD = 120;
function passId() { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0'); }
function passCheck() { const id = passId(); if (!G.pass || G.pass.id !== id) G.pass = { id, pts: 0, gold: 0, f: [], o: [] }; return G.pass; }
function passAdd(n) { if (W.visit) return; const p = passCheck(), before = Math.floor(p.pts / PASS_STEP); p.pts += n; const after = Math.min(PASS_N, Math.floor(p.pts / PASS_STEP)); if (after > before && before < PASS_N) emit('passUp', after); }
const passLvl = () => Math.min(PASS_N, Math.floor(passCheck().pts / PASS_STEP));
function passRew(i, gold) { // i : palier 1..25
  const c = 300 + G.lvl * 60;
  if (!gold) return i % 5 === 0 ? { g: 5 } : i % 5 === 2 ? { sp: 1 } : i % 5 === 4 ? { x: 30 + G.lvl * 3 } : { c: c * (1 + (i / 10 | 0)) };
  return i === PASS_N ? { g: 100 } : i % 5 === 0 ? { g: 20 } : i % 3 === 0 ? { sp: 3 } : i % 2 ? { g: 5 } : { c: c * 4 };
}
function passClaim(i, gold) {
  const p = passCheck(), arr = gold ? p.o : p.f;
  if (i > passLvl() || arr.includes(i) || (gold && !p.gold)) return null;
  arr.push(i); const got = giveReward(passRew(i, gold)); save(); return got;
}
const passReady = () => { const p = passCheck(), l = passLvl(); for (let i = 1; i <= l; i++) if (!p.f.includes(i) || (p.gold && !p.o.includes(i))) return true; return false; };
function passBuyGold() { const p = passCheck(); if (p.gold || G.gems < PASS_GOLD) return false; G.gems -= PASS_GOLD; p.gold = 1; save(); return true; }

/* ================= Aéroport : l'avion cargo ================= */
function genAir() {
  const pool = Object.values(IT).filter(i => i.cat === 'good' && i.lvl <= G.lvl), raw = Object.values(IT).filter(i => i.cat === 'raw' && i.lvl <= G.lvl);
  const crates = []; let val = 0;
  for (let i = 0; i < 6; i++) { const it = pick(i < 4 && pool.length ? pool : raw), n = it.v < 30 ? 3 + Math.floor(R() * 3) : 1 + Math.floor(R() * 2); crates.push({ it: it.id, n, ok: 0 }); val += it.v * n; }
  return { crates, back: 0, c: Math.round(val * 2.2 + 200), x: Math.round(val / 3 + 20), g: 2 + Math.floor(R() * 3), sp: 1 + (R() < .4) };
}
function airState() { if (!G.air) G.air = genAir(); return G.air; }
function airFill(i) {
  const a = airState(), c = a.crates[i]; if (!c || c.ok || a.back || has(c.it) < c.n) return false;
  G.items[c.it] -= c.n; c.ok = 1; save(); return true;
}
function airGo() {
  const a = airState(); if (a.back || !a.crates.every(c => c.ok)) return null;
  const got = giveReward({ c: a.c, x: a.x, g: a.g, sp: a.sp });
  a.back = now() + 40 * 60000 / Math.min(SPEED, 600); bump('fly'); ev('fly'); passAdd(25); save(); emit('takeoff'); return got;
}
