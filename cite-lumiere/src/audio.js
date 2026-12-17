'use strict';
/* ================= Sons et musique (synthétisés, aucun fichier) ================= */
let AC = null, MG = null, MUS = null, NOISE = null;
function initAudio() {
  if (AC) { if (AC.state === 'suspended') AC.resume(); return; }
  try {
    AC = new (window.AudioContext || window.webkitAudioContext)();
    MG = AC.createGain(); MG.gain.value = .5; MG.connect(AC.destination);
    NOISE = AC.createBuffer(1, AC.sampleRate * .5, AC.sampleRate); const d = NOISE.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    if (G && G.set.mus) music(true);
  } catch (e) { AC = null; }
}
function tone(f, t0, dur, type, vol, f2, dest) {
  const o = AC.createOscillator(), g = AC.createGain();
  o.type = type || 'sine'; o.frequency.setValueAtTime(f, t0); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t0 + dur);
  g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(vol, t0 + .01); g.gain.exponentialRampToValueAtTime(.0001, t0 + dur);
  o.connect(g); g.connect(dest || MG); o.start(t0); o.stop(t0 + dur + .02);
}
function noise(t0, dur, vol, freq) {
  const s = AC.createBufferSource(), f = AC.createBiquadFilter(), g = AC.createGain();
  s.buffer = NOISE; f.type = 'lowpass'; f.frequency.value = freq || 1200;
  g.gain.setValueAtTime(vol, t0); g.gain.exponentialRampToValueAtTime(.0001, t0 + dur);
  s.connect(f); f.connect(g); g.connect(MG); s.start(t0); s.stop(t0 + dur);
}
const SFX = {
  tap: t => tone(880, t, .05, 'triangle', .08),
  pop: t => tone(520, t, .1, 'sine', .25, 980),
  coin: t => { tone(1318, t, .09, 'square', .07); tone(1760, t + .07, .22, 'square', .07); },
  build: t => { noise(t, .25, .35, 600); tone(140, t, .25, 'sine', .4, 60); tone(660, t + .12, .15, 'triangle', .12, 880); },
  done: t => { tone(660, t, .12, 'triangle', .15); tone(990, t + .1, .2, 'triangle', .15); },
  level: t => [523, 659, 784, 1047].forEach((f, i) => tone(f, t + i * .09, .35, 'triangle', .18)),
  rare: t => [784, 988, 1175, 1568].forEach((f, i) => tone(f, t + i * .06, .3, 'sine', .16)),
  err: t => tone(180, t, .2, 'sawtooth', .1, 120),
  road: t => noise(t, .06, .12, 2500),
  ship: t => { tone(196, t, .6, 'sawtooth', .07); tone(247, t, .6, 'sawtooth', .05); }
};
const lastS = {};
function sfx(n) {
  if (!AC || !G || !G.set.snd || !SFX[n]) return;
  const t = AC.currentTime; if (lastS[n] && t - lastS[n] < .05) return; lastS[n] = t;
  try { SFX[n](t); } catch (e) { }
}
/* musique douce : accords et arpèges qui tournent en boucle */
const CHORDS = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 349.2]];
function music(onOff) {
  if (!AC) return;
  if (!onOff) { if (MUS) { clearInterval(MUS.tm); MUS.g.gain.setTargetAtTime(0, AC.currentTime, .3); MUS = null; } return; }
  if (MUS) return;
  const g = AC.createGain(); g.gain.value = 0; g.connect(MG); g.gain.setTargetAtTime(.32, AC.currentTime, 1.5);
  const beat = 60 / 84 / 2; let step = 0, next = AC.currentTime + .1;
  MUS = { g, tm: setInterval(() => {
    if (document.hidden) return;
    while (next < AC.currentTime + .3) {
      const bar = Math.floor(step / 8) % CHORDS.length, ch = CHORDS[bar], s = step % 8;
      if (s === 0) { ch.forEach(f => tone(f / 2, next, beat * 8, 'triangle', .035, 0, g)); tone(ch[0] / 4, next, beat * 4, 'sine', .12, 0, g); }
      if (s === 4) tone(ch[0] / 4, next, beat * 3, 'sine', .08, 0, g);
      const arp = [0, 1, 2, 1, 2, 0, 2, 1][s];
      if (s % 2 === 0 || Math.random() < .5) tone(ch[arp] * 2, next, beat * 1.6, 'sine', .045, 0, g);
      next += beat; step++;
    }
  }, 100) };
}
document.addEventListener('visibilitychange', () => { if (!AC) return; if (document.hidden) AC.suspend(); else AC.resume(); });
