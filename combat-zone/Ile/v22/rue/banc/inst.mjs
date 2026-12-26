var __defProp = Object.defineProperty;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __esm = (fn, res, err) => function __init() {
  if (err) throw err[0];
  try {
    return fn && (res = (0, fn[__getOwnPropNames(fn)[0]])(fn = 0)), res;
  } catch (e) {
    throw err = [e], e;
  }
};
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};

// Ile/carte_bus.js
function sol(x, y, h, d, noise) {
  const e = (noise(x * 0.011 + 3, y * 0.011 + 5) - 0.5) * 3;
  if (d < 34) {
    let k = so(5, 15, Math.min(seg(LOOP, x, y), seg(COL, x, y)));
    for (const [a, b, r] of PLATS) k = Math.min(k, so(r, r + 9, Math.hypot(x - a, y - b)));
    h = 5 + (h - 5) * (d > 4 ? 1 : 0.06 + 0.94 * k) + e;
    const f = seg(FOSSE, x, y);
    if (f < 5) h -= 1.75 * (1 - so(0.8, 5, f));
    if (x < -78 && y > -46 && y < 76) h += so(1.5, 9, d) * (7 + 4 * noise(x * 0.09, y * 0.09));
  } else h += e + (x < -78 && y > -46 && y < 76 ? 9 : 0);
  return h;
}
function peint(x, y, e, m2) {
  if (Math.abs(x) > 150 || Math.abs(y) > 140) return e;
  for (const [a, b, w, h] of SOLS) if (Math.abs(x - a) < w && Math.abs(y - b) < h) return 0.9;
  for (const s of SENTIERS) if (Math.abs(x - s[0][0]) < 95) e = Math.max(e, (1 - so(0.9, 2.1, seg(s, x, y))) * 0.62);
  const q = (X, Y, r, v) => {
    e = Math.max(e, (1 - so(r * 0.7, r, Math.hypot(x - X, y - Y) + m2 * 7 - 3)) * v);
  };
  q(-104, 6, 34, 0.85);
  q(-100, 38, 24, 0.85);
  q(-98, -24, 22, 0.8);
  q(106, 26, 24, 0.72);
  q(112, 52, 15, 0.7);
  q(-34, -92, 14, 0.62);
  q(-2, -94, 13, 0.6);
  return e;
}
function furnish(k) {
  const [X, Y, d, t] = k === "sana" ? [0, 94, 0, `
 lit_fer -16.800 -5.400 180 .15;lit_fer -16.800 -2.300 180 .15;table_nuit -17.500 -3.800 0 .15;armoire -12.100 -5.900 0 .15;brancard -13.500 -3.300 70 .15;fauteuil_roulant -14.600 -5.600 40 .15;
 caisse_b -6 -2.200 90 .15;armoire -9 -1.750 180 .15;chaise_bois -7.500 -4 20 .15;table_pique -9 -4.300 0 .15;lit_fer -15.500 5.300 90 .15;lit_fer -13.300 5.300 90 .15;lit_fer -16.800 2.300 180 .15;table_nuit -14.400 6.100 0 .15;
 armoire -10.900 5 90 .15;cartons -7 4.900 30 .15;caisse -10 2.100 0 .15;lit_fer 6.700 5.300 90 .15;lit_fer 9.300 5.300 90 .15;chaise_bois 8 5.900 0 .15;fauteuil_roulant 6 2.200 120 .15;brancard 9.700 -5 10 .15;armoire 5.500 -4.700 270 .15;table_nuit 6.200 -5.900 0 .15;lit_fer 16.800 -5.300 0 .15;
 fauteuil_roulant -2.700 .9 70 .15;brancard -10 .75 4 .15;brancard 12.200 -.8 178 .15;chaise_bois -4 -6 10 .15;chaise_bois 3.900 -5.900 90 .15;banc_bois 3.300 -3.500 90 .15;
 lit_fer -16.300 -5.300 270 3.6;lit_fer -13.200 -5.300 270 3.6;lit_fer -11.200 -5.300 270 3.6;lit_fer -5.900 -5.300 270 3.6;lit_fer -16.800 -2.200 180 3.6;lit_fer -12.900 -2.500 90 3.6;lit_fer -10.700 -2.500 90 3.6;table_nuit -12.200 -6.100 0 3.6;table_nuit -14.700 -6.100 0 3.6;fauteuil_roulant -8.900 -4.300 200 3.6;
 lit_fer -16.800 5.500 180 3.6;lit_fer -12.700 2.300 0 3.6;armoire -16 1.750 180 3.6;chaise_bois -12 5.500 40 3.6;lit_fer -10.300 5.500 180 3.6;lit_fer -6.200 5.300 90 3.6;brancard -9 -.7 176 3.6;fauteuil_roulant -3.400 -4 300 3.6;chaise_bois 2 -5.500 0 3.6;banc_bois -4.200 -1 90 3.6;lit_fer 6.100 -5.300 270 3.6;lit_fer 10.300 -5.500 0 3.6;lit_fer 6.200 5.500 180 3.6;armoire 17.300 3 270 3.6;brancard 16.300 -4 60 3.6;
 banc_bois -11 -7.300 0 .15;brancard -7 -8 85 .15;fauteuil_roulant 9.800 -7.700 20 .15;fauteuil_roulant -4.800 -8.300 200 3.6;banc_bois 11.500 -7.300 0 3.6`] : [113, -30, 270, `
 lit_fer -11.900 .8 0 .15;table_nuit -11.200 2.600 0 .15;armoire -15.400 2.500 90 .15;chaise_bois -12.300 -2.300 40 .15;lit_fer -6.900 2.300 0 .15;armoire -10.300 2.700 0 .15;caisse -8 -2.300 10 .15;sac -7 -.6 0 .15;
 lit_fer -4.400 .9 180 .15;table_nuit -5.200 2.600 0 .15;chaise_bois -2.600 -2.400 200 .15;cartons -1.800 1.900 0 .15;lit_fer .8 2.300 180 .15;armoire 2.500 -2.500 180 .15;sacs_noirs 4.100 -2.300 0 .15;
 lit_fer 8.800 .2 0 .15;table_nuit 9.500 1.500 0 .15;armoire 5.300 1.600 90 .15;chaise_bois 6.900 -2 80 .15;banc_bois 15.500 -1.700 90 .15;distributeur 10.500 1.700 90 .15;caisse_b 13 2.600 90 .15;chaise_bois 13.400 .7 180 .15`], a = d * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
  return t.split(";").map((l) => {
    const [n, x, y, r, z] = l.trim().split(/\s+/);
    return `${n} ${(X + x * c - y * s).toFixed(2)} ${(Y + x * s + y * c).toFixed(2)} ${+r + d} ${z}`;
  }).join(";");
}
var LOOP, COL, SENTIERS, FOSSE, PLATS, seg, so, SOLS, MACHINES, GEN, AVION, GRENADE, FORGE, TELS, ARMEE, EXFIL, TOUR, LIBRE, carte_bus_default;
var init_carte_bus = __esm({
  "Ile/carte_bus.js"() {
    LOOP = [[0, -78], [30, -78], [56, -74], [76, -60], [86, -40], [88, -16], [84, 6], [88, 28], [86, 48], [70, 62], [46, 66], [20, 62], [-4, 60], [-28, 64], [-52, 64], [-66, 50], [-70, 30], [-66, 8], [-70, -16], [-78, -38], [-70, -58], [-50, -72], [-26, -78], [0, -78]];
    COL = [[-150, -113], [-124, -105], [-99, -96], [-80, -91], [-60, -84], [-40, -76]];
    SENTIERS = [[[64, -27], [46, -22], [26, -19], [10, -21], [-6, -14], [-24, -6], [-44, 0], [-62, 6]], [[-26, -55], [-20, -40], [-6, -28], [4, -21]], [[17, -8], [24, 10], [14, 30], [4, 54]], [[76, 31], [56, 26], [38, 16], [24, 10]]];
    FOSSE = [[-50, 52], [-38, 34], [-30, 16], [-24, -6], [-30, -26], [-46, -44]];
    PLATS = [[-2, -90, 24], [-26, -62, 11], [24, -92, 18], [-34, -92, 14], [24, -64, 12], [104, -32, 22], [70, -26, 11], [106, 24, 20], [112, 50, 15], [74, 32, 8], [0, 94, 30], [0, 76, 20], [32, 92, 14], [-104, 6, 28], [-100, -26, 20], [-100, 40, 20], [8, -12, 14], [38, 15, 7]];
    seg = (L, x, y) => {
      let d = 1e9;
      for (let i = 1; i < L.length; i++) {
        const a = L[i - 1], b = L[i], dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)));
        d = Math.min(d, Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t));
      }
      return d;
    };
    so = (a, b, x) => {
      const t = Math.max(0, Math.min(1, (x - a) / (b - a)));
      return t * t * (3 - 2 * t);
    };
    SOLS = [[-1, 92.7, 19.5, 9.2], [113.7, -30, 5.3, 16.6], [108, 26, 6.6, 13.6], [22.6, -97.5, 9, 5.8], [114, 54, 8, 11.2], [-104, -33, 11.2, 8], [-26, -61, 5.3, 4], [69, -29, 4, 5.3], [8, -10, 8.3, 3.6], [100, -4, 3.6, 3.7], [73.5, 32, 3.7, 3.6], [38, 17, 3.9, 4], [-20.5, -99.5, 3.4, 2.2], [-88.5, -23.5, 3.4, 2.2], [-80, -24.5, 2.2, 3.2]];
    MACHINES = [[15.6, -91.35, 180], [110.6, -13.1, 180], [105.95, 49.6, 270], [-3.6, 86.98, 0], [-1.2, 101.12, 180], [-88.6, -20.6, 180]];
    GEN = [6.5, 107.5, 90];
    AVION = [95, -8, 270];
    GRENADE = [-80.5, -7, 90];
    FORGE = [97.6, 38.6, 270];
    TELS = [[-31, -54.6, 180], [30.5, -84.5, 180], [119.8, -46, 270], [69, -13.5, 90], [98.6, 3.6, 250], [122, 33, 270], [-24, 86, 60], [27, 103, 200], [-83, 46, 120], [-116, -24, 90], [-14, -19, 300], [34.5, 22.5, 160]];
    ARMEE = [[-99, -96], [-80, -91], [-60, -86], [-44, -88.5], [-31, -92]];
    EXFIL = [-104, 6];
    TOUR = [0, 1, 2, 3, 4].map((i) => {
      const a = (90 + 72 * i) * Math.PI / 180;
      return [+(EXFIL[0] + 13 * Math.cos(a)).toFixed(1), +(EXFIL[1] + 13 * Math.sin(a)).toFixed(1), 72 * i];
    });
    LIBRE = [...MACHINES, GEN, AVION, GRENADE, FORGE, ...TELS, ...ARMEE, [-90, -93.5], [-70, -88.5], [-52, -87], [-38, -90]];
    for (let i = -20; i <= 20; i += 4) for (let j = -20; j <= 20; j += 4) if (Math.hypot(i, j) < 21) LIBRE.push([EXFIL[0] + i, EXFIL[1] + j]);
    for (const s of SENTIERS) for (let i = 1; i < s.length; i++) for (let k = 0; k < 1; k += 0.18) LIBRE.push([s[i - 1][0] + (s[i][0] - s[i - 1][0]) * k, s[i - 1][1] + (s[i][1] - s[i - 1][1]) * k]);
    carte_bus_default = {
      id: "ligne",
      zom: 1,
      t: "Ligne 13",
      s: "Un vieux bus relie cinq lieux perdus dans la brume",
      n: 4,
      lim: [[-104, -100], [-40, -111], [42, -112], [98, -98], [127, -60], [129, 8], [125, 66], [98, 100], [40, 121], [-34, 121], [-90, 102], [-126, 66], [-131, 4], [-124, -52]],
      bord: "rien",
      autour: "montagne",
      terre: 0.44,
      relief: 1.1,
      sol,
      peint,
      depart: [[-7, -94.5, 0], [-4, -95.5, 0], [-1, -95.5, 0], [2, -94.5, 0]],
      routes: [LOOP, COL],
      arrets: [[17, -78, "Le P\xE9age"], [87.4, -27, "Le Motel"], [88, 25, "La Scierie"], [9, 60.5, "Le Sanatorium"], [-67, 4, "La Carri\xE8re"]],
      machines: MACHINES,
      gen: GEN,
      avion: AVION,
      grenade: GRENADE,
      forge: FORGE,
      tels: TELS,
      armee: { route: ARMEE, place: [-24, -91] },
      exfil: { place: EXFIL, r: 16, helicos: TOUR, route: [[-68, 8], [-78, 8], [-90, 7]] },
      libre: LIBRE,
      air: { brume: [0.335, 0.365, 0.39], dens: 0.031, soleil: [1, 0.84, 0.66], force: 1.35, lum: 0.86, ciel: 0.97, teinte: [0.84, 0.9, 0.98] },
      dalles: [["bitume", 0, -78, 50, 25], ["bitume", 99, -30, 15, 38], ["pave", 0, 75.5, 7, 17], ["beton", 104, 26, 8, 20], ["beton", -1, 106, 22, 9]],
      o: [
        // Le Péage: the toll, its garage, the keeper's house, the queue that never got through
        `halle_peage 0 -78 0;garage 22 -97.500 180;prefa_double -20.500 -99.500 180;maison -26 -61 0;cabane_tole 25 -61 180;caisse_armee 8.500 -98 180;abribus 21 -84.500 180;arret_13 16 -83.300 180;panneau_ferme -30 -83.500 100;auto_blanche -2 -84.500 91;fourgon 1 -71.500 268;auto_rouge -13 -84.200 87;break_bleu -20 -84.800 94;camionnette -14 -71.800 262;auto_brulee -22 -70.400 100;camion 35 -71 80;auto_retournee 40 -86 40;barrage 8.600 -88 20;barrage 9 -86.200 80;barrage -9 -90 0;barrage -10 -68 10;barriere -8.700 -73.800 80;barriere -8.900 -84 95;cone 10 -73.500 0;cone 11.200 -74.200 0;cone -11 -81.900 0;gabions -13 -92 0;gabions -17.300 -92 0;sacs_sable -40 -98 200;table_pique 34 -64 20;table_pique 39 -61 80;banc_bois 30 -68 0;poubelle_metal 28.300 -68.600 0;cabine_tel 19 -66 180;distributeur 14.500 -65.500 180;lampadaire 13 -86.500 90;lampadaire -9.500 -67 270;lampadaire 34 -82.500 100;cloture_bois -35 -69 0;cloture_bois -16.500 -68 6;cloture_bois -40 -63.500 90;cloture_bois -13 -61 90;velo -21 -65.900 20;stere -35.500 -58 90;auvent -36 -51 0;table_pique -18.500 -62 0;pneu 29.700 -91 0;pneu 29.700 -91 0 .2;pneu 29.900 -91.100 40 .4;pneu 31 -92 0;fut 13 -92.500 0;fut 13.700 -92 0;tonneaux 34 -97 0;auto_calee 34 -91.500 8;benne_usee 12.500 -103 0;caisse_b -14.500 -98 20;caisse_b -14.300 -99.700 95;jerrican 10.500 -98.500 40;jerrican 10.900 -98.200 0;sac -7 -92 0;sac -6.300 -92.300 0;mat_route 45 -84 180;panneau_ferme -46 -83 60;herissons -52 -92 12`,
        // Le Motel: five rooms, the reception, cars that were loaded too late
        `maison_motel 113 -30 270;maison 69 -29 90;enseigne_motel 95.500 -50 6;abribus 95 -20.500 270;arret_13 92.300 -25 270;auto_rouge 103 -20 88;break_bleu 103 -25.500 94;auto_brulee 102.500 -38.500 82;auto_blanche 96 -43.500 14;camionnette 103.500 -31 270;distributeur 107.100 -47.400 0;machine_cafe 108 -47.400 0;caisse 101 -22.500 30;sac 100.500 -26.600 0;sac 101 -27.200 0;cartons 100 -33.500 20;conteneur_a 121.500 -18 88;benne_verte 118.500 -26.500 90;benne_noire 118.500 -33 90;table_pique 121.500 -39 10;parasol 121.500 -38 0;table_pique 121 -34.500 70;bac_roulant 118.300 -37.500 0;toboggan 72 -14 30;portique 66.500 -9 100;tourniquet 75 -8.500 0;banc_bois 76.500 -14 90;cloture_bois 63 -34 90;cloture_bois 63 -23 90;cloture_bois 68.500 -39.500 0;velo 74.600 -24.500 100;lampadaire 94 -34 0;lampadaire 94.500 -12 0;auto_retournee 77 -46 20;cabane 100 -4 180;fut 104.800 -7 0;fut 105.400 -6.500 0;stere 97.500 .5 80;barriere_ville 92.600 -40 95;barriere_ville 92.600 -37 88;armoire 105 -44.500 80;lit_fer 106 -11 20;panneau_morts 116.800 -14.300 180`,
        furnish("motel"),
        // La Scierie: the long shed, the store, logs and planks waiting
        `halle_scierie 108 26 270;entrepot 114 54 270;cabane 73.500 32 90;caisse_armee 96.500 52 270;abribus 95 19 270;arret_13 92.500 23 270;panneau_scierie 93.500 10 262;grumes 98 12 92;grumes 101.200 11.600 88;grumes 99.700 11.800 90 1.150;grumes 97 45.500 5;grumes 76 42 78;tas_planches 97.600 31 90;tas_planches 96 31.200 88;tas_planches 98.500 34.800 6;tas_planches 118 20 90;tas_planches 119.700 24.500 92;tas_planches 118 29.500 88;stere 79 23 88;stere 78.800 27 92;stere 101 63 0;tracteur_rouge 100 6 220;camion 94 -1 185;chariot 102 42 60;bois_mort 105 12 20;bois_mort 106.500 11 100;fut 110.500 40.800 0;fut 111.200 41 0;fut 110.800 41.600 0;jerrican 105 40.300 0;caisse 103.800 50.500 90;caisse_b 104 53 20;grumes 108 26.500 90 .74 .7;tas_planches 106.200 34 90;tas_planches 110 17 92;lampadaire 93.800 33 0;auto_brulee 78 12 100;benne_usee 120.500 36 90;rayonnage 114.500 57 90 .15;rayonnage 118.500 50.500 0 .15;cloture_bois 122.500 14 92;cloture_bois 123 25 90;pile_auto 121 44 80;table_pique 71 39.500 30;poubelle_zinc 71 27.500 0`,
        // Le Sanatorium: its garden, its graves, the yard behind with the generator
        `maison_sana 0 94 0;pilier -4 68 0;pilier 4 68 0;mur_pierre -7 68 0;mur_pierre -12 68 0;mur_pierre -17 68.200 -4;mur_pierre 7 68 0;mur_pierre 12 68 0;mur_pierre 17 68 0;mur_pierre 22 68.300 7;mur_pierre 27 69.200 13;mur_pierre -22 69 -14;fontaine 0 75.500 0;panneau_sana -8.500 66.900 0;abribus 13.500 66.300 0;arret_13 8.500 65.200 0;ambulance 9 77 62;auto_blanche -11 74 280;brancard -5.500 80.500 30;brancard 6 82.200 80;fauteuil_roulant -3.500 83 20;fauteuil_roulant 11.500 82.500 210;banc_bois -7.500 72 10;banc_bois 7.500 71.300 350;arbre_b -17 76 0;arbre_a 20 75 0;arbre_a -26 82 40;arbre_b 27 80 90;lampadaire -4.800 70.500 90;lampadaire 14 71 180;tombe_1 29 90 0;tombe_1 29 93.500 4;tombe_2 29.500 97 0;tombe_3 33.500 90 0;tombe_1 33.500 93.500 -3;tombe_2 33.300 97 12;tombe_3 37.500 90.500 0;tombe_2 37.300 94 0;tombe_1 37.500 97.400 6;tombe_3 41 93 -8;cloture_bois 25 87 90;cloture_bois 25 99 90;cloture_bois 33 101.500 0;cloture_bois 43.800 96 90;cabane_tole -13 111 0;silo 18.500 111 0;conteneur_c 9 113.500 4;futs_peints 11.500 109 0;fut 12.500 106 0;fut 2 110.500 0;benne 14.500 103.200 0;poubelle_metal 8.500 102.300 0;sacs_noirs 10.500 102.400 0;armoire -7 102.500 170;lit_fer -10 104.500 30;lit_fer -15.500 103.800 100;brancard -4.500 111 80;break_armee -25 98 10;caisse_b -22 103 0;gabions -23.500 90 90;gabions 21.500 85 80;sacs_sable -18.500 79.500 160;panneau_morts 21 93.700 90;fourgon 24 73.500 285;barriere 17.500 84.500 100;barriere -21.800 85.500 95`,
        furnish("sana"),
        // La Carrière: the crusher, the machines, the offices, and the open ground for the helicopters
        `concasseur -98 41 0;tas_sable -98 41 0 -.1 1.25;tas_terre -92 48 0;tas_sable -108 48 0;silo -117 38 0;silo -117 45 0;tuyaux -112 33.500 0;bulldozer -84 36 205;camion -80 27 172;bulldozer -114 -20 40;betonniere -90 30 0;prefa_double -88.500 -23.500 0;prefa -80 -24.500 90;entrepot -104 -33 0;caisse_armee -76 18 90;abribus -74 -3 90;arret_13 -71.800 1 90;panneau_carriere -75 12 80;conteneur_a -119 26 80;conteneur_c -122 -8 95;conteneur_b -84 -32 10;tas_terre -119 -14 0;tas_terre -86 53 0;rocher_2 -122 20 40;rocher_3 -110 53 100;rocher_2 -120 54 10;rocher_1 -90 42 0;rocher_1 -101 48.500 80;rocher_1 -82 42 200;rocher_2 -121 -27 200;pneu -82 32 0;pneu -81 31.500 0;pneu -81.500 31.900 0 .2;fut -84.500 -21 0;fut -83.900 -21.500 0;futs_peints -93.700 -26.500 0;tonneaux -92 -34 90;caisse_b -83.500 -10.500 10;caisse_b -83.200 -3.700 84;cone -86 10 0;cone -86 3 0;cone -88.500 17 0;barriere_b -86.500 13 95;barriere_b -86.500 -2 85;balisage -78 38 20;lampadaire -76 -11 180;lampadaire -77 24 180;camion_armee -86.500 -41 160;chariot -96.500 -23 250;rayonnage -108 -35 90 .15;caisse_b -99 -35 0 .15;cartons -101 -30 0 .15;cabine_tel -86 -20.300 180;benne_pleine -78.500 -19 90`,
        // Between the places: never long without something
        `chapelle 8 -10 0;tombe_3 -1.500 -17.500 0;tombe_1 -4 -10 5;tombe_2 -3.500 -7 0;tombe_1 0 -3.500 -4;tombe_2 4 -3.500 90;tombe_3 19 -16 0;banc_bois 14.500 -19 160;mur_pierre -6.500 -21 8;mur_pierre 24 -13 80;mur_pierre 24 -4 95;pont_pierre -24.400 -6 105 .02;cabane 38 17 190;stere 43.500 15 80;auvent 34 25 10;camion_armee 34 -46 40;caisse_b 31.500 -49 0;caisse_b 37.500 -43.500 60;caisse 30.500 -45.500 20;auto_retournee 47 -14 70;auto_brulee 58 -56 30;tracteur 52 40 200;botte_ronde 47 38 0;botte_ronde 50 34 40;auto_blanche 60 73 95;break_bleu 34 72.500 80;barque -34.500 24 60;auto_calee -44 72 95;herissons -38 74 10;auto_rouge -64.500 65.500 120;camionnette -83.500 -46 150;auto_brulee -79.500 -62 30;fourgon -60 -60 130;table_pique -51 -52 20;auvent -55 -46 40;stere -50 -47 10;mur_pierre -44 -6 100;mur_pierre 48 -30 70;cloture_bois 54 14 60;cloture_bois 60 48 30;cloture_bois 12 40 80;cloture_bois -14 34 100;cloture_bois 10 -46 10;cloture_bois 21 -44 -8;cloture_bois -52 14 80;guerite`.replace(";guerite", "")
      ].join(";"),
      semis: [["sapin", 540], ["arbre_b", 24], ["bois_mort", 40], ["rocher_1", 22], ["rocher_2", 9], ["buisson_1", 110], ["buisson_0", 34], ["rocher_0", 26], ["fut", 7], ["pneu", 8], ["jerrican", 6], ["caisse", 4]],
      ceinture: [["sapin", 560], ["rocher_2", 46], ["rocher_3", 40], ["arbre_b", 30]]
    };
  }
});

// Ile/carte_ville.js
var LIEUX, file, MURS, ROUTES, ECLATS, POSTES, large, carte_ville_default;
var init_carte_ville = __esm({
  "Ile/carte_ville.js"() {
    LIEUX = {
      // ---------- The square: monument, café, town hall, church ----------
      place: `monument 1 4 0;commerce_cafe 18 28 0;mairie_ecole -27 5 90;eglise_creuse -11 41 0;immeuble_eventre 27 12.5 -90;maison_eventree 27 -13 -90;etage -14 -23.5 180;commerce 14 -28 180;
terre_gravats_b -7 -2 0;terre_paves 9 9 40;kiosque_musique -10.5 5.5 90;etal_b 4.2 17.2 -8;etal_c 12.4 9.6 75;terrasse 16.6 20.4 0;terrasse 13.2 18.8 40;banc_vert -4.6 11.5 60;banc_vert 7.5 -1.5 -70;banc_bois -5.5 -2 130;reverbere -14.5 -4.5 0;reverbere 15.5 17.5 180;reverbere -14.5 17.5 0;reverbere 15.5 -5.5 180;auto_brulee 11.5 -2.5 35;auto_retournee 9.5 -10.3 -50;velo -4 19.5 20;cartons 17.8 21.2 40;sacs_sable 5.5 -10.5 8;barriere_ville -12 9.5 80;cabine_tel 15.5 21.5 0;poubelle_zinc 14 13 0;bois_arbre -16.5 13.5 40;bois_arbre 15.6 5.5 200`,
      // ---------- South: the way in, the coach across the road ----------
      sud: `car_brule 1.5 -76 72;panneau_ville 5.6 -57.5 -6;maison_basse -18 -54 180;residence 17 -55 180;reverbere -4.8 -34 0;reverbere 4.8 -50 180;break_bleu -4.6 -61 12;auto_blanche 5 -45.5 160;terre_gravats 8.5 -47 0;barrage -7.5 -66 60;barrage -7 -64 100;poteau_couche -8 -36.5 200;caisse_armee 9.7 -57.6 270;sacs_noirs 5.6 -36.5 0;bac_vert 4.8 -37.6 10;bac_brun 5.6 -38 80;muret_ruine_b -7.5 -47 90;toit_effondre -26.5 -47.5 30;barricade 11.5 -47.8 4;linge -6 -58.5 80`,
      // ---------- West: the street the army will take, the school yard, the back gardens ----------
      ouest: `maison_eventree -35 -21.5 180;maison -50 -21.5 180;maison_bourg -77 8 90;etage -75.5 -21.5 90;maison_basse -53 -47 145;reverbere -24 -14.8 90;reverbere -46 -4.6 -90;reverbere -66.5 -13.5 90;toboggan -40 14 20;tourniquet -43 7 0;portique -38 -.5 90;bois_arbre -36.5 9 120;muret -33 19.5 0;muret -36.2 19.6 0;muret_ruine_b -40.5 19.4 0;banc_bois -33.2 -2.4 90;tricycle -40.5 3.5 70;fourgon -30 -34.8 80;linge -43 -28.5 0;linge -42.5 -31.3 4;tas_bois -56.5 -29.5 90;cloture_bois -44.5 -36 2;auto_rouge -57.5 -14.5 190;bac_plein -43.6 -16 0;table_pique -50.5 -29 30;abribus -59.5 -3.5 -80;muret_ruine_a -56.5 6 90;muret_ruine_c -56 14 95;terre_gravats -54.5 10.5 0;cabanon -48.5 5 -90`,
      // ---------- North-west: the graveyard, a gutted building, the alley ----------
      nordouest: `immeuble_eventre -47 28.5 -90;etage -70 36 90;tombe_a -23 32 0;tombe_b -25.2 32.3 4;tombe_a -27.5 32 -3;tombe_b -30 32.2 0;tombe_b -23 37 0;tombe_a -25.300 37.3 6;tombe_a -27.7 36.8 0;tombe_b -30.2 37.2 -5;tombe_a -23.2 42 3;tombe_b -25.6 41.8 0;tombe_a -30 42.1 8;bois_arbre -33.5 40 10;cloture_bois -27 27.6 0;banc_bois -21.5 27.3 180;muret_ruine_b -35.5 33 90;car_brule -59.5 47 118;maison_bourg -36 65 180;maison_ruine -53.5 60.5 215;camionnette -57 22 176;reverbere -51 40.5 200;caisse_armee -64 32.6 90;terre_briques -41 38.5 30;toit_effondre -38 23.8 90;benne_usee -54 34.5 90;linge -39.5 45.8 -30`,
      // ---------- North: the street behind the church, the barricade of the last ones ----------
      nord: `maison_eventree 21.5 66.5 0;maison_basse -8.5 68 0;barricade 5 74.5 5;barricade 9.6 74.9 -6;auto_brulee 1.6 76 80;camion_armee 12.6 71.5 100;reverbere 2.2 33 0;reverbere 11.5 45 180;reverbere 2.8 61 0;camionnette 1.6 43 -4;terre_gravats 2 29.5 0;terre_gravats_b 11.6 39.5 0;muret_ruine_c 24.5 35.4 4;muret_ruine_b 29 35.6 0;tonneaux 14 36 90;cartons 21 34.2 0;caisse_b 17 34.6 20;abribus_bleu -4 58 200;velo 12.4 50.6 60;sacs_noirs 12.8 34.2 0;poubelle_metal 24.8 25.2 0`,
      // ---------- North-east: the stadium, open to the sky ----------
      stade: `but 38.4 54 -90;but 73.6 54 90;lampadaire 41 71 -60;lampadaire 71 71 -120;lampadaire 71.5 38 120;banc_bois 49 72.5 180;banc_bois 53 72.7 180;banc_bois 57 72.5 180;ambulance 38.5 45.5 205;tente 76.800 67.6 0;cabanon 33.5 61.5 -90`,
      // ---------- East: the checkpoint that did not hold ----------
      est: `etage 46 16 90;maison_basse 43 -14.5 180;camion_couche 72.5 -6.5 8;break_armee 66.5 1.8 60;guet 80 3.6 0;tente 77 -14 0;gabions 71 .5 90;gabions 71 -13 90;gabions 79.5 -20.5 0;sacs_sable 67 -11.5 -90;herissons 64.5 -4.2 80;barbeles 66.5 -7.6 78;barbeles 67.2 5.8 95;barbeles 75.300 -8.6 20;panneau_zone 61 -.2 -90;caisse_armee 75.300 .4 90;futs_peints 80.5 -6 0;groupe 74.300 -10.5 0;barriere_b 62.5 -9.5 100;reverbere 37.5 -6.8 90;reverbere 54.5 4 -90;auto_blanche 40.300 2.6 95;auto_brulee 48.5 -5.2 70;terre_gravats 36 21.5 0;maison 71.8 28 -90;maison_eventree 71.6 16 -90;linge 35.2 13.5 90;maison_brulee 34.6 29.6 90;bois_arbre 52.300 27.5 70;terre_briques 33.8 -8.5 0;muret_ruine_c 52.5 -14 88;bac_plein 35.300 -17.5 20`,
      // ---------- South-east: garage, back yards ----------
      sudest: `garage 75 -30 -90;maison 43 -29.5 0;maison_brulee 60 -47 -40;etage 40 -56 180;auto_calee 66 -20.5 5;pile_auto 81 -41.5 80;pile_auto 78.5 -44 30;pneu 65.300 -27 0;pneu 65.8 -26.4 40;pneu 65.5 -26.7 0 .25;tracteur 79 -47 30;reverbere 53.5 -37.5 200;reverbere 27 -45 90;tonneaux 32 -23.5 0;tas_bois 50.5 -24 80;linge 38 -21.800 2;toit_effondre 53.5 -26.5 -60;camion 50 -44.5 112;muret_ruine_b 29 -47.8 0;balisage 23.5 -41.8 0;cone 17.5 -40 0;cone 22.5 -44.6 0`,
      // ---------- Behind the houses, along the edge ----------
      bord: `grange_atelier -34 -63 180;cabane_tole -66 -45 150;chalet 56 -57.5 200;bois_arbre -8.5 -50 0;bois_arbre 30 -62 60;bois_arbre -64 21 0;bois_arbre -20 60 0;bois_arbre 30 47 100;bois_arbre 66 -55.5 10`
    };
    file = (k, x, y, X, Y, pas, trous = "") => {
      const n = Math.round(Math.hypot(X - x, Y - y) / pas), d = (Math.atan2(Y - y, X - x) * 180 / Math.PI).toFixed(1), L = [];
      for (let i = 0; i < n; i++) if (!trous.includes(i)) L.push(`${k} ${(x + (X - x) * (i + 0.5) / n).toFixed(2)} ${(y + (Y - y) * (i + 0.5) / n).toFixed(2)} ${d}`);
      return L.join(";");
    };
    MURS = [file("muret", -29.6, -18, -20.9, -18, 3, "1"), file("muret", -67.4, -4, -67.2, 23, 3, "25"), file("muret", -30.5, 62.4, -15.8, 62.6, 3, "2"), file("muret", -40, -46, -31, -46.4, 3, "1"), file("muret", 33.5, -46.9, 48.5, -45, 3, "2"), file("muret", 64.4, 8.5, 63.6, 35.5, 3, "147"), file("grillage", 46, 39.4, 67, 35.2, 2.1, "348"), file("muret", -52, -34, -44.5, -35.6, 3), file("cloture_bois", 24.5, 39.5, 34, 34.5, 10.4), file("muret", -20.5, -33.5, -8, -33.8, 3, "2")];
    ROUTES = [
      [[0, -120], [0, -78], [0, -58], [-1, -42], [0, -26], [0, -14]],
      [[-120, -4], [-86, -6], [-62, -9], [-34, -10.8], [-14, -10.5]],
      [[18, 0], [34, -1], [50, -3], [70, -5], [86, -5], [120, -4]],
      [[6, 20], [7, 34], [7, 48], [7, 62], [6, 80], [6, 120]],
      [[-1, -42], [-24, -41], [-46, -38], [-59, -28], [-62, -9], [-62, 12], [-60, 30], [-50, 46], [-32, 56], [-12, 58], [7, 55]],
      [[-1, -42], [20, -42.5], [42, -39], [56, -31], [60, -16], [59, -4], [58, 14], [52, 30], [38, 38], [24, 46], [7, 49]]
    ];
    ECLATS = ROUTES.flatMap((R, k) => k === 1 ? [] : R.slice(1).flatMap((p, i) => {
      const a = R[i], l = Math.hypot(p[0] - a[0], p[1] - a[1]), n = Math.round(l / 11);
      return Array.from({ length: n }, (_, j) => {
        const t = (j + 0.5) / n, w = Math.sin(i * 5.1 + j * 2.7 + k) * 3.6, x = a[0] + (p[0] - a[0]) * t - (p[1] - a[1]) / l * w, y = a[1] + (p[1] - a[1]) * t + (p[0] - a[0]) / l * w;
        return Math.max(Math.abs(x), Math.abs(y)) < 79 ? `terre_eclats_${"ab"[(i + j) % 2]} ${x.toFixed(1)} ${y.toFixed(1)} ${(i * 77 + j * 131) % 360}` : "";
      }).filter(Boolean);
    }));
    POSTES = { machines: [[-20.5, 11.6, 90], [12, 28.6, 270], [-24.9, -55.5, 270], [37.3, -28.4, 270], [-41.4, 33.2, 90], [40.1, 11.6, 270]], gen: [-46.2, 15.2, 0], avion: [29.8, -31.5, 180], grenade: [-20.3, 24.2, 0], forge: [65.5, -35.5, 270], tels: [[-19.3, -16.6, 180], [22.6, 20.7, 0], [-24, 45, 0], [30.5, 56, 90], [66, 24.3, 90], [70, -17, 90], [50, -50, 0], [-24.5, -37, 0], [-66, -34, 0], [-70, 20, 90], [-44, 56.5, 0], [13, 57, 270]] };
    large = (p) => [-2.4, 0, 2.4].flatMap((a) => [-2.4, 0, 2.4].map((b) => [p[0] + a, p[1] + b]));
    carte_ville_default = {
      id: "valbrune",
      zom: 1,
      t: "Valbrune",
      s: "Une petite ville en ruine, la nuit tombe",
      n: 4,
      lim: [[-84, -52], [-44, -72], [0, -81], [46, -70], [82, -52], [87, -4], [82, 72], [34, 79], [-6, 80], [-46, 74], [-82, 48], [-87, 0]],
      bord: "muret",
      autour: "village",
      terre: 0.95,
      relief: 0.35,
      // Holes left by the shells.
      buttes: [[11, -7, 3.6, -0.75], [7, 37, 3.8, -0.85], [43, -3.5, 3.8, -0.8], [20, -42.5, 4, -0.9], [-44, 1, 3.2, -0.65], [58, 14, 3.6, -0.75], [-61, 30, 3.6, -0.7], [54, -33, 3.5, -0.7], [-29, 46, 3.2, -0.6]],
      depart: [[-1.5, -66, 0], [0.8, -67, 0], [2.8, -65.5, 0], [-3.4, -67.5, 0]],
      routes: ROUTES,
      dalles: [["pave", 0, 4, 42, 36], ["pave", -11, 20.5, 13, 8], ["pave", -39, 5, 15, 20], ["beton", 18, -37, 18, 5], ["bitume", 74, -6, 18, 26], ["beton", 66, -30, 8, 14], ["pave", -27, 37, 14, 18], ["beton", -5.2, -26, 2.8, 19], ["beton", 5.3, -26.5, 2.8, 20], ["beton", 5.3, -54, 2.8, 15], ["beton", -44, -5.6, 32, 2.8, -3.7], ["beton", -43, -15.1, 36, 2.8, -3.7], ["beton", 43, 2.7, 22, 2.6, -7], ["beton", 42, -7.3, 24, 2.6, -7], ["beton", 2.3, 40, 2.6, 30], ["beton", 11.8, 46, 2.4, 14]],
      portes: { maison_eventree: [[-0.1, -4.2, "s"], [-0.4, 4.2, "n"], [4.8, 3, "e"]], immeuble_eventre: [[-1.05, -5, "s"], [-0.65, 5, "n"], [6.2, -1.5, "e"]], maison_basse: [[-1.7, -3.8, "s"], [4.25, -3.8, "s"], [4.1, 3.8, "n"], [-1.1, 3.8, "n"]], commerce_cafe: [[0, -4.1, "s"], [2.85, -4.1, "s"], [3.1, 4.1, "n"], [-3.1, 4.1, "n"]], mairie_ecole: [[0, -4.8, "s"], [0, 4.8, "n"], [8.2, 4.8, "n"], [10.8, 0, "e"]], eglise_creuse: [[0, -17.2, "s"], [2.7, -14.5, "e"], [6.3, -1.35, "e"], [-6.3, -2.2, "w"], [0, 12.5, "n"]] },
      ...POSTES,
      armee: { route: [[-86, -6], [-62, -9], [-34, -10.8], [-12, -10.5]], place: [-9, -7] },
      exfil: { place: [56, 54], r: 16, helicos: [[56, 54, 0], [46, 48, 30], [66, 48, -30], [47, 62, 150], [65, 62, 210]], route: [[7, 49], [24, 46], [38, 43], [56, 54]] },
      libre: [[-9, -7], ...POSTES.machines, ...POSTES.tels, ...[POSTES.gen, POSTES.avion, POSTES.grenade, POSTES.forge].flatMap(large), ...Array.from({ length: 49 }, (_, i) => [56 + (i % 7 - 3) * 5, 54 + ((i / 7 | 0) - 3) * 5])],
      // The light: the sun has just gone behind the western hills.
      soir: { cap: [-0.86, 0.27, -0.2] },
      air: { brume: [0.098, 0.118, 0.15], dens: 98e-4, soleil: [1, 0.6, 0.4], force: 1.35, lum: 1.9, ciel: 0.5, teinte: [0.6, 0.7, 0.9] },
      feux: [[11.5, -2.5, 1.15, 19, 0.75], [3, -75, 1.4, 15, 1.2], [-59.5, 47, 1.3, 17, 1.4], [48.5, -5.2, 1.1, 0, 0.7], [72, -3, 1, 17, 0.3], [24.5, -10, 0.8, 0], [-46, 31, 0.9, 0], [7.2, 75, 0.9, 0, 0.8]],
      fumees: [[27, 12, 8, 1.8], [-27, -2, 6, 1.5]],
      cierge: [-11, 49.6, 1.9],
      bougies: [[-10.5, 49.7, 1.57], [-11.4, 49.7, 1.6], [-11.8, 49.5, 1.53], [-10, 49.5, 1.58]],
      lampes: [[-14.5, 17.5, 0, "clignote"], [4.8, -50, 180, "fixe"]],
      o: [...Object.values(LIEUX), ...MURS, ...ECLATS].join(";").replace(/\n/g, ""),
      semis: [["rocher_0", 26], ["terre_planches", 18], ["terre_eclats_a", 16], ["terre_gravats_b", 12], ["caisse", 10], ["fut", 9], ["sacs_noirs", 9], ["pneu", 14], ["poubelle_zinc", 5], ["jerrican", 4], ["buisson_1", 34], ["buisson_3", 36], ["bois_mort", 14], ["cartons", 4]],
      loin: "maison_bourg -98 8 90;residence -101 -24 90;maison -97 -43 70;etage -76 -70 140;maison_bourg -50 -84 165;etage -24 -93 175;maison 15 -93 185;residence 35 -88 195;etage 62 -79 208;maison_bourg 93 -63 240;maison 101 -38 265;residence 103 14 270;etage 99 41 272;maison_bourg 97 65 285;etage 64 92 -6;maison 42 97 0;residence 21 95 -4;maison_bourg -13 94 5;etage -36 91 14;maison -62 80 32;maison_bourg -85 66 42;etage -101 42 80;chateau_eau 118 92 0;immeuble_angle -120 -70 60",
      ceinture: [["bois_arbre", 16], ["arbre_a", 26], ["arbre_b", 22], ["sapin", 92]]
    };
  }
});

// Ile/decor_liste.js
var PLUS, INDUS, VILLAGE, RURAL, MULTI, PEU;
var init_decor_liste = __esm({
  "Ile/decor_liste.js"() {
    PLUS = {
      ligne: {
        o: `valises -7.300 -83 20;valises -17.200 -73.700 -40;poussette -11.600 -73.600 70;bidons 13.500 -96.400 70;jantes 29.300 -93.600 0;chariot_outils 27.200 -92.200 12;palettes 36.500 -99.500 4;borne_incendie 24.600 -84.900 0;sacs_ciment -13.600 -95.200 8;panneau_glissant 15.800 -67.800 0;televiseur -24.300 -56.100 10;escabeau 18.600 -92.300 60;
valises 105 -23.200 100;valise 101.500 -36.400 30;chaises_plastique 119.400 -41.300 30;detritus 118.300 -29.600 0;televiseur 118.500 -22.900 90;canape_dehors 99.700 -47.300 150;casiers 110.200 -47.300 0;jouets 73.200 -11.400 40;valise 74.600 -32.400 80;bouteilles_gaz 118.700 -44.600 90;chaise_plastique 106.900 -35.600 260;
palettes 100 21.300 88;palette_seule 119.500 33.600 10;touret 100.700 38.600 0;diable 103.200 46.600 200;bidons 100.900 33.400 90;parpaings 116.200 42.300 0;servante 105.300 45.300 0;touret 96.400 4.600 0;
valises 2.300 84.700 160;poussette -9.600 81.800 210;trousse 8.300 80.400 20;chaise_plastique -12.800 84.600 150;detritus -8.300 104.600 0;bouteilles_gaz 5.300 103.900 180;etagere_rouillee -17.800 102.600 180;palettes -2.500 109.200 0;canape_dehors -19.500 87.200 95;
touret -87.300 -12.300 0;touret -85.800 -14 0;sacs_ciment -91.800 26.600 20;parpaings -91.200 -39.400 80;palettes -101.600 -24.400 0;chariot_outils -90.500 -29.200 80;munitions -76.300 20.700 95;jantes -83.200 30.300 0;bidons -84.300 -25.600 90;casiers -76.600 -19.600 0;
valise 57 -66.600 40;poussette -53.200 -60.800 140;valises -61.900 -57.300 200;jouets -50.300 -54.300 0;detritus 37.200 -50 0;valise 10.700 65.500 10;chaise_plastique 36.300 13.200 100;plaque_egout -8 -78.400 0 .045;plaque_egout 26 -78 0 .045;valise -9.700 -71.900 60;casiers 12.800 -85.200 0;detritus 11.900 -89.500 0;palettes 28.300 -85.700 90;touret 38.800 -92.700 0;parpaings -24.700 -97 0;chaise_plastique 28.300 -66.900 200;valises 99.200 -14.600 120;palette_seule 96.700 -40.100 20;detritus 92.200 -34.300 0;valise 106.300 -26.300 0;casiers 96.500 9.600 0;detritus 98.300 41.600 0;chariot_outils 100.600 50.300 90;valises -12.400 80.300 30;detritus 13.800 79.800 0;chaise_plastique 5.900 86.100 200;casiers 14.700 100.800 0;touret -77.600 6.800 0;palettes -79.300 14.600 0;bidons -78.400 34 0;plaque_egout 87.600 -28 0 .045;plaque_egout 87.400 24 0 .045`,
        semis: [["detritus", 14], ["valise", 6], ["pneu", 5], ["casiers", 4], ["chaise_plastique", 5], ["jantes", 4], ["palette_seule", 6], ["bidons", 5], ["parpaings", 4], ["sacs_ciment", 2]]
      },
      valbrune: {
        o: `poussette -2.700 9.200 215;valises .900 -13.700 200;chaises_plastique 13.200 15.800 20;casiers 6.900 16.700 -8;casiers 14.900 7.800 80;detritus 14.700 11.600 0;borne_incendie 4.500 -30.800 0;borne_incendie 3.300 25.400 0;canape_dehors 9.700 -21.600 200;jouets -41.500 10.600 0;televiseur -15.800 -17.300 0;escabeau -19.700 14.300 80;
valises 5.200 -70.300 60;valise 2.700 -71.600 10;valise -2.600 -70.800 120;poussette 3.800 -61.500 20;diable 9.400 -33.900 170;sacs_ciment 19.300 -35.700 0;palettes 23.200 -36.100 4;parpaings 26.500 -39.300 8;touret 27.300 -41.600 0;bouteilles_gaz 24.300 33.300 0;etagere_rouillee 22.800 -23.700 0;
chariot_outils 68.700 -33.200 85;servante 69.300 -26.200 90;jantes 67.600 -29.900 0;bidons 69.200 -36.400 0;munitions 72.700 -11.900 10;munitions 73.500 2.800 90;trousse 75.200 -10.900 0;casiers 78.600 -11.400 0;detritus 73.700 -17.700 0;chaise_plastique 78.200 1.900 200;
valise -58.300 -5.300 90;chaise_plastique -46.900 -27.800 40;televiseur -52.700 -31.400 0;palette_seule -55.700 -31.600 0;parpaings -33.400 -26.900 92;bidons -29.300 -29.700 0;canape_dehors -53.600 -42.400 60;jouets -44.700 .3 0;detritus -59.700 -1.300 0;valises -34.200 -4.300 180;
parpaings -38.600 29.900 90;palettes -37.300 57.200 -10;detritus -50.700 37.900 0;chaises_plastique -29.300 59.800 30;bouteilles_gaz -42.600 60.100 0;valise -17.900 27.100 0;touret 28.600 38.200 0;sacs_ciment 15.900 59.600 90;etagere_rouillee 26.700 58.900 0;detritus 3.300 71.700 0;valises 9 68.300 190;
chaise_plastique 47.500 71.300 180;casiers 75.300 62.300 0;diable 43.800 10.400 90;televiseur 40.200 -21 0;poussette 52.500 -1.300 60;panneau_glissant 12.600 24.300 0;valise 33.300 3.300 40;palette_seule 62.500 -44.500 30;
plaque_egout -.800 -37 0 .06;plaque_egout 6.900 44 0 .06;valises -3.600 -6.800 70;palettes -10.400 -4.200 12;chaises_plastique -5.600 9.800 200;touret -15.400 1.300 0;casiers 8.900 -4.900 30;detritus 5.900 7.300 0;valise 10.300 13.800 100;parpaings 13.700 1.700 80;bidons 12.800 -13.600 0;chariot_outils -4.700 -19.300 85;detritus 4.400 -23.500 0;sacs_ciment -7.300 -29.300 90;casiers -4.300 -44.800 0;touret 8.800 -50.600 0;valise 4.200 -56.300 70;chaise_plastique -29.300 -5.500 200;detritus -38.500 -13.600 0;palette_seule -49.600 -13.700 10;bidons -67.800 -10.800 0;escabeau 31.200 -4.400 40;valises 46.300 1.800 20;palettes 52.700 -9.500 80;detritus 34.700 3.500 0;canape_dehors 12.300 33.500 90;casiers 12.700 53.300 0;plaque_egout -28 -10.600 0 .06;plaque_egout 44 -2.300 0 .06;plaque_egout -61.900 2 0 .06;plaque_egout 58.300 8 0 .06;plaque_egout -.500 -52 0 .06`,
        semis: [["detritus", 16], ["valise", 7], ["jantes", 4], ["parpaings", 6], ["casiers", 5], ["chaise_plastique", 6], ["palette_seule", 6], ["bidons", 5], ["sacs_ciment", 3], ["televiseur", 2]]
      }
    };
    INDUS = [["palettes", 4], ["palette_seule", 5], ["touret", 4], ["bidons", 5], ["parpaings", 4], ["sacs_ciment", 3], ["chariot_outils", 2], ["bouteilles_gaz", 3], ["casiers", 3], ["etagere_rouillee", 2], ["jantes", 4], ["detritus", 9], ["diable", 1]];
    VILLAGE = [["detritus", 8], ["chaise_plastique", 4], ["chaises_plastique", 2], ["palette_seule", 3], ["bouteilles_gaz", 2], ["bidons", 3], ["parpaings", 3], ["jouets", 2], ["valise", 2], ["televiseur", 1], ["canape_dehors", 1], ["touret", 1]];
    RURAL = [["tas_planches", 3], ["stere", 4], ["palettes", 3], ["palette_seule", 3], ["bidons", 4], ["touret", 2], ["parpaings", 2], ["jantes", 2], ["detritus", 5], ["bouteilles_gaz", 2]];
    MULTI = {
      quai7: { loin: "grue_quai 12 -47 0;grue_quai 12 47 0;hall_acier -62 4 90;citerne -48 -34 90;citerne -48 -50 90;entrepot -52 44 90;cargo 46 4 0;chalutier 39 66 20;silo -24 -46 0;silo -30 -46 0;pylone -38 60 20", o: "projecteur -21.500 -21.500 45;projecteur 20 21.700 -135", semis: INDUS },
      depot9: { loin: "hall_acier -4 60 0;citerne 60 -10 90;citerne 60 6 90;citerne 60 22 90;tuyaux_haut 48 -16 90;tuyaux_haut 48 -4 90;tuyaux_haut 48 8 90;tuyaux_haut 48 20 90;grue_haute -62 34 -20;pylone -52 -46 30", o: "projecteur -37 -31 45;projecteur 36 31 -135", semis: INDUS },
      usine: { loin: "hall_acier -68 2 90;citerne 62 -14 90;citerne 62 2 90;citerne 62 18 90;tuyaux_haut 50 -8 90;tuyaux_haut 50 4 90;tuyaux_haut 50 16 90;grue_haute 24 56 75;pylone -54 48 30;pylone 56 -44 30", o: "tuyaux_haut -8 20.700 0;tuyaux_haut 4 20.700 0;projecteur -39 30 -45", semis: INDUS },
      base: { loin: "poste_radar -60 40 -40;hall_acier 14 62 0;pylone 62 34 30;pylone 66 -10 60;citerne -8 -58 0", o: "helico_pose 21 23.500 0;blinde -4 -14.500 78;radar -30.500 30.500 200;projecteur -37 -13.300 90;projecteur 36.500 -4 -90;mat_drapeau 9.500 5 0;pile_munitions -12 11.500 90;sacs_mur -39 -12.500 90;sacs_mur -39 -1.500 90;porte_base -43.300 -7 90", semis: [["palettes", 4], ["palette_seule", 4], ["bidons", 5], ["touret", 2], ["bouteilles_gaz", 3], ["jantes", 3], ["chariot_outils", 2], ["casiers", 3], ["pile_munitions", 3], ["sacs_mur", 5], ["detritus", 4]] },
      gare: { loin: "hall_acier -6 64 0;citerne 46 46 0;citerne 62 46 0;pylone -58 12 0;pylone 60 -14 0;chateau_eau -44 42 0", o: "projecteur 38 24 -120;projecteur -38 -18 60", semis: INDUS },
      scierie: { loin: "halle_scierie -58 0 100;concasseur 54 14 110;pylone 50 -40 60", semis: [["grumes", 3], ["stere", 5], ["tas_planches", 5], ["palettes", 2], ["palette_seule", 3], ["bidons", 3], ["touret", 2], ["chariot_outils", 1], ["jantes", 2], ["detritus", 3]] },
      hameau: { semis: [["stere", 5], ["tas_planches", 3], ["mur_pierre", 3], ["bidons", 2], ["palette_seule", 2], ["chaise_plastique", 3], ["jouets", 1], ["bouteilles_gaz", 2], ["jantes", 1], ["detritus", 3]] },
      marche: { semis: [...VILLAGE, ["diable", 3], ["palettes", 3]] },
      chantier: { loin: "grue_haute -58 -22 20;pylone 58 40 30", semis: [["palettes", 5], ["palette_seule", 4], ["sacs_ciment", 5], ["parpaings", 8], ["touret", 5], ["tas_planches", 4], ["chariot_outils", 2], ["escabeau", 2], ["bidons", 3], ["bouteilles_gaz", 2], ["diable", 2], ["detritus", 6]] },
      port: { loin: "grue_quai 20 -52 0;cargo 62 -8 0;phare -30 60 0;chalutier 48 30 40;bateau_peche 44 -30 200;barque 42 8 60;pylone -52 -40 20", semis: [...VILLAGE, ["palettes", 3], ["jantes", 2]] },
      cite: { semis: [...VILLAGE, ["canape_dehors", 1], ["televiseur", 1], ["jantes", 2], ["linge", 1]] },
      bourg: { semis: VILLAGE },
      lilas: { semis: [["chaise_plastique", 3], ["jouets", 2], ["detritus", 4], ["palette_seule", 2], ["bouteilles_gaz", 1], ["linge", 1]] },
      ferme: { loin: "pylone 54 34 40;pylone -56 -36 40", semis: [...RURAL, ["mur_pierre", 2]] },
      ruines: { loin: "immeuble_eventre -56 -20 90;maison_eventree -54 26 80;mairie_ecole 56 14 -90;eglise_creuse 54 -40 -50;maison_eventree -14 58 175;immeuble_eventre 26 56 190;maison_eventree -24 -56 10", semis: [["muret_ruine_a", 2], ["muret_ruine_b", 3], ["muret_ruine_c", 2], ["terre_gravats", 2], ["terre_gravats_b", 3], ["terre_briques", 6], ["barbeles", 3], ["barricade", 1], ["parpaings", 4], ["valise", 4], ["chaise_plastique", 3], ["televiseur", 1], ["bidons", 3], ["detritus", 9]] },
      casse: { loin: "hall_acier 4 60 0;concasseur -58 6 90;pylone 54 -8 0", semis: [...INDUS, ["jantes", 5], ["bidons", 3]] },
      cale: { loin: "grue_quai 8 -46 0;grue_quai 8 46 0;entrepot -44 -20 90;entrepot -44 24 90;cargo 40 4 0;silo -24 -44 0;silo -30 -46 0;pylone -34 50 0", semis: [["palette_seule", 2], ["bidons", 2], ["touret", 1], ["jantes", 1], ["detritus", 5]] }
    };
    PEU = [["detritus", 3], ["palette_seule", 2], ["jantes", 1], ["bidons", 2], ["casiers", 1]];
  }
});

// Ile/liste_esc.js
var mou, creux, ESC;
var init_liste_esc = __esm({
  "Ile/liste_esc.js"() {
    mou = (t) => {
      t = Math.min(1, Math.max(0, t));
      return t * t * (3 - 2 * t);
    };
    creux = (X0, X1, Y0, Y1, w, m2 = -3.2) => (x, y, h, d) => {
      const g = 1.8 + (m2 + 3.2) * mou((d - 1.5) / 4);
      return g + (h - g) * mou(Math.max(X0 - x, x - X1, Y0 - y, y - Y1) / w);
    };
    ESC = [
      { id: "cloitre", t: "Le Clo\xEEtre", s: "For\xEAt de Valsonne \xB7 7 h 20, apr\xE8s la pluie", lim: [[-18.5, -12.5], [18.5, -12.5], [18.5, 12], [-18.5, 12]], A: [-16.2, -1], B: [16.2, -1], autour: "foret", recul: 20, ceinture: [["sapin", 220], ["arbre_b", 44]], sol: creux(-45, 45, -41, 41, 13) },
      { id: "rotonde", t: "La Rotonde", s: "D\xE9p\xF4t de Valmont \xB7 20 h 50, fin ao\xFBt", lim: [[-19, -12], [19, -12], [19, 13], [-19, 13]], A: [-17.4, -3], B: [17.4, -3], autour: "champs", recul: 27, ceinture: [["arbre_a", 44], ["arbre_b", 34], ["sapin", 24]], sol: creux(-66, 66, -92, 33, 16, -0.6) },
      { id: "serre", t: "La Grande Serre", s: "Jardin botanique de Clairval \xB7 11 h 10, ciel blanc", lim: [[-18.5, -11.5], [18.5, -11.5], [18.5, 12], [-18.5, 12]], A: [-16.4, 2], B: [16.4, 2], autour: "foret", recul: 24, ceinture: [["arbre_a", 70], ["arbre_b", 60], ["sapin", 50]], sol: creux(-58, 58, -58, 38, 14, -2.3) },
      { id: "toits", t: "Toits Blancs", s: "Vieille ville d\u2019Ormont \xB7 17 h 10, il neige", lim: [[-18.5, -11], [18.5, -11], [18.5, 11.5], [-18.5, 11.5]], A: [-16.3, -4], B: [16.3, -4], nu: 1, y0: 15.6, tombe: "Tu es tomb\xE9 du toit", sol: () => 0.6 },
      { id: "chai", t: "Le Chai", s: "Domaine de Combe-Rousse \xB7 17 h 40, fin des vendanges", lim: [[-18.5, -12], [18.5, -12], [18.5, 12], [-18.5, 12]], A: [-16.2, 1.5], B: [16.2, 1.5], autour: "champs", recul: 27, ceinture: [["arbre_a", 44], ["arbre_b", 30], ["sapin", 30], ["botte_ronde", 14]], sol: creux(-49, 49, -42, 45, 15) },
      { id: "train", t: "Le Rapide de 22 h 10", s: "Ligne des Hautes-Combes \xB7 6 h 20, la nuit s\u2019en va", lim: [[-24.5, -6], [24.5, -6], [24.5, 6], [-24.5, 6]], A: [-22, -0.2], B: [22, -0.2], nu: 1, tombe: "Tu es tomb\xE9 du train", sol: () => 0.8 },
      { id: "palace", t: "Lendemain de Bal", s: "Grand H\xF4tel des Embruns \xB7 9 h 10, matin d\u2019hiver", lim: [[-18.5, -12], [18.5, -12], [18.5, 12], [-18.5, 12]], A: [-16.2, 3], B: [16.2, 3], nu: 1, sol: (x, y, h, d) => d < 16 ? 1.2 : -6 },
      { id: "theatre", t: "Dernier Acte", s: "Th\xE9\xE2tre de Sainte-Orle \xB7 23 h 40, soir de f\xEAte", lim: [[-18.5, -12.5], [18.5, -12.5], [18.5, 12], [-18.5, 12]], A: [-16.4, -2.5], B: [16.4, -2.5], nu: 1, sol: () => 1.2 }
    ].map((k) => ({ mini: 0, esc: 1, n: 4, bord: "rien", terre: 0.3, plat: 1, o: "", semis: [], drapeau: [0, 0, 0], ...k, ...k.nu ? { autour: "ville", ceinture: [] } : {} }));
  }
});

// Ile/cartes.js
var cartes_exports = {};
__export(cartes_exports, {
  CARTES: () => CARTES,
  plan: () => plan
});
function plan(id2, A2, DOORS = {}) {
  const K = CARTES.find((k) => k.id === id2);
  DOORS = { ...DOORS, ...K.portes };
  for (const k in A2) if (A2[k].portes) DOORS[k] ??= A2[k].portes;
  let seed = [...id2].reduce((a, c) => a * 31 + c.charCodeAt(0) | 0, 7) >>> 0;
  const r = () => {
    seed = seed + 1831565813 | 0;
    let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
  const N = 897, L = K.lim, n = L.length, inst = {}, BASE = 5, Z = !!K.zom, BX = Math.max(...L.map((p) => Math.abs(p[0]))), BY = Math.max(...L.map((p) => Math.abs(p[1])));
  const size = (k) => {
    const P = A2[k]?.parts;
    if (!P) return null;
    const Q = P.near ?? P.far, m2 = [1e9, 1e9], M = [-1e9, -1e9];
    for (const p of Q) for (const i of [0, 1]) {
      m2[i] = Math.min(m2[i], p.mn[i]);
      M[i] = Math.max(M[i], p.mn[i] + p.sz[i]);
    }
    return { x0: m2[0], y0: m2[1], x1: M[0], y1: M[1] };
  }, SZ = {}, of = (k) => SZ[k] ??= size(k);
  const edge = (x, y) => {
    let d = 1e9, inside2 = false;
    for (let i = 0, j = n - 1; i < n; j = i++) {
      const [a, b] = L[j], [c, e] = L[i], dx = c - a, dy = e - b, t = Math.max(0, Math.min(1, ((x - a) * dx + (y - b) * dy) / (dx * dx + dy * dy)));
      d = Math.min(d, Math.hypot(x - a - dx * t, y - b - dy * t));
      if (b > y !== e > y && x < (a - c) * (y - e) / (b - e) + c) inside2 = !inside2;
    }
    return inside2 ? -d : d;
  };
  const G = Array.from({ length: 64 * 64 }, r), noise = (x, y) => {
    const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g), h = (a, b) => G[(a & 63) * 64 + (b & 63)];
    return (h(i, j) * (1 - u) + h(i + 1, j) * u) * (1 - v) + (h(i, j + 1) * (1 - u) + h(i + 1, j + 1) * u) * v;
  };
  const hill = { montagne: 34, foret: 17, champs: 9, village: 9, ville: 3, industrie: 7, port: 2 }[K.autour], east = Math.max(...L.map((p) => p[0])), seaAt = (x) => K.mer ? x - east - 2 : -1e9;
  const raw = (x, y) => {
    const d = edge(x, y), k = (K.plat ? 0.1 : 0.35) * 1 + (K.relief ?? 0);
    let h = BASE + (noise(x * 0.045 + 9, y * 0.045 + 3) - 0.5) * k * 1.6 + (noise(x * 0.13, y * 0.13) - 0.5) * (K.plat ? 0.06 : 0.22);
    for (const [a, b, q, t] of K.buttes ?? []) {
      const e = Math.max(0, 1 - ((x - a) ** 2 + (y - b) ** 2) / (q * q));
      h += t * e * e * (3 - 2 * e);
    }
    if (d > 4) {
      const t = Math.min(1, (d - 4) / 120), q = t * t * (3 - 2 * t);
      h += q * hill * (0.55 + noise(x * 0.018 + 20, y * 0.018 + 7) * 1.1) + (K.autour === "montagne" ? Math.min(1, (d - 4) / 30) * noise(x * 0.05, y * 0.05) * 6 : Math.min(1, (d - 4) / 25) * noise(x * 0.05, y * 0.05) * 1.2);
    }
    const s = seaAt(x);
    if (s > 0) h = Math.max(-7, BASE - s * (s < 1.2 ? 2.8 : 0.9) - (s >= 1.2 ? 2.3 : 0));
    else if (K.mer) h = BASE + (h - BASE) * Math.min(1, Math.max(0, (-s - 20) / 50 + (d < 0 ? 1 : 0)));
    return K.sol ? K.sol(x, y, h, d, noise) : h;
  };
  const things = [], solid = [];
  const push = (k, x, y, d = 0, z = 0, s = 1, far) => {
    const f = MADE[k];
    if (f) {
      for (const q of f(x, y, d, z, r)) push(q[0], q[1], q[2], q[3], q[4], q[5] ?? 1, far);
      return;
    }
    if (!A2[k]) {
      console.warn("carte", id2, "absent", k);
      return;
    }
    things.push([k, x, y, d, z, s]);
    const b = of(k), a = d * Math.PI / 180;
    if (!z) solid.push({ k, x, y, c: Math.cos(a), s: Math.sin(a), b, q: s, house: b.x1 - b.x0 > 4.5 && b.y1 - b.y0 > 4.5 && !/sable|terre|herisson|arbre|sapin|rocher|halle|heliport/.test(k), r: Math.hypot(Math.max(-b.x0, b.x1), Math.max(-b.y0, b.y1)) * s });
  };
  const read = (t) => t.split(";").filter(Boolean).forEach((l) => {
    const [k, ...v] = l.trim().split(/\s+/);
    push(k, ...v.map(Number));
  });
  read(K.o);
  if (A2.valise && PLUS[id2]) read(PLUS[id2].o.replace(/\n/g, ""));
  const MU = A2.valise && A2.grue_quai && A2.helico_geant ? MULTI[id2] : null;
  if (MU?.o) read(MU.o);
  const OUT = { s: [0, -1], n: [0, 1], e: [1, 0], w: [-1, 0] }, big = (e) => e.house || e.k === "halle", box = (e, g = 0) => {
    const w = (e.b.x1 - e.b.x0) / 2 * e.q + g, h = (e.b.y1 - e.b.y0) / 2 * e.q + g, u = (e.b.x0 + e.b.x1) / 2 * e.q, v = (e.b.y0 + e.b.y1) / 2 * e.q;
    return { x: e.x + u * e.c - v * e.s, y: e.y + u * e.s + v * e.c, w, h, c: e.c, s: e.s };
  };
  const apart = (a, b) => {
    let best = null, o = 1e9;
    for (const [x, y] of [[a.c, a.s], [-a.s, a.c], [b.c, b.s], [-b.s, b.c]]) {
      const R = (q) => q.w * Math.abs(q.c * x + q.s * y) + q.h * Math.abs(-q.s * x + q.c * y), d = (a.x - b.x) * x + (a.y - b.y) * y, g = R(a) + R(b) - Math.abs(d);
      if (g <= 0) return null;
      if (g < o) {
        o = g;
        best = [x * (d < 0 ? -g : g), y * (d < 0 ? -g : g), g];
      }
    }
    return best;
  };
  const steps = [];
  const doorsOf = (e) => {
    for (const [x, y, f] of DOORS[e.k] ?? []) {
      const [a, b] = OUT[f] ?? OUT.s;
      for (const t of [1, 2.3]) {
        const u = (x + a * t) * e.q, v = (y + b * t) * e.q;
        steps.push({ x: e.x + u * e.c - v * e.s, y: e.y + u * e.s + v * e.c, w: 0.95, h: 0.95, c: e.c, s: e.s, of: e });
      }
    }
  };
  const inside = (e, h) => {
    const a = box(e), b = box(h);
    if (Math.max(a.w, a.h) > 1.25 || !DOORS[h.k]) return false;
    const u = a.x - b.x, v = a.y - b.y;
    return Math.abs(u * b.c + v * b.s) < b.w - 1 && Math.abs(-u * b.s + v * b.c) < b.h - 1;
  };
  {
    const move = (e, x, y) => {
      for (const t of things) if (Math.hypot(t[1] - e.x, t[2] - e.y) < (t[4] ? 0.8 : 0.01)) {
        t[1] += x;
        t[2] += y;
      }
      e.x += x;
      e.y += y;
    };
    const H2 = solid.filter(big);
    for (let i = 0; i < 12; i++) for (const a of H2) for (const b of H2) {
      if (a === b || a.k === "chantier" || (a.r > b.r || a.r === b.r && H2.indexOf(a) < H2.indexOf(b))) continue;
      const m2 = apart(box(a), box(b));
      if (m2 && m2[2] > 0.45) move(a, m2[0] * 1.02, m2[1] * 1.02);
    }
    H2.forEach(doorsOf);
    const loose = solid.filter((e) => !big(e) && !/heliport|^train_|echafaudage/.test(e.k));
    for (let i = 0; i < 40; i++) {
      let n2 = 0;
      for (const e of loose) {
        for (const h of H2) {
          if (inside(e, h)) continue;
          const m2 = apart(box(e), box(h, 0.12));
          if (m2) {
            move(e, m2[0] * 1.03, m2[1] * 1.03);
            n2++;
          }
        }
        if (!/arbre|sapin/.test(e.k) || 1) for (const d of steps) {
          if (inside(e, d.of)) continue;
          const m2 = apart(box(e), d);
          if (m2) {
            move(e, m2[0] * 1.05, m2[1] * 1.05);
            n2++;
          }
        }
      }
      if (!n2) break;
    }
  }
  const free = (x, y, q) => steps.every((d) => Math.hypot(d.x - x, d.y - y) > 1.1 + q) && solid.every((e) => {
    const u = x - e.x, v = y - e.y;
    if (u * u + v * v > (e.r + q) ** 2) return true;
    const a = (u * e.c + v * e.s) / e.q, b = (-u * e.s + v * e.c) / e.q, m2 = /arbre|sapin/.test(e.k) ? -2 : 0;
    return a < e.b.x0 - m2 - q || a > e.b.x1 + m2 + q || b < e.b.y0 - m2 - q || b > e.b.y1 + m2 + q;
  });
  const near = (x, y, q) => !free(x, y, q), onRoad = (x, y, w) => (K.routes ?? []).some((R) => R.some((p, i) => {
    if (!i) return false;
    const a = R[i - 1], dx = p[0] - a[0], dy = p[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)));
    return Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t) < w;
  }));
  const starts = [K.A, K.B, ...K.sites ?? [], ...K.depart ?? [], ...K.libre ?? []].filter(Boolean);
  for (const [k, m2] of [...K.semis, ...!A2.valise || K.esc ? [] : PLUS[id2]?.semis ?? MU?.semis ?? PEU]) {
    const b = of(k);
    if (!b) continue;
    const q = Math.max(0.35, Math.min(b.x1 - b.x0, b.y1 - b.y0) / 2), tree = /arbre|sapin/.test(k);
    for (let i = 0, t = 0; i < m2 && t < 400; t++) {
      const x = (r() - 0.5) * (Z ? 2 * BX : 96), y = (r() - 0.5) * (Z ? 2 * BY : 84);
      if (edge(x, y) > -1.4 - q || starts.some((s) => Math.hypot(s[0] - x, s[1] - y) < 3) || !free(x, y, q + (tree ? 1.6 : 0.12))) continue;
      if (!/arbre|sapin|buisson|rocher|bois|botte/.test(k) && t < 300 && !near(x, y, q + 0.9)) continue;
      if (onRoad(x, y, tree ? Z ? 4.6 : 5 : Z ? 4.2 : 2.2)) continue;
      push(k, x, y, r() * 360, 0, /buisson|rocher/.test(k) ? 0.8 + r() * 0.6 : 1);
      i++;
    }
  }
  if (K.bord !== "rien") {
    const f = { conteneur: "conteneur_b", mur2: "muret" }[K.bord] ?? K.bord, w = f === "muret" ? 3 : f === "cloture_bois" ? 5.2 : of(f).x1 - of(f).x0 - 0.04;
    let q = 0;
    L.forEach((p, i) => {
      const e = L[(i + 1) % n], l = Math.hypot(e[0] - p[0], e[1] - p[1]), m2 = Math.ceil(l / w), d = Math.atan2(e[1] - p[1], e[0] - p[0]) * 180 / Math.PI;
      for (let j = 0; j < m2; j++) {
        const t = (j + 0.5) * l / m2 / l, x = p[0] + (e[0] - p[0]) * t, y = p[1] + (e[1] - p[1]) * t;
        if (Z && onRoad(x, y, 4.6)) continue;
        {
          const a = d * Math.PI / 180;
          if (solid.some((h) => big(h) && !/^grue/.test(h.k) && apart({ x, y, w: l / m2 / 2 - 0.3, h: 0.2, c: Math.cos(a), s: Math.sin(a) }, box(h, -0.35)))) continue;
        }
        if (K.bord === "conteneur") {
          const a = (d + 90) * Math.PI / 180, e2 = j % 2 * 0.014 + i * 4e-3, X = x - Math.cos(a) * (1.3 + e2), Y = y - Math.sin(a) * (1.3 + e2);
          for (const h of r() < 0.72 ? [0, 2.6] : [0]) things.push(["conteneur_" + "abc"[q++ % 3], X, Y, d, h + e2 * 0.5, 1]);
        } else things.push([f, x, y, d, 0, f === "cloture_bois" ? l / m2 / of(f).x1 / 2 : 1]);
      }
      if (K.bord !== "conteneur" && K.bord !== "grillage" && r() < 0.9) {
        const t = r() * 0.6 + 0.2, a = (d + 90) * Math.PI / 180, u = p[0] + (e[0] - p[0]) * t - Math.cos(a) * 4, v = p[1] + (e[1] - p[1]) * t - Math.sin(a) * 4;
        if (free(u, v, 1.6)) push("arbre_" + (r() < 0.5 ? "a" : "b"), u, v, r() * 360);
      }
    });
  }
  for (const t of (MU?.loin ?? K.loin ?? "").split(";").filter(Boolean)) {
    const [k, ...v] = t.trim().split(/\s+/);
    push(k, ...v.map(Number));
  }
  for (const [k, m2] of K.ceinture ?? RING[K.autour]) {
    const b = of(k);
    if (!b) continue;
    const nat = /arbre|sapin|rocher|botte|caisse/.test(k), w = Math.max(b.x1 - b.x0, b.y1 - b.y0) / 2;
    for (let i = 0, t = 0; i < m2 && t < m2 * 30; t++) {
      const a = r() * 6.283, q = nat ? 34 + Math.sqrt(r()) * (K.autour === "foret" || K.autour === "montagne" ? 105 : 125) : 44 + r() * (34 + w), x = Z ? (r() - 0.5) * 2 * (BX + (nat ? 95 : 44 + w)) : Math.cos(a) * q, y = Z ? (r() - 0.5) * 2 * (BY + (nat ? 95 : 44 + w)) : Math.sin(a) * q, e = edge(x, y);
      if (e < (nat ? K.recul ?? 2.5 : w + 3) || Math.max(Math.abs(x), Math.abs(y)) > 246 || seaAt(x) > -w - 2 || onRoad(x, y, nat ? 5 : w + 4) || !free(x, y, nat ? /sapin/.test(k) ? -0.5 : 0.2 : w * 0.8)) continue;
      const d = nat ? r() * 360 : (() => {
        let g = 0, o = 1e9;
        for (let j = 0; j < 8; j++) {
          const u = j * 45 * Math.PI / 180, z = edge(x + Math.sin(u) * 4, y - Math.cos(u) * 4);
          if (z < o) {
            o = z;
            g = j * 45;
          }
        }
        return g + (r() - 0.5) * 14;
      })();
      if (!nat) {
        const a2 = d * Math.PI / 180, B = box({ x, y, c: Math.cos(a2), s: Math.sin(a2), b, q: 1 }, 0.7);
        if (solid.some((e2) => (e2.house || /^(silo|conteneur|pylone|tuyaux)/.test(e2.k)) && apart(B, box(e2)))) continue;
      }
      push(k, x, y, d, 0, nat ? 0.85 + r() * 0.5 : 1);
      i++;
    }
  }
  const pads = solid.filter((e) => e.house && Math.hypot(e.x, e.y) < (Z ? 235 : 150)).map((e) => ({ ...e, h: raw(e.x, e.y) }));
  const H = new Float32Array(N * N).fill(-8), ground = (x, y) => {
    let h = raw(x, y);
    for (const e of pads) {
      const u = x - e.x, v = y - e.y;
      if (u * u + v * v > (e.r + 4) ** 2) continue;
      const a = u * e.c + v * e.s, b = -u * e.s + v * e.c, o = Math.hypot(Math.max(0, e.b.x0 - a, a - e.b.x1), Math.max(0, e.b.y0 - b, b - e.b.y1)), t = Math.max(0, 1 - Math.max(0, o - 1) / 3);
      h += (e.h - h) * t * t * (3 - 2 * t);
    }
    return h;
  };
  for (let i = 190; i < 707; i++) for (let j = 190; j < 707; j++) H[i * N + j] = ground(j - 448, 448 - i);
  const at = (x, y) => {
    const c = x + 448, q = 448 - y, i = q | 0, j = c | 0, a = q - i, b = c - j, k = i * N + j;
    return (H[k] * (1 - b) + H[k + 1] * b) * (1 - a) + (H[k + N] * (1 - b) + H[k + N + 1] * b) * a;
  };
  for (const [k, x, y, d, z, s] of things) {
    if (k === "cargo" || k === "navire" || seaAt(x) > 3) {
      (inst[k] ??= []).push([x, y, k === "cargo" ? 0 : -0.35, d, s, 0]);
      continue;
    }
    (inst[k] ??= []).push([+x.toFixed(3), +y.toFixed(3), at(x, y) + z - (/^rocher_[123]/.test(k) ? 0.25 : Z && /^(auto_|break_|fourgon|camionnette|ambulance)/.test(k) ? 0.05 : 0), d, s, (x * 7 + y * 13 | 0) % 5 & 3]);
  }
  for (const v of K.voies ?? []) for (let i = -1; i < 2; i++) (inst.voie0 ??= []).push([i * 47.6, v, at(i * 47.6 > 0 ? 20 : -20, v) - 0.18, 0, 1, 0]);
  const cv = () => {
    const c = document.createElement("canvas");
    c.width = c.height = N;
    return c;
  }, sol2 = cv(), ombre = cv();
  {
    const p = sol2.getContext("2d"), im = p.createImageData(N, N), D = im.data;
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const x = j - 448, y = 448 - i, k = (i * N + j) * 4;
      D[k + 3] = 255;
      if (Math.abs(x) > 259 || Math.abs(y) > 259) continue;
      const d = edge(x, y), m2 = noise(x * 0.07 + 4, y * 0.07) * 0.6 + noise(x * 0.21, y * 0.21 + 8) * 0.4;
      let e = d < 3 ? K.terre * 1.25 * (m2 * 0.9 + 0.25) : Math.max(0, m2 - 0.55) * 0.8;
      if (onRoad(x, y, 5)) e = Math.max(e, 0.55);
      if (K.peint) e = K.peint(x, y, e, m2);
      const s = seaAt(x);
      if (s > -6) D[k + 1] = 255 * Math.min(1, (s + 6) / 6);
      const h = H[i * N + j], g = Math.hypot(H[i * N + j + 1] - h || 0, H[(i + 1) * N + j] - h || 0);
      D[k + 2] = 255 * Math.min(1, Math.max(0, (g - 0.62) * 1.8));
      D[k] = 255 * Math.min(1, e);
    }
    p.putImageData(im, 0, 0);
    p.globalCompositeOperation = "lighten";
    p.fillStyle = "#f00";
    for (const [, x, y, w, h, d = 0] of K.dalles ?? []) {
      p.save();
      p.translate(x + 448.5, 448.5 - y);
      p.rotate(-d * Math.PI / 180);
      p.fillRect(-w / 2 + 0.6, -h / 2 + 0.6, w - 1.2, h - 1.2);
      p.restore();
    }
  }
  {
    const p = ombre.getContext("2d");
    p.fillStyle = "#fff";
    p.fillRect(0, 0, N, N);
    for (const e of solid) {
      const w = e.b.x1 - e.b.x0, h = e.b.y1 - e.b.y0, big2 = e.house || /conteneur|arbre|sapin|camion|halle/.test(e.k);
      if (Math.max(w, h) < 1.3) continue;
      p.save();
      p.translate(e.x + 448.5, 448.5 - e.y);
      p.rotate(-Math.atan2(e.s, e.c));
      p.filter = `blur(${big2 ? 1.6 : 0.8}px)`;
      p.fillStyle = `rgba(0,0,0,${/arbre|sapin/.test(e.k) ? 0.25 : big2 ? 0.62 : 0.42})`;
      const o = /arbre|sapin/.test(e.k) ? -1 : 0.3;
      p.fillRect((e.b.x0 - o) * e.q, -(e.b.y1 + o) * e.q, (w + 2 * o) * e.q, (h + 2 * o) * e.q);
      p.restore();
    }
  }
  for (const k of ["caisse_armee", "fut", "maison"]) inst[k] ??= [];
  return { id: id2, K, H, inst, half: Math.max(BX, BY), shops: Z ? (inst.caisse_armee ?? []).map((m2) => [m2[0], m2[1]]) : [], routes: (K.routes ?? []).map((R) => {
    const o = [];
    R.forEach((p, i) => {
      if (!i) {
        o.push(p);
        return;
      }
      const a = R[i - 1], b = R[i - 2] ?? a, c = R[i + 1] ?? p, m2 = Math.max(2, Math.ceil(Math.hypot(p[0] - a[0], p[1] - a[1]) / 2));
      for (let j = 1; j <= m2; j++) {
        const t = j / m2, f = (q) => 0.5 * (2 * a[q] + (p[q] - b[q]) * t + (2 * b[q] - 5 * a[q] + 4 * p[q] - c[q]) * t * t + (3 * a[q] - b[q] - 3 * p[q] + c[q]) * t * t * t);
        o.push([f(0), f(1)]);
      }
    });
    return o.map(([x, y]) => [x, y, at(x, y)]);
  }), dalles: K.dalles ?? [], sol: sol2, ombre, edge: (x, z) => edge(x, -z), lim: L };
}
var CARTES, PILE, MADE, RING;
var init_cartes = __esm({
  "Ile/cartes.js"() {
    init_carte_bus();
    init_carte_ville();
    init_decor_liste();
    init_liste_esc();
    CARTES = [
      {
        id: "quai7",
        t: "Quai 7",
        s: "Conteneurs empil\xE9s, combats de tr\xE8s pr\xE8s",
        n: 8,
        lim: [[-25, -27], [20, -29], [27, -20], [27, 24], [19, 29], [-22, 27], [-28, 15], [-27, -12]],
        bord: "conteneur",
        autour: "port",
        terre: 0.55,
        mer: "e",
        plat: 1,
        dalles: [["beton", 0, 0, 62, 64]],
        A: [-6, -23],
        B: [6, 23],
        sites: [[-15, 12], [14, 10]],
        o: `conteneur_a -14 -17 0;conteneur_b -14 -17 0 2.6;conteneur_c 0 -18 90;conteneur_b 9 -19 0;conteneur_a 19 -14 90;conteneur_a 19 -14 90 2.6;conteneur_ouvert -6 -8 0;conteneur_c 8 -10 0;conteneur_c 8 -10 0 2.6;conteneur_b -19 -5 90;conteneur_a -13 -1 0;conteneur_b -13 -1 4 2.6;conteneur_ouvert 3 0 90;conteneur_a 13 -2 90;conteneur_c 20 0 0;conteneur_b 20 0 0 2.6;conteneur_c -4 8 90;conteneur_c -4 8 90 2.6;conteneur_a -20 9 90;conteneur_b -11 15 0;conteneur_ouvert 10 9 0;conteneur_a 5 17 90;conteneur_a 5 17 94 2.6;conteneur_b 18 17 0;conteneur_c 18 17 0 2.6;conteneur_c -17 21 0;camion -7 -1 78;chariot 14 -9 200;chariot -8 20 40;fut -5 -13 0;fut -4.3 -13.4 0;futs_peints 3 -12 20;tonneaux -20 -11 0;caisse_b 7 4 15;caisse_b 7.2 6 80;caisse 0 12 40;cartons -14 4 0;barrage 11 -15 0;barrage -1 4 90;herissons 14 4 20;barriere 0 -24 0;barriere 6 21 0;sac 12 14 0;sac 12.6 14.3 0`,
        semis: [["fut", 8], ["caisse", 5], ["caisse_b", 4], ["pneu", 5], ["cone", 3], ["jerrican", 3]],
        loin: "grue_basse -44 6 20;grue_haute -38 -46 80;entrepot -48 -18 90;entrepot -46 34 90;cargo 46 4 0;chalutier 38 44 20;depot 2 52 180;silo -24 -46 0;silo -30 -46 0"
      },
      {
        id: "bourg",
        t: "Vieux Bourg",
        s: "La place, l\u2019\xE9glise et ses ruelles",
        n: 12,
        lim: [[-37, -34], [12, -40], [36, -31], [42, 4], [35, 33], [2, 40], [-30, 36], [-43, 10]],
        bord: "muret",
        autour: "village",
        terre: 0.25,
        dalles: [["pave", 0, 0, 30, 26], ["pave", -21, -3, 18, 9, 4], ["pave", 20, 3, 18, 9, -6]],
        routes: [[[-2, -60], [-3, -38], [-1, -24], [0, -12]], [[1, 12], [4, 26], [9, 40], [14, 60]]],
        A: [2, -33],
        B: [-6, 33],
        sites: [[-24, 16], [22, 14]],
        o: `chapelle -23 6 90;fontaine 0 3 0;mairie 6 19 0;maison_bourg -16 -14 90;maison_bourg 16 -14 -90;maison_bourg -10 22 0;etage 24 -4 -90;etage -29 -14 90;commerce 24 22 0;epicerie -24 -29 180;maison 12 -29 180;maison 28 -22 -90;etage -27 28 0;cabine_tel 9 9 0;banc_vert -7 6 30;banc_vert 7 -4 -30;banc_bois -6 -5 60;chariot_cafe 5 6 200;table_pique -4 9 0;parasol 10 2 0;parasol 11 -5 0;auto_bleue -9 -9 100;auto_rouge 10 -21 170;camionnette 13 7 95;break_bleu -1 30 80;fourgon -13 -29 20;reverbere -9 11 0;reverbere 11 11 0;reverbere -10 -7 0;reverbere 10 -8 0;arbre_a -6 1 0;arbre_a 5 -1 40;arbre_b 34 8 0;arbre_a -36 -4 0;barrage -2 -20 15;barriere_ville 3 -18 0;barriere_ville 2 14 0;sacs_sable -1 -11 0;poubelle_zinc -12 8 0;distributeur 15.6 -4 -90;velo -9 -13 90;velo 12 -10 10;telephone -11 -21 90`,
        semis: [["bac_vert", 4], ["bac_brun", 3], ["velo", 4], ["sacs_noirs", 3], ["borne_feu", 2], ["buisson_0", 6], ["buisson_1", 6], ["caisse", 3], ["banc_bois", 3]]
      },
      {
        id: "depot9",
        t: "D\xE9p\xF4t 9",
        s: "Trois hangars, des camions et des couloirs",
        n: 12,
        lim: [[-36, -36], [34, -38], [41, -20], [40, 30], [30, 37], [-34, 37], [-42, 24], [-41, -22]],
        bord: "grillage",
        autour: "industrie",
        terre: 0.7,
        plat: 1,
        dalles: [["bitume", 0, 0, 84, 78]],
        A: [-2, -32],
        B: [2, 32],
        sites: [[-24, 14], [24, 14]],
        o: `depot -23 13 -90;depot 23 13 90;entrepot 0 -14 0;prefa_double -27 -18 90;prefa_double -34.6 -18 90;prefa 27 -17 -90;controle 33 -30 0;camion -5 6 0;camion 4 13 178;camion_armee -13 -28 70;chariot -7 17 30;chariot 8 0 200;conteneur_a 0 24 0;conteneur_b 0 24 0 2.6;conteneur_c -16 -9 90;conteneur_ouvert 15 -9 90;conteneur_b 13 -26 0;conteneur_a -13 31 90;conteneur_c 14 31 60;caisse_b 1 6 0;caisse_b 1.6 8 90;caisse_b 1.2 7 0 .6;cartons -3 -2 0;cartons 4 -3 90;rayonnage -34 -6 90;benne_verte 11 -3 90;benne_usee -12 -3 0;futs_peints -9 25 0;tonneaux 9 27 30;barrage -7 -25 0;barrage 6 -28 20;sac 0 0 0;barriere_b -3 13 0;barriere_b 9 8 90;balisage 32 -10 0;lampadaire -10 -34 90;lampadaire 10 35 -90;caisse -20 -28 20`,
        semis: [["caisse_b", 8], ["fut", 8], ["cone", 5], ["pneu", 4], ["cartons", 4], ["poubelle_metal", 3]]
      },
      {
        id: "gare",
        t: "La Gare",
        s: "Des wagons entre deux quais",
        n: 12,
        lim: [[-46, -24], [-20, -32], [24, -33], [46, -22], [47, 20], [22, 32], [-22, 33], [-47, 22]],
        bord: "grillage",
        autour: "village",
        terre: 0.8,
        plat: 1,
        dalles: [["beton", 0, -13, 86, 5], ["beton", 0, 13, 86, 5], ["bitume", 0, 24, 90, 17], ["bitume", 0, -24, 80, 16]],
        A: [-39, -6],
        B: [39, 6],
        sites: [[6, -19], [-6, 19]],
        o: `vieille_station 0 -23 180;halle -26 23 0;garage 22 24 0;controle -30 -23 180;train_loco 27 -7 90;train_auto 14 -7 90;train_couvert 0 -7 90;train_plat -13 -7 90;train_citerne -30 -7 90;train_couvert 22 0 90;train_caisses 7 0 90;train_citerne -7 0 90;train_plat -24 0 90;train_auto 34 7 90;train_caisses 14 7 90;train_couvert -3 7 90;train_citerne -17 7 90;banc_vert -9 -13.6 0;banc_vert 10 -13.6 180;banc_bois 8 13.6 0;banc_bois -12 13.6 0;telephone -3 -14 0;distributeur 3 -15 180;machine_cafe 4 -15 180;chariot 7 21 40;caisse_b -5 13 0;caisse_b -5 14 90;cartons 0 13 0;caisse 17 -13 0;cartons -20 -13 0;tonneaux -8 22 0;auto_blanche 12 -25 80;break_armee -16 -26 100;feu_passage 41 -12 0;feu_passage -41 12 180;conteneur_a 3 26 0;conteneur_c 39 -15 90;conteneur_b -40 15 90;barrage 34 14 90;barrage -36 -14 90;sac -1 -12 0;reverbere -18 -12 0;reverbere 18 -12 0;reverbere -18 12 0;reverbere 18 12 0`,
        voies: [-7, 0, 7],
        semis: [["caisse", 5], ["fut", 5], ["poubelle_zinc", 3], ["jerrican", 3], ["buisson_1", 10], ["sacs_noirs", 3]]
      },
      {
        id: "scierie",
        t: "La Scierie",
        s: "Cabanes en rondins au milieu des sapins",
        n: 10,
        lim: [[-34, -30], [-6, -38], [28, -33], [40, -8], [34, 26], [6, 38], [-28, 33], [-41, 6]],
        bord: "cloture_bois",
        autour: "foret",
        terre: 0.45,
        relief: 0.9,
        buttes: [[-24, -4, 12, 2.2], [25, 12, 11, 2.6]],
        routes: [[[-60, -26], [-38, -16], [-16, -8], [4, -4], [20, -12], [40, -24], [58, -34]]],
        A: [-2, -31],
        B: [4, 32],
        sites: [[-21.8, 16.6], [21, 4]],
        o: `grange_verte -13 14 10;maison_rondins 18 16 -160;cabane_tole 6 6 0;baraque_bois -20 -21 150;cabane 22 -23 -20;auvent -2 -13 0;tas_bois 4 -14 0;tas_bois -4 6 80;tas_bois 12 -2 30;tas_bois -24 5 100;tas_bois 30 6 80;tas_bois 0 22 10;tracteur_rouge -9 -4 200;camion 8 -9 100;bois_mort 14 5 40;bois_mort -14 -11 100;bois_mort 24 -5 10;caisse -6 2 0;fut 1 9 0;botte_ronde -21 21 0;sapin -8 26 0;sapin 14 27 0;sapin 30 -8 0;sapin -30 14 0;sapin -28 -12 0;sapin 9 -26 0;sapin -8 -22 0;sapin 26 26 0;rocher_2 -31 -2 40;rocher_3 2 14 80;rocher_1 10 13 0;rocher_2 32 17 120;rocher_1 -10 -28 0;table_pique 11 20 20`,
        semis: [["sapin", 14], ["bois_mort", 8], ["rocher_1", 6], ["buisson_0", 14], ["buisson_2", 14], ["caisse", 4], ["jerrican", 2]]
      },
      {
        id: "hameau",
        t: "Le Hameau",
        s: "Chalets \xE0 flanc de montagne",
        n: 10,
        lim: [[-36, -28], [4, -36], [36, -26], [41, 6], [28, 34], [-10, 36], [-38, 24]],
        bord: "cloture_bois",
        autour: "montagne",
        terre: 0.2,
        relief: 1.6,
        buttes: [[0, 2, 15, 2.8], [-26, 20, 14, 2]],
        routes: [[[-10, -60], [-8, -36], [-12, -18], [-20, -4], [-14, 12], [0, 18], [14, 14], [18, 0], [14, -18], [20, -38], [30, -60]]],
        A: [-4, -29],
        B: [0, 30],
        sites: [[-27, 2], [25, 8]],
        o: `chalet -28 -10 90;chalet 27 -10 -80;chalet 6 26 10;maison_rondins 1 1 25;isba -26 14 100;isba 27 20 -120;maison_russe 4 -20 180;cabane -12 27 20;cabanon 32 2 -90;auvent -20 -24 40;puits 12 9 0;tas_bois -20 6 0;tas_bois 9 -9 60;tas_bois 20 26 130;break_armee -10 -14 110;auto_blanche 16 4 10;tracteur 19 -22 150;rocher_2 -4 13 40;rocher_3 -12 -2 100;rocher_2 10 -2 200;rocher_3 18 -14 10;rocher_1 -30 27 0;sapin -34 4 0;sapin 13 18 0;sapin -6 20 0;sapin 35 -14 0;sapin -14 -27 0;table_pique -18 20 0;banc_bois 0 -9 0;barque 34 14 30`,
        semis: [["sapin", 10], ["rocher_1", 8], ["buisson_1", 12], ["buisson_3", 14], ["bois_mort", 5], ["caisse", 3]]
      },
      {
        id: "usine",
        t: "L\u2019Usine",
        s: "Une grande halle et ses cours",
        n: 12,
        lim: [[-40, -34], [30, -37], [41, -24], [43, 22], [32, 36], [-30, 38], [-43, 24]],
        bord: "mur2",
        autour: "industrie",
        terre: 0.65,
        plat: 1,
        dalles: [["bitume", 0, 0, 90, 80], ["beton", 0, 2, 50, 32]],
        A: [-6, -30],
        B: [12, 32],
        sites: [[-33, 8], [32, -2]],
        o: `usine 0 2 0;cheminee 33 24 0;silo -35 -6 0;silo -35 -13 0;tuyaux -28 22 0;tuyaux 4 -17 0;garage -18 -26 180;prefa_double 24 -25 90;prefa_double 30.7 -25 90;manufacture -8 30 0;camion 12 -17 60;camion -31 14 0;chariot 28 6 180;chariot -28 -1 90;conteneur_a 30 -13 0;conteneur_c 6 -28 0;conteneur_ouvert 28 14 90;conteneur_b 22 28 0;benne -26 -14 0;benne_noire 12 22 0;futs_peints -4 -14 0;tonneaux 17 -27 0;tonneaux -37 1 90;caisse_b 28 -6 0;caisse_b -30 5 90;cartons 34 2 0;barrage -8 -21 10;barrage 2 21 0;barrage 34 10 90;fut -14 -15 0;fut -13.2 -15.4 0;echafaudage 17 18 0;sac 29 -2 0;lampadaire -25 -20 0;lampadaire 26 20 180`,
        semis: [["fut", 8], ["caisse_b", 6], ["caisse", 5], ["pneu", 5], ["cone", 4], ["poubelle_metal", 3]]
      },
      {
        id: "marche",
        t: "Le March\xE9",
        s: "La grande halle un jour de march\xE9",
        n: 12,
        lim: [[-34, -33], [22, -37], [37, -24], [39, 18], [24, 36], [-22, 36], [-39, 20], [-40, -14]],
        bord: "muret",
        autour: "ville",
        terre: 0.3,
        plat: 1,
        dalles: [["pave", 0, 0, 44, 38], ["bitume", 0, -27, 80, 13], ["bitume", 0, 28, 78, 14]],
        A: [-24, -27],
        B: [24, 28],
        sites: [[-24, 10], [24, -8]],
        o: `entrepot 0 0 0;immeuble_angle -29 6 90;immeuble -29 -9 90;residence 30 8 -90;residence 30 -5 -90;commerce -9 -31 180;epicerie 10 31 0;maison_bourg -25 25 45;maison_bourg 27 -25 -135;kiosque 14 13 0;kiosque -14 -13 180;etal -16 6 90;etal -16 -2 90;etal 16 -1 -90;etal 16 6 -90;etal -4 14 0;etal 5 -14 180;etal 11 -14 180;etal -11 14 0;chariot_cafe -3 1 40;caisse 3 3 0;caisse 3.4 1.8 80;cartons -5 -4 0;cartons 6 -5 0;tonneaux 0 6 90;parasol -9 11 0;parasol 9 -11 0;camionnette -12 -20 90;camionnette 14 21 95;fourgon -2 22 80;auto_rouge 6 -23 95;break_bleu 20 -18 10;abribus -4 -22 0;abribus_bleu 0 26 180;tricycle -20 14 30;velo 18 12 0;velo 18.8 12.4 0;reverbere -20 18 0;reverbere 20 -14 0;reverbere 19 17 0;reverbere -20 -16 0;cabine_tel -18 -19 0;barrage -20 1 90;barrage 21 1 90;benne_verte 34 17 90`,
        semis: [["bac_vert", 4], ["bac_bleu", 3], ["cartons", 5], ["sacs_noirs", 4], ["velo", 5], ["caisse", 5], ["barriere_ville", 4], ["banc_vert", 3]]
      },
      {
        id: "chantier",
        t: "Le Chantier",
        s: "Un immeuble en construction, deux grues",
        n: 10,
        lim: [[-34, -32], [26, -35], [37, -18], [36, 24], [20, 35], [-28, 34], [-38, 12]],
        bord: "palissade",
        autour: "ville",
        terre: 1,
        buttes: [[-24, -14, 9, 1.8], [24, 20, 8, 1.6]],
        dalles: [["beton", 0, 2, 34, 26]],
        routes: [[[-60, -28], [-36, -24], [-8, -26], [16, -22], [30, -6], [30, 16], [24, 40], [20, 60]]],
        A: [-14, -28],
        B: [6, 30],
        sites: [[-24, 6], [24, 2]],
        o: `chantier 0 3 0;grue_basse -24 18 -60;bulldozer 18 -14 60;bulldozer -20 -2 200;betonniere 15 9 0;betonniere -15 -9 0;prefa_double -6 -29 180;prefa_double 0.6 -29 180;prefa 28 -26 -120;tas_sable -26 -15 0;tas_sable 12 -21 0;tas_terre 24 20 0;tas_terre -10 24 0;tas_terre -29 0 0;echafaudage 0 -9 0;echafaudage 10 -9 0;echafaudage 16 1 90;echafaudage -16 2 90;tuyaux -20 27 0;tuyaux 20 -4 80;camion -14 -20 100;camion 25 10 170;conteneur_ouvert -28 10 90;conteneur_b 14 25 20;conteneur_c -8 17 0;benne_pleine 14 15 0;benne_usee -14 12 90;baraque 6 27 0;caisse_b 5 18 0;caisse_b -5 -13 90;muret -20 -20 20;muret -17 -19 20;muret 20 28 100;cartons -3 20 0;barrage 5 -17 0;barrage 8 -17 0;cone 2 -20 0;cone 11 -17 0`,
        semis: [["cone", 8], ["fut", 5], ["caisse_b", 6], ["barriere_b", 5], ["pneu", 4], ["muret", 3], ["balisage", 3]]
      },
      {
        id: "base",
        t: "Base Nord",
        s: "Bunkers, tentes et tours de garde",
        n: 12,
        lim: [[-39, -34], [28, -38], [42, -20], [41, 26], [24, 38], [-32, 36], [-44, 12]],
        bord: "grillage",
        autour: "foret",
        terre: 0.6,
        buttes: [[0, 2, 10, 1.2]],
        dalles: [["bitume", 4, -6, 60, 20], ["beton", 22, 22, 20, 20]],
        routes: [[[-60, -8], [-42, -8], [-24, -7]]],
        A: [-8, -33],
        B: [6, 33],
        sites: [[-27, 17], [24, -22]],
        o: `caserne -30 20 90;caserne -14 27 0;bunker 0 4 0;bunker 26 -24 90;tente -20 -20 0;tente -12 -21 0;tente -28 -21 0;tente 12 29 20;mirador -36 -26 180;mirador 36 18 -90;guet 34 -30 0;heliport 22 22 0;baraque 6 -27 180;helico_epave 22 22 30;camion_armee -4 -10 80;camion_armee 18 -8 100;break_armee 8 14 40;break_armee -21 2 170;gabions -10 -4 0;gabions -5.8 -4 0;gabions 12 -2 0;gabions 11 12 90;gabions -12 10 90;gabions 4 -16 0;gabions 0 18 0;gabions 4.2 18 0;gabions 18 4 90;gabions -30 4 0;sacs_sable -16 14 0;sacs_sable 30 -10 90;sacs_sable 6 24 180;herissons -22 -8 30;herissons 14 -14 0;barriere -40 -8 90;conteneur_a -18 -12 0;conteneur_c 32 6 90;caisse_b 14 8 0;caisse_b 14.2 9.2 90;caisse -8 14 0;caisse -8 15 0;antenne -38 6 0;fut 20 -16 0;fut 20.7 -16.2 0;chariot 34 -2 0`,
        semis: [["gabion", 5], ["caisse_b", 7], ["caisse", 7], ["fut", 6], ["jerrican", 5], ["sac", 4], ["sapin", 5]]
      },
      {
        id: "port",
        t: "Port des Brumes",
        s: "Bateaux \xE9chou\xE9s, filets et cabanes",
        n: 10,
        lim: [[-34, -31], [14, -36], [31, -30], [33, 28], [16, 35], [-24, 34], [-39, 14], [-40, -14]],
        bord: "muret",
        autour: "village",
        mer: "e",
        terre: 0.5,
        plat: 1,
        dalles: [["beton", 18, 0, 30, 70], ["pave", -14, 0, 30, 16, 8]],
        A: [2, -24],
        B: [-8, 30],
        sites: [[-24, 6], [20, 2]],
        o: `chalutier_rouge 14 4 14;chalutier 24 -22 100;bateau_peche 4 18 40;bateau_peche 24 22 160;bateau_peche -4 -10 70;barque 8 -8 20;barque 10 -5 40;barque 0 6 100;barque -14 14 0;entrepot -26 -20 90;maison_bardage -29 6 90;maison_bardage -26 20 70;cabane_tole 0 28 0;cabane_tole 8 -29 180;cabane 21 -8 90;cabane -8 22 160;halle -10 -26 90;grue_basse 40 32 200;conteneur_a 26 10 90;conteneur_c 6 -18 0;conteneur_ouvert 16 28 0;tonneaux -10 4 0;tonneaux 20 14 90;caisse_b -3 1 0;caisse_b -3 2 90;caisse 16 -14 0;caisse 16 -13 20;futs_peints 26 0 0;camionnette -16 -4 80;fourgon -18 28 20;chariot 12 -20 60;cartons -14 -12 0;barrage 26 -12 0;barrage 5 10 20;reverbere -20 -6 0;reverbere 4 -2 0;reverbere 28 16 0;poubelle_zinc -20 1 0;bois_mort 0 -20 0`,
        semis: [["caisse", 10], ["fut", 7], ["barque", 2], ["pneu", 7], ["cartons", 4], ["buisson_3", 8], ["jerrican", 3]],
        loin: "cargo 62 -8 0;phare -30 60 0;chalutier 48 30 40;bateau_peche 44 -30 200;barque 42 8 60"
      },
      {
        id: "cite",
        t: "La Cit\xE9",
        s: "Immeubles, parking et aire de jeux",
        n: 12,
        lim: [[-40, -32], [-4, -38], [32, -35], [43, -10], [40, 28], [8, 38], [-30, 36], [-44, 8]],
        bord: "grillage",
        autour: "ville",
        terre: 0.25,
        plat: 1,
        dalles: [["bitume", 18, -16, 40, 28], ["pave", -10, 8, 40, 34]],
        routes: [[[60, -14], [40, -14], [24, -16]]],
        A: [14, -31],
        B: [-12, 31],
        sites: [[-29, 14], [24, 14]],
        o: `immeuble -26 -10 90;immeuble -28 14 90;residence 30 24 -100;immeuble_pierre 2 27 0;immeuble_angle 34 6 -90;residence -8 -27 180;garage 28 -30 180;toboggan_tubes -8 6 20;toboggan -2 10 80;portique -12 12 0;tourniquet -4 2 0;banc_vert -14 5 90;banc_vert 2 5 -90;table_pique 2 13 0;auto_bleue 10 -10 0;auto_blanche 13 -10 0;auto_rouge 19 -10 180;auto_brulee 22 -10 5;break_bleu 25 -10 0;camionnette 10 -20 0;auto_blanche 16 -20 180;fourgon 24 -20 0;auto_retournee 4 -16 70;arbre_a -16 -2 0;arbre_a 6 -2 0;arbre_b 12 12 0;arbre_a -16 18 0;arbre_b 14 -2 0;abribus 34 -20 -90;muret 8 5 90;muret 8 8 90;muret -18 9 90;muret -2 -8 0;muret 1.1 -8 0;kiosque 20 4 -90;benne_verte -14 -18 0;bac_plein -16 -18 0;bac_ouvert -17.200 -18 0;reverbere 0 -4 0;reverbere -20 20 0;reverbere 20 -3 0;velo -11 0 0;lampadaire 8 -26 90;lampadaire 27 -4 180;cabine_tel 16 19 0;barrage -14 -12 40;barrage 18 -26 0`,
        semis: [["bac_vert", 5], ["bac_bleu", 4], ["sacs_noirs", 6], ["velo", 5], ["banc_vert", 3], ["buisson_0", 10], ["buisson_1", 10], ["barriere_ville", 4], ["poubelle", 4]]
      },
      {
        id: "ferme",
        t: "La Vieille Ferme",
        s: "Granges, silos et bottes de paille",
        n: 10,
        lim: [[-38, -26], [-8, -37], [30, -34], [42, -6], [36, 28], [4, 37], [-32, 32], [-44, 4]],
        bord: "cloture_bois",
        autour: "champs",
        terre: 0.35,
        relief: 0.7,
        buttes: [[24, -18, 12, 1.8]],
        routes: [[[-60, 14], [-40, 8], [-18, 2], [0, -4], [16, -2], [38, 6], [60, 12]]],
        A: [4, -31],
        B: [-4, 31],
        sites: [[-12.5, 14], [22, 9]],
        o: `ferme_blanche -23 -14 100;grange_verte -21 17 80;grange_atelier 23 14 -90;vieille_ferme 6 24 0;longere 6 -18 180;silo 34 -4 0;silo 34 3 0;eolienne -34 22 0;chateau_eau -14 -30 0;serre 26 -22 0;serre 32.500 -22 0;auvent -6 10 90;tracteur -8 -8 60;tracteur_rouge 14 4 200;botte_ronde -10 4 0;botte_ronde 4 6 40;botte_ronde 6.200 7 10;botte_ronde 13 -9 0;botte_ronde -14 26 0;botte 0 12 0;botte 0 12.700 0;botte 0 12.300 0 .4;botte -30 2 80;botte -30.700 2 80;botte -30.300 2 80 .4;botte 18 -28 0;botte 15 24 30;tonneaux 10 13 0;abreuvoir -4 -12 0;camion_armee 24 -8 40;fut -14 8 0;caisse 20 24 0;arbre_a -4 20 0;arbre_b 36 18 0;arbre_a -34 -8 0;arbre_a 14 -28 0;cloture_bois -8 -22 70;cloture_bois 16 -16 90;cloture_bois -12 -2 10;cloture_bois 26 -2 4;muret 2 2 60;barrage -2 -24 0`,
        semis: [["botte", 9], ["botte_ronde", 5], ["buisson_0", 10], ["buisson_2", 14], ["bois_mort", 4], ["fut", 4], ["poubelle_zinc", 3], ["jerrican", 3]]
      },
      {
        id: "ruines",
        t: "Les Ruines",
        s: "Un village bombard\xE9, rien n\u2019est entier",
        n: 12,
        lim: [[-36, -33], [6, -39], [34, -32], [43, 0], [34, 32], [0, 39], [-32, 34], [-43, 2]],
        bord: "muret",
        autour: "village",
        terre: 0.75,
        relief: 0.5,
        buttes: [[-8, -8, 7, 1.1], [16, 10, 8, 1.3]],
        routes: [[[-60, -6], [-40, -4], [-20, -2], [-2, -8], [12, -18], [22, -34], [28, -60]]],
        A: [2, -33],
        B: [-4, 33],
        sites: [[-24, 12], [26, -4]],
        o: `eglise_ruine 2 14 0;maison_ruine -23 -15 90;maison_ruine 24 -14 -80;maison_ruine -24 24 60;maison_brulee -28 7 90;maison_brulee 28 8 -100;maison_brulee -6 -24 170;chapelle_lierre 26 24 -120;maison 11 -28 180;car_brule -9 -5 60;auto_brulee 12 -10 40;auto_brulee -16 3 120;auto_retournee 0 -14 20;camion_armee 18 -2 100;herissons -14 -12 20;herissons 6 -4 80;herissons 14 22 0;gabions -4 0 10;gabions 20 4 90;gabions -18 14 90;sacs_sable -12 20 180;sacs_sable 10 -18 0;muret -14 6 20;muret -11 7 20;muret 16 -7 70;muret 17 -20 100;muret -30 -6 0;muret 0 -20 0;barrage 4 -10 0;barrage -20 -4 90;tas_terre -8 -8 0;tas_terre 16 10 0;tas_terre 8 -2 0;rocher_1 -16 -20 0;rocher_1 20 16 0;bois_mort 12 2 0;bois_mort -10 28 0;reverbere -6 -10 0;reverbere 10 -14 0;fut -4 6 0`,
        semis: [["rocher_0", 18], ["rocher_1", 7], ["bois_mort", 7], ["muret", 6], ["pneu", 6], ["fut", 6], ["buisson_3", 14], ["buisson_1", 8], ["sac", 4]]
      },
      {
        id: "casse",
        t: "La Casse",
        s: "Des murs d\u2019\xE9paves et de t\xF4le",
        n: 10,
        lim: [[-32, -30], [2, -35], [30, -30], [37, -4], [31, 28], [-2, 35], [-30, 29], [-38, 0]],
        bord: "palissade",
        autour: "industrie",
        terre: 1,
        relief: 0.4,
        dalles: [["bitume", 0, 0, 26, 60, 12]],
        A: [-4, -29],
        B: [4, 29],
        sites: [[-19, 8], [20, -6]],
        o: `garage -20 12 90;cabane_tole 21 -10 -90;entrepot 20 14 -90;prefa_double -16 -24 160;grue_basse -26 -4 30;pile_auto -8 -14 0;pile_auto -5.600 -14 0;pile_auto -10.400 -14 0;pile_auto 6 -6 90;pile_auto 6 -3.600 90;pile_auto -6 4 20;pile_auto -3.700 4.800 20;pile_auto 8 6 70;pile_auto 9 8.300 70;pile_auto 0 17 0;pile_auto 2.400 17 0;pile_auto -2.400 17 0;pile_auto -14 -2 90;pile_auto -14 -4.400 90;pile_auto 10 -18 40;pile_auto 12 -16 40;pile_auto 24 -20 0;pile_auto -26 -14 60;pile_auto 28 2 90;pile_auto -9 24 50;car_brule 0 -4 80;auto_retournee 2 7 30;auto_brulee 14 0 100;auto_blanche -2 -20 60;auto_blanche -22 -2 10;camion 12 22 60;bulldozer -10 10 130;conteneur_a -24 22 20;conteneur_c 14 -26 0;conteneur_ouvert 0 -9 0;benne -18 -14 0;benne_usee 4 12 0;tonneaux 16 -14 0;futs_peints -14 18 0;rayonnage 26 -14 90;pneu -4 0 0;pneu -4 .3 0 .15;pneu -3.900 .1 0 .3`,
        semis: [["pneu", 22], ["fut", 10], ["auto_brulee", 2], ["jerrican", 6], ["caisse_b", 4], ["poubelle_metal", 4]]
      },
      {
        id: "cale",
        t: "La Cale",
        s: "La nuit, la pluie, un carr\xE9 de conteneurs",
        mini: 1,
        nuit: 1,
        n: 10,
        lim: [[-16, -14.6], [-14.6, -16], [14.6, -16], [16, -14.6], [16, 14.6], [14.6, 16], [-14.6, 16], [-16, 14.6]],
        bord: "conteneur",
        autour: "port",
        terre: 0.5,
        mer: "e",
        plat: 1,
        dalles: [["bitume", 0, 0, 38, 38]],
        A: [-11.6, -11.8],
        B: [11.6, 11.8],
        sites: [[-11, 10], [11, -10]],
        o: `conteneur_a 0 1.32 0;conteneur_c 0 -1.32 0;conteneur_b .5 1.32 2 2.6;conteneur_ouvert -7.6 5.7 90;conteneur_ouvert 7.6 -5.7 90;conteneur_b 7.2 6.4 0;conteneur_a 7.5 6.4 3 2.6;conteneur_c -7.2 -6.4 0;conteneur_a -7.5 -6.4 -3 2.6;conteneur_c 12.2 .6 90;conteneur_b -12.2 -.6 90;conteneur_a 1.2 10.3 90;conteneur_b -1.2 -10.3 90;conteneur_c -7.4 11.9 0;conteneur_c 7.4 -11.9 0;caisse_b 4.6 3 10;caisse_b -4.6 -3 15;caisse_b -3.4 9.6 0;caisse_b 3.4 -9.6 30;caisse_b 3.4 -9.6 12 .57;fut 5 -1.4 0;fut -5 1.4 0;fut -5.5 2 0;futs_peints 12.4 -4.8 90;futs_peints -12.4 4.8 90;tonneaux 4.4 12.6 0;tonneaux -4.4 -12.6 0;pneu 3.6 5.2 0;pneu -3.6 -5.2 0;caisse 12 9.4 20;caisse -12 -9.2 80;cone 6.2 1.2 0;lampadaire -12.7 -12.9 45;lampadaire 12.7 12.9 225;lampadaire 12.7 -9.2 135;lampadaire -12.7 9.2 -45`,
        semis: [["jerrican", 2], ["cone", 2]],
        loin: "grue_basse -44 6 20;grue_haute -30 -42 80;entrepot -44 -20 90;entrepot -44 30 90;cargo 40 4 0;silo -20 -44 0;silo -14 -46 0;depot 4 44 180"
      },
      {
        id: "lilas",
        t: "Les Lilas",
        s: "Deux maisons face \xE0 face, une rue au milieu",
        mini: 1,
        n: 10,
        lim: [[-31, -14], [-24, -19], [24, -19], [31, -14], [31, 14], [24, 19], [-24, 19], [-31, 14]],
        bord: "palissade",
        autour: "village",
        terre: 0.15,
        plat: 1,
        dalles: [["bitume", 0, 0, 11, 60], ["beton", -8, 8.6, 7, 6], ["beton", 8, -8.6, 7, 6]],
        A: [-26.5, -3],
        B: [26.5, 3],
        sites: [[-24, 9], [24, -9]],
        o: `etage -15.6 2.4 90;etage 15.6 -2.4 -90;cabane -23.5 -12 90;cabane 23.5 12 -90;camion 1.2 4.6 14;fourgon -1.6 -6.4 160;auto_rouge -8.4 11.4 96;auto_bleue 8.4 -11.4 84;break_bleu 3.2 -13.6 10;auto_blanche -3 14 170;cloture_bois -15.5 -7 0;cloture_bois 15.5 7 0;table_pique -26 5 20;table_pique 26 -5 20;parasol -26 5.4 0;parasol 26 -5.4 0;banc_bois -20 -16 0;banc_bois 20 16 180;bac_vert -9 -5.2 0;bac_brun 9 5.2 0;reverbere -6.4 -10 0;reverbere 6.4 10 180;caisse -7.6 -12.6 10;caisse 7.6 12.6 10;caisse_b -7 -13.6 40;caisse_b 7 13.6 40;barrage -2 -17 0;barrage 2 17 0;arbre_a -28 -8 0;arbre_a 28 8 40;arbre_b -27 13 0;arbre_b 27 -13 0;velo -9.4 -3 80;velo 9.4 3 90`,
        semis: [["buisson_0", 8], ["buisson_1", 8], ["sacs_noirs", 2]]
      },
      carte_bus_default,
      carte_ville_default,
      ...ESC
    ];
    PILE = ["auto_brulee", "auto_blanche", "auto_rouge", "auto_blanche", "auto_bleue", "break_bleu", "auto_blanche"];
    MADE = {
      conteneur: 0,
      pile_auto: (x, y, d, z, r) => [0, 1, 2].slice(0, r() < 0.35 ? 2 : 3).map((i) => [PILE[r() * PILE.length | 0], x + (r() - 0.5) * 0.25, y + (r() - 0.5) * 0.2, d + (r() < 0.5 ? 180 : 0) + (r() - 0.5) * 9, z + i * 1.24]),
      tas_bois: (x, y, d, z) => {
        const L = [], a = d * Math.PI / 180;
        for (let k = 0; k < 3; k++) for (let i = 0; i < 5 - k; i++) {
          const o = (i - (4 - k) / 2) * 0.42;
          L.push(["bois_mort", x - Math.sin(a) * o, y + Math.cos(a) * o, d + (i % 2 ? 180 : 0), z + k * 0.33, 1.25]);
        }
        return L;
      },
      etal: (x, y, d, z) => {
        const a = d * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), p = (u, v) => [x + u * c - v * s, y + u * s + v * c];
        return [["table_pique", ...p(0, 0), d, z], ["parasol", ...p(0, 0.9), d, z], ["caisse", ...p(-1.5, 0.2), d + 90, z], ["cartons", ...p(1.9, 0.6), d, z]];
      },
      puits: (x, y, d, z) => [["fut", x, y, d, z], ["poubelle_zinc", x + 0.9, y + 0.2, 0, z], ["auvent", x, y, d, z]],
      abreuvoir: (x, y, d, z) => [["barque", x, y, d, z]],
      helico_pose: (x, y, d, z) => {
        const a = d * Math.PI / 180, p = (v) => [x - v * Math.sin(a), y + v * Math.cos(a)];
        return [["helico_geant", x, y, d, z], ["helico_geant_avant", ...p(7.228), d + 24, z + 5.493], ["helico_geant_arriere", ...p(-7.167), d - 31, z + 6.691], ["helico_geant_rampe", ...p(-6.192), d, z + 1.32]];
      },
      blinde: (x, y, d, z) => {
        const a = d * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
        return [["quatre4", x, y, d, z], ...[[-0.995, 1.929], [0.995, 1.929], [-0.995, -1.756], [0.995, -1.756]].map(([u, v]) => ["quatre4_roue", x + u * c - v * s, y + u * s + v * c, d + (u < 0 ? 180 : 0), z + 0.559])];
      },
      helico_epave: () => []
    };
    RING = { port: [["conteneur_a", 26], ["conteneur_b", 26], ["caisse_b", 10]], village: [["maison", 9], ["maison_bourg", 8], ["etage", 4], ["arbre_a", 60], ["arbre_b", 46], ["sapin", 20]], ville: [["immeuble", 8], ["residence", 8], ["immeuble_ocre", 4], ["etage", 6], ["arbre_a", 40], ["arbre_b", 24]], industrie: [["entrepot", 5], ["depot", 4], ["silo", 5], ["manufacture", 3], ["arbre_a", 44], ["arbre_b", 34], ["cheminee", 2], ["sapin", 30]], foret: [["sapin", 330], ["arbre_b", 50], ["rocher_2", 16], ["rocher_3", 14]], montagne: [["sapin", 250], ["rocher_2", 44], ["rocher_3", 44], ["chalet", 4]], champs: [["arbre_a", 70], ["arbre_b", 50], ["ferme_blanche", 2], ["silo", 3], ["eolienne", 3], ["botte_ronde", 26], ["sapin", 30]] };
  }
});

// banc/inst.js
import fs from "fs";
globalThis.window = globalThis;
globalThis.document = { createElement: () => ({ style: {}, getContext: () => new Proxy({ createImageData: (w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }), getImageData: (x, y, w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }) }, { get: (o, k) => o[k] ?? (() => ({ addColorStop() {
} })), set: () => true }), append() {
} }), head: { append() {
} }, body: { append() {
} }, getElementById: () => null };
globalThis.FICHIERS = {};
var { plan: plan2 } = await Promise.resolve().then(() => (init_cartes(), cartes_exports));
var F = process.argv[2];
var id = process.argv[3];
var A = {};
for (const n of fs.readdirSync(F)) if (/\.json$/.test(n) && /^(batiments|objets|lieux|village|rues\d|train|armes|plus_(?!esc_)\w+)\.json$/.test(n)) {
  const j = JSON.parse(fs.readFileSync(F + n));
  if (j.assets) Object.assign(A, j.assets);
}
var m = plan2(id, A, JSON.parse(fs.readFileSync(F + "portes.json")));
console.log(JSON.stringify(Object.keys(m.inst)));
