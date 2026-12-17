'use strict';
/* ================= Dessin isométrique des bâtiments ================= */
const HW = 32, HH = 16;
function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hexRgb = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
function shade(c, k) {
  const v = hexRgb(c).map(x => k <= 1 ? x * k : x + (255 - x) * (k - 1));
  return 'rgb(' + v.map(x => Math.max(0, Math.min(255, Math.round(x)))).join(',') + ')';
}
function mixc(a, b, t) { const A = hexRgb(a), B2 = hexRgb(b); return '#' + A.map((v, i) => Math.round(v + (B2[i] - v) * t).toString(16).padStart(2, '0')).join(''); }

let C = null, L = null; // contexte de dessin et calque des lumières
const pt = (x, y, z) => [(x - y) * HW, (x + y) * HH - (z || 0)];
function path(ctx, pts) { ctx.beginPath(); pts.forEach((p, i) => { const q = pt(p[0], p[1], p[2]); i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); }); ctx.closePath(); }
function face(pts, fill, line) {
  path(C, pts); C.fillStyle = fill; C.fill();
  if (line !== false) { C.strokeStyle = line || 'rgba(16,22,48,.38)'; C.lineWidth = 1; C.stroke(); }
}
function glow(pts, col) { if (!L) return; path(L, pts); L.fillStyle = col; L.fill(); }
/* boîte : x,y = coin, w,d = taille (cases), z = base, h = hauteur (px) */
function box(x, y, z, w, d, h, col, o) {
  o = o || {};
  face([[x, y + d, z], [x + w, y + d, z], [x + w, y + d, z + h], [x, y + d, z + h]], o.l || shade(col, .86), o.line);
  face([[x + w, y, z], [x + w, y + d, z], [x + w, y + d, z + h], [x + w, y, z + h]], o.r || shade(col, .68), o.line);
  if (!o.noTop) face([[x, y, z + h], [x + w, y, z + h], [x + w, y + d, z + h], [x, y + d, z + h]], o.t || shade(col, 1.1), o.line);
}
function flat(x, y, z, w, d, col, line) { face([[x, y, z], [x + w, y, z], [x + w, y + d, z], [x, y + d, z]], col, line); }
/* toit à deux pentes, faîte parallèle à x */
function gable(x, y, z, w, d, rh, col, wall) {
  const ym = y + d / 2;
  face([[x, y, z], [x + w, y, z], [x + w, ym, z + rh], [x, ym, z + rh]], shade(col, .7));
  face([[x + w, y, z], [x + w, y + d, z], [x + w, ym, z + rh]], wall || shade(col, .8));
  face([[x, ym, z + rh], [x + w, ym, z + rh], [x + w, y + d, z], [x, y + d, z]], shade(col, 1));
}
/* toit à deux pentes, faîte parallèle à y */
function gableY(x, y, z, w, d, rh, col, wall) {
  const xm = x + w / 2;
  face([[x, y, z], [x, y + d, z], [xm, y + d, z + rh], [xm, y, z + rh]], shade(col, .75));
  face([[x, y + d, z], [x + w, y + d, z], [xm, y + d, z + rh]], wall || shade(col, .9));
  face([[xm, y, z + rh], [xm, y + d, z + rh], [x + w, y + d, z], [x + w, y, z]], shade(col, .62));
}
/* fenêtres sur la face avant gauche (plan y = yy) et avant droite (plan x = xx) */
function winsY(x0, x1, yy, z0, nf, fh, cols, glass, litCol, litP, r, tall) {
  for (let f = 0; f < nf; f++) for (let c = 0; c < cols; c++) {
    const u0 = x0 + (c + .2) / cols * (x1 - x0), u1 = x0 + (c + .8) / cols * (x1 - x0);
    const za = z0 + f * fh + fh * (tall ? .18 : .28), zb = z0 + f * fh + fh * .82;
    const q = [[u0, yy, za], [u1, yy, za], [u1, yy, zb], [u0, yy, zb]];
    face(q, glass, false);
    if (r() < litP) glow(q, litCol);
  }
}
function winsX(y0, y1, xx, z0, nf, fh, cols, glass, litCol, litP, r, tall) {
  for (let f = 0; f < nf; f++) for (let c = 0; c < cols; c++) {
    const u0 = y0 + (c + .2) / cols * (y1 - y0), u1 = y0 + (c + .8) / cols * (y1 - y0);
    const za = z0 + f * fh + fh * (tall ? .18 : .28), zb = z0 + f * fh + fh * .82;
    const q = [[xx, u0, za], [xx, u1, za], [xx, u1, zb], [xx, u0, zb]];
    face(q, glass, false);
    if (r() < litP) glow(q, litCol);
  }
}
/* bandes vitrées horizontales (tours de verre) */
function bandsY(x0, x1, yy, z0, nf, fh, col, litP, r) {
  for (let f = 0; f < nf; f++) {
    const za = z0 + f * fh + 1.5, zb = z0 + (f + 1) * fh - .5;
    face([[x0, yy, za], [x1, yy, za], [x1, yy, zb], [x0, yy, zb]], col, false);
    const segs = 4;
    for (let s = 0; s < segs; s++) if (r() < litP) {
      const a = x0 + s / segs * (x1 - x0), b = x0 + (s + 1) / segs * (x1 - x0);
      glow([[a, yy, za], [b, yy, za], [b, yy, zb], [a, yy, zb]], r() < .5 ? '#ffe7a8' : '#bfe8ff');
    }
  }
}
function bandsX(y0, y1, xx, z0, nf, fh, col, litP, r) {
  for (let f = 0; f < nf; f++) {
    const za = z0 + f * fh + 1.5, zb = z0 + (f + 1) * fh - .5;
    face([[xx, y0, za], [xx, y1, za], [xx, y1, zb], [xx, y0, zb]], col, false);
    const segs = 4;
    for (let s = 0; s < segs; s++) if (r() < litP) {
      const a = y0 + s / segs * (y1 - y0), b = y0 + (s + 1) / segs * (y1 - y0);
      glow([[xx, a, za], [xx, b, za], [xx, b, zb], [xx, a, zb]], r() < .5 ? '#ffe7a8' : '#bfe8ff');
    }
  }
}
/* cylindre vertical, centre (cx,cy), rayon r en cases */
function cyl(cx, cy, z, r, h, col, topCol) {
  const [sx, sy] = pt(cx, cy, z), rx = r * HW * 1.4142, ry = r * HH * 1.4142;
  const g = C.createLinearGradient(sx - rx, 0, sx + rx, 0);
  g.addColorStop(0, shade(col, 1.05)); g.addColorStop(.45, shade(col, .92)); g.addColorStop(1, shade(col, .62));
  C.beginPath(); C.moveTo(sx - rx, sy - h); C.lineTo(sx - rx, sy); C.ellipse(sx, sy, rx, ry, 0, Math.PI, 0, true); C.lineTo(sx + rx, sy - h); C.closePath();
  C.fillStyle = g; C.fill(); C.strokeStyle = 'rgba(16,22,48,.38)'; C.lineWidth = 1; C.stroke();
  C.beginPath(); C.ellipse(sx, sy - h, rx, ry, 0, 0, Math.PI * 2); C.fillStyle = topCol || shade(col, 1.15); C.fill(); C.stroke();
}
function ell(cx, cy, z, r, col, line) {
  const [sx, sy] = pt(cx, cy, z);
  C.beginPath(); C.ellipse(sx, sy, r * HW * 1.4142, r * HH * 1.4142, 0, 0, Math.PI * 2); C.fillStyle = col; C.fill();
  if (line !== false) { C.strokeStyle = 'rgba(16,22,48,.38)'; C.lineWidth = 1; C.stroke(); }
}
function sphere(cx, cy, z, r, col) { // z = centre
  const [sx, sy] = pt(cx, cy, z), R = r * HW * 1.2;
  const g = C.createRadialGradient(sx - R * .4, sy - R * .4, R * .1, sx, sy, R);
  g.addColorStop(0, shade(col, 1.3)); g.addColorStop(1, shade(col, .7));
  C.beginPath(); C.arc(sx, sy, R, 0, Math.PI * 2); C.fillStyle = g; C.fill(); C.strokeStyle = 'rgba(16,22,48,.4)'; C.lineWidth = 1; C.stroke();
}
function lightDot(x, y, z, rad, col) { // halo lumineux (nuit)
  if (!L) return; const [sx, sy] = pt(x, y, z);
  const g = L.createRadialGradient(sx, sy, 0, sx, sy, rad); g.addColorStop(0, col); g.addColorStop(1, 'rgba(255,220,120,0)');
  L.fillStyle = g; L.beginPath(); L.arc(sx, sy, rad, 0, Math.PI * 2); L.fill();
}
function tree(x, y, s, col, r) { // arbre rond
  s = s || 1; const [sx, sy] = pt(x, y, 0);
  C.fillStyle = 'rgba(20,50,20,.22)'; C.beginPath(); C.ellipse(sx, sy, 9 * s, 4.5 * s, 0, 0, 7); C.fill();
  C.fillStyle = '#7a4a2a'; C.fillRect(sx - 1.5 * s, sy - 10 * s, 3 * s, 10 * s);
  const c = col || '#4caf45';
  [[0, -18, 9], [-5, -13, 6.5], [5, -13, 6.5], [0, -24, 6]].forEach(([a, b, rr], i) => {
    C.beginPath(); C.arc(sx + a * s, sy + b * s, rr * s, 0, 7); C.fillStyle = shade(c, i === 3 ? 1.15 : i === 2 ? .85 : 1); C.fill();
    C.strokeStyle = 'rgba(16,40,20,.35)'; C.lineWidth = 1; C.stroke();
  });
}
function pine(x, y, s, col) {
  s = s || 1; const [sx, sy] = pt(x, y, 0);
  C.fillStyle = 'rgba(20,50,20,.22)'; C.beginPath(); C.ellipse(sx, sy, 8 * s, 4 * s, 0, 0, 7); C.fill();
  C.fillStyle = '#6a3f22'; C.fillRect(sx - 1.5 * s, sy - 7 * s, 3 * s, 7 * s);
  const c = col || '#2f8f4a';
  for (let i = 0; i < 3; i++) {
    const yb = sy - 5 * s - i * 7 * s, wd = (10 - i * 2.5) * s;
    C.beginPath(); C.moveTo(sx - wd, yb); C.lineTo(sx, yb - 13 * s); C.lineTo(sx + wd, yb); C.closePath();
    C.fillStyle = shade(c, 1 + i * .08); C.fill(); C.strokeStyle = 'rgba(16,40,20,.35)'; C.stroke();
  }
}
function lamp(x, y) { // lampadaire
  const [sx, sy] = pt(x, y, 0);
  C.fillStyle = '#3c4660'; C.fillRect(sx - 1, sy - 22, 2, 22); C.fillRect(sx - 1, sy - 23, 6, 2);
  C.fillStyle = '#fff3c0'; C.fillRect(sx + 3, sy - 22, 3, 2);
  lightDot(x, y, 18, 16, 'rgba(255,225,140,.9)');
}
function iconOn(id, x, y, z, size) { // icône dessinée sur un bâtiment (enseigne)
  const im = IMG[id]; if (!im || !im.complete || !im.naturalWidth) { SPR.pending = true; return; }
  const [sx, sy] = pt(x, y, z); C.drawImage(im, sx - size / 2, sy - size / 2, size, size);
}
function grassBase(w, d, col) { flat(0.04, 0.04, 0, w - .08, d - .08, col || '#86d066', 'rgba(40,90,30,.35)'); }
function paved(w, d, col) { flat(0.04, 0.04, 0, w - .08, d - .08, col || '#d9d4c8', 'rgba(60,60,60,.3)'); }

/* ---------- palettes ---------- */
const WALLS = ['#e8c07a', '#c9c2b5', '#b5653f', '#9cc3d9', '#e9e4da', '#d98e6b', '#b9d68a', '#c7a4d6'];
const ROOFS = ['#d24b3e', '#8a5a3a', '#3a6fd8', '#4f8f4a', '#6b6f80', '#c8743a'];
const GLASS = ['#3d7fb8', '#2f9aa8', '#5a6fd0', '#2e6b9e', '#4a8fc8'];

/* ---------- maisons ---------- */
function drawRes(lvl, v, tier) {
  const r = rng(v * 977 + lvl * 31 + tier * 7);
  const wall = WALLS[v % WALLS.length], roof = ROOFS[(v >> 2) % ROOFS.length];
  const glassWin = '#3a4a6a', lit = '#ffd76a';
  if (lvl <= 2) {
    grassBase(2, 2, '#8fd46c');
    // allée
    flat(1.0, 1.55, .2, .35, .41, '#d9d4c8', false);
    const hh = lvl === 1 ? 16 : 28, bw = lvl === 1 ? 1.15 : 1.3;
    const bx = .45, by = .35;
    box(bx, by, 0, bw, 1.2, hh, wall);
    winsY(bx, bx + bw, by + 1.2, 0, lvl, 12, 2, glassWin, lit, .7, r);
    winsX(by, by + 1.2, bx + bw, 0, lvl, 12, 2, glassWin, lit, .6, r);
    // porte
    face([[bx + bw * .42, by + 1.2, 0], [bx + bw * .6, by + 1.2, 0], [bx + bw * .6, by + 1.2, 9], [bx + bw * .42, by + 1.2, 9]], '#7a4a2a', false);
    if (v % 2) gable(bx - .05, by - .05, hh, bw + .1, 1.3, 13, roof, shade(wall, .8)); else gableY(bx - .05, by - .05, hh, bw + .1, 1.3, 13, roof, shade(wall, .9));
    if (lvl === 2) { box(1.85, .5, 0, .1, .1, 2, '#999'); box(bx + bw + .05, by + .1, 0, .38, .7, 12, shade(wall, .95)); flat(bx + bw + .05, by + .1, 12, .38, .7, '#6b6f80'); }
    // haie et arbre
    box(.1, 1.8, 0, .8, .12, 4, '#3f9e3a', { line: false });
    if (r() < .8) tree(1.75, 1.75, .8, r() < .5 ? '#4caf45' : '#5dbb4a');
    return;
  }
  // immeubles
  let floors = RES_FLOORS[lvl];
  floors = Math.round(floors * (1 + .12 * tier));
  const glassy = tier >= 2 || (lvl >= 9 && v % 3 === 0);
  const fh = floors > 14 ? 7 : 9;
  paved(2, 2, glassy ? '#cfd6e0' : '#d9d4c8');
  if (r() < .7 && lvl < 9) tree(1.8, .25, .7);
  const segs = lvl >= 10 ? 3 : lvl >= 7 ? 2 : 1;
  let x0 = .2, y0 = .2, w = 1.6, z = 0;
  const col = glassy ? GLASS[v % GLASS.length] : wall;
  // socle commercial au rez-de-chaussée
  if (lvl >= 4) {
    box(x0 - .05, y0 - .05, 0, w + .1, w + .1, 10, glassy ? '#8fa0b8' : shade(wall, .8));
    face([[x0, y0 + w + .05, 2], [x0 + w, y0 + w + .05, 2], [x0 + w, y0 + w + .05, 8], [x0, y0 + w + .05, 8]], '#4d6b8a', false);
    glow([[x0, y0 + w + .05, 2], [x0 + w, y0 + w + .05, 2], [x0 + w, y0 + w + .05, 8], [x0, y0 + w + .05, 8]], 'rgba(255,214,120,.9)');
    face([[x0 + w + .05, y0, 2], [x0 + w + .05, y0 + w, 2], [x0 + w + .05, y0 + w, 8], [x0 + w + .05, y0, 8]], '#3f5a78', false);
    z = 10;
  }
  let left = floors;
  for (let s = 0; s < segs; s++) {
    const nf = s === segs - 1 ? left : Math.round(floors * (segs === 3 ? [.45, .35][s] : .6));
    left -= nf;
    const h = nf * fh;
    if (glassy) {
      box(x0, y0, z, w, w, h, col, { l: shade(col, .95), r: shade(col, .72) });
      bandsY(x0, x0 + w, y0 + w, z, nf, fh, shade(col, 1.25), .45, r);
      bandsX(y0, y0 + w, x0 + w, z, nf, fh, shade(col, 1.0), .4, r);
      // montants
      for (let k = 1; k < 4; k++) {
        const u = x0 + k / 4 * w; face([[u, y0 + w, z], [u + .015, y0 + w, z], [u + .015, y0 + w, z + h], [u, y0 + w, z + h]], 'rgba(255,255,255,.35)', false);
        const t = y0 + k / 4 * w; face([[x0 + w, t, z], [x0 + w, t + .015, z], [x0 + w, t + .015, z + h], [x0 + w, t, z + h]], 'rgba(255,255,255,.2)', false);
      }
    } else {
      box(x0, y0, z, w, w, h, col);
      const cols = Math.max(2, Math.round(w * 2));
      winsY(x0, x0 + w, y0 + w, z, nf, fh, cols, glassWin, lit, .55, r, fh < 8);
      winsX(y0, y0 + w, x0 + w, z, nf, fh, cols, glassWin, lit, .5, r, fh < 8);
      if (v % 4 === 1 && lvl < 8) { // balcons
        for (let f = 1; f < nf; f += 1) face([[x0 + .1, y0 + w, z + f * fh], [x0 + w - .1, y0 + w, z + f * fh], [x0 + w - .1, y0 + w + .12, z + f * fh], [x0 + .1, y0 + w + .12, z + f * fh]], shade(col, 1.15));
      }
    }
    z += h;
    // corniche
    box(x0 - .04, y0 - .04, z, w + .08, w + .08, 2.5, glassy ? '#d8e2ee' : shade(col, .75));
    z += 2.5;
    if (s < segs - 1) { x0 += .18; y0 += .18; w -= .36; }
  }
  // toit
  if (lvl === 3 && v % 2 === 0) { gable(x0, y0, z, w, w, 12, roof); return; }
  if (lvl >= 11) { // flèche
    box(x0 + w * .3, y0 + w * .3, z, w * .4, w * .4, 14, '#c9d3e0');
    const [sx, sy] = pt(x0 + w / 2, y0 + w / 2, z + 14);
    C.strokeStyle = '#d8dee8'; C.lineWidth = 2.2; C.beginPath(); C.moveTo(sx, sy); C.lineTo(sx, sy - (lvl === 12 ? 60 : 38)); C.stroke();
    lightDot(x0 + w / 2, y0 + w / 2, z + 14 + (lvl === 12 ? 60 : 38), 9, 'rgba(255,80,80,1)');
    if (L) { L.fillStyle = '#ff5050'; L.fillRect(sx - 1.5, sy - (lvl === 12 ? 61 : 39), 3, 3); }
  } else if (lvl >= 9) { // héliport
    flat(x0 + .15, y0 + .15, z, w - .3, w - .3, '#4a5468');
    const [sx, sy] = pt(x0 + w / 2, y0 + w / 2, z);
    C.strokeStyle = '#ffd34d'; C.lineWidth = 1.5; C.beginPath(); C.ellipse(sx, sy, w * 15, w * 7.5, 0, 0, 7); C.stroke();
    C.fillStyle = '#fff'; C.font = 'bold 9px sans-serif'; C.textAlign = 'center'; C.fillText('H', sx, sy + 3);
  } else {
    box(x0 + .2, y0 + .25, z, .35, .3, 6, '#a8b0bc');
    if (r() < .6) cyl(x0 + w - .35, y0 + .35, z, .16, 12, '#8a5a3a');
    if (r() < .5) box(x0 + w * .55, y0 + w * .6, z, .3, .25, 5, '#c0c6d0');
  }
}

/* ---------- chantier ---------- */
function drawSite(w, d, p) {
  flat(.05, .05, 0, w - .1, d - .1, '#c9a46a', 'rgba(80,60,30,.4)');
  const h = 14 + 30 * (p || 0);
  box(.3, .3, 0, w - .6, d - .6, h * .6, '#d8d0c0');
  C.strokeStyle = '#e0a020'; C.lineWidth = 1.4;
  for (let z = 0; z <= h; z += 8) { path(C, [[.25, .25, z], [w - .25, .25, z], [w - .25, d - .25, z], [.25, d - .25, z]]); C.stroke(); }
  [[.25, d - .25], [w - .25, d - .25], [w - .25, .25]].forEach(([x, y]) => { const a = pt(x, y, 0), b = pt(x, y, h); C.beginPath(); C.moveTo(a[0], a[1]); C.lineTo(b[0], b[1]); C.stroke(); });
  // grue
  const a = pt(.4, .4, 0), b = pt(.4, .4, h + 30);
  C.strokeStyle = '#ffc83a'; C.lineWidth = 3; C.beginPath(); C.moveTo(a[0], a[1]); C.lineTo(b[0], b[1]); C.stroke();
  C.beginPath(); C.moveTo(b[0] - 10, b[1]); C.lineTo(b[0] + 34, b[1] + 8); C.stroke();
  C.lineWidth = 1; C.beginPath(); C.moveTo(b[0] + 26, b[1] + 6); C.lineTo(b[0] + 26, b[1] + 26); C.stroke();
  box(w - .7, d - .5, 0, .3, .25, 6, '#ff7a3a');
}

/* ---------- autres bâtiments ---------- */
const ART = {
  mairie() {
    paved(3, 3, '#e4dccb');
    flat(.6, 2.45, .2, 1.8, .5, '#cfc5b0', false);
    box(.35, .35, 0, 2.3, 1.95, 6, '#d8cfbd');
    box(.45, .45, 6, 2.1, 1.75, 30, '#f2ead8');
    const r = rng(5);
    winsX(.55, 2.1, 2.55, 6, 3, 10, 4, '#4a5a78', '#ffd76a', .8, r);
    // colonnes
    for (let i = 0; i < 6; i++) { const x = .6 + i * .36; box(x, 2.2, 6, .1, .1, 28, '#ffffff', { line: 'rgba(16,22,48,.25)' }); }
    winsY(.5, 2.5, 2.2, 6, 3, 10, 5, '#4a5a78', '#ffd76a', .8, r);
    box(.45, .45, 36, 2.1, 1.75, 4, '#e2d8c2');
    gable(.45, .45, 40, 2.1, 1.75, 10, '#9fb4c8');
    // dôme
    cyl(1.5, 1.33, 46, .42, 10, '#f2ead8');
    const [sx, sy] = pt(1.5, 1.33, 56), R = .42 * HW * 1.4142;
    const g = C.createRadialGradient(sx - 6, sy - 14, 2, sx, sy - 4, R);
    g.addColorStop(0, '#ffe680'); g.addColorStop(1, '#d4a020');
    C.beginPath(); C.ellipse(sx, sy, R, R * .5, 0, 0, Math.PI); C.ellipse(sx, sy, R, R * 1.05, 0, Math.PI, 0); C.fillStyle = g; C.fill(); C.strokeStyle = 'rgba(16,22,48,.4)'; C.stroke();
    C.strokeStyle = '#3c4660'; C.lineWidth = 1.5; C.beginPath(); C.moveTo(sx, sy - R); C.lineTo(sx, sy - R - 24); C.stroke();
    C.fillStyle = '#ff7a3a'; C.beginPath(); C.moveTo(sx, sy - R - 24); C.lineTo(sx + 16, sy - R - 19.5); C.lineTo(sx, sy - R - 15); C.closePath(); C.fill(); C.strokeStyle = 'rgba(16,22,48,.5)'; C.lineWidth = 1; C.stroke();
    lightDot(1.5, 2.9, 4, 26, 'rgba(255,220,140,.6)');
    tree(.25, 2.75, .8); tree(2.75, .25, .8); lamp(.3, 1.6); lamp(2.7, 2.7);
  },
  entrepot() {
    paved(2, 2, '#cfcabd');
    box(.2, .15, 0, 1.6, 1.3, 20, '#d0884a');
    for (let i = 0; i < 4; i++) { const x = .3 + i * .38; face([[x, 1.45, 2], [x + .02, 1.45, 2], [x + .02, 1.45, 19], [x, 1.45, 19]], 'rgba(0,0,0,.15)', false); }
    face([[.65, 1.45, 0], [1.35, 1.45, 0], [1.35, 1.45, 13], [.65, 1.45, 13]], '#8a96a8');
    for (let z = 2; z < 13; z += 2.2) face([[.65, 1.45, z], [1.35, 1.45, z], [1.35, 1.45, z + .4], [.65, 1.45, z + .4]], '#6c7890', false);
    glow([[.6, 1.45, 14], [1.4, 1.45, 14], [1.4, 1.45, 15.5], [.6, 1.45, 15.5]], '#ffe7a8');
    gable(.2, .15, 20, 1.6, 1.3, 8, '#5b8fc9');
    box(1.4, 1.55, 0, .35, .3, 7, '#c98a3e'); box(1.45, 1.6, 7, .25, .22, 6, '#e0a95a'); box(.25, 1.6, 0, .3, .3, 6, '#3fa9f0');
  },
  usine(s) {
    paved(2, 2, '#c8c4ba');
    const col = '#b8b2a6';
    box(.15, .5, 0, 1.4, 1.3, 20, col);
    const r = rng(11);
    winsY(.15, 1.55, 1.8, 0, 1, 18, 4, '#4a5a78', '#ffd27a', .9, r, true);
    // toit en dents de scie
    for (let i = 0; i < 4; i++) {
      const x = .15 + i * .35;
      face([[x, .5, 20], [x, 1.8, 20], [x + .08, 1.8, 29], [x + .08, .5, 29]], '#8fb8e0');
      face([[x + .08, .5, 29], [x + .08, 1.8, 29], [x + .35, 1.8, 20], [x + .35, .5, 20]], '#7a7468');
      face([[x, 1.8, 20], [x + .35, 1.8, 20], [x + .08, 1.8, 29]], shade(col, .86));
    }
    cyl(1.6, .45, 0, .2, 58, '#c45a3a', '#3c3c3c');
    box(1.45, .3, 46, 0, 0, 0, '#fff');
    [[1.6, .45, 46], [1.6, .45, 36]].forEach(([x, y, z]) => { const [sx, sy] = pt(x, y, z); C.fillStyle = '#f0f0f0'; C.fillRect(sx - 9, sy - 2, 18, 3); });
    cyl(1.75, 1.45, 0, .22, 22, '#a8b6c8');
    face([[.5, 1.8, 0], [.95, 1.8, 0], [.95, 1.8, 12], [.5, 1.8, 12]], '#ffc83a');
    for (let z = 2; z < 12; z += 2.5) face([[.5, 1.8, z], [.95, 1.8, z], [.95, 1.8, z + .5], [.5, 1.8, z + .5]], '#d99a16', false);
    box(.2, .1, 0, .5, .3, 5, '#ff7a3a'); box(.75, .1, 0, .5, .3, 5, '#3fa9f0');
    lamp(1.9, 1.9);
  },
  shop(id, s) {
    const col = BT[id].col || '#d24b3e';
    paved(2, 2, '#ddd6c8');
    const r = rng(id.length * 13);
    box(.25, .25, 0, 1.5, 1.5, 26, '#efe6d6');
    // vitrines
    const q1 = [[.3, 1.75, 1], [1.7, 1.75, 1], [1.7, 1.75, 11], [.3, 1.75, 11]], q2 = [[1.75, .3, 1], [1.75, 1.7, 1], [1.75, 1.7, 11], [1.75, .3, 11]];
    face(q1, '#5b7fa8'); face(q2, '#4a6a90');
    glow(q1, 'rgba(255,214,120,.95)'); glow(q2, 'rgba(255,214,120,.8)');
    winsY(.25, 1.75, 1.75, 13, 1, 12, 3, '#4a5a78', '#ffd76a', .6, r);
    winsX(.25, 1.75, 1.75, 13, 1, 12, 3, '#4a5a78', '#ffd76a', .5, r);
    // auvents rayés
    for (let i = 0; i < 6; i++) {
      const a = .25 + i * .25, c2 = i % 2 ? '#ffffff' : col;
      face([[a, 1.75, 13], [a + .25, 1.75, 13], [a + .25, 2.0, 9], [a, 2.0, 9]], c2);
      face([[1.75, a, 13], [1.75, a + .25, 13], [2.0, a + .25, 9], [2.0, a, 9]], shade(i % 2 ? '#ffffff' : col, .85));
    }
    box(.25, .25, 26, 1.5, 1.5, 2, shade(col, .9));
    // enseigne
    box(.55, .7, 28, .9, .12, 18, col);
    const it = GOODS.find(g => g[2] === id);
    if (it) iconOn(it[0], 1.0, .82, 37, 18);
  },
  centrale() {
    paved(2, 2, '#c9c4b8');
    box(.15, 1.1, 0, .8, .75, 16, '#b8bcc8');
    const r = rng(3); winsY(.15, .95, 1.85, 0, 1, 14, 3, '#4a5a78', '#ffd27a', .9, r);
    // tour de refroidissement
    const cx = 1.15, cy = .85, z0 = 0, H = 50;
    const [sx, sy] = pt(cx, cy, z0), r0 = .72 * HW * 1.414, r1 = .5 * HW * 1.414, r2 = .56 * HW * 1.414;
    const g = C.createLinearGradient(sx - r0, 0, sx + r0, 0); g.addColorStop(0, '#f2f2f0'); g.addColorStop(.5, '#d8d8d4'); g.addColorStop(1, '#a8a8a4');
    C.beginPath(); C.moveTo(sx - r0, sy); C.quadraticCurveTo(sx - r1 * .8, sy - H * .6, sx - r2, sy - H); C.lineTo(sx + r2, sy - H);
    C.quadraticCurveTo(sx + r1 * .8, sy - H * .6, sx + r0, sy); C.ellipse(sx, sy, r0, r0 / 2, 0, 0, Math.PI); C.closePath();
    C.fillStyle = g; C.fill(); C.strokeStyle = 'rgba(16,22,48,.4)'; C.lineWidth = 1; C.stroke();
    C.beginPath(); C.ellipse(sx, sy - H, r2, r2 / 2, 0, 0, 7); C.fillStyle = '#6a6a70'; C.fill(); C.stroke();
    C.fillStyle = '#ff5a3a'; C.fillRect(sx - r2 * .95, sy - H + 6, r2 * 1.9, 4);
    lightDot(cx, cy, H + 2, 6, 'rgba(255,70,70,1)');
    box(1.75, 1.55, 0, .12, .12, 26, '#8a96a8');
  },
  chateau() {
    grassBase(2, 2);
    [[.55, .55], [1.45, .55], [.55, 1.45], [1.45, 1.45]].forEach(([x, y]) => box(x - .05, y - .05, 0, .1, .1, 34, '#8a96a8'));
    cyl(1, 1, 30, .62, 20, '#3fa9f0', '#7cc8f4');
    const [sx, sy] = pt(1, 1, 30); C.fillStyle = 'rgba(255,255,255,.9)'; C.fillRect(sx - 27, sy - 13, 54, 3);
    const [tx, ty] = pt(1, 1, 50); C.beginPath(); C.moveTo(tx - 27, ty); C.quadraticCurveTo(tx, ty - 22, tx + 27, ty); C.fillStyle = '#2f8bd0'; C.fill(); C.strokeStyle = 'rgba(16,22,48,.4)'; C.stroke();
    lightDot(1, 1, 64, 6, 'rgba(255,70,70,1)');
    tree(1.8, .3, .7); tree(.3, 1.8, .7);
  },
  dechets() {
    paved(2, 2, '#bdb8a8');
    // murets
    box(.1, .1, 0, 1.8, .08, 6, '#a8a090'); box(.1, .1, 0, .08, 1.8, 6, '#a8a090');
    [['#4fae4a', .3, .4], ['#3a8be0', .75, .4], ['#ffc83a', 1.2, .4], ['#4fae4a', .3, .9], ['#e8484a', .75, .9]].forEach(([c, x, y]) => box(x, y, 0, .38, .38, 10, c));
    box(1.25, 1.0, 0, .6, .75, 15, '#e9e4da');
    winsY(1.25, 1.85, 1.75, 0, 1, 14, 2, '#4a5a78', '#ffd76a', .7, rng(9));
    box(.3, 1.4, 0, .7, .32, 8, '#4fae4a'); box(.85, 1.42, 0, .2, .28, 11, '#e9e4da');
    lamp(1.9, 1.9);
  },
  solaire() {
    grassBase(3, 3, '#9ad67a');
    for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) {
      const x = .2 + j * .9, y = .25 + i * .65;
      face([[x, y, 2], [x + .8, y, 2], [x + .8, y + .45, 9], [x, y + .45, 9]], '#2a4a8a');
      for (let k = 1; k < 4; k++) { const u = x + k * .2; face([[u, y, 2], [u + .01, y, 2], [u + .01, y + .45, 9], [u, y + .45, 9]], 'rgba(170,200,255,.5)', false); }
      face([[x, y + .45, 9], [x + .8, y + .45, 9], [x + .8, y + .45, 2], [x, y + .45, 2]], '#7a8496');
    }
    box(2.3, 2.5, 0, .5, .4, 10, '#e9e4da');
  },
  epuration() {
    paved(3, 2, '#c8c8bc');
    [[.65, .7], [1.6, .7]].forEach(([x, y]) => { cyl(x, y, 0, .42, 12, '#a8b0bc'); ell(x, y, 12, .36, '#3fa9f0', false); });
    box(2.2, .2, 0, .65, 1.5, 18, '#e9e4da');
    winsY(2.2, 2.85, 1.7, 0, 1, 16, 2, '#4a5a78', '#ffd76a', .8, rng(4));
    box(.3, 1.45, 0, 1.8, .14, 4, '#8a96a8');
    lamp(.15, 1.85);
  },
  tri() {
    paved(3, 2, '#c8c4b4');
    box(.2, .2, 0, 1.9, 1.4, 22, '#e2ddd0');
    winsY(.2, 2.1, 1.6, 0, 2, 10, 5, '#4a5a78', '#ffd76a', .6, rng(8));
    gable(.2, .2, 22, 1.9, 1.4, 6, '#4fae4a');
    box(2.25, .3, 0, .55, .4, 10, '#4fae4a'); box(2.25, .85, 0, .55, .4, 10, '#3a8be0'); box(2.25, 1.4, 0, .55, .4, 10, '#ffc83a');
  },
  pompiers() {
    paved(2, 2, '#d6cfc2');
    box(.2, .2, 0, 1.5, 1.4, 22, '#d1453a');
    for (let i = 0; i < 2; i++) { const x = .3 + i * .7; face([[x, 1.6, 0], [x + .55, 1.6, 0], [x + .55, 1.6, 14], [x, 1.6, 14]], '#f2f2f2'); for (let z = 2; z < 14; z += 3) face([[x, 1.6, z], [x + .55, 1.6, z], [x + .55, 1.6, z + .6], [x, 1.6, z + .6]], '#c8ccd4', false); }
    glow([[.3, 1.6, 15], [1.55, 1.6, 15], [1.55, 1.6, 17], [.3, 1.6, 17]], '#ffe7a8');
    winsX(.2, 1.6, 1.7, 0, 2, 11, 3, '#4a5a78', '#ffd76a', .7, rng(2));
    box(.2, .2, 22, 1.5, 1.4, 2, '#a8352c');
    box(1.4, .25, 22, .35, .35, 22, '#d1453a'); box(1.37, .22, 44, .41, .41, 3, '#a8352c');
    lightDot(1.57, .42, 49, 7, 'rgba(255,60,60,1)');
    box(.3, 1.75, 0, .05, .05, 10, '#8a96a8');
  },
  police() {
    paved(2, 2, '#d6d2c8');
    box(.2, .2, 0, 1.55, 1.45, 24, '#e9edf4');
    box(.2, .2, 0, 1.55, 1.45, 8, '#3a5fb8');
    const r = rng(6);
    winsY(.2, 1.75, 1.65, 8, 2, 8, 4, '#3a4a6a', '#ffd76a', .7, r); winsX(.2, 1.65, 1.75, 8, 2, 8, 4, '#3a4a6a', '#ffd76a', .6, r);
    face([[.8, 1.65, 0], [1.15, 1.65, 0], [1.15, 1.65, 7], [.8, 1.65, 7]], '#2a3a6a');
    box(.2, .2, 24, 1.55, 1.45, 2, '#3a5fb8');
    box(.6, .9, 26, .5, .15, 10, '#3a5fb8'); iconOn('pol', .85, .97, 32, 12);
    lightDot(1.6, .5, 30, 8, 'rgba(80,140,255,1)');
    box(1.7, 1.7, 0, .05, .05, 22, '#8a96a8');
  },
  clinique() {
    paved(2, 2, '#dcd8d0');
    box(.2, .2, 0, 1.6, 1.4, 30, '#f6f6f2');
    const r = rng(7);
    winsY(.2, 1.8, 1.6, 0, 3, 10, 4, '#7cc8f4', '#e8f6ff', .7, r); winsX(.2, 1.6, 1.8, 0, 3, 10, 4, '#7cc8f4', '#e8f6ff', .6, r);
    box(.2, .2, 30, 1.6, 1.4, 2, '#d8dce4');
    box(.75, .8, 32, .5, .14, 14, '#ffffff'); iconOn('san', 1.0, .87, 39, 14);
    flat(.35, .3, 32.1, .5, .5, '#4a5468');
    lightDot(1, .87, 40, 12, 'rgba(255,90,90,.8)');
  },
  marche() {
    paved(2, 2, '#e8dcc4');
    const cols = ['#e8484a', '#3a8be0', '#4fae4a', '#ff9a2e'];
    [[.15, .2], [1.05, .2], [.15, 1.05], [1.05, 1.05]].forEach(([x, y], i) => {
      box(x + .1, y + .1, 0, .6, .5, 7, '#c98a3e');
      [[.15, .5, '#ff5a5a'], [.35, .5, '#ffd34d'], [.55, .5, '#6cc24a']].forEach(([a, b, c]) => { const [sx, sy] = pt(x + a, y + b, 8); C.fillStyle = c; C.beginPath(); C.arc(sx, sy, 3, 0, 7); C.fill(); });
      [[x + .12, y + .12], [x + .68, y + .12], [x + .12, y + .58], [x + .68, y + .58]].forEach(([a, b]) => box(a, b, 0, .03, .03, 16, '#6b4426', { line: false }));
      for (let k = 0; k < 4; k++) { const a = x + .05 + k * .18; face([[a, y + .05, 18], [a + .18, y + .05, 18], [a + .18, y + .7, 14], [a, y + .7, 14]], k % 2 ? '#fff' : cols[i]); }
      glow([[x + .1, y + .6, 7], [x + .7, y + .6, 7], [x + .7, y + .6, 12], [x + .1, y + .6, 12]], 'rgba(255,214,120,.8)');
    });
    lamp(1, 1);
  },
  gare() {
    paved(3, 2, '#b8c2cc');
    flat(.05, 1.55, .3, 2.9, .4, '#2f8bd0', false);
    const cc = ['#e8484a', '#3a8be0', '#ffc83a', '#4fae4a', '#ff9a2e', '#8a5ad8'];
    let k = 0;
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) for (let h = 0; h < (i + j) % 3 + 1; h++) box(.2 + i * .62, .2 + j * .5, h * 9, .55, .42, 9, cc[(k++) % cc.length]);
    // grue portique
    [[2.2, .2], [2.8, .2], [2.2, 1.4], [2.8, 1.4]].forEach(([x, y]) => box(x, y, 0, .07, .07, 44, '#ffc83a'));
    box(2.15, .15, 44, .75, 1.35, 5, '#ffb020');
    box(2.35, .7, 30, .3, .25, 8, '#3c4660');
    lightDot(2.5, .8, 50, 7, 'rgba(255,70,70,1)');
    lamp(.1, 1.5);
  },
  banc() {
    grassBase(1, 1);
    flat(.15, .45, .3, .7, .12, '#d9d4c8', false);
    box(.25, .55, 2, .5, .14, 2, '#a8703c'); box(.25, .66, 4, .5, .03, 5, '#a8703c');
    lamp(.82, .22); tree(.2, .2, .55);
  },
  bosquet() {
    grassBase(1, 1, '#7cc85a');
    tree(.3, .3, .75, '#3f9e3a'); pine(.72, .35, .7); tree(.45, .75, .8, '#5dbb4a');
  },
  fontaine() {
    paved(1, 1, '#ddd6c8');
    cyl(.5, .5, 0, .38, 4, '#c9c2b5'); ell(.5, .5, 4, .32, '#4fb8f0', false);
    cyl(.5, .5, 4, .08, 8, '#d8d0c0');
    const [sx, sy] = pt(.5, .5, 12);
    C.strokeStyle = 'rgba(200,240,255,.9)'; C.lineWidth = 1.5;
    for (let a = -1; a <= 1; a++) { C.beginPath(); C.moveTo(sx, sy); C.quadraticCurveTo(sx + a * 6, sy - 10, sx + a * 11, sy + 8); C.stroke(); }
    lightDot(.5, .5, 8, 14, 'rgba(120,200,255,.7)');
  },
  jardin() {
    grassBase(2, 2, '#86d066');
    flat(.9, .05, .2, .2, 1.9, '#e8dcb8', false); flat(.05, .9, .2, 1.9, .2, '#e8dcb8', false);
    [[.25, .25, '#ff6fa0'], [1.3, .25, '#ffd34d'], [.25, 1.3, '#c55fd6'], [1.3, 1.3, '#ff7a3a']].forEach(([x, y, c]) => {
      box(x, y, 0, .45, .45, 3, '#5a8a3a');
      for (let i = 0; i < 5; i++) { const [sx, sy] = pt(x + .1 + (i % 3) * .13, y + .1 + Math.floor(i / 3) * .2, 4); C.fillStyle = c; C.beginPath(); C.arc(sx, sy, 2.5, 0, 7); C.fill(); }
    });
    tree(.2, 1.8, .8); tree(1.8, .2, .8); tree(1.8, 1.8, .9, '#3f9e3a');
    lamp(.82, .82); lamp(1.18, 1.18);
  },
  statue() {
    grassBase(1, 1);
    box(.25, .25, 0, .5, .5, 10, '#d8d0c0'); box(.3, .3, 10, .4, .4, 3, '#c9c2b5');
    const [sx, sy] = pt(.5, .5, 13);
    C.fillStyle = '#b8863a'; C.strokeStyle = 'rgba(16,22,48,.5)';
    C.beginPath(); C.moveTo(sx - 4, sy); C.lineTo(sx - 3, sy - 16); C.lineTo(sx + 3, sy - 16); C.lineTo(sx + 4, sy); C.closePath(); C.fill(); C.stroke();
    C.beginPath(); C.arc(sx, sy - 19, 3.5, 0, 7); C.fill(); C.stroke();
    C.beginPath(); C.moveTo(sx + 2, sy - 14); C.lineTo(sx + 8, sy - 26); C.lineWidth = 2.4; C.strokeStyle = '#b8863a'; C.stroke(); C.lineWidth = 1;
    lightDot(.5, .5, 20, 18, 'rgba(255,220,140,.6)');
  },
  kiosque() {
    grassBase(2, 2);
    cyl(1, 1, 0, .7, 4, '#e9e4da');
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; box(1 + Math.cos(a) * .6 - .03, 1 + Math.sin(a) * .6 - .03, 4, .06, .06, 18, '#ffffff', { line: false }); }
    const [sx, sy] = pt(1, 1, 22), R = .78 * HW * 1.414;
    C.beginPath(); C.moveTo(sx - R, sy); C.lineTo(sx, sy - 22); C.lineTo(sx + R, sy); C.ellipse(sx, sy, R, R / 2, 0, 0, Math.PI); C.closePath();
    C.fillStyle = '#3fae8a'; C.fill(); C.strokeStyle = 'rgba(16,22,48,.4)'; C.stroke();
    lightDot(1, 1, 14, 26, 'rgba(255,220,140,.8)');
    tree(.15, 1.85, .7); tree(1.85, .15, .7);
  },
  grandparc() {
    grassBase(3, 3, '#7cc85a');
    flat(.05, 1.35, .2, 2.9, .3, '#e8dcb8', false); flat(1.35, .05, .2, .3, 2.9, '#e8dcb8', false);
    ell(.75, .75, .3, .5, '#4fb8f0');
    const r = rng(21);
    [[2.2, .4], [2.6, .8], [2.0, .9], [.4, 2.2], [.8, 2.6], [.3, 2.7], [2.3, 2.2], [2.7, 2.6], [2.0, 2.7]].forEach(([x, y], i) => (i % 3 ? tree : pine)(x, y, .75 + r() * .3, i % 2 ? '#4caf45' : '#3f9e3a'));
    cyl(1.5, 1.5, 0, .3, 3, '#d8d0c0'); ell(1.5, 1.5, 3, .24, '#4fb8f0', false);
    lamp(1.2, 1.2); lamp(1.8, 1.8); lamp(1.2, 2.6); lamp(2.6, 1.2);
  },
  granderoue() {
    paved(3, 3, '#e0d8c8');
    const cx = 1.5, cy = 1.5, R = 72, zc = 82;
    box(1.2, 1.2, 0, .6, .6, 8, '#3a8be0');
    const [ax, ay] = pt(cx, cy, zc);
    const pr = (t) => { const [bx, by] = pt(cx + Math.cos(t) * R / HW / 1.4142 * .7, cy - Math.cos(t) * R / HW / 1.4142 * .7, zc + Math.sin(t) * R); return [bx, by]; };
    // pieds
    C.strokeStyle = '#8a96a8'; C.lineWidth = 3;
    [[.9, 1.9], [2.1, 1.1]].forEach(([x, y]) => { const [fx, fy] = pt(x, y, 0); C.beginPath(); C.moveTo(fx, fy); C.lineTo(ax, ay); C.stroke(); });
    C.strokeStyle = '#d8dee8'; C.lineWidth = 1.2;
    for (let i = 0; i < 16; i++) { const [bx, by] = pr(i / 16 * Math.PI * 2); C.beginPath(); C.moveTo(ax, ay); C.lineTo(bx, by); C.stroke(); }
    C.strokeStyle = '#ffffff'; C.lineWidth = 3; C.beginPath();
    for (let i = 0; i <= 48; i++) { const [bx, by] = pr(i / 48 * Math.PI * 2); i ? C.lineTo(bx, by) : C.moveTo(bx, by); } C.stroke();
    const cc = ['#e8484a', '#ffc83a', '#3a8be0', '#4fae4a', '#ff7a3a', '#c55fd6'];
    for (let i = 0; i < 12; i++) {
      const [bx, by] = pr(i / 12 * Math.PI * 2);
      C.fillStyle = cc[i % cc.length]; C.strokeStyle = 'rgba(16,22,48,.5)'; C.lineWidth = 1; C.fillRect(bx - 4, by, 8, 7); C.strokeRect(bx - 4, by, 8, 7);
      if (L) { L.fillStyle = 'rgba(255,230,150,1)'; L.beginPath(); L.arc(bx, by, 2.5, 0, 7); L.fill(); }
    }
    if (L) { L.strokeStyle = 'rgba(255,120,200,.9)'; L.lineWidth = 2; L.beginPath(); for (let i = 0; i <= 48; i++) { const [bx, by] = pr(i / 48 * Math.PI * 2); i ? L.lineTo(bx, by) : L.moveTo(bx, by); } L.stroke(); }
    C.fillStyle = '#3c4660'; C.beginPath(); C.arc(ax, ay, 4, 0, 7); C.fill();
  },
  tour() {
    paved(2, 2, '#d8dee8');
    let x = .25, y = .25, w = 1.5, z = 0;
    const r = rng(77);
    const tiers = [[50, '#3d7fb8'], [60, '#4a8fc8'], [55, '#5a9fd8'], [40, '#7ab8e8']];
    tiers.forEach(([h, c], i) => {
      box(x, y, z, w, w, h, c, { l: shade(c, .95), r: shade(c, .72) });
      bandsY(x, x + w, y + w, z, Math.floor(h / 7), 7, shade(c, 1.3), .5, r); bandsX(y, y + w, x + w, z, Math.floor(h / 7), 7, shade(c, 1.05), .45, r);
      z += h; box(x - .04, y - .04, z, w + .08, w + .08, 3, '#e8eef6'); z += 3;
      x += .15; y += .15; w -= .3;
    });
    // pont d'observation
    cyl(1, 1, z, .45, 10, '#e8eef6'); z += 10;
    const [sx, sy] = pt(1, 1, z);
    C.strokeStyle = '#e8eef6'; C.lineWidth = 3; C.beginPath(); C.moveTo(sx, sy); C.lineTo(sx, sy - 70); C.stroke();
    if (L) {
      const g = L.createRadialGradient(sx, sy - 70, 0, sx, sy - 70, 40); g.addColorStop(0, 'rgba(255,240,180,1)'); g.addColorStop(1, 'rgba(255,200,100,0)');
      L.fillStyle = g; L.beginPath(); L.arc(sx, sy - 70, 40, 0, 7); L.fill();
      L.strokeStyle = 'rgba(160,220,255,.9)'; L.lineWidth = 2;
      [[.25, .25 + 1.5], [.25 + 1.5, .25]].forEach(() => { });
    }
    lightDot(1, 1, z + 70, 10, 'rgba(255,255,255,1)');
  }
};
ART.panneau = function () {
  grassBase(1, 1, '#86d066');
  flat(.2, .55, .2, .6, .2, '#d9d4c8', false);
  box(.45, .45, 0, .1, .1, 40, '#8a5a33');
  const arrow = (z, col, dir) => {
    const [sx, sy] = pt(.5, .5, z), w = 30 * dir;
    C.beginPath(); C.moveTo(sx, sy); C.lineTo(sx + w * .78, sy + 4 * dir); C.lineTo(sx + w, sy + 9 * dir * .5 + 4); C.lineTo(sx + w * .78, sy + 14 + 4 * dir); C.lineTo(sx, sy + 10); C.closePath();
    C.fillStyle = col; C.fill(); C.strokeStyle = 'rgba(16,22,48,.6)'; C.lineWidth = 1.2; C.stroke();
  };
  arrow(36, '#ff7a3a', 1); arrow(25, '#3a8be0', -1); arrow(15, '#4fae4a', 1);
  iconOn('globe', .5, .5, 50, 18);
  lightDot(.5, .5, 30, 18, 'rgba(255,220,140,.7)');
};
ART.atelier = s => ART.shop('atelier', s); ART.jardinerie = s => ART.shop('jardinerie', s); ART.boulangerie = s => ART.shop('boulangerie', s);
ART.quincaillerie = s => ART.shop('quincaillerie', s); ART.meubles = s => ART.shop('meubles', s); ART.mode = s => ART.shop('mode', s); ART.electronique = s => ART.shop('electronique', s);

/* hauteur maximale (px) dessinée par type, pour dimensionner les images */
function artTop(t, lvl, tier) {
  if (t === 'maison') { if (lvl <= 2) return 60; const f = Math.round(RES_FLOORS[lvl] * (1 + .12 * tier)); return 10 + f * (f > 14 ? 7 : 9) + 12 + 80; }
  return { panneau: 70, tour: 360, granderoue: 170, usine: 70, centrale: 70, chateau: 80, mairie: 120, gare: 60, pompiers: 60, site: 110 }[t] || 70;
}

/* ---------- cache d'images ---------- */
const SPR = { map: new Map(), px: 0, budget: 48e6, pending: false };
function spriteKey(t, lvl, v, tier, sc, nb) { return t + '|' + lvl + '|' + v + '|' + tier + '|' + sc + '|' + nb; }
function getSprite(t, lvl, v, tier, sc, nb, w, d, extra) {
  const k = spriteKey(t, lvl, v, tier, sc, nb) + (extra || '');
  let s = SPR.map.get(k);
  if (s) { SPR.map.delete(k); SPR.map.set(k, s); return s; }
  const top = artTop(t, lvl, tier) + 10, pad = 6;
  const left = -d * HW - pad, right = w * HW + pad, bottom = (w + d) * HH + pad;
  const W = Math.ceil((right - left) * sc), H = Math.ceil((bottom + top) * sc);
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const lc = document.createElement('canvas'); lc.width = W; lc.height = H;
  C = cv.getContext('2d'); L = lc.getContext('2d');
  [C, L].forEach(c => { c.setTransform(sc, 0, 0, sc, -left * sc, top * sc); c.lineJoin = 'round'; });
  const was = SPR.pending; SPR.pending = false;
  try {
    if (t === 'site') drawSite(w, d, lvl / 10);
    else if (t === 'maison') drawRes(lvl, v, tier);
    else if (ART[t]) ART[t]();
  } catch (e) { console.error('art', t, e); }
  const incomplete = SPR.pending; SPR.pending = was || incomplete;
  if (nb > 0) { // nuit : assombrir puis allumer les fenêtres
    C.setTransform(1, 0, 0, 1, 0, 0);
    C.globalCompositeOperation = 'source-atop';
    C.fillStyle = `rgba(14,20,58,${.62 * nb / 4})`; C.fillRect(0, 0, W, H);
    C.globalCompositeOperation = 'lighter'; C.globalAlpha = Math.min(1, nb / 3);
    C.drawImage(lc, 0, 0);
    C.globalAlpha = 1; C.globalCompositeOperation = 'source-over';
  }
  C = L = null;
  s = { cv, ox: -left, oy: top, sc, W, H };
  if (!incomplete) {
    SPR.map.set(k, s); SPR.px += W * H;
    while (SPR.px > SPR.budget && SPR.map.size > 1) { const [k0, s0] = SPR.map.entries().next().value; SPR.map.delete(k0); SPR.px -= s0.W * s0.H; }
  }
  return s;
}
function clearSprites() { SPR.map.clear(); SPR.px = 0; }

/* petites images : arbres et voitures */
function miniSprite(key, w, h, ox, oy, sc, fn) {
  const k = 'mini|' + key + '|' + sc;
  let s = SPR.map.get(k); if (s) return s;
  const cv = document.createElement('canvas'); cv.width = Math.ceil(w * sc); cv.height = Math.ceil(h * sc);
  C = cv.getContext('2d'); L = null; C.setTransform(sc, 0, 0, sc, ox * sc, oy * sc); C.lineJoin = 'round';
  fn(); C = null;
  s = { cv, ox, oy, sc, W: cv.width, H: cv.height }; SPR.map.set(k, s); SPR.px += cv.width * cv.height; return s;
}
