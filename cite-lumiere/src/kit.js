'use strict';
/* ================= Modèles de l'artiste Kenney (www.kenney.nl, licence CC0 : libres, même dans un jeu vendu) =================
   City Kit Suburban, Commercial, Industrial, Roads et Car Kit. Chaque modèle : une géométrie compressée et une petite
   palette de couleurs (texture). Les palettes « maisons » et « immeubles » ont été recolorées pour un air français
   (tuiles, ardoise, pierre claire). Si un téléphone ne sait pas les lire, le jeu garde ses anciens modèles. */
const KIT = { geo: {}, img: {}, mat: {}, ok: false, ready: null };
function kGeo(buf, p) {
  const nv = p.nv, al = n => (n + 3) & ~3; let o = 0;
  const q = new Uint16Array(buf.slice(o, o + nv * 6).buffer); o += al(nv * 6);
  const nn = new Int8Array(buf.slice(o, o + nv * 3).buffer); o += al(nv * 3);
  const uq = new Uint16Array(buf.slice(o, o + nv * 4).buffer); o += nv * 4;
  const ix = nv >= 65536 ? new Uint32Array(buf.slice(o, o + p.ni * 4).buffer) : new Uint16Array(buf.slice(o, o + p.ni * 2).buffer);
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), uv = new Float32Array(nv * 2);
  for (let i = 0; i < nv; i++) for (let k = 0; k < 3; k++) { pos[i * 3 + k] = p.min[k] + q[i * 3 + k] / 65535 * (p.max[k] - p.min[k]); nor[i * 3 + k] = nn[i * 3 + k] / 127; }
  for (let i = 0; i < nv * 2; i++) uv[i] = uq[i] / 65535;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingBox();
  return g;
}
KIT.ready = (async () => {
  if (typeof KEN_SRC === 'undefined' || typeof DecompressionStream === 'undefined') return false;
  try {
    for (const k in KEN_TEX) { const im = await loadImg(KEN_TEX[k]); if (!im) return false; KIT.img[k] = im; }
    if (typeof KEN_ROAD !== 'undefined') { KIT.road = {}; for (const k in KEN_ROAD) { const im = await loadImg(KEN_ROAD[k]); if (!im) { KIT.road = null; break; } KIT.road[k] = im; } }
    for (const k in KEN_SRC) { const p = KEN_SRC[k]; KIT.geo[k] = kGeo(await inflateRaw(b64u8(p.b)), p); }
    KIT.ok = true;
    try { kVehicles(); } catch (e) { console.warn('kit voitures', e); }
  } catch (e) { console.warn('kit', e); KIT.ok = false; }
  return KIT.ok;
})();

/* ---- matières : la palette, et la nuit les vitres s'allument (les pixels bleu clair de la palette) ---- */
function kCanvasTex(src, fn, size) {
  const S = size || src.width, c = document.createElement('canvas'); c.width = c.height = S;
  const x = c.getContext('2d'); x.drawImage(src, 0, 0, S, S);
  if (fn) { const d = x.getImageData(0, 0, S, S); fn(d.data); x.putImageData(d, 0, 0); }
  return c;
}
function kTexOf(img, enc) {
  const t = new THREE.Texture(img); t.flipY = false; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.magFilter = THREE.LinearFilter;
  if (enc !== false) t.encoding = THREE.sRGBEncoding; t.needsUpdate = true; return t;
}
const isWin = (r, g, b) => b > 150 && b > r + 35 && g > r + 10; // vitres : bleu clair
function kMat(pack, tint) {
  const k = pack + (tint || '');
  if (KIT.mat[k]) return KIT.mat[k];
  const img = KIT.img[pack] || KIT.img[pack.replace(/\d+$/, '')] || KIT.img[pack + '1'];
  let map;
  if (tint) { // auvents, stores et enseignes à la couleur du commerce : le vert de la palette prend la teinte voulue
    const c = new THREE.Color(tint), tr = c.r * 255, tg = c.g * 255, tb = c.b * 255;
    map = kTexOf(kCanvasTex(img, d => { for (let i = 0; i < d.length; i += 4) { const r = d[i], g = d[i + 1], b = d[i + 2]; if (g > r + 25 && g > b + 5) { const l = (r + g + b) / 3 / 150; d[i] = Math.min(255, tr * l); d[i + 1] = Math.min(255, tg * l); d[i + 2] = Math.min(255, tb * l); } } }, 128));
  } else map = kTexOf(img);
  const glow = kTexOf(kCanvasTex(img, d => { for (let i = 0; i < d.length; i += 4) { const w = isWin(d[i], d[i + 1], d[i + 2]); d[i] = w ? 255 : 0; d[i + 1] = w ? 196 : 0; d[i + 2] = w ? 120 : 0; } }, 128), false);
  const m = new LMat({ map, roughness: .82, emissive: '#ffffff', emissiveMap: glow, emissiveIntensity: 0 });
  m.color.setScalar(.86); // la palette est déjà très claire
  m.userData.fac = 1; NIGHT_MATS.push(m);
  return (KIT.mat[k] = m);
}

/* ---- voitures : les modèles du Car Kit remplacent les nôtres (même longueur, même circulation) ---- */
const KVEH = { berline: 'sedan', citadine: 'hatchback-sports', suv: 'suv', utilitaire: 'van', taxi: 'taxi', camion: 'delivery', police: 'police', pompiers: 'firetruck', ambulance: 'ambulance', poubelle: 'garbage-truck' };
function kVehicles() {
  if (typeof TR === 'undefined' || !TR.M) return;
  const white = new THREE.Color('#ffffff'), mat = kMat('car');
  for (const k in KVEH) {
    const M = TR.M[k], g0 = KIT.geo['car:' + KVEH[k]]; if (!M || !g0) continue;
    const b = g0.boundingBox, len = b.max.z - b.min.z, s = M.L / len, g = g0.clone();
    g.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2); g.rotateY(Math.PI / 2); g.scale(s, s, s); // l'avant vers +x
    M.body.geometry = g; M.body.material = mat; M.body.castShadow = true;
    M.body.setColorAt = function (i) { THREE.InstancedMesh.prototype.setColorAt.call(this, i, white); }; // les couleurs viennent du modèle
    for (const o of [M.det, M.gl, M.lt]) if (o) o.visible = false;
    M.W = (b.max.x - b.min.x) * s;
  }
}

/* ---- routes : les tuiles de route de Kenney, vues de dessus et posées dans le sol (droite, virage arrondi, T, carrefour, impasse) ---- */
function kRoadTile(g, px, py, n, e, s, w) {
  const R = KIT.road, P = GPX, cnt = n + e + s + w; let im, a = 0;
  if (cnt === 4) im = R.x;
  else if (cnt === 3) { im = R.t; a = !n ? 0 : !e ? 1 : !s ? 2 : 3; }
  else if (cnt === 2 && ((e && w) || (n && s))) { im = R.straight; a = n ? 1 : 0; }
  else if (cnt === 2) { im = R.bend; a = s && w ? 0 : w && n ? 1 : n && e ? 2 : 3; }
  else if (cnt === 1) { im = R.end; a = e ? 0 : s ? 1 : w ? 2 : 3; }
  else im = R.sq;
  if (!im) return false;
  g.save(); g.translate(px + P / 2, py + P / 2); g.rotate(a * Math.PI / 2); g.imageSmoothingEnabled = true; g.drawImage(im, -P / 2 - .3, -P / 2 - .3, P + .6, P + .6); g.restore();
  return true;
}

/* ---- poser un modèle : centré en (x, z), tourné, à l'échelle s ; renvoie sa taille posée ---- */
function kBox(key) { const g = KIT.geo[key]; return g && g.boundingBox; }
function kFit(key, fit, cap) { const b = kBox(key); if (!b) return 1; return Math.min(cap || 9, fit / Math.max(b.max.x - b.min.x, b.max.z - b.min.z)); }
function kPut(m, key, pack, x, z, ry, s, y, tint) {
  const g = KIT.geo[key]; if (!g) return null;
  const b = g.boundingBox, cx = (b.min.x + b.max.x) / 2 * s, cz = (b.min.z + b.max.z) / 2 * s, c = Math.cos(ry || 0), sn = Math.sin(ry || 0);
  // on recentre le modèle sur (x, z) quelle que soit sa rotation
  m.put(g.clone(), kMat(pack, tint), x - (cx * c + cz * sn), (y || 0) + .026, z - (-cx * sn + cz * c), ry || 0, 0, 0, [s, s, s]);
  return { w: (b.max.x - b.min.x) * s, d: (b.max.z - b.min.z) * s, h: (b.max.y - b.min.y) * s };
}
const kTree = (m, x, z, s, big) => kPut(m, big ? 'sub:tree-large' : 'sub:tree-small', 'sub1', x, z, 0, s || 1.5);
/* arbres et pots dans les coins libres de la parcelle */
function kGarden(m, w, d, hw, hd, r, n) {
  const spots = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => [sx * (w / 2 - .2), sz * (d / 2 - .2)]).filter(([x, z]) => Math.abs(x) > hw + .06 || Math.abs(z) > hd + .06);
  for (let i = 0; i < spots.length && i < (n || 2); i++) { const [x, z] = spots[Math.floor(r() * spots.length)]; kTree(m, x, z, 1.3 + r() * .5, r() < .5); }
}

/* ---- maisons du joueur : 12 niveaux, de la petite maison à la tour ---- */
const KRES = [null,
  ['sub:building-type-a', 'sub:building-type-g', 'sub:building-type-h', 'sub:building-type-i', 'sub:building-type-m'],
  ['sub:building-type-c', 'sub:building-type-j', 'sub:building-type-o', 'sub:building-type-s', 'sub:building-type-b'],
  ['sub:building-type-d', 'sub:building-type-e', 'sub:building-type-f', 'sub:building-type-k', 'sub:building-type-t', 'sub:building-type-u', 'sub:building-type-r'],
  ['sub:building-type-l', 'sub:building-type-p', 'sub:building-type-q', 'sub:building-type-n'],
  ['com:building-a', 'com:building-b', 'com:building-d', 'com:building-h'],
  ['com:building-i', 'com:building-f', 'com:building-a', 'com:building-h'],
  ['com:building-f', 'com:building-g', 'com:building-i'],
  ['com:building-l', 'com:building-g'],
  ['com:building-skyscraper-a', 'com:building-l'],
  ['com:building-skyscraper-b', 'com:building-skyscraper-c'],
  ['com:building-m', 'com:building-skyscraper-d'],
  ['com:building-skyscraper-e', 'com:building-m']];
function kRes(m, o) {
  const lvl = clamp(o.lvl || 1, 1, 12), v = o.v || 0, L = KRES[lvl], key = L[v % L.length], r = rng(v * 71 + lvl * 13 + 3), sub = key.startsWith('sub');
  lot(m, 2, 2, sub ? 'lawn' : 'pave');
  const pack = sub ? 'sub' + (1 + (v >> 2) % 5) : 'com' + ['', '1', '2', '3', '4'][(v >> 2) % 5];
  const s = sub ? kFit(key, 1.72, 1.45) : kFit(key, 1.8, 1.7), p = kPut(m, key, pack, 0, sub ? -.06 : -.04, 0, s);
  if (!p) return false;
  if (sub) kGarden(m, 2, 2, p.w / 2, p.d / 2, r, 2);
  else {
    /* rez-de-chaussée vivant : auvents colorés + jardinières, comme une rue de centre-ville */
    const AW = ['#c8553d', '#2f7d5b', '#d9a441', '#3d6fa8', '#8c4f9e'], fz = -.04 + p.d / 2, col = AW[(v + lvl) % AW.length];
    if (p.w > 1.1) for (const x of [-.36, .36]) kPut(m, 'com:detail-awning', 'com', x, fz - .02, 0, 1.25, 0, col);
    else kPut(m, 'com:detail-awning', 'com', 0, fz - .02, 0, 1.25, 0, col);
    for (const x of [-.82, .82]) kPut(m, 'sub:planter', 'sub1', x, .84, 0, 1.1);
    if (lvl <= 8) kGarden(m, 2, 2, p.w / 2, p.d / 2, r, 1);
  }
  return true;
}

/* ---- commerces : un bâtiment bas, des auvents à la couleur de l'enseigne ---- */
const KSHOP = {
  atelier: { k: 'ind:building-h', p: 'ind1', fit: 1.7, aw: 0 },
  jardinerie: { k: 'sub:building-type-g', p: 'sub5', fit: 1.6, aw: 1, garden: 1 },
  boulangerie: { k: 'com:building-c', p: 'com1', fit: 1.7, aw: 1, para: 1 },
  quincaillerie: { k: 'com:building-e', p: 'com2', fit: 1.8, aw: 2 },
  meubles: { k: 'com:building-k', p: 'com3', fit: 1.85, aw: 2 },
  mode: { k: 'com:building-h', p: 'com', fit: 1.7, aw: 1 },
  electronique: { k: 'com:building-b', p: 'com4', fit: 1.7, aw: 1 }
};
function kShop(m, o) {
  const S = KSHOP[o.t]; if (!S) return false;
  const d = BT[o.t], col = d.col || '#3b82f6', r = rng((o.v || 0) * 31 + 7);
  lot(m, 2, 2, S.garden ? 'lawn' : 'pave');
  const s = kFit(S.k, S.fit, 1.8), p = kPut(m, S.k, S.p, 0, -.18, 0, s); if (!p) return false;
  const fz = -.18 + p.d / 2; // façade avant
  if (S.aw) { const wide = S.aw === 2, ak = wide ? 'com:detail-awning-wide' : 'com:detail-awning', as = 1.5;
    const n = wide ? 1 : 2; for (let i = 0; i < n; i++) kPut(m, ak, 'com', n === 1 ? 0 : (i ? .38 : -.38), fz + .1, 0, as, 0, col); }
  if (S.para) { kPut(m, 'com:detail-parasol-a', 'com', -.6, .72, 0, 1.3, 0, col); kPut(m, 'com:detail-parasol-b', 'com', .55, .74, 0, 1.3, 0, col); }
  if (S.garden) { for (const x of [-.65, .65]) kPut(m, 'sub:planter', 'sub5', x, .7, 0, 1.6); kTree(m, .78, -.75, 1.6, 1); }
  if (o.t === 'atelier') { kPut(m, 'ind:shipping-container-a', 'ind', .62, .72, Math.PI / 2, 1.1); kPut(m, 'road:construction-barrier', 'road', -.6, .78, 0, 1.6); }
  return true;
}

/* ---- industrie, énergie, eau, déchets, services ---- */
function kSimple(m, key, pack, w, d, fit, z, kind) { lot(m, w, d, kind || 'pave'); return kPut(m, key, pack, 0, z || 0, 0, kFit(key, fit, 2)); }
const KMOD = {
  usine(m, o) {
    const k = ['ind:building-m', 'ind:building-c', 'ind:building-l'][(o.v || 0) % 3];
    const p = kSimple(m, k, ['ind', 'ind1', 'ind2'][(o.v || 0) % 3], 2, 2, 1.8, -.06); if (!p) return false;
    kPut(m, 'ind:shipping-container-b', 'ind', .74, .78, 0, 1); return true;
  },
  entrepot(m) { const p = kSimple(m, 'ind:building-j', 'ind1', 2, 2, 1.7, -.15); if (!p) return false; kPut(m, 'ind:shipping-container-c', 'ind', -.6, .74, Math.PI / 2, 1.05); kPut(m, 'ind:shipping-container-a', 'ind', -.3, .74, Math.PI / 2, 1.05); return true; },
  centrale(m) { const p = kSimple(m, 'ind:building-f', 'ind', 2, 2, 1.8); return !!p; },
  chateau(m) { lot(m, 2, 2, 'lawn'); if (!kPut(m, 'ind:water-tower', 'ind2', -.15, -.1, 0, 1.55)) return false; kPut(m, 'ind:detail-tank', 'ind2', .55, .6, 0, 1.1); kTree(m, -.75, .7, 1.4, 1); return true; },
  dechets(m) { const p = kSimple(m, 'ind:building-r', 'ind1', 2, 2, 1.85, -.25); if (!p) return false; kPut(m, 'road:dumpster', 'road', -.55, .72, 0, 2.2); kPut(m, 'road:dumpster', 'road', .05, .72, 0, 2.2); kPut(m, 'ind:shipping-container-a', 'ind', .65, .7, Math.PI / 2, 1); return true; },
  solaire(m) { lot(m, 3, 3, 'lawn'); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) if (!kPut(m, 'ind:solar-panel-portrait-group', 'ind', i * .92, j * .92, 0, .9)) return false; return true; },
  epuration(m) { lot(m, 3, 2, 'pave'); if (!kPut(m, 'ind:detail-tank-large', 'ind2', -.85, -.05, 0, 1.05)) return false; kPut(m, 'ind:detail-tank-large', 'ind2', .2, -.05, 0, 1.05); kPut(m, 'ind:building-p', 'ind2', 1.05, .3, Math.PI / 2, .8); return true; },
  tri(m) { const p = kSimple(m, 'ind:building-q', 'ind', 3, 2, 2.5, -.15); if (!p) return false; for (let i = 0; i < 3; i++) kPut(m, 'ind:shipping-container-' + 'abc'[i], 'ind', -1.15 + i * .32, .75, 0, 1); return true; },
  pompiers(m) { const p = kSimple(m, 'ind:building-t', 'ind1', 2, 2, 1.75, -.25); if (!p) return false; kPut(m, 'car:firetruck', 'car', .35, .62, Math.PI / 2, .2); return true; },
  police(m) { const p = kSimple(m, 'com:building-d', 'com4', 2, 2, 1.55, -.28, 'pave'); if (!p) return false; kPut(m, 'car:police', 'car', -.42, .7, Math.PI / 2, .19); kPut(m, 'car:police', 'car', .42, .7, Math.PI / 2, .19); return true; },
  clinique(m) { const p = kSimple(m, 'com:building-i', 'com', 2, 2, 1.7, -.22); if (!p) return false; kPut(m, 'car:ambulance', 'car', .45, .7, Math.PI / 2, .19); kTree(m, -.75, .72, 1.4, 0); return true; },
  ecole(m) { lot(m, 2, 2, 'lawn'); if (!kPut(m, 'com:building-k', 'com1', 0, -.3, 0, kFit('com:building-k', 1.85, 2))) return false; kTree(m, -.7, .62, 1.6, 1); kTree(m, .72, .66, 1.4, 0); kPut(m, 'sub:fence-1x3', 'sub2', 0, .9, 0, 1.3); return true; }
};
/* le modèle de Kenney pour ce bâtiment, s'il y en a un (sinon : l'ancien modèle) */
function kitModel(m, b, o) {
  if (!KIT.ok) return false;
  if (b.t === 'maison') return kRes(m, o);
  if (BT[b.t].cat === 'com') return kShop(m, o);
  const f = KMOD[b.t]; return f ? f(m, o) : false;
}
