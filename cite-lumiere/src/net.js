'use strict';
/* ================= Mode en ligne (Firebase, gratuit) =================
   Pour l'activer : crée un projet Firebase, active « Authentication › Anonyme » et « Realtime Database »,
   colle les règles du fichier firebase-regles.json, puis remplis les deux valeurs ci-dessous. */
const ONLINE = {
  apiKey: '',   // ex. 'AIzaSy...'
  dbUrl: ''     // ex. 'https://cite-lumiere-default-rtdb.europe-west1.firebasedatabase.app'
};
const NET = {
  on: false, uid: null, tok: null, exp: 0, rt: null, lastPub: 0, lastSig: '',
  async init() {
    if (!ONLINE.apiKey || !ONLINE.dbUrl) return false;
    try {
      const s = JSON.parse(localStorage.getItem('citeLumiere.net') || 'null');
      if (s && s.rt) { this.rt = s.rt; this.uid = s.uid; await this.refresh(); }
      else await this.signup();
      this.on = !!this.tok;
      if (this.on) { this.publish(true); this.checkMine(); setInterval(() => { this.publish(); this.checkMine(); }, 60000); }
    } catch (e) { console.warn('en ligne', e); this.on = false; }
    return this.on;
  },
  async signup() {
    const r = await this.fx(`https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=${ONLINE.apiKey}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ returnSecureToken: true }) });
    const j = await r.json(); if (!j.idToken) throw new Error('auth');
    this.tok = j.idToken; this.rt = j.refreshToken; this.uid = j.localId; this.exp = now() + (+j.expiresIn - 120) * 1000;
    localStorage.setItem('citeLumiere.net', JSON.stringify({ rt: this.rt, uid: this.uid }));
  },
  async refresh() {
    const r = await this.fx(`https://securetoken.googleapis.com/v1/token?key=${ONLINE.apiKey}`, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: 'grant_type=refresh_token&refresh_token=' + encodeURIComponent(this.rt) });
    const j = await r.json(); if (!j.id_token) { await this.signup(); return; }
    this.tok = j.id_token; this.rt = j.refresh_token; this.uid = j.user_id; this.exp = now() + (+j.expires_in - 120) * 1000;
    localStorage.setItem('citeLumiere.net', JSON.stringify({ rt: this.rt, uid: this.uid }));
  },
  fx(url, opt) { const c = new AbortController(), t = setTimeout(() => c.abort(), 9000); return fetch(url, Object.assign({ signal: c.signal }, opt || {})).finally(() => clearTimeout(t)); },
  async db(path, method, body, query) {
    if (!this.on && !this.tok) throw new Error('hors ligne');
    if (now() > this.exp) await this.refresh();
    const q = new URLSearchParams(Object.assign({ auth: this.tok }, query || {}));
    const r = await this.fx(`${ONLINE.dbUrl}/${path}.json?${q}`, { method: method || 'GET', headers: body !== undefined ? { 'Content-Type': 'application/json' } : {}, body: body !== undefined ? JSON.stringify(body) : undefined });
    if (r.status === 401 || r.status === 403) return { denied: true };
    if (!r.ok) throw new Error('db ' + r.status);
    return r.json();
  },
  /* ma ville, visible par les autres */
  async publish(force) {
    if (!this.on || W.visit) return;
    const sig = [G.name, G.lvl, CITY.pop, G.bld.length, G.roads.length, CITY.maxRes].join('|');
    if (!force && (sig === this.lastSig || now() - this.lastPub < 120000)) return;
    this.lastSig = sig; this.lastPub = now();
    try {
      await this.db('players/' + this.uid, 'PUT', { city: String(G.name).slice(0, 24), name: String(G.mayor || '').slice(0, 24), lvl: G.lvl, pop: CITY.pop, ts: { '.sv': 'timestamp' } });
      await this.db('cities/' + this.uid, 'PUT', { d: encodeCity(), ts: { '.sv': 'timestamp' } });
    } catch (e) { console.warn('publication', e); }
  },
  async cities(tab) {
    const q = tab === 'top' ? { orderBy: '"pop"', limitToLast: '50' } : { orderBy: '"ts"', limitToLast: '40' };
    const o = await this.db('players', 'GET', undefined, q) || {};
    let l = Object.keys(o).map(uid => Object.assign({ uid }, o[uid])).filter(p => p && typeof p.pop === 'number');
    l.sort((a, b) => tab === 'top' ? b.pop - a.pop : (b.ts || 0) - (a.ts || 0));
    if (tab !== 'top') { l = l.filter(p => p.uid !== this.uid); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } l = l.slice(0, 20); }
    return l.map(p => ({ uid: p.uid, city: String(p.city || 'Ville').slice(0, 24), name: String(p.name || '').slice(0, 24), lvl: p.lvl | 0, pop: p.pop | 0 }));
  },
  async city(uid) {
    const o = await this.db('cities/' + uid);
    if (!o || typeof o.d !== 'string' || o.d.length > 60000) return null;
    return decodeCity(o.d);
  },
  like(uid) { return this.db('likes/' + uid + '/' + this.uid, 'PUT', true).catch(() => { }); },
  /* marché entre joueurs */
  async sellOnline(l) {
    try {
      const r = await this.db('market', 'POST', { seller: this.uid, sname: String(G.name).slice(0, 24), it: l.it, n: l.n, p: l.p, ts: { '.sv': 'timestamp' } });
      if (r && r.name) { l.oid = r.name; save(); }
    } catch (e) { console.warn('vente en ligne', e); }
  },
  async market() {
    try {
      const o = await this.db('market', 'GET', undefined, { orderBy: '"ts"', limitToLast: '80' }) || {};
      const lim = now() - 2 * 864e5;
      let l = Object.keys(o).map(id => Object.assign({ lid: id }, o[id])).filter(x => x && !x.buyer && x.seller !== this.uid && IT[x.it] && x.ts > lim && x.n >= 1 && x.n <= 10);
      for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; }
      return l.slice(0, 9).map(x => ({ lid: x.lid, it: x.it, n: x.n | 0, p: Math.max(1, x.p | 0), s: String(x.sname || 'Un maire').slice(0, 24), sold: 0 }));
    } catch (e) { return []; }
  },
  async sellerListings(uid) {
    try {
      const o = await this.db('market', 'GET', undefined, { orderBy: '"seller"', equalTo: JSON.stringify(uid) }) || {};
      return Object.keys(o).map(id => Object.assign({ lid: id }, o[id])).filter(x => !x.buyer && IT[x.it]).map(x => ({ lid: x.lid, it: x.it, n: x.n | 0, p: Math.max(1, x.p | 0), s: String(x.sname || '').slice(0, 24), sold: 0 }));
    } catch (e) { return []; }
  },
  async buy(o) { // la base refuse un 2e acheteur : le premier gagne
    if (G.coins < o.p) return 'coins';
    try {
      const r = await this.db('market/' + o.lid + '/buyer', 'PUT', this.uid);
      if (r && r.denied) return 'gone';
      G.coins -= o.p; addItem(o.it, o.n); bump('buy'); ev('buy'); save(); return true;
    } catch (e) { return 'err'; }
  },
  async checkMine() { // mes objets vendus pendant mon absence
    for (const l of G.mk.list.filter(x => x.oid && !x.sold)) {
      try {
        const o = await this.db('market/' + l.oid);
        if (!o) { l.oid = null; continue; }
        if (o.buyer && o.buyer !== this.uid) { l.sold = 1; l.by = 'Un autre maire'; emit('sold', l); this.db('market/' + l.oid, 'DELETE').catch(() => { }); }
      } catch (e) { }
    }
    save();
  },
  async cancel(l) { // je reprends mon objet (seulement s'il n'est pas déjà vendu)
    try {
      const r = await this.db('market/' + l.oid + '/buyer', 'PUT', this.uid);
      if (r && r.denied) { l.sold = 1; l.by = 'Un autre maire'; emit('sold', l); return 'sold'; }
      this.db('market/' + l.oid, 'DELETE').catch(() => { }); l.oid = null; return true;
    } catch (e) { return true; }
  },
  async npcSell(l) { // un marchand achète : on retire l'annonce en ligne d'abord
    l.pend = 1;
    const r = await this.cancel(l);
    l.pend = 0;
    if (r !== 'sold') { l.sold = 1; l.by = pick(NPC_NAMES); emit('sold', l); }
    save();
  }
};

/* ================= Villes de démonstration (hors ligne) ================= */
const DEMO = [
  { name: 'Port-Soleil', mayor: 'Inès', seed: 11, lvl: 14, size: 3 },
  { name: 'Val-d\'Azur', mayor: 'Léo', seed: 23, lvl: 22, size: 4 },
  { name: 'Mont-Clair', mayor: 'Sami', seed: 37, lvl: 8, size: 2 },
  { name: 'Grand-Lac', mayor: 'Jade', seed: 41, lvl: 30, size: 5 }
];
function demoList() { return DEMO.map(d => ({ uid: 'demo' + d.seed, demo: true, city: d.name + ' (démo)', name: d.mayor, lvl: d.lvl, pop: demoCity(d, true) })); }
function demoCity(p, popOnly) {
  const d = DEMO.find(x => 'demo' + x.seed === p.uid) || p;
  const r = rng(d.seed), w = { road: new Uint8Array(N * N), occ: new Int32Array(N * N), tree: new Uint8Array(N * N), blocks: new Uint8Array(NB * NB), bld: [], conn: new Uint8Array(N * N) };
  const half = Math.ceil(d.size / 2), b0 = Math.max(0, 3 - half), b1 = Math.min(NB - 1, 2 + half - (d.size % 2 ? 0 : 0));
  for (let by = b0; by <= b1; by++) for (let bx = b0; bx <= b1; bx++) w.blocks[by * NB + bx] = 1;
  const x0 = b0 * BS, x1 = (b1 + 1) * BS;
  for (let y = x0; y < x1; y++) for (let x = x0; x < x1; x++) if ((x - x0) % 6 === 3 || (y - x0) % 6 === 3) w.road[idx(x, y)] = 1;
  let id = 1, pop = 0;
  const put = (t, x, y, lvl, v, tier) => {
    const bd = BT[t];
    for (let j = y; j < y + bd.d; j++) for (let i = x; i < x + bd.w; i++) if (!inMap(i, j) || w.road[idx(i, j)] || w.occ[idx(i, j)] || !w.blocks[blockOf(i, j)]) return false;
    const b = { id: id++, t, x, y, lvl: lvl || 0, v: v || 0, st: { tier: tier || 0, conn: 1 } }; w.bld.push(b);
    for (let j = y; j < y + bd.d; j++) for (let i = x; i < x + bd.w; i++) w.occ[idx(i, j)] = b.id;
    if (t === 'maison') pop += Math.round(RES_POP[b.lvl] * (1 + .2 * b.st.tier));
    return true;
  };
  const cxm = (x0 + x1) / 2;
  put('mairie', Math.floor(cxm) - 2 + ((Math.floor(cxm) - 2 - x0) % 6 === 3 ? 1 : 0), Math.floor(cxm) - 2, 0);
  const extras = ['usine', 'usine', 'atelier', 'jardinerie', 'boulangerie', 'quincaillerie', 'marche', 'gare', 'centrale', 'chateau', 'dechets', 'pompiers', 'police', 'clinique', 'meubles', 'mode', 'solaire', 'granderoue', 'tour', 'grandparc', 'jardin', 'kiosque'];
  const allowed = extras.filter(t => BT[t].l <= d.lvl);
  // îlots entre les routes
  const cells = [];
  for (let y = x0 + 4; y < x1 - 1; y += 6) for (let x = x0 + 4; x < x1 - 1; x += 6) cells.push([x, y]);
  cells.sort(() => r() - .5);
  let k = 0;
  cells.forEach(([x, y]) => {
    const dist = Math.hypot(x - cxm, y - cxm) / (x1 - x0);
    const spots = [[x, y], [x + 2, y], [x, y + 2], [x + 2, y + 2]];
    if (k < allowed.length && r() < .45) { const t = allowed[k++]; if (put(t, x, y)) return; }
    spots.forEach(([a, b]) => {
      if (r() < .12) { put(pick2(r, ['fontaine', 'statue', 'bosquet', 'banc']), a, b) || put('bosquet', a + 1, b + 1); return; }
      const maxL = Math.min(RES_MAX, 2 + Math.floor(d.lvl / 3));
      const lvl = clamp(Math.round(maxL * (1 - dist * 1.3) + (r() - .5) * 3), 1, maxL);
      put('maison', a, b, lvl, Math.floor(r() * 4096), clamp(Math.floor((1 - dist * 1.6) * 3 + r()), 0, 3));
    });
  });
  if (popOnly) return pop;
  for (let i = 0; i < N * N; i++) { const x = i % N, y = i / N | 0; if (w.blocks[blockOf(x, y)] && !w.road[i] && !w.occ[i] && hash2(x, y, 9 + d.seed) < .3) w.tree[i] = 1 + (hash2(x, y, 3) * 3 | 0); }
  return { w, name: d.name, lvl: d.lvl, pop, seed: d.seed };
}
function pick2(r, a) { return a[Math.floor(r() * a.length)]; }
