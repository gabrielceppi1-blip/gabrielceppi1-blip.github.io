'use strict';
/* ================= Affichage de la ville ================= */
const cv = document.getElementById('cv');
const cx2 = cv.getContext('2d');
const RD = {
  W: 0, H: 0, dpr: 1, cam: { x: 0, y: 23 * 2 * HH, z: 1 }, sc: 1, nb: 0,
  mode: { k: 'view' }, chunks: new Map(), sig: new Int32Array(NB * NB), sigVer: -1,
  cars: [], carsVer: -1, parts: [], bubbles: [], pops: new Map(), sel: null, hint: null, t: 0, pinch: false
};
const ZMIN = .32, ZMAX = 2.6, PADT = 46;

RD.dmax = 2; // netteté max (baisse toute seule si le téléphone rame)
function resize() {
  RD.dpr = Math.min(window.devicePixelRatio || 1, RD.dmax);
  RD.W = window.innerWidth; RD.H = window.innerHeight;
  cv.width = Math.round(RD.W * RD.dpr); cv.height = Math.round(RD.H * RD.dpr);
  cv.style.width = RD.W + 'px'; cv.style.height = RD.H + 'px';
  updScale();
}
function bucket(v, cap) { const L = [.5, .75, 1, 1.5, 2, 2.5, 3]; for (const b of L) if (b >= v * .92) return Math.min(b, cap); return cap; }
function updScale() { RD.sc = bucket(RD.cam.z * RD.dpr, 3); }

/* ---- coordonnées ---- */
const w2s = (wx, wy) => [(wx - RD.cam.x) * RD.cam.z + RD.W / 2, (wy - RD.cam.y) * RD.cam.z + RD.H / 2];
const s2w = (sx, sy) => [(sx - RD.W / 2) / RD.cam.z + RD.cam.x, (sy - RD.H / 2) / RD.cam.z + RD.cam.y];
const t2w = (x, y, z) => [(x - y) * HW, (x + y) * HH - (z || 0)];
function s2t(sx, sy) { const [wx, wy] = s2w(sx, sy); return [Math.floor((wy / HH + wx / HW) / 2), Math.floor((wy / HH - wx / HW) / 2)]; }
function clampCam() {
  const c = RD.cam; c.z = clamp(c.z, ZMIN, ZMAX);
  c.x = clamp(c.x, -N * HW * .9, N * HW * .9); c.y = clamp(c.y, N * HH * .15, N * 2 * HH * .95);
}
function focusTile(x, y, z) {
  const [wx, wy] = t2w(x, y); const c = RD.cam;
  RD.anim = { fx: c.x, fy: c.y, fz: c.z, tx: wx, ty: wy, tz: z || c.z, t0: performance.now(), d: 450 };
}

/* ---- nuit ---- */
function nightness() {
  const m = G && G.set.night;
  if (m === 'jour') return 0; if (m === 'nuit') return 1;
  const d = new Date(), h = d.getHours() + d.getMinutes() / 60;
  if (h >= 20.5 || h < 6) return 1;
  if (h >= 18.5) return (h - 18.5) / 2;
  if (h < 7.5) return 1 - (h - 6) / 1.5;
  return 0;
}

/* ---- sol (morceaux mis en cache) ---- */
function chunkSigs() {
  if (RD.sigVer === W.ver) return; RD.sigVer = W.ver;
  for (let by = 0; by < NB; by++) for (let bx = 0; bx < NB; bx++) {
    let h = W.blocks[by * NB + bx] ? 7 : 3;
    for (let y = by * BS - 1; y <= by * BS + BS; y++) for (let x = bx * BS - 1; x <= bx * BS + BS; x++) {
      if (!inMap(x, y)) continue; const i = idx(x, y);
      h = (Math.imul(h, 31) + W.road[i] * 2 + (W.blocks[blockOf(x, y)] ? 1 : 0)) | 0;
    }
    RD.sig[by * NB + bx] = h;
  }
}
function tilePoly(c, x, y, inset) {
  const e = inset || 0; c.beginPath();
  let p = t2w(x + e, y + e); c.moveTo(p[0], p[1]); p = t2w(x + 1 - e, y + e); c.lineTo(p[0], p[1]);
  p = t2w(x + 1 - e, y + 1 - e); c.lineTo(p[0], p[1]); p = t2w(x + e, y + 1 - e); c.lineTo(p[0], p[1]); c.closePath();
}
function drawGroundTile(c, x, y, locked) {
  const i = idx(x, y), edge = x === 0 || y === 0 || x === N - 1 || y === N - 1;
  const hsh = hash2(x, y, 3);
  if (W.road[i] && !locked) { drawRoad(c, x, y); return; }
  tilePoly(c, x, y);
  c.fillStyle = edge ? (hsh < .5 ? '#f2dc98' : '#eed490') : locked ? (hsh < .5 ? '#69ad52' : '#64a64e') : (hsh < .5 ? '#7fcb5d' : '#79c457');
  c.fill();
  if (!edge && hsh > .86) { const [sx, sy] = t2w(x + .5, y + .5); c.fillStyle = locked ? '#5a9846' : '#8fd66a'; c.beginPath(); c.ellipse(sx + (hsh - .9) * 80, sy, 5, 2.5, 0, 0, 7); c.fill(); }
}
function rd(x, y) { return inMap(x, y) && W.road[idx(x, y)] && W.blocks[blockOf(x, y)]; }
function drawRoad(c, x, y) {
  tilePoly(c, x, y); c.fillStyle = '#5a6375'; c.fill();
  const n = rd(x, y - 1), e = rd(x + 1, y), s = rd(x, y + 1), w = rd(x - 1, y);
  const sw = .13, col = '#cfd6df';
  const strip = (pts) => { c.beginPath(); pts.forEach((p, k) => { const q = t2w(p[0], p[1]); k ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath(); c.fillStyle = col; c.fill(); };
  if (!n) strip([[x, y], [x + 1, y], [x + 1, y + sw], [x, y + sw]]);
  if (!s) strip([[x, y + 1 - sw], [x + 1, y + 1 - sw], [x + 1, y + 1], [x, y + 1]]);
  if (!w) strip([[x, y], [x + sw, y], [x + sw, y + 1], [x, y + 1]]);
  if (!e) strip([[x + 1 - sw, y], [x + 1, y], [x + 1, y + 1], [x + 1 - sw, y + 1]]);
  // coins de trottoir
  [[n && w, x, y], [n && e, x + 1 - sw, y], [s && w, x, y + 1 - sw], [s && e, x + 1 - sw, y + 1 - sw]].forEach(([k, a, b]) => { if (k) strip([[a, b], [a + sw, b], [a + sw, b + sw], [a, b + sw]]); });
  const cnt = n + e + s + w;
  const [cxp, cyp] = t2w(x + .5, y + .5);
  c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 1.4; c.setLineDash([4, 4]);
  if (cnt <= 2 || cnt === 0) {
    [[n, x + .5, y], [e, x + 1, y + .5], [s, x + .5, y + 1], [w, x, y + .5]].forEach(([k, a, b]) => { if (k) { const q = t2w(a, b); c.beginPath(); c.moveTo(cxp, cyp); c.lineTo(q[0], q[1]); c.stroke(); } });
  } else {
    c.setLineDash([]); c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 1.6;
    const seg = (a, b, d, e) => { const p1 = t2w(a, b), p2 = t2w(d, e); c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.stroke(); };
    for (let t = .28; t < .75; t += .11) {
      if (n) seg(x + t, y + .05, x + t, y + .2);
      if (s) seg(x + t, y + .8, x + t, y + .95);
      if (w) seg(x + .05, y + t, x + .2, y + t);
      if (e) seg(x + .8, y + t, x + .95, y + t);
    }
  }
  c.setLineDash([]);
}
function chunkCanvas(bx, by) {
  chunkSigs();
  const k = by * NB + bx, sc = RD.sc, nb = RD.nb;
  const key = k + '|' + sc + '|' + nb + '|' + RD.sig[k];
  let ch = RD.chunks.get(key);
  if (ch) { RD.chunks.delete(key); RD.chunks.set(key, ch); return ch; }
  const left = (bx * BS - by * BS - BS) * HW, top = (bx + by) * BS * HH - PADT;
  const w = 2 * BS * HW, h = 2 * BS * HH + PADT + 2;
  const c = document.createElement('canvas'); c.width = Math.ceil(w * sc); c.height = Math.ceil(h * sc);
  const g = c.getContext('2d'); g.setTransform(sc, 0, 0, sc, -left * sc, -top * sc);
  const locked = !W.blocks[k];
  for (let s = 0; s < BS * 2 - 1; s++) for (let x = bx * BS; x < bx * BS + BS; x++) {
    const y = by * BS + s - (x - bx * BS); if (y < by * BS || y >= by * BS + BS) continue;
    drawGroundTile(g, x, y, locked);
  }
  if (locked) {
    // forêt
    C = g; L = null;
    for (let s = 0; s < BS * 2 - 1; s++) for (let x = bx * BS; x < bx * BS + BS; x++) {
      const y = by * BS + s - (x - bx * BS); if (y < by * BS || y >= by * BS + BS) continue;
      const hv = hash2(x, y, 1), edge = x === 0 || y === 0 || x === N - 1 || y === N - 1;
      if (!edge && hv < .34) { const fn = hash2(x, y, 2) < .45 ? pine : tree; fn(x + .5, y + .5, .8 + hash2(x, y, 4) * .35, hash2(x, y, 5) < .5 ? '#3f9e3a' : '#4caf45'); }
    }
    C = null;
    g.setTransform(sc, 0, 0, sc, -left * sc, -top * sc);
    // contour du quartier
    g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 1.5; g.setLineDash([6, 5]);
    tilePoly(g, bx * BS, by * BS); g.beginPath();
    let p = t2w(bx * BS, by * BS); g.moveTo(p[0], p[1]); p = t2w(bx * BS + BS, by * BS); g.lineTo(p[0], p[1]); p = t2w(bx * BS + BS, by * BS + BS); g.lineTo(p[0], p[1]); p = t2w(bx * BS, by * BS + BS); g.lineTo(p[0], p[1]); g.closePath(); g.stroke(); g.setLineDash([]);
  }
  if (nb > 0) {
    g.setTransform(1, 0, 0, 1, 0, 0);
    g.globalCompositeOperation = 'source-atop'; g.fillStyle = `rgba(14,20,58,${.64 * nb / 4})`; g.fillRect(0, 0, c.width, c.height);
    g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, nb / 3);
    g.setTransform(sc, 0, 0, sc, -left * sc, -top * sc);
    if (!locked) for (let y = by * BS; y < by * BS + BS; y++) for (let x = bx * BS; x < bx * BS + BS; x++) {
      if (!W.road[idx(x, y)] || (x * 7 + y * 3) % 3) continue;
      const [sx, sy] = t2w(x + .5, y + .5); const gr = g.createRadialGradient(sx, sy, 0, sx, sy, 26);
      gr.addColorStop(0, 'rgba(255,214,130,.55)'); gr.addColorStop(1, 'rgba(255,214,130,0)'); g.fillStyle = gr; g.beginPath(); g.arc(sx, sy, 26, 0, 7); g.fill();
    }
    g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  }
  ch = { c, left, top, w, h };
  RD.chunks.set(key, ch);
  while (RD.chunks.size > 44) RD.chunks.delete(RD.chunks.keys().next().value);
  return ch;
}

/* ---- voitures ---- */
const CAR_COL = ['#e8484a', '#3a8be0', '#ffc83a', '#f4f6fa', '#4fae4a', '#ff7a3a', '#2b2f3a', '#c55fd6'];
const DIRS = [[0, -1], [1, 0], [0, 1], [-1, 0]];
function initCars() {
  RD.carsVer = W.ver;
  const roads = []; for (let i = 0; i < N * N; i++) if (W.road[i] && W.blocks[blockOf(i % N, i / N | 0)] && (W.visit || W.conn[i])) roads.push(i);
  const want = Math.min(46, Math.floor(roads.length / 4));
  RD.cars = RD.cars.filter(c => W.road[idx(c.tx, c.ty)] && W.road[idx(c.fx, c.fy)]).slice(0, want);
  while (RD.cars.length < want) {
    const i = pick(roads), x = i % N, y = i / N | 0;
    RD.cars.push({ fx: x, fy: y, tx: x, ty: y, p: 1, d: Math.floor(R() * 4), sp: .9 + R() * .7, col: pick(CAR_COL) });
  }
}
function stepCars(dt) {
  if (RD.carsVer !== W.ver) initCars();
  RD.cars.forEach(c => {
    c.p += dt * c.sp * 1.1;
    if (c.p >= 1) {
      c.p = 0; c.fx = c.tx; c.fy = c.ty;
      const opts = [];
      DIRS.forEach(([a, b], k) => { if (rd(c.fx + a, c.fy + b) && k !== (c.d + 2) % 4) opts.push(k); });
      if (!opts.length) { const k = (c.d + 2) % 4; if (rd(c.fx + DIRS[k][0], c.fy + DIRS[k][1])) opts.push(k); }
      if (!opts.length) { c.tx = c.fx; c.ty = c.fy; return; }
      c.d = pick(opts); c.tx = c.fx + DIRS[c.d][0]; c.ty = c.fy + DIRS[c.d][1];
    }
  });
}
function carPos(c) {
  const t = c.p, x = c.fx + .5 + (c.tx - c.fx) * t, y = c.fy + .5 + (c.ty - c.fy) * t;
  const [dx, dy] = DIRS[c.d]; return [x - dy * .2, y + dx * .2]; // file de droite
}
function carSprite(c) {
  const ax = c.d % 2 === 1; // le long de x
  return miniSprite('car' + c.col + ax + RD.nb, 40, 30, 20, 20, Math.min(RD.sc, 2), () => {
    const L0 = ax ? .36 : .2, D0 = ax ? .2 : .36;
    box(-L0 / 2, -D0 / 2, 0, L0, D0, 5, c.col);
    box(-L0 / 2 + (ax ? .08 : .03), -D0 / 2 + (ax ? .03 : .08), 5, L0 - (ax ? .16 : .06), D0 - (ax ? .06 : .16), 4, '#cfe6f5');
    if (RD.nb) { C.globalCompositeOperation = 'source-atop'; C.fillStyle = `rgba(14,20,58,${.5 * RD.nb / 4})`; C.fillRect(-40, -40, 80, 80); C.globalCompositeOperation = 'source-over'; }
  });
}

/* ---- particules ---- */
function puff(x, y, z, kind) { RD.parts.push({ x, y, z, k: kind || 'smoke', t: 0, life: kind === 'dust' ? .9 : 2.6, vx: (R() - .5) * .2, vz: kind === 'dust' ? 12 : 16, r: kind === 'dust' ? 4 : 5 }); }
function stepParts(dt) {
  RD.parts = RD.parts.filter(p => (p.t += dt) < p.life);
  RD.parts.forEach(p => { p.x += p.vx * dt; p.y -= p.vx * dt * .5; p.z += p.vz * dt; p.r += dt * 4; });
}

/* ---- hauteur visuelle d'un bâtiment (pour bulles et sélection) ---- */
function bHeight(b) {
  if (b.t === 'maison') { if (b.lvl <= 2) return 30; const f = Math.round(RES_FLOORS[b.lvl] * (1 + .12 * ((b.st && b.st.tier) || 0))); return 12 + f * (f > 14 ? 7 : 9); }
  return { mairie: 90, usine: 58, centrale: 52, chateau: 60, tour: 300, granderoue: 150, gare: 50, panneau: 34 }[b.t] || (BT[b.t].cat === 'parc' ? 20 : 34);
}

/* ---- zones couvertes par les boutons (on n'y dessine pas de bulles) ---- */
let HUDR = [], HUDT = 0;
function hudRects() {
  const t = performance.now(); if (t - HUDT < 500) return; HUDT = t;
  HUDR = ['topbar', 'util', 'obj', 'rcol', 'mainbar', 'modebar', 'visit'].map(id => { const e = document.getElementById(id); if (!e || e.classList.contains('hide') || !e.offsetParent && getComputedStyle(e).position !== 'fixed') return null; const r = e.getBoundingClientRect(); return r.width && r.height ? r : null; }).filter(Boolean);
}
function underHud(x, y, r) { for (const q of HUDR) if (x + r > q.left && x - r < q.right && y + r > q.top && y - r < q.bottom) return true; return false; }

/* ---- bulles (récoltes) ---- */
function bubbleOf(b) {
  if (W.visit) return null;
  const d = BT[b.t];
  if (b.bt || b.up) return null;
  if (d.cat === 'ind') { const r = factoryReady(b); if (r.length) return { ic: r[0].it, n: r.length, k: 'col' }; }
  if (d.cat === 'com' && b.dn.length) return { ic: b.dn[0], n: b.dn.length, k: 'col' };
  if (b.t === 'maison') {
    if (b.pend) return { ic: 'coin', k: 'col' };
    if (b.st && !b.st.conn) return { ic: 'road', k: 'warn' };
    if (b.st && b.st.lack) { for (const u of ['elec', 'eau', 'dech']) if (b.st.lack[u]) return { ic: u, k: 'warn' }; }
    if (b.lvl < RES_MAX && b.req && hasAll(b.req) && !resBlockers(b).length) return { ic: 'up', k: 'col' };
  }
  if (b.t === 'mairie' && G.tax >= Math.max(20, CITY.cap * .08)) return { ic: 'coin', k: 'col', n: 0 };
  if (b.t === 'marche' && G.mk.list.some(l => l.sold)) return { ic: 'coin', k: 'col' };
  if (b.t === 'gare' && G.orders.some(o => !(o.wait > now()) && hasAll(o.need))) return { ic: 'ship', k: 'col' };
  if (b.t === 'entrepot' && storageUsed() >= storageCap()) return { ic: 'box', k: 'warn' };
  if (b.t === 'panneau') return { ic: 'globe', k: 'info' };
  if (d.cat !== 'parc' && b.st && b.st.conn === false && b.t !== 'panneau') return { ic: 'road', k: 'warn' };
  return null;
}

/* ---- dessin d'une image de bâtiment ---- */
function drawSpriteAt(s, tx, ty, alpha, scale) {
  const [wx, wy] = t2w(tx, ty);
  const [sx, sy] = w2s(wx, wy);
  const k = RD.cam.z / s.sc * RD.dpr * (scale || 1);
  const x = sx * RD.dpr - s.ox * s.sc * k, y = sy * RD.dpr - s.oy * s.sc * k;
  if (x > cv.width || y > cv.height || x + s.W * k < 0 || y + s.H * k < 0) return;
  if (alpha != null) cx2.globalAlpha = alpha;
  if (scale && scale !== 1) {
    // grossit depuis le pied du bâtiment
    const fx = sx * RD.dpr, fy = sy * RD.dpr;
    cx2.drawImage(s.cv, fx + (x - fx), fy + (y - fy), s.W * k, s.H * k);
  } else cx2.drawImage(s.cv, x, y, s.W * k, s.H * k);
  if (alpha != null) cx2.globalAlpha = 1;
}
function spriteFor(b, sc) {
  const d = BT[b.t];
  if (b.bt || (b.up)) return getSprite('site', 5, 0, 0, sc, RD.nb, d.w, d.d, '|' + d.w + 'x' + d.d);
  if (b.t === 'maison') return getSprite('maison', b.lvl, b.v % 16, (b.st && b.st.tier) || 0, sc, RD.nb, 2, 2);
  return getSprite(b.t, 0, 0, 0, sc, RD.nb, d.w, d.d);
}

/* ---- boucle d'affichage ---- */
let lastF = performance.now();
function frame(t) {
  requestAnimationFrame(frame);
  const raw = t - lastF, dt = Math.min(.05, raw / 1000); lastF = t; RD.t += dt;
  // qualité automatique : si l'image est lente pendant ~3 s, on baisse un peu la netteté
  if (raw < 500 && !document.hidden) { RD.ft = (RD.ft || 16) * .97 + raw * .03; RD.fn = (RD.fn || 0) + 1; if (RD.fn > 180 && RD.ft > 30 && RD.dmax > 1.25) { RD.dmax = RD.dmax > 1.6 ? 1.5 : 1.25; RD.fn = 0; resize(); } }
  if (RD.anim) {
    const a = RD.anim, k = Math.min(1, (t - a.t0) / a.d), e = 1 - Math.pow(1 - k, 3);
    RD.cam.x = a.fx + (a.tx - a.fx) * e; RD.cam.y = a.fy + (a.ty - a.fy) * e; RD.cam.z = a.fz + (a.tz - a.fz) * e;
    if (k >= 1) { RD.anim = null; updScale(); }
  }
  if (!G) return;
  const nbNew = Math.round(nightness() * 4);
  if (nbNew !== RD.nb) { RD.nb = nbNew; }
  stepCars(dt); stepParts(dt);
  draw();
}
function draw() {
  const c = cx2, dpr = RD.dpr, z = RD.cam.z, nb = RD.nb;
  c.setTransform(1, 0, 0, 1, 0, 0);
  // mer
  const sea = c.createLinearGradient(0, 0, 0, cv.height);
  sea.addColorStop(0, mixc('#2a8fd8', '#0c1a40', nb / 4 * .8)); sea.addColorStop(1, mixc('#1c6fc0', '#081232', nb / 4 * .8));
  c.fillStyle = sea; c.fillRect(0, 0, cv.width, cv.height);
  c.setTransform(dpr * z, 0, 0, dpr * z, (RD.W / 2 - RD.cam.x * z) * dpr, (RD.H / 2 - RD.cam.y * z) * dpr);
  // reflets de vagues
  c.strokeStyle = nb > 2 ? 'rgba(120,170,255,.12)' : 'rgba(255,255,255,.18)'; c.lineWidth = 2 / z;
  for (let i = 0; i < 18; i++) {
    const a = (i * 97) % 360, ph = (RD.t * .3 + i * .37) % 1;
    const [wx, wy] = t2w(-6 + (i * 13) % (N + 12), N + 2 + (i * 7) % 6);
    c.globalAlpha = Math.sin(ph * Math.PI); c.beginPath(); c.moveTo(wx - 20, wy + ph * 6); c.lineTo(wx + 20, wy + ph * 6); c.stroke();
    const [vx, vy] = t2w(N + 2 + (i * 5) % 6, -6 + (i * 11) % (N + 12));
    c.beginPath(); c.moveTo(vx - 20, vy + ph * 6); c.lineTo(vx + 20, vy + ph * 6); c.stroke();
  }
  c.globalAlpha = 1;
  // bords de l'île
  const cliff = (pts, col) => { c.beginPath(); pts.forEach((p, i) => { const q = t2w(p[0], p[1], p[2]); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath(); c.fillStyle = col; c.fill(); };
  cliff([[0, N, 0], [N, N, 0], [N, N, -14], [0, N, -14]], mixc('#c9a45a', '#2a2a40', nb / 4 * .7));
  cliff([[N, 0, 0], [N, N, 0], [N, N, -14], [N, 0, -14]], mixc('#a8843e', '#20203a', nb / 4 * .7));
  const foam = 'rgba(255,255,255,' + (.35 + .15 * Math.sin(RD.t * 2)) + ')';
  c.strokeStyle = foam; c.lineWidth = 3 / z;
  c.beginPath(); let q = t2w(0, N, -16); c.moveTo(q[0], q[1]); q = t2w(N, N, -16); c.lineTo(q[0], q[1]); q = t2w(N, 0, -16); c.lineTo(q[0], q[1]); c.stroke();
  c.beginPath(); q = t2w(0, N); c.moveTo(q[0] - 4, q[1]); q = t2w(0, 0); c.lineTo(q[0], q[1] - 4); q = t2w(N, 0); c.lineTo(q[0] + 4, q[1]); c.stroke();
  // sol
  c.setTransform(1, 0, 0, 1, 0, 0);
  const [vx0, vy0] = s2w(0, 0), [vx1, vy1] = s2w(RD.W, RD.H);
  for (let s = 0; s < NB * 2 - 1; s++) for (let bx = 0; bx < NB; bx++) {
    const by = s - bx; if (by < 0 || by >= NB) continue;
    const left = (bx * BS - by * BS - BS) * HW, top = (bx + by) * BS * HH - PADT, w = 2 * BS * HW, h = 2 * BS * HH + PADT + 2;
    if (left > vx1 || left + w < vx0 || top > vy1 || top + h < vy0) continue;
    const ch = chunkCanvas(bx, by);
    const [sx, sy] = w2s(left, top);
    c.drawImage(ch.c, Math.floor(sx * dpr), Math.floor(sy * dpr), Math.ceil(w * z * dpr) + 1, Math.ceil(h * z * dpr) + 1);
  }
  // panneaux « à vendre »
  RD.sales = [];
  if (!W.visit) for (let k = 0; k < NB * NB; k++) if (blockBuyable(k)) {
    const bx = k % NB, by = k / NB | 0; const [wx, wy] = t2w(bx * BS + BS / 2, by * BS + BS / 2, 10); const [sx, sy] = w2s(wx, wy);
    if (sx < -60 || sy < -60 || sx > RD.W + 60 || sy > RD.H + 60) continue;
    RD.sales.push({ k, sx, sy });
  }
  // objets triés par profondeur
  const sc = Math.min(RD.sc, 2), objs = [];
  const visible = (x, y, w, d, h) => { const [ax, ay] = t2w(x, y + d), [bx2] = t2w(x + w, y), [, by2] = t2w(x + w, y + d), top = t2w(x, y)[1] - h; return !(bx2 < vx0 - 20 || ax > vx1 + 20 || by2 < vy0 || top > vy1); };
  W.bld.forEach(b => {
    const d = BT[b.t]; if (!visible(b.x, b.y, d.w, d.d, bHeight(b) + 60)) return;
    if (RD.mode.k === 'place' && RD.mode.move === b) return;
    objs.push({ z: b.x + b.y + (d.w + d.d) / 2, b });
  });
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const tv = W.tree[idx(x, y)]; if (!tv || !W.blocks[blockOf(x, y)] || W.occ[idx(x, y)]) continue;
    if (!visible(x, y, 1, 1, 40)) continue; objs.push({ z: x + y + 1, tr: tv, x, y });
  }
  RD.cars.forEach(car => { const [x, y] = carPos(car); if (visible(x - .3, y - .3, .6, .6, 10)) objs.push({ z: x + y, car, x, y }); });
  RD.parts.forEach(p => objs.push({ z: p.x + p.y + 3, p }));
  objs.sort((a, b) => a.z - b.z);
  objs.forEach(o => {
    if (o.b) {
      const b = o.b, pop = RD.pops.get(b.id); let scl = 1;
      if (pop) { const k = (performance.now() - pop) / 400; if (k >= 1) RD.pops.delete(b.id); else scl = 1 + Math.sin(k * Math.PI) * .12; }
      const s = spriteFor(b, sc);
      const sel = RD.sel === b;
      drawSpriteAt(s, b.x, b.y, null, scl);
      if (sel) { c.globalCompositeOperation = 'lighter'; drawSpriteAt(s, b.x, b.y, .18 + .1 * Math.sin(RD.t * 6)); c.globalCompositeOperation = 'source-over'; }
      if ((b.bt || b.up) && R() < .08) puff(b.x + R() * BT[b.t].w, b.y + R() * BT[b.t].d, 0, 'dust');
      if (b.t === 'usine' && b.sl && b.sl.some(s2 => s2 && s2.e > now()) && R() < .05) puff(b.x + 1.6, b.y + .45, 58);
      if (b.t === 'centrale' && R() < .04) puff(b.x + 1.15, b.y + .85, 52);
    } else if (o.tr) {
      const s = miniSprite('tree' + o.tr + RD.nb, 44, 62, 22, 54, Math.min(RD.sc, 2), () => {
        if (o.tr === 2) pine(0, 0, .9); else tree(0, 0, o.tr === 3 ? .75 : .9, o.tr === 3 ? '#5dbb4a' : '#4caf45');
        if (RD.nb) { C.setTransform(1, 0, 0, 1, 0, 0); C.globalCompositeOperation = 'source-atop'; C.fillStyle = `rgba(14,20,58,${.62 * RD.nb / 4})`; C.fillRect(0, 0, 200, 200); C.globalCompositeOperation = 'source-over'; }
      });
      const [wx, wy] = t2w(o.x + .5, o.y + .5), [sx, sy] = w2s(wx, wy), k = RD.cam.z / s.sc * RD.dpr;
      c.drawImage(s.cv, sx * dpr - s.ox * s.sc * k, sy * dpr - s.oy * s.sc * k, s.W * k, s.H * k);
    } else if (o.car) {
      const s = carSprite(o.car), [wx, wy] = t2w(o.x, o.y), [sx, sy] = w2s(wx, wy), k = RD.cam.z / s.sc * RD.dpr;
      c.drawImage(s.cv, sx * dpr - s.ox * s.sc * k, sy * dpr - s.oy * s.sc * k, s.W * k, s.H * k);
      if (nb > 1) { const dx = DIRS[o.car.d]; const [hx, hy] = w2s(...t2w(o.x + dx[0] * .35, o.y + dx[1] * .35)); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(hx * dpr, hy * dpr, 0, hx * dpr, hy * dpr, 10 * z * dpr); g.addColorStop(0, 'rgba(255,240,190,.7)'); g.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = g; c.beginPath(); c.arc(hx * dpr, hy * dpr, 10 * z * dpr, 0, 7); c.fill(); c.globalCompositeOperation = 'source-over'; }
    } else if (o.p) {
      const p = o.p, [wx, wy] = t2w(p.x, p.y, p.z), [sx, sy] = w2s(wx, wy), a = 1 - p.t / p.life;
      c.fillStyle = p.k === 'dust' ? `rgba(200,170,120,${a * .6})` : nb > 2 ? `rgba(150,160,190,${a * .35})` : `rgba(240,240,240,${a * .6})`;
      c.beginPath(); c.arc(sx * dpr, sy * dpr, p.r * z * dpr, 0, 7); c.fill();
    }
  });
  // mode pose / déplacement
  const m = RD.mode;
  if (m.k === 'place') {
    const d = BT[m.t], ok = canPlace(m.t, m.x, m.y, m.move ? m.move.id : 0);
    c.setTransform(dpr * z, 0, 0, dpr * z, (RD.W / 2 - RD.cam.x * z) * dpr, (RD.H / 2 - RD.cam.y * z) * dpr);
    if (d.r) { // portée
      c.fillStyle = d.cat === 'parc' ? 'rgba(120,255,140,.16)' : 'rgba(120,200,255,.18)';
      const cxm = m.x + d.w / 2, cym = m.y + d.d / 2;
      for (let y = Math.floor(cym - d.r - 1); y <= cym + d.r; y++) for (let x = Math.floor(cxm - d.r - 1); x <= cxm + d.r; x++) if (inMap(x, y) && Math.hypot(x + .5 - cxm, y + .5 - cym) <= d.r + (d.cat === 'parc' ? 1 : 0)) { tilePoly(c, x, y, .04); c.fill(); }
    }
    for (let y = m.y; y < m.y + d.d; y++) for (let x = m.x; x < m.x + d.w; x++) { tilePoly(c, x, y, .03); c.fillStyle = ok ? 'rgba(90,230,90,.55)' : 'rgba(255,70,70,.6)'; c.fill(); }
    c.setTransform(1, 0, 0, 1, 0, 0);
    const b = m.move || { t: m.t, lvl: m.t === 'maison' ? 1 : 0, v: 3, st: {} };
    const s = m.move ? spriteFor(m.move, sc) : (m.t === 'maison' ? getSprite('maison', 1, 3, 0, sc, nb, 2, 2) : getSprite(m.t, 0, 0, 0, sc, nb, d.w, d.d));
    drawSpriteAt(s, m.x, m.y, .82);
  }
  if (m.k === 'road' && m.hx != null) {
    c.setTransform(dpr * z, 0, 0, dpr * z, (RD.W / 2 - RD.cam.x * z) * dpr, (RD.H / 2 - RD.cam.y * z) * dpr);
    tilePoly(c, m.hx, m.hy, .03); c.fillStyle = m.erase ? 'rgba(255,70,70,.5)' : 'rgba(255,230,90,.5)'; c.fill();
    c.setTransform(1, 0, 0, 1, 0, 0);
  }
  // bulles
  c.setTransform(dpr, 0, 0, dpr, 0, 0);
  RD.bubbles = [];
  if (m.k === 'view') {
    const bs = clamp(36 * Math.sqrt(z), 26, 46);
    hudRects();
    W.bld.forEach(b => {
      const bb = bubbleOf(b); if (!bb) return;
      if (bb.k === 'warn' && z < .7) return; // alertes seulement de près : moins de fouillis
      const d = BT[b.t], h = Math.min(bHeight(b), 140) + 10;
      const [wx, wy] = t2w(b.x + d.w / 2, b.y + d.d / 2, h); let [sx, sy] = w2s(wx, wy);
      if (sx < -40 || sy < -40 || sx > RD.W + 40 || sy > RD.H + 40) return;
      sy -= bs * .4 + Math.sin(RD.t * 3 + b.id) * 3;
      const r = bb.k === 'warn' ? bs * .32 : bs / 2;
      if (underHud(sx, sy, r)) return;
      c.save(); c.translate(sx, sy);
      c.fillStyle = bb.k === 'warn' ? '#ff5a5a' : bb.k === 'info' ? '#3a8be0' : '#fff'; c.strokeStyle = '#1b2340'; c.lineWidth = 2.5;
      c.beginPath(); c.arc(0, 0, r, 0, 7); c.moveTo(-5, r - 1); c.lineTo(0, r + 7); c.lineTo(5, r - 1); c.fill(); c.stroke();
      c.beginPath(); c.arc(0, 0, r - 1.5, 0, 7); c.fill();
      const im = IMG[bb.ic]; if (im && im.complete) c.drawImage(im, -r * .72, -r * .72, r * 1.44, r * 1.44);
      if (bb.n > 1) { c.fillStyle = '#ff5a3a'; c.beginPath(); c.arc(r * .75, -r * .7, 9, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#fff'; c.font = '800 11px Rubik,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(bb.n, r * .75, -r * .7 + .5); }
      c.restore();
      if (bb.k !== 'warn') RD.bubbles.push({ b, sx, sy, r: r + 6 });
    });
    RD.sales = RD.sales.filter(s => !underHud(s.sx, s.sy - 7, 36));
    RD.sales.forEach(s => {
      const r = 20; c.save(); c.translate(s.sx, s.sy + Math.sin(RD.t * 2 + s.k) * 2);
      c.fillStyle = '#c98a3e'; c.fillRect(-2, 0, 4, 26);
      c.fillStyle = '#fff3d6'; c.strokeStyle = '#1b2340'; c.lineWidth = 2.5;
      c.beginPath(); c.roundRect(-34, -20, 68, 26, 7); c.fill(); c.stroke();
      c.fillStyle = '#1b2340'; c.font = '800 11px Rubik,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('À VENDRE', 0, -7);
      c.restore();
    });
    // flèche d'aide
    if (RD.hint) {
      const b = G.bld.find(x => x.t === RD.hint);
      if (b) {
        const d = BT[b.t], [wx, wy] = t2w(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 140) + 60);
        const [sx, sy] = w2s(wx, wy), bob = Math.sin(RD.t * 5) * 7;
        c.save(); c.translate(sx, sy - 12 + bob);
        c.fillStyle = '#ffd34d'; c.strokeStyle = '#1b2340'; c.lineWidth = 3;
        c.beginPath(); c.moveTo(-11, -26); c.lineTo(11, -26); c.lineTo(11, -8); c.lineTo(20, -8); c.lineTo(0, 12); c.lineTo(-20, -8); c.lineTo(-11, -8); c.closePath(); c.fill(); c.stroke();
        c.restore();
      }
    }
  }
}

/* ---- sélection ---- */
function hitBuilding(sx, sy) {
  let best = null, bz = -1;
  W.bld.forEach(b => {
    const d = BT[b.t];
    const [lx] = w2s(...t2w(b.x, b.y + d.d)), [rx] = w2s(...t2w(b.x + d.w, b.y));
    const [, ty] = w2s(...t2w(b.x, b.y)), [, by2] = w2s(...t2w(b.x + d.w, b.y + d.d));
    const h = (d.cat === 'parc' ? Math.min(bHeight(b), 30) : bHeight(b)) * RD.cam.z;
    if (sx < lx || sx > rx || sy > by2 || sy < ty - h) return;
    // dans le losange ou dans le volume au-dessus
    const [tx, tyy] = s2t(sx, sy);
    const inFoot = tx >= b.x && tx < b.x + d.w && tyy >= b.y && tyy < b.y + d.d;
    const midY = (ty + by2) / 2, cxs = (lx + rx) / 2, hw = (rx - lx) / 2;
    const inBody = sy < midY && Math.abs(sx - cxs) < hw * .85;
    if (!inFoot && !inBody) return;
    const zz = b.x + b.y + d.w + d.d + (inFoot ? 100 : 0);
    if (zz > bz) { bz = zz; best = b; }
  });
  return best;
}

/* ---- entrées tactiles ---- */
const PT = new Map();
let gest = null;
cv.addEventListener('pointerdown', e => {
  cv.setPointerCapture(e.pointerId);
  PT.set(e.pointerId, { x: e.clientX, y: e.clientY });
  RD.anim = null;
  if (PT.size === 1) {
    const m = RD.mode;
    gest = { k: 'pan', x0: e.clientX, y0: e.clientY, t0: performance.now(), moved: 0, cx: RD.cam.x, cy: RD.cam.y };
    if (m.k === 'place') {
      const [tx, ty] = s2t(e.clientX, e.clientY), d = BT[m.t];
      if (tx >= m.x - 1 && tx <= m.x + d.w && ty >= m.y - 1 && ty <= m.y + d.d) { gest.k = 'ghost'; gest.ox = tx - m.x; gest.oy = ty - m.y; }
    } else if (m.k === 'road') { gest.k = 'paint'; paintAt(e.clientX, e.clientY); }
  } else if (PT.size === 2) {
    const [a, b] = [...PT.values()];
    if (gest && gest.k === 'paint') endPaint();
    gest = { k: 'pinch', d0: Math.hypot(a.x - b.x, a.y - b.y), z0: RD.cam.z, mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2, cx: RD.cam.x, cy: RD.cam.y, moved: 99 };
    RD.pinch = true;
  }
});
cv.addEventListener('pointermove', e => {
  const p = PT.get(e.pointerId); if (!p) { if (RD.mode.k === 'road' && e.pointerType === 'mouse') { const [x, y] = s2t(e.clientX, e.clientY); RD.mode.hx = x; RD.mode.hy = y; } return; }
  p.x = e.clientX; p.y = e.clientY;
  if (!gest) return;
  if (gest.k === 'pinch' && PT.size >= 2) {
    const [a, b] = [...PT.values()];
    const d = Math.hypot(a.x - b.x, a.y - b.y), mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
    const z = clamp(gest.z0 * d / gest.d0, ZMIN, ZMAX);
    // garde le point du milieu sous les doigts
    const wx = (gest.mx - RD.W / 2) / gest.z0 + gest.cx, wy = (gest.my - RD.H / 2) / gest.z0 + gest.cy;
    RD.cam.z = z; RD.cam.x = wx - (mx - RD.W / 2) / z; RD.cam.y = wy - (my - RD.H / 2) / z; clampCam();
    return;
  }
  const dx = e.clientX - gest.x0, dy = e.clientY - gest.y0;
  gest.moved = Math.max(gest.moved, Math.hypot(dx, dy));
  if (gest.k === 'pan') { if (gest.moved > 6) { RD.cam.x = gest.cx - dx / RD.cam.z; RD.cam.y = gest.cy - dy / RD.cam.z; clampCam(); } }
  else if (gest.k === 'ghost') { const [tx, ty] = s2t(e.clientX, e.clientY); RD.mode.x = clamp(tx - gest.ox, 0, N - BT[RD.mode.t].w); RD.mode.y = clamp(ty - gest.oy, 0, N - BT[RD.mode.t].d); emit('ghost'); }
  else if (gest.k === 'paint') paintAt(e.clientX, e.clientY);
});
function upPtr(e) {
  if (!PT.has(e.pointerId)) return;
  PT.delete(e.pointerId);
  if (gest && gest.k === 'pinch') { if (PT.size === 0) { gest = null; RD.pinch = false; updScale(); } else if (PT.size === 1) { const p = [...PT.values()][0]; gest = { k: 'pan', x0: p.x, y0: p.y, t0: 0, moved: 99, cx: RD.cam.x, cy: RD.cam.y }; } return; }
  if (!gest) return;
  const g = gest; gest = null;
  if (g.k === 'paint') { endPaint(); return; }
  if (g.moved < 10 && performance.now() - g.t0 < 600) tap(e.clientX, e.clientY);
}
cv.addEventListener('pointerup', upPtr); cv.addEventListener('pointercancel', upPtr);
cv.addEventListener('wheel', e => {
  e.preventDefault();
  const z0 = RD.cam.z, z = clamp(z0 * Math.pow(1.0015, -e.deltaY), ZMIN, ZMAX);
  const wx = (e.clientX - RD.W / 2) / z0 + RD.cam.x, wy = (e.clientY - RD.H / 2) / z0 + RD.cam.y;
  RD.cam.z = z; RD.cam.x = wx - (e.clientX - RD.W / 2) / z; RD.cam.y = wy - (e.clientY - RD.H / 2) / z; clampCam();
  clearTimeout(RD.wt); RD.wt = setTimeout(updScale, 160);
}, { passive: false });
let painted = 0;
function paintAt(sx, sy) {
  const [x, y] = s2t(sx, sy); RD.mode.hx = x; RD.mode.hy = y;
  if (RD.mode.erase) {
    if (W.road[idx(x, y)] && tileOpen(x, y)) { setRoad(x, y, false); painted++; emit('sfx', 'pop'); }
    else if (W.tree[idx(x, y)] && tileOpen(x, y)) { const r = cutTree(x, y); if (r) { emit('treecut', { x, y, sp: r }); } }
  } else if (setRoad(x, y, true)) { painted++; emit('sfx', 'road'); }
}
function endPaint() { if (painted) { painted = 0; recalc(); save(); emit('roads'); } }
function tap(sx, sy) {
  emit('tapAny');
  const m = RD.mode;
  if (m.k === 'place') { const [tx, ty] = s2t(sx, sy); const d = BT[m.t]; m.x = clamp(tx - Math.floor(d.w / 2), 0, N - d.w); m.y = clamp(ty - Math.floor(d.d / 2), 0, N - d.d); emit('ghost'); return; }
  if (m.k === 'road') return;
  for (const bb of RD.bubbles) if (Math.hypot(sx - bb.sx, sy - bb.sy) < bb.r) { emit('bubble', bb.b); return; }
  if (!W.visit) for (const s of RD.sales || []) if (Math.abs(sx - s.sx) < 38 && sy > s.sy - 24 && sy < s.sy + 26) { emit('land', s.k); return; }
  const b = hitBuilding(sx, sy);
  if (b) { emit('tapB', b); return; }
  const [x, y] = s2t(sx, sy);
  if (!inMap(x, y)) { emit('tapNone'); return; }
  if (!W.visit && !tileOpen(x, y)) { const k = blockOf(x, y); if (blockBuyable(k)) emit('land', k); else emit('toast', 'Achète d\'abord les terrains plus proches.'); return; }
  if (W.tree[idx(x, y)] && !W.visit) { emit('tapTree', { x, y }); return; }
  emit('tapNone');
}
window.addEventListener('resize', resize);
