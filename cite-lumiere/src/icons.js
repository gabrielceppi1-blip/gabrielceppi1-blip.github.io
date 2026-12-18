'use strict';
/* ================= Icônes (SVG dessinés à la main, 48 x 48) ================= */
const OL = '#1b2340';
const S = `stroke="${OL}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"`;
const S2 = `stroke="${OL}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"`;
const HL = 'fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"';

const ICO = {
  /* ---- matières ---- */
  pierre: `<path d="M6 36l5-13 10-5 9 4 4 9-3 7H9z" fill="#9aa3b4" ${S}/><path d="M24 38l3-11 9-6 7 6 1 8-4 3z" fill="#7f889b" ${S}/><path d="M12 25l7-4" ${HL}/><path d="M30 25l5-3" ${HL}/>`,
  bois: `<rect x="7" y="25" width="34" height="13" rx="6.5" fill="#a8683a" ${S}/><rect x="7" y="12" width="34" height="13" rx="6.5" fill="#b9773f" ${S}/><circle cx="13.5" cy="18.5" r="5" fill="#f0c98a" ${S2}/><circle cx="13.5" cy="31.5" r="5" fill="#f0c98a" ${S2}/><circle cx="13.5" cy="18.5" r="1.8" fill="none" stroke="#b9773f" stroke-width="1.5"/><circle cx="13.5" cy="31.5" r="1.8" fill="none" stroke="#b9773f" stroke-width="1.5"/>`,
  fer: `<path d="M5 33l6-8h26l6 8z" fill="#8ea3bf" ${S}/><path d="M5 33h38v5H5z" fill="#6c809e" ${S}/><path d="M11 21l5-7h16l5 7z" fill="#a9bbd3" ${S}/><path d="M11 21h26v4H11z" fill="#7d91ae" ${S}/><path d="M17 17h12" ${HL}/>`,
  plastique: `<path d="M18 6h12v6l5 5v23a3 3 0 0 1-3 3H16a3 3 0 0 1-3-3V17l5-5z" fill="#3fb6e8" ${S}/><rect x="17" y="3" width="14" height="5" rx="1.5" fill="#f25c54" ${S2}/><path d="M13 22h22v10H13z" fill="#fff" fill-opacity=".85" ${S2}/><path d="M18 18v-3" ${HL}/>`,
  graines: `<path d="M12 18c0-4 4-6 12-6s12 2 12 6l3 18c0 4-6 6-15 6S9 40 9 36z" fill="#e3c48a" ${S}/><path d="M16 14h16" stroke="${OL}" stroke-width="2.4"/><path d="M24 12c-1-5 2-8 6-9-1 4-3 7-6 9z" fill="#5dc14f" ${S2}/><circle cx="19" cy="28" r="2.2" fill="#a0702e"/><circle cx="27" cy="31" r="2.2" fill="#a0702e"/><circle cx="24" cy="24" r="2.2" fill="#a0702e"/>`,
  sable: `<path d="M4 40c3-12 10-22 20-22s17 10 20 22z" fill="#f2cf6b" ${S}/><path d="M14 30c3-4 6-6 9-6" ${HL}/><circle cx="31" cy="33" r="1.3" fill="#c79a3a"/><circle cx="21" cy="36" r="1.3" fill="#c79a3a"/><circle cx="27" cy="27" r="1.3" fill="#c79a3a"/>`,
  chimie: `<path d="M19 5h10M20 5v12L9 36a4 4 0 0 0 3.5 6h23A4 4 0 0 0 39 36L28 17V5" fill="#e8f6ff" ${S}/><path d="M13.6 30h20.8L38 36.5a2.6 2.6 0 0 1-2.3 3.5H12.3A2.6 2.6 0 0 1 10 36.5z" fill="#55d66b"/><circle cx="21" cy="34" r="2" fill="#fff"/><circle cx="27" cy="31" r="1.4" fill="#fff"/><path d="M20 5v12L9 36a4 4 0 0 0 3.5 6h23A4 4 0 0 0 39 36L28 17V5" fill="none" ${S}/>`,
  tissu: `<path d="M10 14h24v26H10z" fill="#c55fd6" ${S}/><path d="M34 14h3a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4h-3z" fill="#9a3fae" ${S}/><path d="M10 14c-4 0-4 26 0 26" fill="#b04ac2" ${S}/><path d="M14 20h16M14 26h16M14 32h16" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>`,
  verre: `<path d="M9 8h30v32H9z" fill="#bfe9ff" ${S}/><path d="M9 8h30v32H9z" fill="none" stroke="#7cc6ee" stroke-width="2" transform="translate(3 3) scale(.875)"/><path d="M15 30l13-13M20 34l14-14" stroke="#fff" stroke-width="3" stroke-linecap="round"/>`,
  /* ---- produits ---- */
  brique: `<path d="M4 26h20v12H4zM24 26h20v12H24z" fill="#d1553c" ${S}/><path d="M14 14h20v12H14z" fill="#e0664a" ${S}/><path d="M8 30h12M28 30h12M18 18h12" ${HL}/>`,
  planche: `<path d="M4 30l26-14 14 6-26 14z" fill="#d7a062" ${S}/><path d="M4 30v6l14 6v-6zM18 36v6l26-14v-6z" fill="#b07a3e" ${S}/><path d="M4 22l26-14 14 6-26 14z" fill="#e6b275" ${S}/><path d="M14 22l16-8" stroke="#a06b33" stroke-width="1.6"/>`,
  clous: `<path d="M10 8h10M15 8v28l-2 4" fill="none" ${S}/><path d="M22 12h10M27 12v26l-2 4" fill="none" ${S}/><path d="M31 6h10M36 6v24l-2 4" fill="none" ${S}/><path d="M10 8h10M22 12h10M31 6h10" stroke="#a8b6c8" stroke-width="4" stroke-linecap="round"/><path d="M15 10v26M27 14v24M36 8v22" stroke="#b9c6d6" stroke-width="2"/>`,
  pelle: `<path d="M30 6l6 6-14 14-3-3z" fill="#c08a52" ${S}/><path d="M33 4l9 9-3 3-9-9z" fill="#8a5a33" ${S}/><path d="M17 21l10 10-6 8c-3 3-9 4-13 0s-3-10 0-13z" fill="#a8b6c8" ${S}/><path d="M12 30l4-4" ${HL}/>`,
  pousse: `<path d="M10 34h28l-3 9H13z" fill="#8a5a33" ${S}/><path d="M8 30h32v5H8z" fill="#6b4426" ${S}/><path d="M24 30V18" fill="none" ${S}/><path d="M24 20c-9 1-13-4-13-10 7-1 12 3 13 10z" fill="#5dc14f" ${S}/><path d="M24 17c1-7 6-11 13-10 0 7-5 11-13 10z" fill="#7ad65e" ${S}/>`,
  pot: `<path d="M12 28h24l-3 15H15z" fill="#d1663f" ${S}/><path d="M10 24h28v6H10z" fill="#e47b52" ${S}/><path d="M24 24V14" ${S}/><circle cx="24" cy="10" r="5" fill="#ffd34d" ${S2}/><circle cx="17" cy="13" r="4" fill="#ff6fa0" ${S2}/><circle cx="31" cy="13" r="4" fill="#ff6fa0" ${S2}/><path d="M24 20c-4-1-6 0-8 3 4 1 6 0 8-3z" fill="#5dc14f" ${S2}/>`,
  engrais: `<path d="M11 10h26l2 30a3 3 0 0 1-3 3H12a3 3 0 0 1-3-3z" fill="#5aa84d" ${S}/><path d="M11 10l3-5h20l3 5" fill="#478a3c" ${S}/><circle cx="24" cy="26" r="8" fill="#e9f7d6" ${S2}/><path d="M24 31v-6c-4 0-6-2-6-5 4 0 6 2 6 5 0-4 2-6 6-6 0 4-2 6-6 6" fill="#5dc14f" stroke="${OL}" stroke-width="1.5" stroke-linejoin="round"/>`,
  farine: `<path d="M12 14c0-4 3-6 12-6s12 2 12 6l3 22c0 4-6 7-15 7S9 40 9 36z" fill="#f4f1ea" ${S}/><path d="M15 12h18" stroke="${OL}" stroke-width="2.4"/><path d="M24 36V20" stroke="#d6a43a" stroke-width="2.4" stroke-linecap="round"/><path d="M24 24c-3-1-5-3-5-6 3 1 5 3 5 6zm0 0c3-1 5-3 5-6-3 1-5 3-5 6zm0 6c-3-1-5-3-5-6 3 1 5 3 5 6zm0 0c3-1 5-3 5-6-3 1-5 3-5 6z" fill="#f0bf4a"/>`,
  pain: `<path d="M7 34C3 30 8 18 24 14s24 6 18 14c-4 6-26 12-35 6z" fill="#e0a250" ${S}/><path d="M15 25l4 5M22 22l4 5M29 20l4 5" stroke="#a8692a" stroke-width="2.6" stroke-linecap="round"/><path d="M12 22c5-3 10-5 16-6" ${HL}/>`,
  gateau: `<path d="M8 26l26-10 8 6v14L16 44l-8-4z" fill="#ffd9e6" ${S}/><path d="M8 26l26-10 8 6-26 10z" fill="#ff8fb4" ${S}/><path d="M16 32v12M8 33l8 3 26-10" fill="none" stroke="#c85a83" stroke-width="2"/><circle cx="30" cy="14" r="4" fill="#e23b4b" ${S2}/><path d="M30 10c1-3 3-4 5-4" fill="none" ${S2}/>`,
  tuyau: `<path d="M6 14h18a12 12 0 0 1 12 12v16H24V26h-18z" fill="#8fa1b8" ${S}/><path d="M4 11h6v18H4zM21 38h18v6H21z" fill="#5f7390" ${S}/><path d="M12 17h11a8 8 0 0 1 8 8" fill="none" ${HL}/>`,
  marteau: `<path d="M22 18l6 6-14 18-6-6z" fill="#c08a52" ${S}/><path d="M18 10l12-6 14 14-6 12-4-4 2-6-6-6-6 2z" fill="#8ea3bf" ${S}/><path d="M28 9l7 7" ${HL}/>`,
  peinture: `<path d="M9 16h30l-3 26H12z" fill="#dfe6ee" ${S}/><path d="M9 16h30" ${S}/><path d="M10 16h28v8c-4 0-4 6-8 6s-3-4-6-4-4 8-8 8-4-6-6-6z" fill="#3a8be0" ${S2}/><path d="M9 16c0-12 30-12 30 0" fill="none" ${S}/>`,
  chaise: `<path d="M14 6h20v18H14z" fill="#c9874b" ${S}/><path d="M18 11h12M18 16h12" stroke="#9a6434" stroke-width="2"/><path d="M10 24h28v6H10z" fill="#b77a42" ${S}/><path d="M13 30v13M35 30v13M18 30v9M30 30v9" ${S}/>`,
  table: `<path d="M4 18l20-8 20 8-20 8z" fill="#d39556" ${S}/><path d="M4 18v4l20 8v-4zM24 26v4l20-8v-4z" fill="#a8703c" ${S}/><path d="M8 22v16M24 30v14M40 22v16M15 25v12" ${S}/>`,
  canape: `<path d="M8 14h32a4 4 0 0 1 4 4v8H4v-8a4 4 0 0 1 4-4z" fill="#3f9be0" ${S}/><path d="M3 22h8v16H3zM37 22h8v16h-8z" fill="#2f7cc0" ${S}/><path d="M11 26h26v12H11z" fill="#57b0f0" ${S}/><path d="M24 26v12M6 38v4M42 38v4" ${S}/>`,
  tshirt: `<path d="M17 6l-12 7 5 9 5-3v23h18V19l5 3 5-9-12-7c-1 4-4 6-7 6s-6-2-7-6z" fill="#ff7a3a" ${S}/><path d="M17 6c1 4 4 6 7 6s6-2 7-6" fill="none" ${S2}/><path d="M20 26h8" ${HL}/>`,
  baskets: `<path d="M4 34V22l9-6 6 6c4 3 10 4 16 5 5 1 9 3 9 7v2H4z" fill="#f4f6fa" ${S}/><path d="M4 33h40v6H4z" fill="#ff5a5a" ${S}/><path d="M13 16l6 6M16 24l4-3M20 27l4-3" stroke="${OL}" stroke-width="2"/><path d="M26 28c3 1 7 1 10 2" stroke="#3a8be0" stroke-width="3" stroke-linecap="round"/>`,
  sac: `<path d="M8 18h32l-3 24H11z" fill="#e8487a" ${S}/><path d="M16 18v-4a8 8 0 0 1 16 0v4" fill="none" ${S}/><path d="M8 18h32v6H8z" fill="#c23562" ${S}/><circle cx="24" cy="24" r="3" fill="#ffd34d" ${S2}/>`,
  cable: `<path d="M8 30a10 10 0 1 1 20 0 10 10 0 1 1-20 0" fill="none" stroke="${OL}" stroke-width="7"/><path d="M8 30a10 10 0 1 1 20 0 10 10 0 1 1-20 0" fill="none" stroke="#ff9a2e" stroke-width="3.5"/><path d="M28 30c4 0 6-4 9-8" fill="none" stroke="${OL}" stroke-width="7" stroke-linecap="round"/><path d="M28 30c4 0 6-4 9-8" fill="none" stroke="#ff9a2e" stroke-width="3.5" stroke-linecap="round"/><path d="M34 14h10v10H34z" fill="#3c4660" ${S}/><path d="M38 9v5M42 9v5" ${S}/>`,
  ampoule: `<path d="M24 4a13 13 0 0 1 8 23v5H16v-5a13 13 0 0 1 8-23z" fill="#ffe35a" ${S}/><path d="M16 32h16v4H16zM17 36h14v4H17z" fill="#a8b6c8" ${S}/><path d="M21 40h6v3h-6z" fill="#5f7390" ${S2}/><path d="M18 14a7 7 0 0 1 6-5" ${HL}/><path d="M21 31v-8l3 3 3-3v8" fill="none" stroke="#d69b1c" stroke-width="2"/>`,
  tele: `<rect x="4" y="9" width="40" height="27" rx="3" fill="#3c4660" ${S}/><rect x="8" y="13" width="32" height="19" rx="1.5" fill="#5ad0ff"/><path d="M12 28l8-9 6 6 4-4 6 7z" fill="#2f9fd8"/><path d="M17 36l-3 7M31 36l3 7M12 43h24" ${S}/><path d="M12 17l5-1" ${HL}/>`,
  /* ---- spéciaux ---- */
  etagere: `<path d="M8 6h32v36H8z" fill="#b8793f" ${S}/><path d="M12 10h24v12H12zM12 26h24v12H12z" fill="#6b4426" ${S2}/><path d="M14 14h5v8h-5zM20 16h5v6h-5zM30 30h4v8h-4zM15 30h6v8h-6z" fill="#ffd34d"/>`,
  palette: `<path d="M4 24l20-10 20 10-20 10z" fill="#d6a062" ${S}/><path d="M4 24v6l20 10v-6zM24 34v6l20-10v-6z" fill="#a8703c" ${S}/><path d="M10 21l20 10M16 18l20 10M22 15l18 9" stroke="#a8703c" stroke-width="2"/>`,
  cadenas: `<path d="M15 22v-6a9 9 0 0 1 18 0v6" fill="none" stroke="${OL}" stroke-width="8"/><path d="M15 22v-6a9 9 0 0 1 18 0v6" fill="none" stroke="#a8b6c8" stroke-width="4"/><rect x="9" y="21" width="30" height="22" rx="4" fill="#ffc83a" ${S}/><circle cx="24" cy="30" r="3" fill="${OL}"/><path d="M24 31v6" stroke="${OL}" stroke-width="3" stroke-linecap="round"/>`,
  piquet: `<path d="M18 8l3 36" fill="none" stroke="${OL}" stroke-width="6" stroke-linecap="round"/><path d="M18 8l3 36" fill="none" stroke="#d6a062" stroke-width="3" stroke-linecap="round"/><path d="M19 8l20 5-19 7z" fill="#ff5a3a" ${S}/><path d="M10 44h22" ${S}/>`,
  plan: `<path d="M6 12h30v28H6z" fill="#3a7ad8" ${S}/><path d="M36 12a4 4 0 0 1 8 0v26a4 4 0 0 0-8 0z" fill="#2a5ab0" ${S}/><path d="M10 18h10v8h-10zM22 18h10M22 22h8M10 30h22v6H10z" fill="none" stroke="#fff" stroke-width="1.8" stroke-opacity=".9"/>`,
  pioche: `<path d="M23 14l5 0-3 30h-4z" fill="#c08a52" ${S}/><path d="M4 18c8-8 32-8 40 0-8-3-32-3-40 0z" fill="#a8b6c8" ${S}/><path d="M20 12h8v6h-8z" fill="#5f7390" ${S}/>`,
  /* ---- interface ---- */
  coin: `<circle cx="24" cy="24" r="19" fill="#ffc83a" ${S}/><circle cx="24" cy="24" r="13.5" fill="#ffdb6e" stroke="#d99a16" stroke-width="2"/><path d="M24 14.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.4-5.8-3-5.8 3 1.1-6.4-4.7-4.6 6.5-.9z" fill="#f0a818" stroke="#c8860a" stroke-width="1.4" stroke-linejoin="round"/><path d="M14 17a12 12 0 0 1 6-5" ${HL}/>`,
  gem: `<path d="M14 7h20l9 11-19 24L5 18z" fill="#35d07f" ${S}/><path d="M5 18h38M14 7l4 11 6 24 6-24 4-11M18 18l6-11 6 11" fill="none" stroke="${OL}" stroke-width="1.8" stroke-linejoin="round"/><path d="M11 15l3-4" ${HL}/>`,
  xp: `<path d="M24 4l6 13 14 2-10 10 3 14-13-7-13 7 3-14L4 19l14-2z" fill="#ffd34d" ${S}/><path d="M18 18l4-6" ${HL}/>`,
  pop: `<circle cx="17" cy="15" r="7" fill="#ffd8a8" ${S}/><path d="M5 40c0-9 5-15 12-15s12 6 12 15z" fill="#3a8be0" ${S}/><circle cx="33" cy="17" r="6" fill="#f2c48d" ${S}/><path d="M24 40c0-8 4-13 9-13s10 5 10 13z" fill="#ff7a3a" ${S}/>`,
  happy: `<circle cx="24" cy="24" r="19" fill="#ffd34d" ${S}/><circle cx="17" cy="20" r="2.6" fill="${OL}"/><circle cx="31" cy="20" r="2.6" fill="${OL}"/><path d="M15 28c4 6 14 6 18 0" fill="none" ${S}/>`,
  sad: `<circle cx="24" cy="24" r="19" fill="#ff9a5a" ${S}/><circle cx="17" cy="20" r="2.6" fill="${OL}"/><circle cx="31" cy="20" r="2.6" fill="${OL}"/><path d="M15 33c4-5 14-5 18 0" fill="none" ${S}/>`,
  elec: `<path d="M27 3L9 27h13l-4 18 21-26H25z" fill="#ffd34d" ${S}/>`,
  eau: `<path d="M24 4C18 14 10 22 10 30a14 14 0 0 0 28 0c0-8-8-16-14-26z" fill="#3fb6e8" ${S}/><path d="M17 31a7 7 0 0 0 6 7" ${HL}/>`,
  dech: `<path d="M11 14h26l-3 29H14z" fill="#5aa84d" ${S}/><path d="M8 10h32v5H8zM19 10V6h10v4" fill="#478a3c" ${S}/><path d="M19 20v17M24 20v17M29 20v17" stroke="#2f6b28" stroke-width="2" stroke-linecap="round"/>`,
  feu: `<path d="M24 4c3 8 13 12 13 24a13 13 0 0 1-26 0c0-6 3-10 6-12 0 5 2 7 4 8-1-8 1-14 3-20z" fill="#ff6a2a" ${S}/><path d="M24 26c3 3 6 5 6 9a6 6 0 0 1-12 0c0-3 3-6 6-9z" fill="#ffd34d"/>`,
  pol: `<path d="M24 4l17 6v12c0 11-7 18-17 22C14 40 7 33 7 22V10z" fill="#3a6fd8" ${S}/><path d="M24 13l3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z" fill="#ffd34d" ${S2}/>`,
  san: `<rect x="5" y="5" width="38" height="38" rx="9" fill="#fff" ${S}/><path d="M19 11h10v8h8v10h-8v8H19v-8h-8V19h8z" fill="#ff4d4d" ${S2}/>`,
  land: `<path d="M5 38l8-4 9 3 10-5 11 4v6H5z" fill="#6cc24a" ${S}/><path d="M16 34V22" ${S}/><circle cx="16" cy="17" r="8" fill="#3f9e3a" ${S}/><path d="M32 33V24" ${S}/><circle cx="32" cy="20" r="6" fill="#55b648" ${S}/>`,
  clock: `<circle cx="24" cy="24" r="19" fill="#fff" ${S}/><path d="M24 12v13l8 5" fill="none" ${S}/>`,
  lock: `<path d="M15 22v-6a9 9 0 0 1 18 0v6" fill="none" stroke="${OL}" stroke-width="7"/><path d="M15 22v-6a9 9 0 0 1 18 0v6" fill="none" stroke="#a8b6c8" stroke-width="3"/><rect x="9" y="21" width="30" height="22" rx="4" fill="#8ea3bf" ${S}/><circle cx="24" cy="31" r="3" fill="${OL}"/>`,
  check: `<circle cx="24" cy="24" r="19" fill="#52d24a" ${S}/><path d="M14 25l7 7 13-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`,
  cross: `<circle cx="24" cy="24" r="19" fill="#ff5a5a" ${S}/><path d="M16 16l16 16M32 16L16 32" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`,
  build: `<path d="M12 44V10h4v34z" fill="#ffc83a" ${S}/><path d="M8 10h34v5H8z" fill="#ffc83a" ${S}/><path d="M12 15l4-5M16 15l4-5M24 15l4-5M32 15l4-5" stroke="${OL}" stroke-width="1.6"/><path d="M36 15v12" stroke="${OL}" stroke-width="2"/><path d="M31 27h10v8H31z" fill="#ff7a3a" ${S}/><path d="M6 44h16" ${S}/>`,
  road: `<path d="M16 4h16l12 40H4z" fill="#4b5468" ${S}/><path d="M24 8v6M24 20v7M24 33v8" stroke="#ffd34d" stroke-width="3" stroke-linecap="round"/>`,
  bulldoze: `<path d="M6 30h26v10H6z" fill="#ffc83a" ${S}/><path d="M12 30v-10h12l4 10" fill="#ffc83a" ${S}/><path d="M15 23h7v6h-7z" fill="#bfe9ff" ${S2}/><circle cx="11" cy="40" r="4" fill="#3c4660" ${S2}/><circle cx="27" cy="40" r="4" fill="#3c4660" ${S2}/><path d="M32 33l6-10 6 2-2 18h-8z" fill="#a8b6c8" ${S}/>`,
  box: `<path d="M4 16l20-9 20 9-20 9z" fill="#e0a95a" ${S}/><path d="M4 16v18l20 10V25zM24 25v19l20-10V16z" fill="#c98a3e" ${S}/><path d="M14 11l20 9v7" fill="none" stroke="#a06b2a" stroke-width="2.4"/>`,
  cart: `<path d="M3 8h7l6 24h22l5-17H12" fill="none" ${S}/><path d="M12 15h31l-5 17H16z" fill="#ffc83a" ${S}/><circle cx="18" cy="40" r="4" fill="#fff" ${S}/><circle cx="35" cy="40" r="4" fill="#fff" ${S}/>`,
  globe: `<circle cx="24" cy="24" r="19" fill="#3fa9f0" ${S}/><path d="M12 12c4 3 2 7 6 8s6 5 3 8-6 3-5 8M30 7c-2 4 2 6 5 6s6 5 3 9-6 2-6 7 4 6 2 8" fill="#6cc24a" ${S2}/><circle cx="24" cy="24" r="19" fill="none" ${S}/>`,
  plane: `<path d="M21 7c0-4 6-4 6 0v11l16 9v5l-16-4v9l5 4v4l-8-2-8 2v-4l5-4v-9L5 32v-5l16-9z" fill="#f4f6fa" ${S}/><path d="M24 8v9" ${HL}/><path d="M28 21l9 5" stroke="#3a8be0" stroke-width="2.4" stroke-linecap="round"/>`,
  repair: `<path d="M9 37l17-17 4 4-17 17a2.8 2.8 0 0 1-4-4z" fill="#b9773f" ${S}/><path d="M21 12l9-6 12 12-6 9-6-5-3 1-4-4 1-3z" fill="#a9b3c4" ${S}/><path d="M27 10l6 6" ${HL}/>`,
  storm: `<path d="M12 31a8 8 0 0 1 1-16 11 11 0 0 1 21-3 8 8 0 0 1 2 19z" fill="#8a95ab" ${S}/><path d="M25 27l-6 9h6l-4 9 11-13h-6l4-5z" fill="#ffd34d" ${S2}/>`,
  tornado: `<path d="M6 8h36M10 16h28M15 24h20M19 32h12M22 40h5" stroke="${OL}" stroke-width="7.5" stroke-linecap="round"/><path d="M6 8h36M10 16h28M15 24h20M19 32h12M22 40h5" stroke="#a7b1c4" stroke-width="4.5" stroke-linecap="round"/>`,
  crown: `<path d="M6 16l9 8 9-14 9 14 9-8-4 22H10z" fill="#ffc83a" ${S}/><path d="M10 38h28v5H10z" fill="#e0a12a" ${S}/><circle cx="24" cy="27" r="3" fill="#ff4d6d" ${S2}/>`,
  trophy: `<path d="M14 6h20v10a10 10 0 0 1-20 0z" fill="#ffc83a" ${S}/><path d="M14 9H7c0 7 3 11 8 11M34 9h7c0 7-3 11-8 11" fill="none" ${S}/><path d="M21 26h6v8h-6z" fill="#e0a12a" ${S}/><path d="M14 34h20v8H14z" fill="#a8703c" ${S}/><path d="M19 10v6" ${HL}/>`,
  gift: `<rect x="6" y="18" width="36" height="9" rx="2" fill="#ff5a7a" ${S}/><path d="M9 27h30v15H9z" fill="#ff7a94" ${S}/><path d="M24 18v24" stroke="#ffd34d" stroke-width="6"/><path d="M24 18v24" fill="none" stroke="${OL}" stroke-width="2"/><path d="M24 18c-4-8-12-8-12-3s8 3 12 3c4 0 12 2 12-3s-8-5-12 3z" fill="#ffd34d" ${S2}/>`,
  list: `<rect x="8" y="5" width="32" height="38" rx="4" fill="#fff" ${S}/><path d="M17 4h14v6H17z" fill="#a8b6c8" ${S2}/><path d="M14 19l2 2 4-4M14 28l2 2 4-4M14 37l2 2 4-4" fill="none" stroke="#3cab26" stroke-width="2.4" stroke-linecap="round"/><path d="M24 19h10M24 28h10M24 37h10" stroke="${OL}" stroke-width="2.4" stroke-linecap="round"/>`,
  gear: `<path d="M21 4h6l1 5 4 2 5-3 4 4-3 5 2 4 5 1v6l-5 1-2 4 3 5-4 4-5-3-4 2-1 5h-6l-1-5-4-2-5 3-4-4 3-5-2-4-5-1v-6l5-1 2-4-3-5 4-4 5 3 4-2z" fill="#a8b6c8" ${S}/><circle cx="24" cy="24" r="6" fill="#fff" ${S}/>`,
  ship: `<path d="M4 30h40l-6 12H10z" fill="#e8484a" ${S}/><path d="M10 30V20h28v10" fill="#f4f6fa" ${S}/><path d="M14 20v-8h8v8M26 20v-6h8v6" fill="#3a8be0" ${S2}/><path d="M4 44c4-2 8 2 12 0s8 2 12 0 8 2 12 0" fill="none" stroke="#3fa9f0" stroke-width="2.6" stroke-linecap="round"/>`,
  plus: `<circle cx="24" cy="24" r="19" fill="#52d24a" ${S}/><path d="M24 14v20M14 24h20" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`,
  up: `<path d="M24 5l16 18h-9v19H17V23H8z" fill="#52d24a" ${S}/>`,
  move: `<path d="M24 4l7 8h-4v9h9v-4l8 7-8 7v-4h-9v9h4l-7 8-7-8h4v-9h-9v4l-8-7 8-7v4h9v-9h-4z" fill="#3fa9f0" ${S}/>`,
  play: `<circle cx="24" cy="24" r="19" fill="#3fd8f0" ${S}/><path d="M19 14l14 10-14 10z" fill="#fff" ${S2}/>`,
  heart: `<path d="M24 42S5 30 5 17a9.5 9.5 0 0 1 19-3 9.5 9.5 0 0 1 19 3c0 13-19 25-19 25z" fill="#ff4d6d" ${S}/><path d="M12 15a5 5 0 0 1 5-4" ${HL}/>`,
  eye: `<path d="M3 24s8-13 21-13 21 13 21 13-8 13-21 13S3 24 3 24z" fill="#fff" ${S}/><circle cx="24" cy="24" r="7" fill="#3a8be0" ${S2}/><circle cx="24" cy="24" r="3" fill="${OL}"/>`,
  sun: `<circle cx="24" cy="24" r="9" fill="#ffd34d" ${S}/><path d="M24 4v6M24 38v6M4 24h6M38 24h6M10 10l4 4M34 34l4 4M10 38l4-4M34 14l4-4" stroke="${OL}" stroke-width="2.6" stroke-linecap="round"/>`,
  moon: `<path d="M30 5a19 19 0 1 0 13 26A15 15 0 0 1 30 5z" fill="#ffe680" ${S}/><circle cx="20" cy="22" r="2.2" fill="#e0c050"/><circle cx="27" cy="33" r="3" fill="#e0c050"/>`,
  sound: `<path d="M6 18h8l10-9v30l-10-9H6z" fill="#fff" ${S}/><path d="M30 17a9 9 0 0 1 0 14M35 12a16 16 0 0 1 0 24" fill="none" ${S}/>`,
  music: `<path d="M18 36V10l22-5v26" fill="none" ${S}/><ellipse cx="13" cy="37" rx="6" ry="5" fill="#ff7a3a" ${S}/><ellipse cx="35" cy="32" rx="6" ry="5" fill="#ff7a3a" ${S}/><path d="M18 16l22-5" ${S}/>`,
  speed: `<circle cx="24" cy="26" r="17" fill="#fff" ${S}/><path d="M20 4h8" ${S}/><path d="M24 26l7-8" ${S}/><path d="M24 4v5" ${S}/><circle cx="24" cy="26" r="3" fill="${OL}"/>`,
  star: `<path d="M24 4l6 13 14 2-10 10 3 14-13-7-13 7 3-14L4 19l14-2z" fill="#ffd34d" ${S}/>`,
  pen: `<path d="M8 40l3-10L32 9l7 7-21 21z" fill="#ffc83a" ${S}/><path d="M28 13l7 7" ${S}/><path d="M8 40l3-10 7 7z" fill="#f2d2a8" ${S2}/>`,
  info: `<circle cx="24" cy="24" r="19" fill="#3a8be0" ${S}/><circle cx="24" cy="14" r="3" fill="#fff"/><path d="M24 21v15" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`,
  people: `<circle cx="24" cy="14" r="8" fill="#ffd8a8" ${S}/><path d="M9 42c0-11 7-18 15-18s15 7 15 18z" fill="#3a8be0" ${S}/>`,
  wifi: `<path d="M6 19a26 26 0 0 1 36 0M12 26a17 17 0 0 1 24 0M18 33a8 8 0 0 1 12 0" fill="none" ${S}/><circle cx="24" cy="39" r="3" fill="${OL}"/>`,
  sell: `<path d="M6 22L22 6h18v18L24 40z" fill="#ffc83a" ${S}/><circle cx="32" cy="14" r="3.5" fill="#fff" ${S2}/><path d="M17 25l6 6" stroke="#c8860a" stroke-width="3" stroke-linecap="round"/>`,
  zone: `<path d="M4 4h12v40H4z" fill="#4b5468" ${S}/><path d="M10 8v6M10 20v8M10 34v6" stroke="#ffd34d" stroke-width="2.4" stroke-linecap="round"/><rect x="20" y="5" width="11" height="11" rx="2" fill="#22c55e" ${S2}/><rect x="33" y="5" width="11" height="11" rx="2" fill="#22c55e" ${S2}/><rect x="20" y="19" width="11" height="11" rx="2" fill="#3b82f6" ${S2}/><rect x="33" y="19" width="11" height="11" rx="2" fill="#3b82f6" ${S2}/><rect x="20" y="33" width="11" height="11" rx="2" fill="#eab308" ${S2}/><rect x="33" y="33" width="11" height="11" rx="2" fill="#eab308" ${S2}/>`,
  map: `<path d="M5 10l12-5 14 5 12-5v33l-12 5-14-5-12 5z" fill="#bfe3a8" ${S}/><path d="M17 5v33M31 10v33" ${S2} fill="none"/><path d="M8 26c5-4 9 2 14-1s7-6 12-3" stroke="#3a8be0" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="36" cy="17" r="3.5" fill="#e84a5f" ${S2}/>`,
  smog: `<path d="M10 34c-5 0-7-7-2-9 0-7 9-9 12-4 3-6 13-5 13 2 6-1 9 6 4 10z" fill="#9aa1ab" ${S}/><path d="M14 40h22M18 44h14" stroke="#6b717a" stroke-width="3" stroke-linecap="round"/>`,
  budget: `<circle cx="22" cy="26" r="17" fill="#5cb2ff" ${S}/><path d="M22 26V9a17 17 0 0 1 17 17z" fill="#ffc83a" ${S}/><path d="M22 26l-12 12" stroke="#1b2340" stroke-width="2" stroke-linecap="round"/><circle cx="38" cy="38" r="7" fill="#ffd34d" ${S2}/><path d="M38 35v6" stroke="#b07a10" stroke-width="2" stroke-linecap="round"/>`,
  rule: `<rect x="9" y="5" width="28" height="38" rx="4" fill="#fff" ${S}/><path d="M15 14h16M15 21h16M15 28h9" stroke="#9aa3b4" stroke-width="3" stroke-linecap="round"/><circle cx="34" cy="35" r="8" fill="#22c55e" ${S2}/><path d="M30.5 35l2.5 2.5 4.5-4.5" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`,
  bike: `<circle cx="12" cy="31" r="8" fill="#fff" ${S}/><circle cx="36" cy="31" r="8" fill="#fff" ${S}/><path d="M12 31l7-13h13l4 13M19 18l6 13H12M28 12h6M25 31l7-13" fill="none" stroke="#e84a5f" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>`,
  chat: `<path d="M6 7h36a3 3 0 0 1 3 3v21a3 3 0 0 1-3 3H21l-9 8v-8H6a3 3 0 0 1-3-3V10a3 3 0 0 1 3-3z" fill="#5cb2ff" ${S}/><circle cx="15" cy="20.5" r="2.7" fill="#fff"/><circle cx="24" cy="20.5" r="2.7" fill="#fff"/><circle cx="33" cy="20.5" r="2.7" fill="#fff"/>`,
  car: `<path d="M5 31l4-10c1-2.5 2.5-3.5 5-3.5h20c2.5 0 4 1 5 3.5l4 10v6H5z" fill="#e84a5f" ${S}/><path d="M13 21h22l3 8H10z" fill="#bfe3ff" ${S2}/><circle cx="14" cy="37" r="4.6" fill="#1b2340"/><circle cx="34" cy="37" r="4.6" fill="#1b2340"/><circle cx="14" cy="37" r="1.8" fill="#cbd5e1"/><circle cx="34" cy="37" r="1.8" fill="#cbd5e1"/>`,
  home: `<path d="M5 22L24 6l19 16" fill="none" ${S}/><path d="M10 20v22h28V20L24 9z" fill="#ffc83a" ${S}/><path d="M20 42V30h8v12" fill="#c8743a" ${S}/>`
};

/* ---- icônes en HTML et en image (pour le canevas) ---- */
const svgStr = (id, sz) => `<svg viewBox="0 0 48 48" width="${sz || 48}" height="${sz || 48}" xmlns="http://www.w3.org/2000/svg">${ICO[id] || ICO.info}</svg>`;
/* icônes de l'interface : traits fins d'une seule couleur (style sobre des vrais jeux de gestion).
   Les objets, l'argent et les diamants gardent leurs icônes en couleur. */
const LINE = {
  road: '<path d="M8 3L5 21M16 3l3 18M12 4v3M12 10.5v3M12 17v3"/>',
  zone: '<rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><rect x="13.5" y="13.5" width="7" height="7" rx="1"/>',
  map: '<path d="M9 4L3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
  budget: '<path d="M11 4a8.5 8.5 0 1 0 9 9h-9z"/><path d="M14 3.2A8.5 8.5 0 0 1 20.8 10H14z"/>',
  box: '<path d="M3 8.5L12 4l9 4.5V20H3z"/><path d="M7 20v-7.5h10V20M7 16h10"/>',
  cart: '<path d="M3 4.5h2.5l2.2 10.5h10.6L20.5 8H6.6"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
  globe: '<circle cx="12" cy="12" r="8.8"/><path d="M3.2 12h17.6M12 3.2c2.9 3 2.9 14.6 0 17.6M12 3.2c-2.9 3-2.9 14.6 0 17.6"/>',
  build: '<path d="M5.5 21V4M5.5 4H20M5.5 8.5L10 4M14.5 4v4.5"/><rect x="12" y="8.5" width="5" height="4" rx=".6"/><path d="M3 21h6"/>',
  gift: '<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8M12 8v12M12 8C10 4.5 6.5 4.3 6.5 6.4S9.5 8 12 8zM12 8c2-3.5 5.5-3.7 5.5-1.6S14.5 8 12 8z"/>',
  trophy: '<path d="M7.5 4h9v5a4.5 4.5 0 0 1-9 0z"/><path d="M7.5 6H4.5v1.2a3.3 3.3 0 0 0 3.3 3.3M16.5 6h3v1.2a3.3 3.3 0 0 1-3.3 3.3M12 13.5V18M8.5 20h7"/>',
  list: '<rect x="5" y="4.5" width="14" height="16" rx="2"/><path d="M9.5 4.5V3h5v1.5M8.5 10l1.4 1.4L12.5 9M14.5 10.5h1.5M8.5 15.5l1.4 1.4 2.6-2.4M14.5 16h1.5"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2.8l1.7 2.4 2.9-.6.6 2.9 2.4 1.7-1.5 2.6 1.5 2.6-2.4 1.7-.6 2.9-2.9-.6L12 21.2l-1.7-2.4-2.9.6-.6-2.9-2.4-1.7L5.9 12 4.4 9.4l2.4-1.7.6-2.9 2.9.6z"/>',
  eye: '<path d="M2.5 12S6 5.8 12 5.8 21.5 12 21.5 12 18 18.2 12 18.2 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
  chat: '<path d="M4 5h16v11H9.5L5 19.5V16H4z"/><path d="M8 9.3h8M8 12.3h5"/>',
  cross: '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
  check: '<path d="M4.5 12.5l5 5 10-11"/>',
  move: '<path d="M12 3v18M3 12h18M9.5 5.5L12 3l2.5 2.5M9.5 18.5L12 21l2.5-2.5M5.5 9.5L3 12l2.5 2.5M18.5 9.5L21 12l-2.5 2.5"/>',
  bulldoze: '<path d="M4 7.5h9V13H4zM13 10h3.5l2.5 3v3H4v-3"/><circle cx="7.5" cy="18.5" r="1.6"/><circle cx="15" cy="18.5" r="1.6"/><path d="M19 16l2.2 3"/>',
  people: '<circle cx="9" cy="8" r="3"/><path d="M3.5 19c.5-3.4 2.8-5.4 5.5-5.4s5 2 5.5 5.4"/><circle cx="17" cy="9" r="2.3"/><path d="M15.6 13.7c2.5-.3 4.5 1.4 4.9 4.6"/>',
  info: '<circle cx="12" cy="12" r="8.8"/><path d="M12 11v5.5M12 7.6v.2"/>',
  rule: '<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>',
  lock: '<rect x="5.5" y="10.5" width="13" height="10" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
  pen: '<path d="M4.5 19.5l1-4L16 5l3 3L8.5 18.5z"/><path d="M14 7l3 3"/>',
  sound: '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
  music: '<path d="M9 18V5.5l11-2V16"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
  star: '<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>',
  home: '<path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5M10 20v-5h4v5"/>',
  up: '<path d="M12 20V5M6 11l6-6 6 6"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  sell: '<path d="M3.5 12.5l8.3 8.3 9-9V3.5h-8.5z"/><circle cx="16.3" cy="7.7" r="1.4"/>',
  land: '<path d="M3 18l5.5-8.5 4 5 3-3.5L21 18z"/><path d="M3 20.5h18"/>',
  play: '<path d="M8 5.5l10.5 6.5L8 18.5z"/>'
};
const ic = (id, cls) => LINE[id] ? `<svg class="ico li${cls ? ' ' + cls : ''}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${LINE[id]}</svg>`
  : `<svg class="ico${cls ? ' ' + cls : ''}" viewBox="0 0 48 48" aria-hidden="true">${ICO[id] || ICO.info}</svg>`;
const IMG = {};
function icoImg(id) {
  if (!IMG[id]) {
    const im = new Image();
    im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svgStr(id, 96));
    IMG[id] = im;
  }
  return IMG[id];
}
Object.keys(ICO).forEach(icoImg);
