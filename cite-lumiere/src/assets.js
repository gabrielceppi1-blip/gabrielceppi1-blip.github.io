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
      ASSET.geo[k] = S.meta.map(p => ({ mat: p.mat, tile: p.tile, g: assetPart(buf, p) }));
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
const SHOP_COL = ['#1f3b30', '#1d1f22', '#5a1e22', '#22344f'];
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
function assetMat(key, mat, v) {
  const id = 'A' + key + mat + (mat === 'shop' ? v % 4 : ''); if (MT[id]) return MT[id];
  let m;
  if (mat === 'glass') { m = new LMat({ color: '#33404c', roughness: .05, metalness: .2, envMapIntensity: 2.2, emissive: 0xffffff, emissiveMap: glassPal(), emissiveIntensity: 0 }); m.userData.glass = 1; NIGHT_MATS.push(m); }
  else if (mat === 'rail') m = new LMat({ color: '#1e2124', map: railTex(), alphaTest: .5, side: THREE.DoubleSide, roughness: .45, metalness: .5 });
  else if (TILE_SRC[mat]) m = aoAll(new LMat({ map: tileTex(mat), normalMap: tileTex(mat, 1), normalScale: new THREE.Vector2(.8, .8), roughness: mat === 'zinc' ? .5 : .88, metalness: mat === 'zinc' ? .18 : 0, aoMap: aoTex(key), aoMapIntensity: .9, envMapIntensity: mat === 'zinc' ? .9 : .8 }));
  else m = aoAll(new LMat({ color: mat === 'shop' ? SHOP_COL[v % 4] : ASSET_COL[mat] || '#999', roughness: mat === 'frame' ? .45 : .6, aoMap: aoTex(key), aoMapIntensity: .95 }));
  return (MT[id] = m);
}
/* pose un modèle Blender dans un modèle du jeu (même repère : 1 = une case) */
function putAsset(m, key, x, y, z, ry, v) {
  const parts = ASSET.geo[key]; if (!parts) return false;
  for (const p of parts) m.put(p.g.clone(), assetMat(key, p.mat, v || 0), x, y, z, ry || 0);
  return true;
}
