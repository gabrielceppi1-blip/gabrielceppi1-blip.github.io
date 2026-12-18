'use strict';
/* ================= Budget, impôts, règles de la ville et quartiers ================= */
const TAXK = [['r', 'Habitations', 'home', '#22c55e'], ['c', 'Commerces', 'cart', '#3b82f6'], ['i', 'Industries', 'fer', '#eab308']];
const BUDK = [
  ['svc', 'Sécurité et santé', 'feu', 'Pompiers, police et clinique protègent plus loin.'],
  ['net', 'Eau, électricité, déchets', 'elec', 'Chaque centrale, château d\'eau et déchetterie fournit plus.'],
  ['parc', 'Parcs et jardins', 'pousse', 'Les parcs embellissent plus les quartiers autour.'],
];
// entretien en pièces par heure, budget à 100 %
const UPK = { centrale: 8, chateau: 6, dechets: 10, solaire: 22, epuration: 26, tri: 30, pompiers: 12, police: 15, clinique: 18 };
// règles de la ville : c = pièces par heure pour 100 habitants
const POLS = [
  { k: 'lampe', n: 'Ampoules économes', ic: 'ampoule', l: 3, c: 2, d: 'La ville consomme 25 % d\'électricité en moins.' },
  { k: 'velo', n: 'Pistes cyclables', ic: 'bike', l: 4, c: 3, d: 'Moins de voitures dans les rues. Les habitants sont plus heureux.' },
  { k: 'eau', n: 'Eau économisée', ic: 'eau', l: 4, c: 2, d: 'La ville consomme 25 % d\'eau en moins.' },
  { k: 'recy', n: 'Tri sélectif', ic: 'dech', l: 5, c: 2, d: 'Les habitants jettent 30 % de déchets en moins.' },
  { k: 'marche', n: 'Marchés de quartier', ic: 'cart', l: 5, c: 3, d: 'Les commerces ont plus envie de s\'installer.' },
  { k: 'aide', n: 'Aide aux entreprises', ic: 'fer', l: 5, c: 3, d: 'Les industries ont plus envie de s\'installer.' },
  { k: 'filtre', n: 'Filtres à fumée', ic: 'smog', l: 6, c: 4, d: 'Les industries polluent deux fois moins, mais un peu moins d\'entreprises viennent.' },
  { k: 'alarme', n: 'Détecteurs de fumée', ic: 'feu', l: 6, c: 2, d: 'Un incendie sur deux est évité avant de démarrer.' },
  { k: 'jardin', n: 'Jardins fleuris', ic: 'pousse', l: 7, c: 3, d: 'Les parcs embellissent 25 % de plus. Les habitants sourient.' },
];
const taxOf = k => { const t = G.tx && G.tx[k]; return t == null ? 9 : t; };
const budOf = k => { const b = G.bud && G.bud[k]; return b == null ? 100 : b; };
const polOn = k => !!(G.pol && G.pol[k]);
const svcR = d => d.r * (.7 + .3 * budOf('svc') / 100); // portée des pompiers, police, clinique
const capK = () => .5 + .5 * budOf('net') / 100; // production des centrales
const parcK = () => (.5 + .5 * budOf('parc') / 100) * (polOn('jardin') ? 1.25 : 1); // beauté des parcs
const needK = u => u === 'elec' && polOn('lampe') ? .75 : u === 'eau' && polOn('eau') ? .75 : u === 'dech' && polOn('recy') ? .7 : 1;
const indPolK = () => polOn('filtre') ? .5 : 1;
const polCost = p => Math.max(5, Math.round(p.c * (CITY.pop || 0) / 100));
const taxMul = k => { const t = taxOf(k); return t <= 9 ? t / 9 : 1 + (t - 9) / 9 * .6; }; // au-dessus de 9 %, chaque point rapporte moins
const taxDem = k => { const t = taxOf(k); return (t - 9) * .06 + Math.max(0, t - 12) * .06; }; // et fait fuir de plus en plus
function cityHappyAdj() { const t = taxOf('r'); return -(t - 9) * .012 - Math.max(0, t - 12) * .02 + (polOn('velo') ? .03 : 0) + (polOn('jardin') ? .02 : 0); }
function cityDemAdj(D) {
  if (polOn('marche')) D.zc = clamp(D.zc + .15, -1, 1);
  if (polOn('aide')) D.zi = clamp(D.zi + .15, -1, 1);
  if (polOn('filtre')) D.zi = clamp(D.zi - .08, -1, 1);
}
/* recettes et dépenses de l'heure */
function cityMoney(pop, happy, jc, ji) {
  const f = 1 + CITY.bonus;
  const inc = { r: pop * 1.35 * (.5 + .5 * happy) * taxMul('r') * f, c: jc * 1.6 * taxMul('c') * f, i: ji * 1.3 * taxMul('i') * f, m: 30 * f };
  const exp = { svc: 0, net: 0, parc: 0, pol: 0 };
  G.bld.forEach(b => { if (b.bt) return; const d = BT[b.t]; if (d.cat === 'svc') exp.svc += UPK[b.t] || 0; else if (d.cat === 'util') exp.net += UPK[b.t] || 0; else if (d.cat === 'parc') exp.parc += d.b * .8; });
  exp.svc *= budOf('svc') / 100; exp.net *= budOf('net') / 100; exp.parc *= budOf('parc') / 100;
  POLS.forEach(p => { if (polOn(p.k)) exp.pol += polCost(p); });
  for (const k in inc) inc[k] = Math.round(inc[k]);
  for (const k in exp) exp[k] = Math.round(exp[k]);
  const tin = inc.r + inc.c + inc.i + inc.m, tout = exp.svc + exp.net + exp.parc + exp.pol;
  CITY.inc = inc; CITY.exp = exp; CITY.tin = tin; CITY.tout = tout; CITY.net = tin - tout;
  CITY.rate = Math.max(0, tin - tout);
}
function setTax(k, v) { G.tx = G.tx || {}; G.tx[k] = clamp(Math.round(v), 0, 20); }
function setBud(k, v) { G.bud = G.bud || {}; G.bud[k] = clamp(Math.round(v / 5) * 5, 50, 150); }
function togglePol(k) {
  const p = POLS.find(x => x.k === k); if (!p || G.lvl < p.l) return false;
  G.pol = G.pol || {}; G.pol[k] = G.pol[k] ? 0 : 1; recalc(); save(); return true;
}

/* ---------- quartiers : un bloc de 8 x 8 cases = un quartier ---------- */
const DNAMES = ['Le Centre', 'Les Tilleuls', 'Bellevue', 'Le Moulin', 'Les Coteaux', 'La Gare', 'Les Acacias', 'Le Port', 'La Colline', 'Les Prés', 'Beauséjour', 'Les Glycines', 'Les Vignes', 'Le Lac', 'Les Pins', 'Montplaisir', 'Les Roses', 'La Source', 'Le Parc', 'Les Hauts', 'Les Jardins', 'Bel-Air', 'La Fontaine', 'Les Charmes', 'Le Marais', 'Les Lilas', 'Le Belvédère', 'Les Platanes', 'La Prairie', 'Le Clos', 'Les Érables', 'Les Mûriers', 'La Forge', 'Les Cerisiers', 'Les Saules', 'Le Verger'];
function hallBlock() { if (G.hb0 != null) return G.hb0; const h = G.bld.find(b => b.t === 'mairie'); const k = h ? ((h.y + 1) / BS | 0) * NB + ((h.x + 1) / BS | 0) : 14; if (h) G.hb0 = k; return k; } // noms figés : déplacer la mairie ne renomme pas les quartiers
function distName(i) { if (G.dn && G.dn[i]) return G.dn[i]; const n = DNAMES.length; return DNAMES[(((i - hallBlock()) * 7) % n + n) % n]; }
function distOf(b) { const d = BT[b.t]; return (Math.floor(b.y + d.d / 2) / BS | 0) * NB + (Math.floor(b.x + d.w / 2) / BS | 0); }
function distStats() {
  const S = {};
  G.bld.forEach(b => {
    const d = BT[b.t]; if (d.fixed && b.t !== 'mairie') return;
    const i = distOf(b), s = S[i] || (S[i] = { i, n: 0, pop: 0, jobs: 0, hap: 0, nh: 0, lv: 0, nl: 0, pol: 0, z: [0, 0, 0, 0] });
    s.n++; const st = b.st || {};
    if (b.t === 'maison' || b.t === 'zr') { s.pop += st.pop || 0; if (st.hap != null && !b.bt) { s.hap += st.hap; s.nh++; } }
    if (st.jobs) s.jobs += st.jobs;
    if (d.z) { s.z[d.z]++; s.lv += st.lv || 0; s.nl++; s.pol = Math.max(s.pol, st.pol || 0); }
    else if (st.tier != null) { s.lv += st.tier; s.nl++; }
  });
  return Object.values(S).filter(s => s.n >= 2).map(s => ({ ...s, name: distName(s.i), hap: s.nh ? s.hap / s.nh : -1, lv: s.nl ? s.lv / s.nl : 0, kind: distKind(s) })).sort((a, c) => c.pop + c.jobs - a.pop - a.jobs);
}
function distKind(s) {
  const [, r, c, i] = s.z, t = r + c + i; if (!t) return '';
  if (i / t > .5) return 'Quartier industriel'; if (c / t > .5) return 'Quartier commerçant'; if (r / t > .6) return 'Quartier résidentiel'; return 'Quartier mixte';
}
function renameDist(i, v) { v = String(v || '').trim().slice(0, 22); G.dn = G.dn || {}; if (v) G.dn[i] = v; else delete G.dn[i]; save(); }
