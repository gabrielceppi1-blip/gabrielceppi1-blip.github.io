'use strict';
/* ================= Cité Lumière : données du jeu ================= */
const Q = new URLSearchParams(location.search);
const SPEED = Math.max(1, Math.min(3600, +Q.get('vite') || 1)); // test : ?vite=60 accélère le temps
const now = () => Date.now();

/* ---- matières premières (usine) : id, nom, minutes, niveau ---- */
const RAW = [
  ['pierre', 'Pierre', 1, 1], ['bois', 'Bois', 3, 1], ['fer', 'Fer', 5, 2], ['plastique', 'Plastique', 10, 5],
  ['graines', 'Graines', 20, 7], ['sable', 'Sable', 30, 9], ['chimie', 'Chimie', 60, 12],
  ['tissu', 'Tissu', 120, 15], ['verre', 'Verre', 180, 18]
];
/* ---- produits (commerces) : id, nom, commerce, minutes, niveau, recette ---- */
const GOODS = [
  ['brique', 'Brique', 'atelier', 4, 3, { pierre: 2 }],
  ['planche', 'Planche', 'atelier', 6, 3, { bois: 2 }],
  ['clous', 'Clous', 'atelier', 8, 4, { fer: 2 }],
  ['pelle', 'Pelle', 'atelier', 15, 6, { bois: 1, fer: 1, pierre: 1 }],
  ['pousse', 'Jeune pousse', 'jardinerie', 20, 7, { graines: 2 }],
  ['pot', 'Pot de fleurs', 'jardinerie', 30, 9, { brique: 1, sable: 1 }],
  ['engrais', 'Engrais', 'jardinerie', 50, 12, { chimie: 1, graines: 1 }],
  ['farine', 'Farine', 'boulangerie', 25, 8, { graines: 2 }],
  ['pain', 'Pain', 'boulangerie', 30, 10, { farine: 2 }],
  ['gateau', 'Gâteau', 'boulangerie', 60, 14, { pain: 1, farine: 1, graines: 1 }],
  ['tuyau', 'Tuyau', 'quincaillerie', 25, 10, { plastique: 2, fer: 1 }],
  ['marteau', 'Marteau', 'quincaillerie', 30, 11, { planche: 1, fer: 2 }],
  ['peinture', 'Peinture', 'quincaillerie', 60, 13, { chimie: 2, plastique: 1 }],
  ['chaise', 'Chaise', 'meubles', 30, 14, { planche: 2, clous: 1 }],
  ['table', 'Table', 'meubles', 60, 15, { planche: 3, clous: 2 }],
  ['canape', 'Canapé', 'meubles', 120, 18, { tissu: 2, planche: 1, clous: 1 }],
  ['tshirt', 'T-shirt', 'mode', 75, 16, { tissu: 2 }],
  ['baskets', 'Baskets', 'mode', 90, 17, { tissu: 1, plastique: 2 }],
  ['sac', 'Sac', 'mode', 120, 19, { tissu: 2, fer: 1 }],
  ['cable', 'Câble', 'electronique', 30, 19, { fer: 2, plastique: 1 }],
  ['ampoule', 'Ampoule', 'electronique', 60, 20, { verre: 1, fer: 1 }],
  ['tele', 'Télé', 'electronique', 180, 21, { cable: 2, verre: 2, plastique: 1 }]
];
/* ---- objets spéciaux (trouvés au hasard) ---- */
const SPECIAL = [
  ['etagere', 'Étagère', 'stock'], ['palette', 'Palette', 'stock'], ['cadenas', 'Cadenas', 'stock'],
  ['piquet', 'Piquet', 'terrain'], ['plan', 'Plan', 'terrain'], ['pioche', 'Pioche', 'terrain']
];

const IT = {}; // tous les objets
RAW.forEach(([id, n, m, l], i) => IT[id] = { id, n, cat: 'raw', t: m * 60, lvl: l, ord: i, v: Math.round(6 + Math.pow(m, .8) * 2.5) });
GOODS.forEach(([id, n, s, m, l, r], i) => {
  let v = 10 + m * 2; for (const k in r) v += IT[k].v * r[k];
  IT[id] = { id, n, cat: 'good', shop: s, t: m * 60, lvl: l, rec: r, ord: 100 + i, v: Math.round(v) };
});
SPECIAL.forEach(([id, n, g], i) => IT[id] = { id, n, cat: 'sp', grp: g, ord: 200 + i, v: 180, lvl: 1 });

/* ---- bâtiments ----
 cat : res (maisons), ind (usines), com (commerces), util (services publics), svc (services), parc, spe (spéciaux)
 w,d : emprise en cases ; c : prix ; l : niveau requis ; inc : hausse du prix à chaque exemplaire */
const BT = {
  mairie: { n: 'Mairie', cat: 'spe', w: 3, d: 3, fixed: 1, desc: 'Récolte les impôts de tes habitants.' },
  entrepot: { n: 'Entrepôt', cat: 'spe', w: 2, d: 2, fixed: 1, desc: 'Stocke tes matières et tes produits.' },
  panneau: { n: 'Panneau des villes', cat: 'spe', w: 1, d: 1, fixed: 1, desc: 'Va visiter les villes des autres maires.' },
  maison: { n: 'Maison', cat: 'res', w: 2, d: 2, c: 100, l: 1, desc: 'Ta maison à toi : donne-lui des matières pour qu\'elle grandisse.' },
  usine: { n: 'Usine', cat: 'ind', w: 2, d: 2, c: 600, l: 1, desc: 'Produit les matières premières.' },
  atelier: { n: 'Atelier', cat: 'com', w: 2, d: 2, c: 900, l: 3, col: '#c8743a', desc: 'Briques, planches, clous…' },
  jardinerie: { n: 'Jardinerie', cat: 'com', w: 2, d: 2, c: 4000, l: 7, col: '#4fae4a', desc: 'Pousses, pots de fleurs, engrais.' },
  boulangerie: { n: 'Boulangerie', cat: 'com', w: 2, d: 2, c: 6000, l: 8, col: '#e0a43a', desc: 'Farine, pain, gâteaux.' },
  quincaillerie: { n: 'Quincaillerie', cat: 'com', w: 2, d: 2, c: 10000, l: 10, col: '#d24b3e', desc: 'Tuyaux, marteaux, peinture.' },
  meubles: { n: 'Magasin de meubles', cat: 'com', w: 2, d: 2, c: 25000, l: 14, col: '#8a5a3a', desc: 'Chaises, tables, canapés.' },
  mode: { n: 'Boutique de mode', cat: 'com', w: 2, d: 2, c: 40000, l: 16, col: '#d0459a', desc: 'T-shirts, baskets, sacs.' },
  electronique: { n: 'Électronique', cat: 'com', w: 2, d: 2, c: 60000, l: 19, col: '#3a7ad8', desc: 'Câbles, ampoules, télés.' },
  marche: { n: 'Marché', cat: 'spe', w: 2, d: 2, c: 1500, l: 4, max: 1, desc: 'Vends tes objets aux autres maires.' },
  gare: { n: 'Port de commerce', cat: 'spe', w: 3, d: 2, c: 3000, l: 5, max: 1, desc: 'Des bateaux passent des commandes contre des récompenses.' },
  centrale: { n: 'Centrale électrique', cat: 'util', u: 'elec', cap: 15, w: 2, d: 2, c: 1200, l: 2, inc: 1.25, desc: 'Fournit l\'électricité.' },
  chateau: { n: 'Château d\'eau', cat: 'util', u: 'eau', cap: 15, w: 2, d: 2, c: 1500, l: 3, inc: 1.25, desc: 'Fournit l\'eau.' },
  dechets: { n: 'Déchetterie', cat: 'util', u: 'dech', cap: 15, w: 2, d: 2, c: 2500, l: 5, inc: 1.25, desc: 'Ramasse les déchets.' },
  solaire: { n: 'Parc solaire', cat: 'util', u: 'elec', cap: 50, w: 3, d: 3, c: 15000, l: 11, inc: 1.25, desc: 'Beaucoup d\'électricité, zéro fumée.' },
  epuration: { n: 'Usine des eaux', cat: 'util', u: 'eau', cap: 50, w: 3, d: 2, c: 20000, l: 13, inc: 1.25, desc: 'Beaucoup d\'eau propre.' },
  tri: { n: 'Centre de tri', cat: 'util', u: 'dech', cap: 50, w: 3, d: 2, c: 25000, l: 15, inc: 1.25, desc: 'Recycle beaucoup de déchets.' },
  pompiers: { n: 'Caserne de pompiers', cat: 'svc', s: 'feu', r: 7, w: 2, d: 2, c: 3000, l: 4, inc: 1.3, desc: 'Protège les maisons proches. Requis au-delà du niveau 3.' },
  police: { n: 'Commissariat', cat: 'svc', s: 'pol', r: 7, w: 2, d: 2, c: 5000, l: 6, inc: 1.3, desc: 'Protège les maisons proches. Requis au-delà du niveau 5.' },
  clinique: { n: 'Clinique', cat: 'svc', s: 'san', r: 7, w: 2, d: 2, c: 8000, l: 8, inc: 1.3, desc: 'Soigne les maisons proches. Requis au-delà du niveau 7.' },
  banc: { n: 'Banc et lampadaire', cat: 'parc', b: 1, r: 3, w: 1, d: 1, c: 200, l: 2, inc: 1.08 },
  bosquet: { n: 'Bosquet', cat: 'parc', b: 1, r: 3, w: 1, d: 1, c: 300, l: 3, inc: 1.08 },
  fontaine: { n: 'Fontaine', cat: 'parc', b: 2, r: 4, w: 1, d: 1, c: 1500, l: 5, inc: 1.1 },
  jardin: { n: 'Jardin public', cat: 'parc', b: 4, r: 5, w: 2, d: 2, c: 4000, l: 6, inc: 1.1 },
  statue: { n: 'Statue du fondateur', cat: 'parc', b: 3, r: 5, w: 1, d: 1, c: 6000, l: 9, inc: 1.1 },
  kiosque: { n: 'Kiosque à musique', cat: 'parc', b: 6, r: 6, w: 2, d: 2, c: 12000, l: 11, inc: 1.12 },
  grandparc: { n: 'Grand parc', cat: 'parc', b: 10, r: 7, w: 3, d: 3, c: 30000, l: 13, inc: 1.15 },
  granderoue: { n: 'Grande roue', cat: 'parc', b: 14, r: 8, w: 3, d: 3, c: 60000, l: 16, inc: 1.2 },
  tour: { n: 'Tour Lumière', cat: 'parc', b: 22, r: 10, w: 2, d: 2, c: 150000, l: 20, inc: 1.3, desc: 'Le monument de ta ville. Elle brille la nuit.' },
  ecole: { n: 'École', cat: 'cult', b: 5, r: 8, tx: 4, w: 2, d: 2, c: 7000, l: 7, inc: 1.3, desc: 'Les familles adorent. Les maisons proches sont plus belles et ta ville gagne plus d\'impôts.' },
  cinema: { n: 'Cinéma', cat: 'cult', b: 7, r: 8, tx: 5, w: 2, d: 2, c: 18000, l: 10, inc: 1.3, desc: 'Sorties du soir garanties. Plus de beauté autour et plus d\'impôts.' },
  musee: { n: 'Musée', cat: 'cult', b: 10, r: 9, tx: 7, w: 3, d: 2, c: 35000, l: 12, inc: 1.3, desc: 'Les touristes arrivent. Beaucoup de beauté autour et plus d\'impôts.' },
  stade: { n: 'Stade', cat: 'cult', b: 14, r: 11, tx: 10, w: 3, d: 3, c: 70000, l: 15, inc: 1.35, desc: 'Le grand match ! Énorme bonus de beauté et d\'impôts.' },
  aeroport: { n: 'Aéroport', cat: 'spe', w: 4, d: 3, c: 40000, l: 12, max: 1, desc: 'Remplis l\'avion cargo : grosses récompenses à chaque décollage.' },
  // bâtiments qui poussent tout seuls dans les zones peintes (jamais dans le menu Construire)
  zr: { n: 'Habitations', cat: 'zr', z: 1, w: 1, d: 1, c: 0, l: 999, desc: 'Des habitants se sont installés dans ta zone verte.' },
  zc: { n: 'Commerces', cat: 'zc', z: 2, w: 1, d: 1, c: 0, l: 999, desc: 'Des commerçants se sont installés dans ta zone bleue.' },
  zi: { n: 'Industries', cat: 'zi', z: 3, w: 1, d: 1, c: 0, l: 999, desc: 'Des entreprises se sont installées dans ta zone jaune.' }
};
const SHOPS = Object.keys(BT).filter(k => BT[k].cat === 'com');
const CATS = [
  ['res', 'Maisons'], ['ind', 'Usines'], ['com', 'Commerces'], ['util', 'Énergie, eau'],
  ['svc', 'Services'], ['parc', 'Parcs'], ['cult', 'Loisirs'], ['spe', 'Spécial']
];

/* ---- maisons ---- */
const RES_MAX = 12;
const RES_POP = [0, 10, 25, 50, 85, 130, 190, 260, 350, 460, 590, 740, 920];
const RES_FLOORS = [0, 1, 2, 3, 4, 6, 9, 13, 18, 24, 32, 42, 56];
const UTIL_LVL = { elec: 2, eau: 3, dech: 5 }; // niveau de ville où le besoin apparaît
const SVC_NEED = { feu: 3, pol: 5, san: 7 }; // au-delà de ce niveau de maison, il faut ce service
const LAND_NEED = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]; // valeur du terrain requise pour atteindre ce niveau
const LAND_STEP = [2, 6, 12]; // beauté nécessaire pour chaque palier
const resNeed = l => Math.max(1, Math.round(l * .85)); // consommation d'électricité / eau / déchets
const resMaxCount = lv => 4 + lv * 2;
const factMaxCount = lv => lv >= 20 ? 6 : lv >= 16 ? 5 : lv >= 12 ? 4 : lv >= 8 ? 3 : lv >= 4 ? 2 : 1;
const FACT_SLOT_COST = [0, 0, 0, 1500, 8000, 30]; // 3e et 4e place en pièces, 5e en gemmes
const SHOP_Q_COST = [0, 0, 0, 5, 10, 20, 35, 50]; // gemmes pour ouvrir une place de file

/* ---- niveaux de ville ---- */
const xpNext = l => Math.round(40 * Math.pow(l, 1.7) + 20);

/* ---- carte ---- */
const N = 48, BS = 8, NB = N / BS; // 48 x 48 cases, quartiers de 8 x 8
const START_BLOCKS = [[2, 2], [3, 2], [2, 3], [3, 3]];

/* ---- entrepôt et terrain ---- */
const storeCap = l => 60 + l * 15;
const storeNeed = l => l + 1; // nombre de chaque objet pour passer au niveau suivant
const landCost = k => Math.round(1500 * Math.pow(1.55, k));
const landNeed = k => 1 + Math.floor(k * .75);

/* ---- divers ---- */
const gemsFor = s => Math.max(1, Math.ceil(s / 240)); // accélérer : 1 gemme / 4 min
const missingGems = id => Math.max(1, Math.ceil(IT[id].v / 25));
const MARKET_SLOTS = 4, MARKET_MAX_SLOTS = 10;
const DAILY_GIFT = [
  { c: 500 }, { g: 3 }, { sp: 1 }, { c: 1500 }, { g: 5 }, { sp: 2 }, { g: 15 }
];
