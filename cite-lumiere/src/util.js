'use strict';
/* ================= Petits outils ================= */
function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hexRgb = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
function shade(c, k) {
  const v = hexRgb(c).map(x => k <= 1 ? x * k : x + (255 - x) * (k - 1));
  return '#' + v.map(x => Math.max(0, Math.min(255, Math.round(x))).toString(16).padStart(2, '0')).join('');
}
function mixc(a, b, t) { const A = hexRgb(a), B2 = hexRgb(b); return '#' + A.map((v, i) => Math.round(v + (B2[i] - v) * t).toString(16).padStart(2, '0')).join(''); }
const lerp = (a, b, t) => a + (b - a) * t;
const DEG = Math.PI / 180;
function mixHex(a, b, k) { const x = hexRgb(a), y = hexRgb(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * k).toString(16).padStart(2, '0')).join(''); }
