'use strict';
/* ================= Modèles 3D faits dans Blender =================
   Chaque modèle : géométrie compressée (positions, normales, coordonnées de texture), une carte d'ombres douces
   calculée dans Blender (occlusion ambiante), et des matières qui se répètent (pierre, refends, zinc…). */
const ASSET = { geo: {}, ao: {}, ok: false, ready: null };
function b64u8(s) { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; }
async function inflateRaw(u8) { const st = new Blob([u8]).stream().pipeThrough(new DecompressionStream('deflate-raw')); return new Uint8Array(await new Response(st).arrayBuffer()); }
function assetPart(buf, p) {
  const nv = p.nv, al = n => (n + 3) & ~3; let o = p.off;
  const take = (T, n, bytes) => { const a = new T(buf.slice(o, o + n * bytes).buffer); return a; };
  const q = take(Uint16Array, nv * 3, 2); o += al(nv * 6);
  const nn = take(Int8Array, nv * 3, 1); o += al(nv * 3);
  const uvi = take(Int16Array, nv * 2, 2); o += nv * 4;
  let uv2 = null; if (p.tile) { uv2 = take(Uint16Array, nv * 2, 2); o += nv * 4; }
  const ix = nv >= 65536 ? take(Uint32Array, p.ni, 4) : take(Uint16Array, p.ni, 2);
  const pos = new Float32Array(nv * 3), nor = new Float32Array(nv * 3), uv = new Float32Array(nv * 2);
  for (let i = 0; i < nv; i++) for (let k = 0; k < 3; k++) {
    pos[i * 3 + k] = p.min[k] + q[i * 3 + k] / 65535 * (p.max[k] - p.min[k]);
  }
  for (let i = 0; i < nv; i++) { const x = nn[i * 3], y = nn[i * 3 + 1], z = nn[i * 3 + 2], l = Math.hypot(x, y, z) || 1; nor[i * 3] = x / l; nor[i * 3 + 1] = y / l; nor[i * 3 + 2] = z / l; }
  for (let i = 0; i < nv * 2; i++) uv[i] = uvi[i] / p.us;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  if (uv2) { const u2 = new Float32Array(nv * 2); for (let i = 0; i < nv * 2; i++) u2[i] = uv2[i] / 65535; g.setAttribute('uv2', new THREE.BufferAttribute(u2, 2)); }
  g.setIndex(new THREE.BufferAttribute(ix, 1));
  return g;
}
function loadImg(src) { return new Promise(res => { const im = new Image(); im.onload = () => res(im); im.onerror = () => res(null); im.src = src; }); }
ASSET.ready = (async () => {
  if (typeof DecompressionStream === 'undefined' || typeof ASSET_SRC === 'undefined') return false; // vieux téléphone : on garde les anciens modèles
  try {
    for (const k in TILE_SRC) { const T = TILE_SRC[k]; T.ci = await loadImg(T.c); T.ni = await loadImg(T.n); }
    for (const k in ASSET_SRC) {
      const S = ASSET_SRC[k], buf = await inflateRaw(b64u8(S.bin));
      ASSET.geo[k] = (S.meta.parts || S.meta).map(p => ({ mat: p.mat, tile: p.tile, g: assetPart(buf, p) }));
      ASSET.ao[k] = await loadImg(S.ao);
    }
    ASSET.ok = true;
  } catch (e) { console.warn('modèles Blender indisponibles', e); }
  return ASSET.ok;
})();

/* ---- matières ---- */
function tileTex(k, nor) {
  const id = 'T' + k + (nor ? 'n' : 'c'); if (TX[id]) return TX[id];
  const T = TILE_SRC[k], t = new THREE.Texture(nor ? T.ni : T.ci);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1 / T.w, 1 / T.h); t.anisotropy = MAXANI; if (!nor) t.encoding = THREE.sRGBEncoding; t.needsUpdate = true;
  return (TX[id] = t);
}
function aoTex(key) { const id = 'AO' + key; if (TX[id]) return TX[id]; const t = new THREE.Texture(ASSET.ao[key]); t.needsUpdate = true; return (TX[id] = t); }
function aoAll(m) { // l'ombre douce de Blender assombrit aussi la lumière du soleil (coins, dessous des corniches, embrasures)
  m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <aomap_fragment>', '#include <aomap_fragment>\n  reflectedLight.directDiffuse *= mix(1., ambientOcclusion, .65); reflectedLight.directSpecular *= ambientOcclusion;'); };
  m.customProgramCacheKey = () => 'aoAll'; return m;
}
const ASSET_COL = { frame: '#ece8de', door: '#4a2d1c', pot: '#b8643f', zincD: '#6f7a84' };
const SHOP_COL = ['#2f7a55', '#2b4f7e', '#b23a30', '#c98b3a'];
function glassPal() { // 16 vitres : certaines allumées le soir (chaud, froid, lueur bleue d'écran)
  if (TX.gpal) return TX.gpal; const c = mkCanvas(16, 1), g = c.getContext('2d'), r = rng(77);
  for (let i = 0; i < 16; i++) { const v = r(); g.fillStyle = v < .5 ? '#000' : v < .62 ? '#7fa2ff' : v < .8 ? '#ffe8c4' : '#ffc27a'; g.fillRect(i, 0, 1, 1); }
  const t = ctex(c); t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return (TX.gpal = t);
}
function railTex() { // garde-corps en fonte : barreaux, cercles et volutes
  if (TX.rail2) return TX.rail2; const c = mkCanvas(128, 128), g = c.getContext('2d');
  g.strokeStyle = '#fff'; g.fillStyle = '#fff';
  g.fillRect(0, 0, 128, 9); g.fillRect(0, 118, 128, 6); g.fillRect(0, 100, 128, 4);
  g.lineWidth = 4; for (const x of [2, 64, 126]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 124); g.stroke(); }
  g.lineWidth = 3.4; for (const cx of [33, 95]) { g.beginPath(); g.arc(cx, 54, 22, 0, Math.PI * 2); g.stroke(); g.beginPath(); g.arc(cx, 54, 8, 0, Math.PI * 2); g.stroke();
    for (const s of [-1, 1]) { g.beginPath(); g.arc(cx + s * 22, 20, 12, Math.PI * .5, s < 0 ? Math.PI * 1.5 : -Math.PI * .5, s > 0); g.stroke(); g.beginPath(); g.arc(cx + s * 22, 88, 12, -Math.PI * .5, Math.PI * .5, s > 0); g.stroke(); } }
  g.lineWidth = 2.5; for (const x of [16, 48, 80, 112]) { g.beginPath(); g.moveTo(x, 9); g.lineTo(x, 100); g.stroke(); }
  const t = ctex(c, true); return (TX.rail2 = t);
}
/* « habillage » : chaque modèle donne des rôles (mur, toit, volets…) ; la variante choisit la vraie matière et la couleur */
const HOUSE_WALL = ['#f7e3b5', '#f4cfa8', '#fbf6ec', '#d3e6dc', '#f2d2c8', '#f6e9c9', '#d9e5f0', '#efd8a6'];
const TOWER_WALL = ['#f7f5ef', '#efe6d4', '#e2eaf0', '#f4e2cf', '#e8efe3', '#f2ece2'];
const CONC_TINT = ['#ffffff', '#eeeae2', '#e3e5e6'];
const STONE_TINT = ['#fffaf0', '#ffe2bd', '#eef0f2', '#ffe0d2'];
const ROOF_AGE = ['#ffffff', '#ffe6d6', '#fff0e4', '#f6e2d8'];
const SHUT_COL = ['#5b9a74', '#3f78b5', '#c2473b', '#f2efe7', '#2f7a5a', '#7fa6c0', '#d9a03b', '#4a86c8'];
const DOOR_COL = ['#7a4a2a', '#2f6aa0', '#b23a30', '#2f7a55', '#3a3f47', '#c98b3a'];
function skin(mat, v) {
  switch (mat) {
    case 'wall': return v % 5 === 3 ? { t: 'brick' } : { t: 'plaster', c: HOUSE_WALL[v % 8] };
    case 'wall2': return { t: 'brick' };
    case 'render': return { t: 'plaster', c: HOUSE_WALL[v % 8] };
    case 'roof': return v % 3 === 0 ? { t: 'ardoise' } : { t: 'tuile', c: ROOF_AGE[v % 4] };
    case 'roof2': return v % 3 === 0 ? { t: 'tuile', c: ROOF_AGE[(v + 1) % 4] } : { t: 'ardoise' };
    case 'trim': return { t: 'stone', c: '#f6f2ea' };
    case 'base': return { t: 'rustic', c: '#bcb2a1' };
    case 'chim': return v % 2 ? { t: 'brick' } : { t: 'plaster', c: HOUSE_WALL[(v + 3) % 8] };
    case 'shut': return { c: SHUT_COL[v % 8] };
    case 'door': return { c: DOOR_COL[v % 6] };
    case 'fascia': case 'post': return { c: '#f1ede5' };
    case 'gutter': return { c: '#8d9296', m: .35 };
    case 'garage': return { c: '#ebe8e1' };
    case 'shop': return { c: SHOP_COL[v % 4] };
    case 'stone': case 'rustic': return { t: mat, c: STONE_TINT[v % 4] };
    case 'mansard': return { t: v % 3 === 2 ? 'ardoise' : 'zinc' };
    case 'metal': return { c: '#6f7a84', m: .3 };
    case 'shopw': return { t: 'plaster', c: HOUSE_WALL[v % 8] };
    case 'shopc': return { c: '#2f3a44' };
    case 'clad': return { t: 'beton', c: '#dcdad4' };
    case 'wallt': return { t: 'plaster', c: TOWER_WALL[v % 6] };
    case 'conc': return { t: 'beton', c: CONC_TINT[v % 3] };
    case 'roofm': return { t: 'beton', c: '#8e8c87' };
    case 'balg': return { c: '#8fa7b5', m: .5, r: .15 };
    case 'spand': return { c: ['#476070', '#565c55', '#43526a'][v % 3], m: .45, r: .2 };
    case 'mull': return { c: ['#c9ced3', '#3b3d40', '#a89f92'][v % 3], m: .6, r: .35 };
    // industrie
    case 'cladi': return { t: 'tole', c: ['#9a6440', '#6d8196', '#a8553a', '#5f7f63', '#b48a52', '#7b6a8f', '#8c8f94', '#4f6f8f'][v % 8] };
    case 'roofi': return { t: 'tole', c: v % 2 ? '#8d8178' : '#9ba2a9' };
    case 'rdoor': case 'band': return { c: ['#f0b429', '#e8702a', '#2f6db3', '#d64545', '#3f8f4a'][v % 5], r: .5 };
    case 'rdoor2': return { c: '#3a6fb0', r: .5 };
    case 'socle': return { t: 'beton', c: '#bdb9b1' };
    case 'offw': return { t: 'plaster', c: ['#e8e2d4', '#d9dee4', '#efe6d0'][v % 3] };
    case 'brickw': return { t: 'brick' };
    case 'skyl': return { c: '#cfe0ea', r: .25, m: .1 };
    case 'silo': return { t: 'tole', c: '#d2d6da' };
    case 'pdoor': return { c: '#4f5a63', r: .5 };
  }
  if (TILE_SRC[mat]) return { t: mat };
  if (mat.startsWith('c_')) return { c: '#' + mat.slice(2) };
  return { c: ASSET_COL[mat] || '#999' };
}
const TILE_LOOK = { tole: [.5, .3, .9], zinc: [.5, .18, .9], ardoise: [.72, .04, .45], tuile: [.85, 0, .5], plaster: [.92, 0, .6], brick: [.9, 0, .6] };
function assetMat(key, mat, v, over) {
  let S = mat === 'glass' || mat === 'rail' ? null : skin(mat, v);
  if (S && over && over[mat]) S = { t: S.t, c: over[mat], m: S.m, r: S.r };
  const id = 'A' + key + mat + (S ? (S.t || '') + (S.c || '') : mat === 'glass' ? v % 3 : ''); if (MT[id]) return MT[id];
  let m;
  if (mat === 'glass') { const off = key[0] === 't' && key[1] === 'O'; m = new LMat({ color: off ? ['#3e5d70', '#4a5a52', '#3a4a66'][v % 3] : '#33404c', roughness: off ? .03 : .05, metalness: off ? .35 : .2, envMapIntensity: off ? 2.8 : 2.2, emissive: 0xffffff, emissiveMap: glassPal(), emissiveIntensity: 0 }); m.userData.glass = 1; NIGHT_MATS.push(m); }
  else if (mat === 'rail') m = new LMat({ color: '#1e2124', map: railTex(), alphaTest: .5, side: THREE.DoubleSide, roughness: .45, metalness: .5 });
  else if (S.t) { const L = TILE_LOOK[S.t] || [.88, 0, .8]; m = aoAll(new LMat({ color: S.c || '#fff', map: tileTex(S.t), normalMap: tileTex(S.t, 1), normalScale: new THREE.Vector2(.8, .8), roughness: L[0], metalness: L[1], aoMap: aoTex(key), aoMapIntensity: .9, envMapIntensity: L[2] })); }
  else m = aoAll(new LMat({ color: S.c, roughness: S.r != null ? S.r : mat === 'frame' ? .45 : .6, metalness: S.m || 0, aoMap: aoTex(key), aoMapIntensity: .95 }));
  return (MT[id] = m);
}
/* pose un modèle Blender dans un modèle du jeu (même repère : 1 = une case) */
function putAsset(m, key, x, y, z, ry, v, s, over) {
  const parts = ASSET.geo[key]; if (!parts) return false;
  for (const p of parts) m.put(p.g.clone(), assetMat(key, p.mat, v || 0, over), x, y, z, ry || 0, 0, 0, s);
  return true;
}
/* tour en modules Blender : socle (hall), étages empilés, couronnement ; le module fait 1,2 case de côté, on l'étire */
const TMOD = 1.2;
function towerSeg(m, fam, x, z, y, nf, w, d, v, rot, base, top) {
  const s = [w / TMOD, 1, d / TMOD], k = 't' + fam;
  if (base) { putAsset(m, k + 'base', x, y, z, rot, v, s); y += .46; nf -= 1.5; }
  for (let i = 0; i < Math.round(nf); i++, y += FH) putAsset(m, k + 'mid', x, y, z, rot, v, s);
  if (top) putAsset(m, k + 'top', x, y, z, rot, v, s);
  return y;
}
function towerOK() { return ASSET.ok && ASSET.geo.tRmid && ASSET.geo.tOmid; }
