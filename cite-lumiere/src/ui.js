'use strict';
/* ================= Interface ================= */
const $ = s => document.querySelector(s);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const NAT = window.CiteNative || null;
const mini = (id, v, cls) => `<span class="mini${cls ? ' ' + cls : ''}">${ic(id)}${v}</span>`;
const UI = { cur: null, sell: null, stTab: 'all', bTab: 'res', stoTab: 'offres', wTab: 'villes', world: null };

/* ---------- messages ---------- */
function toast(msg, icon) {
  const box = $('#toast');
  for (const o of box.children) if (o.dataset.m === msg) o.remove(); // pas de doublons empilés
  const t = document.createElement('div'); t.className = 'tst'; t.dataset.m = msg; t.innerHTML = (icon ? ic(icon) : '') + '<span></span>';
  t.querySelector('span').textContent = msg;
  box.appendChild(t); while (box.children.length > 3) box.firstChild.remove();
  setTimeout(() => { t.style.transition = 'opacity .3s'; t.style.opacity = 0; setTimeout(() => t.remove(), 320); }, 2300);
}
on('toast', m => toast(m));

/* ---------- objets qui volent vers le haut de l'écran ---------- */
function targetOf(id) {
  if (id === 'coin') return $('#coinP'); if (id === 'gem') return $('#gemP'); if (id === 'xp') return $('#lvlBtn');
  return $('#bStock');
}
function fly(id, x, y, n, label) {
  const tg = targetOf(id); if (!tg) return;
  if (id === 'coin' || id === 'gem') FLYT[id] = Math.max(FLYT[id] || 0, performance.now() + 720);
  const r = tg.getBoundingClientRect(), tx = r.left - RD.ox + r.width / 2, ty = r.top - RD.oy + r.height / 2;
  const k = Math.min(n || 1, 6);
  for (let i = 0; i < k; i++) {
    const e = document.createElement('div'); e.className = 'f'; e.innerHTML = svgStr(id, 38);
    e.style.left = x + 'px'; e.style.top = y + 'px'; $('#fly').appendChild(e);
    const dx = (Math.random() - .5) * 70, dy = -30 - Math.random() * 40;
    e.animate([{ transform: 'translate(0,0) scale(.5)' }, { transform: `translate(${dx}px,${dy}px) scale(1.15)`, offset: .3 }, { transform: `translate(${tx - x}px,${ty - y}px) scale(.6)` }],
      { duration: 750 + i * 70, easing: 'cubic-bezier(.4,0,.6,1)' }).onfinish = () => { e.remove(); tg.classList.remove('pulse'); void tg.offsetWidth; tg.classList.add('pulse'); if (i === 0) sfx(id === 'coin' ? 'coin' : 'pop'); };
  }
  if (label) {
    const t = document.createElement('div'); t.className = 'ft'; t.textContent = label; t.style.left = x + 'px'; t.style.top = (y - 30) + 'px';
    $('#fly').appendChild(t); t.animate([{ transform: 'translate(-50%,0)', opacity: 1 }, { transform: 'translate(-50%,-50px)', opacity: 0 }], { duration: 1200 }).onfinish = () => t.remove();
  }
}
function floatTx(x, y, txt, col) {
  const t = document.createElement('div'); t.className = 'ft'; t.textContent = txt; t.style.left = x + 'px'; t.style.top = (y - 30) + 'px'; if (col) t.style.color = col;
  $('#fly').appendChild(t); t.animate([{ transform: 'translate(-50%,0)', opacity: 1 }, { transform: 'translate(-50%,-50px)', opacity: 0 }], { duration: 1300 }).onfinish = () => t.remove();
}
const flyAt = (got, b) => { const [x, y] = b ? bScreen(b) : center(); flyGot(got, x, y); };
function flyGot(got, x, y) { got.forEach(([id, n], i) => setTimeout(() => fly(id, x, y, Math.min(n, 5), '+' + fmt(n)), i * 160)); }
const center = () => [RD.W / 2, RD.H / 2];
function elCenter(el) { if (!el) return center(); const r = el.getBoundingClientRect(); return [r.left - RD.ox + r.width / 2, r.top - RD.oy + r.height / 2]; }

/* ---------- barre du haut ---------- */
let hudSig = '';
// compteurs qui défilent : ils montent quand les pièces arrivent, ils baissent tout de suite
const FLYT = {}, CNT = {};
function setCount(pid, id, v) {
  const el = $('#' + pid); let c = CNT[pid]; v = Math.floor(v);
  if (!c || !el.querySelector('span')) { el.innerHTML = ic(id) + `<span>${fmt(v)}</span><i class="plus">+</i>`; CNT[pid] = { id, v, to: v, raf: 0, t0: 0 }; return; }
  c.to = v;
  if (v <= c.v) { c.v = v; cancelAnimationFrame(c.raf); c.raf = 0; el.querySelector('span').textContent = fmt(v); return; }
  if (!c.raf) { c.t0 = performance.now() + 140; c.raf = requestAnimationFrame(() => rollStep(pid)); }
}
function rollStep(pid) {
  const c = CNT[pid], sp = $('#' + pid + ' span'); if (!c || !sp) { if (c) c.raf = 0; return; }
  const now = performance.now();
  if (now < Math.max(c.t0, FLYT[c.id] || 0)) { c.raf = requestAnimationFrame(() => rollStep(pid)); return; }
  const d = c.to - c.v;
  if (d <= 0) { c.v = c.to; sp.textContent = fmt(c.v); c.raf = 0; const el = $('#' + pid); el.classList.remove('roll'); return; }
  c.v = Math.min(c.to, c.v + Math.max(1, Math.ceil(d * .13)));
  sp.textContent = fmt(c.v); $('#' + pid).classList.add('roll'); c.raf = requestAnimationFrame(() => rollStep(pid));
}
function updHUD() {
  if (!G) return;
  const need = xpNext(G.lvl), p = clamp(G.xp / need, 0, 1);
  const D = CITY.dem || { zr: 0, zc: 0, zi: 0 };
  const sig = [G.coins | 0, G.gems, G.lvl, G.xp, CITY.pop, Math.round(D.zr * 20), Math.round(D.zc * 20), Math.round(D.zi * 20), Math.round(CITY.happy * 100), JSON.stringify(CITY.util), G.obj, giftReady(), dailyCount(), storageUsed(), chestReady(), G.tax | 0, W.visit ? 1 : 0].join('|');
  if (sig === hudSig) return; hudSig = sig;
  $('#lvlN').textContent = G.lvl;
  document.querySelectorAll('#bZone .rci i').forEach((e, k) => e.style.height = Math.round(2 + 14 * Math.max(0, D[['zr', 'zc', 'zi'][k]])) + 'px');
  updZDem();
  $('#xpRing').style.strokeDashoffset = 151 * (1 - p);
  setCount('coinP', 'coin', G.coins); setCount('gemP', 'gem', G.gems);
  $('#popP').innerHTML = ic('pop') + fmt(CITY.pop);
  $('#hapP').innerHTML = ic(CITY.happy >= .6 ? 'happy' : 'sad') + Math.round(CITY.happy * 100) + ' %';
  let u = '';
  [['elec', 'elec'], ['eau', 'eau'], ['dech', 'dech']].forEach(([k, icn]) => { const x = CITY.util[k]; if (x && x.on) u += `<span class="pill${x.d > x.s ? ' bad' : ''}">${ic(icn)}${Math.ceil(x.d - .01)}/${Math.round(x.s)}</span>`; });
  $('#util').innerHTML = u; updClock();
  // objectif
  const o = curObj(), ob = $('#obj');
  if (!o || W.visit || RD.mode.k !== 'view') ob.classList.add('hide');
  else {
    ob.classList.remove('hide');
    const lock = o.l && G.lvl < o.l, done = !lock && o.ok();
    ob.classList.toggle('done', done);
    ob.innerHTML = ic(done ? 'gift' : lock ? 'star' : 'list') + `<span class="tx"><small>${done ? 'TOUCHE POUR TA RÉCOMPENSE' : 'OBJECTIF'}</small>${esc(lock ? 'Atteins le niveau ' + o.l : o.t)}</span>`;
    RD.hint = !done && !lock && o.hint && BT[o.hint] ? o.hint : null;
    document.querySelectorAll('.hint').forEach(e => e.classList.remove('hint'));
    if (!done && !lock && o.hint && !BT[o.hint]) { const e = document.getElementById(o.hint); if (e) e.classList.add('hint'); }
  }
  const badge = (sel, n) => { const e = $(sel); let bd = e.querySelector('.badge'); if (n) { if (!bd) { bd = document.createElement('span'); bd.className = 'badge'; e.appendChild(bd); } bd.textContent = n === true ? '!' : n; } else if (bd) bd.remove(); };
  badge('#bGift', giftReady()); $('#bGift').classList.toggle('glow', giftReady());
  badge('#bDaily', dailyCount());
  badge('#bStore', chestReady());
  badge('#bEvt', G.wkPrev || passReady() ? '!' : 0);
  badge('#bStock', storageUsed() >= storageCap() ? '!' : 0);
}
function dailyCount() { return G.daily ? G.daily.m.filter(m => m.p >= m.n && !m.ok).length + (G.daily.m.every(m => m.ok) && !G.daily.chest ? 1 : 0) : 0; }
function buildBars() {
  $('#bGift').innerHTML = ic('gift'); $('#bEvt').innerHTML = ic('trophy'); $('#bDaily').innerHTML = ic('list'); $('#bStore').innerHTML = ic('gem'); $('#bWorld').innerHTML = ic('globe') + '<span>Villes</span>'; $('#bSet').innerHTML = ic('gear'); $('#bLbl').innerHTML = ic('eye');
  $('#bBuild').innerHTML = ic('build') + '<span>Construire</span>'; $('#bRoad').innerHTML = ic('road') + '<span>Routes</span>';
  buildClock(); $('#bMap').innerHTML = ic('map') + '<span>Cartes</span>'; $('#bBud').innerHTML = ic('budget') + '<span>Budget</span>';
  $('#bZone').innerHTML = ic('zone') + '<span>Zones</span><b class="rci"><i style="--zc:#22c55e"></i><i style="--zc:#3b82f6"></i><i style="--zc:#eab308"></i></b>';
  $('#bStock').innerHTML = ic('box') + '<span>Entrepôt</span>'; $('#bTrade').innerHTML = ic('cart') + '<span>Échanges</span>';
  $('#popP').dataset.a = 'cityinfo'; $('#hapP').dataset.a = 'cityinfo'; $('#lvlBtn').dataset.a = 'lvlinfo';
}

/* ---------- feuille du bas ---------- */
function openSheet(k, p) { radOff(); UI.openT = performance.now(); if (p && p.t && BT[p.t] && k !== 'land') setTimeout(() => keepVisible(p), 30); UI.cur = { k, p }; renderSheet(true); $('#sheet').classList.add('on'); RD.sel = p && p.t ? p : null; }
function keepVisible(b) {
  const sh = $('#sheet'); if (!sh.classList.contains('on') || sh.classList.contains('tray')) return;
  const d = BT[b.t], free = RD.W - sh.offsetWidth, [sx, sy] = toScreen(b.x + d.w / 2, b.y + d.d / 2, 0);
  if (sx > 40 && sx < free - 40 && sy > 90 && sy < RD.H - 60) return;
  const [ax, az] = groundAt(sx, sy), [bx, bz] = groundAt(free / 2, RD.H * .55);
  focusTile(RD.cam.x + ax - bx, RD.cam.y + az - bz);
}
function closeSheet() { UI.cur = null; $('#sheet').classList.remove('on'); RD.sel = null; UI.sell = null; radOff(); }
function renderSheet(reset) {
  if (!UI.cur) return;
  if (!reset && UI.dragR && performance.now() - UI.dragR < 2000) return; // on ne casse pas un curseur qu'on fait glisser
  if (UI.cur.rad) { renderRad(); return; }
  const v = VIEWS[UI.cur.k](UI.cur.p);
  if (!v) { closeSheet(); return; }
  const body = $('#shB'), top = body.scrollTop;
  $('#shT').innerHTML = v.t;
  $('#shTabs').innerHTML = v.tabs ? `<div class="tabs">${v.tabs}</div>` : '';
  const bp = !v.nohead && UI.cur.p && UI.cur.p.t && BT[UI.cur.p.t] && UI.cur.k !== 'land' ? UI.cur.p : null;
  body.innerHTML = (bp ? bHead(bp) : '') + v.b;
  $('#sheet').style.setProperty('--cc', bp ? catOf(bp).c : '');
  $('#sheet').classList.toggle('bsh', !!bp);
  $('#sheet').classList.toggle('tall', !!v.tall); $('#sheet').classList.toggle('tray', !!v.tray);
  if (!reset) body.scrollTop = top; else body.scrollTop = 0;
  tickTimers();
}
function roleOf(t) {
  const d = BT[t];
  if (d.cat === 'util') return `+${Math.round(d.cap * capK())} ${{ elec: 'électricité', eau: 'eau', dech: 'déchets' }[d.u] || ''}`;
  if (d.cat === 'svc') return `Protège à ${Math.round(svcR(d))} cases`;
  if (d.cat === 'parc') return `Beauté +${d.b} autour`;
  if (d.cat === 'cult') return `Beauté +${d.b} · impôts +${d.tx} %`;
  return d.desc || '';
}
function bHead(b) {
  const d = BT[b.t], ci = catOf(b), res = d.cat === 'res';
  return `<div class="bhead" style="--c:${ci.c}">${res ? `<div class="bimg lvl"><b>${b.lvl || 1}</b><small>niveau</small></div>` : `<img class="bimg" alt="" src="${preview(b.t)}">`}
  <div class="tx"><span class="cat">${ic(ci.ic)}${ci.n}</span><p>${esc(d.desc || roleOf(b.t))}</p></div></div>`;
}
function tickTimers() {
  let fin = false;
  document.querySelectorAll('[data-end]').forEach(e => {
    const left = +e.dataset.end - now();
    if (left <= 0) { if (!e.dataset.fin) { e.dataset.fin = 1; fin = true; } e.textContent = e.dataset.done || 'Prêt !'; }
    else e.textContent = fmtT(left);
  });
  document.querySelectorAll('[data-pe]').forEach(e => { const s = +e.dataset.ps, en = +e.dataset.pe; e.style.width = clamp((now() - s) / (en - s) * 100, 0, 100) + '%'; });
  return fin;
}
const tabBtn = (a, p, on, icn, label, col) => `<button class="tab${on ? ' on' : ''}" data-a="${a}" data-p="${p}"${col ? ` style="--c:${col}"` : ''}>${ic(icn)}${label}</button>`;
function needGrid(rec, mult) {
  let s = '<div class="need">';
  for (const k in rec) { const n = rec[k] * (mult || 1), h = has(k); s += `<div class="nd ${h >= n ? 'ok' : 'no'}">${ic(k)}<span>${h}/${n}</span><small>${esc(IT[k].n)}</small></div>`; }
  return s + '</div>';
}
function recMini(rec) { let s = '<div class="rec">'; for (const k in rec) s += `<span class="mini${has(k) < rec[k] ? ' no' : ''}">${ic(k)}${rec[k]}</span>`; return s + '</div>'; }

const rewMini = r => (r.c ? mini('coin', fmt(r.c)) : '') + (r.g ? mini('gem', r.g) : '') + (r.x ? mini('xp', r.x) : '') + (r.sp ? mini('cadenas', '×' + r.sp) : '');
const TASK_IC = { raw: 'pierre', good: 'planche', up: 'up', tax: 'coin', sell: 'sell', order: 'ship', build: 'build', road: 'road', repair: 'repair', fly: 'plane' };
const VIEWS = {
  /* ----- bâtiment abîmé ----- */
  repair(b) {
    if (!b.dmg) return null;
    const D = DIS[b.dmg.k], ok = hasAll(b.dmg.need), g = repairGems(b);
    let s = `<div class="warn">${ic(D.ic)}${esc(BT[b.t].n)} ${D.v}. Il ne sert plus à rien tant qu'il n'est pas réparé.</div>`;
    s += '<div class="sec">Pour réparer</div>' + needGrid(b.dmg.need);
    s += `<div class="sec">Récompense</div><div class="rewrow">${rewMini(b.dmg.r)}</div>`;
    s += `<div class="btns"><button class="btn gr" data-a="repair" ${ok ? '' : 'disabled'}>${ic('repair')}Réparer</button><button class="btn bl" data-a="repairG">${mini('gem', g)}Tout de suite</button></div>`;
    if (b.dmg.k === 'feu') s += '<p class="note">Astuce : une caserne de pompiers proche éteint les incendies avant qu\'ils fassent des dégâts.</p>';
    return { t: 'À réparer<small>' + D.n + '</small>', b: s };
  },
  /* ----- défi de la semaine et pass du maire ----- */
  events() {
    wkCheck(); const p = passCheck(), tab = UI.evTab || 'wk';
    const tabs = tabBtn('evTab', 'wk', tab === 'wk', 'trophy', 'Défi de la semaine', '#f5a300') + tabBtn('evTab', 'pass', tab === 'pass', 'crown', 'Pass du maire', '#9b5cf0');
    let s = '';
    if (tab === 'wk') {
      const rows = wkBoard(), rk = rows.findIndex(r => r.me) + 1;
      if (G.wkPrev) s += `<div class="row gold">${ic('trophy')}<div class="tx">Semaine dernière : ${G.wkPrev.rank}${G.wkPrev.rank === 1 ? 'er' : 'e'} !<small>${G.wkPrev.pts} points · ${rewMini(G.wkPrev.r)}</small></div><button class="btn sm gr" data-a="wkPrev">Récupérer</button></div>`;
      s += `<div class="wkhead">${ic('trophy')}<div class="tx"><b>${G.wk.pts} points</b><small>Tu es ${rk}${rk === 1 ? 'er' : 'e'} sur ${rows.length} · fin dans <b data-end="${G.wk.s + WEEK}"></b></small></div></div>`;
      s += '<div class="sec">Tâches (3 étoiles chacune)</div>';
      WK_TASKS.forEach(t => {
        const lock = t.l && t.l > G.lvl, tier = G.wk.tier[t.k] || 0, done = tier >= WK_TIERS, tg = wkTarget(t, Math.min(tier, WK_TIERS - 1)), pr = done ? tg : Math.min(tg, G.wk.prog[t.k] || 0);
        s += `<div class="row${lock ? ' lock' : ''}">${ic(TASK_IC[t.k] || 'star')}<div class="tx">${esc(t.t)}<small>${lock ? 'Arrive au niveau ' + t.l : done ? 'Terminé, bravo !' : `${pr}/${tg} · +${wkPts(t, tier)} points`}</small><div class="bar" style="margin-top:5px"><i style="width:${pr / tg * 100}%"></i></div></div><span class="stars">${'★'.repeat(tier)}<i>${'★'.repeat(WK_TIERS - tier)}</i></span></div>`;
      });
      s += '<div class="sec">Classement de la semaine</div><div class="board">' + rows.map((r, i) => `<div class="br${r.me ? ' me' : ''}${i < 3 ? ' podium' : ''}"><b>${i + 1}</b><span>${esc(r.n)}</span><em>${r.p}</em></div>`).join('') + '</div>';
      s += `<p class="note">Fin de semaine : 1er ${mini('gem', 40)} · 2e ${mini('gem', 25)} · 3e ${mini('gem', 15)} · 4e-5e ${mini('gem', 8)} · les autres ${mini('gem', 3)} (et des pièces).</p>`;
    } else {
      const l = passLvl(), into = l >= PASS_N ? PASS_STEP : p.pts - l * PASS_STEP;
      s += `<div class="wkhead pass">${ic('crown')}<div class="tx"><b>Palier ${l} / ${PASS_N}</b><small>${p.pts} points · gagne des points avec le défi, les missions, les réparations et l'avion cargo</small><div class="bar" style="margin-top:6px"><i style="width:${into / PASS_STEP * 100}%"></i></div></div></div>`;
      if (!p.gold) s += `<div class="row gold">${ic('crown')}<div class="tx">Pass en or<small>Débloque la 2e ligne de récompenses : 100 gemmes au palier 25 !</small></div><button class="btn sm or" data-a="pGold">${mini('gem', PASS_GOLD)}</button></div>`;
      const cell = (i, gold) => {
        const arr = gold ? p.o : p.f, got = arr.includes(i), can = i <= l && !got && (!gold || p.gold), r = passRew(i, gold);
        return `<button class="pc${gold ? ' g' : ''}${got ? ' got' : ''}${can ? ' can' : ''}" data-a="pClaim" data-p="${i}${gold ? 'g' : ''}" ${can ? '' : 'disabled'}>${rewMini(r)}${got ? ic('check') : gold && !p.gold ? ic('lock') : ''}</button>`;
      };
      s += '<div class="pass"><div class="pl lbl"><div class="pn"></div><div class="pt">Gratuit</div><div class="pt g">Or</div></div>';
      for (let i = 1; i <= PASS_N; i++) s += `<div class="pl${i <= l ? ' ok' : ''}"><div class="pn">${i}</div>${cell(i, false)}${cell(i, true)}</div>`;
      s += '</div>';
      const e = new Date(); e.setMonth(e.getMonth() + 1, 1); e.setHours(0, 0, 0, 0);
      s += `<p class="note" style="text-align:center">Nouvelle saison dans <b data-end="${e.getTime()}"></b></p>`;
    }
    return { t: 'Défis<small>Chaque semaine et chaque mois</small>', tabs, b: s, tall: 1 };
  },
  /* ----- aéroport ----- */
  airport(b) {
    const a = airState(); let s = '';
    if (a.back > now()) s += `<div class="row">${ic('plane')}<div class="tx">L'avion cargo est en vol…<small>Retour dans <b data-end="${a.back}" data-done="un instant"></b></small></div></div>`;
    else {
      s += '<p class="note">Remplis les 6 caisses avec tes objets, puis fais décoller l\'avion.</p><div class="crates">' + a.crates.map((c, i) => `<button class="crate${c.ok ? ' ok' : has(c.it) >= c.n ? ' can' : ''}" data-a="airFill" data-p="${i}" ${c.ok || has(c.it) < c.n ? 'disabled' : ''}>${ic(c.it)}<b>${c.ok ? '✓' : has(c.it) + '/' + c.n}</b><small>${esc(IT[c.it].n)}</small></button>`).join('') + '</div>';
      s += `<div class="sec">Récompense du vol</div><div class="rewrow">${rewMini({ c: a.c, x: a.x, g: a.g, sp: a.sp })}</div>`;
      s += `<div class="btns"><button class="btn gr" data-a="airGo" ${a.crates.every(c => c.ok) ? '' : 'disabled'}>${ic('plane')}Décoller !</button></div>`;
    }
    return { t: 'Aéroport<small>Avion cargo</small>', b: s, tall: 1 };
  },
  /* ----- usine ----- */
  factory(b) {
    let s = '<div class="slots">';
    b.sl.forEach((sl, i) => {
      if (!sl) s += `<div class="slot"></div>`;
      else if (sl.e <= now()) s += `<button class="slot ready" data-a="fcol">${ic(sl.it)}<span class="tm">Prêt !</span></button>`;
      else s += `<button class="slot busy" data-a="fspeed" data-p="${i}">${ic(sl.it)}<span class="tm" data-end="${sl.e}"></span></button>`;
    });
    const c = factorySlotCost(b);
    if (c) s += `<button class="slot add" data-a="fslot">${ic('plus')}<small>${b.ns + 1 >= 5 ? mini('gem', c) : mini('coin', fmt(c))}</small></button>`;
    s += '</div>';
    if (factoryReady(b).length) s += `<button class="btn gr wide" data-a="fcol">${ic('check')}Tout récolter</button>`;
    s += `<div class="sec">Que veux-tu produire ?</div><div class="grid">`;
    RAW.forEach(([id]) => {
      const it = IT[id], lock = it.lvl > G.lvl;
      s += `<button class="card${lock ? ' lock' : ''}" data-a="fprod" data-p="${id}">${ic(id)}<span>${esc(it.n)}</span><small>${fmtT(dur(it.t))}</small>${lock ? `<span class="lk">Niveau ${it.lvl}</span>` : ''}</button>`;
    });
    s += '</div><p class="note">Les usines travaillent même quand le jeu est fermé.</p>';
    return { t: `${BT[b.t].n}<small>${b.sl.filter(x => x).length}/${b.ns} en production</small>`, b: s + moveBtns(b) };
  },
  /* ----- commerce ----- */
  shop(b) {
    const d = BT[b.t]; let s = '<div class="sec">File d\'attente</div><div class="slots">';
    for (let i = 0; i < b.nq; i++) {
      const q = b.q[i];
      if (!q) s += `<div class="slot"></div>`;
      else if (i === 0) { const st = q.e - dur(IT[q.it].t); s += `<button class="slot busy" data-a="sspeed">${ic(q.it)}<span class="tm" data-end="${q.e}"></span></button>`; }
      else s += `<div class="slot busy" style="opacity:.75">${ic(q.it)}</div>`;
    }
    const c = shopSlotCost(b);
    if (c) s += `<button class="slot add" data-a="sslot">${ic('plus')}<small>${mini('gem', c)}</small></button>`;
    s += '</div>';
    if (b.q.length) { const q = b.q[0], st = Math.max(now() - 1, q.e - dur(IT[q.it].t)); s += `<div class="bar"><i data-ps="${st}" data-pe="${q.e}"></i></div>`; }
    if (b.dn.length) {
      s += `<div class="sec">Prêt</div><div class="slots">${b.dn.map(it => `<button class="slot ready" data-a="scol">${ic(it)}</button>`).join('')}</div><button class="btn gr wide" data-a="scol">${ic('check')}Tout récolter (${b.dn.length})</button>`;
    }
    s += `<div class="sec">Fabriquer</div><div class="grid">`;
    GOODS.filter(g => g[2] === b.t).forEach(([id]) => {
      const it = IT[id], lock = it.lvl > G.lvl;
      s += `<button class="card${lock ? ' lock' : ''}" data-a="sq" data-p="${id}">${ic(id)}<span>${esc(it.n)}</span><small>${fmtT(dur(it.t))}</small>${recMini(it.rec)}${lock ? `<span class="lk">Niveau ${it.lvl}</span>` : ''}</button>`;
    });
    s += '</div>';
    return { t: `${d.n}<small>${b.q.length}/${b.nq} dans la file</small>`, b: s + moveBtns(b) };
  },
  /* ----- maison ----- */
  res(b) {
    const s0 = b.st || {}, tier = s0.tier || 0;
    let s = '<div class="chips">';
    s += chip(s0.conn, 'road', s0.conn ? 'Route' : 'Pas de route');
    [['elec', 'Électricité'], ['eau', 'Eau'], ['dech', 'Déchets']].forEach(([u, n]) => { if (CITY.util[u] && CITY.util[u].on) s += chip(!(s0.lack && s0.lack[u]), u, n); });
    [['feu', 'Pompiers', 'pompiers'], ['pol', 'Police', 'police'], ['san', 'Santé', 'clinique']].forEach(([k, n, t]) => { if (BT[t].l <= G.lvl || b.lvl >= SVC_NEED[k]) s += chip(s0.cov && s0.cov[k], k, n); });
    s += `<span class="chip">${ic('land')}Terrain ${'★'.repeat(tier)}${'☆'.repeat(3 - tier)}</span></div>`;
    if (b.up) {
      s += `<div class="ok-box">Travaux en cours… <b data-end="${b.up.e}"></b></div><div class="bar"><i data-ps="${b.up.e - dur(5)}" data-pe="${b.up.e}"></i></div>`;
    } else if (b.pend) {
      s += `<div class="row">${ic('coin')}<div class="tx">Les travaux sont finis !<small>Récolte ta récompense.</small></div></div><button class="btn gr wide" data-a="rcol">${mini('coin', fmt(b.pend.c))} ${mini('xp', b.pend.x)} Récolter</button>`;
    } else if (b.lvl >= RES_MAX) {
      s += `<div class="ok-box">Ce gratte-ciel est au niveau maximum. Bravo !</div>`;
    } else {
      const bl = resBlockers(b);
      s += `<div class="sec">Pour passer au niveau ${b.lvl + 1}</div>`;
      bl.forEach(x => s += `<div class="warn">${esc(x.t)}</div>`);
      if (!b.req) b.req = genReq(b.lvl + 1);
      s += needGrid(b.req);
      const m = missing(b.req), nm = Object.keys(m).length;
      s += `<p class="note">Récompense : ${mini('pop', '+' + (RES_POP[b.lvl + 1] - RES_POP[b.lvl]))} habitants, des pièces et de l'expérience.</p>`;
      if (!bl.length) s += nm ? `<div class="btns"><button class="btn bl" data-a="rupg">Compléter : ${mini('gem', gemsForMissing(m))}</button></div><p class="note">Il manque des objets : produis-les, ou achète-les au marché mondial.</p>` : `<button class="btn gr wide" data-a="rup">${ic('up')}Améliorer</button>`;
    }
    return { t: `${b.lvl ? 'Maison · niveau ' + b.lvl : 'Maison en construction'}<small>${fmt(s0.pop || 0)} habitants</small>`, b: s + moveBtns(b) };
  },
  /* ----- mairie ----- */
  hall() {
    const tab = UI.hTab || 'caisse', T = [['caisse', 'coin', 'Caisse'], ['budget', 'budget', 'Budget'], ['regles', 'rule', 'Règles'], ['quart', 'map', 'Quartiers']];
    const tabs = T.map(([k, i, l]) => tabBtn('hTab', k, tab === k, i, l)).join('');
    let s = '';
    if (tab === 'caisse') {
      const t = Math.floor(G.tax);
      s = `<div class="row">${ic('coin')}<div class="tx"><span class="big">${fmt(t)}</span> / ${fmt(CITY.cap)}<small>Impôts prêts à récolter</small></div></div>
      <div class="bar"><i style="width:${clamp(t / CITY.cap * 100, 0, 100)}%"></i></div>
      <div class="chips"><span class="chip">${ic('pop')}${fmt(CITY.pop)} habitants</span><span class="chip">${ic('happy')}Bonheur ${Math.round(CITY.happy * 100)} %</span><span class="chip">${ic('coin')}${fmt(CITY.rate)} / heure</span></div>
      ${CITY.net < 0 ? `<div class="warn">Ta ville dépense plus qu'elle ne gagne : la caisse ne se remplit plus. Va dans Budget.</div>` : ''}
      <p class="note">Plus tes habitants sont nombreux et heureux, plus ils paient. Règle les impôts et les dépenses dans l'onglet Budget. La caisse se remplit en 4 heures.</p>
      <button class="btn gr wide" data-a="tax" ${t < 1 ? 'disabled' : ''}>${ic('coin')}Récolter</button>`;
    } else if (tab === 'budget') s = budgetView();
    else if (tab === 'regles') s = rulesView();
    else s = distView();
    return { t: `Mairie de ${esc(G.name)}<small>Niveau ${G.lvl}</small>`, tabs, b: s, tall: tab !== 'caisse' ? 1 : 0, nohead: tab !== 'caisse' ? 1 : 0 };
  },
  /* ----- entrepôt ----- */
  storage() {
    const used = storageUsed(), cap = storageCap();
    let s = `<div class="row">${ic('box')}<div class="tx">${used} / ${cap} places<small>Les objets rares ne prennent pas de place.</small></div></div><div class="bar"><i style="width:${clamp(used / cap * 100, 0, 100)}%;${used >= cap ? 'background:#ff5a5a' : ''}"></i></div>`;
    const list = Object.values(IT).filter(i => has(i.id) > 0 && (UI.stTab === 'all' || i.cat === UI.stTab)).sort((a, c) => a.ord - c.ord);
    s += '<div class="grid" style="margin-top:12px">' + (list.length ? list.map(i => `<div class="card">${ic(i.id)}<span>${esc(i.n)}</span><span class="cnt">×${has(i.id)}</span><small>${mini('coin', i.v)}</small></div>`).join('') : '<p class="note">Rien ici pour l\'instant.</p>') + '</div>';
    const n = storeNeed(G.st), rec = { etagere: n, palette: n, cadenas: n };
    s += `<div class="sec">Agrandir l'entrepôt (+15 places)</div>${needGrid(rec)}<p class="note">Ces objets se trouvent au hasard en récoltant, en améliorant les maisons et au marché mondial.</p>
    <button class="btn gr wide" data-a="stUp" ${hasAll(rec) ? '' : 'disabled'}>${ic('up')}Agrandir</button>`;
    const tabs = [['all', 'box', 'Tout'], ['raw', 'bois', 'Matières'], ['good', 'planche', 'Produits'], ['sp', 'cadenas', 'Rares']].map(([k, i, l]) => tabBtn('stTab', k, UI.stTab === k, i, l)).join('');
    return { t: `Entrepôt<small>Niveau ${G.st + 1}</small>`, tabs, b: s, tall: 1 };
  },
  /* ----- marché ----- */
  market() {
    let s = `<p class="note">Mets tes objets en vente. Les autres maires et les marchands les achètent, même quand tu n'es pas là.</p><div class="grid">`;
    G.mk.list.forEach((l, i) => {
      s += l.sold ? `<button class="card hot" data-a="mkCol" data-p="${l.id}"><span class="tag">Vendu !</span>${ic(l.it)}<span>×${l.n}</span>${mini('coin', fmt(l.p))}<small>${esc(l.by || '')}</small></button>`
        : `<button class="card" data-a="mkOpt" data-p="${l.id}">${ic(l.it)}<span>×${l.n}</span>${mini('coin', fmt(l.p))}<small>En vente</small></button>`;
    });
    for (let i = G.mk.list.length; i < G.mk.slots; i++) s += `<button class="card" data-a="mkNew">${ic('plus')}<span>Vendre</span><small>Case libre</small></button>`;
    if (G.mk.slots < MARKET_MAX_SLOTS) s += `<button class="card lock" data-a="mkSlot" style="opacity:1">${ic('lock')}<span>Nouvelle case</span>${mini('gem', marketSlotCost())}</button>`;
    s += `</div><div class="btns"><button class="btn bl" data-a="glob">${ic('globe')}Marché mondial</button></div>`;
    return { t: `Ton marché<small>${G.mk.list.length}/${G.mk.slots} cases utilisées</small>`, b: s };
  },
  sell() {
    const u = UI.sell;
    if (!u || !u.it) {
      const list = Object.values(IT).filter(i => has(i.id) > 0).sort((a, c) => a.ord - c.ord);
      let s = '<p class="note">Choisis ce que tu veux vendre.</p><div class="grid">' + (list.length ? list.map(i => `<button class="card" data-a="mkPick" data-p="${i.id}">${ic(i.id)}<span>${esc(i.n)}</span><span class="cnt">×${has(i.id)}</span></button>`).join('') : '<p class="note">Ton entrepôt est vide.</p>') + '</div>';
      return { t: 'Vendre un objet', b: s };
    }
    const it = IT[u.it], base = it.v * u.n, mx = Math.round(base * 2);
    u.p = clamp(u.p, 1, mx);
    const pct = Math.round(u.p / base * 100);
    let s = `<div class="row">${ic(u.it)}<div class="tx">${esc(it.n)}<small>Tu en as ${has(u.it)} · valeur normale ${fmt(it.v)} pièces l'unité</small></div></div>
    <div class="sec">Quantité</div><div class="stepper"><button class="sbtn" data-a="mkQty" data-p="-1">−</button><span class="v">×${u.n}</span><button class="sbtn" data-a="mkQty" data-p="1">+</button></div>
    <div class="sec">Prix total</div><div class="stepper"><button class="sbtn" data-a="mkPr" data-p="-1">−</button><span class="v">${ic('coin')}${fmt(u.p)}</span><button class="sbtn" data-a="mkPr" data-p="1">+</button></div>
    <div class="btns"><button class="btn sm gy" data-a="mkPr" data-p="low">Prix bas</button><button class="btn sm gy" data-a="mkPr" data-p="mid">Normal</button><button class="btn sm gy" data-a="mkPr" data-p="max">Maximum</button></div>
    <p class="note" style="text-align:center">${pct}% de la valeur normale. ${pct <= 90 ? 'Ça va partir très vite !' : pct <= 120 ? 'Bon prix.' : 'Cher : ça peut prendre du temps.'}</p>
    <button class="btn gr wide" data-a="mkSell">${ic('sell')}Mettre en vente</button>`;
    return { t: 'Vendre un objet', b: s };
  },
  /* ----- marché mondial ----- */
  glob() {
    const online = NET.on;
    let s = `<div class="chips"><span class="chip ${online ? 'ok' : ''}">${ic('wifi')}${online ? 'En ligne : offres des autres maires' : 'Hors ligne : offres des marchands du port'}</span></div><div class="grid">`;
    const offers = UI.offers || G.port.offers;
    if (!offers.length) s += '<p class="note">Chargement…</p>';
    offers.forEach((o, i) => {
      s += o.sold ? `<div class="card lock">${ic(o.it)}<span>×${o.n}</span><small>Vendu</small></div>`
        : `<button class="card" data-a="gbuy" data-p="${i}">${ic(o.it)}<span>×${o.n}</span>${mini('coin', fmt(o.p))}<small>${esc(o.s)}</small></button>`;
    });
    s += '</div>';
    const left = G.port.next - now();
    s += `<div class="btns"><button class="btn ${left > 0 ? 'bl' : 'gr'}" data-a="grefresh">${left > 0 ? `Nouvelles offres ${mini('gem', 2)}` : 'Nouvelles offres'}</button>${left > 0 ? `<button class="btn ad" data-a="grefreshAd">${ic('play')}Gratuit</button>` : ''}</div>`;
    if (left > 0) s += `<p class="note" style="text-align:center">Gratuit dans <b data-end="${G.port.next}" data-done="maintenant"></b></p>`;
    return { t: 'Marché mondial<small>Achète ce qui te manque</small>', b: s };
  },
  /* ----- port de commerce ----- */
  orders() {
    fillOrders();
    let s = '<p class="note">Les bateaux attendent ces objets. Livre-les pour gagner de grosses récompenses.</p>';
    G.orders.forEach((o, i) => {
      if (o.wait > now()) { s += `<div class="row">${ic('ship')}<div class="tx">Un bateau arrive…<small>dans <b data-end="${o.wait}" data-done="un instant"></b></small></div></div>`; return; }
      const ok = hasAll(o.need);
      s += `<div class="row" style="flex-direction:column;align-items:stretch">${needGrid(o.need)}<div style="display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:4px">${mini('coin', fmt(o.c))}${mini('xp', o.x)}${o.sp ? mini(o.sp, '1') : ''}</div>
      <div class="btns" style="margin-top:6px"><button class="btn gr" data-a="ord" data-p="${i}" ${ok ? '' : 'disabled'}>${ic('ship')}Livrer</button><button class="btn sm rd" data-a="ordSkip" data-p="${i}" style="flex:0">✕</button></div></div>`;
    });
    return { t: 'Port de commerce<small>Commandes des bateaux</small>', b: s, tall: 1 };
  },
  /* ----- construire ----- */
  build() {
    const tabs = CATS.map(([k, n]) => tabBtn('bTab', k, UI.bTab === k, CATI[k].ic, n, CATI[k].c)).join('');
    let s = '<div class="grid">';
    Object.keys(BT).filter(t => BT[t].cat === UI.bTab && !BT[t].fixed).sort((a, c) => BT[a].l - BT[c].l).forEach(t => {
      const d = BT[t], lock = d.l > G.lvl, n = countT(t), mx = maxOf(t), full = n >= mx, c = costOf(t);
      s += `<button class="card bc${lock || full ? ' lock' : ''}" style="--c:${catOfT(t).c}" data-a="bpick" data-p="${t}"><img class="pv" alt="" src="${preview(t)}"><span>${esc(d.n)}</span><small class="rl">${esc(roleOf(t))}</small>${lock ? `<span class="lk">Niveau ${d.l}</span>` : full ? `<span class="lk">${n}/${mx}${t === 'maison' || t === 'usine' ? ' · plus au niveau suivant' : ''}</span>` : mini('coin', fmt(c))}${!lock && !full && mx < 99 ? `<small>${n}/${mx}</small>` : ''}</button>`;
    });
    s += '</div>';
    const tip = { res: 'Les maisons accueillent tes habitants. Pose-les près d\'une route.', ind: 'Les usines produisent les matières premières.', com: 'Les commerces transforment les matières en produits.', util: 'Sans électricité, eau et ramassage des déchets, les maisons ne grandissent plus.', svc: 'Chaque service protège les maisons autour de lui.', parc: 'Les parcs font monter la valeur du terrain : les maisons à côté deviennent des tours de verre.', spe: 'Bâtiments spéciaux.' }[UI.bTab];
    return { t: 'Construire', tabs, b: `<p class="note">${tip}</p>` + s, tray: 1 };
  },
  /* ----- bâtiment d'une zone peinte ----- */
  zinfo(b) {
    if (!G.bld.includes(b)) return null;
    const s = b.st || {}, t = b.t, lv = b.lvl || 1, cap = zoneCap(b), mx = ZLMAX[t];
    let h = `<div class="chips">`;
    h += t === 'zr' ? `<span class="chip">${ic('pop')}${s.pop || 0} habitants</span><span class="chip">${ic(s.hap >= .6 ? 'happy' : 'sad')}${Math.round((s.hap || 0) * 100)} % heureux</span>` : `<span class="chip">${ic('people')}${s.jobs || 0} emplois</span>`;
    h += `<span class="chip">${ic('land')}Valeur du terrain ${'★'.repeat(s.lv || 0) || '—'}</span>`;
    if (s.pol > 1) h += `<span class="chip">${ic('dech')}Pollution ${s.pol > 4 ? 'forte' : 'moyenne'}</span>`;
    h += chip(s.conn, 'road', s.conn ? 'Relié à la route' : 'Pas relié à la route');
    ['elec', 'eau', 'dech'].forEach(u => { if (CITY.util[u] && CITY.util[u].on) h += chip(!(s.lack && s.lack[u]), u, { elec: 'Électricité', eau: 'Eau', dech: 'Déchets' }[u]); });
    h += '</div>';
    const why = [];
    if (lv < mx) {
      if (!s.conn) why.push('Relie-le à une route reliée à la mairie.');
      if (s.lack && Object.keys(s.lack).length) why.push('Il lui manque des services publics (électricité, eau, déchets).');
      else if (cap <= lv) {
        const need = { zr: ['feu', 'pol', 'san'], zc: ['pol'], zi: ['feu'] }[t].find(k => { const bt = { feu: 'pompiers', pol: 'police', san: 'clinique' }[k]; return BT[bt].l <= G.lvl && !(s.cov && s.cov[k]); });
        if (need) why.push({ feu: 'Construis une caserne de pompiers à côté.', pol: 'Construis un commissariat à côté.', san: 'Construis une clinique à côté.' }[need]);
        else if (t !== 'zi') why.push('Embellis le quartier avec des parcs pour qu\'il grandisse.');
        else why.push('Monte de niveau pour débloquer de plus grandes usines.');
        if (t === 'zr' && s.pol > 1.5) why.push('La pollution des usines voisines fait baisser la valeur du terrain.');
      } else why.push('Il va grandir tout seul quand la demande sera là.');
    }
    const p = lv >= mx ? '<p class="note">Taille maximum atteinte.</p>' : `<div class="sec">Pour grandir</div>${why.map(w => `<p class="note">• ${esc(w)}</p>`).join('')}`;
    return { t: `${ZNAME[t][lv]} <small>niveau ${lv}/${mx}</small>`, b: h + p + `<div class="btns"><button class="btn sm gy" data-a="zRaze">${ic('bulldoze')}Raser</button></div><p class="note">La zone reste peinte : un autre bâtiment repoussera.</p>` };
  },
  /* ----- autres bâtiments ----- */
  info(b) {
    const d = BT[b.t]; let s = `<p class="note">${esc(d.desc || '')}</p><div class="chips">`;
    if (d.cat === 'util') s += `<span class="chip">${ic(d.u)}+${Math.round(d.cap * capK())} pour ta ville</span><span class="chip">${ic(d.u)}${Math.ceil(CITY.util[d.u].d - .01)} utilisés / ${Math.round(CITY.util[d.u].s)}</span>`;
    if (d.cat === 'svc') s += `<span class="chip">${ic(d.s)}Protège à ${d.r} cases autour</span>`;
    if (d.cat === 'parc') s += `<span class="chip">${ic('land')}Beauté +${d.b} à ${d.r} cases</span>`;
    if (d.cat === 'cult') s += `<span class="chip">${ic('land')}Beauté +${d.b} à ${d.r} cases</span><span class="chip">${ic('coin')}Impôts +${d.tx} %</span>`;
    s += chip(b.st && b.st.conn, 'road', b.st && b.st.conn ? 'Relié à la route' : 'Pas relié à la route') + '</div>';
    if (d.cat === 'util' && !(b.st && b.st.conn)) s += '<div class="warn">Relie-le à une route sinon il ne sert à rien.</div>';
    return { t: d.n, b: s + moveBtns(b) };
  },
  /* ----- terrain ----- */
  land(k) {
    const c = landCost(G.land), rec = landRec();
    const s = `<p class="note">Un nouveau quartier de 8 × 8 cases pour agrandir ta ville.</p><div class="row">${ic('coin')}<div class="tx">${fmt(c)} pièces</div></div>${needGrid(rec)}
    <p class="note">Piquets, plans et pioches se trouvent au hasard en jouant, et au marché mondial.</p>
    <button class="btn gr wide" data-a="landBuy" data-p="${k}" ${hasAll(rec) && G.coins >= c ? '' : 'disabled'}>${ic('land')}Acheter ce terrain</button>`;
    return { t: 'Terrain à vendre', b: s };
  },
  /* ----- missions du jour ----- */
  daily() {
    dailyCheck();
    let s = '<p class="note">De nouvelles missions chaque jour. Finis les 3 pour ouvrir le coffre !</p>';
    G.daily.m.forEach((m, i) => {
      const rw = m.r.c ? mini('coin', fmt(m.r.c)) : m.r.g ? mini('gem', m.r.g) : mini('cadenas', '×1 rare');
      s += `<div class="row">${ic(m.ok ? 'check' : 'list')}<div class="tx">${esc(m.t)}<small>${m.p}/${m.n} · ${rw}</small><div class="bar" style="margin-top:5px"><i style="width:${m.p / m.n * 100}%"></i></div></div>${m.ok ? '' : `<button class="btn sm ${m.p >= m.n ? 'gr' : 'gy'}" data-a="dClaim" data-p="${i}" ${m.p >= m.n ? '' : 'disabled'}>Prendre</button>`}</div>`;
    });
    const all = G.daily.m.every(m => m.ok);
    s += `<div class="row" style="${all && !G.daily.chest ? 'background:linear-gradient(#ffd96a,#f0a020);color:#1b2340' : ''}">${ic('gift')}<div class="tx">Coffre du jour<small style="${all && !G.daily.chest ? 'color:#1b2340' : ''}">5 gemmes, 2 objets rares et des pièces</small></div>${G.daily.chest ? ic('check') : `<button class="btn sm ${all ? 'gr' : 'gy'}" data-a="dChest" ${all ? '' : 'disabled'}>Ouvrir</button>`}</div>`;
    const t = new Date(); t.setHours(24, 0, 0, 0);
    s += `<p class="note" style="text-align:center">Nouvelles missions dans <b data-end="${t.getTime()}"></b></p>`;
    return { t: 'Missions du jour', b: s };
  },
  /* ----- boutique ----- */
  store() {
    const tab = UI.stoTab;
    const tabs = [['offres', 'gift', 'Offres'], ['gems', 'gem', 'Gemmes'], ['coins', 'coin', 'Pièces'], ['rares', 'cadenas', 'Objets rares']].map(([k, i, l]) => tabBtn('stoTab', k, tab === k, i, l)).join('');
    let s = '';
    if (tab === 'offres') {
      if (!G.shop.starter) s += `<div class="row" style="background:linear-gradient(#ffe48a,#ffb72e);color:#1b2340;flex-wrap:wrap">${ic('gift')}<div class="tx">Pack du nouveau maire<small style="color:#3a2a00">${STARTER.g} gemmes, ${fmt(STARTER.c)} pièces et 12 objets rares. Une seule fois !</small></div><button class="btn gr" data-a="iap" data-p="starter">${price('starter', STARTER.p)}</button></div>`;
      const cr = chestReady();
      s += `<div class="row">${ic('box')}<div class="tx">Coffre gratuit<small>${cr ? 'Pièces, parfois des gemmes et des objets rares' : 'Revient dans '}${cr ? '' : `<b data-end="${(G.shop.chest || 0) + CHEST_EVERY}" data-done="un instant"></b>`}</small></div><button class="btn ad" data-a="chest" ${cr ? '' : 'disabled'}>${ic('play')}Ouvrir</button></div>`;
      const dl = dealOfDay(), got = G.shop.deal === dl.d;
      s += `<div class="sec">Offre du jour</div><div class="row" style="flex-direction:column;align-items:stretch">${needGrid0(dl.sp)}<button class="btn ${got ? 'gy' : 'gr'}" data-a="deal" ${got ? 'disabled' : ''}>${got ? 'Déjà prise aujourd\'hui' : 'Prendre pour ' + mini('gem', dl.g)}</button></div>`;
    } else if (tab === 'gems') {
      s += '<div class="grid">' + PACKS.map(p => `<button class="card${p.hot ? ' hot' : ''}" data-a="iap" data-p="${p.id}">${p.tag ? `<span class="tag">${p.tag}</span>` : ''}${ic('gem')}<span class="big" style="font-size:22px">${fmt(p.g)}</span><span class="btn sm gr">${price(p.id, p.p)}</span></button>`).join('') + '</div>';
      s += `<p class="note">${NAT ? 'Paiement sécurisé par Google Play.' : 'Version de test : les achats sont simulés et gratuits.'}</p>`;
    } else if (tab === 'coins') {
      s += '<div class="grid">' + coinPacks().map((p, i) => `<button class="card" data-a="coins" data-p="${i}">${ic('coin')}<span class="big" style="font-size:20px">${fmt(p.c)}</span><span class="btn sm bl">${mini('gem', p.g)}</span></button>`).join('') + '</div>';
    } else {
      s += '<p class="note">Les objets rares servent à agrandir l\'entrepôt et à acheter des terrains.</p><div class="grid">' + SPECIAL.map(([id, n]) => `<button class="card" data-a="spBuy" data-p="${id}">${ic(id)}<span>${n}</span><span class="cnt">×${has(id)}</span><span class="btn sm bl">${mini('gem', 15)}</span></button>`).join('') + '</div>';
    }
    return { t: 'Boutique', tabs, b: s, tall: 1 };
  },
  /* ----- villes des autres ----- */
  world() {
    const tab = UI.wTab;
    const tabs = [['villes', 'globe', 'Villes à visiter'], ['top', 'trophy', 'Classement']].map(([k, i, l]) => tabBtn('wTab', k, tab === k, i, l)).join('');
    let s = `<div class="chips"><span class="chip ${NET.on ? 'ok' : ''}">${ic('wifi')}${NET.on ? 'En ligne' : 'Hors ligne'}</span><span class="chip">${ic('home')}${esc(G.name)}</span></div>`;
    const L0 = UI.world;
    if (!NET.on) s += `<p class="note">Le mode en ligne n'est pas encore branché sur cette version. En attendant, visite ces villes de démonstration.</p>`;
    if (!L0) s += '<p class="note">Chargement…</p>';
    else if (!L0.length) s += '<p class="note">Aucune ville pour l\'instant.</p>';
    else L0.forEach((p, i) => {
      s += `<div class="row lb"><span class="rk">${tab === 'top' ? i + 1 : ic('home')}</span><div class="tx">${esc(p.city || p.name)}<small>${p.name && p.city ? 'Maire : ' + esc(p.name) + ' · ' : ''}niveau ${p.lvl | 0} · ${fmt(p.pop)} habitants</small></div>${p.uid === NET.uid ? '<span class="chip ok">Toi</span>' : `<button class="btn sm bl" data-a="visit" data-p="${i}">${ic('eye')}Visiter</button>`}</div>`;
    });
    return { t: 'Villes des autres maires', tabs, b: s, tall: 1 };
  },
  /* ----- réglages ----- */
  settings() {
    const n = G.set.night;
    let s = `<div class="sec">Nom de ta ville</div><div style="display:flex;gap:8px"><input class="txt" id="cityName" maxlength="24" value="${esc(G.name)}"><button class="btn gr" data-a="rename">OK</button></div>
    <div class="sec">Son</div><div class="btns"><button class="btn ${G.set.snd ? 'gr' : 'gy'}" data-a="tSnd">${ic('sound')}Bruitages ${G.set.snd ? 'oui' : 'non'}</button><button class="btn ${G.set.mus ? 'gr' : 'gy'}" data-a="tMus">${ic('music')}Musique ${G.set.mus ? 'oui' : 'non'}</button></div>
    <div class="sec">Noms des bâtiments</div><div class="btns"><button class="btn ${G.set.lbl !== 0 ? 'gr' : 'gy'}" data-a="lbl">${ic('eye')}${G.set.lbl !== 0 ? 'Affichés' : 'Cachés'}</button></div>
    <div class="sec">Qualité de l'image</div><div class="btns">${[['auto', 'Auto'], ['haute', 'Haute'], ['moyenne', 'Moyenne'], ['basse', 'Basse']].map(([k, l]) => `<button class="btn sm ${(G.set.gq || 'auto') === k ? 'gr' : 'gy'}" data-a="tGq" data-p="${k}">${l}</button>`).join('')}</div>
    <div class="sec">Compteur d'images (IPS)</div><div class="btns"><button class="btn ${G.set.fps !== false ? 'gr' : 'gy'}" data-a="tFps">${ic('eye')}${G.set.fps !== false ? 'Affiché' : 'Caché'}</button></div>
    <div class="sec">Jour et nuit</div><div class="btns">${[['ville', 'clock', 'Heure de la ville'], ['auto', 'clock', 'Heure réelle'], ['jour', 'sun', 'Jour'], ['nuit', 'moon', 'Nuit']].map(([k, i, l]) => `<button class="btn sm ${n === k ? 'gr' : 'gy'}" data-a="tNight" data-p="${k}">${ic(i)}${l}</button>`).join('')}</div>
    <div class="sec">En ligne</div><p class="note">${NET.on ? 'Connecté. Ton numéro de maire : ' + esc((NET.uid || '').slice(0, 8)) : 'Le mode en ligne n\'est pas branché sur cette version.'}</p>
    ${NAT && NAT.privacyRequired ? `<button class="btn gy" data-a="privacy">Confidentialité des pubs</button>` : ''}
    <div class="sec">Partie</div><button class="btn rd" data-a="reset">Recommencer à zéro</button>
    <p class="note">Cité Lumière · GLM STUDIO · version 5.4.1</p>`;
    return { t: 'Réglages', b: s, tall: 1 };
  },
  /* ----- infos ville ----- */
  cityinfo() {
    const u = CITY.util;
    let s = `<div class="chips"><span class="chip">${ic('pop')}${fmt(CITY.pop)} habitants</span><span class="chip">${ic('happy')}Bonheur ${Math.round(CITY.happy * 100)} %</span><span class="chip">${ic('coin')}${fmt(CITY.rate)} pièces / heure</span></div>`;
    s += '<div class="sec">Services publics</div>';
    [['elec', 'Électricité', 'centrale'], ['eau', 'Eau', 'chateau'], ['dech', 'Déchets', 'dechets']].forEach(([k, n, t]) => {
      const x = u[k]; s += `<div class="row">${ic(k)}<div class="tx">${n}<small>${x && x.on ? `${Math.ceil(x.d - .01)} utilisés sur ${Math.round(x.s)}${x.d > x.s ? ' : construis un(e) ' + BT[t].n.toLowerCase() + ' !' : ''}` : 'Pas encore nécessaire (niveau ' + UTIL_LVL[k] + ')'}</small></div></div>`;
    });
    s += `<p class="note">Le bonheur monte quand les maisons ont des pompiers, la police et une clinique à côté. Les parcs rendent le terrain plus beau : les maisons grandissent plus haut.</p>`;
    return { t: G.name + '<small>Ta ville en un coup d\'œil</small>', b: s };
  },
  lvlinfo() {
    const need = xpNext(G.lvl);
    let s = `<div class="row">${ic('xp')}<div class="tx">${fmt(G.xp)} / ${fmt(need)} points d'expérience<small>Gagne de l'expérience en récoltant, en améliorant et en livrant.</small></div></div><div class="bar"><i style="width:${G.xp / need * 100}%"></i></div>`;
    const un = unlocksAt(G.lvl + 1);
    if (un.length) s += `<div class="sec">Au niveau ${G.lvl + 1}</div><div class="grid">${un.map(u => `<div class="card">${u.img ? `<img class="pv" alt="" src="${u.img}">` : ic(u.ic)}<span>${esc(u.n)}</span></div>`).join('')}</div>`;
    return { t: 'Niveau ' + G.lvl, b: s };
  }
};
function needGrid0(rec) { let s = '<div class="need">'; for (const k in rec) s += `<div class="nd">${ic(k)}<span>×${rec[k]}</span><small>${esc(IT[k].n)}</small></div>`; return s + '</div>'; }
function chip(ok, icn, label) { return `<span class="chip ${ok ? 'ok' : 'no'}">${ic(icn)}${esc(label)}</span>`; }
function moveBtns(b) { const d = BT[b.t]; return `<div class="btns">${d.fixed ? `<button class="btn sm gy" data-a="move">${ic('move')}Déplacer</button>` : `<button class="btn sm gy" data-a="move">${ic('move')}Déplacer</button>${['res', 'com', 'ind'].includes(d.cat) ? '' : `<button class="btn sm rd" data-a="demo">${ic('bulldoze')}Détruire</button>`}`}</div>`; }
function price(id, def) { return (NAT && NAT.prices && NAT.prices[id]) || def; }
function unlocksAt(l) {
  const r = [];
  Object.keys(BT).forEach(t => { if (BT[t].l === l) r.push({ n: BT[t].n, img: preview(t) }); });
  Object.values(IT).forEach(i => { if (i.lvl === l && i.cat !== 'sp') r.push({ n: i.n, ic: i.id }); });
  return r;
}
function preview(t) { return previewURL(t); }

/* ---------- fenêtres ---------- */
function modal(html, cls) { const m = $('#modal'); m.innerHTML = `<div class="pop ${cls || ''}">${html}</div>`; m.classList.add('on'); }
function closeModal() { $('#modal').classList.remove('on'); $('#modal').innerHTML = ''; UI.mq && UI.mq.length && setTimeout(() => { const f = UI.mq.shift(); f && f(); }, 200); }
function queueModal(f) { if ($('#modal').classList.contains('on')) (UI.mq = UI.mq || []).push(f); else f(); }
function confirmBox(title, text, okLabel, fn, cls) {
  UI.confirmFn = fn;
  modal(`<h2>${title}</h2><p>${text}</p><div class="btns"><button class="btn gy" data-a="mClose">Annuler</button><button class="btn ${cls || 'gr'}" data-a="mOk">${okLabel}</button></div>`);
}
const rewHTML = got => `<div class="rew">${got.map(([id, n]) => `<span class="nd ok">${ic(id)}<span>+${fmt(n)}</span></span>`).join('')}</div>`;
/* pluie de confettis sur tout l'écran (passage de niveau) */
function screenConfetti() {
  let c = document.getElementById('conf'); if (!c) { c = document.createElement('canvas'); c.id = 'conf'; document.getElementById('app').appendChild(c); }
  const W2 = c.width = RD.W, H2 = c.height = RD.H, x = c.getContext('2d'), cols = ['#ff3b4a', '#ffc21f', '#2fbf4f', '#2f86e8', '#9b5cf0', '#ff8a1f', '#ffffff'], P = [];
  for (let i = 0; i < 140; i++) P.push({ x: W2 / 2 + (Math.random() - .5) * 80, y: H2 * .42, vx: (Math.random() - .5) * 15, vy: -6 - Math.random() * 11, r: Math.random() * 6, vr: (Math.random() - .5) * .4, w: 6 + Math.random() * 6, h: 9 + Math.random() * 7, c: cols[i % cols.length] });
  const t0 = performance.now();
  (function step() {
    const k = (performance.now() - t0) / 3200; x.clearRect(0, 0, W2, H2); if (k >= 1) { c.remove(); return; }
    for (const p of P) { p.vy += .32; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.r += p.vr; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.scale(1, Math.cos(p.r * 2.3)); x.globalAlpha = Math.min(1, (1 - k) * 3); x.fillStyle = p.c; x.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); x.restore(); }
    requestAnimationFrame(step);
  })();
}
/* grand éclat doré au passage de niveau, avant la fenêtre de récompense */
function levelFlash(lvl) {
  const fx = document.createElement('div'); fx.id = 'lvlFx';
  fx.innerHTML = `<div class="lg"></div><div class="lr"></div><div class="lc"></div><div class="lt"><small>NIVEAU</small><b>${lvl}</b></div>`;
  document.body.appendChild(fx);
  const A = (sel, kf, o) => fx.querySelector(sel).animate(kf, Object.assign({ fill: 'forwards' }, o));
  A('.lg', [{ opacity: 0 }, { opacity: 1, offset: .15 }, { opacity: 1, offset: .7 }, { opacity: 0 }], { duration: 1500 });
  A('.lr', [{ opacity: 0, transform: 'translate(-50%,-50%) rotate(0) scale(.6)' }, { opacity: .9, transform: 'translate(-50%,-50%) rotate(25deg) scale(1)', offset: .25 }, { opacity: 0, transform: 'translate(-50%,-50%) rotate(70deg) scale(1.15)' }], { duration: 1500, easing: 'ease-out' });
  A('.lc', [{ opacity: .9, transform: 'translate(-50%,-50%) scale(.2)' }, { opacity: 0, transform: 'translate(-50%,-50%) scale(2.6)' }], { duration: 900, easing: 'cubic-bezier(.2,.7,.3,1)' });
  A('.lt', [{ opacity: 0, transform: 'translate(-50%,-50%) scale(.4)' }, { opacity: 1, transform: 'translate(-50%,-50%) scale(1.12)', offset: .18 }, { opacity: 1, transform: 'translate(-50%,-50%) scale(1)', offset: .3 }, { opacity: 1, transform: 'translate(-50%,-50%) scale(1)', offset: .78 }, { opacity: 0, transform: 'translate(-50%,-60%) scale(.92)' }], { duration: 1500, easing: 'ease-out' });
  const f = $('#flash'); f.classList.remove('on'); void f.offsetWidth; f.classList.add('on');
  sfx('level'); vib(60); screenConfetti();
  setTimeout(() => fx.remove(), 1600);
}
function showLevelUp(d) {
  levelFlash(d.lvl);
  setTimeout(() => queueModal(() => {
    const un = unlocksAt(d.lvl);
    modal(`<div class="burst">${ic('star')}</div><h2>Niveau ${d.lvl} !</h2><p>Ta ville grandit, bravo maire !</p>${rewHTML([['gem', d.gems], ['coin', d.coins]])}
    ${un.length ? `<div class="sec">Débloqué</div><div class="grid">${un.map(u => `<div class="card">${u.img ? `<img class="pv" alt="" src="${u.img}">` : ic(u.ic)}<span>${esc(u.n)}</span></div>`).join('')}</div>` : ''}
    <div class="btns"><button class="btn gr" data-a="mClose">Super !</button></div>`);
    const [x, y] = center(); setTimeout(() => { fly('gem', x, y - 60, 3); fly('coin', x, y - 60, 4); }, 300);
  }), 1250);
}
on('levelup', showLevelUp);
function showGift() {
  const rdy = giftReady();
  const yd = new Date(Date.now() - 864e5), y = yd.getFullYear() + '-' + String(yd.getMonth() + 1).padStart(2, '0') + '-' + String(yd.getDate()).padStart(2, '0');
  const cur = rdy ? (G.gift.last === y ? (G.gift.streak + 1) % 7 : 0) : G.gift.streak;
  const cal = DAILY_GIFT.map((g, i) => { const icn = g.c ? 'coin' : g.g ? 'gem' : 'cadenas'; const v = g.c ? fmt(Math.round(g.c * (1 + G.lvl / 10))) : g.g ? g.g : '×' + g.sp; return `<div class="d ${i < cur || (!rdy && i === cur) ? 'past' : ''} ${i === cur && rdy ? 'now' : ''} ${i === 6 ? 'd7' : ''}">Jour ${i + 1}${ic(icn)}${v}</div>`; }).join('');
  modal(`<h2>Cadeau du jour</h2><p>Reviens chaque jour : les cadeaux grossissent !</p><div class="cal">${cal}</div>
  ${rdy ? `<div class="btns"><button class="btn gr" data-a="giftTake">Récupérer</button><button class="btn ad" data-a="giftAd">${ic('play')}×2</button></div>` : `<p class="note">Reviens demain pour le jour ${(cur + 1) % 7 + 1} !</p><div class="btns"><button class="btn gy" data-a="mClose">Fermer</button></div>`}`);
}
function askName() {
  modal(`<div class="burst">${ic('home')}</div><h2>Bienvenue, maire !</h2><p>Comment s'appelle ta ville ?</p><input class="txt" id="firstName" maxlength="24" placeholder="Ma Cité" value=""><div class="btns"><button class="btn gr" data-a="firstName">C'est parti !</button></div>`);
  setTimeout(() => { const e = $('#firstName'); e && e.focus(); }, 300);
}

/* ---------- pubs ---------- */
function watchAd() {
  if (NAT && NAT.reward) return NAT.reward();
  return new Promise(res => { const a = $('#adfx'); a.classList.add('on'); let k = 3; $('#adTx').textContent = 'Publicité… ' + k; const t = setInterval(() => { k--; $('#adTx').textContent = 'Publicité… ' + k; if (k <= 0) { clearInterval(t); a.classList.remove('on'); res(true); } }, 1000); });
}
function vib(ms) { if (NAT && NAT.vib) NAT.vib(ms); else if (navigator.vibrate) try { navigator.vibrate(ms); } catch (e) { } }

/* ---------- modes (poser, routes) ---------- */
function setModebar(msg, btns) {
  if (FOL.c) stopFollow(); $('#feedB').classList.add('hide');
  $('#modebar').classList.remove('place'); const gb = $('#gBtns'); if (gb) gb.remove(); const zd = $('#zDem'); if (zd) zd.remove(); const il = $('#infoLeg'); if (il) il.remove(); $('#modeBtns').classList.remove('maps'); document.body.classList.remove('mapsOn');
  $('#mainbar').classList.add('hide'); $('#rcol').classList.add('hide'); $('#obj').classList.add('hide');
  $('#modebar').classList.remove('hide'); $('#modeMsg').innerHTML = msg; $('#modeBtns').innerHTML = btns;
}
function endMode() { RD.mode = { k: 'view' }; $('#modebar').classList.add('hide'); $('#modebar').classList.remove('place'); const gb = $('#gBtns'); if (gb) gb.remove(); const zd = $('#zDem'); if (zd) zd.remove(); const il = $('#infoLeg'); if (il) il.remove(); $('#modeBtns').classList.remove('maps'); document.body.classList.remove('mapsOn'); $('#mainbar').classList.remove('hide'); $('#rcol').classList.remove('hide'); hudSig = ''; updHUD(); }
function startPlace(t, moving, noFly) {
  closeSheet();
  const d = BT[t], [cx, cy] = center();
  let [x, y] = s2t(cx, cy - 40);
  if (moving) { x = moving.x; y = moving.y; }
  else { // cherche une place libre près du centre, à côté d'une route
    let best = null, bd = 1e9;
    for (let j = 0; j < N - d.d; j++) for (let i = 0; i < N - d.w; i++) if (canPlace(t, i, j)) {
      let road = false; for (let a = i - 1; a <= i + d.w; a++) for (let b = j - 1; b <= j + d.d; b++) if (inMap(a, b) && W.road[idx(a, b)] && W.conn[idx(a, b)]) road = true;
      const dd = Math.hypot(i - x, j - y) + (road ? 0 : 6); if (dd < bd) { bd = dd; best = [i, j]; }
    }
    if (best) [x, y] = best;
  }
  RD.mode = { k: 'place', t, x: clamp(x, 0, N - d.w), y: clamp(y, 0, N - d.d), move: moving || null };
  // la caméra vole jusqu'à la place proposée et s'approche un peu
  if (!noFly) focusTile(RD.mode.x + d.w / 2, RD.mode.y + d.d / 2 + .6, clamp(Math.max(RD.cam.z, 1.5 - Math.max(d.w, d.d) * .08), .9, 1.9));
  const cost = moving ? '' : ' · ' + mini('coin', fmt(costOf(t)));
  setModebar(`<span class="pn">${catDot(t)}${esc(moving ? 'Déplacer : ' + d.n : d.n)}${cost}</span><small id="pWhy"></small>`, '');
  $('#modebar').classList.add('place');
  $('#modebar').insertAdjacentHTML('beforeend', `<div id="gBtns"><button class="bb rd" data-a="pCancel" aria-label="Annuler">${ic('cross')}</button><button class="bb gr" data-a="pOk" id="pOk" aria-label="Valider">${ic('check')}</button></div>`);
  updGhost();
}
function catDot(t) { const c = catOfT(t); return `<i class="cdot" style="background:${c.c}">${ic(c.ic)}</i>`; }
/* pourquoi on peut (ou pas) poser ici : dit clairement au joueur */
function placeWhy(m) {
  const d = BT[m.t], ig = m.move ? m.move.id : 0;
  for (let j = m.y; j < m.y + d.d; j++) for (let i = m.x; i < m.x + d.w; i++) {
    if (!tileOpen(i, j)) return ['bad', 'Ce terrain n\'est pas encore à toi'];
    const k = idx(i, j); if (W.road[k]) return ['bad', 'Pas sur la route !'];
    if (W.occ[k] && W.occ[k] !== ig) return ['bad', 'Il y a déjà quelque chose ici'];
  }
  if (d.cat !== 'parc') {
    let road = false;
    for (let a = m.x - 1; a <= m.x + d.w; a++) for (let b = m.y - 1; b <= m.y + d.d; b++) { const side = (a < m.x || a >= m.x + d.w) !== (b < m.y || b >= m.y + d.d); if (side && inMap(a, b) && W.road[idx(a, b)] && W.conn[idx(a, b)]) road = true; }
    if (!road) return ['warn', 'Mets-le contre une route (sinon il ne marchera pas)'];
  }
  return ['ok', 'Bonne place ! Touche ✓ pour valider'];
}
function updGhost() {
  const m = RD.mode; if (m.k !== 'place') return;
  const [k, tx] = placeWhy(m), b = $('#pOk'), w = $('#pWhy');
  if (b) b.classList.toggle('off', k === 'bad');
  if (w) { w.textContent = tx; w.className = 'pw-' + k; }
}
/* les boutons ✓ et ✕ suivent le bâtiment, juste à côté de lui */
function placeBtns() {
  const m = RD.mode, gb = $('#gBtns'); if (!gb || !OVL.g) return;
  const d = BT[m.t], h = Math.min(OVL.g.userData.h || 1, 4);
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const [a, b] of [[m.x, m.y], [m.x + d.w, m.y], [m.x, m.y + d.d], [m.x + d.w, m.y + d.d]]) for (const hh of [0, h]) { const [sx, sy] = toScreen(a, b, hh); x0 = Math.min(x0, sx); x1 = Math.max(x1, sx); y0 = Math.min(y0, sy); y1 = Math.max(y1, sy); }
  const bw = gb.offsetWidth || 140, bh = gb.offsetHeight || 60;
  let x = x1 + 8, y = y1 - bh * .8;
  if (x + bw > RD.W - 70) x = x0 - bw - 8;
  x = clamp(x, 8, RD.W - bw - 8); y = clamp(y, 64, RD.H - bh - 10);
  gb.style.transform = `translate(${Math.round(x)}px,${Math.round(y)}px)`;
}
on('ghost', updGhost);
function startRoads() {
  closeSheet(); RD.mode = { k: 'road', erase: false };
  roadBar();
}
function roadBar() {
  const e = RD.mode.erase;
  setModebar(e ? 'Glisse le doigt pour effacer des routes ou couper des arbres' : `Glisse le doigt pour tracer des routes (${mini('coin', 10)} la case). Deux doigts pour bouger la carte.`,
    `<button class="bb ${e ? '' : 'on'}" data-a="rPaint">${ic('road')}<span>Tracer</span></button><button class="bb ${e ? 'on' : ''}" data-a="rErase">${ic('bulldoze')}<span>Effacer</span></button><button class="bb gr" data-a="rDone">${ic('check')}<span>Terminé</span></button>`);
}

/* ---------- zones à peindre ---------- */
function startZones() {
  closeSheet(); RD.mode = { k: 'zone', z: UI.zLast || 1 };
  if (RD.cam.z < 1) focusTile(RD.cam.x, RD.cam.y, 1.15);
  zoneDist(); zoneBar();
}
function zoneBar() {
  const m = RD.mode, zb = z => `<button class="bb${m.z === z ? ' on zon' : ''}" data-a="zSet" data-p="${z}" style="--zc:${ZT[z].c}"><i class="zsq"></i><span>${ZT[z].n}</span></button>`;
  setModebar(m.z ? `Glisse le doigt le long des routes pour peindre des <b>${ZT[m.z].n.toLowerCase()}</b>. Les bâtiments poussent tout seuls.` : 'Glisse le doigt pour effacer des zones (les bâtiments dessus disparaissent).',
    zb(1) + zb(2) + zb(3) + `<button class="bb${m.z === 0 ? ' on' : ''}" data-a="zSet" data-p="0">${ic('bulldoze')}<span>Effacer</span></button><button class="bb" data-a="zBrush">${ic('pen')}<span>${Z.brush === 3 ? 'Large' : 'Précis'}</span></button><button class="bb gr" data-a="zDone">${ic('check')}<span>Terminé</span></button>`);
  $('#modebar').insertAdjacentHTML('beforeend', '<div id="zDem"></div>'); updZDem();
}
function demWord(v) { return v > .66 ? 'Forte' : v > .33 ? 'Moyenne' : v > .05 ? 'Faible' : v > -.25 ? 'Aucune' : 'Trop'; }
function updZDem() {
  const e = $('#zDem'); if (!e) return; const D = CITY.dem || { zr: 0, zc: 0, zi: 0 };
  let h = '<h4>Ce que veut ta ville</h4>';
  for (const z of [1, 2, 3]) { const t = ZT[z], v = D[t.k]; h += `<div class="zr" style="--zc:${t.c}"><span>${t.n}</span><div class="zb"><i style="width:${Math.round(Math.max(0, v) * 100)}%"></i></div><b class="${v < -.25 ? 'lo' : ''}">${demWord(v)}</b></div>`; }
  e.innerHTML = h + `<p>${esc(zoneTip())}</p>`;
}
on('zones', () => { updZDem(); afterChange(); });

/* ---------- cartes d'info ---------- */
const MAPS = [
  ['traf', 'Circulation', 'speed', 'linear-gradient(90deg,#22c55e,#facc15,#ef4444,#7f1d1d)', 'Fluide', 'Bouchons'],
  ['pol', 'Pollution', 'smog', 'linear-gradient(90deg,rgba(250,204,21,.35),#d97706,#78350f)', 'Un peu', 'Beaucoup'],
  ['val', 'Terrain', 'land', 'linear-gradient(90deg,#dc2626,#f59e0b,#facc15,#22c55e)', 'Pas cher', 'Très cher'],
  ['hap', 'Bonheur', 'happy', 'linear-gradient(90deg,#dc2626,#f59e0b,#facc15,#22c55e)', 'Malheureux', 'Heureux'],
  ['svc', 'Services', 'feu', 'linear-gradient(90deg,#dc2626,#f59e0b,#facc15,#22c55e)', 'Pas protégé', 'Tout est là'],
  ['net', 'Réseaux', 'elec', 'linear-gradient(90deg,#ef4444 0 50%,#22c55e 50% 100%)', 'Coupé', 'Branché']
];
function startMaps(k) { closeSheet(); RD.mode = { k: 'info', m: k || UI.mapLast || 'traf' }; mapBar(); }
function mapBar() {
  const m = RD.mode, M2 = MAPS.find(x => x[0] === m.m);
  setModebar('Touche une case pour voir sa valeur. Deux doigts pour bouger la carte.', MAPS.map(([k, n, icn]) => `<button class="bb${m.m === k ? ' on' : ''}" data-a="mSet" data-p="${k}">${ic(icn)}<span>${n}</span></button>`).join('') + `<button class="bb gr" data-a="mDone">${ic('check')}<span>Terminé</span></button>`);
  $('#modeBtns').classList.add('maps'); document.body.classList.add('mapsOn');
  $('#modebar').insertAdjacentHTML('beforeend', `<div id="infoLeg"><h4>${ic(M2[2])} ${M2[1]}</h4><div class="gb" style="background:${M2[3]}"></div><div class="gl"><span>${M2[4]}</span><span>${M2[5]}</span></div><p id="infoTip">${esc(INFO.k === m.m ? INFO.tip : '…')}</p></div>`);
  INFO.t = 0;
}
on('infoTip', t => { const e = $('#infoTip'); if (e && e.textContent !== t) e.textContent = t; });
on('infoTap', ({ x, y }) => {
  const k = RD.mode.m, v = infoAt(x, y);
  if (v < 0) { toast(k === 'traf' || k === 'net' && !W.occ[idx(x, y)] ? 'Pas de route ici.' : k === 'hap' ? 'Personne n\'habite ici.' : 'Rien à mesurer ici.', 'info'); return; }
  const w = k === 'traf' ? (v > 1.2 ? 'Bouchons !' : v > .5 ? 'Circulation chargée' : 'Circulation fluide') :
    k === 'pol' ? (v > 4 ? 'Pollution très forte' : v > 1.5 ? 'Pollution forte' : v > .3 ? 'Un peu de pollution' : 'Air pur') :
    k === 'val' ? 'Valeur du terrain : ' + Math.round(v * 100) + ' %' : k === 'hap' ? 'Bonheur : ' + Math.round(v * 100) + ' %' :
    k === 'svc' ? (v >= 1 ? 'Protégé par tous les services' : v > 0 ? 'Protégé en partie' : 'Aucun service ici') : v ? 'Tout est branché' : 'Pas branché !';
  toast(w, MAPS.find(m => m[0] === k)[2]);
});

/* ---------- toucher la ville ---------- */
function openFor(b) {
  const d = BT[b.t];
  if (W.visit) { toast(d.n + (b.lvl ? ' · niveau ' + b.lvl : '')); return; }
  RD.pops.set(b.id, performance.now());
  if (b.dmg) { if (isDmg(b)) { sfx('tap'); openSheet('repair', b); } else toast(b.dmg.k === 'feu' ? 'Au feu ! Il brûle encore…' : 'Ça souffle fort…', DIS[b.dmg.k].ic); return; }
  if (b.bt) { toast('Construction en cours…', 'build'); return; }
  sfx('tap');
  if (d.z) openSheet('zinfo', b);
  else if (d.cat === 'ind' || d.cat === 'com') openRad(b);
  else if (b.t === 'maison') { if (b.pend) collectAt(b); else if (b.lvl >= RES_MAX) openSheet('res', b); else openRad(b); }
  else if (b.t === 'mairie') { if (G.tax >= 1 && !UI.cur) { doTax(b); } UI.hTab = 'caisse'; openSheet('hall', b); }
  else if (b.t === 'entrepot') openSheet('storage', b);
  else if (b.t === 'marche') openSheet('market', b);
  else if (b.t === 'gare') openSheet('orders', b);
  else if (b.t === 'aeroport') openSheet('airport', b);
  else if (b.t === 'panneau') openWorld();
  else openSheet('info', b);
}
function bScreen(b) { const d = BT[b.t], [x, y] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 4.5)); return [x, y]; }
function doTax(b) { const c = collectTax(); if (c) { const [x, y] = bScreen(b); fly('coin', x, y, 6, '+' + fmt(c)); vib(20); } return c; }
function collectAt(b) {
  const d = BT[b.t], [x, y] = bScreen(b);
  let r = null;
  if (d.cat === 'ind') r = collectFactory(b);
  else if (d.cat === 'com') r = collectShop(b);
  if (r) {
    r.out.forEach((it, i) => setTimeout(() => fly(it, x, y, 1), i * 90));
    if (r.out.length) { const xp = r.out.reduce((a, it) => a + (IT[it].cat === 'raw' ? 1 : Math.max(2, Math.round(IT[it].v / 25))), 0); setTimeout(() => fly('xp', x, y, 1, '+' + xp), 150); vib(15); }
    if (r.sp) setTimeout(() => { fly(r.sp, x, y, 1, IT[r.sp].n + ' !'); toast('Objet rare trouvé : ' + IT[r.sp].n + ' !', r.sp); sfx('rare'); }, 400);
    if (r.blocked) { toast('Entrepôt plein ! Agrandis-le ou vends des objets.', 'box'); sfx('err'); }
    afterChange(); return;
  }
  if (b.t === 'maison') {
    if (b.pend) {
      const g = collectRes(b); if (!g) return;
      fly('coin', x, y, 5, '+' + fmt(g.c)); setTimeout(() => fly('xp', x, y, 2, '+' + g.x), 200); vib(25);
      if (g.sp) setTimeout(() => { fly(g.sp, x, y, 1, IT[g.sp].n + ' !'); toast('Objet rare trouvé : ' + IT[g.sp].n + ' !', g.sp); sfx('rare'); }, 450);
      afterChange(); return;
    }
    openFor(b); return;
  }
  if (b.t === 'mairie') { doTax(b); afterChange(); return; }
  openFor(b);
}
on('bubble', b => { if (W.visit) return; const k = (bubbleOf(b) || {}).k; if (b.dmg || b.t === 'aeroport' || k === 'work' || k === 'idle') openFor(b); else collectAt(b); });
on('tapB', b => openFor(b));
on('land', k => openSheet('land', k));
on('tapTree', ({ x, y }) => { const r = cutTree(x, y); if (r) { sfx('pop'); const [sx, sy] = toScreen(x + .5, y + .5, .5); fly('xp', sx, sy, 1, '+1'); if (typeof r === 'string') { fly(r, sx, sy, 1); toast('Objet rare trouvé : ' + IT[r].n + ' !', r); } afterChange(); } });
on('treecut', ({ x, y, sp }) => { if (typeof sp === 'string') toast('Objet rare trouvé : ' + IT[sp].n + ' !', sp); afterChange(); });
on('tapNone', () => { if (UI.cur) closeSheet(); });
on('sold', l => { toast(`Vendu : ${IT[l.it].n} ×${l.n} !`, 'coin'); sfx('coin'); afterChange(); });
on('daily', m => { toast('Mission du jour réussie !', 'list'); sfx('rare'); });
on('disaster', e => {
  if (e.saved) { toast(e.alarm ? 'Un détecteur de fumée a sonné : incendie évité !' : 'Les pompiers ont éteint un incendie à temps !', 'feu'); sfx('siren'); const [x, y] = bScreen(e.saved); fly('xp', x, y, 2); afterChange(); return; }
  const D = DIS[e.k], f = e.list[0];
  toast(D.n + ' ! ' + (e.list.length > 1 ? e.list.length + ' bâtiments touchés' : f ? shortName(f) + ' est touché' : ''), D.ic);
  sfx(e.k === 'feu' ? 'siren' : e.k === 'tornade' ? 'wind' : 'thunder'); vib(120);
  if (f && !UI.cur && RD.mode.k === 'view') { const d = BT[f.t]; RD.anim = { fx: RD.cam.x, fy: RD.cam.y, fz: RD.cam.z, tx: f.x + d.w / 2, ty: f.y + d.d / 2, tz: Math.max(RD.cam.z, .9), t0: performance.now(), d: 900 }; }
  startDisaster(e); afterChange();
});
on('wkTask', e => { toast(`Défi : ${e.t.t} ${'★'.repeat(e.tier)} · +${e.p} points`, 'trophy'); sfx('rare'); });
on('passUp', n => { toast(`Pass du maire : palier ${n} atteint !`, 'crown'); sfx('level'); });
on('takeoff', () => { startTakeoff(); });
on('airBack', () => { toast('L\'avion cargo est revenu à l\'aéroport !', 'plane'); afterChange(); });
on('done', b => { if (BT[b.t].z) return; RD.pops.set(b.id, performance.now()); sfx('done'); if (UI.cur && UI.cur.p === b) renderSheet(); });
on('sfx', n => sfx(n));
function afterChange() { hudSig = ''; updHUD(); if (UI.cur) renderSheet(); }

/* ---------- actions des boutons ---------- */
const P = () => UI.cur && UI.cur.p;
const ACT = {
  close: closeSheet, mClose: closeModal,
  mOk() { const f = UI.confirmFn; UI.confirmFn = null; closeModal(); f && f(); },
  obj(_, el) {
    const o = curObj(); if (!o) return;
    const got = claimObj();
    if (got) { const [x, y] = elCenter(el); flyGot(got, x, y); sfx('rare'); afterChange(); return; }
    toast(o.l && G.lvl < o.l ? 'Gagne de l\'expérience pour monter de niveau.' : (o.h || o.t));
    if (o.hint && BT[o.hint]) { const b = G.bld.find(x => x.t === o.hint); if (b) focusTile(b.x + 1, b.y + 1); }
  },
  build() { openSheet('build'); }, bTab(k) { UI.bTab = k; renderSheet(true); },
  bpick(t) {
    const d = BT[t];
    if (d.l > G.lvl) { toast('Débloqué au niveau ' + d.l + '.', 'lock'); return; }
    if (countT(t) >= maxOf(t)) { toast(t === 'maison' || t === 'usine' ? 'Tu en auras plus au niveau suivant.' : 'Tu as déjà ce bâtiment.', 'lock'); return; }
    if (G.coins < costOf(t)) { toast('Pas assez de pièces.', 'coin'); sfx('err'); return; }
    startPlace(t);
  },
  pCancel() { endMode(); },
  pOk() {
    const m = RD.mode; if (m.k !== 'place') return;
    if (m.move) { if (moveB(m.move, m.x, m.y)) { RD.pops.set(m.move.id, performance.now()); sfx('build'); endMode(); } else { toast('Impossible ici.'); sfx('err'); } return; }
    const c0 = costOf(m.t), b = buyBuilding(m.t, m.x, m.y);
    if (b) {
      sfx('build'); vib(30); endMode(); RD.pops.set(b.id, performance.now());
      const d = BT[b.t]; for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; fx(b.x + d.w / 2 + Math.cos(a) * (d.w * .55 + .2), .05, b.y + d.d / 2 + Math.sin(a) * (d.d * .55 + .2), 'dust'); }
      if (c0 > 0) { const [sx, sy] = bScreen(b); floatTx(sx, sy, '-' + fmt(c0), '#ffd75e'); } if (!b.st.conn && BT[b.t].cat !== 'parc') toast('Pense à le relier à une route !', 'road'); afterChange(); }
    else { toast(canPlace(m.t, m.x, m.y) ? 'Pas assez de pièces.' : 'Impossible ici : la place doit être libre et à toi.'); sfx('err'); }
  },
  roads() { startRoads(); },
  zones() { startZones(); }, maps() { startMaps(); }, mSet(k) { RD.mode.m = k; UI.mapLast = k; mapBar(); }, mDone() { endMode(); afterChange(); }, zSet(z) { RD.mode.z = +z; if (+z) UI.zLast = +z; zoneBar(); }, zBrush() { Z.brush = Z.brush === 3 ? 1 : 3; zoneBar(); }, zDone() { endPaint(); endMode(); afterChange(); },
  zRaze() { const b = P(); if (b && BT[b.t].z) { zoneRemove(b); recalc(); save(); closeSheet(); afterChange(); } }, rPaint() { RD.mode.erase = false; roadBar(); }, rErase() { RD.mode.erase = true; roadBar(); }, rDone() { endPaint(); endMode(); afterChange(); },
  storage() { openSheet('storage'); }, stTab(k) { UI.stTab = k; renderSheet(true); },
  stUp() { if (upgradeStorage()) { sfx('level'); toast('Entrepôt agrandi : ' + storageCap() + ' places !', 'box'); afterChange(); } },
  trade() {
    modal(`<h2>Échanges</h2><div class="btns" style="flex-direction:column">
      <button class="btn bl wide" data-a="goMarket">${ic('cart')}Ton marché</button>
      <button class="btn bl wide" data-a="goGlob">${ic('globe')}Marché mondial</button>
      <button class="btn bl wide" data-a="goPort">${ic('ship')}Port de commerce</button></div><div class="btns"><button class="btn gy" data-a="mClose">Fermer</button></div>`);
  },
  goMarket() { closeModal(); if (!countT('marche')) { toast(BT.marche.l > G.lvl ? 'Le marché arrive au niveau ' + BT.marche.l + '.' : 'Construis d\'abord le marché (Construire › Spécial).', 'cart'); return; } openSheet('market'); },
  goGlob() { closeModal(); if (G.lvl < 4) { toast('Le marché mondial ouvre au niveau 4.', 'globe'); return; } openGlob(); },
  goPort() { closeModal(); if (!countT('gare')) { toast(BT.gare.l > G.lvl ? 'Le port arrive au niveau ' + BT.gare.l + '.' : 'Construis d\'abord le port de commerce (Construire › Spécial).', 'ship'); return; } openSheet('orders'); },
  // usine
  fprod(id, el) {
    const b = P(), it = IT[id];
    if (it.lvl > G.lvl) { toast('Débloqué au niveau ' + it.lvl + '.', 'lock'); return; }
    if (factoryAdd(b, id)) { sfx('pop'); UI.radSel = id; if (UI.cur.rad) radFly(el, b); renderSheet(); } else { toast('Toutes les places sont prises.', 'clock'); sfx('err'); }
  },
  radNav(dir) { const b = P(), d = BT[b.t], same = G.bld.filter(x => BT[x.t].cat === d.cat && !x.bt).sort((a, c) => a.id - c.id), i = same.indexOf(b); openRad(same[(i + (+dir) + same.length) % same.length]); },
  radInfo() { const b = P(), c = BT[b.t].cat; openSheet(c === 'ind' ? 'factory' : c === 'res' ? 'res' : 'shop', b); },
  radBack() { const h = UI.radBack; if (h && G.bld.includes(h)) openRad(h); else closeSheet(); },
  rneed(id) { // objet demandé par la maison : on va là où il se fabrique
    const hb = P(), t = makerOf(id), mk = t && G.bld.filter(x => x.t === t && !x.bt)[0];
    if (hb.req && has(id) >= hb.req[id]) { toast('Tu en as assez : ' + IT[id].n + ' !', id); return; }
    if (mk) { UI.radHi = id; UI.radBack = hb; openRad(mk, 1); return; }
    toast(!t ? IT[id].n + ' : achète-le au marché.' : BT[t].l > G.lvl ? `${IT[id].n} se fabrique à « ${BT[t].n} » (niveau ${BT[t].l}).` : `${IT[id].n} : construis d'abord « ${BT[t].n} ».`, id); sfx('err');
  },
  fcol() { const b = P(); collectAt(b); },
  fslot() { const b = P(), c = factorySlotCost(b), gem = b.ns + 1 >= 5; confirmBox('Nouvelle place', `Produire une chose de plus en même temps pour ${gem ? mini('gem', c) : mini('coin', fmt(c))} ?`, 'Acheter', () => { if (factoryAddSlot(b)) { sfx('level'); afterChange(); } else { toast(gem ? 'Pas assez de gemmes.' : 'Pas assez de pièces.'); sfx('err'); } }); },
  fspeed(i) {
    const b = P(), s = b.sl[+i]; if (!s) return;
    const c = speedCost(s.e);
    UI.spd = { b, i: +i, k: 'f' };
    modal(`<h2>Pressé ?</h2><div class="burst">${ic(s.it)}</div><p>Prêt dans <b data-end="${s.e}"></b></p><div class="btns"><button class="btn bl" data-a="spGem">${mini('gem', c)} Tout de suite</button><button class="btn ad" data-a="spAd">${ic('play')}−30 min</button></div><div class="btns"><button class="btn gy" data-a="mClose">Non merci</button></div>`);
  },
  spGem() {
    const u = UI.spd; closeModal(); if (!u) return;
    const ok = u.k === 'f' ? speedFactory(u.b, u.i) : speedShop(u.b);
    if (ok) { sfx('pop'); afterChange(); } else { toast('Pas assez de gemmes.', 'gem'); sfx('err'); }
  },
  spAd() {
    const u = UI.spd; closeModal(); if (!u) return;
    watchAd().then(ok => {
      if (!ok) return; const ms = 30 * 60000 / SPEED;
      if (u.k === 'f') { const s = u.b.sl[u.i]; if (s) s.e = Math.max(now(), s.e - ms); }
      else u.b.q.forEach(q => q.e = Math.max(now(), q.e - ms)), shopTick(u.b);
      save(); afterChange();
    });
  },
  // commerce
  sq(id, el) {
    const b = P(), it = IT[id];
    if (it.lvl > G.lvl) { toast('Débloqué au niveau ' + it.lvl + '.', 'lock'); return; }
    if (b.q.length >= b.nq) { toast('La file est pleine.', 'clock'); sfx('err'); return; }
    if (!hasAll(it.rec)) { const m = missing(it.rec); toast('Il manque : ' + Object.keys(m).map(k => IT[k].n + ' ×' + m[k]).join(', ')); sfx('err'); return; }
    shopAdd(b, id); sfx('pop'); UI.radSel = id;
    if (UI.cur.rad && el) { radFly(el, b); const [x, y] = elCenter(el); Object.keys(it.rec).forEach((k, i) => setTimeout(() => floatTx(x, y - 18 - i * 4, '−' + it.rec[k] + ' ' + IT[k].n, '#fca5a5'), i * 220)); }
    renderSheet();
  },
  scol() { collectAt(P()); },
  sslot() { const b = P(), c = shopSlotCost(b); confirmBox('Place de plus', `Ajouter une place dans la file pour ${mini('gem', c)} ?`, 'Acheter', () => { if (shopAddSlot(b)) { sfx('level'); afterChange(); } else { toast('Pas assez de gemmes.', 'gem'); sfx('err'); } }); },
  sspeed() {
    const b = P(); if (!b.q.length) return;
    UI.spd = { b, k: 's' };
    modal(`<h2>Pressé ?</h2><div class="burst">${ic(b.q[0].it)}</div><p>Prêt dans <b data-end="${b.q[0].e}"></b></p><div class="btns"><button class="btn bl" data-a="spGem">${mini('gem', speedCost(b.q[0].e))} Tout de suite</button><button class="btn ad" data-a="spAd">${ic('play')}−30 min</button></div><div class="btns"><button class="btn gy" data-a="mClose">Non merci</button></div>`);
  },
  // maison
  rup() { const b = P(); if (upgradeRes(b)) { sfx('build'); vib(30); closeSheet(); afterChange(); } else { toast('Il manque des objets.'); sfx('err'); } },
  rupg() {
    const b = P(), g = gemsForMissing(missing(b.req));
    confirmBox('Compléter', `Acheter les objets qui manquent et améliorer pour ${mini('gem', g)} ?`, 'Oui', () => { if (upgradeRes(b, true)) { sfx('build'); closeSheet(); afterChange(); } else { toast('Pas assez de gemmes.', 'gem'); sfx('err'); } }, 'bl');
  },
  rcol() { const b = P(); closeSheet(); collectAt(b); },
  tax() { const b = G.bld.find(x => x.t === 'mairie'); doTax(b); afterChange(); },
  move() { const b = P(); if (b) startPlace(b.t, b); },
  demo() { const b = P(); confirmBox('Détruire ?', `${esc(BT[b.t].n)} sera détruit. Tu récupères un quart du prix.`, 'Détruire', () => { if (demolish(b)) { closeSheet(); sfx('build'); afterChange(); } }, 'rd'); },
  landBuy(k) { if (buyLand(+k)) { closeSheet(); sfx('level'); vib(40); toast('Nouveau terrain !', 'land'); const bx = (k % NB) * BS + 4, by = (Math.floor(k / NB)) * BS + 4; focusTile(bx, by); afterChange(); } else { toast('Il te manque quelque chose.'); sfx('err'); } },
  // marché
  mkNew() { UI.sell = null; UI.cur = { k: 'sell', p: null }; renderSheet(true); },
  mkPick(id) { const n = Math.min(has(id), IT[id].cat === 'sp' ? 1 : IT[id].v < 30 ? 5 : 2) || 1; UI.sell = { it: id, n, p: IT[id].v * n }; renderSheet(true); },
  mkQty(d) { const u = UI.sell, ratio = u.p / (IT[u.it].v * u.n); u.n = clamp(u.n + +d, 1, Math.min(10, has(u.it))); u.p = Math.round(IT[u.it].v * u.n * ratio); renderSheet(); },
  mkPr(d) {
    const u = UI.sell, base = IT[u.it].v * u.n;
    if (d === 'low') u.p = Math.round(base * .8); else if (d === 'mid') u.p = base; else if (d === 'max') u.p = Math.round(base * 2);
    else u.p = Math.round(u.p + +d * Math.max(1, Math.round(base * .05)));
    renderSheet();
  },
  mkSell() {
    const u = UI.sell, l = marketList(u.it, u.n, u.p);
    if (!l) { toast('Plus de place au marché.'); sfx('err'); return; }
    if (NET.on) NET.sellOnline(l);
    sfx('coin'); UI.sell = null; UI.cur = { k: 'market', p: null }; renderSheet(true); afterChange();
  },
  mkCol(id) { const l = G.mk.list.find(x => x.id === +id); if (!l) return; const c = marketCollect(l); if (c) { const [x, y] = center(); fly('coin', x, y, 5, '+' + fmt(c)); } afterChange(); },
  mkOpt(id) { const l = G.mk.list.find(x => x.id === +id); if (!l) return; UI.mkl = l; confirmBox('Retirer de la vente ?', `${IT[l.it].n} ×${l.n} retournera dans ton entrepôt.`, 'Retirer', async () => { if (l.oid && NET.on) { const r = await NET.cancel(l); if (r === 'sold') { afterChange(); return; } } marketCancel(l); afterChange(); }, 'rd'); },
  mkSlot() { const c = marketSlotCost(); confirmBox('Nouvelle case', `Une case de vente de plus pour ${mini('gem', c)} ?`, 'Acheter', () => { if (G.gems >= c) { G.gems -= c; G.mk.slots++; save(); sfx('level'); afterChange(); } else { toast('Pas assez de gemmes.', 'gem'); sfx('err'); } }); },
  glob() { openGlob(); },
  gbuy(i) {
    const offers = UI.offers || G.port.offers, o = offers[+i]; if (!o || o.sold) return;
    if (G.coins < o.p) { toast('Pas assez de pièces.', 'coin'); sfx('err'); return; }
    if (IT[o.it].cat !== 'sp' && storeFree() < o.n) { toast('Entrepôt plein !', 'box'); sfx('err'); return; }
    const done = r => { if (r === true) { sfx('coin'); const [x, y] = center(); fly(o.it, x, y, Math.min(o.n, 4), '+' + o.n); afterChange(); } else { toast(r === 'gone' ? 'Trop tard, quelqu\'un l\'a acheté !' : 'Achat impossible.'); o.sold = 1; afterChange(); } };
    if (o.lid) NET.buy(o).then(done); else done(buyOffer(o));
  },
  grefresh() {
    if (G.port.next > now()) { if (G.gems < 2) { toast('Pas assez de gemmes.', 'gem'); return; } G.gems -= 2; }
    portRefresh(true); UI.offers = null; openGlob();
  },
  grefreshAd() { watchAd().then(ok => { if (ok) { portRefresh(true); UI.offers = null; openGlob(); } }); },
  // port
  ord(i) {
    const o = G.orders[+i], r = deliverOrder(o); if (!r) return;
    const [x, y] = center(); fly('coin', x, y, 6, '+' + fmt(r.c)); setTimeout(() => fly('xp', x, y, 2, '+' + r.x), 200);
    if (r.sp) setTimeout(() => { fly(r.sp, x, y, 1, IT[r.sp].n + ' !'); sfx('rare'); }, 400);
    sfx('ship'); vib(30); afterChange();
  },
  ordSkip(i) { confirmBox('Refuser la commande ?', 'Un autre bateau viendra dans quelques minutes.', 'Refuser', () => { skipOrder(G.orders[+i]); afterChange(); }, 'rd'); },
  // cadeaux, missions
  gift() { showGift(); },
  giftTake(_, el) { const got = claimGift(false); closeModal(); if (got) { const [x, y] = center(); flyGot(got, x, y); sfx('rare'); vib(40); afterChange(); } },
  giftAd() { watchAd().then(ok => { if (!ok) return; const got = claimGift(true); closeModal(); if (got) { const [x, y] = center(); flyGot(got, x, y); sfx('rare'); afterChange(); } }); },
  daily() { openSheet('daily'); },
  events() { openSheet('events'); }, evTab(k) { UI.evTab = k; renderSheet(true); },
  wkPrev() { const got = wkClaimPrev(); if (got) { sfx('rare'); flyAt(got); afterChange(); renderSheet(); } },
  pClaim(v) { const gold = String(v).endsWith('g'), i = parseInt(v, 10), got = passClaim(i, gold); if (got) { sfx('coin'); flyAt(got); afterChange(); renderSheet(); } },
  pGold() { if (passCheck().gold) return; if (G.gems < PASS_GOLD) { toast('Il te faut ' + PASS_GOLD + ' gemmes.', 'gem'); sfx('err'); return; } confirmBox('Pass en or', `Débloquer les récompenses en or de ce mois pour ${mini('gem', PASS_GOLD)} ?`, 'Oui !', () => { if (passBuyGold()) { sfx('level'); screenConfetti(); afterChange(); renderSheet(); } }, 'or'); },
  repair() { const b = P(); const got = repairB(b); if (got) { sfx('fix'); closeSheet(); flyAt(got, b); afterChange(); toast('Réparé ! Comme neuf.', 'repair'); } else { toast('Il manque des objets.'); sfx('err'); } },
  repairG() { const b = P(), g = repairGems(b); if (G.gems < g) { toast('Pas assez de gemmes.', 'gem'); sfx('err'); return; } const got = repairB(b, true); if (got) { sfx('fix'); closeSheet(); flyAt(got, b); afterChange(); toast('Réparé ! Comme neuf.', 'repair'); } },
  airFill(v) { if (airFill(+v)) { sfx('pop'); afterChange(); renderSheet(); } },
  airGo() { const got = airGo(); if (got) { closeSheet(); flyAt(got, G.bld.find(x => x.t === 'aeroport')); afterChange(); toast('Décollage ! Récompenses reçues.', 'plane'); } },
  dClaim(i, el) { const got = claimDaily(G.daily.m[+i]); if (got) { const [x, y] = elCenter(el); flyGot(got, x, y); sfx('rare'); afterChange(); } },
  dChest(_, el) { const got = claimDailyChest(); if (got) { modal(`<div class="burst">${ic('gift')}</div><h2>Coffre ouvert !</h2>${rewHTML(got)}<div class="btns"><button class="btn gr" data-a="mClose">Génial !</button></div>`); sfx('level'); vib(50); afterChange(); } },
  // boutique
  store(tab) { if (tab === 'coins' || tab === 'gems') UI.stoTab = tab; openSheet('store'); }, stoTab(k) { UI.stoTab = k; renderSheet(true); },
  iap(id) {
    const fin = got => { if (!got) return; const [x, y] = center(); flyGot(got, x, y); sfx('level'); afterChange(); };
    if (NAT && NAT.buy) { NAT.buy(id).then(r => { if (r.ok) fin(grantProduct(id)); else if (r.pending) toast('Paiement en attente.'); else if (!r.cancel) toast('Achat impossible pour le moment.'); }); }
    else { fin(grantProduct(id)); toast('Achat simulé (version de test).'); }
  },
  coins(i) { const p = coinPacks()[+i]; if (G.gems < p.g) { toast('Pas assez de gemmes.', 'gem'); UI.stoTab = 'gems'; renderSheet(true); return; } G.gems -= p.g; G.coins += p.c; save(); const [x, y] = center(); fly('coin', x, y, 6, '+' + fmt(p.c)); afterChange(); },
  spBuy(id) { if (G.gems < 15) { toast('Pas assez de gemmes.', 'gem'); UI.stoTab = 'gems'; renderSheet(true); return; } G.gems -= 15; addItem(id, 1); save(); const [x, y] = center(); fly(id, x, y, 1, '+1'); sfx('pop'); afterChange(); },
  deal() { const dl = dealOfDay(); if (G.shop.deal === dl.d) return; if (G.gems < dl.g) { toast('Pas assez de gemmes.', 'gem'); return; } G.gems -= dl.g; G.shop.deal = dl.d; for (const k in dl.sp) addItem(k, dl.sp[k]); save(); sfx('level'); const [x, y] = center(); Object.keys(dl.sp).forEach((k, i) => setTimeout(() => fly(k, x, y, dl.sp[k]), i * 150)); afterChange(); },
  chest() { watchAd().then(ok => { if (!ok) return; const got = openChest(); if (got) { modal(`<div class="burst">${ic('box')}</div><h2>Coffre gratuit</h2>${rewHTML(got)}<div class="btns"><button class="btn gr" data-a="mClose">Merci !</button></div>`); sfx('level'); afterChange(); } }); },
  // villes
  world() { openWorld(); }, wTab(k) { UI.wTab = k; UI.world = null; renderSheet(true); loadWorld(); },
  visit(i) { const p = UI.world && UI.world[+i]; if (p) startVisit(p); },
  vHome() { endVisit(); }, vLike() { visitLike(); }, vShop() { visitShop(); },
  // réglages
  settings() { openSheet('settings'); }, cityinfo() { openSheet('cityinfo'); }, lvlinfo() { openSheet('lvlinfo'); },
  rename() { const v = ($('#cityName').value || '').trim().slice(0, 24); if (v) { G.name = v; save(); toast('Ta ville s\'appelle ' + v + ' !', 'home'); NET.publish(true); } },
  firstName() { const v = (($('#firstName') || {}).value || '').trim().slice(0, 24); G.name = v || 'Ma Cité'; save(true); closeModal(); NET.publish(true); setTimeout(showGift, 300); },
  lbl() { setLabels(G.set.lbl === 0); toast(G.set.lbl ? 'Noms des bâtiments affichés' : 'Noms des bâtiments cachés', 'eye'); if (UI.cur) renderSheet(); },
  tSnd() { G.set.snd = G.set.snd ? 0 : 1; save(); renderSheet(); },
  tMus() { G.set.mus = G.set.mus ? 0 : 1; save(); music(G.set.mus); renderSheet(); },
  tNight(k) { G.set.night = k; save(); renderSheet(); },
  tGq(k) { setQualityPref(k); renderSheet(); },
  tFps() { G.set.fps = G.set.fps === false; save(); renderSheet(); },
  privacy() { NAT && NAT.privacy && NAT.privacy(); },
  reset() { confirmBox('Tout recommencer ?', 'Ta ville sera effacée pour toujours.', 'Effacer', () => { resetGame(); closeSheet(); location.reload(); }, 'rd'); }
};
document.addEventListener('click', e => {
  const el = e.target.closest('[data-a]'); if (!el) return;
  const a = ACT[el.dataset.a]; if (!a) return;
  if (el.disabled) return;
  initAudio(); sfx('tap');
  a(el.dataset.p, el);
});
function openGlob() {
  if (!G.port.offers.length || G.port.next <= now()) portRefresh(true);
  UI.offers = null; UI.cur = { k: 'glob', p: null }; renderSheet(true); $('#sheet').classList.add('on');
  if (NET.on) NET.market().then(l => { if (l && l.length) { UI.offers = l.concat(G.port.offers.slice(0, Math.max(0, 9 - l.length))); if (UI.cur && UI.cur.k === 'glob') renderSheet(); } });
}
function openWorld() { UI.world = null; openSheet('world'); loadWorld(); }
function loadWorld() {
  const tab = UI.wTab;
  const p = NET.on ? NET.cities(tab) : Promise.resolve(demoList());
  p.then(l => { UI.world = l || []; if (UI.cur && UI.cur.k === 'world') renderSheet(); }).catch(() => { UI.world = demoList(); if (UI.cur && UI.cur.k === 'world') renderSheet(); });
}

/* ---------- visite ---------- */
let homeCam = null;
async function startVisit(p) {
  closeSheet();
  let city;
  try { city = p.demo ? demoCity(p) : await NET.city(p.uid); } catch (e) { city = null; }
  if (!city) { toast('Impossible de charger cette ville.'); return; }
  homeCam = Object.assign({}, RD.cam);
  W.road = city.w.road; W.occ = city.w.occ; W.tree = city.w.tree; W.blocks = city.w.blocks; W.bld = city.w.bld; W.conn = city.w.conn; for (let x = 0; x < 16; x++) W.road[idx(x, 23)] = 1;
  W.visit = Object.assign({ uid: p.uid, demo: p.demo }, city, { w: null }); W.ver++;
  TR.cars = []; TR.peds = []; RD.mode = { k: 'view' };
  ['#topbar', '#rcol', '#mainbar', '#util', '#obj'].forEach(s => $(s).classList.add('hide'));
  const v = $('#visit'); v.classList.remove('hide');
  v.innerHTML = `<button class="rb" data-a="vHome" aria-label="Rentrer">${ic('home')}</button><div class="nm"></div><button class="rb" data-a="vShop" aria-label="Son marché">${ic('cart')}</button><button class="rb" data-a="vLike" aria-label="J'aime">${ic('heart')}</button>`;
  v.querySelector('.nm').innerHTML = `${esc(city.name)}<small>Niveau ${city.lvl} · ${fmt(city.pop)} habitants${p.demo ? ' · ville de démonstration' : ''}</small>`;
  const hall = W.bld.find(b => b.t === 'mairie') || { x: 24, y: 24 };
  focusTile(hall.x + 1.5, hall.y + 1.5, .8);
  sfx('ship'); bump('visit');
}
function endVisit() {
  $('#visit').classList.add('hide'); ['#topbar', '#rcol', '#mainbar', '#util'].forEach(s => $(s).classList.remove('hide'));
  W.road = new Uint8Array(N * N); W.occ = new Int32Array(N * N); W.tree = new Uint8Array(N * N); W.blocks = new Uint8Array(NB * NB); W.conn = new Uint8Array(N * N);
  rebuildWorld(); recalc(); TR.cars = []; TR.peds = [];
  if (homeCam) Object.assign(RD.cam, homeCam); updScale();
  hudSig = ''; updHUD();
}
function visitLike() {
  const v = W.visit; if (!v) return;
  const k = 'like:' + (v.uid || v.name);
  if (G.stats[k]) { toast('Tu aimes déjà cette ville.', 'heart'); return; }
  G.stats[k] = 1; save(); sfx('rare'); toast('Tu as aimé ' + v.name + ' !', 'heart');
  if (NET.on && v.uid && !v.demo) NET.like(v.uid);
  const [x, y] = center(); fly('heart', x, y, 3);
}
async function visitShop() {
  const v = W.visit; if (!v) return;
  let offers = [];
  if (v.demo) { const r = rng(v.seed || 1), pool = Object.values(IT).filter(i => i.cat !== 'sp' && i.lvl <= Math.max(G.lvl, 3)); for (let i = 0; i < 6; i++) { const it = pool[Math.floor(r() * pool.length)], n = 1 + Math.floor(r() * 3); offers.push({ it: it.id, n, p: Math.round(it.v * n * (.9 + r() * .4)), s: v.name, sold: (G.stats['vb:' + v.name + i] || 0), vk: 'vb:' + v.name + i }); } }
  else if (NET.on) offers = await NET.sellerListings(v.uid);
  UI.offers = offers; UI.cur = { k: 'vshop', p: null }; renderSheet(true); $('#sheet').classList.add('on');
}
VIEWS.vshop = () => {
  const v = W.visit; let s = '<p class="note">Ce que ce maire vend dans son marché.</p><div class="grid">';
  if (!UI.offers.length) s += '<p class="note">Rien en vente pour l\'instant.</p>';
  UI.offers.forEach((o, i) => { s += o.sold ? `<div class="card lock">${ic(o.it)}<span>×${o.n}</span><small>Vendu</small></div>` : `<button class="card" data-a="vbuy" data-p="${i}">${ic(o.it)}<span>×${o.n}</span>${mini('coin', fmt(o.p))}</button>`; });
  return { t: `Marché de ${esc(v ? v.name : '')}`, b: s + '</div>' };
};
ACT.vbuy = i => {
  const o = UI.offers[+i]; if (!o || o.sold) return;
  if (G.coins < o.p) { toast('Pas assez de pièces.', 'coin'); return; }
  if (IT[o.it].cat !== 'sp' && storeFree() < o.n) { toast('Ton entrepôt est plein !', 'box'); return; }
  const fin = r => { if (r === true) { const [x, y] = center(); fly(o.it, x, y, Math.min(o.n, 4), '+' + o.n); sfx('coin'); } else toast('Trop tard, déjà vendu !'); o.sold = 1; renderSheet(); hudSig = ''; updHUD(); };
  if (o.lid) NET.buy(o).then(fin);
  else { G.coins -= o.p; addItem(o.it, o.n); if (o.vk) G.stats[o.vk] = 1; bump('buy'); ev('buy'); save(); fin(true); }
};

/* ---------- noms des bâtiments ---------- */
function setLabels(on) {
  G.set.lbl = on ? 1 : 0; save();
  for (const [, e] of BG) if (e.g.userData.fm) e.g.userData.fm.visible = on;
  $('#bLbl').classList.toggle('off', !on); RD.dirty = true;
}

/* ---------- usines et magasins : les objets en ronds autour du bâtiment ----------
   À gauche : ce qu'on peut fabriquer (on touche pour lancer). À droite : les places de
   production, avec le temps qui reste. En haut : le nom, et ‹ › pour passer au suivant. */
function radOff() { const r = $('#rad'); if (r) r.classList.add('hide'); document.body.classList.remove('radOn'); }
function openRad(b, keep) {
  const d = BT[b.t];
  if (!keep) { UI.radHi = null; UI.radBack = null; }
  UI.radSel = UI.radHi || null;
  $('#sheet').classList.remove('on'); UI.sell = null;
  UI.openT = performance.now(); UI.cur = { k: d.cat === 'ind' ? 'factory' : d.cat === 'res' ? 'res' : 'shop', p: b, rad: 1 }; RD.sel = b;
  document.body.classList.add('radOn'); const r = $('#rad'); r.classList.remove('hide'); r.classList.add('in'); clearTimeout(UI.radT); UI.radT = setTimeout(() => r.classList.remove('in'), 600);
  const mk = d.cat !== 'res', tz = mk ? clamp(RD.cam.z, 2.3, 2.9) : clamp(RD.cam.z, 1.3, 2), sh = mk ? 34 / tz * Math.tan(camera.fov * DEG / 2) * camera.aspect * .42 : 0; // usine, commerce : décalé à gauche du panneau
  RD.anim = { fx: RD.cam.x, fy: RD.cam.y, fz: RD.cam.z, tx: b.x + d.w / 2 + Math.cos(RD.cam.rot) * sh, ty: b.y + d.d / 2 + .3 - Math.sin(RD.cam.rot) * sh, tz, t0: performance.now(), d: 450 };
  renderRad(true);
}
const radItems = b => { const ind = BT[b.t].cat === 'ind', all = ind ? RAW.map(r => r[0]) : GOODS.filter(g => g[2] === b.t).map(g => g[0]), open = all.filter(id => IT[id].lvl <= G.lvl), next = all.find(id => IT[id].lvl > G.lvl); return next ? open.concat([next]) : open; };
function renderRad() {
  const b0 = UI.cur.p, d0 = BT[b0.t];
  if (d0.cat !== 'res') { $('#rad').innerHTML = makerPanel(b0); tickTimers(); const h = $('#rad .fc.hi'); if (h) h.scrollIntoView({ block: 'nearest' }); return; }
  const b = UI.cur.p, d = BT[b.t], r = d.cat === 'res' ? radHouse(b) : radMaker(b), SP = 64;
  const same = G.bld.filter(x => BT[x.t].cat === d.cat && !x.bt), nav = same.length > 1 && !UI.radBack;
  const back = UI.radBack ? `<button class="rnav bk" data-a="radBack" aria-label="Retour à la maison">${ic('home')}</button>` : '';
  $('#rad').innerHTML = `${r.warn ? `<div class="rad-warn">${ic('sad')}${esc(r.warn)}</div>` : ''}<div class="rad-top" style="--cc:${catOf(b).c}">${back}${nav ? `<button class="rnav" data-a="radNav" data-p="-1" aria-label="Précédent">‹</button>` : ''}<div class="t">${catDot(b.t)}<span>${r.title}<small>${r.sub}</small></span></div>${r.act || ''}<button class="rnav i" data-a="radInfo" aria-label="Détails">i</button>${nav ? `<button class="rnav" data-a="radNav" data-p="1" aria-label="Suivant">›</button>` : ''}<button class="rnav x" data-a="close" aria-label="Fermer">✕</button></div>
  ${radInfoHTML(b)}<div id="radC" data-sy="${r.sy}" data-cl="${r.cl}" data-cr="${r.cr}">${r.h}</div>`;
  if (UI.radSel) { const e = $(`#radC .ri[data-p="${UI.radSel}"]`); if (e) e.classList.add('sel'); }
  tickTimers(); radPos();
}
const radXY = (i, n, side, SY) => { const col = Math.floor(i / 3), inCol = Math.min(3, n - col * 3), row = i % 3; return [side * (100 + col * 64), (row - (inCol - 1) / 2) * SY]; };
function radMaker(b) { // usine ou magasin
  const d = BT[b.t], ind = d.cat === 'ind', items = radItems(b), SY = ind ? 64 : 76;
  const busy = ind ? b.sl.filter(x => x).length : b.q.length, tot = ind ? b.ns : b.nq;
  let h = '';
  // à gauche : les objets à fabriquer (colonnes de 3)
  items.forEach((id, i) => {
    const it = IT[id], lock = it.lvl > G.lvl, [x, y] = radXY(i, items.length, -1, SY), miss = !ind && !lock && !hasAll(it.rec);
    h += `<button class="ri${lock ? ' lock' : ''}${miss ? ' miss' : ''}${UI.radHi === id ? ' hi' : ''}" data-a="${ind ? 'fprod' : 'sq'}" data-p="${id}" style="left:${x}px;top:${y}px">${ic(id)}<b>${lock ? 'Niv. ' + it.lvl : fmtT(dur(it.t))}</b>${!ind && !lock ? `<span class="rr">${Object.keys(it.rec).map(k => `<i class="${has(k) >= it.rec[k] ? '' : 'no'}">${ic(k)}${it.rec[k]}</i>`).join('')}</span>` : ''}${lock ? `<em>${ic('lock')}</em>` : ''}</button>`;
  });
  // à droite : les places de production
  const sl = [];
  if (ind) {
    b.sl.forEach((x, i) => sl.push(!x ? { k: 'empty' } : x.e <= now() ? { k: 'ready', it: x.it } : { k: 'busy', it: x.it, e: x.e, s: x.e - dur(IT[x.it].t), i }));
    if (factorySlotCost(b)) sl.push({ k: 'add', c: factorySlotCost(b), gem: b.ns + 1 >= 5 });
  } else {
    b.dn.forEach(it => sl.push({ k: 'ready', it }));
    for (let i = 0; i < b.nq; i++) { const q = b.q[i]; sl.push(!q ? { k: 'empty' } : i === 0 ? { k: 'busy', it: q.it, e: q.e, s: Math.max(now() - 1, q.e - dur(IT[q.it].t)) } : { k: 'wait', it: q.it }); }
    if (shopSlotCost(b)) sl.push({ k: 'add', c: shopSlotCost(b), gem: 1 });
  }
  sl.forEach((q, i) => {
    const [x, y] = radXY(i, sl.length, 1, SY), st = `left:${x}px;top:${y}px`;
    if (q.k === 'empty') h += `<div class="rs empty" style="${st}"><b>Libre</b></div>`;
    else if (q.k === 'ready') h += `<button class="rs ready" data-a="${ind ? 'fcol' : 'scol'}" style="${st}">${ic(q.it)}<b>Prêt !</b></button>`;
    else if (q.k === 'busy') h += `<button class="rs busy" data-a="${ind ? 'fspeed' : 'sspeed'}" data-p="${q.i == null ? '' : q.i}" data-s="${q.s}" data-e2="${q.e}" style="${st}">${ic(q.it)}<b data-end="${q.e}"></b></button>`;
    else if (q.k === 'wait') h += `<div class="rs wait" style="${st}">${ic(q.it)}<b>Ensuite</b></div>`;
    else h += `<button class="rs add" data-a="${ind ? 'fslot' : 'sslot'}" style="${st}">${ic('plus')}<b>${q.gem ? mini('gem', q.c) : mini('coin', fmt(q.c))}</b></button>`;
  });
  const sub = UI.radHi && UI.radBack ? 'Fabrique : ' + esc(IT[UI.radHi].n) : busy ? busy + '/' + tot + (ind ? ' en production' : ' dans la file') : 'Touche un objet pour le fabriquer';
  return { h, title: esc(d.n), sub, sy: SY, cl: Math.ceil(items.length / 3) * 64 + 76, cr: Math.ceil(sl.length / 3) * 64 + 76 };
}
/* ---------- usines et commerces : un panneau clair à droite, comme dans un vrai jeu de gestion ----------
   En haut : le bâtiment et son état. Puis la chaîne de production : une ligne par place, avec une barre
   de temps et un bouton (accélérer ou récolter). Puis le catalogue : nom, durée, stock, ce que ça consomme. */
function makerPanel(b) {
  const d = BT[b.t], ind = d.cat === 'ind', items = radItems(b), t = now();
  const busy = ind ? b.sl.filter(x => x).length : b.q.length, tot = ind ? b.ns : b.nq;
  const same = G.bld.filter(x => BT[x.t].cat === d.cat && !x.bt), nav = same.length > 1 && !UI.radBack;
  const L = (cls, id, title, sub, right, a, p) => `<${a ? 'button' : 'div'} class="fl ${cls}"${a ? ` data-a="${a}"${p != null ? ` data-p="${p}"` : ''}` : ''}><i class="fi">${ic(id)}</i><div class="ft"><b>${title}</b>${sub}</div>${right || ''}</${a ? 'button' : 'div'}>`;
  const bar = (s, e) => `<div class="pb"><i data-ps="${s}" data-pe="${e}"></i></div><small class="tm">${ic('clock')}<span data-end="${e}"></span></small>`;
  let rows = '', ready = 0;
  if (ind) b.sl.forEach((s, i) => {
    if (!s) rows += L('empty', 'plus', 'Place libre', '<small>Choisis un produit à droite</small>');
    else if (s.e <= t) { ready++; rows += L('ready', s.it, esc(IT[s.it].n), '<small>Terminé !</small>', `<span class="fb gr">${ic('check')}Récolter</span>`, 'fcol'); }
    else rows += L('busy', s.it, esc(IT[s.it].n), bar(s.e - dur(IT[s.it].t), s.e), `<button class="fb" data-a="fspeed" data-p="${i}">${ic('speed')}Accélérer</button>`);
  });
  else {
    b.dn.forEach(it => { ready++; rows += L('ready', it, esc(IT[it].n), '<small>Terminé !</small>', `<span class="fb gr">${ic('check')}Récolter</span>`, 'scol'); });
    for (let i = 0; i < b.nq; i++) {
      const q = b.q[i];
      if (!q) rows += L('empty', 'plus', 'Place libre', '<small>Choisis un objet à droite</small>');
      else if (i === 0) rows += L('busy', q.it, esc(IT[q.it].n), bar(Math.max(t - 1, q.e - dur(IT[q.it].t)), q.e), `<button class="fb" data-a="sspeed">${ic('speed')}Accélérer</button>`);
      else rows += L('wait', q.it, esc(IT[q.it].n), '<small>En attente : démarre ensuite</small>');
    }
  }
  const c = ind ? factorySlotCost(b) : shopSlotCost(b);
  if (c) rows += L('add', 'plus', 'Ajouter une place', '<small>1 production de plus</small>', `<span class="fb">${!ind || b.ns + 1 >= 5 ? mini('gem', c) : mini('coin', fmt(c))}</span>`, ind ? 'fslot' : 'sslot');
  let cat = '';
  items.forEach(id => {
    const it = IT[id], lock = it.lvl > G.lvl, rec = it.rec && Object.keys(it.rec).length ? it.rec : null, miss = !ind && !lock && rec && !hasAll(it.rec);
    const recH = rec && !lock ? `<span class="rc">${Object.keys(rec).map(k => `<em class="${has(k) >= rec[k] ? 'ok' : 'no'}">${ic(k)}${has(k)}<small>/${rec[k]}</small></em>`).join('')}</span>` : '';
    cat += `<button class="fc${lock ? ' lock' : ''}${miss ? ' miss' : ''}${UI.radHi === id ? ' hi' : ''}" data-a="${ind ? 'fprod' : 'sq'}" data-p="${id}"><i class="fi">${ic(id)}</i><div class="ft"><b>${esc(it.n)}</b><small>${lock ? 'Débloqué au niveau ' + it.lvl : fmtT(dur(it.t)) + ' · stock ' + has(id)}</small>${recH}</div><span class="go">${lock ? ic('lock') : miss ? 'Manque' : ic('play')}</span></button>`;
  });
  const back = UI.radBack ? `<button class="fx" data-a="radBack" aria-label="Retour à la maison">${ic('home')}</button>` : '';
  return `<div class="fpan" style="--cc:${catOf(b).c}"><div class="fh">${back}<img class="fimg" alt="" src="${preview(b.t)}"><div class="fn"><b>${esc(d.n)}</b><small>${busy}/${tot} ${ind ? 'en production' : 'dans la file'}${ready ? ` · <em>${ready} prêt${ready > 1 ? 's' : ''}</em>` : ''}</small></div>${nav ? `<button class="fx" data-a="radNav" data-p="-1" aria-label="Précédent">‹</button><button class="fx" data-a="radNav" data-p="1" aria-label="Suivant">›</button>` : ''}<button class="fx" data-a="radInfo" aria-label="Détails">${ic('info')}</button><button class="fx x" data-a="close" aria-label="Fermer">✕</button></div>
  <div class="fbody"><div class="fcol1"><div class="fsec">Production<small>${ind ? 'Les usines travaillent même jeu fermé' : 'Fabriqué dans l\'ordre de la file'}</small></div>${rows}${ready > 1 ? `<button class="fbig" data-a="${ind ? 'fcol' : 'scol'}">${ic('check')}Tout récolter (${ready})</button>` : ''}</div>
  <div class="fcol2"><div class="fsec">${ind ? 'Que veux-tu produire ?' : 'Que veux-tu fabriquer ?'}<small>Touche pour lancer</small></div><div class="fcat">${cat}</div></div></div></div>`;
}
function radHouse(b) { // maison : ce qu'elle demande à gauche, la récompense à droite
  const pop = (b.st && b.st.pop) || 0, title = b.lvl ? 'Maison · niv. ' + b.lvl : 'Maison';
  let h = '', sub = fmt(pop) + ' habitants', act = '', warn = '', n = 0;
  if (b.up) {
    h += `<div class="rs busy" data-s="${b.up.e - dur(5)}" data-e2="${b.up.e}" style="left:100px;top:0">${ic('build')}<b data-end="${b.up.e}"></b></div>`;
    sub = b.lvl ? 'Travaux en cours…' : 'Construction en cours…';
  } else if (b.pend) {
    h += `<button class="rs ready" data-a="rcol" style="left:100px;top:0">${ic('coin')}<b>Récolter</b></button>`; sub = 'Les travaux sont finis !';
  } else if (b.lvl >= RES_MAX) sub = 'Niveau maximum, bravo !';
  else {
    if (!b.req) { b.req = genReq(b.lvl + 1); save(); }
    const ks = Object.keys(b.req), bl = resBlockers(b), m = missing(b.req), nm = Object.keys(m).length, to = b.lvl + 1; n = ks.length;
    ks.forEach((id, i) => {
      const [x, y] = radXY(i, ks.length, -1, 64), ok = has(id) >= b.req[id];
      h += `<button class="ri need${ok ? ' ok' : ' no'}" data-a="rneed" data-p="${id}" style="left:${x}px;top:${y}px">${ic(id)}<b>${has(id)}/${b.req[id]}</b>${ok ? `<em>${ic('check')}</em>` : ''}</button>`;
    });
    let val = 0; for (const k in b.req) val += IT[k].v * b.req[k];
    h += `<div class="rw" style="left:66px;top:0"><small>Niveau ${to}</small>${mini('pop', '+' + fmt(RES_POP[to] - RES_POP[b.lvl]))}${mini('coin', fmt(Math.round(val * 1.25 + RES_POP[to] * 2)))}${mini('xp', Math.round(val / 5 + to * 6))}</div>`;
    if (bl.length) { warn = bl[0].t; act = `<button class="rbig off" disabled>${ic('up')}Améliorer</button>`; }
    else if (nm) { sub = `Il manque ${nm} objet${nm > 1 ? 's' : ''} · touche-les`; act = `<button class="rbig bl" data-a="rupg">${mini('gem', gemsForMissing(m))}Compléter</button>`; }
    else { sub = 'Tout est prêt !'; act = `<button class="rbig gr" data-a="rup">${ic('up')}Améliorer</button>`; }
  }
  return { h, title, sub, act, warn, sy: 64, cl: Math.ceil(n / 3) * 64 + 76, cr: 190 };
}
// la fiche en haut : l'objet touché, ce qu'il consomme (et ce que tu as), le temps
function radInfoHTML(b) {
  const id = UI.radSel, d = BT[b.t];
  if (!id || !IT[id]) return `<div class="rinfo"><div class="hd">${ic('info')}<div class="nm">${d.cat === 'res' ? 'Objets demandés' : 'Fabriquer'}<small>${d.cat === 'res' ? 'Touche un objet : je te montre où le fabriquer.' : 'Touche un objet : tu vois ce qu\'il consomme, puis il se lance.'}</small></div></div></div>`;
  const it = IT[id], lock = it.lvl > G.lvl, ig = (k, n) => `<span class="ig${has(k) >= n ? '' : ' no'}">${ic(k)}${n} ${esc(IT[k].n)}<small>tu as ${has(k)}</small></span>`;
  let use;
  if (d.cat === 'res') { const t = makerOf(id), n = (b.req || {})[id] || 0; use = `La maison en demande :${ig(id, n)}${t ? `<span>Se fabrique à : <b>${esc(BT[t].n)}</b></span>` : ''}`; }
  else if (lock) use = `<span>Débloqué au niveau <b>${it.lvl}</b></span>`;
  else if (!it.rec || !Object.keys(it.rec).length) use = '<span>Ne consomme rien : c\'est gratuit.</span>';
  else use = '<span>Consomme :</span>' + Object.keys(it.rec).map(k => ig(k, it.rec[k])).join('');
  return `<div class="rinfo"><div class="hd">${ic(id)}<div class="nm">${esc(it.n)}<small>${lock ? 'Bloqué' : '⏱ ' + fmtT(dur(it.t)) + ' · en stock : ' + has(id)}</small></div></div><div class="use">${use}</div></div>`;
}
document.addEventListener('pointerdown', e => { // toucher un objet affiche tout de suite sa fiche
  const el = e.target.closest && e.target.closest('#rad .ri'); if (!el || !UI.cur || !UI.cur.rad) return;
  UI.radSel = el.dataset.p; const old = $('#rad .rinfo'); if (old) old.outerHTML = radInfoHTML(UI.cur.p);
  document.querySelectorAll('#radC .ri.sel').forEach(x => x.classList.remove('sel')); el.classList.add('sel');
}, true);
const makerOf = id => RAW.some(r => r[0] === id) ? 'usine' : (GOODS.find(g => g[0] === id) || [])[2];
function radPos() {
  const c = $('#radC'); if (!c || !UI.cur || !UI.cur.rad) return;
  const b = UI.cur.p, d = BT[b.t]; let [x, y] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 3) * .4);
  const cl = (+c.dataset.cl || 140) + 220, cr = +c.dataset.cr || 140, sy = +c.dataset.sy || 64; // 220 : la fiche à gauche x = clamp(x, Math.min(cl, RD.W - cr), RD.W - cr); y = clamp(y, sy + 96, Math.max(sy + 96, RD.H - sy - 112));
  c.style.transform = `translate(${Math.round(x)}px,${Math.round(y)}px)`;
  const t = now(); c.querySelectorAll('.rs.busy').forEach(e => { const s = +e.dataset.s, f = +e.dataset.e2; e.style.setProperty('--p', clamp((t - s) / Math.max(1, f - s), 0, 1) * 100 + '%'); });
}
function radFly(from, b) { // l'objet touché s'envole vers le bâtiment
  if (!from) return; const id = from.dataset.p, d = BT[b.t], [tx, ty] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 3) * .5), [x, y] = elCenter(from);
  const e = document.createElement('div'); e.className = 'f'; e.innerHTML = svgStr(id, 38); e.style.left = x + 'px'; e.style.top = y + 'px'; $('#fly').appendChild(e);
  e.animate([{ transform: 'translate(0,0) scale(1.1)' }, { transform: `translate(${tx - x}px,${ty - y}px) scale(.45)`, opacity: .3 }], { duration: 430, easing: 'cubic-bezier(.5,0,.8,.6)' }).onfinish = () => { e.remove(); RD.pops.set(b.id, performance.now()); };
}

/* ---------- la main qui montre où toucher (premiers objectifs) ---------- */
const GUIDE_MAX = 15;
const ART = { maison: 'ta maison', usine: 'ton usine', mairie: 'la mairie', atelier: 'l\'atelier', marche: 'le marché', gare: 'le port', entrepot: 'l\'entrepôt' };
function guideTarget() {
  const o = curObj();
  if (!o || W.visit || G.obj >= GUIDE_MAX || (o.l && G.lvl < o.l) || o.ok() || !G.name) return null;
  if ($('#modal').classList.contains('on') || $('#boot')) return null;
  const el = q => { const e = document.querySelector(q); return e && e.offsetParent !== null && !e.closest('.hide') ? e : null; };
  const m = RD.mode, cur = UI.cur;
  if (o.ty) {
    const d = BT[o.ty];
    if (m.k === 'place') return m.t === o.ty && placeWhy(m)[0] === 'ok' ? { el: el('#pOk'), tx: '', notip: 1 } : null;
    if (m.k !== 'view') return null;
    if (cur && cur.k === 'build') {
      if (UI.bTab !== d.cat) return { el: el(`[data-a=bTab][data-p=${d.cat}]`), tx: 'Ouvre l\'onglet « ' + CATS.find(c => c[0] === d.cat)[1] + ' »' };
      return { el: el(`[data-a=bpick][data-p=${o.ty}]`), tx: 'Choisis : ' + d.n };
    }
    if (cur) return null;
    return { el: el('#bBuild'), tx: 'Touche « Construire »', up: 1 };
  }
  if (o.hint === 'bZone') {
    if (m.k === 'zone') {
      if (/commerces/.test(o.t) && m.z !== 2 && m.z !== 3) return { el: el('[data-a=zSet][data-p="2"]'), tx: 'Choisis « Commerces »', up: 1 };
      if (/commerces/.test(o.t) && zoneCount()[2] >= 4 && m.z !== 3) return { el: el('[data-a=zSet][data-p="3"]'), tx: 'Puis « Industries »', up: 1 };
      return { pt: [RD.W * .5, RD.H * .5], drag: 1, tx: 'Glisse le doigt le long d\'une route' };
    }
    if (m.k !== 'view' || cur) return null;
    return { el: el('#bZone'), tx: 'Touche « Zones »', up: 1 };
  }
  if (o.hint === 'bRoad') {
    if (m.k === 'road') return { pt: [RD.W * .5, RD.H * .5], drag: 1, tx: 'Glisse le doigt sur l\'herbe pour tracer la route' };
    if (m.k !== 'view' || cur) return null;
    return { el: el('#bRoad'), tx: 'Touche « Routes »', up: 1 };
  }
  if (o.hint && BT[o.hint]) {
    if (m.k !== 'view') return null;
    const bs = G.bld.filter(x => x.t === o.hint && !x.bt); if (!bs.length) return null;
    if (cur && cur.p && cur.p.t === o.hint) { const e = o.sel && el(o.sel); return e ? { el: e, tx: o.h || o.t } : null; }
    if (cur) return null;
    const bb = RD.bubbles.find(q => q.b.t === o.hint);
    if (bb) return { pt: [bb.sx, bb.sy], tx: 'Touche la bulle' };
    const b = bs[0], d = BT[b.t], [sx, sy, dz] = toScreen(b.x + d.w / 2, b.y + d.d / 2, Math.min(bHeight(b), 1.5) * .5);
    if (dz > 1 || sx < 30 || sy < 140 || sx > RD.W - 70 || sy > RD.H - 130) return { focus: b, tx: 'Ton objectif : ' + o.t };
    return { pt: [sx, sy], tx: 'Touche ' + (ART[o.hint] || shortName(b).toLowerCase()) };
  }
  return null;
}
let guideKey = '', guideFocus = -1;
function guideTick() {
  const h = $('#hand'), tip = $('#handTip'), ring = $('#handRing'); if (!h) return;
  let g = null; try { g = guideTarget(); } catch (e) { g = null; }
  let pt = g && g.pt;
  if (APP.scrollTop || APP.scrollLeft) { APP.scrollTop = 0; APP.scrollLeft = 0; }
  if (g && g.focus) { if (guideFocus !== G.obj && !RD.anim) { guideFocus = G.obj; const d = BT[g.focus.t]; focusTile(g.focus.x + d.w / 2, g.focus.y + d.d / 2 + .5); } g = null; }
  if (g && g.el) {
    if (g.el.closest('#sheet') && performance.now() - (UI.openT || 0) < 350) g = null;
    else {
      const k = g.tx + '|' + (g.el.dataset.a || g.el.id) + (g.el.dataset.p || ''), er = g.el.getBoundingClientRect();
      if (k !== guideKey) {
        const sb = g.el.closest('.sh-b'), tb = g.el.closest('.tabs');
        if (sb) { const sr = sb.getBoundingClientRect(); if (er.bottom > sr.bottom - 10 || er.top < sr.top) sb.scrollTop += er.top - sr.top - 24; if (er.right > sr.right - 10 || er.left < sr.left) sb.scrollLeft += er.left - sr.left - 30; }
        if (tb) { const tr = tb.getBoundingClientRect(); if (er.right > tr.right - 10 || er.left < tr.left) tb.scrollLeft += er.left - tr.left - 40; }
        guideKey = k; return;
      }
      pt = [er.left - RD.ox + er.width / 2, er.top - RD.oy + er.height / 2];
    }
  }
  if (!g || !pt) { h.classList.add('hide'); ring.classList.add('hide'); tip.classList.add('hide'); return; }
  h.classList.remove('hide'); ring.classList.remove('hide'); tip.classList.toggle('hide', !!g.notip);
  h.classList.toggle('drag', !!g.drag);
  h.style.transform = `translate(${pt[0] - 20}px,${pt[1] - 4}px)`;
  ring.style.left = (pt[0] - 30) + 'px'; ring.style.top = (pt[1] - 30) + 'px';
  ring.classList.toggle('drag', !!g.drag);
  if (tip.dataset.t !== g.tx) { tip.textContent = g.tx; tip.dataset.t = g.tx; }
  const tw = tip.offsetWidth || 200, th = tip.offsetHeight || 40;
  const above = g.up || pt[1] > RD.H * .62, ty = above ? pt[1] - th - 46 : pt[1] + 92;
  tip.style.transform = `translate(${clamp(pt[0] - tw / 2, 8, RD.W - tw - 8)}px,${clamp(ty, 70, RD.H - th - 8)}px)`;
}
setInterval(guideTick, 120);

/* ---------- mairie : budget, règles, quartiers ---------- */
const sgn = n => (n < 0 ? '−' : '+') + fmt(Math.abs(n));
function budgetView() {
  const I = CITY.inc || {}, E = CITY.exp || {};
  let s = `<div class="bsum"><div><small>Recettes</small><b class="pos" id="bIn">${sgn(CITY.tin || 0)}</b></div><div><small>Dépenses</small><b class="neg" id="bOut">−${fmt(CITY.tout || 0)}</b></div><div><small>Solde par heure</small><b id="bNet" class="${CITY.net < 0 ? 'neg' : 'pos'}">${sgn(CITY.net || 0)}</b></div></div>`;
  s += `<div class="warn" id="bWarn"${CITY.net < 0 ? '' : ' hidden'}>Ta ville perd de l'argent : la caisse ne se remplit plus. Monte un peu les impôts ou baisse des dépenses.</div>`;
  s += '<div class="sec">Impôts</div>';
  TAXK.forEach(([k, n, icn, col]) => {
    s += `<div class="brow">${ic(icn)}<div class="bx"><div class="bt"><span>${n}</span><b id="tv_${k}">${taxOf(k)} %</b></div><input type="range" class="rng" min="0" max="20" step="1" value="${taxOf(k)}" data-r="tx" data-k="${k}" style="--c:${col}" aria-label="Impôts ${n}"><small id="ti_${k}">Rapporte ${fmt(I[k] || 0)} / heure</small></div></div>`;
  });
  s += '<p class="note">Impôts hauts : plus d\'argent, mais moins de gens veulent venir et les habitants râlent. Impôts bas : ta ville attire du monde.</p><div class="sec">Dépenses</div>';
  BUDK.forEach(([k, n, icn, d]) => {
    s += `<div class="brow">${ic(icn)}<div class="bx"><div class="bt"><span>${n}</span><b id="bv_${k}">${budOf(k)} %</b></div><input type="range" class="rng" min="50" max="150" step="5" value="${budOf(k)}" data-r="bud" data-k="${k}" aria-label="Budget ${n}"><small id="bc_${k}">Coûte ${fmt(E[k] || 0)} / heure</small><small>${d}</small></div></div>`;
  });
  s += `<button class="row" data-a="hTab" data-p="regles">${ic('rule')}<div class="tx">Règles de la ville<small id="bc_pol">Coûtent ${fmt(E.pol || 0)} / heure</small></div></button>`;
  return s;
}
function budLive() {
  recalc();
  const I = CITY.inc, E = CITY.exp, t = (id, v) => { const e = $('#' + id); if (e) e.textContent = v; };
  t('bIn', sgn(CITY.tin)); t('bOut', '−' + fmt(CITY.tout));
  const nb = $('#bNet'); if (nb) { nb.textContent = sgn(CITY.net); nb.className = CITY.net < 0 ? 'neg' : 'pos'; }
  const w = $('#bWarn'); if (w) w.hidden = CITY.net >= 0;
  TAXK.forEach(([k]) => { t('tv_' + k, taxOf(k) + ' %'); t('ti_' + k, 'Rapporte ' + fmt(I[k]) + ' / heure'); });
  BUDK.forEach(([k]) => { t('bv_' + k, budOf(k) + ' %'); t('bc_' + k, 'Coûte ' + fmt(E[k]) + ' / heure'); });
  hudSig = ''; updHUD();
}
document.addEventListener('input', e => {
  const r = e.target.closest && e.target.closest('input.rng'); if (!r) return;
  UI.dragR = performance.now();
  const before = r.dataset.r === 'tx' ? taxOf(r.dataset.k) : budOf(r.dataset.k);
  if (r.dataset.r === 'tx') setTax(r.dataset.k, +r.value); else setBud(r.dataset.k, +r.value);
  if ((r.dataset.r === 'tx' ? taxOf(r.dataset.k) : budOf(r.dataset.k)) !== before) { budLive(); sfx('tap'); }
});
document.addEventListener('change', e => { const r = e.target.closest && e.target.closest('input.rng'); if (!r) return; UI.dragR = 0; save(); });
function rulesView() {
  let s = '<p class="note">Des règles pour toute la ville. Chacune coûte un peu chaque heure, selon le nombre d\'habitants. Tu peux les arrêter quand tu veux.</p>';
  POLS.forEach(p => {
    const lock = G.lvl < p.l, on = polOn(p.k);
    s += `<button class="row pol${on ? ' on' : ''}${lock ? ' lock' : ''}" data-a="polT" data-p="${p.k}">${ic(lock ? 'lock' : p.ic)}<div class="tx">${p.n}<small>${p.d}</small><small class="pcost">${lock ? 'Se débloque au niveau ' + p.l : 'Coûte ' + fmt(polCost(p)) + ' / heure'}</small></div><span class="tgl"><i></i></span></button>`;
  });
  return s;
}
function distView() {
  const L = distStats();
  if (!L.length) return '<p class="note">Construis et peins des zones : tes quartiers apparaîtront ici.</p>';
  let s = '<p class="note">Chaque bloc de ta ville est un quartier. Donne-leur un nom ! Dézoome sur la carte pour voir les noms.</p>';
  L.forEach(d => {
    const st = '★'.repeat(1 + Math.round(d.lv)) + '☆'.repeat(Math.max(0, 3 - Math.round(d.lv)));
    s += `<div class="row dist"><div class="tx"><span class="dn">${esc(d.name)}</span><small>${d.kind || 'Quartier'}</small><div class="chips">${d.pop ? `<span class="chip">${ic('pop')}${fmt(d.pop)}</span>` : ''}${d.jobs ? `<span class="chip">${ic('fer')}${fmt(d.jobs)} emplois</span>` : ''}${d.hap >= 0 ? `<span class="chip">${ic(d.hap >= .6 ? 'happy' : 'sad')}${Math.round(d.hap * 100)} %</span>` : ''}<span class="chip" title="Valeur du terrain">${ic('land')}${st}</span>${d.pol > 1.5 ? `<span class="chip">${ic('smog')}Pollué</span>` : ''}</div></div><div class="dbtn"><button class="btn gy" data-a="dGo" data-p="${d.i}" aria-label="Voir">${ic('eye')}</button><button class="btn gy" data-a="dRen" data-p="${d.i}" aria-label="Renommer">${ic('pen')}</button></div></div>`;
  });
  return s;
}
Object.assign(ACT, {
  hTab(k) { UI.hTab = k; renderSheet(true); $('#shB').scrollTop = 0; },
  budget() { UI.hTab = 'budget'; openSheet('hall', G.bld.find(b => b.t === 'mairie')); },
  polT(k) {
    const p = POLS.find(x => x.k === k); if (!p) return;
    if (G.lvl < p.l) { toast('Se débloque au niveau ' + p.l + '.', 'lock'); sfx('err'); return; }
    togglePol(k); toast(polOn(k) ? p.n + ' : c\'est parti !' : p.n + ' : arrêté.', p.ic); if (polOn(k)) sfx('pop'); afterChange();
  },
  dGo(i) { i = +i; closeSheet(); const bx = i % NB, by = i / NB | 0; RD.anim = { fx: RD.cam.x, fy: RD.cam.y, fz: RD.cam.z, tx: bx * BS + BS / 2, ty: by * BS + BS / 2, tz: 1.15, t0: performance.now(), d: 900 }; },
  dRen(i) { modal(`<div class="burst">${ic('map')}</div><h2>Nom du quartier</h2><input class="txt" id="dName" maxlength="22" value="${esc(distName(+i))}"><div class="btns"><button class="btn gy" data-a="mClose">Annuler</button><button class="btn gr" data-a="dRenOk" data-p="${+i}">Renommer</button></div>`); setTimeout(() => { const e = $('#dName'); if (e) { e.focus(); e.select(); } }, 250); },
  dRenOk(i) { renameDist(+i, ($('#dName') || {}).value); closeModal(); toast('Nouveau nom : ' + distName(+i), 'map'); DCACHE.t = 0; renderSheet(); },
});

/* ---------- l'heure, la vitesse, le fil des habitants, suivre une voiture ---------- */
const SPG = ['<svg viewBox="0 0 16 16"><rect x="3" y="2" width="3.6" height="12" rx="1"/><rect x="9.4" y="2" width="3.6" height="12" rx="1"/></svg>', '<svg viewBox="0 0 16 16"><path d="M4 2l10 6-10 6z"/></svg>', '<svg viewBox="0 0 16 16"><path d="M1 3l7 5-7 5zM8 3l7 5-7 5z"/></svg>', '<svg viewBox="0 0 21 16"><path d="M0 3l7 5-7 5zM7 3l7 5-7 5zM14 3l7 5-7 5z"/></svg>'];
const avCol = n => `hsl(${[...(n || '?')].reduce((a, ch) => a + ch.charCodeAt(0) * 7, 0) % 360} 62% 46%)`;
function buildClock() {
  $('#clockW').innerHTML = SPG.map((s, k) => `<button class="sp" data-a="spd" data-p="${k}" aria-label="${['Pause', 'Vitesse normale', 'Vitesse x2', 'Vitesse x3'][k]}">${s}</button>`).join('') + '<span class="ck" id="clkT"></span><button class="fd" data-a="feed" aria-label="Ce que disent les habitants">' + ic('chat') + '<b class="badge hide" id="feedN"></b></button>';
  clkSig = ''; updClock();
}
let clkSig = '';
function updClock() {
  if (!$('#clkT')) return;
  const h = clkH(), night = h >= 20 || h < 6.5, sig = SIM.k + '|' + clkHM() + '|' + FEED.unread;
  if (sig === clkSig) return; clkSig = sig;
  document.querySelectorAll('#clockW .sp').forEach((b, k) => b.classList.toggle('on', k === SIM.k));
  $('#clockW').classList.toggle('paused', !SIM.k);
  $('#clkT').innerHTML = ic(night ? 'moon' : 'sun') + `<span>${SIM.k ? 'J' + clkDay() + ' · ' + clkHM() : 'Pause'}</span>`;
  const n = $('#feedN'); n.textContent = FEED.unread > 9 ? '9+' : FEED.unread; n.classList.toggle('hide', !FEED.unread);
  if (FOL.c) folPanel(FOL.c);
}
on('feed', m => {
  updClock();
  if (RD.mode.k !== 'view' || UI.cur || W.visit || document.body.classList.contains('radOn')) return;
  const e = $('#feedB');
  e.innerHTML = `<span class="av" style="background:${avCol(m.n)}">${esc(m.n[0])}</span><span class="tx"><b>${esc(m.n)}</b>${esc(m.x)}</span>`;
  e.classList.remove('hide', 'in'); void e.offsetWidth; e.classList.add('in');
  clearTimeout(UI.feedT); UI.feedT = setTimeout(() => e.classList.add('hide'), 7000);
});
VIEWS.feed = () => {
  FEED.unread = 0; setTimeout(updClock, 0);
  const L = (G.feed || []).slice().reverse();
  let s = `<button class="btn bl wide" data-a="folRand">${ic('car')}Suivre un habitant au hasard</button><p class="note">Tu peux aussi toucher n'importe quelle voiture dans la ville pour la suivre.</p>`;
  s += L.length ? L.map(m => `<div class="msg"><span class="av" style="background:${avCol(m.n)}">${esc(m.n[0])}</span><div class="tx"><b>${esc(m.n)}</b><small>Jour ${m.d} · ${m.h}</small><p>${esc(m.x)}</p></div></div>`).join('') : '<p class="note">Personne n\'a encore rien dit. Attends un peu…</p>';
  return { t: `Ce que disent les habitants<small>${esc(G.name)}</small>`, b: s, tall: 1 };
};
let folSig = '';
function folPanel(c, done) {
  const s = carStory(c), sig = s.n + s.why + s.to + (done ? 1 : 0); if (sig === folSig) return; folSig = sig;
  $('#fol').innerHTML = `<span class="av" style="background:${avCol(c.nm)}">${ic('car')}</span><div class="tx"><b>${esc(s.n)}</b><span>${done ? 'Est arrivé à destination !' : esc(s.why)}</span>${s.to ? `<small>${esc(s.to)}</small>` : ''}</div><button class="fb" data-a="folRand" aria-label="Suivre une autre voiture">${ic('car')}<span>Autre</span></button><button class="fb x" data-a="folStop" aria-label="Arrêter de suivre">✕</button>`;
  $('#fol').classList.remove('hide');
}
on('follow', c => { if (UI.cur) closeSheet(); clearTimeout(UI.folT); startFollow(c); folSig = ''; folPanel(c); sfx('pop'); });
on('followEnd', c => { clearTimeout(UI.folT); if (c) { folSig = ''; folPanel(c, 1); UI.folT = setTimeout(() => { if (!FOL.c) $('#fol').classList.add('hide'); }, 5000); } else $('#fol').classList.add('hide'); });
Object.assign(ACT, {
  spd(k) { SIM.k = +k; clkSig = ''; updClock(); if (!SIM.k) toast('Pause : la ville s\'arrête. Les usines continuent.', 'clock'); },
  feed() { openSheet('feed'); },
  folRand() { const c = randomCar(); if (!c) { toast('Aucune voiture en ville pour l\'instant.', 'car'); return; } emit('follow', c); },
  folStop() { stopFollow(); },
});
