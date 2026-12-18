'use strict';
/* ================= Le temps qui passe et les habitants qui parlent ================= */
const SIM = { k: 1 }; // vitesse de la ville : 0 = pause, 1, 2 ou 3
const CLK_RATE = 1.5; // minutes de la ville par seconde réelle : une journée dure 16 minutes
function clockTick(dt) { G.clk = (G.clk == null ? 8 * 60 : G.clk) + Math.min(dt, 5000) / 1000 * CLK_RATE * SIM.k; }
const clkM = () => (G && G.clk != null ? G.clk : 480);
const clkDay = () => Math.floor(clkM() / 1440) + 1;
const clkH = () => (clkM() % 1440) / 60;
const clkHM = () => { const m = Math.floor(clkM() % 1440); return String(m / 60 | 0).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); };

/* ---------- le fil des habitants ---------- */
const FNAMES = ['Léa', 'Hugo', 'Chloé', 'Lucas', 'Emma', 'Nathan', 'Inès', 'Louis', 'Jade', 'Gabriel', 'Manon', 'Arthur', 'Sarah', 'Jules', 'Camille', 'Adam', 'Zoé', 'Paul', 'Alice', 'Noah', 'Lina', 'Tom', 'Rose', 'Sacha', 'Yasmine', 'Théo', 'Anaïs', 'Mehdi', 'Clara', 'Enzo', 'Nora', 'Malik', 'Lou', 'Ibrahim', 'Eva', 'Kenzo'];
// « à Les Saules » -> « aux Saules », « de Le Port » -> « du Port »
const aN = n => /^Les /.test(n) ? 'aux ' + n.slice(4) : /^Le /.test(n) ? 'au ' + n.slice(3) : /^La /.test(n) ? 'à la ' + n.slice(3) : /^L'/.test(n) ? 'à l\'' + n.slice(2) : 'à ' + n;
const deN = n => /^Les /.test(n) ? 'des ' + n.slice(4) : /^Le /.test(n) ? 'du ' + n.slice(3) : /^La /.test(n) ? 'de la ' + n.slice(3) : /^L'/.test(n) ? 'de l\'' + n.slice(2) : (/^[AEIOUYÉÈÂ]/i.test(n) ? 'd\'' : 'de ') + n;
const cap = t => t[0].toUpperCase() + t.slice(1);
const someone = () => pick(FNAMES) + ' ' + 'BCDFGHLMNPRST'[Math.floor(R() * 13)] + '.';
const FEED = { t: 12000, unread: 0 };
function feedPick() {
  const c = [], add = (w, x) => c.push([w, x]);
  const D = CITY.dem || {}, U = CITY.util || {}, city = G.name || 'ma ville', L = distStats(), dn = () => L.length ? pick(L).name : city;
  const sadD = L.filter(d => d.hap >= 0 && d.hap < .5), polD = L.filter(d => d.pol > 1.5);
  const UM = { elec: () => `Encore une coupure de courant ${aN(dn())}. On fait comment pour charger nos téléphones ?`, eau: () => `Plus une goutte d'eau au robinet ${aN(dn())}. Il faut un château d'eau !`, dech: () => `Les poubelles débordent ${aN(dn())}. Ça ne sent pas bon du tout.` };
  for (const u in UM) if (U[u] && U[u].on && U[u].d > U[u].s) add(6, UM[u]());
  if (polD.length) add(4, `On respire mal ${aN(pick(polD).name)} : les usines sont trop près des maisons.`);
  if (sadD.length) add(3, `${cap(aN(pick(sadD).name))}, on n'a ni pompiers, ni police, ni clinique à côté. Ça m'inquiète.`);
  if (D.zc > .5) add(3, 'Il n\'y a presque aucun magasin près de chez moi. Qui ouvre une boutique ?');
  if (D.zi > .5) add(2, 'Les magasins manquent de marchandises : il faudrait plus d\'industries.');
  if (D.zr > .5) add(3, `Tout le monde veut habiter ${aN(city)} ! Il faut plus de logements.`);
  if (CITY.workers > (CITY.jobs || 0) * 1.15 + 20) add(3, 'Je cherche du travail depuis des semaines… Il n\'y a pas assez d\'emplois.');
  let hot = 0; if (typeof INFO !== 'undefined') for (let i = 0; i < N * N; i++) if (INFO.heat[i] > 1.2) hot++;
  if (hot > 6) add(3, 'Encore coincé dans les bouchons ce matin. Il faut d\'autres routes !');
  if (taxOf('r') >= 13) add(4, 'Les impôts sont beaucoup trop chers. Je pense à déménager.');
  if (taxOf('r') <= 5) add(2, `Des impôts aussi bas ? Je reste ${aN(city)} pour toujours !`);
  if (CITY.net < 0) add(3, 'Il paraît que la mairie dépense plus qu\'elle ne gagne…');
  if (polOn('velo')) add(1, 'J\'adore les pistes cyclables, je vais au travail à vélo maintenant !');
  if (polOn('filtre')) add(1, 'L\'air est bien plus pur depuis les filtres sur les usines.');
  if (polOn('recy')) add(1, 'Je trie mes déchets maintenant. C\'est simple et c\'est utile.');
  if (polOn('jardin')) add(1, 'Les jardins fleuris de la ville sont magnifiques.');
  if (CITY.happy > .75) add(2, `${dn()}, c'est vraiment le plus beau quartier ${deN(city)}.`);
  const h = clkH();
  if (h >= 20 || h < 6) add(1.2, `Les lumières ${deN(city)} la nuit, c'est magique.`); else if (h < 9.5) add(1.2, 'Un bon café et c\'est parti pour la journée !'); else if (h > 17) add(1, 'Enfin fini le travail. Une balade au parc avant de rentrer ?');
  add(1, `Belle journée ${aN(city)} aujourd'hui !`); add(.8, `Qui vient au marché ${deN(dn())} samedi ?`); add(.5, 'Quelqu\'un a vu mon chat ? Il est roux avec une tache blanche.');
  add(.6, `Je viens d'emménager ${aN(dn())}. Les voisins sont adorables !`);
  const last = G.feed && G.feed.length ? G.feed[G.feed.length - 1].x : '';
  for (let k = 0; k < 4; k++) { let s = 0; for (const [w] of c) s += w; let r = R() * s; for (const [w, x] of c) if ((r -= w) <= 0) { if (x !== last) return x; break; } }
  return c[c.length - 1][1];
}
function feedTick(dt) {
  if (W.visit || !SIM.k || (CITY.pop || 0) < 15) return null;
  FEED.t -= dt * SIM.k; if (FEED.t > 0) return null;
  FEED.t = (35 + R() * 40) * 1000;
  const m = { n: someone(), x: feedPick(), d: clkDay(), h: clkHM() };
  G.feed = (G.feed || []).slice(-29); G.feed.push(m); FEED.unread++;
  return m;
}
/* ---------- qui est dans cette voiture ? ---------- */
const VEH = { pompiers: 'Camion de pompiers', police: 'Voiture de police', ambulance: 'Ambulance', poubelle: 'Camion-poubelle', bus: 'Bus de la ville', camion: 'Camion de livraison', utilitaire: 'Camionnette', taxi: 'Taxi' };
function carStory(c) {
  if (!c.nm) c.nm = someone();
  const veh = VEH[c.kind], g = c.goal;
  if (c.kind === 'pompiers' || c.kind === 'police' || c.kind === 'ambulance') return { n: veh, why: 'Patrouille dans la ville', to: '' };
  if (c.kind === 'poubelle') return { n: veh, why: 'Ramasse les poubelles', to: '' };
  if (c.kind === 'bus') return { n: veh, why: 'Emmène les habitants', to: '' };
  let why = 'Se promène en ville', to = '';
  if (g && g.gate) { why = 'Quitte la ville par l\'autoroute'; }
  else if (g && g.b) {
    const b = g.b, d = BT[b.t], cat = d.cat;
    to = shortName(b) + ' · ' + distName(distOf(b));
    why = c.kind === 'camion' || c.kind === 'utilitaire' ? 'Livre des marchandises' : cat === 'res' || cat === 'zr' ? 'Rentre à la maison' : cat === 'com' || cat === 'zc' ? 'Va faire les courses' : cat === 'parc' ? 'Va se promener' : cat === 'cult' ? 'Va se divertir' : b.t === 'mairie' ? 'A rendez-vous à la mairie' : 'Va au travail';
  }
  return { n: veh ? veh + ' · ' + c.nm : c.nm, why, to };
}
