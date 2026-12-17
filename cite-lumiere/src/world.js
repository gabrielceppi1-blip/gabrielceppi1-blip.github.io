'use strict';
/* ================= Le monde autour de la ville =================
   Collines, forêts, montagnes au loin, une vraie côte avec sa plage,
   une île au large et l'autoroute qui arrive en ville. Tout est calculé
   par le code (rien à télécharger). */
const WD = { R: 700, end: 16, endVer: -1, cars: [], sign: null, signName: '' };
const SEA_Y = -.28;
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
/* bruit doux */
function vnoise(x, z, s) {
  const xi = Math.floor(x), zi = Math.floor(z), fx = x - xi, fz = z - zi, ux = fx * fx * (3 - 2 * fx), uz = fz * fz * (3 - 2 * fz);
  const a = hash2(xi, zi, s), b = hash2(xi + 1, zi, s), c = hash2(xi, zi + 1, s), d = hash2(xi + 1, zi + 1, s);
  return a + (b - a) * ux + (c - a) * uz + (a - b - c + d) * ux * uz;
}
function fbm(x, z, s, o) { let v = 0, a = .5, f = 1, t = 0; for (let i = 0; i < (o || 4); i++) { v += vnoise(x * f, z * f, s + i * 7) * a; t += a; a *= .5; f *= 2.03; } return v / t; }
function ridge(x, z, s) { let v = 0, a = .5, f = 1, t = 0; for (let i = 0; i < 5; i++) { const n = 1 - Math.abs(vnoise(x * f, z * f, s + i * 13) * 2 - 1); v += n * n * a; t += a; a *= .5; f *= 2.1; } return v / t; }
/* distance au carré de la ville (0 dedans) */
function boxD(x, z) { const qx = Math.abs(x - N / 2) - N / 2, qz = Math.abs(z - N / 2) - N / 2; return Math.hypot(Math.max(qx, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qz), 0); }
/* la côte : la mer est à l'est, avec une baie */
function shoreX(z) { return 58 + 3.5 * Math.sin(z * .05 + .6) + 2 * Math.sin(z * .14 + 2.1) + Math.max(0, -30 - z) * .45 + Math.max(0, z - 110) * .35; }
const isHW = (x, y) => y === 23 && x < 16 && x >= -1; // l'autoroute qui entre par l'ouest
function worldH(x, z) {
  const d = boxD(x, z), s = x - shoreX(z);
  let up = sstep(8, 60, d) * (1.2 + 17 * Math.pow(fbm(x * .016, z * .016, 3), 1.7));
  up += sstep(70, 190, d) * ridge(x * .009, z * .009, 17) * 34;
  up += sstep(170, 380, d) * ridge(x * .0052, z * .0052, 9) * 100;
  if (x < 2) up *= sstep(2.2, 14 + Math.max(0, -x) * .05, Math.abs(z - 23.5)); // la vallée de l'autoroute
  up *= sstep(2, -22, s);
  let h = -.03 + up;
  if (s > -4.5) h -= (s + 4.5) * .11 + Math.max(0, s) * .3;
  const di = Math.hypot(x - 122, z - 58); // petite île au large
  if (di < 30) h = Math.max(h, -1.6 + 9.5 * (1 - sstep(0, 22, di)) * (.45 + fbm(x * .09, z * .09, 5) * .7));
  return Math.max(h, -14);
}
function dirtAmt(x, z) { return sstep(.64, .72, fbm(x * .07, z * .07, 55, 3)) * sstep(-9, -14, x - shoreX(z)); }
function forestAmt(x, z) {
  const s = x - shoreX(z);
  return sstep(.43, .56, fbm(x * .03, z * .03, 31)) * sstep(-7, -13, s);
}
const WCOL = { grass: new THREE.Color('#33711a'), dry: new THREE.Color('#5c8226'), forest: new THREE.Color('#214d16'), dirt: new THREE.Color('#8a6a42'), alp: new THREE.Color('#6d8a4a'), rock: new THREE.Color('#8b857a'), snow: new THREE.Color('#f2f6fb'), sand: new THREE.Color('#ead7a2'), wet: new THREE.Color('#c4ac78'), deep: new THREE.Color('#5d7a6e') };
function worldCol(x, z, h, ny, out) {
  const s = x - shoreX(z), fn = fbm(x * .03, z * .03, 21);
  out.copy(WCOL.grass).lerp(WCOL.dry, sstep(.52, .75, fn) * .6).lerp(WCOL.forest, sstep(.4, .2, fn) * .3);
  const fa = forestAmt(x, z); out.lerp(WCOL.forest, fa * .7 * sstep(.5, 3, boxD(x, z))); out.lerp(WCOL.dirt, dirtAmt(x, z) * (1 - fa) * .6);
  if (h > 6) out.lerp(WCOL.alp, sstep(6, 30, h) * .7);
  out.lerp(WCOL.rock, Math.max(sstep(.86, .62, ny) * sstep(1, 4, h), sstep(30, 48, h)));
  out.lerp(WCOL.snow, sstep(50, 60, h + fn * 14) * (ny > .5 ? 1 : .35));
  const di = Math.hypot(x - 122, z - 58), beach = Math.max(sstep(-5.6, -3.9, s), di < 30 ? sstep(.7, .2, h) : 0);
  if (h < 1.2) out.lerp(WCOL.sand, beach);
  if (h < -.12) out.lerp(WCOL.wet, sstep(-.12, -.4, h));
  if (h < -.4) out.lerp(WCOL.deep, sstep(-.4, -3, h));
  return out;
}
/* texture de détail (gris, multipliée par la couleur du sol) */
function detailTex() {
  const S = 256, c = mkCanvas(S, S), g = c.getContext('2d'), r = rng(91);
  g.fillStyle = '#d0d0d0'; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 60; i++) {
    const x = r() * S, y = r() * S, rr = 8 + r() * 30, a = .05 + r() * .07, dark = r() < .5;
    for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { const gr = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, rr); gr.addColorStop(0, dark ? `rgba(0,0,0,${a})` : `rgba(255,255,255,${a})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x + dx - rr, y + dy - rr, rr * 2, rr * 2); }
  }
  speckle(g, S, S, .2, 3500, 2, 13);
  return ctex(c, true, true);
}
/* ---------- le terrain ---------- */
(function terrain() {
  const n = 200, R2 = WD.R, off = u => Math.sign(u) * (50 * Math.abs(u) + (R2 - 50) * Math.pow(Math.abs(u), 2.4));
  const xs = []; for (let i = 0; i <= n; i++) xs.push(N / 2 + off(i / n * 2 - 1));
  const nv = (n + 1) * (n + 1), pos = new Float32Array(nv * 3), uv = new Float32Array(nv * 2), col = new Float32Array(nv * 3);
  let k = 0;
  for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++, k++) { const x = xs[i], z = xs[j]; pos[k * 3] = x; pos[k * 3 + 1] = worldH(x, z); pos[k * 3 + 2] = z; uv[k * 2] = x / 7; uv[k * 2 + 1] = z / 7; }
  const ix = [];
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; ix.push(a, c, b, b, c, d); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(ix);
  geo.computeVertexNormals();
  const nr = geo.attributes.normal.array, gain = 1 / .816;
  for (let v = 0; v < nv; v++) { worldCol(pos[v * 3], pos[v * 3 + 2], pos[v * 3 + 1], nr[v * 3 + 1], _c0); col[v * 3] = _c0.r * gain; col[v * 3 + 1] = _c0.g * gain; col[v * 3 + 2] = _c0.b * gain; }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const me = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ vertexColors: true, map: detailTex() }));
  me.receiveShadow = true; me.frustumCulled = false; scene.add(me); WD.terrain = me;
  // profondeur de la mer (pour la couleur et l'écume)
  const DS = 256, DR = 300, data = new Uint8Array(DS * DS * 4);
  for (let j = 0; j < DS; j++) for (let i = 0; i < DS; i++) {
    const x = N / 2 - DR + (i + .5) / DS * 2 * DR, z = N / 2 - DR + (j + .5) / DS * 2 * DR, q = (j * DS + i) * 4;
    data[q] = Math.round(clamp((SEA_Y - worldH(x, z)) / 6, 0, 1) * 255); data[q + 3] = 255;
  }
  const dt = new THREE.DataTexture(data, DS, DS, THREE.RGBAFormat); dt.magFilter = dt.minFilter = THREE.LinearFilter; dt.needsUpdate = true;
  sea.material.uniforms.dep.value = dt; sea.material.uniforms.dbox.value.set(N / 2 - DR, N / 2 - DR, 2 * DR);
})();
/* ---------- forêts ---------- */
(function forest() {
  const pts = [], st = 1.3, lim = 96;
  for (let z = -lim; z < N + lim; z += st) for (let x = -lim; x < N + lim; x += st) {
    const jx = x + (hash2(x * 10 | 0, z * 10 | 0, 41) - .5) * st * .9, jz = z + (hash2(x * 10 | 0, z * 10 | 0, 42) - .5) * st * .9, d = boxD(jx, jz);
    if (d < .8) continue;
    if (jx < 2 && Math.abs(jz - 23.5) < 2.2) continue; // l'autoroute
    const h = worldH(jx, jz); if (h < .05 && d > 6 || h > 34) continue;
    const fa = forestAmt(jx, jz), keep = d > 36 ? Math.pow(36 / d, 2) : 1, hv = hash2(x * 10 | 0, z * 10 | 0, 43);
    if (hv > (fa * .95 + .02) * keep) continue;
    const sc = (1 + hash2(x * 10 | 0, z * 10 | 0, 44) * .75) * (d > 36 ? Math.sqrt(d / 36) : 1) * (d < 10 ? .85 : 1);
    pts.push([jx, h - .02, jz, sc, hash2(x * 10 | 0, z * 10 | 0, 45) < .45 + sstep(4, 18, h) * .5 ? 1 : 0, hash2(x * 10 | 0, z * 10 | 0, 46)]);
  }
  const roundG = mergeGeos([xform(new THREE.CylinderGeometry(.03, .045, .3, 5, 1, true), 0, .15, 0), xform(new THREE.IcosahedronGeometry(.24, 0), 0, .44, 0), xform(new THREE.IcosahedronGeometry(.17, 0), .1, .36, .06)]);
  const pineG = mergeGeos([xform(new THREE.CylinderGeometry(.025, .035, .2, 5, 1, true), 0, .1, 0), xform(new THREE.ConeGeometry(.22, .42, 6), 0, .36, 0), xform(new THREE.ConeGeometry(.16, .34, 6), 0, .58, 0)]);
  const tint = (g, top) => { const p = g.attributes.position, c = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const t = p.getY(i) > top; c[i * 3] = t ? 1 : .55; c[i * 3 + 1] = t ? 1 : .36; c[i * 3 + 2] = t ? 1 : .22; } g.setAttribute('color', new THREE.BufferAttribute(c, 3)); return g; };
  tint(roundG, .2); tint(pineG, .17);
  const nR = pts.filter(p => !p[4]).length, nP = pts.length - nR;
  const mR = new THREE.InstancedMesh(roundG, new THREE.MeshLambertMaterial({ vertexColors: true }), Math.max(1, nR)), mP = new THREE.InstancedMesh(pineG, new THREE.MeshLambertMaterial({ vertexColors: true }), Math.max(1, nP));
  let a = 0, b = 0;
  for (const [x, y, z, s, pine, h] of pts) {
    _m4.compose(_v.set(x, y, z), _q.setFromEuler(_e.set(0, h * 6.28, 0)), _s3.set(s, s * (.9 + h * .3), s));
    _c0.setHSL(.23 + h * .08 + (pine ? .07 : 0), .55 + h * .25, pine ? .13 + h * .05 : .2 + h * .1);
    if (pine) { mP.setMatrixAt(b, _m4); mP.setColorAt(b++, _c0); } else { mR.setMatrixAt(a, _m4); mR.setColorAt(a++, _c0); }
  }
  mR.count = a; mP.count = b;
  for (const m of [mR, mP]) { m.frustumCulled = false; scene.add(m); }
  WD.trees = pts.length;
})();
/* ---------- rochers ---------- */
const ROCK_G = (() => { const g = new THREE.IcosahedronGeometry(.3, 0); g.translate(0, .1, 0); return g; })();
const ROCK_M = new THREE.MeshLambertMaterial({ color: '#fff', flatShading: true });
function rockAt(m, i, x, y, z, s, h) {
  _m4.compose(_v.set(x, y, z), _q.setFromEuler(_e.set(h * .4, h * 9, h * .3)), _s3.set(s * (1 + h * .8), s * (.55 + h * .5), s * (1 + (1 - h) * .5)));
  m.setMatrixAt(i, _m4); m.setColorAt(i, _c0.setHSL(.08 + h * .05, .05 + h * .05, .27 + h * .12));
}
TREES.rock = new THREE.InstancedMesh(ROCK_G, ROCK_M, 300); TREES.rock.setColorAt(0, _c0.set('#fff')); TREES.rock.count = 0; TREES.rock.castShadow = TREES.rock.receiveShadow = true; scene.add(TREES.rock);
(function rocks() {
  const list = [];
  for (let z = -90; z < N + 90; z += 2.2) for (let x = -90; x < N + 90; x += 2.2) {
    const d = boxD(x, z), hv = hash2(x * 10 | 0, z * 10 | 0, 61); if (d < .8 || hv > .045) continue;
    const jx = x + hash2(x * 10 | 0, z * 10 | 0, 62) * 2, jz = z + hash2(x * 10 | 0, z * 10 | 0, 63) * 2;
    if (jx < 2 && Math.abs(jz - 23.5) < 2.4) continue; const h = worldH(jx, jz); if (h < .02 && d > 6) continue;
    const n = 1 + (hash2(x * 10 | 0, z * 10 | 0, 64) * 3 | 0);
    for (let k = 0; k < n; k++) list.push([jx + (k ? (hash2(k, x * 10 | 0, 65) - .5) * 1.4 : 0), h - .05, jz + (k ? (hash2(k, z * 10 | 0, 66) - .5) * 1.4 : 0), (k ? .7 : 1.3) * (1 + sstep(10, 80, d) * 1.5), hash2(k, x * 7 + z | 0, 67)]);
  }
  const m = new THREE.InstancedMesh(ROCK_G, ROCK_M, Math.max(1, list.length));
  list.forEach((r, i) => rockAt(m, i, ...r)); m.castShadow = true; m.receiveShadow = true; scene.add(m);
})();
/* ---------- la plage : parasols et serviettes sur le sable ---------- */
(function beach() {
  const r = rng(77), spots = [];
  for (let z = -40 + r() * 3; z < 105; z += 1.3 + r() * 2.4) {
    if (r() < .18) continue;
    const x = shoreX(z) - 2.4 - r() * 1.4, y = worldH(x, z); if (y < SEA_Y + .03) continue; spots.push([x, y, z]);
  }
  const n = spots.length, cols = ['#e8433a', '#f2b632', '#2f86e8', '#2fbf4f', '#ff7eb6', '#ffffff', '#9b5cf0'];
  const pole = new THREE.InstancedMesh(new THREE.CylinderGeometry(.014, .014, .6, 5).translate(0, .3, 0), lam('#e8e8e8'), n);
  const top = new THREE.InstancedMesh(new THREE.ConeGeometry(.38, .17, 8, 1, true).translate(0, .62, 0), new THREE.MeshLambertMaterial({ color: '#fff', side: THREE.DoubleSide }), n);
  const tow = new THREE.InstancedMesh(new THREE.BoxGeometry(.22, .012, .44), new THREE.MeshLambertMaterial({ color: '#fff' }), n);
  spots.forEach(([x, y, z], i) => {
    _m4.compose(_v.set(x, y, z), _q.setFromEuler(_e.set(0, 0, (r() - .5) * .2)), _one); pole.setMatrixAt(i, _m4); top.setMatrixAt(i, _m4); top.setColorAt(i, _c0.set(cols[i % cols.length]));
    _m4.compose(_v.set(x + .2, y + .01, z + .15), _q.setFromEuler(_e.set(0, r() * 3, 0)), _one); tow.setMatrixAt(i, _m4); tow.setColorAt(i, _c0.set(cols[(i + 3) % cols.length]));
  });
  for (const m of [pole, top, tow]) { m.castShadow = m !== tow; scene.add(m); }
  // un phare sur l'île
  const m = new Mdl(), x = 122, z = 58, y = worldH(x, z);
  Cyl(m, 0, 0, 0, .32, .42, 2.6, M.white(), 12); Cyl(m, 0, .55, 0, .335, .37, .45, lam('#d23a32'), 12); Cyl(m, 0, 1.55, 0, .3, .33, .45, lam('#d23a32'), 12);
  Cyl(m, 0, 2.6, 0, .22, .22, .4, glowMat('#fff6c0', '#fff3a0'), 10); Cone(m, 0, 3, 0, .32, .4, lam('#2b3d5c'), 10);
  const g = m.group(); g.position.set(x, y - .1, z); scene.add(g);
})();
/* ---------- l'autoroute ---------- */
(function highway() {
  const X0 = -WD.R, L = -X0, c = mkCanvas(128, 128), g = c.getContext('2d');
  g.fillStyle = g.createPattern(patCanvas('asph'), 'repeat'); g.fillRect(0, 0, 128, 128);
  g.fillStyle = '#bdb8ad'; g.fillRect(0, 0, 128, 12); g.fillRect(0, 116, 128, 12);
  g.fillStyle = 'rgba(60,58,52,.6)'; g.fillRect(0, 12, 128, 2); g.fillRect(0, 114, 128, 2);
  g.fillStyle = 'rgba(255,255,255,.9)'; g.fillRect(0, 19, 128, 3); g.fillRect(0, 106, 128, 3); g.fillRect(0, 62, 64, 4);
  g.fillStyle = 'rgba(30,32,36,.18)'; g.fillRect(0, 36, 128, 6); g.fillRect(0, 86, 128, 6);
  const t = ctex(c, true); t.repeat.set(L, 1);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(L, 1).rotateX(-Math.PI / 2), new THREE.MeshLambertMaterial({ map: t }));
  road.position.set(X0 / 2, 0, 23.5); road.receiveShadow = true; scene.add(road);
  // glissières
  const rail = lam('#c9ccd1');
  for (const z of [23.03, 23.97]) { const m = new THREE.Mesh(new THREE.BoxGeometry(L - 8, .04, .02), rail); m.position.set((X0 - 8) / 2, .08, z); scene.add(m); }
  const posts = new THREE.InstancedMesh(new THREE.BoxGeometry(.02, .09, .02).translate(0, .045, 0), rail, 120); let np = 0;
  for (let x = -8; x > -128 && np < 118; x -= 2) for (const z of [23.03, 23.97]) { _m4.compose(_v.set(x, 0, z), _q.identity(), _one); posts.setMatrixAt(np++, _m4); }
  posts.count = np; scene.add(posts);
  // lampadaires
  const pole = new THREE.InstancedMesh(TREES.pole.geometry, TREES.pole.material, 60), head = new THREE.InstancedMesh(TREES.head.geometry, TREES.head.material, 60); let nl = 0;
  for (let x = -2.5, s = 0; x > -150 && nl < 60; x -= 5, s ^= 1) { _m4.compose(_v.set(x, 0, s ? 23.93 : 23.07), _q.setFromEuler(_e.set(0, s ? Math.PI / 2 : -Math.PI / 2, 0)), _one); pole.setMatrixAt(nl, _m4); head.setMatrixAt(nl++, _m4); }
  pole.count = head.count = nl; pole.castShadow = true; scene.add(pole, head);
  // panneau d'entrée de ville
  const sc = mkCanvas(512, 160), st = ctex(sc), m = new Mdl();
  Cyl(m, -.62, 0, -.03, .025, .025, .88, lam('#5a5f66'), 6); Cyl(m, .62, 0, -.03, .025, .025, .88, lam('#5a5f66'), 6);
  B(m, 0, .4, -.012, 1.5, .48, .03, lam('#e8e8e8'));
  const board = new THREE.Mesh(new THREE.PlaneGeometry(1.44, .44), new THREE.MeshLambertMaterial({ map: st })); board.position.set(0, .64, .006);
  const sg = m.group(); sg.add(board); sg.position.set(-4.2, 0, 24.75); scene.add(sg);
  WD.sign = { c: sc, t: st };
})();
function drawSign() {
  const nm = (G && G.name) || 'Ma Cité'; if (!WD.sign || nm === WD.signName) return; WD.signName = nm;
  const c = WD.sign.c, g = c.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 512, 160); g.strokeStyle = '#c8352e'; g.lineWidth = 12; g.strokeRect(10, 10, 492, 140);
  g.fillStyle = '#2b3d5c'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '700 30px Nunito, sans-serif'; g.fillText('Bienvenue à', 256, 48);
  let fs = 60; g.font = `700 ${fs}px Fredoka, sans-serif`; while (g.measureText(nm).width > 460 && fs > 24) { fs -= 4; g.font = `700 ${fs}px Fredoka, sans-serif`; }
  g.fillStyle = '#c8352e'; g.fillText(nm, 256, 106); WD.sign.t.needsUpdate = true;
}
/* ---------- voitures de l'autoroute (elles entrent et sortent de la ville) ---------- */
const HWK = ['berline', 'berline', 'citadine', 'citadine', 'suv', 'suv', 'utilitaire', 'camion', 'bus', 'taxi'];
function hwCar(c, start) {
  c.kind = pick(HWK); c.col = new THREE.Color(pick(BODY_COL[c.kind] || COLS.voiture)); c.v = (c.kind === 'bus' || c.kind === 'camion' ? 2.1 : 2.7) * (.85 + R() * .3);
  if (start) c.x = -230 + R() * (230 + WD.end); else c.x = c.dir > 0 ? -235 - R() * 15 : WD.end;
  return c;
}
function stepHW(dt) {
  if (WD.endVer !== W.ver) { WD.endVer = W.ver; let e = 16; for (let x = 15; x >= 0; x--) { if (W.blocks[blockOf(x, 23)]) e = x; else break; } WD.end = e; }
  if (!WD.cars.length) for (let i = 0; i < 18; i++) WD.cars.push(hwCar({ dir: i % 2 ? 1 : -1 }, true));
  for (const c of WD.cars) {
    c.x += c.dir * c.v * dt;
    if (c.dir > 0 && c.x > WD.end - .1 || c.dir < 0 && c.x < -240) hwCar(c);
    for (const o of WD.cars) if (o !== c && o.dir === c.dir && (o.x - c.x) * c.dir > 0 && (o.x - c.x) * c.dir < .75) { c.x -= c.dir * c.v * dt * .9; break; } // garde ses distances
  }
  drawSign();
}
