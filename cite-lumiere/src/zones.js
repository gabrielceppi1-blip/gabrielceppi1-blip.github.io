'use strict';
/* ================= Zones à peindre : habitations, commerces, industries =================
 Le joueur peint des cases à côté des routes. Quand la demande est positive, des bâtiments
 poussent tout seuls, puis grandissent si le quartier est beau, desservi et protégé. */
const ZT = {
  1: { k: 'zr', n: 'Habitations', c: '#22c55e', ic: 'home' },
  2: { k: 'zc', n: 'Commerces', c: '#3b82f6', ic: 'cart' },
  3: { k: 'zi', n: 'Industries', c: '#eab308', ic: 'fer' }
};
const ZOF = { zr: 1, zc: 2, zi: 3 };
const ZLMAX = { zr: 5, zc: 5, zi: 4 };
const ZPOP = [0, 8, 18, 34, 60, 95]; // habitants selon le niveau
const ZJOB = { zc: [0, 5, 12, 24, 40, 64], zi: [0, 8, 16, 30, 48] }; // emplois selon le niveau
const ZNEED = { zr: [0, 1, 1, 2, 3, 4], zc: [0, 1, 1, 2, 3, 4], zi: [0, 1, 2, 3, 4] }; // électricité / eau / déchets
const ZDEPTH = 3; // on peut peindre jusqu'à 3 cases d'une route
const ZNAME = {
  zr: ['', 'Petite maison', 'Maison familiale', 'Petit immeuble', 'Immeuble', 'Tour d\'habitation'],
  zc: ['', 'Commerce de quartier', 'Boutiques', 'Bureaux', 'Centre d\'affaires', 'Tour de bureaux'],
  zi: ['', 'Atelier', 'Entrepôt', 'Usine', 'Grande usine']
};
const JOBS_P = { ind: 10, com: 8, util: 4, svc: 6, cult: 6, spe: 6 }; // emplois des bâtiments du joueur
const Z = { ver: 0, dver: -1, acc: 0, brush: 3 };
const isZ = b => !!BT[b.t].z;

/* ---- grille des zones (gardée dans la sauvegarde sous forme de texte) ---- */
function zoneLoad() {
  if (!W.zone) { W.zone = new Uint8Array(N * N); W.zd = new Uint8Array(N * N); W.zc = new Uint8Array(N * N); }
  W.zone.fill(0);
  const s = G && G.zn; if (s && s.length === N * N) for (let i = 0; i < N * N; i++) W.zone[i] = s.charCodeAt(i) - 48;
  Z.ver++; Z.dver = -1;
}
function zoneSave() { let s = ''; for (let i = 0; i < N * N; i++) s += String.fromCharCode(48 + W.zone[i]); G.zn = s; }

/* distance à la route (toutes routes) et à une route reliée à la mairie, à travers les cases libres */
function zoneDist() {
  const key = W.ver + '|' + Z.ver; if (Z.dver === key) return; Z.dver = key;
  const run = (out, ok) => {
    out.fill(255); const q = new Int32Array(N * N); let h = 0, t = 0;
    for (let i = 0; i < N * N; i++) if (W.road[i] && ok(i)) { out[i] = 0; q[t++] = i; }
    while (h < t) {
      const i = q[h++], x = i % N, y = i / N | 0, v = out[i] + 1; if (v > ZDEPTH) continue;
      for (const [a, c] of DIRS4) {
        const X = x + a, Y = y + c; if (!inMap(X, Y)) continue; const j = idx(X, Y);
        if (out[j] <= v || W.road[j] || !tileOpen(X, Y)) continue;
        const o = W.occ[j]; if (o) { const b = byId(o); if (!b || !isZ(b)) continue; }
        out[j] = v; q[t++] = j;
      }
    }
  };
  run(W.zd, () => true); run(W.zc, i => W.conn[i]);
}
const DIRS4 = [[1, 0], [-1, 0], [0, 1], [0, -1]];
function zoneOK(x, y) { // peut-on peindre cette case ?
  if (!inMap(x, y) || !tileOpen(x, y)) return false;
  const i = idx(x, y); if (W.road[i] || W.zd[i] > ZDEPTH) return false;
  const o = W.occ[i]; if (o) { const b = byId(o); if (!b || !isZ(b)) return false; }
  return true;
}

/* ---- peindre ---- */
let zPainted = 0;
function zonePaint(x, y, z) {
  zoneDist();
  const r = Z.brush === 3 ? 1 : 0;
  for (let j = y - r; j <= y + r; j++) for (let i = x - r; i <= x + r; i++) {
    if (!zoneOK(i, j)) continue;
    const k = idx(i, j); if (W.zone[k] === z) continue;
    const o = W.occ[k]; if (o) { const b = byId(o); if (b && isZ(b)) zoneRemove(b); }
    W.zone[k] = z; zPainted++;
  }
  if (zPainted) { Z.ver++; }
}
function zoneRemove(b) { stamp(b, 0); G.bld.splice(G.bld.indexOf(b), 1); W.ver++; }
function zoneEndPaint() { if (!zPainted) return false; zPainted = 0; zoneSave(); recalc(); save(); return true; }
function zoneCount() { const n = [0, 0, 0, 0]; if (W.zone) for (let i = 0; i < N * N; i++) n[W.zone[i]]++; return n; }

/* ---- croissance ---- */
function zoneCand(z) {
  zoneDist();
  let best = [], bd = 99;
  for (let i = 0; i < N * N; i++) {
    if (W.zone[i] !== z || W.occ[i] || W.road[i]) continue;
    const d = W.zc[i]; if (d > ZDEPTH) continue;
    const x = i % N, y = i / N | 0; if (!tileOpen(x, y)) continue;
    if (d < bd) { bd = d; best = [i]; } else if (d === bd) best.push(i);
  }
  return best.length ? best[Math.floor(R() * best.length)] : -1;
}
function zoneSpawn(t, i) {
  const x = i % N, y = i / N | 0, b = addB(t, x, y);
  b.lvl = 1; b.v = Math.floor(R() * 4096); b.zt = now(); b.bt = now() + 1800;
  return b;
}
function zoneCap(b) { // niveau maximum que le quartier permet
  const s = b.st || {}, tier = s.lv || 0, ok = s.conn && !(s.lack && Object.keys(s.lack).length);
  if (!ok) return b.lvl;
  const svcOK = k => { const t = { feu: 'pompiers', pol: 'police', san: 'clinique' }[k]; return BT[t].l > G.lvl || (s.cov && s.cov[k]); };
  if (b.t === 'zr') { let c = 2 + Math.min(3, tier); if (!svcOK('feu')) c = Math.min(c, 2); if (!svcOK('pol')) c = Math.min(c, 3); if (!svcOK('san')) c = Math.min(c, 4); return c; }
  if (b.t === 'zc') { let c = 2 + Math.min(3, tier); if (!svcOK('pol')) c = Math.min(c, 3); return c; }
  let c = 2 + (G.lvl >= 10) + (G.lvl >= 18); if (!svcOK('feu')) c = Math.min(c, 2); return c;
}
function zoneStep() {
  const D = CITY.dem; if (!D) return false;
  let ch = false;
  for (const z of [1, 2, 3]) {
    const t = ZT[z].k, dm = D[t];
    if (dm > .05 && R() < .3 + dm * .7) { const i = zoneCand(z); if (i >= 0) { zoneSpawn(t, i); ch = true; } }
    if (dm > -.15 && R() < .4) { // un bâtiment grandit
      const tn = now(), L = G.bld.filter(b => b.t === t && !b.bt && !b.dmg && b.lvl < ZLMAX[t] && tn - (b.zt || 0) > 40000 / SPEED && b.lvl < zoneCap(b));
      if (L.length) { const b = L[Math.floor(R() * L.length)]; b.lvl++; b.zt = tn; ch = true; emit('zoneUp', b); }
    }
    if (dm < -.6 && R() < .06) { // trop d'offre : un petit bâtiment ferme
      const L = G.bld.filter(b => b.t === t && !b.bt && b.lvl === 1);
      if (L.length) { zoneRemove(L[Math.floor(R() * L.length)]); ch = true; }
      else { const H = G.bld.filter(b => b.t === t && !b.bt && b.lvl > 1); if (H.length) { const b = H[Math.floor(R() * H.length)]; b.lvl--; b.zt = now(); ch = true; } } // des gens s'en vont
    }
  }
  if (ch) { syncTrees(); recalc(); }
  return ch;
}
function zoneTick(dt) {
  return false; // 5.7 : rien ne pousse tout seul, le joueur pose ses bâtiments
  if (W.visit || !W.zone) return false;
  Z.acc = Math.min(Z.acc + dt * SPEED * SIM.k, 60000);
  let ch = false, n = 0;
  while (Z.acc >= 1500 && n < 40) { Z.acc -= 1500; n++; if (zoneStep()) ch = true; }
  return ch;
}

/* ---- la ville : habitants, emplois, demande (appelé par recalc) ---- */
function zoneCity(util, svcs, parks, cx, cy) {
  const zs = G.bld.filter(isZ);
  Z.dver = -1; zoneDist(); // les bâtiments au fond d'une zone sont desservis par les cases devant eux
  zs.forEach(b => { b.st = b.st || {}; b.st.conn = W.zc[idx(b.x, b.y)] <= ZDEPTH; });
  const polS = G.bld.filter(b => b.t === 'zi' || b.t === 'usine' || b.t === 'centrale' || b.t === 'dechets').map(b => ({ x: cx(b), y: cy(b), p: b.t === 'zi' ? (.6 + b.lvl * .5) * indPolK() : b.t === 'usine' ? 3 * indPolK() : 2 }));
  let pop = 0, jc = 0, ji = 0, hap = 0, nh = 0;
  zs.sort((a, c) => a.id - c.id).forEach(b => {
    const s = b.st; s.lack = {}; s.cov = {}; let beauty = 0, pol = 0;
    const lv = b.bt ? 0 : b.lvl || 1;
    if (lv) for (const u in util) if (util[u].on) { const need = ZNEED[b.t][lv] * needK(u); if (s.conn && util[u].s - util[u].d >= need) util[u].d += need; else { s.lack[u] = 1; if (s.conn) util[u].d += need; } }
    svcs.forEach(v => { const d = BT[v.t]; if (Math.hypot(cx(v) - cx(b), cy(v) - cy(b)) <= svcR(d)) s.cov[d.s] = 1; });
    parks.forEach(p => { const d = BT[p.t]; if (Math.hypot(cx(p) - cx(b), cy(p) - cy(b)) <= d.r + 1) beauty += d.b * parcK(); });
    polS.forEach(p => { const d = Math.hypot(p.x - cx(b), p.y - cy(b)); if (d < 5 && d > .1) pol += p.p * (1 - d / 5); });
    s.beauty = beauty; s.pol = Math.round(pol * 10) / 10;
    const tier = beauty >= LAND_STEP[2] ? 3 : beauty >= LAND_STEP[1] ? 2 : beauty >= LAND_STEP[0] ? 1 : 0;
    s.lv = Math.max(0, tier - (b.t === 'zr' ? (pol > 1.5) + (pol > 4) : 0)); s.tier = s.lv;
    const ok = s.conn && !Object.keys(s.lack).length, f = isDmg(b) || !lv ? 0 : ok ? 1 : s.conn ? .5 : 0;
    if (b.t === 'zr') {
      s.pop = Math.round(ZPOP[lv] * (1 + .1 * s.lv) * f); pop += s.pop;
      let sv = 0, ns = 0; for (const k in SVC_NEED) { const t = { feu: 'pompiers', pol: 'police', san: 'clinique' }[k]; if (BT[t].l <= G.lvl) { ns++; if (s.cov[k]) sv++; } }
      let h = ns ? .45 + .55 * sv / ns : 1; if (!ok) h *= .5; h = clamp(h + .05 * s.lv - Math.min(.35, pol * .07), 0, 1);
      if (lv) { hap += h; nh++; } s.hap = h;
    } else { s.pop = 0; s.jobs = Math.round(ZJOB[b.t][lv] * f); if (b.t === 'zc') jc += s.jobs; else ji += s.jobs; }
  });
  return { pop, jc, ji, hap, nh };
}
function zoneDemand(pop, jc, ji, happy) {
  let jp = 0; G.bld.forEach(b => { const d = BT[b.t]; if (!d.z && !b.bt && b.st && b.st.conn) jp += b.t === 'mairie' ? 12 : JOBS_P[d.cat] || 0; });
  const workers = pop * .5, jobs = jc + ji + jp;
  const tz = taxDem; // impôts plus hauts = moins de demande
  const dR = clamp((jobs * 1.25 + 60 - workers) / Math.max(40, workers * .3) + (happy - .6) * .6 - tz('r'), -1, 1);
  const dC = clamp((pop * .2 + 10 - jc) / Math.max(12, pop * .06) - tz('c'), -1, 1);
  const dI = clamp((pop * .15 + jc * .2 + 10 - ji) / Math.max(12, pop * .05) - tz('i'), -1, 1);
  CITY.jobs = jobs; CITY.workers = Math.round(workers); CITY.jc = jc; CITY.ji = ji; CITY.jp = jp;
  CITY.dem = { zr: dR, zc: dC, zi: dI };
}
function zoneFree(z) { zoneDist(); let n = 0; for (let i = 0; i < N * N; i++) if (W.zone[i] === z && !W.occ[i] && !W.road[i] && W.zc[i] <= ZDEPTH) n++; return n; }
/* le conseil du moment, en une phrase simple */
function zoneTip() {
  const D = CITY.dem; if (!D) return '';
  const lackU = ['elec', 'eau', 'dech'].find(u => CITY.util[u] && CITY.util[u].on && CITY.util[u].d > CITY.util[u].s);
  if (lackU) return { elec: 'Il manque de l\'électricité : construis une centrale, sinon tes quartiers ne grandissent plus.', eau: 'Il manque de l\'eau : construis un château d\'eau.', dech: 'Les déchets s\'entassent : construis une déchetterie.' }[lackU];
  const k = ['zr', 'zc', 'zi'].sort((a, b) => D[b] - D[a])[0], z = ZOF[k], nm = ZT[z].n.toLowerCase();
  if (D[k] <= .05) return 'Pas de demande pour l\'instant. Ajoute des parcs et des services pour attirer du monde.';
  if (zoneFree(z) < 3) return `Ta ville réclame des ${nm} : peins-en d'autres le long des routes !`;
  return `Des ${nm} vont pousser dans tes zones.`;
}
