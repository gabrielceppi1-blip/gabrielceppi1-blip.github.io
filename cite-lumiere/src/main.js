'use strict';
/* ================= Démarrage ================= */
function boot() {
  buildBars();
  resize();
  const had = load();
  if (!had) { newGame(); save(true); }
  if (!G.bld.some(b => b.t === 'panneau')) { for (const [x, y] of [[22, 24], [22, 22], [19, 24]]) if (canPlace('panneau', x, y)) { addB('panneau', x, y, true); break; } }
  const away = catchUp();
  dailyCheck(); fillOrders(); if (!G.port.offers.length) portRefresh(true);
  const hall = G.bld.find(b => b.t === 'mairie');
  const [wx, wy] = t2w(hall.x + 1.5, hall.y + 2.5); RD.cam.x = wx; RD.cam.y = wy; RD.cam.z = 1; updScale();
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
  // les icônes dessinées sur les bâtiments (enseignes) une fois chargées
  Promise.all(Object.values(IMG).map(im => im.decode ? im.decode().catch(() => { }) : 0)).then(() => { clearSprites(); for (const k in PV) delete PV[k]; });
  const bootEl = $('#boot'); bootEl.style.opacity = 0; setTimeout(() => bootEl.remove(), 450);
  if (!had) setTimeout(askName, 500);
  else {
    if (away > 10 * 60000) setTimeout(() => toast('Bon retour, maire ! Tes usines ont travaillé pendant ton absence.', 'home'), 700);
    if (giftReady()) setTimeout(showGift, 900);
  }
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
fontsReady.then(boot).catch(e => { console.error(e); boot(); });
