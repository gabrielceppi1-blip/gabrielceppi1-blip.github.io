(() => {
  // banc/src/monde.js
  var bytes = (n) => window.FICHIERS[n];

  // banc/src/affiche.js
  var F = window.FICHIERS ?? {};
  var esc = (t) => String(t).replace(/[&<>"]/g, (m2) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[m2]);
  function grand(t, { s = 36, b = 345, cl: cl2 = "", st = "" } = {}) {
    t = String(t);
    const w = 78;
    return `<h1 class="a-grand ${cl2}" style="--t:${s};--b:${b};font-stretch:${w.toFixed(0)}%;${st}">${esc(t)}</h1>`;
  }
  var neuf = (o) => o?.neuf ? '<i class="a-neuf"></i>' : "";
  var cl = (o, x = "") => [x, o?.ici ? "ici" : "", o?.hors ? "hors" : ""].filter(Boolean).join(" ");
  var lien = (t, d = "", cls = "") => `<button class="a-lien ${cls}" ${d}>${t}</button>`;
  var mots = (L, cls = "") => `<nav class="a-mots ${cls}">${L.map(([t, d, o]) => `<button class="a-moyen ${cl(o)}" ${d}><span>${t}</span>${o?.note ? `<small>${o.note}</small>` : ""}${neuf(o)}</button>`).join("")}</nav>`;
  var RAW = `
body.affiche #menu,body.affiche #cherche{--os:#f3e9e2;--mauve:#c6b3c1;--braise:#ffb48f;--nuit:#120a16;--m:96u;--hh:118u;--ac:#ef6a3c;--acn:#fff8ee;--ac2:rgba(239,106,60,.2);--fd:transparent;--fd2:transparent;--li:transparent;--tx:var(--os);--gr:var(--mauve);--ok:#cfe0a4;--no:#ff8d6e;--titre:Affiche,"Segoe UI",sans-serif;--texte:Affiche,"Segoe UI",sans-serif;color:var(--os);font:500 24u/1.35 Affiche,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
body.affiche #menu *{text-transform:none!important;border-radius:0}body.affiche #menu .ombre{background:linear-gradient(rgba(20,10,26,.86),rgba(20,10,26,.42) 11%,transparent 24%),linear-gradient(0deg,rgba(14,7,17,.94),rgba(14,7,17,.74) 17%,rgba(14,7,17,.18) 34%,transparent 46%),linear-gradient(90deg,rgba(20,10,26,.62),rgba(20,10,26,.30) 32%,transparent 56%)}
body.affiche #menu:has(.a-fond) .ombre,body.affiche #menu:has(.a-ombre) .ombre,body.affiche #menu:has(.a-ombre) .sombre{display:none}body.affiche #menu .sombre{background:rgba(16,8,20,.84)}
#menu .a-ombre{position:absolute;inset:0;pointer-events:none;background:linear-gradient(rgba(20,10,26,.80),rgba(20,10,26,.36) 11%,transparent 22%),linear-gradient(0deg,rgba(14,7,17,.80),rgba(14,7,17,.36) 18%,transparent 32%)}#menu .a-ombre.forte{background:rgba(16,8,20,.84)}
#menu .a-fond{display:none}#menu .a-scene{position:absolute;inset:0;pointer-events:none;overflow:hidden}#menu .a-plan{position:absolute;inset:0;opacity:0;transition:opacity .35s ease;will-change:opacity}#menu .a-plan.la{opacity:1}#menu .a-plan img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform-origin:62% 45%}#menu .a-plan.la .loin{animation:a_loin 26s cubic-bezier(.3,0,.5,1) infinite alternate}#menu .a-plan.la .pres{animation:a_pres 26s cubic-bezier(.3,0,.5,1) infinite alternate}@keyframes a_loin{to{transform:scale(1.03)}}@keyframes a_pres{to{transform:scale(1.05)}}@media(prefers-reduced-motion:reduce){#menu .a-plan img{animation:none!important}}
/* the enormous word, printed and worn */
#menu .a-grand{position:absolute;left:96u;margin:0;font-family:Affiche;font-weight:700;font-size:calc(var(--t)*var(--u));font-stretch:75%;letter-spacing:-.012em;line-height:.8;white-space:nowrap;color:#fff8ee;z-index:3;padding:0;pointer-events:none;text-shadow:0 0 14u rgba(18,8,20,.85),0 0 4u rgba(18,8,20,.5)}
#menu .a-grand{bottom:calc((var(--b) - 8)*var(--u))}
#menu .a-moyen{font-family:Affiche;font-weight:700;font-stretch:78%;letter-spacing:-.012em;font-size:46u;line-height:1.18}#menu .a-voix{color:var(--mauve)}#menu .a-nb{font-weight:700;color:var(--os)}
#menu :is(.a-voix,.a-ligne,.a-bas,.a-suite,.a-lien,.a-objets){text-shadow:0 0 12u rgba(18,8,20,.7),0 1u 3u rgba(18,8,20,.45)}
#menu .a-neuf{display:inline-block;width:9u;height:9u;margin-left:8u;border-radius:50%!important;background:#ff6a35;vertical-align:.42em;box-shadow:0 0 8u rgba(255,106,53,.8)}
/* paint: pulled from left to right */
@keyframes a_tire{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
#menu .a-mots{position:absolute;z-index:3;left:96u;top:126u;display:flex;flex-direction:column;align-items:flex-start}#menu .a-mots button{position:relative;padding:0 14u 0 0;color:#e8dbd8;text-shadow:0 0 22u rgba(16,8,18,.8),0 0 5u rgba(16,8,18,.35);white-space:nowrap}#menu .a-mots button>*{position:relative}#menu .a-mots small{font:500 24u/1 Affiche;letter-spacing:0;margin-left:16u;color:#dccbd2}
#menu .a-mots button::before{content:"";position:absolute;left:-34u;right:-46u;top:4%;bottom:2%;background:var(--p-mot) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}#menu .a-mots button:is(:hover,.ici)::before,#menu.clavier .a-mots button:focus::before{clip-path:inset(0)}#menu .a-mots button:not(.ici)::before{opacity:.55}#menu.clavier .a-mots .ici:focus::before{filter:brightness(1.3)}#menu .a-mots .a-tire::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-mots button:is(:hover,.ici,:focus){color:#fff8ee}#menu .a-mots .ici small{color:#ffe3d2}#menu .a-mots .hors{opacity:.5}
#menu .a-action{position:relative;padding:9u 62u 11u 30u!important;margin-left:-30u;color:#fff8ee;background:none;white-space:nowrap;text-shadow:0 0 10u rgba(60,10,0,.4)}#menu .a-action span{position:relative}#menu .a-action::before{content:"";position:absolute;inset:0;background:var(--p-long) 0 0/100% 100%;transition:filter .15s}#menu .a-action:hover::before,#menu.clavier .a-action:focus::before{filter:brightness(1.28)}#menu.clavier .a-action:focus::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-action[disabled]{opacity:.45;cursor:default}
#menu .a-lien{position:relative;color:var(--braise);font-weight:600;white-space:nowrap}#menu .a-lien:hover{color:#fff}
#menu .a-ligne{display:flex;gap:34u;white-space:nowrap}#menu .a-ligne button{position:relative;color:#dccfd3;white-space:nowrap}#menu .a-ligne button:hover{color:#fff}#menu .a-ligne .ici{color:#fff;font-weight:700}
#menu :is(.a-ligne button,.a-lien,.a-mince)::after{content:"";position:absolute;left:-6u;right:-16u;top:88%;height:12u;background:var(--p-fin) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1);pointer-events:none}#menu :is(.a-ligne button,.a-lien,.a-mince):hover::after,#menu .a-ligne .ici::after,#menu.clavier :is(.a-ligne button,.a-lien,.a-mince):focus::after{clip-path:inset(0)}#menu .a-ligne .a-tire::after{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu.clavier :is(.a-ligne button,.a-lien,.a-mince):focus{color:#fff}
/* cut-out objects standing in the picture */
#menu .a-objets{display:flex;gap:48u;align-items:flex-end;overflow-x:auto;overflow-y:hidden;scrollbar-width:none!important;padding:10u 40u 14u 26u}#menu .a-objets button{position:relative;flex:none;display:flex;flex-direction:column;align-items:center;color:#dccfd3;font-weight:500;white-space:nowrap}#menu .a-objets .a-im{position:relative;display:grid;place-items:center;height:84u;min-width:150u}#menu .a-objets img{position:relative;max-width:190u;max-height:74u;filter:brightness(1.4) drop-shadow(0 6u 8u rgba(10,4,12,.6))}#menu .a-objets b{font-weight:500}#menu .a-objets small{font-size:20u;line-height:1.2;color:var(--mauve)}
#menu .a-objets .a-im::before{content:"";position:absolute;left:-22u;right:-30u;top:8u;bottom:4u;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}#menu .a-objets button:is(:hover,.ici) .a-im::before,#menu.clavier .a-objets button:focus .a-im::before{clip-path:inset(0)}#menu .a-objets button:not(.ici) .a-im::before{opacity:.5}#menu .a-objets .a-tire .a-im::before{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}#menu .a-objets :is(.ici,:hover){color:#fff}#menu .a-objets .ici b{font-weight:700}#menu .a-objets .hors img{filter:brightness(.35) saturate(.3)}#menu .a-objets .hors b{color:var(--mauve)}
/* under the word, and the foot of the poster */
#menu .a-suite{position:absolute;z-index:3;left:96u;bottom:232u;display:flex;align-items:center;gap:32u;white-space:nowrap}#menu .a-bas{position:absolute;z-index:3;left:96u;right:96u;bottom:50u;display:flex;justify-content:space-between;gap:40u;line-height:1.35}#menu .a-bas>div{min-width:0}#menu .a-bas h4{font:500 24u/1.35 Affiche!important;letter-spacing:0!important;color:var(--mauve)!important}#menu .a-bas p{margin:0;font:inherit;color:var(--os);white-space:nowrap}#menu .a-bas p i{color:var(--mauve);margin-left:.4em;font-style:normal}#menu .a-bas b{font-weight:700}
`;
  var AFFICHE_CSS = RAW.replace(/(-?\d*\.?\d+)u\b/g, "calc($1*var(--u))");
  function installe() {
    const s = document.createElement("style");
    s.textContent = AFFICHE_CSS;
    document.head.append(s);
    document.body.classList.add("affiche");
    const quand = (n, f) => {
      if (!F[n]) return;
      if (F[n].attend) F[n].attend.then(() => f(bytes(n)), () => {
      });
      else try {
        f(bytes(n));
      } catch {
      }
    };
    quand("police_bricolage.woff2", (b) => {
      const q2 = new FontFace("Affiche", b, { weight: "200 800", stretch: "75% 100%" });
      q2.load().then(() => document.fonts.add(q2), () => {
      });
    });
    const data = (b) => {
      let t = "";
      for (let i = 0; i < b.length; i += 8192) t += String.fromCharCode(...b.subarray(i, i + 8192));
      return `url(data:image/webp;base64,${btoa(t)})`;
    };
    for (const [v, n] of [["--usure", "aff_usure"], ["--p-mot", "aff_trait_mot"], ["--p-long", "aff_trait_long"], ["--p-fin", "aff_trait_fin"]]) quand(n + ".webp", (b) => document.documentElement.style.setProperty(v, data(b)));
  }

  // banc/src/autour.js
  var u = (t) => t.replace(/(-?\d*\.?\d+)u\b/g, "calc($1*var(--u))");
  var esc2 = (t) => String(t ?? "").replace(/[&<>"]/g, (m2) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[m2]);
  var F2 = window.FICHIERS ?? {};
  var HORS = ":is(#ecran,#entree,#cherche,#zs)";
  var A = "body.affiche #menu ";
  var doux = (t) => String(t ?? "").split(" · ").map((m2, i) => m2 === "XP" || m2 !== m2.toUpperCase() || !/\p{L}/u.test(m2) ? m2 : i ? m2.toLowerCase() : m2[0] + m2.slice(1).toLowerCase()).join(", ").replace(/battle royale/i, "Battle Royale");
  var RAW2 = `
@keyframes at_monte{from{opacity:0;transform:translateY(14u)}}@keyframes at_vient{from{opacity:0}}@keyframes at_loin{to{transform:scale(1.05)}}@keyframes at_long{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
/* ---- options ---- */
${A}.at-nuit{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(15,8,19,.62),rgba(15,8,19,.34) 36%,rgba(15,8,19,.80) 56%,rgba(15,8,19,.88))}
${A}.at-mots{top:122u}${A}.at-retour{position:absolute;z-index:6;left:96u;top:46u}
${A}.opt.at-opt{left:auto;right:76u;top:112u;bottom:56u;width:1010u;padding:0 20u 40u 0;background:none;border:0;scrollbar-width:thin;scrollbar-color:rgba(239,106,60,.75) transparent;-webkit-mask:linear-gradient(transparent,#000 22u,#000 calc(100% - 60u),transparent);mask:linear-gradient(transparent,#000 22u,#000 calc(100% - 60u),transparent)}
${A}.at-opt h4{padding:34u 0 8u;font:700 46u/1.1 Affiche;font-stretch:78%;letter-spacing:-.012em;color:var(--os)}${A}.at-opt h4:first-child{padding-top:18u}
${A}.at-opt .rg{min-height:58u;gap:30u;padding:8u 0;border-top:1px solid rgba(243,233,226,.15);font-size:24u;line-height:1.25;color:#e8dbd8}${A}.at-opt h4+.rg{border-top:0}${A}.at-opt .rg:hover{background:none;color:#fff}
${A}.at-opt .rg em{width:96u;font-weight:700;color:var(--os)}${A}.at-opt .rg em.l{width:auto;font-weight:500;color:var(--mauve)}
${A}.at-opt .rg input[type=range]{width:360u;height:34u;cursor:pointer;background:var(--p-fin) 0 50%/calc(var(--v,50)*1%) 24u no-repeat,linear-gradient(rgba(243,233,226,.24),rgba(243,233,226,.24)) 0 50%/100% 2u no-repeat}${A}.at-opt input[type=range]::-webkit-slider-thumb{width:9u;height:32u;border-radius:5u;background:#fff3e6;box-shadow:0 0 10u rgba(20,8,20,.7)}${A}.at-opt input[type=range]::-moz-range-thumb{width:9u;height:32u;border-radius:5u;background:#fff3e6}${A}.at-opt .rg input:hover::-webkit-slider-thumb{background:#fff}
${A}.at-opt .ch{gap:0 30u;flex-wrap:nowrap}${A}.at-opt .ch button,${A}.at-opt .tc{position:relative;min-width:0;height:auto;margin:0;padding:3u 0!important;background:none;border:0!important;font-weight:500;font-size:24u;color:#cdbcc8!important;white-space:nowrap}${A}.at-opt .ch button:hover{color:#fff!important}
${A}.at-opt .ch .ici{background:none!important;color:#fff!important;font-weight:700}${A}.at-opt :is(.ch,.rg) button::after{content:"";position:absolute;left:-7u;right:-14u;top:82%;height:12u;background:var(--p-fin) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1);pointer-events:none}${A}.at-opt .ch .ici::after{clip-path:inset(0)}${A}.at-opt .ch .a-tire::after{animation:a_tire .25s cubic-bezier(.2,.7,.2,1)}
${A}.at-opt .ch button:only-child{color:var(--braise)!important;font-weight:600}${A}.at-opt .ch button:only-child:hover{color:#fff!important}
${A}.at-opt .tc{padding:2u 0 3u 16u!important;font-weight:700;color:#fff!important;text-align:right!important}${A}.at-opt .tc:hover{color:var(--braise)!important}${A}.at-opt .tc.chg{color:var(--braise)!important}${A}.at-opt .tc::before{content:"";position:absolute;z-index:-1;left:-14u;right:-26u;top:-1u;bottom:-3u;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}${A}.at-opt .tc.att::before{clip-path:inset(0)}${A}.at-opt .tc.att{color:#fff8ee!important}${A}.at-opt .rg{position:relative;z-index:0}
body.affiche #menu.clavier .at-opt :is(.ch,.rg) button:focus{outline:0;color:#fff!important}body.affiche #menu.clavier .at-opt :is(.ch,.rg) button:focus::after{clip-path:inset(0);filter:brightness(1.35)}body.affiche #menu.clavier .at-opt input[type=range]:focus{outline:0}body.affiche #menu.clavier .at-opt input[type=range]:focus::-webkit-slider-thumb{background:#ff8a55;box-shadow:0 0 0 5u rgba(239,106,60,.35)}
${A}.at-opt .rg input[type=text]{flex:none;padding:4u 0 6u;background:none;border:0;border-bottom:3u solid rgba(243,233,226,.38);font:600 28u/1.2 Affiche;outline:0}${A}.at-opt .rg input[type=text]:focus{border-color:var(--ac)}${A}.at-opt .id{font:700 26u/1.2 Affiche;letter-spacing:.02em}${A}.at-opt .cred{padding:18u 0 60u;font:500 22u/1.55 Affiche;color:var(--mauve)}${A}.at-opt .cred :is(b,h4){color:var(--os)}${A}.at-opt .cred a{color:var(--braise)}${A}.at-opt .cred :is(p,div,li,ul,section){background:none;border:0}
${A}.aide{z-index:3;left:96u;right:auto;top:640u;width:690u;max-height:400u;padding:0;background:none;border:0;overflow:visible;animation:at_vient .25s}${A}.aide h3{font:700 46u/1.15 Affiche;font-stretch:78%;letter-spacing:-.012em;color:var(--os)}${A}.aide p{margin:4u 0 0;font:500 24u/1.32 Affiche;color:#d9cbd6}
${A}.aide .vue{position:absolute;left:0;bottom:calc(100% + 330u);display:none}${A}.aide:has(.vue) .vue{display:block;position:relative;left:-30u;bottom:auto;width:640u;height:150u;margin:0 0 6u;filter:saturate(.8);-webkit-mask:var(--p-long) 0 0/100% 100%;mask:var(--p-long) 0 0/100% 100%}${A}.aide:has(.vue){display:flex;flex-direction:column}${A}.aide .vue{order:-1}
/* ---- pause and death ---- */
${A}.at-ombre{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(18,9,23,.93),rgba(18,9,23,.70) 34%,rgba(18,9,23,.10) 72%,rgba(18,9,23,.18)),linear-gradient(0deg,rgba(14,7,17,.82),transparent 34%)}${A}.at-ombre.large{background:linear-gradient(90deg,rgba(18,9,23,.93),rgba(18,9,23,.70) 40%,rgba(18,9,23,.78) 62%,rgba(18,9,23,.90)),linear-gradient(0deg,rgba(14,7,17,.72),transparent 34%)}
${A}.at-quoi{position:absolute;left:96u;top:50u;color:var(--mauve);font-size:24u;text-shadow:0 0 12u rgba(18,8,20,.8)}${A}.at-dit{position:absolute;z-index:3;left:96u;top:800u;max-width:920u;margin:0;font:500 24u/1.4 Affiche;color:var(--os);text-shadow:0 0 12u rgba(18,8,20,.8)}
${A}.at-pause .a-mots button{padding-top:2u;padding-bottom:2u}body.affiche #menu.attend .at-pause .ici{filter:saturate(.3);cursor:progress}
${A}.at-classes{position:absolute;z-index:3;right:96u;top:122u;width:700u;text-shadow:0 0 12u rgba(18,8,20,.7)}${A}.at-classes h4{font:500 24u/1.35 Affiche;letter-spacing:0;color:var(--mauve);margin-bottom:14u;white-space:nowrap}${A}.at-classes button{position:relative;display:grid;grid-template-columns:1fr 330u;align-items:center;width:100%;height:112u;color:#e8dbd8}${A}.at-classes button>*{position:relative}${A}.at-classes b{display:block}${A}.at-classes small{display:block;font:500 24u/1.2 Affiche;color:#d3c2cd}${A}.at-classes img{justify-self:end;max-width:300u;height:104u;object-fit:contain;filter:brightness(1.35) drop-shadow(0 8u 10u rgba(10,4,12,.6))}
${A}.at-classes button::before{content:"";position:absolute;left:-40u;right:-30u;top:6u;bottom:0;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .25s cubic-bezier(.2,.7,.2,1)}${A}.at-classes button.ici::before{clip-path:inset(0)}${A}.at-classes button:not(.ici):hover::before,body.affiche #menu.clavier .at-classes button:focus::before{clip-path:inset(0);opacity:.55}body.affiche #menu.clavier .at-classes button.ici:focus::before{opacity:1;filter:brightness(1.25)}${A}.at-classes .ici{color:#fff}${A}.at-classes .ici small{color:#ffe3d2}
${A}.at-lieu{position:absolute;inset:0;background:#150b1a center/cover;animation:at_vient .35s both}${A}.at-lieu::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(14,7,17,.95),rgba(14,7,17,.62) 26%,rgba(20,10,26,.10) 60%,rgba(20,10,26,.55)),linear-gradient(90deg,rgba(30,10,22,.72),rgba(30,10,22,.20) 55%,transparent)}
/* ---- the big screens of a match ---- */
body.affiche ${HORS}{text-shadow:none}
body.affiche #ecran{color:var(--os);text-shadow:none}body.affiche #ecran .fd{inset:0;transform-origin:62% 42%;background-color:#150b1a;animation:at_loin 14s ease-out both}body.affiche #ecran .vo{background:linear-gradient(0deg,rgba(14,7,17,.95),rgba(14,7,17,.58) 26%,rgba(20,10,26,.06) 56%,rgba(20,10,26,.50)),linear-gradient(90deg,rgba(20,10,26,.60),transparent 58%)}
body.affiche #ecran.mort{text-align:left}body.affiche #ecran.mort .vo{background:linear-gradient(0deg,rgba(14,7,17,.88),rgba(14,7,17,.30) 34%,transparent 62%),radial-gradient(ellipse at center,transparent 36%,rgba(92,18,12,.62))}
body.affiche #ecran:is(.mort,.gagne,.perdu,.debut) h1.a-grand,body.affiche #entree h1.a-grand,body.affiche #cherche h1.a-grand{margin:0;color:#fff8ee;text-transform:none;font-size:calc(var(--t)*var(--u))}#ecran .a-grand,#entree .a-grand{animation:at_monte .5s .08s both}#ecran .at-haut,#entree .at-haut,#cherche .at-haut{position:absolute;left:96u;top:50u;font-size:46u;line-height:1.1;text-shadow:0 0 16u rgba(18,8,20,.8);animation:at_vient .4s both}
#ecran .at-dits{position:absolute;left:96u;right:96u;top:778u;text-shadow:0 0 12u rgba(18,8,20,.8);animation:at_monte .45s .2s both}body.affiche #ecran .at-dits p{margin:0 0 4u;max-width:1300u;font:500 24u/1.35 Affiche;color:var(--mauve);animation:none}body.affiche #ecran .at-dits p.a-moyen{font:700 46u/1.18 Affiche;font-stretch:78%;color:var(--os)}
#ecran .at-chi{position:absolute;left:96u;bottom:64u;display:flex;gap:90u;animation:at_monte .45s .4s both;text-shadow:0 0 12u rgba(18,8,20,.8)}#ecran .at-chi b{display:block}#ecran .at-chi span{color:var(--mauve)}
#ecran .at-suite{position:absolute;right:96u;bottom:64u;color:var(--mauve);text-shadow:0 0 12u rgba(18,8,20,.8)}body.affiche #ecran .a-relance{position:absolute;right:82u;bottom:120u;margin:0;font-size:60u;pointer-events:auto;cursor:pointer;text-align:left}body.affiche #ecran .a-relance b{margin-left:20u;font-size:32u;font-weight:600;position:relative;color:#ffe3d2}
body.affiche #ecran .bar{left:96u;right:auto;bottom:34u;width:calc(100vw - 192u)!important;height:16u;background:var(--p-fin) 0 0/100% 100%;animation-name:at_long}
/* ---- the search ---- */
body.affiche #cherche{background:none}#cherche .at-im::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,9,23,.84),rgba(18,9,23,.40) 40%,rgba(18,9,23,.42) 54%,rgba(18,9,23,.90) 80%,rgba(18,9,23,.94)),linear-gradient(0deg,rgba(14,7,17,.92),rgba(14,7,17,.50) 27%,transparent 46%)}body.affiche #cherche :is(.at-im,.at-im i){position:absolute;inset:0}#cherche .at-im{z-index:-1}body.affiche #cherche{isolation:isolate}#cherche .at-im i{background:center/cover;filter:saturate(.75) brightness(.82) sepia(.14);animation:at_vient .35s both}#cherche .at-im i>b{position:absolute;inset:0;background:inherit;animation:at_loin 20s ease-out both}
#cherche .at-haut em{margin-left:16u;font:500 24u/1 Affiche;letter-spacing:0;color:var(--mauve)}body.affiche #cherche .cca{display:block;width:auto;height:auto;margin:0;padding:0;border:0;background:none;overflow:visible}body.affiche #cherche .cca::before{display:none}body.affiche #cherche .cca :is(b,span){font:500 24u/1.35 Affiche}body.affiche #cherche .cca b{font-weight:700}body.affiche #cherche .cno{min-width:0;font:inherit;white-space:pre}body.affiche #cherche .cte{margin:0;padding:0;border:0;color:var(--mauve);font-size:24u}body.affiche #cherche .cpt{margin:0;font:inherit;color:var(--mauve)}#cherche .at-ou{position:absolute;left:96u;top:112u;text-shadow:0 0 12u rgba(18,8,20,.8)}#cherche .at-ou b{display:block;font-weight:600;color:var(--os)}#cherche .at-ou span{color:var(--mauve)}#cherche .at-ou.sort b{animation:at_monte .35s both}
#cherche .at-trait{position:absolute;left:78u;top:772u;width:1010u;height:46u;background:var(--p-long) 0 0/100% 100%;clip-path:inset(0 calc(100% - 100%*var(--k,0)) 0 0);transition:clip-path .45s cubic-bezier(.2,.7,.2,1)}#cherche .at-bas{position:absolute;left:96u;top:838u;text-shadow:0 0 12u rgba(18,8,20,.8);color:var(--mauve)}#cherche .at-bas p{margin:0}body.affiche #cherche .cte b{margin-left:10u;color:var(--os);font-size:24u;font-weight:700}
body.affiche #cherche button{left:96u;bottom:64u;display:flex;align-items:baseline;gap:14u;height:auto;padding:0;background:none;border:0;color:var(--braise);font:600 24u/1.35 Affiche;letter-spacing:0}body.affiche #cherche button:is(:hover,:focus-visible){background:none;color:#fff}body.affiche #cherche button kbd{padding:0;background:none;color:var(--mauve);font:500 24u/1.35 Affiche}
body.affiche #cherche .cro{right:96u;top:50u;width:auto;display:flex;flex-direction:column;gap:34u;text-shadow:0 0 12u rgba(18,8,20,.8)}body.affiche #cherche .cro h4{display:block;margin:0 0 6u;padding:0;border:0;font:500 24u/1.35 Affiche;letter-spacing:0;color:var(--mauve)}body.affiche #cherche .cro .cli{display:grid;grid-template-columns:auto;grid-auto-flow:row;gap:0}body.affiche #cherche .cro .cli.n60{grid-auto-flow:column;grid-template-rows:repeat(20,auto);column-gap:44u}body.affiche #cherche .cro .cli i{height:auto;min-width:210u;padding:0;background:none;font:500 24u/1.62 Affiche;color:var(--os);overflow:visible}body.affiche #cherche .cro .gd i{font:700 38u/1.24 Affiche;font-stretch:78%;min-width:300u}body.affiche #cherche .cro .cli i.v::before{content:"place libre";color:rgba(198,179,193,.34);font-weight:500}body.affiche #cherche .cro .cli i.moi{background:none;color:var(--braise);font-weight:700}body.affiche #cherche .cro .cli i.ok{animation:at_vient .3s both}
/* ---- the picture of the place ---- */
body.affiche #entree{background:#150b1a}body.affiche #entree .evu.la{animation:at_loin 14s ease-out both}body.affiche #entree .eom{background:linear-gradient(0deg,rgba(14,7,17,.95),rgba(14,7,17,.55) 27%,rgba(20,10,26,.05) 56%,rgba(20,10,26,.55)),linear-gradient(90deg,rgba(20,10,26,.55),transparent 56%)}
#entree .at-dits{position:absolute;left:96u;right:96u;top:778u;text-shadow:0 0 12u rgba(18,8,20,.8);animation:at_monte .5s .18s both}#entree .at-dits p{margin:6u 0 0;max-width:1300u;color:#d9cbd6}#entree .at-haut em{margin-left:16u;font:500 24u/1 Affiche;letter-spacing:0;color:var(--mauve)}
body.affiche #entree .eba{left:78u;right:78u;bottom:58u;height:40u;background:none;overflow:visible}body.affiche #entree .eba::before{content:"";position:absolute;left:18u;right:18u;top:50%;height:2u;background:rgba(243,233,226,.18)}body.affiche #entree .eba i{position:relative;overflow:hidden;background:var(--p-long) 0 0/100% 100%}
/* ---- the room of the zombies ---- */
body.affiche #zs{--r:#ef6a3c;--v:#cfe0a4;--g:var(--mauve);background:#150b1a}body.affiche #zs.vif{background:none}body.affiche #zs .fond{filter:saturate(.72) brightness(.80) sepia(.16)}body.affiche #zs .ombre{background:linear-gradient(90deg,rgba(18,9,23,.90),rgba(18,9,23,.42) 40%,rgba(18,9,23,.12) 62%,rgba(18,9,23,.62)),linear-gradient(0deg,rgba(14,7,17,.86),transparent 38%,transparent 80%,rgba(20,10,26,.55))}
#zs button:focus-visible{outline:0!important}#zs .a-mots button:focus-visible::before{clip-path:inset(0)}#zs .at-ret{position:absolute;z-index:4;left:96u;top:46u}#zs .at-ret:focus-visible{color:#fff!important}
#zs .at-vues,#zs .at-vues i{position:absolute;inset:0}#zs .at-vues i{background:center/cover;opacity:0;transition:opacity .35s;filter:saturate(.72) brightness(.86) sepia(.16)}#zs .at-vues i.la{opacity:1}#zs .at-vues::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,9,23,.80),rgba(18,9,23,.20) 46%,transparent),linear-gradient(0deg,rgba(14,7,17,.92),rgba(14,7,17,.35) 34%,transparent 56%,rgba(20,10,26,.50))}#zs .at-mot{opacity:0;transition:opacity .3s}#zs .at-mot.la{opacity:1}
#zs .at-phrase{position:absolute;z-index:3;left:96u;top:816u;max-width:1100u;margin:0;font:500 24u/1.4 Affiche;color:var(--os);text-shadow:0 0 12u rgba(18,8,20,.8)}#zs .at-phrase b{display:block;font:700 46u/1.2 Affiche;font-stretch:78%;letter-spacing:-.012em}#zs .at-phrase span{color:var(--mauve)}
#zs .at-bots{display:flex;align-items:baseline;gap:18u;font-size:46u;color:#e8dbd8;text-shadow:0 0 22u rgba(16,8,18,.8)}#zs .at-bots button{padding:0 10u!important;color:var(--braise)!important;font-weight:700}#zs .at-bots button::before{display:none}#zs .at-bots button:hover{color:#fff!important}
body.affiche #zs form{align-items:baseline;gap:26u}body.affiche #zs input{flex:none;width:340u;height:auto;padding:2u 0 4u;background:none;border-bottom:3u solid rgba(243,233,226,.4);font:700 40u/1.2 Affiche;letter-spacing:.14em;outline:0!important}body.affiche #zs input:focus{border-color:#ef6a3c}body.affiche #zs input::placeholder{color:#a08d9c;font-weight:500;font-size:28u}body.affiche #zs form button{padding:0!important;background:none!important;color:var(--braise);font-weight:700!important;font-size:30u}
#zs .at-gens{position:absolute;z-index:3;right:96u;top:122u;text-shadow:0 0 14u rgba(18,8,20,.85)}#zs .at-gens h4{margin:0 0 8u;font:500 24u/1.35 Affiche;color:var(--mauve)}#zs .at-gens p{display:flex;align-items:baseline;gap:16u;margin:0;font-size:46u}#zs .at-gens p i{flex:none;width:12u;height:12u;border-radius:50%!important;background:var(--h,transparent);align-self:center}#zs .at-gens p :is(small,em){font:500 24u/1 Affiche;letter-spacing:0;color:var(--mauve)}#zs .at-gens p em{color:var(--braise)}#zs .at-gens .pret em{color:var(--v);font-weight:700}#zs .at-gens .vide{color:rgba(243,233,226,.48)}
body.affiche #zs .rec{right:96u;top:122u;width:760u;padding:0;background:none;border:0;text-shadow:0 0 12u rgba(18,8,20,.9)}body.affiche #zs:has(.rec) .ombre{background:linear-gradient(90deg,rgba(18,9,23,.90),rgba(18,9,23,.55) 40%,rgba(18,9,23,.84) 62%,rgba(18,9,23,.90)),linear-gradient(0deg,rgba(14,7,17,.86),transparent 38%)}body.affiche #zs .rec h3{margin:0 0 10u;font:700 46u/1.2 Affiche;font-stretch:78%;letter-spacing:-.012em}body.affiche #zs :is(td,th){padding:9u 0 9u 26u;font-size:24u;border-color:rgba(243,233,226,.16)}body.affiche #zs :is(td,th):first-child{padding-left:0;color:var(--os)}body.affiche #zs th{font-weight:500;color:var(--mauve)!important}body.affiche #zs .rec p{font-size:22u;color:var(--mauve)}
/* ---- the scoreboard ---- */
body.affiche #tableau{width:min(1500u,96vw);padding:44u 90u 56u;background:radial-gradient(ellipse 58% 62% at 50% 50%,rgba(16,8,20,.92),rgba(16,8,20,.84) 62%,rgba(16,8,20,.46) 84%,transparent);border:0;color:#f3e9e2;font:500 24u/1.3 Affiche,sans-serif;text-shadow:0 1u 6u rgba(12,5,14,.8)}body.affiche #tableau h3{padding:0 0 18u;border:0;font:700 46u/1.1 Affiche;font-stretch:78%;letter-spacing:-.012em}body.affiche #tableau .eq{gap:0 90u}body.affiche #tableau .eq.un{max-width:900u}
body.affiche #tableau ol{padding:0}body.affiche #tableau :is(ol.nous,ol.eux){border:0}body.affiche #tableau li{position:relative;grid-template-columns:1fr 74u 80u 82u;padding:5u 0;font-size:25u;line-height:1.3;font-weight:600}body.affiche #tableau li>*{position:relative}body.affiche #tableau li>span:first-child{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}body.affiche #tableau li>span:nth-child(n+3){color:#d3c2cd;font-weight:500}body.affiche #tableau li.h{opacity:1;font-size:21u;font-weight:500;color:#c6b3c1;padding-bottom:7u}body.affiche #tableau li.h>span{font-weight:500!important}body.affiche #tableau .nous li.h>span:first-child{color:#8fd0ff;font-weight:700!important}body.affiche #tableau .eux li.h>span:first-child{color:#ff8d6e;font-weight:700!important}
body.affiche #tableau li.moi{background:none;color:#fff8ee;font-weight:700}body.affiche #tableau li.moi::before{content:"";position:absolute;left:-26u;right:-30u;top:0;bottom:-1u;background:var(--p-long) 0 0/100% 100%}body.affiche #tableau li.moi>span:nth-child(n+3){color:#ffe9dc}body.affiche #tableau li.mort{opacity:1}body.affiche #tableau li.mort>span{opacity:.42}body.affiche #tableau li.moi.mort>span{opacity:.75}
/* RELANCER, while one watches the others */
body.affiche #relance{right:60u;bottom:52u;padding:10u 66u 12u 30u;background:var(--p-long) 0 0/100% 100%;color:#fff8ee;font:700 46u/1.15 Affiche;font-stretch:78%;letter-spacing:-.012em;text-shadow:0 0 10u rgba(60,10,0,.4)}body.affiche #relance:hover{filter:brightness(1.2)}body.affiche #relance b{padding:0;background:none;color:#ffe3d2;font:600 24u/1 Affiche;vertical-align:.12em}
body.affiche #adieu{background:#150b1a;font-family:Affiche,sans-serif}
@media(max-height:480px){${A}.opt.at-opt{right:44u;top:70u;bottom:10u;width:760u;padding-right:10u}${A}.at-mots{top:72u}${A}.at-mots .a-moyen{font-size:30u}${A}.aide{display:none!important}${A}.at-opt .rg input[type=range]{width:230u}${A}.at-retour,#zs .at-ret{left:44u;top:18u}${A}.at-quoi{left:44u;top:18u}${A}.at-dit,#zs .at-phrase,#ecran .at-dits,#entree .at-dits{left:44u;top:auto;bottom:70u}${A}.at-classes{right:44u;top:60u;width:560u}${A}.at-classes button{height:88u}#ecran .at-chi{left:44u;bottom:24u;gap:44u}#ecran .at-dits{bottom:150u}#ecran .at-suite{right:44u;bottom:20u}#ecran .at-haut,#entree .at-haut,#cherche .at-haut{left:44u;top:20u}#cherche .at-ou{left:44u;top:76u}#cherche .at-trait{left:30u;top:auto;bottom:120u;width:700u}#cherche .at-bas{left:44u;top:auto;bottom:60u}#cherche .at-bas .cpt{display:none}body.affiche #cherche button{left:44u;bottom:18u}body.affiche #entree .eba{bottom:18u}#zs .at-gens,body.affiche #zs .rec{right:44u;top:60u}}
`;
  {
    const s = document.createElement("style"), q2 = [AFFICHE_CSS.replace(/#menu\b/g, HORS), u(RAW2)];
    s.textContent = q2.join("\n");
    document.head.append(s);
  }
  var cent = (v, a, b) => ((v - a) / (b - a) * 100).toFixed(1);
  addEventListener("input", (e) => {
    const r = e.target;
    if (r?.type === "range") r.style.setProperty("--v", cent(r.value, +r.min, +r.max));
  }, true);
  var im = {};
  var image = (k) => {
    const n = "aff_fond_" + k + ".webp", f = F2[n]?.nodeType ? window.CZ_B(F2[n].textContent, +F2[n].dataset.n) : F2[n];
    return f instanceof Uint8Array ? im[k] ??= URL.createObjectURL(new Blob([f], { type: "image/webp" })) : "";
  };
  var ret = (t) => lien(t, 'data-z="retour"', "at-ret");
  var zMots = (L, plus = "") => mots(L.filter(Boolean).map(([k, t, d, ici2]) => [t, `data-z="${k}"`, { ici: ici2, note: d }])).replace("</nav>", plus + "</nav>");
  var zSalle = (d) => ret("Quitter le salon") + zMots(d.L, d.bots === null ? "" : `<div class="at-bots a-moyen">Bots<button data-z="moins" aria-label="Un bot de moins">−</button>${d.bots}<button data-z="plus" aria-label="Un bot de plus">+</button></div>`) + grand(d.n ? String(d.n) : d.nom, { s: d.n ? 90 : 46 }) + `<p class="at-phrase"><b>${esc2(d.dit)}</b><span>${esc2(d.sous)}</span>${d.temps ? '<small class="at-temps"></small>' : ""}</p>` + (d.rec.replace(/—/g, "-") || `<section class="at-gens"><h4>${d.J.length} joueur${d.J.length > 1 ? "s" : ""} sur 4</h4>${d.J.map((j) => `<p class="a-moyen${j.pret ? " pret" : ""}" style="--h:${j.teinte}"><i></i><span>${esc2(j.nom)}</span><small>${j.moi ? "toi, " : ""}niveau ${j.niveau}</small>${j.moi ? "" : `<u data-ms="${j.pid}"></u>`}<em>${j.pret ? "prêt" : j.hote ? "hôte" : ""}</em></p>`).join("")}${d.vides.map((t) => `<p class="a-moyen vide"><i></i>${t}</p>`).join("")}</section>`);

  // banc/src/manche.js
  var chiffre = (n) => {
    let h = 7;
    for (const q2 of String(n)) h = h * 31 + q2.charCodeAt(0) >>> 0;
    return h;
  };
  var niveauDe = (n) => 1 + chiffre(n) % 54;

  // banc/src/attente.js
  var esc3 = (t) => String(t ?? "").replace(/[&<>"]/g, (m2) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[m2]);
  var DUREE = { solo: [15, 90], duo: [15, 90], trio: [15, 90], esc: [8, 25], tournoi: [12, 35], inf: [12, 35] };
  var AUTRES = [12, 40];
  var CERCLES = [30, 60, 90];
  function plan(m2, tot, camps = null, R2 = Math.random) {
    const [a, b] = DUREE[m2] ?? AUTRES, D = a + (b - a) * R2() ** 1.2, E = [], u2 = (p, q2) => p + R2() * (q2 - p), grande = tot > 24, T = Math.min(grande ? 11 : 7, Math.max(2.4, D * u2(0.16, 0.3)));
    const n = T > 5.5 && R2() < 0.55 ? 3 : T > 3.4 && R2() < 0.8 ? 2 : 1;
    for (let i = 0; i < n; i++) E.push({ t: T * [0, 0.42, 0.72][i] * (n === 2 ? 1.25 : 1), k: "cercle", v: CERCLES[i] });
    const cer = CERCLES[n - 1], bas = n > 1 ? CERCLES[n - 2] : 18, ms = Math.round(u2(n > 1 ? bas + 1 : 19, cer - 3));
    if (T > 4.2 && R2() < 0.5) E.push({ t: T * u2(0.8, 0.88), k: "plein", v: Math.round(u2(bas, cer)) });
    E.push({ t: T, k: "salon", v: ms });
    let large = cer;
    const loin = () => Math.round(Math.min(95, 18 + (Math.max(52, large + 4) - 18) * R2() ** 1.35));
    const fin = /* @__PURE__ */ new Set(), libres = /* @__PURE__ */ new Set();
    for (let i = 1; i < tot; i++) libres.add(i);
    let x = 0;
    const place = () => {
      const L = [...libres];
      if (!camps) return Math.min(...L);
      const A2 = L.filter((i) => i < camps[0]), B = L.filter((i) => i >= camps[0]);
      return !A2.length ? B[0] : !B.length ? A2[0] : R2() < A2.length / L.length ? A2[0] : B[0];
    }, entre = (t, qui = -1) => {
      const i = place();
      libres.delete(i);
      E.push({ t, k: "entre", i, x: qui, v: loin() });
      if (qui < 0) fin.add(i);
      return i;
    };
    const N = tot - 1, la = Math.min(N - 1, grande ? Math.round(u2(5, 20)) : tot > 8 ? Math.round(u2(1, N * 0.45)) : R2() < 0.45 ? 1 : 0);
    const passe = grande ? Math.round(u2(1, 4)) : tot > 8 ? (R2() < 0.75 ? 1 : 0) + (R2() < 0.3 ? 1 : 0) : R2() < 0.3 ? 1 : 0, S = D - T;
    const M = [];
    for (let i = 0; i < la; i++) M.push([T + 0.25 + R2() * 0.55, 0]);
    let reste = N - la - 1;
    const debut = T + u2(1.1, 2.2), fen = Math.max(0.5, D - debut - u2(0.5, 1.6) * (S > 8 ? 1.6 : 1));
    const G = [];
    for (let k = reste; k > 0; ) {
      const g = Math.min(k, grande ? 1 + (R2() * R2() * 5 | 0) : R2() < 0.26 ? 2 : 1);
      G.push(g);
      k -= g;
    }
    if (G.length) {
      const W = G.map(() => -Math.log(1 - R2() * 0.95) * 0.6 + 0.15 + (R2() < 0.14 ? u2(1.2, 2.6) : 0)), s = W.reduce((p, q2) => p + q2, 0) + 0.4;
      let t = debut;
      G.forEach((g, j) => {
        t += W[j] / s * fen;
        for (let q2 = 0; q2 < g; q2++) M.push([Math.min(D - 0.35, t + q2 * u2(0.08, 0.34)), 0]);
      });
    }
    M.push([D, 0]);
    for (let k = 0; k < passe; k++) {
      const t0 = T + u2(0.3, 0.6) * (k + 1) + R2() * S * 0.3;
      M.push([t0, 1, Math.min(D - 1.2, t0 + u2(1.8, Math.max(2.4, S * 0.45)))]);
    }
    const F3 = M.map((q2) => ({ t: q2[0], p: q2[1], s: q2[2] })).sort((p, q2) => p.t - q2.t);
    const file = [...F3];
    while (file.length) {
      file.sort((p, q3) => p.t - q3.t);
      const q2 = file.shift();
      if (q2.k) {
        E.push({ t: q2.t, k: "part", i: q2.i });
        libres.add(q2.i);
        continue;
      }
      if (q2.p) {
        if (libres.size < 2 || q2.s - q2.t < 1 || q2.t > D - 2.5) continue;
        const i = entre(q2.t, x++);
        file.push({ t: q2.s, k: 1, i });
      } else {
        if (!libres.size) {
          const p = file.find((z) => z.k);
          q2.t = (p?.t ?? q2.t) + 0.4;
          file.push(q2);
          continue;
        }
        entre(q2.t);
      }
    }
    E.sort((p, q2) => p.t - q2.t);
    const max = E.at(-1).t;
    if (cer < 90 && S > 9 && R2() < 0.6) {
      const L = E.filter((e) => e.k === "entre" && e.t > T + 2);
      let g = 0, g0 = 0;
      for (let i = 1; i < L.length; i++) if (L[i].t - L[i - 1].t > g) {
        g = L[i].t - L[i - 1].t;
        g0 = L[i - 1].t;
      }
      if (g > 1.6) E.push({ t: g0 + Math.min(1.2, g * 0.5), k: "cercle", v: cer === 30 ? 60 : 90 });
    }
    const DD = Math.max(D, max);
    E.push({ t: DD + 1e-3, k: "fin" });
    E.sort((p, q2) => p.t - q2.t);
    return { m: m2, tot, D: DD, T, ms, E, passants: x };
  }
  function aussitot(m2, tot) {
    const E = [{ t: 0, k: "salon", v: 0 }];
    for (let i = 1; i < tot; i++) E.push({ t: 0.02 + i * 0.04 / tot, k: "entre", i, x: -1, v: 18 + i * 37 % 50 });
    E.push({ t: 0.09, k: "fin" });
    return { m: m2, tot, D: 0.09, T: 0, ms: 0, E, passants: 0 };
  }
  var CSS = `
body.affiche #cherche .rq{position:absolute;left:96u;top:772u;height:46u;display:flex;align-items:baseline;gap:30u;font:500 24u/46u Affiche;color:var(--mauve);text-shadow:0 0 12u rgba(18,8,20,.8);transition:opacity .35s}#cherche .rq span{position:relative;opacity:.42;transition:opacity .4s}#cherche .rq span::after{content:"";position:absolute;left:-7u;right:-12u;top:38u;height:12u;background:var(--p-fin) 0 0/100% 100%;clip-path:inset(0 100% 0 0);transition:clip-path .45s cubic-bezier(.2,.7,.2,1)}#cherche .rq .ici{color:var(--os);opacity:1;font-weight:700}#cherche .rq .ici::after{clip-path:inset(0)}#cherche .rq .fait{opacity:.8}#cherche.salon .rq{opacity:0}#cherche .at-trait{opacity:0;transition:clip-path .45s cubic-bezier(.2,.7,.2,1),opacity .3s!important}#cherche.salon .at-trait{opacity:1}
#cherche .rn{position:absolute;left:96u;top:712u;font-size:46u;line-height:1.12;white-space:nowrap;text-shadow:0 0 16u rgba(18,8,20,.8);color:#fff8ee}#cherche .rn em{margin-left:16u;font:500 24u/1 Affiche;letter-spacing:0;color:var(--mauve)}#cherche .rn b{font-weight:inherit;font-variant-numeric:tabular-nums}#cherche .rn.neuf{animation:at_vient .35s both}#cherche .at-bas .dit{color:var(--os);font-weight:600;min-height:1.35em}#cherche .at-bas .dit.neuf{animation:rq_dit .3s both}@keyframes rq_dit{from{opacity:0;transform:translateX(-10u)}}
body.affiche #cherche .cro .rl{display:grid;gap:0}body.affiche #cherche .cro .rl i{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto 76u;align-items:baseline;width:500u;height:54u;padding:0;font:700 34u/54u Affiche;font-stretch:78%;background:none;color:var(--os);overflow:visible;white-space:nowrap}#cherche .cro .rl i>span{overflow:hidden;text-overflow:ellipsis}#cherche .cro .rl i>small{display:block;margin:0 0 0 14u;font:500 21u/1 Affiche;font-stretch:100%;letter-spacing:0;text-transform:none;color:var(--mauve)}#cherche .cro .rl i>u{text-align:right;text-decoration:none;font:600 22u/1 Affiche;font-stretch:100%;font-variant-numeric:tabular-nums;color:#cfe0a4;transition:color .4s}#cherche .cro .rl i>u small{display:inline;margin:0 0 0 5u;font:500 17u/1 Affiche;letter-spacing:0;text-transform:none;color:inherit;opacity:.8}#cherche .cro .rl i>u.ms2{color:#ffd98a}#cherche .cro .rl i>u.ms3{color:#ff9d7d}
body.affiche #cherche .cro .rl i.moi{color:var(--braise)}body.affiche #cherche .cro .rl i.v::before{content:"";position:absolute;left:0;top:50%;width:46%;height:7u;margin-top:-3u;background:rgba(198,179,193,.22);-webkit-mask:var(--p-fin) 0 0/100% 100%;mask:var(--p-fin) 0 0/100% 100%}
#cherche .cro .rl i.ok>*{animation:rq_vient .34s cubic-bezier(.2,.7,.2,1) both}#cherche .cro .rl i.ok::before{content:"";position:absolute;z-index:-1;left:-20u;right:30%;top:12%;bottom:12%;background:var(--p-mot) 0 0/100% 100%;opacity:0;animation:rq_trait .95s ease-out both}#cherche .cro .rl i.part>*{opacity:0;transform:translateX(18u);transition:opacity .4s,transform .4s}@keyframes rq_vient{from{opacity:0;transform:translateX(-16u)}}@keyframes rq_trait{0%{opacity:.85;clip-path:inset(0 100% 0 0)}30%{opacity:.75;clip-path:inset(0)}100%{opacity:0;clip-path:inset(0)}}
body.affiche #cherche .cro .rl.n60{grid-auto-flow:column;grid-template-rows:repeat(20,auto);column-gap:38u}body.affiche #cherche .cro .rl.n60 i{width:314u;height:43u;grid-template-columns:minmax(0,1fr) auto 66u;font:500 23u/43u Affiche;font-stretch:100%}#cherche .cro .rl.n60 i>small{margin-left:10u;font-size:18u}#cherche .cro .rl.n60 i>u{font-size:20u;font-weight:500}#cherche .cro .rl.n60 i>u small{font-size:16u}body.affiche #cherche .cro .rl.n60 i.moi{font-weight:700}#cherche .cro .rl.n60 i.v::before{width:52%}#cherche .cro:has(.n60)::before{content:"";position:absolute;z-index:-1;left:-190u;right:-96u;top:-50u;height:1080u;background:linear-gradient(90deg,transparent,rgba(16,8,20,.62) 22%,rgba(16,8,20,.50) 60%,transparent)}
body.affiche #cherche .cro .rl.trois{grid-template-columns:repeat(3,314u);column-gap:38u}body.affiche #cherche .cro .rl.trois i{width:314u;font-size:30u;grid-template-columns:minmax(0,1fr) auto 66u}#cherche .cro .rl.trois i>small{margin-left:10u;font-size:18u}body.affiche #cherche .cro:has(.trois){gap:14u;top:34u}body.affiche #cherche .cro:has(.trois) .n60{grid-template-rows:repeat(19,auto)}
#cherche:has(.n60) .at-trait{width:640u}
body.affiche #cherche button.va{left:460u;opacity:0;pointer-events:none;transition:opacity .4s}body.affiche #cherche button.va.la{opacity:1;pointer-events:auto}
@media(max-height:480px){body.affiche #cherche .rq{left:44u;top:auto;bottom:170u}#cherche .rn{left:44u;top:auto;bottom:222u}body.affiche #cherche button.va{left:400u}#cherche .at-trait{bottom:168u!important}#cherche .at-bas{bottom:66u!important}#cherche .at-bas .cpt{display:block!important}body.affiche #cherche .cro:has(.n60){display:none!important}body.affiche #cherche .cro{right:44u;top:24u;gap:12u}body.affiche #cherche .cro .rl i{width:430u;height:38u;font-size:27u;line-height:38u}body.affiche #cherche .cro .rl:has(i:nth-child(13)) i{height:33u;font-size:24u;line-height:33u}}`.replace(/(-?\d*\.?\d+)u\b/g, "calc($1*var(--u))");
  var mis = false;
  var coul = (v) => v < 45 ? "" : v < 70 ? "ms2" : "ms3";
  var ping = (v) => `<u class="${coul(v)}">${v}<small>ms</small></u>`;
  var court = (n) => n.replace(/^\[[^\]]*\]\s*/, "");
  function attente(e, d) {
    if (!mis) {
      mis = true;
      const s = document.createElement("style");
      s.textContent = CSS;
      document.head.append(s);
    }
    const P2 = d.plan, niv = d.tot > 24 ? "niv. " : "niveau ", f = { conf: "confirme", esc: "escarmouche", tournoi: "escarmouche", inf: "infecte", solo: "royale", duo: "royale", trio: "royale" }[d.m], u0 = !d.im && f ? image(f) : d.im, li = (a, b) => Array.from({ length: b - a }, (_, i) => i + a ? `<i class="v"></i>` : `<i class="moi"><span>${esc3(d.moi)}</span><small>${d.niv ? niv + d.niv : ""}</small></i>`).join(""), L = (t, a, b, c = "") => `<div><h4>${t}</h4><div class="rl${c}">${li(a, b)}</div></div>`;
    e.style.setProperty("--k", 1 / d.tot);
    e.classList.remove("salon");
    e.innerHTML = `<div class="at-im">${u0 ? `<i style="background-image:url(${u0})"><b></b></i>` : ""}</div><div class="at-haut a-moyen">${esc3(doux(d.up))}</div><div class="at-ou cca"><b>${esc3(d.nom)}</b><span>${esc3(d.sous)}</span></div><div class="rn a-moyen">On cherche une partie</div><div class="rq">${CERCLES.map((v, i) => `<span>${i ? "" : "moins de "}${v} ms</span>`).join("")}</div><div class="at-trait"></div><div class="at-bas"><p class="dit"></p><p class="cte">Temps<b>0:00</b></p><p class="cpt">Les places libres sont prises par des bots.</p></div>
 <div class="cro">${d.m === "trio" ? L("Ton équipe", 0, 3, " trois") + L("Les autres équipes", 3, 60, " n60") : d.camps ? L("Ton équipe", 0, d.camps[0]) + L("En face", d.camps[0], d.tot) : L("Les joueurs", 0, d.tot, d.tot > 24 ? " n60" : "")}</div><button class="qi">Quitter la recherche<kbd>${d.phone ? "" : "Échap"}</kbd></button><button class="va" tabindex="-1">Lancer maintenant<kbd>${d.phone ? "" : "Entrée"}</kbd></button>`;
    const q2 = (s) => e.querySelector(s), I = [...e.querySelectorAll(".rl i")], C = [...e.querySelectorAll(".rq span")], B = /* @__PURE__ */ new Map();
    let k = 0, n = 1, salon = false, fini = false, vu = 0, bip = 0, der = 0, titre = "", pad = null, T = 0;
    q2(".qi").onclick = () => d.quitte();
    q2(".va").onclick = () => presse();
    const relance = (o, c) => {
      o.classList.remove(c);
      void o.offsetWidth;
      o.classList.add(c);
    }, dit = (t, s = T) => {
      const p = q2(".dit");
      vu = s;
      if (p.textContent === t) return;
      p.textContent = t;
      relance(p, "neuf");
    }, grandDit = (h) => {
      if (h === titre) return;
      const v = !titre.includes("<b>") || !h.includes("<b>");
      titre = h;
      const r = q2(".rn");
      r.innerHTML = h;
      if (v) relance(r, "neuf");
    }, son = (...a) => {
      const t = performance.now();
      if (t - bip < 110) return;
      bip = t;
      d.ton?.(...a);
    };
    const moins = () => d.tot - n, cercle = (v) => C.forEach((c, i) => {
      c.classList.toggle("ici", CERCLES[i] === v);
      c.classList.toggle("fait", CERCLES[i] < v);
    });
    const nomDe = (v) => v.x < 0 ? d.N[(v.i - 1) % d.N.length] : d.X[v.x] ?? "Un joueur";
    function fait(v) {
      if (v.k === "cercle") {
        cercle(v.v);
        dit(v.v === 30 ? "On regarde les parties à moins de 30 ms" : salon ? `Personne depuis un moment, on cherche jusqu’à ${v.v} ms` : `Rien d’assez près, on élargit à ${v.v} ms`);
      } else if (v.k === "plein") dit(`Une partie à ${v.v} ms, mais elle est complète`);
      else if (v.k === "salon") {
        salon = true;
        e.classList.add("salon");
        if (v.v) {
          B.set(0, [d.moi, v.v, 0]);
          I[0].insertAdjacentHTML("beforeend", ping(v.v));
          dit(`Salon trouvé à ${v.v} ms`);
          son(392, 0.03, 0.16);
          setTimeout(() => e.classList.contains("salon") && d.ton?.(587, 0.03, 0.24), 110);
        }
      } else if (v.k === "entre") {
        const o = I[v.i], m2 = nomDe(v), g = niveauDe(m2);
        n++;
        B.set(v.i, [m2, v.v, T + 1 + Math.random() * 2]);
        o.innerHTML = `<span>${esc3(m2)}</span><small>${niv + g}</small>${ping(v.v)}`;
        o.className = P2.D > 0.5 ? "ok" : "";
        if (P2.D > 0.5) son(d.tot > 24 ? 760 + Math.random() * 90 : 820, d.tot > 24 ? 9e-3 : 0.016, 0.05);
        return m2;
      } else if (v.k === "part") {
        const o = I[v.i], m2 = B.get(v.i)?.[0] ?? "";
        n--;
        B.delete(v.i);
        o.className = "part";
        setTimeout(() => {
          if (o.className === "part") {
            o.innerHTML = "";
            o.className = "v";
          }
        }, 420);
        dit(`${court(m2)} est parti, une place se libère`);
        son(420, 0.014, 0.09);
      } else if (v.k === "fin") fini = true;
    }
    function presse() {
      if (fini || !q2(".va").classList.contains("la")) return false;
      q2(".va").classList.remove("la");
      const L2 = [];
      if (!salon) L2.push({ t: T, k: "salon", v: Math.round(24 + Math.random() * 30) });
      let m2 = 0;
      for (let i = 1; i < d.tot; i++) {
        const b = B.get(i), la = b && b[0] === d.N[(i - 1) % d.N.length];
        if (la) continue;
        if (b) L2.push({ t: T, k: "part", i });
        L2.push({ t: T + 0.05 + Math.random() * 0.55, k: "entre", i, x: -1, v: Math.round(20 + Math.random() * 50) });
      }
      L2.push({ t: T + 0.75, k: "fin" });
      P2.E = L2.sort((a, b) => a.t - b.t);
      k = 0;
      m2 = 1;
      return !!m2;
    }
    function manette() {
      const g = [...globalThis.navigator?.getGamepads?.() ?? []].find((g2) => g2?.connected && g2.mapping === "standard");
      if (!g) return;
      const b = g.buttons.map((x) => x.pressed);
      if (!pad) {
        pad = b;
        return;
      }
      const a = b[0] && !pad[0], r = b[1] && !pad[1];
      pad = b;
      if (r) d.quitte();
      else if (a) presse();
    }
    return {
      presse,
      get n() {
        return n;
      },
      get fini() {
        return fini;
      },
      plan: P2,
      /** t: the seconds counted, s: those of the clock. True once everybody is there. */
      pas(t, s) {
        T = t;
        manette();
        if (!e.className) return false;
        let der_ = "", g = 0;
        while (k < P2.E.length && P2.E[k].t <= t) {
          const v = P2.E[k++], m2 = fait(v);
          if (m2) {
            der_ = m2;
            g++;
            der = t;
          }
        }
        if (g && (d.tot < 25 || t - vu > 1)) {
          dit(moins() && moins() <= (d.tot > 24 ? 5 : 2) && d.tot > 4 ? `Plus que ${moins()} place${moins() > 1 ? "s" : ""}` : g > 1 ? `${g} joueurs arrivent` : `${court(der_)} arrive`);
        } else if (salon && !fini && !g && t - vu > 2.6 && moins()) dit(`On attend encore ${moins()} joueur${moins() > 1 ? "s" : ""}`);
        if (!fini) grandDit(salon ? `<b>${n}</b> sur ${d.tot}<em>joueurs</em>` : "On cherche une partie");
        e.style.setProperty("--k", (n / d.tot).toFixed(4));
        const u2 = `${s / 60 | 0}:${String((s | 0) % 60).padStart(2, "0")}`, h = q2(".cte b");
        if (h.textContent !== u2) h.textContent = u2;
        q2(".va").classList.toggle("la", t >= 10 && !fini && P2.E.at(-1).t - t > 1.2);
        for (const [i, b] of B) if (t > b[2]) {
          b[2] = t + 1.1 + Math.random() * 2.6;
          const v = Math.max(16, Math.min(99, b[1] + Math.round((Math.random() + Math.random() - 1) * (Math.random() < 0.08 ? 11 : 4)))), o = I[i].lastElementChild;
          if (o?.tagName === "U") {
            o.firstChild.data = v;
            o.className = coul(v);
          }
        }
        return fini;
      },
      /** Everybody is there: the word changes, and the place shows itself when it had to be drawn. */
      trouvee(u1, K) {
        e.style.setProperty("--k", 1);
        grandDit("Partie trouvée");
        dit("C’est parti");
        q2(".va").classList.remove("la");
        if (P2.D > 0.5) {
          d.ton?.(523, 0.045, 0.18);
          setTimeout(() => d.ton?.(784, 0.045, 0.32), 120);
        }
        if (u1) q2(".at-im").insertAdjacentHTML("beforeend", `<i style="background-image:url(${u1})"><b></b></i>`);
        if (K) {
          const c = q2(".cca");
          c.querySelector("b").textContent = K.t;
          c.querySelector("span").textContent = K.s;
          c.classList.add("sort");
        }
      }
    };
  }

  // banc/src/presence.js
  var alea = () => Array.from(crypto.getRandomValues(new Uint8Array(10)), (x) => (x % 36).toString(36)).join("");
  var ici = () => performance.now() / 1e3;
  var R = (a, b) => a + Math.random() * (b - a);
  var nap = (s) => new Promise((r) => setTimeout(r, s * 1e3));
  function presence(o = {}) {
    const q2 = o.relais ?? {}, base = `${q2.secure === false ? "ws" : "wss"}://${q2.host ?? "0.peerjs.com"}:${q2.port ?? 443}${q2.path ?? "/"}peerjs?key=${q2.key ?? "peerjs"}`, vite = o.vite ?? 1;
    let ws = null, place = 0, n = null, vu = -1e9, fini = true, rate = 0, coeur = 0, tour = 0, vie = 0, was = "", essais = 0;
    const lache = (s) => {
      if (!s) return;
      s.onmessage = s.onclose = s.onerror = null;
      s.onopen = () => s.close();
      try {
        s.close();
      } catch {
      }
    };
    const prends = (i) => new Promise((r) => {
      let s = null, dit = false;
      const fin = (v) => {
        if (dit) return;
        dit = true;
        clearTimeout(m2);
        if (typeof v === "string") lache(s);
        r(v);
      }, m2 = setTimeout(() => fin(""), 9e3);
      essais++;
      try {
        s = new WebSocket(`${base}&id=combat-zone-place-${i}&token=${alea()}&version=1.5.5`);
      } catch {
        fin("");
        return;
      }
      s.onmessage = (e) => {
        let t = "";
        try {
          t = JSON.parse(e.data)?.type;
        } catch {
        }
        if (t === "OPEN") fin(s);
        else if (t) fin(t === "ID-TAKEN" ? "pris" : "");
      };
      s.onclose = s.onerror = () => fin("");
    });
    let su = /* @__PURE__ */ new Map();
    const pris = async (i) => {
      if (i === place) return true;
      if (su.has(i)) return su.get(i);
      const s = await prends(i);
      if (s === "") throw 0;
      const v = s === "pris";
      if (!v) lache(s);
      su.set(i, v);
      return v;
    };
    const montre = () => {
      const v = etat(), c = v.n + "|" + v.la;
      if (c !== was) {
        was = c;
        o.change?.(v);
      }
    }, periode = () => Math.max(30, (n ?? 0) * 1.2) * vite;
    function etat() {
      return { la: !!ws, n: ws && n !== null && ici() - vu < periode() * 3 + 30 ? n : null };
    }
    function garde(s, i) {
      const v = ws;
      ws = s;
      place = i;
      s.onmessage = null;
      s.onclose = s.onerror = () => {
        if (ws !== s) return;
        ws = null;
        place = 0;
        montre();
      };
      lache(v);
    }
    async function assieds(me) {
      let i = 1, lo = 0;
      for (let k = 0; k < 40; k++) {
        const s = await prends(i);
        if (me !== vie) {
          if (typeof s !== "string") lache(s);
          return false;
        }
        if (s === "") return false;
        if (s !== "pris") {
          garde(s, i);
          while (i - lo > 1) {
            const m2 = lo + i >> 1, z = await prends(m2);
            if (me !== vie) {
              if (typeof z !== "string") lache(z);
              return false;
            }
            if (z === "") break;
            if (z === "pris") lo = m2;
            else {
              garde(z, m2);
              i = m2;
            }
          }
          return true;
        }
        lo = i;
        i += k < 8 ? 1 : 2 ** (k - 7);
      }
      return false;
    }
    const entre_ = async (lo, hi) => {
      while (hi - lo > 1) {
        const m2 = lo + hi >> 1;
        if (await pris(m2)) lo = m2;
        else hi = m2;
      }
      return lo;
    };
    async function dernier() {
      let h = Math.max(place, n ?? 0);
      if (h > place && !await pris(h)) {
        let lo = place;
        for (let s = 1; h - s > lo; s *= 2) if (await pris(h - s)) {
          lo = h - s;
          break;
        } else h -= s;
        return entre_(lo, h);
      }
      for (let s = 1; ; ) {
        if (await pris(h + 1) || s === 1 && await pris(h + 2) && (h++, true)) {
          h++;
          let hi = 0;
          for (s = 2; !hi && s < 9e3; s += 1 + Math.random() * s | 0) if (await pris(h + s)) h += s;
          else hi = h + s;
          h = await entre_(h, hi);
          s = 1;
          continue;
        }
        return h;
      }
    }
    async function ronde(me) {
      su.clear();
      let h = await dernier();
      if (me !== vie || !ws) return 1;
      const lo = Math.max(place, n ?? 0), plein = async () => await pris(h) && (h - 1 <= lo || await pris(h - 1)) && (h - lo < 4 || await pris(h + lo >> 1));
      if (h > lo) {
        await nap(R(0.8, 2.2));
        su.clear();
        if (!await plein()) {
          h = await entre_(lo, h);
          if (h > lo) {
            await nap(R(0.6, 1.4));
            su.clear();
            if (!await plein()) return 2;
          }
        }
      }
      if (me !== vie || !ws) return 1;
      if (h === place) for (let k = 0; k < Math.min(12, place - 1); k++) {
        const j = place - 1 - tour++ % (place - 1), s = await prends(j);
        if (me !== vie) {
          if (typeof s !== "string") lache(s);
          return 1;
        }
        if (s === "") throw 0;
        if (s !== "pris") {
          garde(s, j);
          tour = 0;
          return 0.3;
        }
      }
      const moins = h < (n ?? 0);
      n = h;
      vu = ici();
      montre();
      return moins ? periode() / 3 : 0;
    }
    async function vis() {
      const me = ++vie;
      while (me === vie && !fini) {
        if (globalThis.navigator?.onLine === false) {
          montre();
          await nap(3);
          continue;
        }
        if (!ws) {
          if (!await assieds(me).catch(() => false)) {
            if (me !== vie) return;
            montre();
            await nap(Math.min(180, R(4, 8) * 2 ** rate++));
            continue;
          }
          rate = 0;
          coeur = ici();
          montre();
        }
        const a = await ronde(me).catch((e) => {
          o.trace?.("échec " + (e?.stack ?? e));
          return 4;
        });
        o.trace?.("ronde " + a + " n=" + n + " place=" + place);
        montre();
        const t = ici() + (a || periode() * R(0.8, 1.25));
        while (me === vie && ws && ici() < t) await nap(Math.min(1, a || 1));
      }
    }
    const bat = setInterval(() => {
      if (ws?.readyState === 1 && ici() - coeur > 15) {
        coeur = ici();
        try {
          ws.send('{"type":"HEARTBEAT"}');
        } catch {
        }
      }
      montre();
    }, 5e3);
    bat.unref?.();
    function pars() {
      fini = true;
      vie++;
      const s = ws;
      ws = null;
      place = 0;
      n = null;
      lache(s);
      montre();
    }
    function commence() {
      if (!fini) return;
      fini = false;
      rate = 0;
      vis();
    }
    globalThis.addEventListener?.("pagehide", pars);
    globalThis.addEventListener?.("pageshow", (e) => {
      if (e.persisted) commence();
    });
    globalThis.addEventListener?.("offline", () => {
      const s = ws;
      ws = null;
      place = 0;
      lache(s);
      montre();
    });
    globalThis.addEventListener?.("online", () => {
      rate = 0;
    });
    commence();
    return { etat, pars, get place() {
      return place;
    }, get essais() {
      return essais;
    } };
  }
  var P = null;
  var enLigne = () => P?.etat() ?? { n: null, la: false };
  var CSS2 = `#enligne{display:none;position:fixed;right:96u;top:15u;z-index:8;align-items:center;gap:9u;color:#ffd35c;font:600 20u/1.2 Affiche,"Segoe UI",sans-serif;text-shadow:0 0 10u rgba(16,8,20,.95),0 0 3u rgba(16,8,20,.8);pointer-events:none;white-space:nowrap}#enligne.la{display:flex}#enligne i{width:9u;height:9u;border-radius:50%;background:#ffce45;animation:eli_bat 3.2s ease-in-out infinite}#enligne.hors{color:#b3a2ae}#enligne.hors i{background:#8d7c88;animation:none}@keyframes eli_bat{0%,100%{opacity:1;transform:none}50%{opacity:.42;transform:scale(.78)}}@media(max-height:480px){#enligne{right:44u;top:5u;font-size:17u}}`.replace(/(-?\d*\.?\d+)u\b/g, "calc($1*var(--u))");
  function compteur(c) {
    const s = document.createElement("style");
    s.textContent = CSS2;
    document.head.append(s);
    const e = document.createElement("div");
    e.id = "enligne";
    e.innerHTML = "<i></i><span></span>";
    document.body.append(e);
    const t = e.lastChild, ne = performance.now(), vu = (id) => document.getElementById(id);
    const dessine = () => {
      const v = enLigne(), m2 = vu("menu"), ou = !c.started() && (m2 && m2.style.display !== "none" && m2.style.visibility !== "hidden" || vu("zs")?.classList.contains("la") || vu("cherche")?.classList.contains("la")), h = v.n ? v.n.toLocaleString("fr-FR") + " en ligne" : v.la ? "en ligne" : "hors ligne";
      if (t.textContent !== h) t.textContent = h;
      e.classList.toggle("hors", !v.la);
      e.classList.toggle("la", !!ou && !!P && (v.la || performance.now() - ne > 12e3));
    };
    const r = window.CZ_RELAIS;
    if (r || !window.CZ_RAPIDE && !/#(test|verif)/.test(location.hash)) P = presence({ relais: r, change: dessine });
    setInterval(dessine, 300);
    dessine();
    return enLigne;
  }

  // banc/src/ecrans.js
  var q = new URLSearchParams(location.search);
  var m = q.get("m") || "solo";
  var LARGE = { solo: [60, null], duo: [60, null], trio: [60, null], mme: [12, [6, 6]], h24: [10, [5, 5]], melee: [10, null], esc: [4, [2, 2]], tournoi: [16, null], inf: [12, null], conf: [10, [5, 5]] };
  var NOMS = "Karnak,[RZL] Mistral,Zephyr77,LeGrizzly,Kobalt,Faucon_9,Rafale,Bastos,Orage.fr,Lynx,Bruma,Sirocco13,Barjo,[NORD] Condor,Onyx,PetitLoup,xX_Titan_Xx,Naël94,[OURS] Brutus,Silex,Viking,Yoru,Mamba__,Quartz,TroisCafes,[LUNE] Ondine,Dahu,Gringo72,Cactus,Biscotte,Milo13,CafeCroissant,[K9] Yanis_x,Louane,Fennec,Tessa,Drakkar,Ulysse,Cougar,[FR13] Samir,Nox,Vega.75,Colibri,Ember,Aymen_,LoupBlanc,Ferraille,[BZH] Malo,Ines_7,Hugo.off,Tonnerre,PainAuChoco,Zitoune,Marius,[VLT] Dylan,Falaise,Comete,Chardon,Acier99,SansFiltre,Passant1,Passant2,Passant3,Passant4,Passant5".split(",");
  (async () => {
    for (const n of ["police_bricolage.woff2", "aff_usure.webp", "aff_trait_mot.webp", "aff_trait_long.webp", "aff_trait_fin.webp", "aff_fond_royale.webp", "aff_fond_confirme.webp", "aff_fond_escarmouche.webp", "aff_fond_infecte.webp", "aff_fond_zombies.webp", "entree_1.webp"]) window.FICHIERS[n] = new Uint8Array(await (await fetch("/f/" + n)).arrayBuffer());
    installe();
    document.body.classList.add("affiche");
    if (q.get("e") === "zs") {
      const e = document.createElement("div");
      e.id = "zs";
      e.className = "la";
      document.body.append(e);
      const J = [{ nom: "[LYN] Gabriel", pid: 0, niveau: 38, moi: true, pret: true, teinte: "#e2b04a" }, ...q.get("n") ? [{ nom: "Zephyr77", pid: 1, niveau: 12, teinte: "#6fc0ff" }] : []];
      e.innerHTML = `<div class="fond" style="background-image:url(/f/carte_ligne.webp)"></div><div class="ombre"></div>` + zSalle({ nom: "Ligne 13", dit: q.get("n") ? "On attend que tout le monde soit prêt" : "Recherche de joueurs…", sous: q.get("n") ? "Zephyr77 est arrivé" : "On a frappé aux 7 autres salles : personne pour l’instant", n: 0, bots: null, rec: "", temps: true, J, vides: Array.from({ length: 4 - J.length }, () => '<span class="pts">Recherche de joueur</span>'), L: [["pret", "Je suis prêt", "la partie part dès qu’un joueur arrive et qu’il est prêt", 1], ["lance", "Lancer maintenant", ""], ["carte", "Changer de carte", ""], ["rec", "Classements", ""]] });
      const t = e.querySelector(".at-temps");
      if (t) t.textContent = "Temps 0:23";
      for (const u2 of e.querySelectorAll("[data-ms]")) u2.textContent = "47 ms";
    } else {
      const e = document.createElement("div");
      e.id = "cherche";
      document.body.append(e);
      const [tot, camps] = LARGE[m], T = +(q.get("t") || 5), fin = q.get("t") === "fin";
      let P2;
      for (let i = 0; i < 400; i++) {
        P2 = q.get("e") === "vite" ? aussitot(m, tot) : plan(m, tot, camps);
        const j = P2.E.filter((v) => v.k === "part" && v.t < T).length;
        if (fin || P2.D > T + 6 && (T < P2.T || T > P2.T + 3)) break;
      }
      const UP = { solo: "BATTLE ROYALE · SOLO", trio: "BATTLE ROYALE · TRIO", mme: "MATCH À MORT PAR ÉQUIPE", esc: "ESCARMOUCHE", tournoi: "TOURNOI D’ESCARMOUCHE", inf: "INFECTÉ", melee: "MÊLÉE GÉNÉRALE" }[m] ?? m;
      const A2 = attente(e, { up: UP, tot, camps, m, moi: "[LYN] Gabriel", niv: 38, nom: /solo|trio|duo/.test(m) ? "Montambre" : m === "esc" ? "Deux maps au choix" : "Carte au hasard", sous: /solo|trio|duo/.test(m) ? "Une vallée, un bourg, une forêt d’automne" : m === "esc" ? "Vous votez dès que tout le monde est là" : "Elle est tirée au sort", im: "", phone: false, plan: P2, N: NOMS.slice(0, tot - 1), X: NOMS.slice(60), ton() {
      }, quitte() {
        window.QUITTE = 1;
      } });
      e.className = "la";
      window.A = A2;
      const F3 = fin ? P2.D + 0.01 : T;
      for (let t2 = 0; t2 < F3; t2 += 0.08) A2.pas(t2, t2);
      let t = F3;
      if (fin) {
        A2.pas(t, t);
        A2.trouvee("/f/entree_1.webp", { t: "La Grande Serre", s: "Jardin botanique" });
      } else setInterval(() => {
        t += 0.08;
        A2.pas(t, t);
      }, 80);
    }
    if (q.get("on")) {
      const d = document.createElement("div");
      d.id = "menu";
      d.style.display = "none";
      document.body.append(d);
      compteur({ started: () => false });
      const e = document.getElementById("enligne");
      setInterval(() => {
        e.className = "la" + (q.get("on") === "hors" ? " hors" : "");
        e.lastChild.textContent = q.get("on") === "hors" ? "hors ligne" : q.get("on") + " en ligne";
      }, 350);
      window.CZ_RAPIDE = 1;
    }
    window.PRET = 1;
  })();
})();
