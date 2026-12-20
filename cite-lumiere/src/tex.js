'use strict';
/* ================= Textures (dessinées par le code, rien à télécharger) ================= */
const TX = {};
let MAXANI = 4;
function mkCanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function ctex(c, rep, lin) {
  const t = new THREE.CanvasTexture(c);
  if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping;
  if (!lin) t.encoding = THREE.sRGBEncoding;
  t.anisotropy = MAXANI;
  (c.__t || (c.__t = [])).push(t);
  return t;
}
/* dessiné avant l'arrivée des photos : on redessine dès qu'elles sont là */
function photoLate(c, redraw) { if (PHOTO.ok) return; PHOTO.ready.then(() => { redraw(); for (const t of c.__t || []) t.needsUpdate = true; }); }
function speckle(g, w, h, amp, n, sz, seed) {
  const r = rng(seed || 7);
  for (let i = 0; i < n; i++) {
    const v = (r() - .5) * amp; g.fillStyle = v > 0 ? `rgba(255,255,255,${v})` : `rgba(0,0,0,${-v})`;
    const s = sz * (.4 + r()); g.fillRect(r() * w, r() * h, s, s);
  }
}
const sstep2 = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/* bruit doux qui se répète sans couture (grille de n cases) */
function tileNoise(S, n, seed) {
  const G = new Float32Array(n * n); for (let i = 0; i < n * n; i++) G[i] = hash2(i % n, (i / n) | 0, seed);
  const out = new Float32Array(S * S), sm = t => t * t * (3 - 2 * t);
  for (let y = 0; y < S; y++) { const fy = y / S * n, y0 = fy | 0, ty = sm(fy - y0), y1 = (y0 + 1) % n; for (let x = 0; x < S; x++) { const fx = x / S * n, x0 = fx | 0, tx = sm(fx - x0), x1 = (x0 + 1) % n; const a = G[y0 * n + x0], b = G[y0 * n + x1], c = G[y1 * n + x0], d = G[y1 * n + x1]; out[y * S + x] = (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty; } }
  return out;
}
/* motifs répétables (herbe, bitume, trottoir…) */
function patCanvas(k) {
  if (TX['p' + k]) return TX['p' + k];
  const c = mkCanvas(256, 256); patDraw(k, c); photoLate(c, () => patDraw(k, c));
  return (TX['p' + k] = c);
}
function patDraw(k, c) {
  const S = 256, g = c.getContext('2d'), r = rng(k.length * 17 + 3);
  const blot = (col, a, n, rmin, rmax) => { for (let i = 0; i < n; i++) { const x = r() * S, y = r() * S, rr = rmin + r() * (rmax - rmin); g.fillStyle = col; g.globalAlpha = a * (.4 + r() * .6); for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.beginPath(); g.ellipse(x + dx, y + dy, rr, rr * (.6 + r() * .5), r() * 3, 0, 7); g.fill(); } } g.globalAlpha = 1; };
  if (k === 'grass' || k === 'forest' || k === 'lawn') {
    const base = { grass: [86, 108, 54], forest: [60, 82, 40], lawn: [90, 116, 58] }[k], dry = [128, 126, 70], dark = [52, 72, 34];
    const n1 = tileNoise(S, 4, 11 + k.length), n2 = tileNoise(S, 9, 23 + k.length), n3 = tileNoise(S, 24, 37), n4 = tileNoise(S, 64, 41), im = g.createImageData(S, S), D = im.data;
    for (let i = 0; i < S * S; i++) {
      const a = n1[i] * .55 + n2[i] * .3 + n3[i] * .15, dk = sstep2(.58, .3, a) * .55, dr = sstep2(.55, .78, n2[i] * .6 + n1[i] * .4) * (k === 'forest' ? .2 : .45), f = .9 + n4[i] * .2;
      for (let c = 0; c < 3; c++) D[i * 4 + c] = ((base[c] * (1 - dr) + dry[c] * dr) * (1 - dk) + dark[c] * dk) * f;
      D[i * 4 + 3] = 255;
    }
    g.putImageData(im, 0, 0); speckle(g, S, S, .06, 2000, 1.5, 11); photoGrain(g, 'grass', 0, 0, S, S, 128, .75);
  } else if (k === 'asph') {
    g.fillStyle = '#545961'; g.fillRect(0, 0, S, S); blot('#4a4f57', .18, 12, 8, 30); photoGrain(g, 'asph', 0, 0, S, S, 128, .3); speckle(g, S, S, .08, 2000, 1.2, 5);
  } else if (k === 'walk') {
    g.fillStyle = '#d9d5cb'; g.fillRect(0, 0, S, S); photoGrain(g, 'pave', 0, 0, S, S, 128, .6); speckle(g, S, S, .04, 1000, 2, 9);
    g.strokeStyle = 'rgba(90,85,75,.14)'; g.lineWidth = 1.2; for (let i = 0; i <= S; i += 32) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, S); g.moveTo(0, i); g.lineTo(S, i); g.stroke(); }
  } else if (k === 'sand') {
    g.fillStyle = '#e7d3a0'; g.fillRect(0, 0, S, S); blot('#d8c088', .3, 20, 10, 30); speckle(g, S, S, .2, 3000, 1.5, 4);
  } else if (k === 'pave') {
    g.fillStyle = '#c9c3b6'; g.fillRect(0, 0, S, S);
    for (let y = 0; y < S; y += 16) for (let x = 0; x < S; x += 16) { g.fillStyle = shade('#c9c3b6', .9 + r() * .18); g.fillRect(x + 1, y + 1, 14, 14); }
    photoGrain(g, 'pave', 0, 0, S, S, 128, .7); speckle(g, S, S, .06, 1000, 1.5, 6);
  } else if (k === 'gravel') {
    g.fillStyle = '#b3a78f'; g.fillRect(0, 0, S, S); photoGrain(g, 'gravel', 0, 0, S, S, 96, 1); speckle(g, S, S, .2, 3000, 2.2, 8);
  } else if (k === 'dirt') {
    g.fillStyle = '#9b7a52'; g.fillRect(0, 0, S, S); blot('#7e6040', .35, 20, 8, 30); photoGrain(g, 'gravel', 0, 0, S, S, 128, .8); speckle(g, S, S, .15, 2000, 2, 2);
  } else if (k === 'parking') {
    g.fillStyle = '#55595f'; g.fillRect(0, 0, S, S); photoGrain(g, 'asph', 0, 0, S, S, 128, 1);
    g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 2.5; for (let x = 0; x < S; x += 32) { g.beginPath(); g.moveTo(x, 10); g.lineTo(x, 90); g.moveTo(x, 166); g.lineTo(x, 246); g.stroke(); }
  }
}
function patTex(k, rep) { const key = 'pt' + k; if (TX[key]) return TX[key]; const t = ctex(patCanvas(k), true); if (rep) t.repeat.set(rep, rep); return (TX[key] = t); }

/* relief : une image de hauteurs (gris) devient une carte de normales (le relief accroche la lumière) */
function normalFromHeight(src, k, S2) {
  const S = src.width, Hh = src.height, d = src.getContext('2d').getImageData(0, 0, S, Hh).data, c = mkCanvas(S, Hh), g = c.getContext('2d'), im = g.createImageData(S, Hh), D = im.data;
  const h = (x, y) => d[((((y % Hh) + Hh) % Hh) * S + (((x % S) + S) % S)) * 4] / 255;
  for (let y = 0; y < Hh; y++) for (let x = 0; x < S; x++) {
    const dx = (h(x + 1, y) - h(x - 1, y)) * k, dy = (h(x, y + 1) - h(x, y - 1)) * k, l = Math.hypot(dx, dy, 1), i = (y * S + x) * 4;
    D[i] = (-dx / l * .5 + .5) * 255; D[i + 1] = (dy / l * .5 + .5) * 255; D[i + 2] = (1 / l * .5 + .5) * 255; D[i + 3] = 255;
  }
  g.putImageData(im, 0, 0); return c;
}
/* hauteur tirée de la luminosité (tuiles, ardoises, gravier…) */
function lumHeight(src, blur) {
  const c = mkCanvas(src.width, src.height), g = c.getContext('2d');
  g.filter = 'grayscale(1)' + (blur ? ` blur(${blur}px)` : ''); g.drawImage(src, 0, 0); g.filter = 'none'; return c;
}
/* ---- façades : 4 travées x 4 étages par image ---- */
const FAC = {
  brique: { wall: '#8c4632', pat: 'brick', win: [.24, .2, .52, .56], frame: '#ddd5c6', glass: 'sky', sill: 1, cross: 1, lit: .45 },
  brique2: { wall: '#a0604a', pat: 'brick', win: [.24, .2, .52, .56], frame: '#e0dacd', glass: 'sky', sill: 1, cross: 1, lit: .45 },
  pierre: { wall: '#c6b28f', pat: 'stone', win: [.27, .12, .46, .72], frame: '#e0d8c8', glass: 'sky', sill: 1, cross: 1, balc: 1, lit: .5 },
  enduit: { wall: '#d2c3a6', pat: 'plaster', win: [.3, .22, .4, .5], frame: '#ffffff', glass: 'sky', sill: 1, shut: 1, lit: .45 },
  blanc: { wall: '#cfcbc2', pat: 'plaster', win: [.12, .22, .76, .5], frame: '#5a6068', glass: 'sky', band: '#d8d6d0', lit: .5 },
  beton: { wall: '#a09d95', pat: 'panel', win: [.1, .24, .8, .46], frame: '#3a3f46', glass: 'dark', band: '#9d9b94', lit: .5 },
  bureau: { wall: '#9aa0a8', pat: 'panel', win: [.06, .16, .88, .66], frame: '#2c3138', glass: 'sky', lit: .62, cool: 1 },
  verre: { wall: '#50708c', pat: 'curtain', glass: 'sky', lit: .6, cool: 1 },
  verre2: { wall: '#4f7d7a', pat: 'curtain', glass: 'teal', lit: .6, cool: 1 },
  verre3: { wall: '#45546b', pat: 'curtain', glass: 'dark', lit: .65, cool: 1 },
  verre4: { wall: '#9fb6c8', pat: 'curtain', glass: 'silver', lit: .6, cool: 1 },
  maison: { wall: '#d8c9ac', pat: 'siding', win: [.31, .26, .38, .42], frame: '#ffffff', glass: 'sky', shut: 1, lit: .5 },
  usine: { wall: '#7d4630', pat: 'brick', win: [.18, .12, .64, .34], frame: '#3a3f46', glass: 'dark', cross: 1, lit: .3 },
  metal: { wall: '#a3adb5', pat: 'metal', lit: 0 },
  vitrine: { wall: '#3b4048', pat: 'shop', glass: 'sky', lit: .9 },
  // façades en vraies photos (ambientCG, CC0) : nb travées et nf étages sur l'image ; pr / pc = où tombe le milieu du mur entre deux étages / deux fenêtres (en part d'étage / de travée, depuis le haut / la gauche de l'image)
  pBrique: { ph: 'F018A', nb: 6, nf: 6, pr: .52, pc: .5, wall: '#8c4632', lit: .45, fb: 'brique', gain: .92 },
  pBrique2: { ph: 'F020A', nb: 6, nf: 6, pr: .52, pc: .5, wall: '#8a5a48', lit: .45, fb: 'brique2', gain: .92 },
  pBeton: { ph: 'F019A', nb: 6, nf: 6, pr: .52, pc: .5, wall: '#8d8b86', lit: .5, fb: 'beton', gain: .95 },
  pBureau: { ph: 'F025A', nb: 12, nf: 12, pr: 0, pc: 0, wall: '#808389', lit: .6, cool: 1, fb: 'bureau', gain: 1.05 },
  pVerre: { ph: 'F006', nb: 14, nf: 8, pr: 0, pc: 0, wall: '#8fa8a8', lit: .6, cool: 1, mask: 'lum', glass: 1, fb: 'verre4', gain: .9 },
  pTour1: { ph: 'F021A', nb: 16, nf: 12, pr: 0, pc: 0, wall: '#8a8170', lit: .5, fb: 'verre', gain: 1 },
  pTour2: { ph: 'F022A', nb: 12, nf: 12, pr: 0, pc: 0, wall: '#6e6058', lit: .5, fb: 'verre3', gain: 1.05 },
  pTour3: { ph: 'F024A', nb: 8, nf: 12, pr: 0, pc: 0, wall: '#73777d', lit: .5, cool: 1, fb: 'verre2', gain: 1.05 }
};
/* façade photo : couleur, relief et brillance viennent de la photo ; les fenêtres allumées la nuit sont déduites de la photo
   (les vitres sont les zones lisses de la carte de brillance), une fenêtre sur deux environ, au hasard */
function facPhotoTex(key, F, col) {
  const P = PHOTO.img, ci = P[F.ph + '_c'], ni = P[F.ph + '_n'], ri = P[F.ph + '_r'];
  if (!ci || !ni || !ri) return null;
  const mk = (im, lin) => { const t = new THREE.Texture(im); t.wrapS = t.wrapT = THREE.RepeatWrapping; if (!lin) t.encoding = THREE.sRGBEncoding; t.anisotropy = MAXANI; t.needsUpdate = true; return t; };
  const S = 256, e = mkCanvas(S, S), ge = e.getContext('2d');
  ge.drawImage(F.mask === 'lum' ? ci : ri, 0, 0, S, S);
  const d = ge.getImageData(0, 0, S, S), a = d.data, r = rng(key.length * 131 + 7);
  const pf = S / F.nf, pb = S / F.nb, lit = {};
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const o = (y * S + x) * 4, v = (a[o] * .3 + a[o + 1] * .55 + a[o + 2] * .15) / 255;
    const m = F.mask === 'lum' ? clamp((.62 - v) / .12, 0, 1) : clamp((.34 - v) / .12, 0, 1);
    const j = Math.floor(y / pf - F.pr), i = Math.floor(x / pb - F.pc), k = ((j % F.nf) + F.nf) % F.nf * 64 + ((i % F.nb) + F.nb) % F.nb;
    let L = lit[k]; if (L === undefined) { L = lit[k] = r() < F.lit ? [r() < .08 ? [150, 180, 255] : F.cool && r() < .6 ? [255, 240, 215] : [255, 190, 110], .28 + r() * .42] : 0; }
    if (!L || !m) { a[o] = a[o + 1] = a[o + 2] = 0; continue; }
    const g = m * L[1] * (.75 + .25 * (1 - (y / pf - F.pr - j))); // un peu plus clair en bas de la fenêtre (lampes, sol éclairé)
    a[o] = L[0][0] * g; a[o + 1] = L[0][1] * g; a[o + 2] = L[0][2] * g; a[o + 3] = 255;
  }
  ge.putImageData(d, 0, 0);
  const T = { map: mk(ci), nor: mk(ni, true), rough: mk(ri, true), emi: ctex(e, true), photo: true, gain: F.gain || 1 };
  // une image = nf étages en hauteur ; en largeur on garde les vraies proportions de la photo
  const ry = 4 / F.nf, rx = ry * BW / FH, oy = ((-F.pr / F.nf) % 1 + 1) % 1, ox = F.pc / F.nb;
  for (const t of [T.map, T.nor, T.rough, T.emi]) { t.repeat.set(rx, ry); t.offset.set(ox, oy); }
  if (col) { const c = new THREE.Color(col), w = new THREE.Color(F.wall); T.tint = new THREE.Color(clamp(c.r / w.r, .6, 1.5), clamp(c.g / w.g, .6, 1.5), clamp(c.b / w.b, .6, 1.5)).lerp(new THREE.Color(1, 1, 1), .4); }
  return T;
}
function glassFill(g, x, y, w, h, kind, r) {
  const gr = g.createLinearGradient(x, y, x + w * .3, y + h);
  const C = { sky: ['#7d8d99', '#46525d', '#232b33'], dark: ['#4a5560', '#262f38', '#151b21'], teal: ['#6f8f8b', '#3a5f5c', '#1d3534'], silver: ['#a6b0b8', '#6d7b86', '#414c56'] }[kind] || ['#7d8d99', '#46525d', '#232b33'];
  gr.addColorStop(0, C[0]); gr.addColorStop(.45, C[1]); gr.addColorStop(1, C[2]);
  g.fillStyle = gr; g.fillRect(x, y, w, h);
  if (r() < .35) { g.fillStyle = 'rgba(240,225,200,.55)'; g.fillRect(x, y, w, h * (.25 + r() * .3)); } // rideaux
  g.fillStyle = 'rgba(255,255,255,.05)'; g.beginPath(); g.moveTo(x + w * .15, y + h); g.lineTo(x + w * .55, y); g.lineTo(x + w * .75, y); g.lineTo(x + w * .35, y + h); g.fill(); // le vrai reflet vient du ciel
}
function facadeTex(key, col) {
  const id = 'f' + key + (col || '');
  if (TX[id]) return TX[id];
  if (FAC[key].ph) return (TX[id] = facPhotoTex(key, FAC[key], col) || facadeTex(FAC[key].fb, col));
  const F = Object.assign({}, FAC[key]); if (col) F.wall = col;
  const S = 256, Cl = 64, c = mkCanvas(S, S), g = c.getContext('2d'), e = mkCanvas(S, S), ge = e.getContext('2d');
  // relief (hauteurs : 128 = mur, plus clair = en saillie, plus sombre = en creux) et rugosité (clair = mat, sombre = lisse et brillant)
  const hc = mkCanvas(S, S), hg = hc.getContext('2d'), rc = mkCanvas(S, S), rg = rc.getContext('2d');
  const H = (x, y, w, h, v) => { hg.fillStyle = `rgb(${v},${v},${v})`; hg.fillRect(x, y, w, h); };
  const R = (x, y, w, h, v) => { rg.fillStyle = `rgb(${v},${v},${v})`; rg.fillRect(x, y, w, h); };
  const r = rng(key.length * 97 + (col ? parseInt(col.slice(1), 16) % 999 : 0));
  ge.fillStyle = '#000'; ge.fillRect(0, 0, S, S); H(0, 0, S, S, 128); R(0, 0, S, S, F.pat === 'metal' ? 120 : 235);
  g.fillStyle = F.wall; g.fillRect(0, 0, S, S);
  if (F.pat === 'brick') {
    for (let y = 0; y < S; y += 4) for (let x = -8 + ((y / 4) % 2) * 4; x < S; x += 8) { g.fillStyle = shade(F.wall, .86 + r() * .26); g.fillRect(x, y, 7.2, 3.3); }
    for (let y = 0; y < S; y += 4) { H(0, y + 3.3, S, .7, 92); for (let x = -8 + ((y / 4) % 2) * 4; x < S; x += 8) H(x + 7.2, y, .8, 4, 92); }
  } else if (F.pat === 'stone') {
    speckle(g, S, S, .08, 1800, 2, 3); g.fillStyle = 'rgba(120,100,70,.18)'; for (let y = 0; y < S; y += 10.67) { g.fillRect(0, y, S, 1); H(0, y, S, 1, 96); }
  } else if (F.pat === 'plaster') speckle(g, S, S, .07, 2000, 2, 4);
  else if (F.pat === 'panel') { speckle(g, S, S, .08, 1500, 2, 5); g.fillStyle = 'rgba(0,0,0,.18)'; for (let i = 0; i < S; i += Cl) { g.fillRect(i, 0, 1.5, S); g.fillRect(0, i, S, 1.5); H(i, 0, 1.5, S, 80); H(0, i, S, 1.5, 80); } }
  else if (F.pat === 'siding') { for (let y = 0; y < S; y += 5.33) { g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(0, y, S, 1.2); g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(0, y + 1.2, S, 1); const gr = hg.createLinearGradient(0, y, 0, y + 5.33); gr.addColorStop(0, '#6a6a6a'); gr.addColorStop(1, '#a0a0a0'); hg.fillStyle = gr; hg.fillRect(0, y, S, 5.33); } }
  else if (F.pat === 'metal') { for (let x = 0; x < S; x += 6) { g.fillStyle = 'rgba(255,255,255,.16)'; g.fillRect(x, 0, 2, S); g.fillStyle = 'rgba(0,0,0,.16)'; g.fillRect(x + 3, 0, 2, S); H(x, 0, 3, S, 170); H(x + 3, 0, 3, S, 90); } speckle(g, S, S, .08, 800, 3, 6); }
  // grain photo du matériau + salissures douces (plus de mur « carton » tout lisse)
  const GR = { brick: ['brick', 64, .8], stone: ['stucco', 128, .45], plaster: ['plaster', 128, .5], panel: ['concrete', 128, .6], siding: ['plaster', 128, .3], metal: ['iron', 64, .6] }[F.pat];
  if (GR) { photoGrain(g, GR[0], 0, 0, S, S, GR[1], GR[2]); photoGrain(g, 'concrete', 0, 0, S, S, 256, .45, 'soft-light'); photoGrain(hg, GR[0], 0, 0, S, S, GR[1], .35); }
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) {
    const x0 = i * Cl, y0 = j * Cl;
    if (F.pat === 'curtain') {
      glassFill(g, x0, y0, Cl, Cl, F.glass, r); H(x0, y0, Cl, Cl, 70); R(x0, y0, Cl, Cl, 14);
      g.fillStyle = shade(F.wall, .55); g.fillRect(x0, y0 + Cl - 9, Cl, 9); H(x0, y0 + Cl - 9, Cl, 9, 120); R(x0, y0 + Cl - 9, Cl, 9, 60); // allège entre étages
      g.fillStyle = 'rgba(30,40,50,.6)'; g.fillRect(x0, y0, 2, Cl); for (const fx of [.25, .5, .75]) g.fillRect(x0 + Cl * fx, y0, 1, Cl - 9); H(x0, y0, 2.5, Cl, 170); for (const fx of [.25, .5, .75]) H(x0 + Cl * fx, y0, 1.4, Cl - 9, 150); R(x0, y0, 2.5, Cl, 90);
      for (let h = 0; h < 2; h++) if (r() < F.lit) { const lg = ge.createLinearGradient(0, y0, 0, y0 + Cl); lg.addColorStop(0, r() < .3 ? '#e8f0ff' : '#ffe2b0'); lg.addColorStop(1, '#b8864a'); ge.fillStyle = lg; ge.globalAlpha = .35 + r() * .5; ge.fillRect(x0 + 2 + h * Cl / 2, y0 + 2, Cl / 2 - 3, Cl - 12); ge.globalAlpha = 1; }
      continue;
    }
    if (F.pat === 'shop') {
      glassFill(g, x0 + 3, y0 + 10, Cl - 6, Cl - 12, 'sky', r); H(x0 + 3, y0 + 10, Cl - 6, Cl - 12, 60); R(x0 + 3, y0 + 10, Cl - 6, Cl - 12, 16);
      g.fillStyle = 'rgba(255,240,210,.35)'; g.fillRect(x0 + 3, y0 + Cl - 22, Cl - 6, 20);
      g.fillStyle = '#2a2f36'; g.fillRect(x0, y0, Cl, 10); g.fillRect(x0, y0, 3, Cl); g.fillRect(x0 + Cl - 3, y0, 3, Cl); H(x0, y0, Cl, 10, 160); H(x0, y0, 3, Cl, 160); H(x0 + Cl - 3, y0, 3, Cl, 160);
      ge.fillStyle = '#ffe2a8'; ge.globalAlpha = .8; ge.fillRect(x0 + 3, y0 + 10, Cl - 6, Cl - 12); ge.globalAlpha = 1;
      continue;
    }
    if (!F.win) continue;
    if (F.band) { g.fillStyle = F.band; g.fillRect(x0, y0 + Cl - 8, Cl, 8); H(x0, y0 + Cl - 8, Cl, 8, 165); H(x0, y0 + Cl - 8, Cl, 1.5, 200); }
    const [wx, wy, ww, wh] = F.win, X = x0 + wx * Cl, Y = y0 + wy * Cl, Wd = ww * Cl, Ht = wh * Cl;
    if (F.shut) { const sc = ['#3e6e8e', '#5b7f4a', '#8a3d3d', '#6c6c6c', '#3f5f8f'][Math.floor(r() * 5)]; g.fillStyle = sc; g.fillRect(X - Wd * .42, Y, Wd * .4, Ht); g.fillRect(X + Wd * 1.02, Y, Wd * .4, Ht); g.fillStyle = 'rgba(0,0,0,.2)'; for (let k = 0; k < Ht; k += 4) { g.fillRect(X - Wd * .42, Y + k, Wd * .4, 1); g.fillRect(X + Wd * 1.02, Y + k, Wd * .4, 1); } H(X - Wd * .42, Y, Wd * .4, Ht, 165); H(X + Wd * 1.02, Y, Wd * .4, Ht, 165); for (let k = 0; k < Ht; k += 4) { H(X - Wd * .42, Y + k, Wd * .4, 1, 140); H(X + Wd * 1.02, Y + k, Wd * .4, 1, 140); } R(X - Wd * .42, Y, Wd * .4, Ht, 170); R(X + Wd * 1.02, Y, Wd * .4, Ht, 170); }
    g.fillStyle = F.frame; g.fillRect(X - 2.5, Y - 2.5, Wd + 5, Ht + 5); H(X - 3.5, Y - 3.5, Wd + 7, Ht + 7, 110); H(X - 2.5, Y - 2.5, Wd + 5, Ht + 5, 150); R(X - 2.5, Y - 2.5, Wd + 5, Ht + 5, 120);
    glassFill(g, X, Y, Wd, Ht, F.glass, r); H(X, Y, Wd, Ht, 38); R(X, Y, Wd, Ht, 12);
    if (F.cross) { g.fillStyle = F.frame; g.fillRect(X + Wd / 2 - 1.2, Y, 2.4, Ht); g.fillRect(X, Y + Ht * .38, Wd, 2.2); H(X + Wd / 2 - 1.2, Y, 2.4, Ht, 120); H(X, Y + Ht * .38, Wd, 2.2, 120); R(X + Wd / 2 - 1.2, Y, 2.4, Ht, 120); R(X, Y + Ht * .38, Wd, 2.2, 120); }
    if (F.sill) { g.fillStyle = shade(F.frame, .9); g.fillRect(X - 4, Y + Ht + 2, Wd + 8, 3.5); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(X - 4, Y + Ht + 5.5, Wd + 8, 1.5); H(X - 4, Y + Ht + 2, Wd + 8, 3.5, 200); H(X - 4, Y + Ht + 2, Wd + 8, 1, 230); }
    if (F.pat !== 'metal') { const sy = Y + Ht + (F.sill ? 7 : 3), sg = g.createLinearGradient(0, sy, 0, sy + 20); sg.addColorStop(0, 'rgba(45,38,30,.2)'); sg.addColorStop(1, 'rgba(45,38,30,0)'); g.fillStyle = sg; g.fillRect(X + Wd * .1, sy, Wd * .8, 20); } // coulures sous les fenêtres
    g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(X, Y, Wd, 3); g.fillRect(X, Y, 2.5, Ht); // ombre de l'embrasure (fenêtre en retrait)
    if (F.balc && (j === 1 || j === 3)) { g.fillStyle = '#2b2b2e'; g.fillRect(x0 + 2, Y + Ht - 10, Cl - 4, 2); for (let k = x0 + 4; k < x0 + Cl - 2; k += 3.2) g.fillRect(k, Y + Ht - 10, 1, 11); g.fillRect(x0 + 2, Y + Ht + 1, Cl - 4, 2); H(x0 + 2, Y + Ht - 10, Cl - 4, 2, 220); H(x0 + 2, Y + Ht + 1, Cl - 4, 2, 220); R(x0 + 2, Y + Ht - 10, Cl - 4, 13, 110); }
    if (r() < F.lit) { const lc = F.cool ? ['#fff1d0', '#ffffff'] : ['#ffc46a', '#ffe0a0']; const lg = ge.createLinearGradient(0, Y, 0, Y + Ht); lg.addColorStop(0, lc[1]); lg.addColorStop(1, lc[0]); ge.fillStyle = lg; ge.globalAlpha = .6 + r() * .4; ge.fillRect(X, Y, Wd, Ht); ge.globalAlpha = 1; }
  }
  // traces de pluie et poussière : le haut des étages plus propre, des coulures verticales douces
  if (F.pat !== 'curtain' && F.pat !== 'shop') {
    for (let i = 0; i < 26; i++) { const x = r() * S, w = 2 + r() * 10, y = r() * S, h = 20 + r() * 90, sg = g.createLinearGradient(0, y, 0, y + h); sg.addColorStop(0, 'rgba(40,36,30,.1)'); sg.addColorStop(1, 'rgba(40,36,30,0)'); g.fillStyle = sg; g.fillRect(x, y, w, h); }
  }
  const t = ctex(c, true), te = ctex(e, true), tn = ctex(normalFromHeight(hc, 5), true, true), tr = ctex(rc, true, true);
  return (TX[id] = { map: t, emi: te, nor: tn, rough: tr });
}
/* ---- toits ---- */
function roofTex(k) {
  const id = 'r' + k; if (TX[id]) return TX[id];
  const S = 128, c = mkCanvas(S, S), g = c.getContext('2d'), r = rng(k.length * 13);
  if (k === 'gravier') {
    g.fillStyle = '#727476'; g.fillRect(0, 0, S, S); speckle(g, S, S, .3, 2500, 1.8, 3);
    for (let i = 0; i < 7; i++) { const x = r() * S, y = r() * S, rr = 10 + r() * 26, gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, `rgba(${r() < .5 ? '30,32,34' : '150,150,146'},.22)`); gr.addColorStop(1, 'rgba(0,0,0,0)'); for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.save(); g.translate(dx, dy); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); g.restore(); } }
    g.fillStyle = 'rgba(25,27,30,.35)'; for (let y = 0; y < S; y += 32) g.fillRect(0, y, S, 1.5); // lés de la membrane
  }
  else if (k === 'tuiles') { g.fillStyle = '#b5543a'; g.fillRect(0, 0, S, S); for (let y = 0; y < S; y += 8) for (let x = (y / 8 % 2) * 5; x < S; x += 10) { const gr = g.createLinearGradient(x, 0, x + 10, 0); gr.addColorStop(0, shade('#b5543a', .75 + r() * .1)); gr.addColorStop(.5, shade('#c86a4a', 1 + r() * .12)); gr.addColorStop(1, shade('#b5543a', .7)); g.fillStyle = gr; g.fillRect(x, y, 10, 8); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(x, y + 7, 10, 1); } }
  else if (k === 'ardoiseB') { const bc = '#3e5f8c'; g.fillStyle = bc; g.fillRect(0, 0, S, S); for (let y = 0; y < S; y += 6) for (let x = (y / 6 % 2) * 4; x < S; x += 8) { g.fillStyle = shade(bc, .85 + r() * .3); g.fillRect(x, y, 7.4, 5.4); } }
  else if (k === 'toleR') { const bc = '#7a4a2a'; g.fillStyle = bc; g.fillRect(0, 0, S, S); for (let x = 0; x < S; x += 6) { g.fillStyle = 'rgba(255,220,180,.16)'; g.fillRect(x, 0, 2, S); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(x + 3, 0, 2, S); } }
  else if (k[0] === '#') { g.fillStyle = k; g.fillRect(0, 0, S, S); speckle(g, S, S, .12, 1200, 1.4, 5); g.strokeStyle = 'rgba(255,255,255,.22)'; g.lineWidth = 2; for (let i = 0; i <= S; i += 32) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, S); g.stroke(); } }
  else if (k === 'ardoise') { g.fillStyle = '#4c5563'; g.fillRect(0, 0, S, S); for (let y = 0; y < S; y += 6) for (let x = (y / 6 % 2) * 4; x < S; x += 8) { g.fillStyle = shade('#4c5563', .85 + r() * .3); g.fillRect(x, y, 7.4, 5.4); } }
  else if (k === 'zinc') { g.fillStyle = '#8796a6'; g.fillRect(0, 0, S, S); for (let x = 0; x < S; x += 8) { g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x, 0, 1.5, S); g.fillStyle = 'rgba(0,0,0,.2)'; g.fillRect(x + 1.5, 0, 1.5, S); } speckle(g, S, S, .06, 400, 3, 2); }
  else if (k === 'vert') { g.drawImage(patCanvas('lawn'), 0, 0, S, S); }
  else if (k === 'tole') { g.fillStyle = '#9aa3ab'; g.fillRect(0, 0, S, S); for (let x = 0; x < S; x += 6) { g.fillStyle = 'rgba(255,255,255,.2)'; g.fillRect(x, 0, 2, S); g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(x + 3, 0, 2, S); } }
  else if (k === 'solaire') { g.fillStyle = '#1d3358'; g.fillRect(0, 0, S, S); g.strokeStyle = 'rgba(180,200,230,.5)'; g.lineWidth = 1; for (let i = 0; i <= S; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, S); g.moveTo(0, i); g.lineTo(S, i); g.stroke(); } const gr = g.createLinearGradient(0, 0, S, S); gr.addColorStop(0, 'rgba(255,255,255,.18)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, S, S); }
  else if (k === 'helipad') { g.fillStyle = '#5b6068'; g.fillRect(0, 0, S, S); g.strokeStyle = '#ffd34d'; g.lineWidth = 6; g.beginPath(); g.arc(64, 64, 48, 0, 7); g.stroke(); g.fillStyle = '#fff'; g.font = '900 60px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('H', 64, 68); }
  const RG = { gravier: ['gravel', 64, 1], tuiles: ['tiles', 64, .75], ardoise: ['slate', 64, .75], ardoiseB: ['slate', 32, .35], zinc: ['iron', 64, .45], tole: ['iron', 64, .55], toleR: ['iron', 64, .55] }[k] || (k[0] === '#' ? ['concrete', 128, .6] : null);
  if (RG) photoGrain(g, RG[0], 0, 0, S, S, RG[1], RG[2]);
  const t = ctex(c, true); t.userData = { nor: ctex(normalFromHeight(lumHeight(c, .6), k === 'tuiles' || k === 'ardoise' || k === 'ardoiseB' ? 7 : 3.5), true, true) };
  return (TX[id] = t);
}
/* ---- feuillage : des centaines de petites feuilles dessinées, avec des trous (on voit à travers, comme un vrai arbre) ---- */
function leafTex(kind) {
  const id = 'leaf' + (kind || ''); if (TX[id]) return TX[id];
  const S = 256, c = mkCanvas(S, S), g = c.getContext('2d'), r = rng(kind === 'pin' ? 77 : 33), pin = kind === 'pin';
  const n = pin ? 2700 : 2300;
  for (let i = 0; i < n; i++) {
    const x = r() * S, y = r() * S, a = pin ? (r() - .5) * 1.2 + Math.PI / 2 : r() * 6.28, l = pin ? 6 + r() * 7 : 3.5 + r() * 5, w = pin ? .9 + r() * .7 : l * (.42 + r() * .22);
    const v = .5 + r() * .5;
    g.fillStyle = `hsl(${(pin ? 105 : 82) + (r() - .5) * 22}, ${14 + r() * 22}%, ${Math.round(v * 74)}%)`;
    for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.beginPath(); g.ellipse(x + dx, y + dy, l, w, a, 0, 7); g.fill(); }
  }
  const t = ctex(c, true); return (TX[id] = t);
}
/* ---- enseignes ---- */
function signTex(txt, bg, fg) {
  const id = 's' + txt + bg; if (TX[id]) return TX[id];
  const c = mkCanvas(256, 64), g = c.getContext('2d');
  g.fillStyle = bg; g.fillRect(0, 0, 256, 64); g.fillStyle = 'rgba(255,255,255,.15)'; g.fillRect(0, 0, 256, 6);
  g.fillStyle = fg || '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  let fs = 40; g.font = `800 ${fs}px Inter,sans-serif`; while (g.measureText(txt).width > 236 && fs > 14) { fs -= 2; g.font = `800 ${fs}px Inter,sans-serif`; }
  g.fillText(txt, 128, 34);
  const t = ctex(c); return (TX[id] = t);
}
function stripeTex(a, b) {
  const id = 'st' + a + b; if (TX[id]) return TX[id];
  const c = mkCanvas(64, 16), g = c.getContext('2d');
  for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? b : a; g.fillRect(i * 8, 0, 8, 16); }
  return (TX[id] = ctex(c, true));
}
function flagTex() {
  if (TX.flag) return TX.flag;
  const c = mkCanvas(48, 32), g = c.getContext('2d');
  g.fillStyle = '#1f4fa8'; g.fillRect(0, 0, 16, 32); g.fillStyle = '#fff'; g.fillRect(16, 0, 16, 32); g.fillStyle = '#d8283a'; g.fillRect(32, 0, 16, 32);
  return (TX.flag = ctex(c));
}
function softDot() {
  if (TX.dot) return TX.dot;
  const c = mkCanvas(64, 64), g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.5, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return (TX.dot = ctex(c));
}
function waterTex() {
  if (TX.water) return TX.water;
  const S = 256, c = mkCanvas(S, S), g = c.getContext('2d'), r = rng(42);
  g.fillStyle = '#2c86c4'; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 260; i++) { const x = r() * S, y = r() * S, w = 8 + r() * 26; g.strokeStyle = r() < .5 ? 'rgba(255,255,255,.16)' : 'rgba(10,40,90,.18)'; g.lineWidth = 1 + r() * 1.5; for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.beginPath(); g.moveTo(x + dx, y + dy); g.quadraticCurveTo(x + dx + w / 2, y + dy - 3, x + dx + w, y + dy); g.stroke(); } }
  return (TX.water = ctex(c, true));
}

/* ---- sol d'un quartier (8 x 8 cases) : herbe, routes, trottoirs ---- */
const GPX = 64; // pixels par case
function groundRoadAt(x, y) { if (isHW(x, y)) return true; return inMap(x, y) && W.road[idx(x, y)] && (W.blocks[blockOf(x, y)] || W.visit); }
/* contour d'une case de route, rentré de e pixels : coins extérieurs arrondis (virages, impasses),
   coins intérieurs en quart de cercle (bordures de carrefour). e = 0 : trottoir, e = sw : chaussée */
function roadPath(g, P, e, n, ee, s, w) {
  const R = P / 2, open = [w, n, ee, s, w], pts = [], A = 7;
  for (let c = 0; c < 4; c++) { // coins : haut-gauche, haut-droit, bas-droit, bas-gauche
    const a = open[c], b = open[c + 1], loc = [];
    if (a && b) for (let k = 0; k <= A; k++) { const t = Math.PI / 2 * (1 - k / A); loc.push([e * Math.cos(t), e * Math.sin(t)]); }
    else if (!a && !b) for (let k = 0; k <= A; k++) { const t = Math.PI * (1 + .5 * k / A), r = R - e; loc.push([R + r * Math.cos(t), R + r * Math.sin(t)]); }
    else loc.push(a ? [0, e] : [e, 0]);
    for (const [x0, y0] of loc) { let x1 = x0, y1 = y0; for (let k = 0; k < c; k++) { const t = x1; x1 = P - y1; y1 = t; } pts.push(x1, y1); }
  }
  g.beginPath(); g.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) g.lineTo(pts[i], pts[i + 1]); g.closePath();
}
function drawRoadTile(g, px, py, x, y) {
  const n = groundRoadAt(x, y - 1), e = groundRoadAt(x + 1, y), s = groundRoadAt(x, y + 1), w = groundRoadAt(x - 1, y);
  const P = GPX, sw = Math.round(P * .17), cnt = n + e + s + w, R = P / 2;
  if (KIT.ok && KIT.road && kRoadTile(g, px, py, n, e, s, w)) return;
  g.save(); g.translate(px, py);
  // trottoir clair, liseré plus foncé côté pelouse
  g.fillStyle = 'rgba(120,124,112,.55)'; roadPath(g, P, 0, n, e, s, w); g.fill();
  g.fillStyle = g.walkPat; roadPath(g, P, 1.6, n, e, s, w); g.fill();
  // bordure blanche, puis la chaussée
  g.fillStyle = '#eceae4'; roadPath(g, P, sw - 2.6, n, e, s, w); g.fill();
  g.fillStyle = g.asphPat; roadPath(g, P, sw, n, e, s, w); g.fill();
  const straight = cnt === 2 && ((n && s) || (e && w)), turn = cnt === 2 && !straight;
  // usure des voies (lignes droites)
  if (straight) {
    g.fillStyle = 'rgba(30,32,36,.14)';
    if (n) { g.fillRect(P * .3, 0, 5, P); g.fillRect(P * .62, 0, 5, P); } else { g.fillRect(0, P * .3, P, 5); g.fillRect(0, P * .62, P, 5); }
  }
  // marquages
  g.fillStyle = 'rgba(255,255,255,.88)'; g.strokeStyle = 'rgba(255,255,255,.88)';
  if (straight && n) { for (let k = (y * P) % 20; k < P; k += 20) g.fillRect(R - 1.2, k, 2.4, 10); }
  else if (straight) { for (let k = (x * P) % 20; k < P; k += 20) g.fillRect(k, R - 1.2, 10, 2.4); }
  else if (turn) { // virage : ligne pointillée courbe, centrée sur le coin intérieur
    const cx = e ? P : 0, cy = n ? 0 : P, mid = Math.atan2(R - cy, R - cx); g.lineWidth = 2.4; g.setLineDash([10, 10]);
    g.beginPath(); g.arc(cx, cy, R, mid - Math.PI / 4, mid + Math.PI / 4);
    g.stroke(); g.setLineDash([]);
  } else if (cnt >= 3) {
    const zebra = (vert, a0) => { for (let k = sw + 4; k < P - sw - 4; k += 7) vert ? g.fillRect(k, a0, 4, 9) : g.fillRect(a0, k, 9, 4); };
    if (n) zebra(true, 1); if (s) zebra(true, P - 10); if (w) zebra(false, 1); if (e) zebra(false, P - 10);
  }
  if (cnt >= 1 && hash2(x, y, 9) < .2) { g.fillStyle = 'rgba(25,25,28,.45)'; g.beginPath(); g.arc(P * .45, P * .55, 3, 0, 7); g.fill(); }
  g.restore();
}
/* emplacement des lampadaires (et arbres d'alignement) sur une case de route */
function roadProps(x, y) {
  const n = groundRoadAt(x, y - 1), e = groundRoadAt(x + 1, y), s = groundRoadAt(x, y + 1), w = groundRoadAt(x - 1, y), cnt = n + e + s + w;
  const out = [];
  if (cnt >= 3) { if (cnt === 4) out.push({ k: 'feu', x: x + .1, y: y + .1, r: 0 }, { k: 'feu', x: x + .9, y: y + .9, r: Math.PI }); return out; }
  const ns = (n || s) && !(e || w), ew = (e || w) && !(n || s);
  if (!ns && !ew) return out;
  const side = hash2(x, y, 3) < .5 ? .1 : .9, alt = (x + y) % 2;
  if (ns) { if (alt === 0) out.push({ k: 'lampe', x: x + side, y: y + .5, r: side < .5 ? 0 : Math.PI }); else if (hash2(x, y, 5) < .55) out.push({ k: 'arbre', x: x + (side < .5 ? .9 : .1), y: y + .5 }); }
  if (ew) { if (alt === 0) out.push({ k: 'lampe', x: x + .5, y: y + side, r: side < .5 ? -Math.PI / 2 : Math.PI / 2 }); else if (hash2(x, y, 5) < .55) out.push({ k: 'arbre', x: x + .5, y: y + (side < .5 ? .9 : .1) }); }
  return out;
}
function drawGroundBlock(c, bx, by) {
  const g = c.getContext('2d'), k = by * NB + bx, own = W.visit ? !!W.blocks[k] : !!W.blocks[k], S = c.width, P = S / BS;
  g.setTransform(1, 0, 0, 1, 0, 0);
  if (!g.grassPat) { g.grassPat = g.createPattern(patCanvas('grass'), 'repeat'); g.forestPat = g.createPattern(patCanvas('forest'), 'repeat'); g.asphPat = g.createPattern(patCanvas('asph'), 'repeat'); g.walkPat = g.createPattern(patCanvas('walk'), 'repeat'); }
  // herbe : la même couleur et le même grain que la campagne autour (aucune couture)
  g.imageSmoothingEnabled = true; g.drawImage(groundBase(bx, by, own), -S / 64, -S / 64, S * 33 / 32, S * 33 / 32);
  if (!g.detPat) g.detPat = g.createPattern(detailMul(), 'repeat');
  g.save(); g.globalCompositeOperation = 'multiply'; g.setTransform(7 * P / 256, 0, 0, -7 * P / 256, -P * bx * BS, -P * by * BS); g.fillStyle = g.detPat; g.fillRect(-1e5, -1e5, 2e5, 2e5); g.restore();
  if (own) {
    g.save(); g.scale(P / GPX, P / GPX);
    for (let y = by * BS; y < by * BS + BS; y++) for (let x = bx * BS; x < bx * BS + BS; x++) if (W.road[idx(x, y)]) drawRoadTile(g, (x - bx * BS) * GPX, (y - by * BS) * GPX, x, y);
    g.restore();
  } else {
    // terrain à acheter : l'herbe vient déjà de la campagne (bois, chemins de terre)
    g.save(); g.scale(P / GPX, P / GPX);
    for (let y = by * BS; y < by * BS + BS; y++) for (let x = bx * BS; x < bx * BS + BS; x++) if (isHW(x, y)) drawRoadTile(g, (x - bx * BS) * GPX, (y - by * BS) * GPX, x, y);
    g.restore();
    // limite de la ville : seulement le long des terrains déjà à toi
    g.strokeStyle = 'rgba(255,255,255,.6)'; g.lineWidth = 4; g.setLineDash([14, 10]); g.beginPath();
    if (ownedBlock(bx - 1, by)) { g.moveTo(2, 0); g.lineTo(2, S); }
    if (ownedBlock(bx + 1, by)) { g.moveTo(S - 2, 0); g.lineTo(S - 2, S); }
    if (ownedBlock(bx, by - 1)) { g.moveTo(0, 2); g.lineTo(S, 2); }
    if (ownedBlock(bx, by + 1)) { g.moveTo(0, S - 2); g.lineTo(S, S - 2); }
    g.stroke(); g.setLineDash([]);
  }
}
/* halos des lampadaires la nuit */
function drawGlowBlock(c, bx, by) {
  const g = c.getContext('2d'), S = c.width, P = S / BS;
  g.clearRect(0, 0, S, S);
  if (!W.blocks[by * NB + bx]) return false;
  let any = false;
  for (let y = by * BS; y < by * BS + BS; y++) for (let x = bx * BS; x < bx * BS + BS; x++) if (W.road[idx(x, y)]) {
    for (const p of roadProps(x, y)) if (p.k === 'lampe' || p.k === 'feu') {
      const cx = (p.x - bx * BS) * P, cy = (p.y - by * BS) * P, rr = P * .62;
      const gr = g.createRadialGradient(cx, cy, 0, cx, cy, rr); gr.addColorStop(0, 'rgba(255,196,120,.8)'); gr.addColorStop(.45, 'rgba(255,170,90,.28)'); gr.addColorStop(1, 'rgba(255,160,80,0)');
      g.fillStyle = gr; g.fillRect(cx - rr, cy - rr, rr * 2, rr * 2); any = true;
    }
  }
  return any;
}
