'use strict';
/* ================= Modèles 3D : bâtiments, véhicules, décor =================
   1 case = 1 unité (environ 10 m). Un étage = FH, une travée de fenêtre = BW. */
const FH = .32, BW = .3;
const MT = {}, NIGHT_MATS = [], GLOW_MATS = [];
const _m4 = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _v = new THREE.Vector3(), _one = new THREE.Vector3(1, 1, 1);
function lam(col, o) { const k = 'l' + col + (o ? JSON.stringify(o) : ''); return MT[k] || (MT[k] = new LMat(Object.assign({ color: col }, o || {}))); }
function phong(col, o) { const k = 'p' + col + (o ? JSON.stringify(o) : ''); return MT[k] || (MT[k] = new PMat(Object.assign({ color: col, shininess: 60, specular: 0x667788 }, o || {}))); }
/* ---- fenêtres en creux : la façade est plate, mais un petit calcul par pixel (« parallaxe ») creuse les vitres :
   quand la caméra tourne, le bord du mur cache une partie de la vitre et l'embrasure apparaît, comme en vrai.
   La profondeur vient de la carte de brillance (les vitres sont lisses). Seulement en qualité haute. */
const PXK = { value: 1 };
function parallaxify(m, depth, lo, hi) {
  m.extensions = Object.assign(m.extensions || {}, { derivatives: true });
  m.customProgramCacheKey = () => 'fac-px';
  m.onBeforeCompile = sh => {
    sh.uniforms.pxK = PXK; sh.uniforms.pxD = { value: depth }; sh.uniforms.pxT = { value: new THREE.Vector2(lo, hi) };
    sh.fragmentShader = sh.fragmentShader.replace('void main() {', `uniform float pxK; uniform float pxD; uniform vec2 pxT;
float pxDepth(vec2 uv) { return 1. - smoothstep(pxT.x, pxT.y, texture2D(roughnessMap, uv).g); }
void main() {
  vec2 pUv = vUv; float pAO = 1.;
  if (pxK * pxD > 0.) {
    vec3 p = -vViewPosition, dp1 = dFdx(p), dp2 = dFdy(p); vec2 du1 = dFdx(vUv), du2 = dFdy(vUv);
    vec3 N = normalize(vNormal), V = normalize(vViewPosition);
    vec3 a1 = cross(dp2, N), a2 = cross(N, dp1); float D = dot(dp1, a1);
    if (abs(D) > 1e-12) {
      vec3 gu = (a1 * du1.x + a2 * du2.x) / D, gv = (a1 * du1.y + a2 * du2.y) / D;
      float fade = 1. - smoothstep(30., 70., length(vViewPosition));
      vec2 st = vec2(dot(gu, V), dot(gv, V)) / max(dot(N, V), .3) * pxD * pxK * fade * .125;
      float d = 0., h = pxDepth(pUv);
      for (int i = 0; i < 8; i++) { if (d >= h) break; pUv -= st; d += .125; h = pxDepth(pUv); }
      pAO = (d > .2 && h < d - .1) ? .62 : 1. - d * .14; // côté de l'embrasure dans l'ombre, fond un peu plus sombre
    }
  }
#define vUv pUv
`).replace('#include <map_fragment>', '#include <map_fragment>\n  diffuseColor.rgb *= pAO;');
  };
}
function facMat(key, col) {
  const k = 'F' + key + (col || ''); if (MT[k]) return MT[k];
  const t = facadeTex(key, col), glass = key.startsWith('verre') || key === 'vitrine' || key === 'pVerre';
  const m = new LMat({ map: t.map, normalMap: t.nor, roughnessMap: t.rough, roughness: 1, emissive: 0xffffff, emissiveMap: t.emi, emissiveIntensity: 0, envMapIntensity: glass ? 1.6 : 1.25 });
  if (t.photo) { m.color.setScalar(t.gain); if (t.tint) m.color.multiply(t.tint); } // la photo a déjà ses vraies couleurs
  const ph = key[0] === 'p' && key !== 'pierre', cur = FAC[key] && FAC[key].pat === 'curtain';
  if (key !== 'pVerre' && key !== 'metal') parallaxify(m, ph ? .05 : cur ? .018 : .032, ph ? .13 : .08, ph ? .28 : .3);
  m.userData.fac = 1; m.userData.glass = glass; NIGHT_MATS.push(m); return (MT[k] = m);
}
function roofMat(k) { const id = 'R' + k; if (MT[id]) return MT[id]; const t = roofTex(k); return (MT[id] = new LMat({ map: t, normalMap: t.userData && t.userData.nor, roughness: k === 'zinc' || k === 'tole' || k === 'toleR' || k === 'solaire' ? .45 : .88, metalness: k === 'zinc' || k === 'tole' ? .35 : 0 })); }
function patMat(k) { const id = 'P' + k; return MT[id] || (MT[id] = new LMat({ map: patTex(k) })); }
function texMat(id, tex, o) { return MT[id] || (MT[id] = new LMat(Object.assign({ map: tex }, o || {}))); }
function glowMat(day, night) { const k = 'G' + day + night; if (MT[k]) return MT[k]; const m = new THREE.MeshBasicMaterial({ color: day }); m.userData.day = new THREE.Color(day); m.userData.night = new THREE.Color(night); GLOW_MATS.push(m); return (MT[k] = m); }
function waterMat() { return MT.water || (MT.water = new PMat({ color: 0x4aa6d8, specular: 0xffffff, shininess: 90, map: waterTex() })); }
function scaffoldMat() {
  if (MT.scaf) return MT.scaf;
  const c = mkCanvas(64, 64), g = c.getContext('2d');
  g.strokeStyle = '#c9cdd2'; g.lineWidth = 3; g.strokeRect(1, 1, 62, 62); g.beginPath(); g.moveTo(0, 32); g.lineTo(64, 32); g.moveTo(0, 0); g.lineTo(64, 64); g.stroke();
  g.fillStyle = 'rgba(240,120,40,.95)'; g.fillRect(0, 28, 64, 5);
  const t = ctex(c, true);
  return (MT.scaf = new LMat({ map: t, transparent: true, alphaTest: .4, side: THREE.DoubleSide }));
}

/* ---- arbres : feuillage en boules douces, plus sombre dessous (comme une ombre) ---- */
function treeGeo(kind, trunk, lod) { // lod : version légère pour les forêts lointaines (6 fois moins de triangles)
  const parts = [];
  const blob = (r, x, y, z, sd) => { const g = new THREE.IcosahedronGeometry(r * (lod ? 1.08 : 1), lod ? 0 : 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + (hash2(Math.round(p.getX(i) * 997), Math.round(p.getY(i) * 991 + p.getZ(i) * 613), sd) - .5) * .22; p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * .92, p.getZ(i) * k); } return xform(g, x, y, z); };
  let y0, y1;
  const cs = lod ? 6 : 9;
  if (kind === 'pin') { y0 = .14; y1 = .78; parts.push(xform(new THREE.ConeGeometry(.21, .34, cs, 1, !!lod), 0, .29, 0), xform(new THREE.ConeGeometry(.16, .3, cs, 1, !!lod), 0, .47, 0), xform(new THREE.ConeGeometry(.1, .25, cs, 1, !!lod), 0, .64, 0)); }
  else if (lod) { y0 = .2; y1 = .6; parts.push(blob(.2, 0, .42, 0, 1), blob(.15, .1, .32, .07, 2), blob(.14, -.09, .33, -.06, 3)); }
  else { y0 = .2; y1 = .6; parts.push(blob(.19, 0, .4, 0, 1), blob(.14, .1, .32, .07, 2), blob(.13, -.09, .34, -.05, 3), blob(.12, .02, .3, -.11, 4), blob(.11, -.03, .52, .03, 5)); }
  for (const g of parts) { const p = g.attributes.position, c = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const t = clamp((p.getY(i) - y0) / (y1 - y0), 0, 1), v = .52 + .42 * t * t * (3 - 2 * t); c[i * 3] = v * .95; c[i * 3 + 1] = v; c[i * 3 + 2] = v * .86; } g.setAttribute('color', new THREE.BufferAttribute(c, 3)); }
  if (trunk) { const tg = xform(new THREE.CylinderGeometry(.022, .034, kind === 'pin' ? .2 : .3, lod ? 4 : 6, 1, true), 0, kind === 'pin' ? .1 : .15, 0), p = tg.attributes.position, c = new Float32Array(p.count * 3); for (let i = 0; i < c.length; i += 3) { c[i] = .62; c[i + 1] = .42; c[i + 2] = .3; } tg.setAttribute('color', new THREE.BufferAttribute(c, 3)); parts.push(tg); }
  return mergeGeos(parts);
}
const treeCol = (h, pin, out) => out.setHSL(pin ? .3 + h * .06 : .2 + h * .08, pin ? .3 + h * .12 : .42 + h * .2, pin ? .14 + h * .05 : .19 + h * .07);
/* ---- assemblage : on fusionne toutes les pièces d'un même matériau ---- */
function mergeGeos(list) {
  let n = 0; for (const g of list) n += g.attributes.position.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), hasCol = list.some(g => g.attributes.color), col = hasCol ? new Float32Array(n * 3) : null;
  const uv2 = list.some(g => g.attributes.uv2) ? new Float32Array(n * 2) : null;
  let o = 0;
  for (const g of list) {
    const c = g.attributes.position.count;
    pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3);
    if (g.attributes.uv) uv.set(g.attributes.uv.array, o * 2);
    if (uv2 && g.attributes.uv2) uv2.set(g.attributes.uv2.array, o * 2);
    if (col) { if (g.attributes.color) col.set(g.attributes.color.array, o * 3); else col.fill(1, o * 3, (o + c) * 3); }
    o += c;
  }
  const r = new THREE.BufferGeometry();
  r.setAttribute('position', new THREE.BufferAttribute(pos, 3)); r.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); r.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  if (col) r.setAttribute('color', new THREE.BufferAttribute(col, 3));
  if (uv2) r.setAttribute('uv2', new THREE.BufferAttribute(uv2, 2));
  r.computeBoundingSphere(); r.computeBoundingBox(); return r;
}
function xform(geo, x, y, z, ry, rx, rz, s) {
  if (x || y || z || ry || rx || rz || s) { _m4.compose(_v.set(x || 0, y || 0, z || 0), _q.setFromEuler(_e.set(rx || 0, ry || 0, rz || 0)), s ? new THREE.Vector3(s[0], s[1], s[2]) : _one); geo.applyMatrix4(_m4); }
  return geo.index ? geo.toNonIndexed() : geo;
}
class Mdl {
  constructor() { this.P = new Map(); this.h = 0; this.smoke = []; this.moving = []; }
  put(geo, mat, x, y, z, ry, rx, rz, s) {
    geo = xform(geo, x, y, z, ry, rx, rz, s);
    if (!this.P.has(mat)) this.P.set(mat, []); this.P.get(mat).push(geo);
    geo.computeBoundingBox(); if (!mat.transparent) this.h = Math.max(this.h, geo.boundingBox.max.y);
    return this;
  }
  group() {
    const G = new THREE.Group();
    for (const [mat, list] of this.P) { const m = new THREE.Mesh(mergeGeos(list), mat); m.castShadow = !mat.transparent && !(mat instanceof THREE.MeshBasicMaterial); m.receiveShadow = true; G.add(m); }
    for (const mv of this.moving) G.add(mv);
    G.userData.h = this.h; G.userData.smoke = this.smoke; G.userData.moving = this.moving.length > 0;
    return G;
  }
}
/* boîte : côtés avec façade (fenêtres alignées sur les étages), dessus avec un autre matériau */
function boxGeo(w, h, d, facade, ou) {
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv;
  const fw = [d, d, w, w, w, w], fh = [h, h, d, d, h, h];
  for (let f = 0; f < 6; f++) for (let i = 0; i < 4; i++) {
    const k = f * 4 + i;
    if (facade && f !== 2 && f !== 3) uv.setXY(k, uv.getX(k) * fw[f] / (4 * BW) + (ou || 0), uv.getY(k) * fh[f] / (4 * FH));
    else uv.setXY(k, uv.getX(k) * fw[f], uv.getY(k) * fh[f]);
  }
  return g;
}
function pick3(g, mis) {
  const idx = g.index.array, P = g.attributes.position.array, Nn = g.attributes.normal.array, U = g.attributes.uv.array, out = [];
  for (const gr of g.groups) if (mis.includes(gr.materialIndex)) for (let i = gr.start; i < gr.start + gr.count; i++) out.push(idx[i]);
  const pos = new Float32Array(out.length * 3), nor = new Float32Array(out.length * 3), uv = new Float32Array(out.length * 2);
  out.forEach((v, i) => { pos.set(P.subarray(v * 3, v * 3 + 3), i * 3); nor.set(Nn.subarray(v * 3, v * 3 + 3), i * 3); uv.set(U.subarray(v * 2, v * 2 + 2), i * 2); });
  const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.BufferAttribute(pos, 3)); r.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); r.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); return r;
}
// B : boîte posée au sol en (x, y, z) = centre du bas
/* ombre douce au sol autour du pied des bâtiments (occlusion ambiante) */
function aoMat() {
  if (MT.ao) return MT.ao;
  const S = 64, c = mkCanvas(S, S), g = c.getContext('2d');
  g.filter = 'blur(6px)'; g.fillStyle = '#fff'; g.fillRect(13, 13, S - 26, S - 26);
  if (!g.getImageData(32, 4, 1, 1).data[0] && !g.getImageData(32, 32, 1, 1).data[0]) { g.filter = 'none'; const gr = g.createRadialGradient(32, 32, 8, 32, 32, 32); gr.addColorStop(0, '#fff'); gr.addColorStop(1, '#000'); g.fillStyle = gr; g.fillRect(0, 0, S, S); }
  const t = new THREE.CanvasTexture(c);
  return (MT.ao = new THREE.MeshBasicMaterial({ color: 0x1a1d14, alphaMap: t, transparent: true, opacity: .5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
}
function B(m, x, y, z, w, h, d, side, top, ou, ry) {
  if (y <= .035 && h >= .14 && w >= .15 && d >= .15 && side && !side.transparent && !m.noAO) { const pg = new THREE.PlaneGeometry(w + .24, d + .24); pg.rotateX(-Math.PI / 2); m.put(pg, aoMat(), x, .031, z, ry); }
  const fac = side && side.userData && side.userData.fac;
  const g = boxGeo(w, h, d, fac, ou);
  if (!top || top === side) { m.put(pick3(g, [0, 1, 2, 4, 5]), side, x, y + h / 2, z, ry); }
  else { m.put(pick3(g, [0, 1, 4, 5]), side, x, y + h / 2, z, ry); m.put(pick3(g, [2]), top, x, y + h / 2, z, ry); }
}
function Cyl(m, x, y, z, rt, rb, h, mat, seg, open) { const g = new THREE.CylinderGeometry(rt, rb, h, seg || 14, 1, !!open); if (mat.userData && mat.userData.fac) { const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2 * Math.PI * Math.max(rt, rb) / (4 * BW), uv.getY(i) * h / (4 * FH)); } m.put(g, mat, x, y + h / 2, z); }
function Sph(m, x, y, z, r, mat, sx, sy, sz, det) { m.put(new THREE.IcosahedronGeometry(r, det == null ? 1 : det), mat, x, y, z, 0, 0, 0, [sx || 1, sy || 1, sz || 1]); }
function Cone(m, x, y, z, r, h, mat, seg) { m.put(new THREE.ConeGeometry(r, h, seg || 10), mat, x, y + h / 2, z); }
function Pyr(m, x, y, z, w, d, h, mat) { // toit à quatre pans
  m.put(new THREE.ConeGeometry(Math.SQRT1_2, h, 4, 1), mat, x, y + h / 2, z, Math.PI / 4, 0, 0, [w, 1, d]);
}
function Frustum(m, x, y, z, w, d, h, k, mat) { // toit mansardé (tronc de pyramide)
  const g = new THREE.CylinderGeometry(Math.SQRT1_2 * k, Math.SQRT1_2, h, 4, 1); g.rotateY(Math.PI / 4); g.scale(w, 1, d); m.put(g, mat, x, y + h / 2, z);
}
function triGeo(tris) { // liste de triangles [[x,y,z],[x,y,z],[x,y,z], uv?]
  const pos = [], uv = [];
  for (const t of tris) { const u = t[3] || [0, 0, 1, 0, .5, 1]; for (const i of [0, 2, 1]) { pos.push(...t[i]); uv.push(u[i * 2], u[i * 2 + 1]); } } // ordre inversé : faces tournées vers l'extérieur
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.computeVertexNormals(); return g;
}
function Gable(m, x, y, z, w, d, h, roof, wall, ry, over, fas) { // toit à deux pans, faîtage selon x
  const o = over == null ? .05 : over, a = w / 2 + o, b = d / 2 + o, c = d / 2, hw = w / 2;
  const sl = Math.hypot(b, h);
  const slopes = triGeo([
    [[-a, 0, -b], [a, 0, -b], [a, h, 0], [0, 0, 2 * a, 0, 2 * a, sl]], [[-a, 0, -b], [a, h, 0], [-a, h, 0], [0, 0, 2 * a, sl, 0, sl]],
    [[a, 0, b], [-a, 0, b], [-a, h, 0], [0, 0, 2 * a, 0, 2 * a, sl]], [[a, 0, b], [-a, h, 0], [a, h, 0], [0, 0, 2 * a, sl, 0, sl]]
  ]);
  m.put(slopes, roof, x, y, z, ry);
  if (wall) {
    const k = 1 / (4 * BW), kv = 1 / (4 * FH);
    const ends = triGeo([[[-hw, 0, c], [-hw, 0, -c], [-hw, h * c / b, 0], [0, 0, 2 * c * k, 0, c * k, h * kv]], [[hw, 0, -c], [hw, 0, c], [hw, h * c / b, 0], [0, 0, 2 * c * k, 0, c * k, h * kv]]]);
    m.put(ends, wall, x, y, z, ry);
  }
  if (fas) { // planches de rive : le toit a une vraie épaisseur et dépasse des murs
    const t = Math.atan2(h, b);
    for (const sz of [-1, 1]) B(m, x, y - .026, z + sz * b, 2 * a + .012, .03, .014, fas);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) m.put(new THREE.BoxGeometry(.016, .03, sl + .012), fas, x + sx * a, y + h / 2 - .012, z + sz * b / 2, 0, sz * t);
  }
}
function Lathe(m, x, y, z, pts, mat, seg) { m.put(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p[0], p[1])), seg || 20), mat, x, y, z); }

/* ---- petits éléments réutilisés ---- */
const COLS = {
  maison: ['#dccaa6', '#d3b98f', '#ccb29c', '#ddd4c3', '#c4b293', '#d4c3a3', '#c7a882', '#cdb9aa', '#d9cdb2', '#c1b9a8'],
  voiture: ['#f2f2f2', '#1d1f24', '#b8bdc4', '#6c727a', '#1f3a6b', '#a3242a', '#2f6db3', '#d9cfb8', '#2c4a3a', '#7a2135', '#e8e3d6', '#444a52']
};
const M = {
  trunk: () => lam('#6b4a2f'), leaf: () => lam('#4c7a34'), leaf2: () => lam('#3f6c31'), leaf3: () => lam('#5f8f40'), hedge: () => lam('#3d6a2f'),
  conc: () => lam('#c9c6be'), conc2: () => lam('#a9a7a0'), dark: () => lam('#3a3f47'), white: () => lam('#f2f2ee'), metal: () => lam('#7d848b', { roughness: .5, metalness: .3 }),
  wood: () => lam('#8a5f3c'), black: () => lam('#22252a'), glass: () => phong('#6f9cc4', { shininess: 90 }), red: () => lam('#c8352e'), yellow: () => lam('#f2b632'), green: () => lam('#3f8f4a')
};
/* parcelle : dalle aux coins arrondis, bordure claire, pelouse ou pavés au milieu */
function rrShape(w, d, r) {
  const s = new THREE.Shape(), x = w / 2 - r, y = d / 2 - r;
  s.moveTo(-x, -d / 2); s.lineTo(x, -d / 2); s.absarc(x, -y, r, -Math.PI / 2, 0); s.lineTo(w / 2, y); s.absarc(x, y, r, 0, Math.PI / 2);
  s.lineTo(-x, d / 2); s.absarc(-x, y, r, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -y); s.absarc(-x, -y, r, Math.PI, Math.PI * 1.5); return s;
}
function lot(m, w, d, kind) {
  const W2 = w - .04, D2 = d - .04, r = Math.min(.17, W2 * .15), key = 'lot' + w + 'x' + d;
  if (!MT[key]) {
    const b = new THREE.ExtrudeGeometry(rrShape(W2, D2, r), { depth: .025, bevelEnabled: false, curveSegments: 5 }); b.rotateX(-Math.PI / 2);
    const t = new THREE.ShapeGeometry(rrShape(W2 - .07, D2 - .07, r - .035), 5); t.rotateX(-Math.PI / 2);
    MT[key] = [b, t];
  }
  m.put(MT[key][0].clone(), MT.lotB || (MT.lotB = lam('#e2ded4')), 0, 0, 0);
  m.put(MT[key][1].clone(), patMat(kind || 'pave'), 0, .0262, 0);
}
function tree3(m, x, z, s, kind) {
  s = s || 1;
  if (kind === 'pin') { Cyl(m, x, 0, z, .025 * s, .035 * s, .2 * s, M.trunk(), 6); Cone(m, x, .12 * s, z, .2 * s, .38 * s, M.leaf2(), 8); Cone(m, x, .32 * s, z, .14 * s, .3 * s, M.leaf2(), 8); return; }
  // feuillu en grappes (même forme que les arbres de la carte), vert naturel et non plus « bonbon »
  const TG = MT.treeG || (MT.treeG = treeGeo('', true)), hv = hash2(Math.round(x * 97), Math.round(z * 89), 7);
  const col = kind === 'clair' ? ['#6a8a3c', '#7a9444', '#5f8a3e'][Math.floor(hv * 3)] : ['#4d6e2c', '#56722f', '#466b33'][Math.floor(hv * 3)];
  const mat = MT['tv' + col] || (MT['tv' + col] = new LMat({ color: col, vertexColors: true, map: leafTex(), alphaTest: .5, side: THREE.DoubleSide }));
  const k = s * .92; m.put(TG.clone(), mat, x, 0, z, hv * 6.28, 0, 0, [k, k * (.92 + hv * .2), k]);
}
function bush(m, x, z, s, mat) { Sph(m, x, .05 * s, z, .09 * s, mat || M.hedge(), 1.2, .8, 1.2, 0); }
function hedge(m, x, z, w, d) { B(m, x, 0, z, w, .1, d, M.hedge()); }
function parked(m, x, z, ry, col) { // la même voiture (capot, pare-brise, roues) que celles qui roulent
  const vg = vehGeo('berline'), k = .42 / vg.L, S = [k, k, k];
  const paint = MT['pk' + col] || (MT['pk' + col] = new LMat({ color: col, roughness: .32, metalness: .25, envMapIntensity: 1.4 }));
  const det = MT.pkd || (MT.pkd = new LMat({ vertexColors: true, roughness: .7 })), gl = MT.pkg || (MT.pkg = new LMat({ color: '#2a3440', roughness: .06, metalness: .1, envMapIntensity: 2 }));
  m.put(vg.b.clone(), paint, x, .026, z, ry, 0, 0, S); m.put(vg.d.clone(), det, x, .026, z, ry, 0, 0, S); m.put(vg.g.clone(), gl, x, .026, z, ry, 0, 0, S);
}
function ac(m, x, y, z, r) { const n = 2 + Math.floor(r() * 3); for (let i = 0; i < n; i++) acUnit(m, x + (r() - .5) * .5, y, z + (r() - .5) * .5, r); }
/* ---- équipements de toit (comme sur les vrais immeubles) : clims à ventilateur, gaines, cheminées d'aération, verrières, antennes ---- */
function acUnit(m, x, y, z, r) { // groupe de clim : caisson, grille sombre et ventilateur rond sur le dessus
  const w = .1 + r() * .05, d = .07 + r() * .03, h = .045 + r() * .02;
  B(m, x, y, z, w + .01, .008, d + .01, M.dark());
  B(m, x, y + .008, z, w, h, d, M.metal());
  Cyl(m, x - w * .22, y + .008 + h, z, d * .36, d * .36, .006, M.dark(), 6); Cyl(m, x + w * .22, y + .008 + h, z, d * .36, d * .36, .006, M.dark(), 6);
}
function roofKit(m, x, y, z, w, d, r, big) {
  if (w < .25 || d < .25) return;
  const gx = (k) => x + (r() - .5) * w * k, gz = (k) => z + (r() - .5) * d * k;
  // cage d'escalier / ascenseur avec sa porte et son petit toit
  const sw = Math.min(.2, w * .32), sd = Math.min(.16, d * .28), sx = x - w * .22, sz = z - d * .2, sh = big ? .13 : .1;
  B(m, sx, y, sz, sw, sh, sd, M.conc(), M.conc2()); B(m, sx, y + sh, sz, sw + .02, .012, sd + .02, M.conc2());
  B(m, sx + sw * .2, y, sz + sd / 2 + .002, .04, .075, .004, M.dark());
  // clims
  const n = (big ? 3 : 2) + Math.floor(r() * 2); for (let i = 0; i < n; i++) acUnit(m, x + w * (.05 + r() * .3), y, z + (r() - .5) * d * .6, r);
  // gaine d'aération qui court sur le toit
  const gy = y + .02; B(m, x + w * .05, gy, z + d * .3, w * .5, .025, .025, M.metal()); B(m, x - w * .2, y, z + d * .3, .025, .02, .025, M.dark());
  // champignons d'aération
  for (let i = 0; i < 2 + Math.floor(r() * 3); i++) { const vx = gx(.7), vz = gz(.7); Cyl(m, vx, y, vz, .012, .012, .05, M.metal(), 5); Cyl(m, vx, y + .05, vz, .022, .02, .012, M.metal(), 5); }
  // verrière (un ou deux lanterneaux)
  for (let i = 0, n = r() < .5 ? 1 : 2; i < n; i++) { const kx = x + w * .2, kz = z - d * .22 + i * .13; B(m, kx, y, kz, .14, .025, .1, M.conc()); B(m, kx, y + .025, kz, .12, .012, .08, M.glass()); }
  // antenne / parabole
  if (big || r() < .4) { const ax = x - w * .35, az = z + d * .32; Cyl(m, ax, y, az, .005, .006, big ? .3 : .16, M.dark(), 4); Sph(m, ax + .05, y + .05, az - .05, .03, M.conc(), 1, 1, .35, 0); }
}
function parapet(m, w, d, y, mat, z) { const t = .03, h = .06; z = z || 0; B(m, 0, y, z - d / 2 + t / 2, w, h, t, mat); B(m, 0, y, z + d / 2 - t / 2, w, h, t, mat); B(m, -w / 2 + t / 2, y, z, t, h, d, mat); B(m, w / 2 - t / 2, y, z, t, h, d, mat); }
function tank(m, x, y, z) { for (const [a, b] of [[-.06, -.06], [.06, -.06], [-.06, .06], [.06, .06]]) B(m, x + a, y, z + b, .015, .12, .015, M.dark()); Cyl(m, x, y + .12, z, .09, .09, .16, M.wood(), 10); Cone(m, x, y + .28, z, .1, .06, M.dark(), 10); }
function lampPost(m, x, z) { Cyl(m, x, 0, z, .012, .015, .32, M.dark(), 6); Sph(m, x, .33, z, .03, glowMat('#e9e2c8', '#fff2c0'), 1, 1, 1, 0); }
function bench(m, x, z, ry) { B(m, x, .05, z, .2, .02, .07, M.wood(), null, 0, ry); B(m, x, 0, z, .18, .05, .05, M.dark(), null, 0, ry); }
function flowers(m, x, z, w, d, r) { B(m, x, 0, z, w, .04, d, lam('#6b4a2f')); const cs = ['#e84a5f', '#ffd34d', '#f7f7f7', '#c55fd6', '#ff8a3a']; for (let i = 0; i < 6; i++) Sph(m, x + (r() - .5) * w * .8, .06, z + (r() - .5) * d * .8, .035, lam(pick2r(r, cs)), 1, .7, 1, 0); }
const pick2r = (r, a) => a[Math.floor(r() * a.length)];
function sign(m, txt, bg, x, y, z, w, ry, fg) { const g = new THREE.PlaneGeometry(w, w / 4); m.put(g, texMat('sg' + txt + bg, signTex(txt, bg, fg)), x, y, z, ry); }

/* ---- maisons : socle, planches d'angle, bandeau, perron avec auvent, porte de garage ---- */
function garageMat() {
  if (MT.garage) return MT.garage; const c = mkCanvas(64, 64), g = c.getContext('2d');
  g.fillStyle = '#e9e7e1'; g.fillRect(0, 0, 64, 64);
  for (let y = 0; y < 64; y += 16) { g.fillStyle = 'rgba(0,0,0,.22)'; g.fillRect(0, y, 64, 1.5); g.fillStyle = 'rgba(255,255,255,.6)'; g.fillRect(0, y + 1.5, 64, 1); for (let x = 4; x < 64; x += 15) { g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(x, y + 4, 11, 9); } }
  g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, 64, 2); g.fillRect(0, 0, 2, 64); g.fillRect(62, 0, 2, 64);
  return (MT.garage = new LMat({ map: ctex(c), roughness: .6 }));
}
function houseBody(m, x, z, w, d, h, wall, trim, ou, fl) { // h = hauteur des murs (sans le toit)
  B(m, x, .02, z, w + .026, .05, d + .026, M.conc2()); // soubassement
  B(m, x, .02, z, w, h + .02, d, wall, M.conc(), ou);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) B(m, x + sx * (w / 2 - .006), .07, z + sz * (d / 2 - .006), .02, h - .05, .02, trim); // planches d'angle
  for (let f = 1; f < (fl || 1); f++) B(m, x, .02 + f * FH, z, w + .012, .016, d + .012, trim); // bandeau entre étages
}
function porch(m, x, zf, w, trim, roof) { // perron, deux poteaux et un auvent au-dessus de la porte (façade avant en zf)
  B(m, x, .02, zf + .055, w, .04, .11, M.conc()); B(m, x, .02, zf + .125, w * .6, .02, .04, M.conc());
  B(m, x, .06, zf + .004, .1, .185, .01, trim); B(m, x, .06, zf + .008, .08, .17, .01, M.wood()); // cadre + porte
  for (const sx of [-1, 1]) B(m, x + sx * (w / 2 - .014), .06, zf + .095, .018, .17, .018, trim);
  B(m, x, .23, zf + .06, w + .02, .022, .13, trim, roof);
}
function chimney2(m, x, y, z, h, col) { B(m, x, y, z, .07, h, .07, lam(col || '#8a5040'), lam('#3a3230')); B(m, x, y + h, z, .09, .018, .09, lam('#6f6a64')); }
/* ================= Zones résidentielles : de la petite maison au gratte-ciel ================= */
function mRes(m, o) {
  const { lvl, v, tier } = o, r = rng(v * 131 + lvl * 17 + tier * 7 + 1), ou = Math.floor(r() * 4) * .25;
  const pal = (a) => a[(v + tier) % a.length];
  if (lvl <= 2) {
    lot(m, 2, 2, 'lawn');
    if (ASSET.ok && putAsset(m, lvl === 1 ? 'villa1' : 'villa2', lvl === 1 ? -.2 : -.15, .02, -.2, 0, v + tier)) { // maison modélisée dans Blender
      if (lvl === 1) {
        B(m, -.2, .026, .65, .14, .004, .7, patMat('pave'));
        B(m, .55, .03, .25, .3, .01, 1.4, patMat('pave')); parked(m, .55, .45, Math.PI / 2, pick2r(r, COLS.voiture));
        hedge(m, -.1, -.93, 1.75, .06); hedge(m, -.93, 0, .06, 1.8);
        tree3(m, -.65, .65, 1.1, r() < .5 ? 'clair' : ''); if (r() < .6) tree3(m, .2, -.78, .9); flowers(m, -.55, .34, .3, .12, r);
      } else {
        B(m, .5, .03, .57, .28, .01, .86, patMat('pave')); parked(m, .5, .62, Math.PI / 2, pick2r(r, COLS.voiture));
        if (tier >= 2) { B(m, -.35, .0, .68, .55, .035, .32, lam('#e9e5dc')); B(m, -.35, .01, .68, .48, .03, .25, phong('#3fb2e0', { shininess: 120 })); }
        else flowers(m, -.45, .5, .5, .14, r);
        hedge(m, 0, -.93, 1.8, .06); tree3(m, -.78, .72, 1.2); tree3(m, .2, -.78, 1, 'clair');
      }
      return;
    }
    const col = pal(COLS.maison), wall = facMat('maison', col), roof = roofMat(r() < .6 ? 'tuiles' : 'ardoise');
    const trim = lam(v % 4 === 1 ? '#3d4a3f' : '#efece4');
    if (lvl === 1) {
      houseBody(m, -.2, -.2, .95, .75, FH + .04, wall, trim, ou, 1);
      if (r() < .5) { Pyr(m, -.2, FH + .06, -.2, 1.11, .91, .32, roof); B(m, -.2, FH + .03, -.2, 1.105, .03, .905, trim); } else Gable(m, -.2, FH + .06, -.2, .95, .75, .3, roof, wall, 0, .08, trim);
      porch(m, -.05, .175, .24, trim, roof);
      chimney2(m, -.45, FH + .1, -.35, .25);
      B(m, .55, .03, .25, .3, .01, 1.4, patMat('pave')); parked(m, .55, .45, Math.PI / 2, pick2r(r, COLS.voiture));
      hedge(m, -.1, -.93, 1.75, .06); hedge(m, -.93, 0, .06, 1.8);
      tree3(m, -.6, .6, 1.1, r() < .5 ? 'clair' : ''); if (r() < .6) tree3(m, .2, -.75, .9); flowers(m, -.45, .32, .3, .12, r);
    } else {
      houseBody(m, -.15, -.2, 1.15, .85, 2 * FH + .04, wall, trim, ou, 2);
      Gable(m, -.15, 2 * FH + .06, -.2, 1.15, .85, .34, roof, wall, 0, .08, trim);
      chimney2(m, .2, 2 * FH + .14, -.42, .34); // cheminée
      porch(m, -.05, .225, .26, trim, roof);
      B(m, -.4, 2 * FH + .04, .06, .17, .19, .15, wall, null, ou); Pyr(m, -.4, 2 * FH + .23, .06, .22, .2, .09, roof); // lucarne
      B(m, .62, .02, -.05, .42, .3, .55, wall, null, ou); Gable(m, .62, .32, -.05, .42, .55, .12, roof, wall, 0, .05, trim); // garage
      B(m, .62, .02, .227, .32, .21, .008, garageMat()); B(m, .62, .23, .226, .35, .02, .01, trim);
      B(m, .62, .03, .6, .34, .01, .7, patMat('pave')); parked(m, .62, .6, Math.PI / 2, pick2r(r, COLS.voiture));
      if (tier >= 2) { B(m, -.35, .0, .65, .55, .035, .32, lam('#e9e5dc')); B(m, -.35, .01, .65, .48, .03, .25, phong('#3fb2e0', { shininess: 120 })); }
      else flowers(m, -.4, .62, .6, .15, r);
      hedge(m, 0, -.93, 1.8, .06); tree3(m, -.75, .7, 1.2); tree3(m, .2, -.75, 1, 'clair');
    }
    return;
  }
  if (lvl === 3) { // maisons de ville mitoyennes
    lot(m, 2, 2, 'lawn'); B(m, 0, .025, .55, 1.9, .005, .5, patMat('pave'));
    if (ASSET.ok && putAsset(m, 'row3', 0, .02, -.15, 0, v + tier)) { for (let i = 0; i < 3; i++) flowers(m, -.58 + i * .58 + .17, .45, .16, .07, r); tree3(m, .82, .78, 1); tree3(m, -.86, .8, .9, 'clair'); return; }
    for (let i = 0; i < 3; i++) {
      const x = -.58 + i * .58, col = COLS.maison[(v + i * 3) % COLS.maison.length], wall = facMat(i === 1 ? 'brique2' : 'enduit', i === 1 ? null : col);
      B(m, x, .02, -.15, .56, 3 * FH, .9, wall, M.conc(), ou + i * .25);
      const rf = roofMat(i === 1 ? 'ardoise' : 'tuiles');
      Gable(m, x, 3 * FH + .02, -.15, .56, .9, .28, rf, wall, 0, .02);
      B(m, x + .17, 3 * FH + .1, -.38, .07, .26, .07, lam(i === 1 ? '#7a4a3a' : '#9a5a44'), lam('#3a3230')); // cheminée
      if ((v + i) % 3) { B(m, x - .05, 3 * FH + .01, .09, .16, .17, .13, wall, null, ou + .5); Pyr(m, x - .05, 3 * FH + .18, .09, .2, .17, .08, rf); } // lucarne
      B(m, x, .02, .31, .13, .2, .02, M.wood()); flowers(m, x + .15, .45, .18, .08, r);
    }
    tree3(m, .8, .75, 1); tree3(m, -.85, .78, .9, 'clair'); return;
  }
  const fl = RES_FLOORS[lvl];
  if (lvl === 4) {
    lot(m, 2, 2, 'pave'); B(m, 0, .025, .7, 1.9, .005, .5, patMat('lawn'));
    const wall = facMat(pal(['pBrique', 'pBeton', 'enduit', 'pBrique']), null), h = fl * FH;
    B(m, 0, .02, -.15, 1.55, h, 1.1, wall, roofMat('gravier'), ou); parapet(m, 1.55, 1.1, h + .02, M.conc());
    for (let f = 1; f < fl; f++) for (const x of [-.45, 0, .45]) { B(m, x, .02 + f * FH - .02, .43, .32, .025, .12, M.conc()); B(m, x, .02 + f * FH, .485, .32, .08, .01, phong('#9cc3dc', { opacity: .5, transparent: true })); }
    roofKit(m, 0, h + .02, -.15, 1.45, 1.0, r, false);
    tree3(m, -.75, .72, 1); tree3(m, .7, .75, .9, 'clair'); bench(m, 0, .78); return;
  }
  if (lvl === 5) { // immeuble en pierre à la française, toit en zinc
    lot(m, 2, 2, 'pave');
    if (ASSET.ok && putAsset(m, 'hauss5', 0, .02, -.05, 0, v + tier)) { tree3(m, -.8, .85, .8); return; }
    const ston = facMat(tier >= 1 ? 'pierre' : 'enduit', tier >= 1 ? null : '#e9dcc4'), h0 = 1.2 * FH, h1 = (fl - 1) * FH;
    B(m, 0, .02, -.05, 1.75, h0, 1.45, facMat('vitrine'), M.conc(), ou);
    B(m, 0, .02 + h0, -.05, 1.75, h1, 1.45, ston, M.conc(), ou);
    B(m, 0, .02 + h0 + h1, -.05, 1.8, .035, 1.5, M.conc());
    Frustum(m, 0, .055 + h0 + h1, -.05, 1.75, 1.45, .42, .78, roofMat('zinc'));
    for (let i = 0; i < 4; i++) { const x = -.6 + i * .4; B(m, x, .1 + h0 + h1, .6, .12, .14, .1, M.white()); Gable(m, x, .24 + h0 + h1, .6, .12, .1, .06, roofMat('zinc'), null, Math.PI / 2, .01); }
    for (const x of [-.5, .1, .55]) B(m, x, .45 + h0 + h1, -.05, .12, .14, .08, lam('#b36a52'));
    for (const x of [-.6, -.2, .2, .6]) B(m, x, h0 - .02, .7, .28, .02, .05, lam(pal(['#2d6a4f', '#8a2f2f', '#1f3a6b', '#5b4634']))); // stores
    tree3(m, -.8, .85, .8); return;
  }
  // tours
  const h = fl * FH;
  const podium = lvl >= 7, pod = podium ? 2 : 0;
  lot(m, 2, 2, 'pave');
  if (towerOK()) { // tours modélisées dans Blender : socle, étages empilés, retraits, couronnement
    const fam = lvl >= 10 || tier >= 2 || (v + tier) % 3 === 0 ? 'O' : 'R', Q = Math.PI / 4;
    if (lvl === 6) {
      towerSeg(m, 'R', 0, -.1, .02, fl, 1.65, 1.15, v + tier, 0, true, true);
      B(m, 0, .025, .8, 1.6, .005, .3, patMat('parking')); parked(m, -.5, .8, 0, pick2r(r, COLS.voiture)); parked(m, .4, .8, Math.PI, pick2r(r, COLS.voiture));
      return;
    }
    const segs = { 7: [[1.3, 1, 0]], 8: [[1.4, .7, 0], [1.1, .3, 0]], 9: [[1.35, 1, 0]], 10: [[1.45, .62, 0], [1.2, .25, 0], [.95, .13, 0]], 11: [[1.4, .85, 0], [1.05, .15, Q]], 12: [[1.55, .34, 0], [1.3, .28, Q], [1.05, .22, 0], [.8, .16, Q]] }[lvl];
    let y = towerSeg(m, fam, 0, 0, .02, 1.5, 1.85, 1.85, v + tier, 0, true, true); // socle commercial
    const nf = fl - 2;
    segs.forEach(([w, k, rt], i) => { y = towerSeg(m, fam, 0, 0, y, Math.max(1, Math.round(nf * k)), w, w, v + tier, rt, false, true); y += .06; });
    if (lvl >= 11) { Cyl(m, 0, y, 0, .015, .08, 2.2, lam('#c9ccd2'), 8); Sph(m, 0, y + 2.22, 0, .05, glowMat('#d33', '#ff3030'), 1, 1, 1, 0); }
    return;
  }
  if (podium) { B(m, 0, .02, 0, 1.85, FH * 1.15, 1.85, facMat('vitrine'), roofMat('gravier'), ou); B(m, 0, .02 + FH * 1.15, 0, 1.85, FH * .85, 1.85, facMat(tier >= 2 ? 'bureau' : 'beton'), roofMat(tier >= 2 ? 'vert' : 'gravier'), ou); }
  const y0 = .02 + pod * FH, H = h - pod * FH;
  if (lvl === 6) {
    const wall = facMat(tier >= 1 ? 'blanc' : 'pBeton');
    B(m, 0, .02, -.1, 1.65, h, 1.15, wall, roofMat('gravier'), ou);
    for (let f = 1; f < fl; f++) { B(m, 0, .02 + f * FH - .025, .5, 1.6, .025, .14, M.white()); B(m, 0, .02 + f * FH, .565, 1.6, .07, .008, phong('#a9cfe6', { opacity: .45, transparent: true })); }
    parapet(m, 1.65, 1.15, h + .02, M.conc()); roofKit(m, 0, h + .02, -.1, 1.55, 1.05, r, true);
    B(m, 0, .025, .8, 1.6, .005, .3, patMat('parking')); parked(m, -.5, .8, 0, pick2r(r, COLS.voiture)); parked(m, .4, .8, Math.PI, pick2r(r, COLS.voiture));
    return;
  }
  if (lvl === 7) {
    const wall = facMat(pal(tier >= 2 ? ['pBureau', 'pTour3'] : ['pBrique', 'pBeton', 'pBrique2']));
    B(m, 0, y0, 0, 1.3, H, 1.3, wall, roofMat(tier >= 2 ? 'vert' : 'gravier'), ou);
    parapet(m, 1.3, 1.3, y0 + H, M.conc());
    if (tier < 2) tank(m, .3, y0 + H, .3); else { tree3(m, .35, .35, .5); B(m, 0, y0 + H, 0, .5, .02, .5, M.wood()); }
    B(m, -.3, y0 + H, -.3, .3, .22, .3, M.conc()); return;
  }
  if (lvl === 8) {
    const wall = facMat(pal(tier >= 2 ? ['pVerre', 'pBureau'] : ['pTour3', 'pBeton']));
    const h1 = H * .7;
    B(m, 0, y0, 0, 1.4, h1, 1.25, wall, roofMat('gravier'), ou);
    B(m, 0, y0 + h1, 0, 1.1, H - h1, .95, wall, roofMat('gravier'), ou);
    parapet(m, 1.1, .95, y0 + H, M.conc()); roofKit(m, 0, y0 + H, 0, 1.0, .85, r, true);
    return;
  }
  if (lvl === 9) {
    const wall = facMat(pal(['pTour1', 'pVerre', 'pTour2']));
    B(m, 0, y0, 0, 1.35, H, 1.35, wall, roofMat('gravier'), ou);
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) B(m, a * .66, y0, b * .66, .08, H + .1, .08, lam('#d6d1c4'));
    B(m, 0, y0 + H, 0, 1.2, .2, 1.2, lam('#d6d1c4'), roofMat('gravier'));
    if (tier >= 2) { B(m, 0, y0 + H + .2, 0, .8, .03, .8, M.dark(), roofMat('helipad')); }
    return;
  }
  if (lvl === 10) {
    const wall = facMat(pal(['pTour2', 'pTour3', 'verre3']));
    const a = H * .62, b = H * .25, c = H - a - b;
    B(m, 0, y0, 0, 1.45, a, 1.45, wall, roofMat('gravier'), ou);
    B(m, 0, y0 + a, 0, 1.2, b, 1.2, wall, roofMat('gravier'), ou);
    B(m, 0, y0 + a + b, 0, .95, c, .95, wall, roofMat(tier >= 2 ? 'helipad' : 'gravier'), ou);
    B(m, 0, y0 + a - .03, 0, 1.5, .05, 1.5, M.conc()); B(m, 0, y0 + a + b - .03, 0, 1.25, .05, 1.25, M.conc());
    if (tier < 2) roofKit(m, 0, y0 + H, 0, .85, .85, r, true); return;
  }
  if (lvl === 11) {
    const wall = facMat(pal(['pVerre', 'pTour1', 'verre4']));
    Cyl(m, 0, y0, 0, .72, .76, H * .85, wall, 8);
    Cyl(m, 0, y0 + H * .85, 0, .58, .72, H * .1, wall, 8);
    Cyl(m, 0, y0 + H * .95, 0, .4, .58, H * .05, M.conc(), 8);
    Cyl(m, 0, y0 + H, 0, .02, .05, 1.2, M.metal(), 6); Sph(m, 0, y0 + H + 1.22, 0, .04, glowMat('#d33', '#ff3030'), 1, 1, 1, 0);
    return;
  }
  // niveau 12 : très grande tour à étages décalés
  const wall = facMat(pal(['pTour2', 'pTour1', 'pVerre'])), segs = [[1.55, .34], [1.3, .28], [1.05, .22], [.8, .16]];
  let y = y0;
  segs.forEach(([s, k], i) => { const hh = H * k; B(m, 0, y, 0, s, hh, s, wall, roofMat('gravier'), ou, i % 2 ? Math.PI / 4 : 0); B(m, 0, y + hh - .02, 0, s + .06, .05, s + .06, M.conc(), null, 0, i % 2 ? Math.PI / 4 : 0); y += hh; });
  Cyl(m, 0, y, 0, .015, .08, 2.6, lam('#c9ccd2'), 8); Sph(m, 0, y + 2.62, 0, .05, glowMat('#d33', '#ff3030'), 1, 1, 1, 0);
}

/* ================= Chantier ================= */
function mSite(m, w, d, hf) {
  B(m, 0, 0, 0, w - .04, .025, d - .04, M.conc2(), patMat('dirt'));
  const ch = Math.max(.3, hf * .35);
  // le bâtiment qui monte (grandit avec l'avancement) et la grue qui tourne
  const bm = new Mdl(); B(bm, 0, 0, 0, w * .55, ch, d * .55, lam('#b9b6ae'), lam('#9d9a93')); B(bm, 0, 0, 0, w * .6, ch + .12, d * .6, scaffoldMat());
  const bgp = bm.group(); bgp.position.y = .02; bgp.userData.grow = 1; m.moving.push(bgp);
  const mh = ch + 1.1, mx = -w / 2 + .3, mz = -d / 2 + .3, yl = lam('#f2b632');
  B(m, mx, .02, mz, .07, mh, .07, yl); B(m, mx, .02, mz, .22, .08, .22, M.conc2());
  const jm = new Mdl(); B(jm, .45, 0, 0, 1.3, .05, .05, yl); B(jm, -.3, 0, 0, .3, .1, .1, M.conc2()); B(jm, .1, -.1, 0, .1, .1, .1, lam('#e8e8e8'));
  B(jm, .9, -.45, 0, .01, .45, .01, M.dark()); B(jm, .9, -.52, 0, .08, .06, .08, M.wood()); Cyl(jm, 0, 0, 0, .012, .012, .2, yl, 4);
  const jg = jm.group(); jg.position.set(mx, mh, mz); jg.userData.jib = 1; m.moving.push(jg); m.h = Math.max(m.h, mh + .1);
  const t = stripeTex('#ffffff', '#d8352e'), bar = texMat('bar', t);
  B(m, 0, .02, d / 2 - .06, w - .2, .06, .02, bar); B(m, w / 2 - .06, .02, 0, .02, .06, d - .2, bar);
  for (let i = 0; i < 3; i++) B(m, w / 2 - .3 - i * .15, .02, d / 2 - .25, .12, .06, .12, lam(i % 2 ? '#b5543a' : '#c9a36a'));
}

/* ruines après un coup dur : murs noircis ou cassés, gravats, ruban de sécurité */
function mRuin(m, w, d, k, sz, r) {
  B(m, 0, 0, 0, w - .04, .025, d - .04, M.conc2(), patMat('dirt'));
  const burnt = k === 'feu', wl = lam(burnt ? '#3d3836' : '#b9b2a6'), wl2 = lam(burnt ? '#2a2624' : '#9d968a'), rub = lam(burnt ? '#4a4542' : '#a59e92');
  const W2 = w * .62, D2 = d * .62, h = .25 + sz * .28;
  B(m, -W2 / 2 + .04, .02, 0, .08, h, D2, wl, wl2); B(m, 0, .02, -D2 / 2 + .04, W2, h * .8, .08, wl, wl2);
  B(m, W2 / 2 - .04, .02, -D2 / 4, .08, h * .45, D2 / 2, wl, wl2); B(m, -W2 / 4, .02, D2 / 2 - .04, W2 / 2, h * .35, .08, wl, wl2);
  for (let i = 0; i < 9; i++) Sph(m, (r() - .5) * W2, .03, (r() - .5) * D2, .08 + r() * .1, rub, 1.3, .55, 1.1, 0);
  for (let i = 0; i < 3; i++) m.put(new THREE.BoxGeometry(W2 * .7, .04, .05), M.wood(), (r() - .5) * W2 * .5, .1 + r() * .1, (r() - .5) * D2 * .5, r() * 3, 0, (r() - .5) * .8);
  if (!burnt) m.put(new THREE.PlaneGeometry(W2 * .5, D2 * .4), lam('#2f6db3', { side: THREE.DoubleSide }), W2 * .1, .09, D2 * .1, .3, -Math.PI / 2 + .25);
  const bar = texMat('bar', stripeTex('#ffffff', '#d8352e'));
  B(m, 0, .02, d / 2 - .08, w - .2, .05, .015, bar); B(m, 0, .02, -d / 2 + .08, w - .2, .05, .015, bar); B(m, w / 2 - .08, .02, 0, .015, .05, d - .2, bar); B(m, -w / 2 + .08, .02, 0, .015, .05, d - .2, bar);
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) Cone(m, x * (w / 2 - .1), .02, z * (d / 2 - .1), .045, .13, lam('#ff7a1f'), 8);
  m.h = Math.max(m.h, h + .1);
}
/* avion (vers +x) : utilisé à l'aéroport */
function mPlane(m, s, col) {
  const wh = lam('#f4f6fa'), cc = lam(col || '#2f86e8'), gl = lam('#2b3d5c');
  m.put(new THREE.CylinderGeometry(.16 * s, .1 * s, 2 * s, 10), wh, 0, .2 * s, 0, 0, 0, Math.PI / 2);
  Sph(m, s, .2 * s, 0, .16 * s, wh, 1.3, 1, 1); Sph(m, .82 * s, .28 * s, 0, .1 * s, gl, 1.2, .6, 1.1);
  B(m, .1 * s, .14 * s, 0, .45 * s, .04 * s, 2.6 * s, cc); B(m, -.92 * s, .25 * s, 0, .3 * s, .5 * s, .04 * s, cc); B(m, -.92 * s, .23 * s, 0, .26 * s, .03 * s, .8 * s, cc);
  for (const z of [-.55, .55]) m.put(new THREE.CylinderGeometry(.07 * s, .07 * s, .3 * s, 10), M.dark(), .15 * s, .08 * s, z * s, 0, 0, Math.PI / 2);
  for (const [x, z] of [[.75, 0], [0, -.25], [0, .25]]) Cyl(m, x * s, 0, z * s, .015 * s, .015 * s, .1 * s, M.dark(), 5);
}

/* ================= Autres bâtiments ================= */
const MOD = {
  mairie(m) {
    B(m, 0, 0, 0, 2.96, .025, 2.96, M.conc2(), patMat('pave'));
    if (ASSET.ok && putAsset(m, 'mairie', 0, .02, -.6, 0, 2)) { // hôtel de ville modélisé dans Blender
      m.put(new THREE.CircleGeometry(.074, 24), lam('#c9a54a'), 0, 1.375, .219); m.put(new THREE.CircleGeometry(.062, 24), lam('#f4f1e8'), 0, 1.375, .221); // horloge du fronton
      B(m, 0, 1.375, .223, .006, .05, .003, M.dark()); B(m, .015, 1.372, .224, .034, .005, .003, M.dark());
      Cyl(m, 0, 2.49, -.7, .008, .008, .45, M.dark(), 4); m.put(new THREE.PlaneGeometry(.3, .2), texMat('flag', flagTex(), { side: THREE.DoubleSide }), .155, 2.84, -.7);
      sign(m, 'HÔTEL DE VILLE', '#1e4fa0', 0, .5, .405, .56, 0, '#f2d27a');
      for (const x of [-1.15, 1.15]) { tree3(m, x, 1.05, 1.2); bench(m, x * .7, 1.2, 0); }
      m.put(new THREE.CylinderGeometry(.32, .34, .08, 24), lam('#d8d2c3'), 0, .06, 1.05); m.put(new THREE.CircleGeometry(.28, 24), waterMat(), 0, .105, 1.05, 0, -Math.PI / 2);
      Cyl(m, 0, .1, 1.05, .04, .06, .18, lam('#d8d2c3'), 10);
      for (const x of [-1.35, 1.35]) lampPost(m, x, .6);
      return;
    }
    const st = facMat('pierre'), h = 3 * FH;
    B(m, 0, .02, -.45, 2.5, h, 1.3, st, M.conc());
    Frustum(m, 0, .02 + h, -.45, 2.5, 1.3, .38, .72, roofMat('ardoiseB'));
    B(m, 0, .02, .05, .8, h + FH, .8, st, M.conc());
    Frustum(m, 0, .02 + h + FH, .05, .8, .8, .3, .7, roofMat('ardoiseB'));
    B(m, 0, .32 + h + FH, .05, .3, .3, .3, lam('#e4dccb')); Sph(m, 0, .62 + h + FH, .05, .17, lam('#c9a54a'), 1, .9, 1);
    Cyl(m, 0, .74 + h + FH, .05, .01, .01, .55, M.dark(), 4); m.put(new THREE.PlaneGeometry(.34, .22), texMat('flag', flagTex(), { side: THREE.DoubleSide }), .17, 1.15 + h + FH, .05);
    m.put(new THREE.CircleGeometry(.12, 20), lam('#f4f1e8'), 0, h + FH * .55, .452); m.put(new THREE.CircleGeometry(.1, 20), lam('#2b2b2b'), 0, h + FH * .55, .454);
    for (let i = 0; i < 4; i++) Cyl(m, -.27 + i * .18, .02, .5, .035, .04, h * .8, lam('#efe8da'), 10);
    B(m, 0, .02 + h * .8, .5, .72, .08, .16, lam('#e6dfd0')); B(m, 0, .02, .55, .9, .05, .3, lam('#ddd6c7'));
    sign(m, 'HÔTEL DE VILLE', '#1e4fa0', 0, .02 + h * .8 + .04, .585, .6, 0, '#f2d27a');
    for (const x of [-1.15, 1.15]) { tree3(m, x, 1.05, 1.2); bench(m, x * .7, 1.2, 0); }
    m.put(new THREE.CylinderGeometry(.32, .34, .08, 24), lam('#d8d2c3'), 0, .06, 1.05); m.put(new THREE.CircleGeometry(.28, 24), waterMat(), 0, .105, 1.05, 0, -Math.PI / 2);
    Cyl(m, 0, .1, 1.05, .04, .06, .18, lam('#d8d2c3'), 10);
    for (const x of [-1.35, 1.35]) lampPost(m, x, .6);
  },
  entrepot(m) {
    lot(m, 2, 2, 'asph'); const met = facMat('metal', '#a9b4bd');
    if (ASSET.ok && putAsset(m, 'depot', 0, .02, 0, 0, 0, null, { cladi: '#a9b4bd', rdoor: '#7d8790' })) { // entrepôt modélisé dans Blender
      sign(m, 'ENTREPÔT', '#2c5b8a', 0, .52, .356, .48, 0);
      for (let i = 0; i < 3; i++) B(m, .75, .02 + i * .07, .7 - (i % 2) * .05, .2, .06, .16, M.wood());
      B(m, -.6, .02, .72, .45, .2, .2, lam('#f2f2f2')); B(m, -.3, .02, .72, .14, .16, .19, lam('#2f6db3'));
      return;
    }
    B(m, 0, .02, -.25, 1.75, .55, 1.2, met, roofMat('tole'));
    Gable(m, 0, .57, -.25, 1.75, 1.2, .14, roofMat('tole'), met, 0, .03);
    for (let i = 0; i < 3; i++) { B(m, -.55 + i * .55, .05, .355, .36, .34, .02, lam('#7d8790')); B(m, -.55 + i * .55, .02, .4, .44, .05, .1, M.conc2()); }
    sign(m, 'ENTREPÔT', '#2c5b8a', 0, .5, .36, .7, 0);
    for (let i = 0; i < 3; i++) { B(m, .75, .02 + i * .07, .7 - (i % 2) * .05, .2, .06, .16, M.wood()); }
    B(m, -.6, .02, .72, .45, .2, .2, lam('#f2f2f2')); B(m, -.3, .02, .72, .14, .16, .19, lam('#2f6db3'));
  },
  panneau(m) {
    B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('lawn'));
    Cyl(m, 0, .02, 0, .025, .03, .55, M.wood(), 8);
    [['#e86a3a', .45, .3], ['#3a8be0', .36, -.5], ['#4fae4a', .27, 1.3]].forEach(([c, y, a]) => { const g = new THREE.BoxGeometry(.34, .07, .02); g.translate(.17, 0, 0); m.put(g, lam(c), 0, y, 0, a); });
    Sph(m, 0, .66, 0, .1, phong('#3a8be0'), 1, 1, 1, 2); Sph(m, .03, .68, .05, .06, lam('#4fae4a'), 1, .6, 1, 1);
    flowers(m, .3, .3, .25, .2, rng(4));
  },
  usine(m, o) { // grande usine : atelier à toit en sheds, bureaux, silos, cheminée en béton, quais de chargement
    lot(m, 2, 2, 'asph');
    if (ASSET.ok && putAsset(m, 'usineB', 0, .02, 0, 0, (o && o.v) || 0, null, { cladi: '#8f9ba5', rdoor: '#d9a23a', band: '#2b3440' })) { // grande usine modélisée dans Blender
      const hx = -.3, zf = .24;
      semi(m, hx - .42, zf + .36, '#c8352e'); semi(m, hx + .14, zf + .38, '#2f6db3');
      for (let i = 0; i < 5; i++) B(m, hx - .64 + i * .32, .026, zf + .64, .008, .002, .3, lam('#f2c230'));
      sign(m, 'USINE', '#2b3440', hx, .4, zf + .014, .42, 0, '#ffd34d');
      chimney(m, -.78, -.82, 1.55, .085);
      B(m, -.86, .02, .62, .2, .12, .16, lam('#9aa3ab'), M.dark()); for (let i = 0; i < 3; i++) Cyl(m, -.92 + i * .06, .14, .62, .012, .012, .07, lam('#e8e2d4'), 6);
      for (let i = 0; i < 3; i++) for (let k = 0; k < 2 - (i % 2); k++) B(m, .3 + i * .11, .02 + k * .05, .84, .09, .045, .09, lam(k ? '#c9a36a' : '#8a5f3c'));
      B(m, .8, .02, .86, .3, .14, .12, lam('#3f8f4a'), lam('#367a40'));
      return;
    }
    const wall = facMat('metal', '#8f9ba5'), hx = -.3, hz = -.3, hw = 1.24, hd = 1.08, hh = .42, zf = hz + hd / 2;
    B(m, hx, .02, hz, hw + .012, .09, hd + .012, M.conc2()); // soubassement en béton
    B(m, hx, .02, hz, hw, hh, hd, wall, M.conc());
    for (const zz of [hz - hd / 2 - .004, zf + .004]) B(m, hx, .27, zz, hw * .92, .07, .006, M.glass()); // bandeaux vitrés
    B(m, hx - hw / 2 - .004, .27, hz, .006, .07, hd * .9, M.glass()); B(m, hx + hw / 2 + .004, .27, hz - .2, .006, .07, hd * .5, M.glass());
    B(m, hx, .02 + hh, hz, hw + .03, .025, hd + .03, M.dark()); // acrotère
    Sawtooth(m, hx, .045 + hh, hz, hw, hd, 4, .17, roofMat('tole'), wall);
    // quais de chargement en façade
    B(m, hx, .02, zf + .05, hw * .78, .05, .1, M.conc2());
    for (const [i, dx] of [-.42, -.14, .14].entries()) dockDoor(m, hx + dx, .07, zf, .2, .22, ['#d9a23a', '#d9a23a', '#3a6fb0'][i]);
    semi(m, hx - .42, zf + .34, '#c8352e'); semi(m, hx + .14, zf + .36, '#2f6db3');
    for (let i = 0; i < 5; i++) B(m, hx - .64 + i * .32, .026, zf + .62, .008, .002, .3, lam('#f2c230')); // marquages au sol
    sign(m, 'USINE', '#2b3440', hx, .37, zf + .012, .42, 0, '#ffd34d');
    // bureaux sur deux étages, entrée avec auvent
    const ox = .62, oz = .38, ow = .58, od = .46, oh = 2 * FH;
    B(m, ox, .02, oz, ow, oh, od, facMat('pBeton'), roofMat('gravier'));
    B(m, ox, .02 + oh - .01, oz, ow + .04, .03, od + .04, M.conc()); for (const [dx, dz, ww, dd] of [[0, -od / 2 + .015, ow, .03], [0, od / 2 - .015, ow, .03], [-ow / 2 + .015, 0, .03, od], [ow / 2 - .015, 0, .03, od]]) B(m, ox + dx, .04 + oh, oz + dz, ww, .05, dd, M.conc());
    B(m, ox - .1, .02 + FH * .62, oz + od / 2 + .07, .3, .02, .14, M.dark()); for (const s of [-1, 1]) Cyl(m, ox - .1 + s * .13, .02, oz + od / 2 + .13, .008, .008, FH * .62, M.metal(), 6);
    acUnit(m, ox + .12, .04 + oh, oz - .05, rng(7)); acUnit(m, ox - .1, .04 + oh, oz + .08, rng(8));
    // silos reliés à l'atelier par un convoyeur et des tuyaux
    const sm = lam('#b9bdc2', { roughness: .45, metalness: .35 });
    silo(m, .5, -.72, .13, .78, sm); silo(m, .8, -.72, .13, .78, sm); silo(m, .65, -.42, .11, .62, sm);
    pipe(m, .5, .9, -.72, hx + hw / 2 - .05, .6, -.5, .022, lam('#7d848b'));
    B(m, .5 + .0, .02, -.52, .04, .88, .04, M.dark());
    pipe(m, hx + hw / 2, .3, -.62, .52, .3, -.62, .02, lam('#d0a030')); pipe(m, hx + hw / 2, .24, -.66, .78, .24, -.66, .016, lam('#5a7f9a'));
    // cheminée et poste électrique
    chimney(m, -.78, -.82, 1.55, .085);
    B(m, -.86, .02, .62, .2, .12, .16, lam('#9aa3ab'), M.dark()); for (let i = 0; i < 3; i++) Cyl(m, -.92 + i * .06, .14, .62, .012, .012, .07, lam('#e8e2d4'), 6);
    // palettes et conteneur dans la cour
    for (let i = 0; i < 3; i++) for (let k = 0; k < 2 - (i % 2); k++) B(m, .3 + i * .11, .02 + k * .05, .82, .09, .045, .09, lam(k ? '#c9a36a' : '#8a5f3c'));
    B(m, .78, .02, .86, .34, .14, .12, lam('#3f8f4a'), lam('#367a40'));
  },
  marche(m) {
    lot(m, 2, 2, 'pave'); const col = lam('#3f6e55');
    for (const x of [-.8, 0, .8]) for (const z of [-.75, .75]) Cyl(m, x, .02, z, .025, .025, .5, col, 8);
    B(m, 0, .5, 0, 1.75, .05, 1.65, col);
    Gable(m, 0, .55, 0, 1.8, 1.7, .32, phong('#bcd9e8', { transparent: true, opacity: .55, side: THREE.DoubleSide }), null, 0, .04);
    const aw = [['#d8352e', '#fff'], ['#2f6db3', '#fff'], ['#3f8f4a', '#fff'], ['#e0a43a', '#fff']];
    for (let i = 0; i < 6; i++) { const x = -.55 + (i % 3) * .55, z = i < 3 ? -.35 : .35, c = aw[i % 4]; B(m, x, .02, z, .4, .18, .25, M.wood()); B(m, x, .3, z, .44, .015, .3, texMat('aw' + c[0], stripeTex(c[0], c[1]))); for (let k = 0; k < 3; k++) B(m, x - .12 + k * .12, .2, z, .09, .04, .09, lam(['#e84a3a', '#ffcf3a', '#5dbb4a', '#f08a2a'][(i + k) % 4])); }
    sign(m, 'MARCHÉ', '#3f6e55', 0, .62, .86, .6, 0);
  },
  gare(m) {
    B(m, 0, 0, 0, 2.96, .025, 1.96, M.conc2(), patMat('asph'));
    const cc = ['#c8352e', '#2f6db3', '#e0a43a', '#3f8f4a', '#7a2135', '#e8e3d6', '#ff7a3a'], r = rng(5);
    const ct = (x, y, z, c) => B(m, x, y, z, .62, .25, .25, facMat('metal', c), lam(shade(c, .9)));
    for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const n = 1 + Math.floor(r() * 3); for (let k = 0; k < n; k++) ct(-.95 + i * .68, .02 + k * .25, -.55 + j * .3, pick2r(r, cc)); }
    const yl = lam('#f2b632');
    for (const x of [-1.35, 1.35]) for (const z of [-.75, .55]) B(m, x, .02, z, .08, 1.05, .08, yl);
    B(m, 0, 1.05, -.75, 2.8, .1, .1, yl); B(m, 0, 1.05, .55, 2.8, .1, .1, yl); B(m, .4, .95, -.1, .3, .12, 1.4, yl); B(m, .4, .5, -.1, .01, .45, .01, M.dark());
    B(m, 1.05, .02, .65, .6, .32, .5, facMat('beton'), roofMat('gravier')); sign(m, 'PORT', '#1f3a6b', 1.05, .25, .905, .45, 0);
  },
  centrale(m) {
    lot(m, 2, 2, 'gravel');
    const pts = []; for (let i = 0; i <= 10; i++) { const t = i / 10, y = t * 1.3; pts.push([.42 * Math.sqrt(1 + Math.pow((t - .7) / .38, 2)) * .62, y]); }
    Lathe(m, -.35, .02, -.35, pts, lam('#dcdad3'), 24); m.put(new THREE.CircleGeometry(.28, 20), M.dark(), -.35, 1.3, -.35, 0, -Math.PI / 2);
    m.smoke.push([-.35, 1.4, -.35, 'steam']);
    B(m, .45, .02, .35, .9, .45, .8, facMat('beton'), roofMat('gravier'));
    Cyl(m, .7, .02, -.55, .06, .08, 1.1, lam('#c9c6be'), 10); m.smoke.push([.7, 1.15, -.55, 'smoke']);
    for (let i = 0; i < 3; i++) B(m, -.6 + i * .3, .02, .7, .2, .3, .2, M.metal());
    sign(m, 'CENTRALE', '#2b2f36', .45, .32, .755, .5, 0, '#ffd34d');
  },
  chateau(m) {
    lot(m, 2, 2, 'lawn');
    Lathe(m, 0, .02, 0, [[.18, 0], [.14, .2], [.12, 1.1], [.2, 1.25], [.55, 1.55], [.58, 1.75], [.5, 1.82], [0, 1.85]], lam('#e9e5dc'), 28);
    B(m, .55, .02, .6, .45, .3, .35, facMat('enduit', '#e9e5dc'), roofMat('tuiles'));
    for (const z of [-.9, .9]) B(m, 0, .02, z, 1.8, .12, .015, M.dark()); for (const x of [-.9, .9]) B(m, x, .02, 0, .015, .12, 1.8, M.dark());
    tree3(m, -.6, .6, .9); tree3(m, .65, -.6, .8, 'clair');
  },
  dechets(m) {
    lot(m, 2, 2, 'asph');
    for (const z of [-.92, .92]) B(m, 0, .02, z, 1.85, .18, .02, lam('#6f7a72')); for (const x of [-.92, .92]) B(m, x, .02, 0, .02, .18, 1.85, lam('#6f7a72'));
    B(m, -.45, .02, -.45, .75, .4, .65, facMat('metal', '#7fa08a'), roofMat('tole'));
    const sc = ['#3f8f4a', '#e0a43a', '#2f6db3', '#8a8f96'];
    for (let i = 0; i < 4; i++) { B(m, .5, .02, -.6 + i * .35, .55, .16, .26, lam(sc[i])); B(m, .5, .18, -.6 + i * .35, .5, .02, .22, M.dark()); }
    Sph(m, -.4, .02, .45, .3, lam('#7e6b55'), 1.3, .45, 1, 1); Sph(m, .05, .02, .55, .2, lam('#6d6f72'), 1.2, .5, 1, 1);
    B(m, -.55, .02, .8, .45, .2, .18, lam('#3f8f4a')); sign(m, 'DÉCHETTERIE', '#3f8f4a', -.45, .32, -.115, .55, 0);
  },
  solaire(m) {
    B(m, 0, 0, 0, 2.96, .025, 2.96, M.conc2(), patMat('gravel'));
    const pm = roofMat('solaire');
    for (let j = 0; j < 5; j++) for (let i = 0; i < 2; i++) { const x = -.7 + i * 1.25, z = -1.15 + j * .5; B(m, x, .02, z, .02, .12, .02, M.metal()); const g = new THREE.BoxGeometry(1.1, .02, .34); m.put(g, pm, x, .16, z, 0, -.45, 0); }
    B(m, 1.2, .02, 1.25, .35, .25, .3, facMat('beton'), roofMat('gravier'));
  },
  epuration(m, o) {
    B(m, 0, 0, 0, 2.96, .025, 1.96, M.conc2(), patMat('lawn'));
    for (const x of [-.75, .55]) { m.put(new THREE.CylinderGeometry(.6, .6, .18, 28, 1, true), lam('#c9c6be', { side: THREE.DoubleSide }), x, .11, -.2); m.put(new THREE.CircleGeometry(.58, 28), phong('#4d8f8a', { shininess: 90 }), x, .16, -.2, 0, -Math.PI / 2); B(m, x, .2, -.2, 1.2, .04, .05, M.metal()); }
    B(m, .95, .02, .6, .9, .35, .55, facMat('blanc'), roofMat('gravier')); sign(m, 'EAUX', '#2f6db3', .95, .27, .88, .4, 0);
  },
  tri(m) {
    B(m, 0, 0, 0, 2.96, .025, 1.96, M.conc2(), patMat('asph'));
    const met = facMat('metal', '#8fa6b8');
    B(m, -.3, .02, -.3, 2, .5, 1.1, met, roofMat('tole')); Gable(m, -.3, .52, -.3, 2, 1.1, .12, roofMat('tole'), met, 0, .03);
    const bc = ['#3f8f4a', '#f2b632', '#2f6db3', '#c8352e'];
    for (let i = 0; i < 4; i++) B(m, -.9 + i * .4, .02, .55, .3, .22, .3, lam(bc[i]));
    B(m, 1.05, .02, .5, .4, .3, .02, M.dark()); B(m, 1.05, .32, .2, .4, .03, .65, M.dark());
    for (let i = 0; i < 4; i++) B(m, 1.1, .02 + (i % 2) * .14, -.1 - (i >> 1) * .2, .18, .14, .16, lam(['#6c8a5a', '#a6a39a'][i % 2]));
    sign(m, 'RECYCLAGE', '#3f8f4a', -.3, .4, .255, .7, 0);
  },
  pompiers(m) {
    lot(m, 2, 2, 'asph'); const br = facMat('brique');
    if (ASSET.ok && putAsset(m, 'firest', 0, .02, 0, 0, 0, null, { rdoor: '#b8322c' })) { // caserne modélisée dans Blender
      sign(m, 'POMPIERS', '#b8322c', -.1, .46, .373, .5, 0);
      B(m, -.1, .02, .75, .7, .2, .24, lam('#c8352e')); B(m, -.1, .22, .75, .6, .03, .1, M.metal());
      return;
    }
    B(m, -.1, .02, -.2, 1.5, 2 * FH + .05, 1.1, br, roofMat('gravier')); parapet(m, 1.5, 1.1, 2 * FH + .07, lam('#e8e2d6'));
    for (let i = 0; i < 3; i++) B(m, -.6 + i * .5, .02, .355, .36, .32, .02, lam('#b8322c'));
    B(m, .78, .02, -.55, .3, 1.15, .3, br, roofMat('gravier'));
    sign(m, 'POMPIERS', '#b8322c', -.1, .45, .356, .7, 0);
    B(m, -.1, .02, .75, .7, .2, .24, lam('#c8352e')); B(m, -.1, .22, .75, .6, .03, .1, M.metal());
  },
  police(m) {
    lot(m, 2, 2, 'asph'); const wl = facMat('blanc');
    if (ASSET.ok && putAsset(m, 'police', 0, .02, 0, 0, 0, null, { band: '#1f3a8a', offw: '#f1f1ee' })) { // commissariat modélisé dans Blender
      sign(m, 'POLICE', '#1f3a8a', -.095, .375, .362, .4, 0);
      parked(m, -.5, .75, 0, '#f2f2f2'); parked(m, .4, .75, 0, '#1f3a8a');
      return;
    }
    B(m, -.1, .02, -.2, 1.55, 2 * FH + .05, 1.1, wl, roofMat('gravier')); B(m, -.1, .02 + FH * 1.05, .355, 1.55, .08, .02, lam('#1f3a8a'));
    parapet(m, 1.55, 1.1, 2 * FH + .07, M.conc()); sign(m, 'POLICE', '#1f3a8a', -.1, .58, .356, .6, 0);
    parked(m, -.45, .75, 0, '#f2f2f2'); parked(m, .35, .75, 0, '#1f3a8a');
    Cyl(m, .8, .02, .55, .01, .01, .6, M.dark(), 4);
  },
  clinique(m) {
    lot(m, 2, 2, 'pave'); const wl = facMat('blanc');
    if (ASSET.ok && putAsset(m, 'clinic', 0, .02, 0, 0, 0, null, { band: '#2fa84f', offw: '#f4f5f2' })) { // clinique modélisée dans Blender
      B(m, -.2, 1.02, -.05, .8, .05, .8, M.dark(), roofMat('helipad'));
      const cr = glowMat('#2fa84f', '#5cff7a'); B(m, .55, .7, .462, .12, .04, .01, cr); B(m, .55, .66, .462, .04, .12, .01, cr);
      sign(m, 'CLINIQUE', '#2fa84f', 0, .345, .818, .5, 0);
      B(m, -.62, .02, .78, .42, .19, .19, lam('#f2f2f2')); B(m, -.62, .12, .875, .42, .03, .005, lam('#d8352e'));
      tree3(m, .75, .75, .9);
      return;
    }
    B(m, 0, .02, -.15, 1.6, 3 * FH, 1.2, wl, roofMat('gravier'));
    B(m, 0, .02 + 3 * FH, -.15, .8, .03, .8, M.dark(), roofMat('helipad'));
    const cr = glowMat('#2fa84f', '#5cff7a'); B(m, .55, .7, .455, .12, .04, .01, cr); B(m, .55, .66, .455, .04, .12, .01, cr);
    sign(m, 'CLINIQUE', '#2fa84f', -.2, .72, .456, .55, 0);
    B(m, -.4, .02, .72, .42, .19, .19, lam('#f2f2f2')); B(m, -.4, .12, .815, .42, .03, .005, lam('#d8352e'));
    tree3(m, .75, .75, .9);
  },
  banc(m, o) { B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('lawn')); bench(m, -.1, .15, 0); lampPost(m, .3, -.25); flowers(m, -.2, -.25, .35, .2, rng(o.v + 2)); },
  bosquet(m, o) { B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('lawn')); const r = rng(o.v + 9); tree3(m, -.18, -.15, 1.1); tree3(m, .2, .15, .9, 'clair'); tree3(m, .2, -.25, .8, 'pin'); bush(m, -.25, .3, 1); bush(m, .35, .35, .8); },
  fontaine(m) { B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('pave')); m.put(new THREE.CylinderGeometry(.36, .38, .08, 28), lam('#d8d2c3'), 0, .06, 0); m.put(new THREE.CircleGeometry(.32, 28), waterMat(), 0, .105, 0, 0, -Math.PI / 2); Cyl(m, 0, .1, 0, .04, .06, .2, lam('#d8d2c3'), 10); Cyl(m, 0, .3, 0, .12, .05, .04, lam('#d8d2c3'), 14); m.put(new THREE.ConeGeometry(.05, .22, 8, 1, true), phong('#dff3ff', { transparent: true, opacity: .55 }), 0, .45, 0); },
  jardin(m, o) {
    lot(m, 2, 2, 'lawn'); const r = rng(o.v + 5);
    B(m, 0, .026, 0, 1.9, .004, .18, patMat('gravel')); B(m, 0, .026, 0, .18, .004, 1.9, patMat('gravel'));
    for (const [x, z] of [[-.5, -.5], [.5, -.5], [-.5, .5], [.5, .5]]) { flowers(m, x, z, .5, .5, r); }
    for (const [x, z] of [[-.85, -.85], [.85, -.85], [-.85, .85], [.85, .85]]) tree3(m, x, z, 1.1, r() < .5 ? 'clair' : '');
    bench(m, -.25, .15, 0); bench(m, .25, -.15, Math.PI);
  },
  statue(m) { B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('pave')); B(m, 0, .02, 0, .3, .25, .3, lam('#d8d2c3')); const br = lam('#5f8a78'); B(m, 0, .27, 0, .12, .2, .08, br); B(m, 0, .47, 0, .1, .18, .07, br); Sph(m, 0, .7, 0, .05, br); B(m, .08, .6, 0, .03, .15, .03, br, null, 0, 0); B(m, .1, .72, 0, .025, .1, .025, br); for (const [x, z] of [[-.35, -.35], [.35, .35]]) bush(m, x, z, 1); },
  kiosque(m) {
    lot(m, 2, 2, 'lawn'); m.put(new THREE.CylinderGeometry(.6, .62, .1, 8), lam('#e6dfd0'), 0, .07, 0);
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; Cyl(m, Math.cos(a) * .52, .12, Math.sin(a) * .52, .02, .02, .38, M.white(), 6); }
    m.put(new THREE.ConeGeometry(.72, .35, 8), lam('#3f7a5a'), 0, .67, 0); Sph(m, 0, .86, 0, .04, lam('#c9a54a'));
    tree3(m, -.8, -.8, 1.1); tree3(m, .8, .8, 1); tree3(m, .85, -.8, .9, 'clair'); bench(m, -.8, .7, 0);
  },
  grandparc(m, o) {
    B(m, 0, 0, 0, 2.96, .025, 2.96, M.conc2(), patMat('lawn')); const r = rng(o.v + 3);
    const pg = new THREE.CircleGeometry(.6, 28); pg.scale(1.3, .8, 1); m.put(pg, waterMat(), -.3, .03, .2, 0, -Math.PI / 2);
    B(m, .5, .026, 0, .16, .004, 2.8, patMat('gravel')); B(m, 0, .026, -.9, 2.8, .004, .16, patMat('gravel'));
    for (let i = 0; i < 12; i++) { const a = r() * 7, d = .9 + r() * .4; tree3(m, Math.cos(a) * d, Math.sin(a) * d, .9 + r() * .4, ['', 'clair', 'pin'][i % 3]); }
    bench(m, .65, .4, Math.PI / 2); bench(m, .65, -.4, Math.PI / 2); lampPost(m, .3, -.7); flowers(m, 1, 1, .4, .3, r);
  },
  granderoue(m) {
    B(m, 0, 0, 0, 2.96, .025, 2.96, M.conc2(), patMat('pave'));
    const st = lam('#e8e8ec'), R = 1.15, cy = R + .35;
    for (const z of [-.25, .25]) { B(m, -.35, .02, z, .06, cy, .06, st, null, 0, 0); B(m, .35, .02, z, .06, cy, .06, st); }
    for (const z of [-.25, .25]) { m.put(new THREE.BoxGeometry(.06, cy * 1.06, .06), st, -.32, cy / 2, z, 0, 0, -.32); m.put(new THREE.BoxGeometry(.06, cy * 1.06, .06), st, .32, cy / 2, z, 0, 0, .32); }
    B(m, 0, .02, 0, 1.2, .12, .8, lam('#c8352e'), lam('#e8e2d6'));
    // la roue tourne : groupe à part
    const wm = new Mdl(), rim = glowMat('#f4f4f8', '#ffd8f0');
    for (const z of [-.2, .2]) { wm.put(new THREE.TorusGeometry(R, .025, 6, 48), rim, 0, 0, z); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; wm.put(new THREE.BoxGeometry(R, .015, .015), st, Math.cos(a) * R / 2, Math.sin(a) * R / 2, z, 0, 0, a); } }
    const cc = ['#e84a5f', '#ffd34d', '#3a8be0', '#4fae4a', '#ff8a3a', '#c55fd6'];
    const wheel = wm.group(); wheel.position.set(0, cy, 0);
    const cabs = new Mdl(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; cabs.put(new THREE.BoxGeometry(.13, .12, .16), lam(cc[i % 6]), Math.cos(a) * R, Math.sin(a) * R - .08, 0); }
    const cg = cabs.group(); wheel.add(cg); wheel.userData.spin = .12;
    m.moving.push(wheel); m.h = Math.max(m.h, cy + R);
    tree3(m, -1.2, 1.1, 1); tree3(m, 1.2, -1.1, 1, 'clair');
  },
  aeroport(m) {
    B(m, 0, 0, 0, 3.96, .025, 2.96, M.conc2(), patMat('asph'));
    B(m, 0, .026, .95, 3.9, .004, .6, lam('#3a3e45')); for (let i = 0; i < 9; i++) B(m, -1.7 + i * .42, .031, .95, .2, .002, .03, M.white());
    for (const z of [.68, 1.22]) B(m, 0, .031, z, 3.8, .002, .015, lam('#f2b632'));
    for (const x of [-1.85, 1.85]) for (let i = 0; i < 4; i++) B(m, x, .031, .78 + i * .11, .04, .002, .06, M.white());
    const gl = facMat('vitrine'), wh = lam('#eef1f5');
    B(m, -1.05, .02, -.8, 1.6, .5, 1.0, gl, wh); B(m, -1.05, .52, -.75, 1.75, .05, 1.15, wh);
    sign(m, 'AÉROPORT', '#2f6db3', -1.05, .38, -.295, .8, 0);
    B(m, .65, .02, -.85, .95, .42, .85, facMat('metal'), roofMat('tole'));
    Cyl(m, 1.6, .02, -1.1, .08, .11, 1.25, lam('#e8e8ec'), 10); Cyl(m, 1.6, 1.27, -1.1, .22, .16, .2, M.glass(), 10); Cyl(m, 1.6, 1.47, -1.1, .24, .24, .04, M.dark(), 10);
    Sph(m, 1.6, 1.55, -1.1, .04, glowMat('#ff3b30', '#ff5a4a'), 1, 1, 1, 0);
    Cyl(m, 1.75, .02, .45, .01, .01, .35, M.metal(), 4); m.put(new THREE.ConeGeometry(.05, .2, 8).rotateZ(Math.PI / 2), lam('#ff7a1f'), 1.84, .35, .45);
    for (let i = 0; i < 3; i++) parked(m, -1.6 + i * .3, .1, Math.PI / 2, ['#f2f2f2', '#2f6db3', '#c8352e'][i]);
    const pm = new Mdl(); mPlane(pm, .55, '#e0403a'); const pg = pm.group(); pg.position.set(.2, .03, .2); pg.userData.airPlane = 1; m.moving.push(pg);
    tree3(m, -1.85, 1.35, .8);
  },
  ecole(m) {
    lot(m, 2, 2, 'pave'); const wl = facMat('enduit', '#f3d9a4');
    if (ASSET.ok && putAsset(m, 'school', 0, .02, 0, 0, 1, null, { render: '#f3d9a4' })) { // école modélisée dans Blender
      sign(m, 'ÉCOLE', '#2f6db3', -.15, .41, .153, .44, 0);
      B(m, .55, .026, .6, .8, .004, .7, patMat('asph')); B(m, .55, .031, .6, .5, .002, .01, M.white());
      Cyl(m, .88, .02, .6, .012, .012, .42, M.dark(), 4); B(m, .86, .4, .6, .01, .12, .16, M.white());
      for (const x of [.28, .5]) { B(m, x, .02, .28, .02, .2, .02, lam('#e84a5f')); B(m, x, .02, .44, .02, .2, .02, lam('#e84a5f')); } B(m, .39, .2, .36, .26, .02, .2, lam('#e84a5f'));
      Cyl(m, -.85, .02, .45, .008, .008, .7, M.metal(), 4); m.put(new THREE.PlaneGeometry(.26, .17), texMat('flag', flagTex(), { side: THREE.DoubleSide }), -.72, .62, .45);
      parked(m, -.5, .7, 0, '#f2b632'); tree3(m, -.7, -.9, 1); tree3(m, .8, -.15, .8, 'clair');
      return;
    }
    B(m, -.15, .02, -.35, 1.5, 2 * FH, .9, wl, M.conc()); Gable(m, -.15, .02 + 2 * FH, -.35, 1.5, .9, .32, roofMat('tuiles'), wl);
    B(m, -.15, .02, .1, .22, .27, .02, M.wood()); sign(m, 'ÉCOLE', '#2f6db3', -.15, .5, .112, .62, 0);
    m.put(new THREE.CircleGeometry(.075, 20), lam('#f4f1e8'), .45, .5, .112); m.put(new THREE.BoxGeometry(.01, .05, .004), M.dark(), .45, .52, .116);
    B(m, .55, .026, .6, .8, .004, .7, patMat('asph')); B(m, .55, .031, .6, .5, .002, .01, M.white());
    Cyl(m, .88, .02, .6, .012, .012, .42, M.dark(), 4); B(m, .86, .4, .6, .01, .12, .16, M.white());
    for (const x of [.28, .5]) { B(m, x, .02, .28, .02, .2, .02, lam('#e84a5f')); B(m, x, .02, .44, .02, .2, .02, lam('#e84a5f')); } B(m, .39, .2, .36, .26, .02, .2, lam('#e84a5f'));
    Cyl(m, -.85, .02, .45, .008, .008, .7, M.metal(), 4); m.put(new THREE.PlaneGeometry(.26, .17), texMat('flag', flagTex(), { side: THREE.DoubleSide }), -.72, .62, .45);
    parked(m, -.5, .7, 0, '#f2b632'); tree3(m, -.85, -.8, 1); tree3(m, .8, -.15, .8, 'clair');
  },
  cinema(m) {
    lot(m, 2, 2, 'pave'); const wl = facMat('beton');
    B(m, 0, .02, -.25, 1.7, 3 * FH, 1.3, wl, roofMat('gravier')); ac(m, -.2, .98, -.4, rng(5));
    B(m, 0, .02, .41, .5, .26, .01, M.glass()); sign(m, 'CINÉMA', '#c8352e', 0, .7, .412, 1.3, 0);
    B(m, 0, .3, .55, 1.3, .07, .3, lam('#2b2b35')); B(m, 0, .292, .55, 1.2, .01, .26, glowMat('#fff3c4', '#ffe28a'));
    B(m, 0, .37, .69, 1.3, .1, .02, glowMat('#ffd34d', '#ffe680'));
    B(m, -.55, .06, .412, .24, .34, .01, glowMat('#3a7ad8', '#7fb8ff')); B(m, .55, .06, .412, .24, .34, .01, glowMat('#e84a5f', '#ff8aa0'));
    B(m, 0, .026, .75, .34, .004, .45, lam('#c8352e'));
    for (const x of [-.25, .25]) { Cyl(m, x, .02, .95, .012, .012, .1, M.metal(), 6); }
    tree3(m, -.82, .82, .9); tree3(m, .82, .82, .9, 'clair');
  },
  musee(m) {
    B(m, 0, 0, 0, 2.96, .025, 1.96, M.conc2(), patMat('pave')); const st = facMat('pierre'), wh = lam('#efe9dc');
    B(m, 0, .02, -.35, 2.4, .8, 1.0, st, lam('#e4dccb'));
    B(m, 0, .02, .3, 2.0, .06, .5, wh); B(m, 0, .02, .5, 2.1, .03, .3, wh);
    for (let i = 0; i < 6; i++) Cyl(m, -.75 + i * .3, .08, .4, .045, .05, .68, lam('#f4f0e6'), 12);
    B(m, 0, .76, .25, 1.9, .1, .4, wh); Gable(m, 0, .86, .25, .4, 1.9, .24, wh, wh, Math.PI / 2);
    sign(m, 'MUSÉE', '#7a5a3a', 0, .81, .452, .6, 0);
    Sph(m, 0, .82, -.35, .42, lam('#7fb0a6'), 1, .85, 1); Cyl(m, 0, 1.15, -.35, .05, .06, .14, wh, 10); Sph(m, 0, 1.31, -.35, .05, lam('#c9a54a'));
    m.put(new THREE.CylinderGeometry(.09, .11, .12, 12), lam('#d8d2c3'), -1.2, .08, .65); Sph(m, -1.2, .22, .65, .07, lam('#9a8f7a'), .8, 1.4, .8);
    tree3(m, 1.2, .65, .9); tree3(m, -1.25, -.75, 1, 'pin'); tree3(m, 1.25, -.75, .9);
  },
  stade(m) {
    B(m, 0, 0, 0, 2.96, .025, 2.96, M.conc2(), patMat('pave'));
    const sc = .86, ring = (geo) => { geo.scale(1, 1, sc); return geo; };
    m.put(ring(new THREE.LatheGeometry([[.98, .05], [1.32, .44], [1.4, .44], [1.4, .02]].map(p => new THREE.Vector2(p[0], p[1])), 40)), lam('#c8352e'), 0, .02, 0);
    m.put(ring(new THREE.CylinderGeometry(1.42, 1.42, .5, 40, 1, true)), lam('#ecebf0', { side: THREE.DoubleSide }), 0, .27, 0);
    m.put(ring(new THREE.TorusGeometry(1.41, .03, 4, 40).rotateX(Math.PI / 2)), lam('#2f6db3'), 0, .52, 0);
    const fld = new THREE.CircleGeometry(.99, 40); fld.rotateX(-Math.PI / 2); fld.scale(1, 1, sc); m.put(fld, lam('#4f9a3a'), 0, .04, 0);
    B(m, 0, .042, 0, 1.2, .003, .74, lam('#5fae48')); for (let i = 0; i < 4; i++) B(m, -.45 + i * .3, .0455, 0, .15, .002, .74, lam('#56a441'));
    B(m, 0, .048, 0, .01, .002, .74, M.white()); m.put(new THREE.RingGeometry(.12, .135, 24).rotateX(-Math.PI / 2), M.white(), 0, .05, 0);
    for (const x of [-.6, .6]) B(m, x, .045, 0, .02, .12, .2, M.white());
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { Cyl(m, a * 1.3, .02, b * 1.3, .022, .03, 1.15, M.metal(), 6); B(m, a * 1.3, 1.17, b * 1.3, .24, .14, .06, glowMat('#e8e8e8', '#fffbe0'), null, 0, Math.atan2(a, b)); }
    B(m, 0, .55, -1.18, .7, .26, .05, M.dark()); B(m, 0, .6, -1.15, .6, .16, .01, glowMat('#2a6a3a', '#5cff8a'));
  },
  tour(m) {
    B(m, 0, 0, 0, 1.96, .025, 1.96, M.conc2(), patMat('pave'));
    const gl = lam('#d9d4c8'), lt = glowMat('#c9c2b0', '#ffe9a8'), H = 4.6;
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const g = new THREE.BoxGeometry(.12, H * .55, .12); m.put(g, gl, a * .5, H * .27, b * .5, 0, -b * .17, a * .17); }
    B(m, 0, H * .52, 0, .7, .12, .7, gl); B(m, 0, H * .52 + .12, 0, .62, .2, .62, facMat('verre4'), gl);
    Cyl(m, 0, H * .52 + .32, 0, .12, .26, H * .3, gl, 8); B(m, 0, H * .52 + .32 + H * .3, 0, .3, .1, .3, lt);
    Cyl(m, 0, H * .52 + .42 + H * .3, 0, .015, .1, 1.4, gl, 8); Sph(m, 0, H * .52 + 1.84 + H * .3, 0, .07, lt, 1, 1, 1, 1);
    for (let i = 0; i < 3; i++) B(m, 0, H * (.12 + i * .13), 0, .95 - i * .17, .04, .95 - i * .17, lt);
    for (const [x, z] of [[-.8, .8], [.8, .8]]) bush(m, x, z, 1.2);
  }
};
for (const s of SHOPS) MOD[s] = (m, o) => mShop(m, o);
function mShop(m, o) {
  const t = o.t, col = BT[t].col, r = rng(o.v + 7);
  const names = { atelier: 'ATELIER', jardinerie: 'JARDINERIE', boulangerie: 'BOULANGERIE', quincaillerie: 'QUINCAILLERIE', meubles: 'MEUBLES', mode: 'MODE', electronique: 'ÉLECTRO' };
  lot(m, 2, 2, 'pave');
  if (t === 'jardinerie') {
    B(m, -.1, .02, -.25, 1.5, .3, 1.1, facMat('vitrine'), M.conc());
    Gable(m, -.1, .32, -.25, 1.5, 1.1, .3, phong('#cfe9f2', { transparent: true, opacity: .5, side: THREE.DoubleSide }), null, 0, .02);
    for (let i = 0; i < 10; i++) bush(m, -.7 + (i % 5) * .3, .48 + (i >> 2) * .0 + (i < 5 ? 0 : .22), .8, lam(['#4f9a3a', '#6ab04a', '#3f7d33'][i % 3]));
    for (let i = 0; i < 5; i++) Sph(m, -.7 + i * .3, .1, .52, .03, lam(['#e84a5f', '#ffd34d', '#c55fd6'][i % 3]), 1, 1, 1, 0);
    sign(m, names[t], col, -.1, .34, .31, .7, 0); return;
  }
  const big = t === 'meubles' || t === 'quincaillerie';
  const tint = mixHex(col, '#ffffff', .62); // chaque boutique a sa couleur : murs teintés, toit coloré
  if (t !== 'atelier' && ASSET.ok && putAsset(m, big ? 'storeB' : 'store', 0, .02, -.2, 0, o.v || 0, null, { shopw: tint, shopc: shade(col, .8), clad: mixHex(col, '#e4e2dc', .78) })) { // magasin modélisé dans Blender
    if (big) sign(m, names[t], col, 0, .535, .495, 1, 0);
    else { B(m, 0, .262, .44, 1.4, .012, .17, texMat('aw' + col, stripeTex(col, '#ffffff')), null, 0, 0); sign(m, names[t], col, 0, .36, .373, .6, 0); }
    if (t === 'boulangerie') for (const x of [-.4, .4]) { Cyl(m, x, .02, .66, .08, .08, .01, M.white(), 10); Cyl(m, x, .03, .66, .01, .01, .1, M.dark(), 4); Cyl(m, x, .13, .66, .1, .1, .015, M.white(), 12); }
    if (!big) { tree3(m, -.82, .8, .8, 'clair'); parked(m, .45, .78, 0, pick2r(r, COLS.voiture)); }
    else { B(m, 0, .025, .8, 1.9, .005, .36, patMat('parking')); parked(m, -.4, .8, 0, pick2r(r, COLS.voiture)); parked(m, .5, .8, Math.PI, pick2r(r, COLS.voiture)); }
    return;
  }
  const wall = facMat(t === 'atelier' ? 'brique2' : t === 'mode' ? 'verre3' : big ? 'metal' : 'enduit', t === 'atelier' || t === 'mode' ? null : big ? mixHex(col, '#c9c6be', .55) : tint);
  const W2 = big ? 1.8 : 1.5, D2 = big ? 1.35 : 1.1, h1 = big ? .55 : FH * 1.1, h2 = big ? 0 : FH;
  B(m, 0, .02, -.2, W2, h1, D2, big ? wall : facMat('vitrine'), big ? roofMat('gravier') : M.conc());
  if (h2) B(m, 0, .02 + h1, -.2, W2, h2, D2, wall, roofMat(t === 'atelier' ? 'tole' : 'gravier'));
  if (t === 'atelier') Gable(m, 0, .02 + h1 + h2, -.2, W2, D2, .22, roofMat('tuiles'), wall, 0, .03);
  else parapet(m, W2, D2, .02 + h1 + h2, lam(shade(col, .92))); // rebord de toit à la couleur de la boutique
  if (big) { B(m, 0, .02, D2 / 2 - .2 + .01, .8, .32, .02, facMat('vitrine')); }
  B(m, 0, .02 + h1 - .02, -.2 + D2 / 2 + .09, W2 - .1, .02, .2, texMat('aw' + col, stripeTex(col, '#ffffff')), null, 0, 0);
  sign(m, names[t], col, 0, h2 ? .02 + h1 + h2 * .55 : .02 + h1 - .14, -.2 + D2 / 2 + .012, Math.min(W2 * .7, 1), 0);
  if (t === 'boulangerie') for (const x of [-.4, .4]) { Cyl(m, x, .02, .62, .08, .08, .01, M.white(), 10); Cyl(m, x, .03, .62, .01, .01, .1, M.dark(), 4); Cyl(m, x, .13, .62, .1, .1, .015, M.white(), 12); }
  if (t === 'atelier') for (let i = 0; i < 3; i++) B(m, .7, .02 + i * .06, .65, .35, .06, .2, M.wood());
  if (!big) { tree3(m, -.8, .8, .8, 'clair'); parked(m, .45, .75, 0, pick2r(r, COLS.voiture)); }
  else { B(m, 0, .025, .78, 1.9, .005, .4, patMat('parking')); parked(m, -.4, .78, 0, pick2r(r, COLS.voiture)); parked(m, .5, .78, Math.PI, pick2r(r, COLS.voiture)); }
  ac(m, .3, .02 + h1 + h2, -.4, r);
}

/* ================= Bâtiments des zones peintes (1 case, ils poussent tout seuls) ================= */
const ZSIGN = [['CAFÉ', '#7a4a2e'], ['ÉPICERIE', '#2f7d4a'], ['PHARMACIE', '#1f8a5a'], ['FLEURS', '#c0407a'], ['PIZZA', '#c8352e'], ['LIBRAIRIE', '#2c4a7a'], ['OPTIQUE', '#3a5a8a'], ['BOUCHERIE', '#9a2a2a']];
function mZSite(m) {
  B(m, 0, 0, 0, .96, .025, .96, M.conc2(), patMat('dirt'));
  B(m, 0, .02, -.05, .6, .16, .5, lam('#b9b6ae'), lam('#9d9a93')); B(m, 0, .02, -.05, .66, .28, .56, scaffoldMat());
  for (let i = 0; i < 2; i++) B(m, .3 - i * .14, .02, .34, .11, .06, .11, lam(i ? '#b5543a' : '#c9a36a'));
}
/* corps d'immeuble : murs, corniche en saillie, acrotère, édicule et clims sur le toit */
function bodyCap(m, x, z, w, d, y0, h, wall, trim, ou, r, bare) {
  B(m, x, y0, z, w, h, d, wall, roofMat('gravier'), ou);
  const yt = y0 + h; B(m, x, yt - .012, z, w + .045, .03, d + .045, trim); B(m, x, yt - .03, z, w + .022, .018, d + .022, trim);
  const t = .025; for (const [dx, dz, ww, dd] of [[0, -d / 2 + t / 2, w, t], [0, d / 2 - t / 2, w, t], [-w / 2 + t / 2, 0, t, d], [w / 2 - t / 2, 0, t, d]]) B(m, x + dx, yt + .018, z + dz, ww, .05, dd, trim);
  if (!bare && w > .3 && d > .3) roofKit(m, x, yt + .018, z, w - .06, d - .06, r, h > 6 * FH);
}
function railMat() { // garde-corps à barreaux (les vides sont vraiment transparents)
  if (MT.rail) return MT.rail;
  const c = mkCanvas(64, 32), g = c.getContext('2d');
  g.fillStyle = '#2b2f35'; g.fillRect(0, 0, 64, 4); g.fillRect(0, 27, 64, 3); for (let x = 2; x < 64; x += 6) g.fillRect(x, 0, 1.8, 32);
  return (MT.rail = new LMat({ map: ctex(c, true), alphaTest: .5, side: THREE.DoubleSide, roughness: .5, metalness: .4 }));
}
function scaleUV(g, a, b) { const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * a, uv.getY(i) * b); return g; }
function rail(m, x, y, z, w, d, ry) { // devant et sur les côtés d'un balcon
  const h = .055, k = 1 / .16;
  m.put(scaleUV(new THREE.PlaneGeometry(w, h), w * k, 1), railMat(), x, y + h / 2, z + d / 2, ry);
  for (const s of [-1, 1]) m.put(scaleUV(new THREE.PlaneGeometry(d, h), d * k, 1), railMat(), x + s * w / 2, y + h / 2, z, Math.PI / 2);
}
function balconies(m, x, z, w, n, y0, mat) { // dalle en saillie + garde-corps, un par étage
  for (let f = 1; f < n; f++) { const y = y0 + f * FH; B(m, x, y - .012, z + .012, w, .022, .095, mat); rail(m, x, y + .01, z + .012, w - .008, .09); }
}
function oriel(m, x, z, w, y, h, wall, trim, ou) { // bow-window : avancée vitrée sur plusieurs étages
  B(m, x, y - .018, z + .04, w + .02, .018, .09, trim); B(m, x, y, z + .035, w, h, .07, wall, null, ou); B(m, x, y + h, z + .04, w + .02, .022, .09, trim);
}
function mZone(m, o) {
  const t = o.t, lvl = Math.max(1, o.lvl || 1), v = o.v || 0, r = rng(v * 53 + lvl * 7 + (t === 'zr' ? 1 : t === 'zc' ? 2 : 3) * 101), ou = Math.floor(r() * 4) * .25;
  if (t === 'zr') {
    if (lvl <= 2) {
      lot(m, 1, 1, 'lawn');
      if (ASSET.ok && putAsset(m, lvl === 1 ? (v % 2 ? 'house1' : 'house1h') : (v % 2 ? 'house2' : 'house2h'), lvl === 1 ? -.1 : -.14, .02, lvl === 1 ? -.08 : -.1, 0, v)) { // maison modélisée dans Blender
        const zf = (lvl === 1 ? -.08 : -.1) + .25 + .13, gx = .29, gz = lvl === 1 ? .2 : .09;
        B(m, lvl === 1 ? -.1 : -.14, .026, (zf + .5) / 2, .1, .004, .5 - zf, patMat('pave')); // allée jusqu'au trottoir
        if (lvl === 1) B(m, .33, .027, .16, .18, .004, .64, patMat('pave')); else B(m, gx, .027, (gz + .5) / 2, .24, .004, .5 - gz, patMat('pave'));
        if (r() < .7) parked(m, lvl === 1 ? .33 : gx, lvl === 1 ? .28 : .32, Math.PI / 2, pick2r(r, COLS.voiture));
        hedge(m, -.06, -.45, .84, .04); tree3(m, -.38, .36, .5 + r() * .2, r() < .5 ? 'clair' : '');
        if (r() < .5) flowers(m, .06, .4, .12, .07, r);
        return;
      }
      const col = COLS.maison[v % COLS.maison.length], wall = facMat('maison', col), roof = roofMat(v % 3 === 0 ? 'ardoise' : 'tuiles'), h = lvl * FH;
      const w = lvl === 1 ? .52 : .56, d = lvl === 1 ? .44 : .48;
      const trim = lam(v % 4 === 1 ? '#3d4a3f' : '#efece4'), zf = -.08 + d / 2;
      houseBody(m, -.1, -.08, w, d, h, wall, trim, ou, lvl);
      if (v % 2 || lvl === 2) Gable(m, -.1, h + .04, -.08, w, d, .2, roof, wall, 0, .07, trim);
      else { Pyr(m, -.1, h + .04, -.08, w + .14, d + .14, .2, roof); B(m, -.1, h + .012, -.08, w + .135, .03, d + .135, trim); }
      porch(m, -.06, zf, .2, trim, roof);
      B(m, -.06, .026, (zf + .15 + .5) / 2, .09, .004, .5 - zf - .15, patMat('pave')); // allée jusqu'au trottoir
      if (lvl === 2) {
        chimney2(m, .06, h + .1, -.2, .2);
        B(m, .33, .02, -.22, .2, .25, .32, wall, null, ou); Gable(m, .33, .27, -.22, .2, .32, .08, roof, wall, 0, .035, trim); // garage
        B(m, .33, .02, -.057, .15, .18, .006, garageMat());
      }
      B(m, .33, .027, .16, .18, .004, .64, patMat('pave'));
      if (r() < .7) parked(m, .33, .28, Math.PI / 2, pick2r(r, COLS.voiture));
      hedge(m, -.06, -.45, .84, .04);
      tree3(m, -.36, .34, .55 + r() * .2, r() < .5 ? 'clair' : '');
      if (r() < .5) flowers(m, .1, .36, .12, .08, r);
      return;
    }
    if (lvl === 3) { // petit immeuble ou maisons de ville
      lot(m, 1, 1, 'lawn'); B(m, 0, .026, .34, .9, .004, .24, patMat('pave'));
      if (v % 2 && ASSET.ok && putAsset(m, 'row2', 0, .02, -.08, 0, v)) { tree3(m, -.4, .4, .45, 'clair'); return; }
      if (v % 2) {
        for (let i = 0; i < 2; i++) {
          const x = -.2 + i * .4, col = COLS.maison[(v + i * 3) % COLS.maison.length], wall = facMat(i ? 'brique2' : 'enduit', i ? null : col);
          B(m, x, .02, -.08, .4, 3 * FH, .62, wall, M.conc(), ou + i * .5);
          Gable(m, x, 3 * FH + .02, -.08, .4, .62, .2, roofMat(i ? 'ardoise' : 'tuiles'), wall, 0, .02);
          B(m, x, .02, .23 + .005, .08, .17, .012, M.wood());
        }
      } else {
        const wall = facMat(v % 3 ? 'enduit' : 'brique', v % 3 ? COLS.maison[(v + 2) % COLS.maison.length] : null);
        B(m, 0, .02, -.06, .8, 3 * FH, .64, wall, roofMat('gravier'), ou);
        parapet(m, .8, .64, 3 * FH + .02, lam('#d8d2c4')); B(m, .18, 3 * FH + .02, -.16, .16, .1, .14, lam('#c9c6be'));
        B(m, 0, .02, .26 + .005, .14, .2, .012, lam('#3a3f47'));
        balconies(m, 0, .3, .6, 3, .02, lam('#e8e4dc'));
      }
      tree3(m, -.38, .38, .5, 'clair'); return;
    }
    // immeubles et tours : socle vitré, corps en L / avec attique / tour d'angle, corniches, toit équipé
    lot(m, 1, 1, 'pave');
    if (lvl === 4 && ASSET.ok && putAsset(m, v % 2 ? 'hauss4b' : 'hauss4', 0, .02, -.04, 0, v >> 1)) return; // immeuble en pierre modélisé dans Blender
    if (lvl === 5 && towerOK()) { const fam = v % 3 ? 'R' : 'O'; towerSeg(m, fam, 0, -.04, .02, 9, .76, .7, v, 0, true, true); return; } // tour modélisée dans Blender
    const tall = lvl === 5, nf = tall ? 9 : 5, z0 = -.04, shape = tall ? 3 : v % 3;
    const fk = tall ? ['pTour2', 'pVerre', 'pTour1', 'pierre'][v % 4] : ['pierre', 'pBrique', 'pBeton', 'pBrique2', 'enduit'][v % 5], ph = fk[0] === 'p' && fk !== 'pierre', vit = fk === 'pVerre';
    const wall = facMat(fk, fk === 'enduit' ? ['#d6c3a2', '#c7b69e', '#d2b597', '#b8c0c2'][(v >> 2) % 4] : null);
    const trim = lam(fk === 'pBrique' || fk === 'pBrique2' ? '#a9a196' : fk === 'pBeton' ? '#8f8d87' : ph ? '#5d6670' : '#b9b1a3');
    const W1 = tall ? .74 : .86, D1 = tall ? .68 : .72, g1 = FH * 1.05, y1 = .02 + g1;
    B(m, 0, .02, z0, W1 + .03, g1, D1 + .03, facMat('vitrine'), M.conc()); // rez-de-chaussée vitré
    B(m, 0, y1 - .03, z0, W1 + .07, .03, D1 + .07, trim); // bandeau au-dessus des vitrines
    B(m, 0, y1, z0 + D1 / 2 + .07, .26, .014, .12, trim); // auvent de l'entrée
    if (shape === 1) { // en L : une aile haute, une aile plus basse devant
      const wa = W1 * .56, wb = W1 - wa, db = D1 * .62;
      bodyCap(m, -W1 / 2 + wa / 2, z0, wa, D1, y1, (nf - 1) * FH, wall, trim, ou, r);
      bodyCap(m, W1 / 2 - wb / 2, z0 + D1 / 2 - db / 2, wb, db, y1, (nf - 2) * FH, wall, trim, ou + .5, r);
      balconies(m, -W1 / 2 + wa / 2, z0 + D1 / 2, wa * .8, nf, y1 - FH, trim);
    } else if (shape === 2) { // barre + tour d'angle plus haute
      bodyCap(m, 0, z0, W1, D1, y1, (nf - 1) * FH, wall, trim, ou, r);
      bodyCap(m, W1 / 2 - .13, z0 + D1 / 2 - .13, .28, .28, y1, nf * FH, facMat(fk === 'pBrique2' ? 'pBeton' : 'pBrique2'), trim, ou, r, 1);
      balconies(m, -.12, z0 + D1 / 2, W1 * .5, nf, y1 - FH, trim);
    } else { // barre avec attique en retrait (ou tour à couronne)
      const hb = (nf - (tall ? 3 : 2)) * FH, ht = (tall ? 2 : 1) * FH;
      bodyCap(m, 0, z0, W1, D1, y1, hb, wall, trim, ou, r, 1);
      bodyCap(m, 0, z0 - .03, W1 - .16, D1 - .18, y1 + hb + .03, ht, wall, trim, ou, r);
      if (!vit) { balconies(m, 0, z0 + D1 / 2, W1 * .36, nf - (tall ? 2 : 1), y1 - FH, trim); for (const s of [-1, 1]) oriel(m, s * (W1 / 2 - .13), z0 + D1 / 2, .2, y1 + FH, hb - 2 * FH, wall, trim, ou + .25); }
      if (tall) { Cyl(m, .16, y1 + hb + ht + .06, -.1, .055, .055, .12, M.metal(), 10); Cyl(m, -.18, y1 + hb + ht + .06, -.06, .006, .006, .4, M.dark(), 4); }
    }
    if (fk === 'pierre' || fk === 'enduit' || fk === 'brique') for (const x of [-W1 / 2 + .015, W1 / 2 - .015]) B(m, x, y1, z0 + D1 / 2 + .012, .035, (shape === 1 && x > 0 ? nf - 2 : nf - 1) * FH, .02, trim); // chaînes d'angle
    if (r() < .6) tree3(m, -.4, .4, .45); return;
  }
  if (t === 'zc') {
    lot(m, 1, 1, 'pave');
    const [nm, sc] = ZSIGN[v % ZSIGN.length];
    if (lvl <= 2) { // boutique de quartier : façade colorée, devanture, store, toit varié
      const SHW = ['#e8a19a', '#f0cd6e', '#9fc6de', '#a6d1ad', '#e6b088', '#c4a6d4', '#ee9f74', '#d6c483', '#8fbcc4', '#f2b8c6'];
      const up = lvl, wc = SHW[(v * 3 + lvl) % SHW.length], wall = v % 5 === 4 ? facMat('brique2') : facMat('enduit', wc);
      if (ASSET.ok && putAsset(m, lvl === 1 ? 'shop1' : 'shop2', 0, .02, -.08, 0, v, null, { shopw: mixHex(wc, '#ffffff', .35), shopc: shade(sc, .78) })) { // boutique modélisée dans Blender
        B(m, 0, .262, .32, .7, .012, .17, texMat('aw' + sc, stripeTex(sc, '#ffffff')), null, 0, 0); // store rayé
        sign(m, nm, sc, 0, .357, .253, .5, 0);
        if (nm === 'CAFÉ' || nm === 'PIZZA') for (const x of [-.26, .26]) { Cyl(m, x, .02, .42, .05, .05, .05, M.white(), 10); Cyl(m, x, .02, .42, .006, .006, .2, M.dark(), 4); Cone(m, x, .2, .42, .14, .05, lam(sc), 10); }
        else { for (const x of [-.3, .3]) { Cyl(m, x, .02, .4, .045, .035, .06, lam('#8a5f3c'), 8); Sph(m, x, .11, .4, .05, lam(nm === 'FLEURS' ? '#e84a7f' : '#4f9a48'), 1, .9, 1, 0); } }
        return;
      }
      const w = .72 + (v % 3) * .06, d = .62, z0 = -.08, g1 = FH * 1.05, top = .02 + g1 + up * FH;
      B(m, 0, .02, z0, w, g1, d, facMat('vitrine'), M.conc());
      B(m, 0, .02 + g1 - .075, z0, w + .03, .075, d + .03, lam(shade(sc, .9))); // bandeau de devanture
      for (const x of [-w / 2 + .02, w / 2 - .02]) B(m, x, .02, z0 + d / 2 + .006, .04, g1 - .07, .02, lam(shade(sc, .8))); // piliers
      B(m, 0, .02 + g1, z0, w, up * FH, d, wall, M.conc(), ou);
      B(m, 0, .02 + g1 + up * FH * .5 - .01, z0 + d / 2 + .006, w * .8, .012, .03, lam('#f4efe6')); // corniche
      if (lvl === 1) Gable(m, 0, top, z0, w, d, .2, roofMat(v % 2 ? 'ardoise' : 'tuiles'), wall, 0, .035);
      else if (v % 2 === 0) { Frustum(m, 0, top, z0, w + .02, d + .02, .16, .72, roofMat('zinc')); for (const x of [-.18, .18]) { B(m, x, top + .02, z0 + d / 2 - .06, .1, .12, .06, M.white()); Gable(m, x, top + .14, z0 + d / 2 - .06, .1, .07, .05, roofMat('zinc'), null, Math.PI / 2, .01); } }
      else { B(m, 0, top, z0, w, .012, d, roofMat('gravier')); parapet(m, w, d, top, lam(shade(wc, .78)), z0); B(m, .14, top + .012, z0 + .04, w * .4, .02, d * .5, roofMat('vert')); Cyl(m, .14, top + .03, z0 + .04, .005, .005, .16, M.dark(), 4); Cone(m, .14, top + .15, z0 + .04, .13, .06, lam(sc), 10); ac(m, -.2, top, z0 - .1, r); }
      B(m, 0, .02 + g1 - .02, z0 + d / 2 + .08, w - .04, .015, .17, texMat('aw' + sc, stripeTex(sc, '#ffffff')), null, 0, 0); // store rayé
      sign(m, nm, sc, 0, .02 + g1 + .07, z0 + d / 2 + .012, Math.min(.5, w * .66), 0);
      if (nm === 'CAFÉ' || nm === 'PIZZA') for (const x of [-.26, .26]) { Cyl(m, x, .02, .4, .05, .05, .05, M.white(), 10); Cyl(m, x, .02, .4, .006, .006, .2, M.dark(), 4); Cone(m, x, .2, .4, .14, .05, lam(sc), 10); }
      else { for (const x of [-.3, .3]) { Cyl(m, x, .02, .38, .045, .035, .06, lam('#8a5f3c'), 8); Sph(m, x, .11, .38, .05, lam(nm === 'FLEURS' ? '#e84a7f' : '#4f9a48'), 1, .9, 1, 0); } B(m, .1, .02, .4, .07, .1, .03, lam('#2e3238')); }
      return;
    }
    const nf = lvl === 3 ? 3 + (v % 3) : lvl === 4 ? 6 + (v % 3) : 11 + (v % 3), w = lvl === 5 ? .7 : .8 - (v % 2) * .06, d = lvl === 5 ? .66 : .7, z0 = -.04;
    if (towerOK()) { // immeuble de bureaux modélisé dans Blender : hall, étages, retrait en haut
      const fam = lvl === 3 && v % 2 ? 'R' : 'O';
      if (lvl === 3) towerSeg(m, fam, 0, z0, .02, nf, w, d, v, 0, true, true);
      else { const k = lvl === 5 ? 3 : 2, y = towerSeg(m, fam, 0, z0, .02, nf - k, w, d, v, 0, true, true); towerSeg(m, fam, 0, z0, y + .05, k, w - .14, d - .14, v, 0, false, true); }
      sign(m, nm, sc, 0, .43, z0 + d / 2 + (fam === 'R' ? 2 * d / 12 + .006 : .012), .32, 0); return;
    }
    const fk = lvl === 3 ? ['bureau', 'pierre', 'pBrique', 'pBeton'][v % 4] : ['pVerre', 'pBureau', 'pTour3', 'pTour1'][v % 4];
    const fm = lvl === 3 && fk === 'bureau' ? facMat('bureau', ['#9aa0a8', '#b3a796', '#8e9cab', '#a7b09c'][(v >> 2) % 4]) : facMat(fk);
    const trim = lam(lvl === 3 ? (fk === 'pBrique' ? '#a9a196' : '#b5afa5') : ['#3d4550', '#55606b', '#2f353d', '#7d8893'][v % 4]);
    const g1 = FH * 1.1, y1 = .02 + g1;
    B(m, 0, .02, z0, w + .04, g1, d + .04, facMat('vitrine'), M.conc());
    B(m, 0, y1 - .03, z0, w + .08, .03, d + .08, trim); // bandeau
    if (lvl === 3) {
      B(m, 0, y1 - .02, z0 + d / 2 + .05, w, .015, .1, texMat('aw' + sc, stripeTex(sc, '#ffffff')));
      bodyCap(m, 0, z0, w, d, y1, (nf - 1) * FH, fm, trim, ou, r);
      for (const x of [-w / 2 + .015, w / 2 - .015]) B(m, x, y1, z0 + d / 2 + .012, .035, (nf - 1) * FH, .02, trim);
    } else {
      // tour de bureaux : socle, fût, retrait en haut, arêtes et couronne
      const hb = (nf - 1 - (lvl === 5 ? 3 : 2)) * FH, ht = (lvl === 5 ? 3 : 2) * FH, wt = w - .12, dt = d - .12;
      B(m, 0, y1, z0, w, hb, d, fm, roofMat('gravier'), ou);
      B(m, 0, y1 + hb, z0, w + .03, .035, d + .03, trim); // terrasse du retrait
      B(m, 0, y1 + hb + .035, z0, wt, ht, dt, fm, roofMat('gravier'), ou);
      for (const [a, c] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { B(m, a * (w / 2 - .012), y1, z0 + c * (d / 2 - .012), .03, hb, .03, trim); B(m, a * (wt / 2 - .012), y1 + hb + .035, z0 + c * (dt / 2 - .012), .03, ht, .03, trim); }
      const top = y1 + hb + .035 + ht;
      B(m, 0, top, z0, wt + .02, .05, dt + .02, trim); roofKit(m, 0, top + .05, z0, wt - .04, dt - .04, r, lvl === 5);
      for (let i = 0; i < 2; i++) B(m, -w * .25 + i * w * .5, .02 + .3, z0 + d / 2 + .06, .02, .02, .02, M.dark()); // appliques
    }
    sign(m, nm, sc, 0, y1 + .03, z0 + d / 2 + .032, .4, 0);
    return;
  }
  // industries
  lot(m, 1, 1, 'asph');
  const IC = ['#9a6440', '#6d8196', '#a8553a', '#5f7f63', '#b48a52', '#7b6a8f', '#8c8f94', '#4f6f8f'], DC = ['#f0b429', '#e8702a', '#2f6db3', '#d64545', '#3f8f4a'];
  if (lvl === 1) { // petit atelier : hangar coloré, bureau devant, cour avec palettes
    const wc = IC[v % IC.length], wall = facMat('metal', wc), dc = DC[(v >> 1) % DC.length];
    if (ASSET.ok && putAsset(m, 'ind1', 0, .02, 0, 0, v, null, { cladi: wc, rdoor: dc, band: shade(wc, .72) })) { // atelier modélisé dans Blender
      sign(m, ['ATELIER', 'MÉCA', 'BOIS', 'MÉTAL', 'TRANSPORTS', 'IMPRIM'][v % 6], dc, .36, .375, .19 + .012, .2, 0);
      for (let i = 0; i < 3; i++) B(m, -.44 + i * .1, .02, .33, .085, .045 + (i % 2) * .045, .085, lam(i % 2 ? '#c9a36a' : '#8a5f3c'));
      B(m, -.06, .02, .3, .13, .09, .09, lam(dc)); B(m, -.06, .11, .3, .1, .04, .07, M.dark()); // petit chariot
      B(m, 0, .026, .44, .9, .004, .02, lam('#f2c230'));
      return;
    }
    B(m, -.08, .02, -.14, .7, .3, .52, wall, M.conc());
    Gable(m, -.08, .32, -.14, .7, .52, .13, roofMat(v % 2 ? 'tole' : 'toleR'), wall, 0, .02);
    B(m, -.2, .02, .12 + .005, .24, .21, .012, lam(dc)); // porte roulante colorée
    for (let i = 0; i < 4; i++) B(m, -.2, .05 + i * .045, .13 + .005, .23, .006, .004, lam(shade(dc, .75)));
    const off = facMat('bureau', ['#e8e2d4', '#d9dee4', '#efe6d0'][v % 3]); // petit bureau vitré
    B(m, .18, .02, .1, .24, FH, .2, off, roofMat('gravier'));
    B(m, .18, .02 + FH, .1, .26, .02, .22, lam(shade(wc, .8)));
    sign(m, ['ATELIER', 'MÉCA', 'BOIS', 'MÉTAL', 'TRANSPORTS', 'IMPRIM'][v % 6], dc, .18, .02 + FH * .62, .2 + .006, .2, 0);
    Cyl(m, -.3, .3, -.28, .025, .025, .22, M.metal(), 8); // conduit
    for (let i = 0; i < 3; i++) B(m, -.36 + i * .12, .02, .38, .1, .05 + (i % 2) * .05, .1, lam(i % 2 ? '#c9a36a' : '#8a5f3c'));
    B(m, .3, .02, .38, .16, .1, .1, lam(dc)); // petit chariot
    B(m, 0, .026, .44, .9, .004, .02, lam('#f2c230')); // marquage au sol
    return;
  }
  if (lvl === 2) {
    const wc = IC[(v + 3) % IC.length], wall = facMat('metal', wc), dc = DC[(v >> 1) % DC.length];
    const hh = .34 + (v % 3) * .06;
    if (ASSET.ok && putAsset(m, 'ind2', 0, .02, 0, 0, v, [1, [.92, 1, 1.1][v % 3], 1], { cladi: wc, rdoor: dc, band: dc })) { // entrepôt modélisé dans Blender
      if (v % 3) { B(m, -.2, .02, .42, .34, .12, .1, lam(['#c8352e', '#2f6db3', '#3f8f4a'][v % 3])); B(m, -.2, .14, .42, .34, .006, .1, lam('#e8e8e8')); }
      else for (let i = 0; i < 2; i++) B(m, -.34 + i * .14, .02, .41, .11, .08, .11, lam('#c9a36a'));
      if (v % 4 === 1) { const yt = .02 + .44 * [.92, 1, 1.1][v % 3]; Cyl(m, -.34, yt, -.3, .04, .05, .3, lam('#9aa3ab'), 10); m.smoke.push([-.34, yt + .32, -.3, 'smoke']); }
      B(m, 0, .026, .46, .9, .004, .02, lam('#f2c230'));
      return;
    }
    B(m, 0, .02, -.12, .86, hh, .62, wall, roofMat(v % 2 ? 'tole' : 'gravier'));
    B(m, 0, .02 + hh - .06, -.12 + .31 - .005, .87, .05, .012, lam(dc)); // bande de couleur
    for (let i = 0; i < 3; i++) B(m, -.25 + i * .25, hh + .02, -.12, .12, .025, .46, lam('#cfe0ea')); // lanterneaux
    for (const x of [-.26, .02]) { B(m, x, .02, .19 + .005, .22, .24, .012, lam(dc)); for (let i = 0; i < 4; i++) B(m, x, .06 + i * .05, .2 + .005, .21, .006, .004, lam(shade(dc, .75))); }
    B(m, .3, .02, .14, .22, FH * 1.4, .14, facMat('bureau', '#e3ddd0'), roofMat('gravier')); // bureaux
    B(m, 0, .02, .3, .8, .06, .1, M.conc()); // quai
    if (v % 3) { B(m, -.12, .02, .41, .34, .12, .1, lam(['#c8352e', '#2f6db3', '#3f8f4a'][v % 3])); B(m, -.12, .14, .41, .34, .006, .1, lam('#e8e8e8')); } // conteneur
    else for (let i = 0; i < 2; i++) B(m, -.3 + i * .14, .02, .41, .11, .08, .11, lam('#c9a36a'));
    if (v % 4 === 1) { Cyl(m, -.34, hh + .02, -.3, .04, .05, .3, lam('#9aa3ab'), 10); m.smoke.push([-.34, hh + .34, -.3, 'smoke']); }
    return;
  }
  // usines de zone : atelier à sheds, quai, cheminée en béton, silos pour les plus grandes
  const hh = lvl === 3 ? .36 : .44, wall = lvl === 3 ? facMat('usine') : facMat('metal', IC[(v + 5) % IC.length]), dc = DC[v % DC.length];
  if (ASSET.ok && putAsset(m, lvl === 3 ? 'ind3' : 'ind4', 0, .02, 0, 0, v, null, { cladi: IC[(v + 5) % IC.length], rdoor: dc, band: dc })) { // usine à sheds modélisée dans Blender
    chimney(m, .37, -.36, lvl === 3 ? .95 : 1.25, .045);
    if (lvl === 3) for (let i = 0; i < 2; i++) B(m, .02 + i * .11, .02, .38, .09, .05 + i * .04, .09, lam(i ? '#c9a36a' : '#8a5f3c'));
    else { B(m, -.12, .02, .4, .3, .12, .1, lam(['#c8352e', '#2f6db3', '#3f8f4a'][v % 3])); B(m, -.12, .14, .4, .3, .006, .1, lam('#e8e8e8')); }
    B(m, 0, .026, .46, .9, .004, .02, lam('#f2c230'));
    return;
  }
  B(m, -.08, .02, -.1, .735, .07, .675, M.conc2());
  B(m, -.08, .02, -.1, .72, hh, .66, wall, M.conc());
  B(m, -.08, .02 + hh, -.1, .74, .02, .68, M.dark());
  Sawtooth(m, -.08, .04 + hh, -.1, .72, .66, 3, .12, roofMat(v % 2 ? 'tole' : 'toleR'), wall);
  B(m, -.08, .2, .23 + .004, .62, .05, .006, M.glass()); // bandeau vitré
  B(m, -.24, .02, .29, .26, .04, .08, M.conc2()); dockDoor(m, -.24, .06, .23, .2, .16, dc);
  chimney(m, .37, -.36, lvl === 3 ? .95 : 1.25, .045);
  if (lvl === 4) {
    const sm = lam('#b9bdc2', { roughness: .45, metalness: .35 });
    silo(m, .37, .04, .085, .52, sm); silo(m, .37, .27, .07, .42, sm);
    pipe(m, .28, .3, .04, .37 - .085, .3, .04, .016, lam('#d0a030')); pipe(m, .37, .56, .04, .2, .5, -.1, .014, lam('#7d848b'));
  } else {
    B(m, .3, .02, .2, .2, FH, .16, facMat('bureau', '#e3ddd0'), roofMat('gravier')); B(m, .3, .02 + FH, .2, .22, .02, .18, M.conc());
    for (let i = 0; i < 2; i++) B(m, .06 + i * .11, .02, .4, .09, .05 + i * .04, .09, lam(i ? '#c9a36a' : '#8a5f3c'));
  }
  B(m, 0, .026, .45, .9, .004, .02, lam('#f2c230'));
}

/* ================= Pièces d'industrie (usines, zones jaunes) ================= */
function glazeMat() { // verrière d'atelier : verre bleuté et montants sombres, un peu allumée la nuit
  if (MT.glaze) return MT.glaze;
  const c = mkCanvas(64, 32), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 32);
  gr.addColorStop(0, '#8fa6b8'); gr.addColorStop(1, '#3f5262'); g.fillStyle = gr; g.fillRect(0, 0, 64, 32);
  g.fillStyle = '#262c33'; for (let x = 0; x < 64; x += 8) g.fillRect(x, 0, 1.6, 32); g.fillRect(0, 15, 64, 1.4); g.fillRect(0, 0, 64, 2); g.fillRect(0, 30, 64, 2);
  const m = new LMat({ map: ctex(c, true), roughness: .15, envMapIntensity: 1.6, emissive: 0xffc070, emissiveIntensity: 0 });
  m.userData.glass = 1; NIGHT_MATS.push(m); return (MT.glaze = m);
}
/* toit en dents de scie (sheds) : pans de tôle et verrières verticales tournées vers l'avant (+z) */
function Sawtooth(m, x, y, z, w, d, n, h, roof, wall) {
  const x0 = -w / 2, x1 = w / 2, tw = d / n, sl = Math.hypot(tw, h), U = w * 8, s = [], gl = [], en = [];
  for (let i = 0; i < n; i++) {
    const z0 = -d / 2 + i * tw, z1 = z0 + tw;
    s.push([[x0, 0, z0], [x1, 0, z0], [x1, h, z1], [0, 0, w * 3, 0, w * 3, sl * 3]], [[x0, 0, z0], [x1, h, z1], [x0, h, z1], [0, 0, w * 3, sl * 3, 0, sl * 3]]);
    gl.push([[x0, 0, z1], [x1, h, z1], [x1, 0, z1], [0, 0, U, 1, U, 0]], [[x0, 0, z1], [x0, h, z1], [x1, h, z1], [0, 0, 0, 1, U, 1]]);
    en.push([[x1, 0, z0], [x1, 0, z1], [x1, h, z1], [0, 0, tw * 3, 0, tw * 3, h * 3]], [[x0, 0, z0], [x0, h, z1], [x0, 0, z1], [0, 0, tw * 3, h * 3, tw * 3, 0]]);
  }
  m.put(triGeo(s), roof, x, y, z); m.put(triGeo(gl), glazeMat(), x, y, z); m.put(triGeo(en), wall || roof, x, y, z);
}
function chimney(m, x, z, h, r0) { // cheminée en béton : bagues sombres, balisage rouge et blanc, fumée
  const rt = r0 * .7, R = y => r0 - (r0 - rt) * y / h, con = lam('#b5afa5');
  Cyl(m, x, .02, z, rt, r0, h, con, 12);
  for (const k of [.3, .55, .78]) Cyl(m, x, .02 + h * k, z, R(h * k) + .006, R(h * k) + .006, .014, M.dark(), 12);
  Cyl(m, x, h - .12, z, R(h - .12) + .004, R(h - .12) + .004, .06, M.red(), 12); Cyl(m, x, h - .06, z, R(h - .06) + .004, R(h - .06) + .004, .06, M.white(), 12);
  Cyl(m, x, h + .02, z, rt + .008, rt + .008, .02, M.black(), 12);
  m.smoke.push([x, h + .08, z, 'smoke']);
}
function silo(m, x, z, r, h, mat) { // silo métallique cerclé, toit conique, échelle
  Cyl(m, x, .02, z, r, r, h, mat, 14);
  for (const k of [.22, .48, .74]) Cyl(m, x, .02 + h * k, z, r + .006, r + .006, .012, M.dark(), 14);
  Cone(m, x, .02 + h, z, r + .012, r * .55, mat, 14); Cyl(m, x, .02 + h + r * .55, z, .02, .02, .03, M.dark(), 6);
  B(m, x, .02, z + r + .008, .022, h, .006, M.dark());
}
function pipe(m, x0, y0, z0, x1, y1, z1, r, mat) { // tuyau ou convoyeur droit entre deux points
  const dx = x1 - x0, dy = y1 - y0, dz = z1 - z0, L = Math.hypot(dx, dy, dz), g = new THREE.CylinderGeometry(r, r, L, 8);
  g.rotateZ(-Math.PI / 2 + Math.atan2(dy, Math.hypot(dx, dz)));
  m.put(g, mat, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, -Math.atan2(dz, dx));
}
function dockDoor(m, x, y, z, w, h, col) { // porte de quai : cadre sombre, porte à lames, butoirs
  B(m, x, y, z + .003, w + .03, h + .02, .006, M.black());
  B(m, x, y, z + .007, w, h, .006, lam(col));
  for (let i = 1; i < 6; i++) B(m, x, y + h * i / 6, z + .011, w - .01, .005, .002, lam(shade(col, .72)));
  for (const s of [-1, 1]) B(m, x + s * (w / 2 - .02), y + .015, z + .02, .02, .04, .02, M.black());
}
function semi(m, x, z, col) { // semi-remorque garée à quai (avant vers +z)
  B(m, x, .045, z - .02, .1, .03, .4, M.black());
  B(m, x, .075, z - .03, .13, .16, .4, lam('#ecebe6'), lam('#d9d7d0'));
  for (const zz of [-.18, -.1]) { B(m, x - .055, .02, z + zz, .025, .05, .05, M.black()); B(m, x + .055, .02, z + zz, .025, .05, .05, M.black()); }
  B(m, x, .02, z + .245, .12, .045, .1, M.black());
  B(m, x, .055, z + .25, .13, .15, .1, lam(col), lam(shade(col, .85)));
  B(m, x, .13, z + .301, .11, .05, .004, M.glass());
  for (const zz of [.22, .27]) { B(m, x - .06, .02, z + zz, .02, .045, .045, M.black()); B(m, x + .06, .02, z + zz, .02, .045, .045, M.black()); }
}

/* ---- modèle d'un bâtiment, gardé en mémoire ---- */
const TPL = new Map();
function modelKey(b) {
  const d = BT[b.t];
  if (b.dmg && b.dmg.t <= now()) return 'ruin' + d.w + 'x' + d.d + '|' + b.dmg.k + '|' + Math.min(3, Math.ceil((b.lvl || 2) / 3));
  if (d.z) return b.bt ? 'zsite' : 'z' + b.t + (b.lvl || 1) + '|' + (b.v % 8);
  if (b.bt || b.up) return 'site' + d.w + 'x' + d.d + '|' + (b.t === 'maison' ? b.lvl + 1 : 0);
  if (b.t === 'maison') return 'res' + b.lvl + '|' + (b.v % 16) + '|' + ((b.st && b.st.tier) || 0);
  if (d.cat === 'com' || d.cat === 'parc') return b.t + '|' + (b.v % 4);
  if (b.t === 'usine') return 'usine|' + (b.id % 3);
  return b.t;
}
function buildModel(b) {
  const key = modelKey(b);
  let tpl = TPL.get(key);
  if (!tpl) {
    let m = new Mdl(); const d = BT[b.t], o = { t: b.t, lvl: b.lvl, v: b.v % 16, tier: (b.st && b.st.tier) || 0 };
    if (d.z) { if (b.bt) mZSite(m); else mZone(m, { t: b.t, lvl: b.lvl, v: b.v % 8 }); }
    else if (b.dmg && b.dmg.t <= now()) mRuin(m, d.w, d.d, b.dmg.k, Math.min(3, Math.ceil((b.lvl || 2) / 3)), rng(b.id * 13 + 5));
    else if (b.bt || b.up) mSite(m, d.w, d.d, b.t === 'maison' ? RES_FLOORS[Math.min(RES_MAX, b.lvl + 1)] * FH : 1);
    else { // modèle de Kenney si on en a un, sinon l'ancien
      const km = new Mdl(); if (b.t === 'usine') o.v = b.id;
      if (kitModel(km, b, o)) m = km;
      else if (b.t === 'maison') mRes(m, o);
      else (MOD[b.t] || MOD.panneau)(m, o);
    }
    tpl = m.group(); tpl.userData.key = key; TPL.set(key, tpl);
  }
  const g = tpl.userData.moving ? cloneDeep(tpl) : tpl.clone();
  g.userData = Object.assign({}, tpl.userData);
  return g;
}
function cloneDeep(t) { const g = t.clone(true); g.traverse(o => { if (o.userData && o.userData.spin) o.userData = Object.assign({}, o.userData); }); return g; }

/* ================= Véhicules (dessinés une fois, répétés en masse) ================= */
function vehParts(kind) {
  // longueur selon x (avant = +x). Couleurs : 'B' = couleur de carrosserie, 'G' = vitres, sinon couleur fixe
  const P = [], box = (l, h, w, x, y, z, c, layer) => P.push({ g: new THREE.BoxGeometry(l, h, w), x, y: y + h / 2, z: z || 0, c, layer: layer || (c === 'B' ? 'b' : c === 'G' ? 'g' : 'd') });
  // profil de côté extrudé avec des arêtes arrondies : capot, pare-brise incliné, toit, coffre
  const ext = (pts, w, bev, c, layer) => {
    const sh = new THREE.Shape(pts.map(p => new THREE.Vector2(p[0], p[1])));
    const g = new THREE.ExtrudeGeometry(sh, { depth: Math.max(.002, w - 2 * bev), bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev * .7, bevelSegments: 2, curveSegments: 3 });
    g.translate(0, 0, -Math.max(.002, w - 2 * bev) / 2); g.computeVertexNormals();
    P.push({ g, x: 0, y: 0, z: 0, c, layer: layer || (c === 'B' ? 'b' : c === 'G' ? 'g' : 'd') });
  };
  const rbox = (l, h, w, x, y, c, bev) => ext([[x - l / 2, y], [x + l / 2, y], [x + l / 2, y + h], [x - l / 2, y + h]], w, bev || .012, c);
  const wheels = (L, W2, r, xs) => {
    for (const sx of xs || [-L * .3, L * .3]) for (const sz of [-1, 1]) {
      P.push({ g: new THREE.CylinderGeometry(r, r, .032, 12).rotateX(Math.PI / 2), x: sx, y: r, z: sz * W2 * .43, c: '#141518', layer: 'd' });
      P.push({ g: new THREE.CylinderGeometry(r * .55, r * .55, .034, 8).rotateX(Math.PI / 2), x: sx, y: r, z: sz * W2 * .43, c: '#9aa0a8', layer: 'd' });
    }
  };
  const lights = (L, W2, y) => { for (const sz of [-1, 1]) { box(.01, .022, .036, L / 2 + .002, y, sz * W2 * .32, '#fff6d8', 'l'); box(.01, .022, .036, -L / 2 - .002, y, sz * W2 * .32, '#ff2a2a', 'l'); } };
  let L = .44, W2 = .19;
  if (kind === 'bus') {
    L = 1.0; W2 = .25; rbox(L, .27, W2, 0, .035, 'B', .02); box(L - .08, .09, W2 + .006, -.01, .15, 0, 'G'); box(.012, .17, W2 * .9, L / 2 + .004, .1, 0, 'G'); box(L * .9, .012, W2 * .8, 0, .307, 0, '#c9ccd2');
    wheels(L, W2, .045, [-L * .32, L * .3]); lights(L, W2, .06);
  } else if (kind === 'camion' || kind === 'poubelle') {
    L = .75; W2 = .23;
    ext([[L / 2 - .2, .035], [L / 2, .035], [L / 2, .17], [L / 2 - .03, .25], [L / 2 - .2, .25]], W2, .014, 'B');
    box(.012, .08, W2 * .86, L / 2 - .012, .15, 0, 'G'); box(.1, .07, W2 + .004, L / 2 - .1, .16, 0, 'G');
    if (kind === 'camion') rbox(.52, .3, W2 + .01, -.12, .05, '#e6e3dc', .012); else rbox(.52, .27, W2 + .01, -.12, .05, '#3f8f4a', .016);
    wheels(L, W2, .042, [-.3, -.18, L * .3]); lights(L, W2, .07);
  } else if (kind === 'pompiers') {
    L = .72; W2 = .23; rbox(L, .2, W2, 0, .035, 'B', .016); box(.2, .1, W2 + .005, L / 2 - .12, .15, 0, 'G'); box(.5, .03, .08, -.1, .24, 0, '#c9ccd2');
    wheels(L, W2, .042); lights(L, W2, .07);
  } else if (kind === 'utilitaire' || kind === 'ambulance') {
    L = .5; W2 = .2;
    ext([[-L / 2, .035], [L / 2, .035], [L / 2, .11], [L / 2 - .07, .2], [L / 2 - .12, .24], [-L / 2, .24]], W2, .014, 'B');
    ext([[L / 2 - .02, .12], [L / 2 - .075, .195], [L / 2 - .12, .225], [L / 2 - .15, .225], [L / 2 - .15, .12]], W2 + .006, .004, 'G');
    if (kind === 'ambulance') box(L - .04, .03, W2 + .01, -.01, .1, 0, '#d8352e');
    wheels(L, W2, .04); lights(L, W2, .07);
  } else {
    const suv = kind === 'suv', hatch = kind === 'citadine';
    L = suv ? .46 : hatch ? .38 : .44; W2 = suv ? .2 : .185;
    const h = L / 2, yb = suv ? .125 : .1, yr = suv ? .19 : .155, g0 = .035;
    // caisse : bas de caisse, capot plongeant, coffre (sauf citadine et 4x4 : hayon droit)
    const body = hatch ? [[-h, g0], [h, g0], [h, .07], [h * .72, .094], [h * .42, yb], [-h, yb], [-h, .07]]
      : suv ? [[-h, g0], [h, g0], [h, .09], [h * .78, .112], [h * .5, yb], [-h, yb], [-h, .08]]
        : [[-h, g0], [h, g0], [h, .068], [h * .7, .09], [h * .4, yb], [-h * .62, yb], [-h * .95, .096], [-h, .07]];
    ext(body, W2, .013, 'B');
    // vitres : pare-brise et lunette inclinés
    const gh = hatch ? [[-h * .96, yb - .004], [h * .4, yb - .004], [h * .1, yr], [-h * .88, yr]]
      : suv ? [[-h * .97, yb - .004], [h * .48, yb - .004], [h * .25, yr], [-h * .95, yr]]
        : [[-h * .62, yb - .004], [h * .4, yb - .004], [h * .1, yr], [-h * .38, yr]];
    ext(gh, W2 * .9, .006, 'G');
    const rf = [[gh[3][0] + .006, yr - .004], [gh[2][0] - .006, yr - .004], [gh[2][0] - .012, yr + .01], [gh[3][0] + .012, yr + .01]];
    ext(rf, W2 * .86, .004, 'B');
    if (kind === 'taxi') box(.07, .028, .05, (gh[2][0] + gh[3][0]) / 2, yr + .01, 0, '#ffd34d');
    if (kind === 'police') box(L - .03, .02, W2 + .008, 0, .062, 0, '#1f3a8a');
    wheels(L, W2, suv ? .042 : .037); lights(L, W2, .055);
  }
  return { P, L, W: W2 };
}
const VEH_GEO = {};
function vehGeo(kind) {
  if (VEH_GEO[kind]) return VEH_GEO[kind];
  const { P, L, W: W2 } = vehParts(kind), out = { b: [], d: [], l: [], g: [] }, col = new THREE.Color();
  for (const p of P) {
    const g = xform(p.g, p.x, p.y, p.z);
    if (p.layer !== 'b' && p.layer !== 'g') { col.set(p.c); const a = new Float32Array(g.attributes.position.count * 3); for (let i = 0; i < a.length; i += 3) { a[i] = col.r; a[i + 1] = col.g; a[i + 2] = col.b; } g.setAttribute('color', new THREE.BufferAttribute(a, 3)); }
    out[p.layer].push(g);
  }
  return (VEH_GEO[kind] = { b: mergeGeos(out.b), d: mergeGeos(out.d), g: mergeGeos(out.g), l: out.l.length ? mergeGeos(out.l) : null, L, W: W2 });
}
