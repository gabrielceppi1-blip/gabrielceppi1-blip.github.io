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
/* ---------- tracé de l'autoroute : s = 0 au bord de la carte (x = 0), s grandit vers l'ouest ---------- */
const HW = (() => {
  const C = [[8, 23.5], [0, 23.5], [-10, 23.5], [-22, 24.6], [-40, 30], [-62, 38.5], [-88, 42.5], [-115, 37], [-145, 26.5], [-180, 19], [-225, 17.5], [-285, 23], [-360, 29], [-460, 25], [-570, 21], [-720, 21], [-800, 21]];
  const fx = [], fz = [];
  for (let i = 1; i < C.length - 2; i++) {
    const p0 = C[i - 1], p1 = C[i], p2 = C[i + 1], p3 = C[i + 2], n = Math.ceil(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / .1);
    for (let k = 0; k < n; k++) {
      const t = k / n, t2 = t * t, t3 = t2 * t, f = (a, b, c, d) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (3 * b - a - 3 * c + d) * t3);
      fx.push(f(p0[0], p1[0], p2[0], p3[0])); fz.push(f(p0[1], p1[1], p2[1], p3[1]));
    }
  }
  fx.push(C[C.length - 2][0]); fz.push(C[C.length - 2][1]);
  const DS = .25, X = [], Z = [];
  let acc = 0, want = 0;
  for (let i = 1; i < fx.length; i++) {
    const l = Math.hypot(fx[i] - fx[i - 1], fz[i] - fz[i - 1]);
    while (want <= acc + l) { const u = (want - acc) / l; X.push(fx[i - 1] + (fx[i] - fx[i - 1]) * u); Z.push(fz[i - 1] + (fz[i] - fz[i - 1]) * u); want += DS; }
    acc += l;
  }
  const n = X.length, TX = new Float32Array(n), TZ = new Float32Array(n);
  for (let i = 0; i < n; i++) { const a = Math.max(0, i - 2), b = Math.min(n - 1, i + 2), dx = X[b] - X[a], dz = Z[b] - Z[a], l = Math.hypot(dx, dz) || 1; TX[i] = dx / l; TZ[i] = dz / l; }
  // pour la vallée : z du tracé et facteur de pente, tous les 0,5 en x
  const NT = 1441, ZC = new Float32Array(NT), CF = new Float32Array(NT);
  for (let k = 0, j = 0; k < NT; k++) { const x = -k * .5; while (j < n - 2 && X[j + 1] > x) j++; const u = clamp((X[j] - x) / ((X[j] - X[j + 1]) || 1), 0, 1); ZC[k] = Z[j] + (Z[j + 1] - Z[j]) * u; CF[k] = Math.abs(TX[j]); }
  return { X: Float32Array.from(X), Z: Float32Array.from(Z), TX, TZ, n, DS, len: (n - 1) * DS, ZC, CF };
})();
const HW_FAR = 330, HW_TAPER = 10;
/* point du tracé : out = [x, z, tx, tz] (t = sens vers l'extérieur) */
function hwAt(s, out) {
  if (s <= 0) { out[0] = -s; out[1] = 23.5; out[2] = -1; out[3] = 0; return out; }
  const f = Math.min(s / HW.DS, HW.n - 1.001), i = f | 0, u = f - i;
  out[0] = HW.X[i] + (HW.X[i + 1] - HW.X[i]) * u; out[1] = HW.Z[i] + (HW.Z[i + 1] - HW.Z[i]) * u;
  const tx = HW.TX[i] + (HW.TX[i + 1] - HW.TX[i]) * u, tz = HW.TZ[i] + (HW.TZ[i + 1] - HW.TZ[i]) * u, l = Math.hypot(tx, tz) || 1;
  out[2] = tx / l; out[3] = tz / l; return out;
}
function hwDist(x, z) {
  if (x > 0) return 1e9;
  const f = Math.min(-x * 2, 1439.999), k = f | 0, u = f - k;
  return Math.abs(z - (HW.ZC[k] + (HW.ZC[k + 1] - HW.ZC[k]) * u)) * (HW.CF[k] + (HW.CF[k + 1] - HW.CF[k]) * u);
}
const hwFloor = x => 1.6 + Math.max(0, -x - 6) * .04;
function worldH(x, z) {
  const d = boxD(x, z), s = x - shoreX(z);
  let up = sstep(8, 60, d) * (1.2 + 17 * Math.pow(fbm(x * .016, z * .016, 3), 1.7));
  up += sstep(70, 190, d) * ridge(x * .009, z * .009, 17) * 34;
  up += sstep(170, 380, d) * ridge(x * .0052, z * .0052, 9) * 100;
  if (x < 1) { const fl = hwFloor(x); up *= sstep(fl, fl + 9 + Math.max(0, -x) * .05, hwDist(x, z)); } // la vallée de l'autoroute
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
const WCOL = { grass: new THREE.Color('#68973a'), dry: new THREE.Color('#82923f'), forest: new THREE.Color('#4a6e2a'), dirt: new THREE.Color('#8a6a42'), alp: new THREE.Color('#6d8a4a'), rock: new THREE.Color('#8b857a'), snow: new THREE.Color('#f2f6fb'), sand: new THREE.Color('#ead7a2'), wet: new THREE.Color('#c4ac78'), deep: new THREE.Color('#5d7a6e') };
function worldCol(x, z, h, ny, out, nf) { // nf : sol de ville (pas d'ombre de forêt)
  const s = x - shoreX(z), fn = fbm(x * .03, z * .03, 21);
  out.copy(WCOL.grass).lerp(WCOL.dry, sstep(.52, .75, fn) * .5).lerp(WCOL.forest, sstep(.4, .2, fn) * .3);
  const fa = nf ? 0 : forestAmt(x, z); out.lerp(WCOL.forest, fa * .7); out.lerp(WCOL.dirt, dirtAmt(x, z) * (1 - fa) * .6);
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
  const c = mkCanvas(256, 256); detailDraw(c); WD.detC = c;
  photoLate(c, () => { detailDraw(c); WD.detM = null; });
  return ctex(c, true, true);
}
function detailDraw(c) {
  const S = 256, g = c.getContext('2d'), r = rng(91);
  g.fillStyle = '#d0d0d0'; g.fillRect(0, 0, S, S);
  if (PHOTO.img.grassC) g.drawImage(PHOTO.img.grassC, 0, 0, S, S); // vraie herbe photographiée (touffes, terre, brins)
  if (PHOTO.img.grassC) { g.fillStyle = 'rgba(208,208,208,.55)'; g.fillRect(0, 0, S, S); } // 5.7 : herbe plus douce, qui va avec les modèles de Kenney
  for (let i = 0; i < 70; i++) {
    const x = r() * S, y = r() * S, rr = 8 + r() * 34, a = .06 + r() * .1, dark = r() < .55;
    for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { const gr = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, rr); gr.addColorStop(0, dark ? `rgba(20,30,0,${a})` : `rgba(255,250,200,${a})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x + dx - rr, y + dy - rr, rr * 2, rr * 2); }
  }
  if (!PHOTO.img.grassC) { speckle(g, S, S, .12, 2500, 2, 13); photoGrain(g, 'grass', 0, 0, S, S, 128, .8); }
}
/* même texture pour le sol de la ville : multiplicateur préparé (pas de couture avec la campagne) */
function detailMul() {
  if (WD.detM) return WD.detM;
  const S = 256, src = WD.detC.getContext('2d').getImageData(0, 0, S, S).data, c = mkCanvas(S, S), g = c.getContext('2d'), im = g.createImageData(S, S), D = im.data;
  for (let i = 0; i < S * S * 4; i += 4) { for (let k = 0; k < 3; k++) D[i + k] = Math.round(255 * Math.pow(Math.min(1, src[i + k] / 255 / (.816 * 1.25)), 1 / 2.2)); D[i + 3] = 255; }
  g.putImageData(im, 0, 0); return (WD.detM = c);
}
const _cg = new THREE.Color();
function groundBase(bx, by, own) { // couleurs de la campagne aux coins des quarts de case, éclaircies de 25 % (compensées par le multiplicateur)
  const n = 33, c = mkCanvas(n, n), g = c.getContext('2d'), im = g.createImageData(n, n), D = im.data, s = v => Math.round(255 * Math.min(1, v <= .0031308 ? v * 12.92 : 1.055 * Math.pow(v, 1 / 2.4) - .055));
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = bx * BS + i * BS / (n - 1), z = by * BS + j * BS / (n - 1), k = (j * n + i) * 4; worldCol(x, z, 0, 1, _cg, own); D[k] = s(_cg.r * 1.25); D[k + 1] = s(_cg.g * 1.25); D[k + 2] = s(_cg.b * 1.25); D[k + 3] = 255; }
  g.putImageData(im, 0, 0); return c;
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
  const me = new THREE.Mesh(geo, new LMat({ vertexColors: true, map: detailTex() }));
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
    if (hwDist(jx, jz) < hwFloor(jx) + .6) continue; // l'autoroute
    const h = worldH(jx, jz); if (h < .05 && d > 6 || h > 34) continue;
    const fa = forestAmt(jx, jz), keep = d > 36 ? Math.pow(36 / d, 2) : 1, hv = hash2(x * 10 | 0, z * 10 | 0, 43);
    if (hv > (fa * .95 + .02) * keep) continue;
    const sc = (1 + hash2(x * 10 | 0, z * 10 | 0, 44) * .75) * (d > 36 ? Math.sqrt(d / 36) : 1) * (d < 10 ? .85 : 1);
    pts.push([jx, h - .02, jz, sc, hash2(x * 10 | 0, z * 10 | 0, 45) < .45 + sstep(4, 18, h) * .5 ? 1 : 0, hash2(x * 10 | 0, z * 10 | 0, 46)]);
  }
  // arbres légers, rangés par carrés de 24 cases : un carré hors de l'écran n'est pas dessiné (gros gain sur tablette)
  const roundG = treeGeo('', 1, 1), pineG = treeGeo('pin', 1, 1), mat = new LMat({ vertexColors: true }), CS = 24, cells = new Map();
  for (const p of pts) { const k = Math.floor(p[0] / CS) + ',' + Math.floor(p[2] / CS); if (!cells.has(k)) cells.set(k, []); cells.get(k).push(p); }
  const share = (g, sph) => { const n = new THREE.BufferGeometry(); for (const k in g.attributes) n.setAttribute(k, g.attributes[k]); n.setIndex(g.index); n.boundingSphere = sph; return n; };
  WD.forest = [];
  for (const list of cells.values()) {
    const bb = new THREE.Box3(); for (const [x, y, z, s] of list) bb.expandByPoint(_v.set(x, y, z)).expandByPoint(_v.set(x, y + s * .9, z));
    const sph = bb.getBoundingSphere(new THREE.Sphere()); sph.radius += 1.5;
    for (const pine of [0, 1]) {
      const L = list.filter(p => p[4] === pine); if (!L.length) continue;
      const m = new THREE.InstancedMesh(share(pine ? pineG : roundG, sph), mat, L.length); let i = 0;
      for (const [x, y, z, s, , h] of L) { _m4.compose(_v.set(x, y, z), _q.setFromEuler(_e.set(0, h * 6.28, 0)), _s3.set(s, s * (.9 + h * .3), s)); treeCol(h, pine, _c0); m.setMatrixAt(i, _m4); m.setColorAt(i++, _c0); }
      m.frustumCulled = true; scene.add(m); WD.forest.push(m);
    }
  }
  WD.trees = pts.length;
})();
/* ---------- rochers ---------- */
const ROCK_G = (() => { const g = new THREE.IcosahedronGeometry(.3, 0); g.translate(0, .1, 0); return g; })();
const ROCK_M = new LMat({ color: '#fff', flatShading: true });
function rockAt(m, i, x, y, z, s, h) {
  _m4.compose(_v.set(x, y, z), _q.setFromEuler(_e.set(h * .4, h * 9, h * .3)), _s3.set(s * (1 + h * .8), s * (.55 + h * .5), s * (1 + (1 - h) * .5)));
  m.setMatrixAt(i, _m4); m.setColorAt(i, _c0.setHSL(.08 + h * .05, .05 + h * .05, .2 + h * .09));
}
TREES.rock = new THREE.InstancedMesh(ROCK_G, ROCK_M, 300); TREES.rock.setColorAt(0, _c0.set('#fff')); TREES.rock.count = 0; TREES.rock.castShadow = TREES.rock.receiveShadow = true; scene.add(TREES.rock);
(function rocks() {
  const list = [];
  for (let z = -90; z < N + 90; z += 2.2) for (let x = -90; x < N + 90; x += 2.2) {
    const d = boxD(x, z), hv = hash2(x * 10 | 0, z * 10 | 0, 61); if (d < .8 || hv > .045) continue;
    const jx = x + hash2(x * 10 | 0, z * 10 | 0, 62) * 2, jz = z + hash2(x * 10 | 0, z * 10 | 0, 63) * 2;
    if (hwDist(jx, jz) < hwFloor(jx) + 1) continue; const h = worldH(jx, jz); if (h < .02 && d > 6) continue;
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
  const top = new THREE.InstancedMesh(new THREE.ConeGeometry(.38, .17, 8, 1, true).translate(0, .62, 0), new LMat({ color: '#fff', side: THREE.DoubleSide }), n);
  const tow = new THREE.InstancedMesh(new THREE.BoxGeometry(.22, .012, .44), new LMat({ color: '#fff' }), n);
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
/* ---------- l'autoroute : 2 x 2 voies, terre-plein central, glissières ---------- */
const _hp = [0, 0, 0, 0];
const hwSs = (s0, s1) => { const a = []; for (let s = s0; s < s1; s += s < 120 ? .4 : s < 320 ? 1 : 3) a.push(s); a.push(s1); return a; };
function hwGB() { return { p: [], n: [], uv: [], ix: [] }; }
// bande à plat entre qa(s) < qb(s) (q = décalage à droite du sens « sortie de ville »)
function hwStrip(G, s0, s1, qa, qb, y, uS, uQ) {
  const base = G.p.length / 3, S = hwSs(s0, s1);
  for (const s of S) {
    hwAt(s, _hp); const nx = -_hp[3], nz = _hp[2], a = qa(s), b = qb(s);
    G.p.push(_hp[0] + nx * a, y, _hp[1] + nz * a, _hp[0] + nx * b, y, _hp[1] + nz * b); G.n.push(0, 1, 0, 0, 1, 0);
    G.uv.push(s / uS, uQ ? a / uQ : 0, s / uS, uQ ? b / uQ : 1);
  }
  for (let i = 0; i < S.length - 1; i++) { const A = base + i * 2; G.ix.push(A, A + 1, A + 2, A + 1, A + 3, A + 2); }
}
// paroi verticale (glissière, séparateur)
function hwWall(G, s0, s1, q, y0, y1) {
  const base = G.p.length / 3, S = hwSs(s0, s1);
  for (const s of S) { hwAt(s, _hp); const nx = -_hp[3], nz = _hp[2], a = q(s), x = _hp[0] + nx * a, z = _hp[1] + nz * a, h = typeof y1 === 'function' ? y1(s) : y1; G.p.push(x, y0, z, x, h, z); G.n.push(nx, 0, nz, nx, 0, nz); G.uv.push(s, 0, s, 1); }
  for (let i = 0; i < S.length - 1; i++) { const A = base + i * 2; G.ix.push(A, A + 1, A + 2, A + 1, A + 3, A + 2); }
}
function hwMesh(G, mat) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(G.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(G.n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(G.uv, 2)); g.setIndex(G.ix);
  const m = new THREE.Mesh(g, mat); m.receiveShadow = true; scene.add(m); return m;
}
const hwAW = s => lerp(.33, .9, sstep(0, HW_TAPER, s)); // demi-largeur de chaussée
const hwMH = s => .1 * sstep(1, HW_TAPER, s); // demi-largeur du terre-plein
(function highway() {
  const END = HW.len - 2, FAR = 320, k = s => sstep(0, HW_TAPER, s);
  // chaussée
  const A = hwGB(); hwStrip(A, 0, END, s => -hwAW(s), hwAW, .004, 4, 4);
  hwMesh(A, new LMat({ map: ctex(patCanvas('asph'), true) }));
  // accotements en gravier
  const V = hwGB(); hwStrip(V, .5, END, s => hwAW(s), s => hwAW(s) + .14, .002, 4, 4); hwStrip(V, .5, END, s => -hwAW(s) - .14, s => -hwAW(s), .002, 4, 4);
  hwMesh(V, lam('#8d8778'));
  // terre-plein central + séparateur en béton
  const Md = hwGB(); hwStrip(Md, 1, END, s => -hwMH(s), hwMH, .006, 4, 0);
  hwStrip(Md, 3, FAR, () => -.022, () => .022, .075, 4, 0);
  for (const sg of [-1, 1]) hwWall(Md, 3, FAR, () => sg * .022, .006, s => .006 + .069 * sstep(3, 5, s));
  hwMesh(Md, new LMat({ color: '#c9c4b8', side: THREE.DoubleSide }));
  // marquages
  const Ln = hwGB(), w = .016;
  for (const sg of [-1, 1]) {
    const qi = s => hwMH(s) + .05 * k(s), qo = s => hwAW(s) - .13 * k(s);
    if (sg > 0) { hwStrip(Ln, 0, FAR, s => qi(s), s => qi(s) + w, .009, 4, 0); hwStrip(Ln, 0, FAR, s => qo(s) - w, s => qo(s), .009, 4, 0); }
    else { hwStrip(Ln, 0, FAR, s => -qi(s) - w, s => -qi(s), .009, 4, 0); hwStrip(Ln, 0, FAR, s => -qo(s), s => -qo(s) + w, .009, 4, 0); }
  }
  hwMesh(Ln, lam('#eeeee8'));
  const dc = mkCanvas(64, 4), dg = dc.getContext('2d'); dg.fillStyle = '#fff'; dg.fillRect(0, 0, 38, 4);
  const dt = ctex(dc, true), Dl = hwGB();
  hwStrip(Dl, HW_TAPER + 1, FAR, () => .455, () => .475, .009, 1.2, 0); hwStrip(Dl, HW_TAPER + 1, FAR, () => -.475, () => -.455, .009, 1.2, 0);
  hwMesh(Dl, new LMat({ color: '#eeeee8', map: dt, alphaTest: .5 }));
  // glissières de sécurité
  const Gr = hwGB(); for (const sg of [-1, 1]) hwWall(Gr, 4, FAR, s => sg * (hwAW(s) + .07), .045, .085);
  hwMesh(Gr, new LMat({ color: '#c3c8ce', side: THREE.DoubleSide }));
  const posts = new THREE.InstancedMesh(new THREE.BoxGeometry(.018, .085, .018).translate(0, .0425, 0), lam('#9aa0a8'), 300); let np = 0;
  for (let s = 4; s < 230 && np < 298; s += 1.6) { hwAt(s, _hp); for (const sg of [-1, 1]) { const q = sg * (hwAW(s) + .07); _m4.compose(_v.set(_hp[0] - _hp[3] * q, 0, _hp[1] + _hp[2] * q), _q.identity(), _one); posts.setMatrixAt(np++, _m4); } }
  posts.count = np; scene.add(posts);
  // grands lampadaires sur le terre-plein (deux crosses)
  const pole = new THREE.InstancedMesh(TREES.pole.geometry, TREES.pole.material, 80), head = new THREE.InstancedMesh(TREES.head.geometry, TREES.head.material, 80); let nl = 0;
  for (let s = 6; s < 220 && nl < 78; s += 7) {
    hwAt(s, _hp); const nx = -_hp[3], nz = _hp[2];
    for (const sg of [-1, 1]) { _m4.compose(_v.set(_hp[0], .07, _hp[1]), _q.setFromEuler(_e.set(0, Math.atan2(-nz * sg, nx * sg), 0)), _s3.set(1.7, 1.7, 1.7)); pole.setMatrixAt(nl, _m4); head.setMatrixAt(nl++, _m4); }
  }
  pole.count = head.count = nl; pole.castShadow = true; scene.add(pole, head);
  // portique avec panneaux bleus
  {
    const s0 = 17; hwAt(s0, _hp); const nx = -_hp[3], nz = _hp[2], aw = hwAW(s0) + .12, m = new Mdl(), steel = lam('#8e959e');
    for (const sg of [-1, 1]) Cyl(m, sg * aw, 0, 0, .028, .032, .98, steel, 8);
    B(m, 0, .88, 0, aw * 2 + .1, .06, .06, steel);
    const mk = (q, face) => {
      const c = mkCanvas(512, 200), t = ctex(c), back = lam('#1e4796');
      B(m, q, .52, 0, .78, .32, .04, back);
      const pl = new THREE.Mesh(new THREE.PlaneGeometry(.76, .3), new LMat({ map: t })); pl.position.set(q, .67, face * .022); if (face < 0) pl.rotation.y = Math.PI;
      return { c, t, pl };
    };
    const pin = mk(-.48, -1), pout = mk(.48, 1), g = m.group(); g.add(pin.pl, pout.pl);
    g.position.set(_hp[0], 0, _hp[1]); g.rotation.y = Math.atan2(-nz, nx); scene.add(g);
    WD.gantry = [pin, pout];
  }
  // panneau d'entrée de ville
  const sc = mkCanvas(512, 160), st = ctex(sc), m = new Mdl();
  Cyl(m, -.62, 0, -.03, .025, .025, .88, lam('#5a5f66'), 6); Cyl(m, .62, 0, -.03, .025, .025, .88, lam('#5a5f66'), 6);
  B(m, 0, .4, -.012, 1.5, .48, .03, lam('#e8e8e8'));
  const board = new THREE.Mesh(new THREE.PlaneGeometry(1.44, .44), new LMat({ map: st })); board.position.set(0, .64, .006);
  const board2 = board.clone(); board2.position.z = -.034; board2.rotation.y = Math.PI;
  hwAt(4.2, _hp); const sg = m.group(); sg.add(board, board2); sg.position.set(_hp[0], 0, _hp[1] + 1.32); scene.add(sg);
  WD.sign = { c: sc, t: st };
})();
function drawSign() {
  const nm = (G && G.name) || 'Ma Cité'; if (!WD.sign || nm === WD.signName) return; WD.signName = nm;
  const c = WD.sign.c, g = c.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 512, 160); g.strokeStyle = '#c8352e'; g.lineWidth = 12; g.strokeRect(10, 10, 492, 140);
  g.fillStyle = '#2b3d5c'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '700 30px Inter, sans-serif'; g.fillText('Bienvenue à', 256, 48);
  let fs = 60; g.font = `700 ${fs}px Inter, sans-serif`; while (g.measureText(nm).width > 460 && fs > 24) { fs -= 4; g.font = `700 ${fs}px Inter, sans-serif`; }
  g.fillStyle = '#c8352e'; g.fillText(nm, 256, 106); WD.sign.t.needsUpdate = true;
  if (!WD.gantry) return;
  const pan = (p, top, big) => {
    const q = p.c.getContext('2d'); q.fillStyle = '#1f4fa8'; q.fillRect(0, 0, 512, 200); q.strokeStyle = '#fff'; q.lineWidth = 8; q.strokeRect(12, 12, 488, 176);
    q.fillStyle = '#fff'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.font = '600 34px Inter, sans-serif'; q.fillText(top, 256, 62);
    let f = 64; q.font = `700 ${f}px Inter, sans-serif`; while (q.measureText(big).width > 440 && f > 26) { f -= 4; q.font = `700 ${f}px Inter, sans-serif`; }
    q.fillText(big, 256, 132); p.t.needsUpdate = true;
  };
  pan(WD.gantry[0], 'Centre-ville', nm); pan(WD.gantry[1], 'Toutes directions', 'Autres villes');
}
/* ---------- voitures de l'autoroute : elles arrivent de loin et entrent en ville, ou en sortent ---------- */
const HWK = ['berline', 'berline', 'berline', 'citadine', 'citadine', 'suv', 'suv', 'utilitaire', 'camion', 'camion', 'taxi'];
const HWC = { acc: 0, init: false, id: 0 };
function hwGate() {
  if (WD.endVer !== W.ver) { WD.endVer = W.ver; let e = 16; for (let x = 15; x >= 0; x--) { if (W.blocks[blockOf(x, 23)]) e = x; else break; } WD.end = e; }
  return WD.end;
}
function hwLaneQ(lane, s) { return s <= 0 ? .17 : lane ? lerp(.17, .61, sstep(2, HW_TAPER + 1, s)) : lerp(.17, .31, sstep(0, HW_TAPER, s)); }
function hwRate() { return clamp(.22 + (TR.want || 0) * .006, .22, .65); }
function hwNew(dir, s, kind) {
  kind = kind || pick(HWK);
  const big = kind === 'bus' || kind === 'camion', lane = big || R() < .7 ? 1 : 0;
  return { s, dir, lane, q: hwLaneQ(lane, s), dq: 0, v: 0, vm: (big ? 2.1 : 2.75) * (.9 + R() * .2), vc: (big ? 1.05 : 1.35) * (.85 + R() * .3), kind, col: new THREE.Color(pick(BODY_COL[kind] || COLS.voiture)), L: TR.M[kind].L, lc: R() * 2, id: HWC.id++ };
}
function stepHW(dt) {
  drawSign();
  if (TR.ver < 0) return;
  const g = -hwGate(), lam2 = hwRate();
  if (!HWC.init) { HWC.init = true; for (const dir of [1, -1]) for (let s = 8 + R() * 4; s < HW_FAR; s += 2.75 / lam2 * (.4 + R() * 1.2)) { const c = hwNew(dir, s); c.v = c.vm; WD.cars.push(c); } }
  if (TRIP.dst.length) HWC.acc += dt * lam2;
  if (HWC.acc >= 1) { HWC.acc -= 1; const c = hwNew(-1, HW_FAR); if (!WD.cars.some(o => o.dir < 0 && Math.abs(o.q - c.q) < .2 && Math.abs(o.s - c.s) < 2)) { c.v = c.vm; WD.cars.push(c); } }
  const cars = WD.cars;
  for (const c of cars) {
    let gap = 99, lv = 0;
    for (const o of cars) {
      if (o === c || o.dir !== c.dir || Math.abs(o.q - c.q) > .2) continue;
      const d = (o.s - c.s) * c.dir; if (d < 0 || d > 8 || (d === 0 && o.id > c.id)) continue;
      const gg = d - (o.L + c.L) / 2; if (gg < gap) { gap = gg; lv = o.v; }
    }
    const lim = c.s < 0 ? c.vc : c.s < 14 ? lerp(c.vc, c.vm, c.s / 14) : c.vm;
    let vt = Math.min(lim, Math.max(0, (gap - .12) * 2.2)); if (gap < 1.2) vt = Math.max(0, Math.min(vt, lv + gap - .3));
    c.v += (vt - c.v) * Math.min(1, dt * (vt < c.v ? 5 : 1.3));
    c.s += c.dir * c.v * dt;
    // dépassements : on double à gauche, puis on se rabat à droite
    c.lc -= dt;
    if (c.lc <= 0 && c.s > 14 && c.s < HW_FAR - 8) {
      c.lc = .5; const ot = 1 - c.lane, qo = hwLaneQ(ot, c.s); let ah = 99, bh = 99;
      for (const o of cars) { if (o === c || o.dir !== c.dir || (o.lane !== ot && Math.abs(o.q - qo) > .2)) continue; const d = (o.s - c.s) * c.dir; if (d >= 0) ah = Math.min(ah, d); else bh = Math.min(bh, -d); }
      if (c.lane === 1 && gap < 2.4 && lv < c.vm - .25 && ah > 1.8 && ah > gap + .8 && bh > 1.4 && c.kind !== 'camion') { c.lane = 0; c.lc = 3; }
      else if (c.lane === 0 && ah > 3.5 && bh > 1.5) { c.lane = 1; c.lc = 3; }
    }
    const qt = hwLaneQ(c.lane, c.s), q0 = c.q; c.q += (qt - c.q) * Math.min(1, dt * 1.6); c.dq = dt > 0 ? (c.q - q0) / dt : 0;
    if (c.dir < 0 && c.s <= g) { if (cityIn(c)) c.dead = 1; else { c.s = g; c.v = 0; } }
    else if (c.dir > 0 && c.s >= HW_FAR) c.dead = 1;
  }
  if (cars.some(c => c.dead)) WD.cars = cars.filter(c => !c.dead);
}
