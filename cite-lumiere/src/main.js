'use strict';
/* ================= Démarrage ================= */
// plein écran + portrait (si le téléphone le permet)
function goFull() {
  if (NAT) return;
  try {
    const d = document.documentElement, rq = d.requestFullscreen || d.webkitRequestFullscreen;
    if (rq && !document.fullscreenElement) { const r = rq.call(d, { navigationUI: 'hide' }); if (r && r.then) r.then(lockP, () => { }); }
  } catch (e) { }
}
function lockP() { try { const o = screen.orientation; if (o && o.lock) o.lock('landscape').catch(() => { }); } catch (e) { } setTimeout(resize, 300); }
document.addEventListener('fullscreenchange', () => setTimeout(resize, 120));
function boot() {
  buildBars();
  resize();
  const had = load();
  if (!had) { newGame(); save(true); }
  if (!G.bld.some(b => b.t === 'panneau')) { for (const [x, y] of [[22, 24], [22, 22], [19, 24]]) if (canPlace('panneau', x, y)) { addB('panneau', x, y, true); break; } }
  $('#bLbl').classList.toggle('off', G.set.lbl === 0);
  setQuality(G.set.gq && G.set.gq !== 'auto' ? G.set.gq : startQuality(), true);
  const away = catchUp();
  dailyCheck(); fillOrders(); if (!G.port.offers.length) portRefresh(true);
  const hall = G.bld.find(b => b.t === 'mairie'), home = { x: hall.x + 1, y: hall.y + 2.6, z: 1.55, rot: Math.PI / 4 };
  // accueil : on voit la vraie ville qui tourne derrière le titre
  RD.boot = true; document.body.classList.add('booting');
  Object.assign(RD.cam, { x: hall.x + 1, y: hall.y + 2, z: 2.1, rot: Math.PI / 4 - .9 }); updCam();
  updHUD();
  requestAnimationFrame(frame);
  setInterval(() => {
    const ch = tick();
    if (ch) afterChange(); else updHUD();
    if (UI.cur && tickTimers()) renderSheet();
  }, 400);
  setInterval(() => save(true), 15000);
  document.addEventListener('visibilitychange', () => { if (document.hidden) save(true); else { catchUp(); afterChange(); } });
  window.addEventListener('pagehide', () => save(true));
  const bootEl = $('#boot'), go = $('#bootGo');
  $('#bootLd').classList.add('hide'); go.classList.remove('hide'); bootEl.classList.add('live');
  go.addEventListener('click', () => {
    goFull(); initAudio(); sfx('pop');
    bootEl.style.opacity = 0; setTimeout(() => bootEl.remove(), 450);
    RD.boot = false; document.body.classList.remove('booting');
    let r0 = RD.cam.rot % (Math.PI * 2); if (r0 - home.rot > Math.PI) r0 -= Math.PI * 2; if (home.rot - r0 > Math.PI) r0 += Math.PI * 2;
    RD.anim = { fx: RD.cam.x, fy: RD.cam.y, fz: RD.cam.z, fr: r0, tx: home.x, ty: home.y, tz: home.z, tr: home.rot, t0: performance.now(), d: 1400 };
    if (!had) setTimeout(askName, 500);
    else {
      if (away > 10 * 60000) setTimeout(() => toast('Bon retour, maire ! Tes usines ont travaillé pendant ton absence.', 'home'), 700);
      if (giftReady()) setTimeout(showGift, 900);
    }
  }, { once: true });
  if (NAT) {
    NAT.onBack = () => { if ($('#modal').classList.contains('on')) closeModal(); else if (UI.cur) closeSheet(); else if (RD.mode.k !== 'view') endMode(); else if (W.visit) endVisit(); else NAT.exit && NAT.exit(); };
    NAT.onPause = () => save(true);
    NAT.onResume = () => { catchUp(); afterChange(); };
    if (NAT.restore) NAT.ready && NAT.ready.then(() => NAT.restore(id => { if (id === 'starter' && G.shop.starter) return false; grantProduct(id); afterChange(); return true; }));
  }
  NET.init().then(okNet => { if (okNet) toast('Connecté au monde en ligne !', 'wifi'); });
  document.addEventListener('pointerdown', initAudio, { once: true });
  window.CITE = { G: () => G, W, CITY, RD, tick, recalc, save };
}
const fontsReady = document.fonts && document.fonts.ready ? Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 2500))]) : Promise.resolve();
Promise.all([fontsReady, Promise.race([PHOTO.ready, new Promise(r => setTimeout(r, 3000))]), Promise.race([ASSET.ready, new Promise(r => setTimeout(r, 6000))]), Promise.race([KIT.ready, new Promise(r => setTimeout(r, 6000))])]).then(boot).catch(e => { console.error(e); boot(); });
