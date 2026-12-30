// Builds Le Moulin and La Fonderie once in the world: what is drawn, what stops bodies and bullets, what moves. Nothing to download: our table and the pictures of the game.
/** What the world lends (monde.js): how to read an object, a picture, a package of files. */
export const outilsDeux=o=>{};
// name: [picture of the game, tint, pictures a metre, roughness, metal, glow, how it is laid]
// laid: nothing = by the place in the world (walls, floors: no seam between two pieces); 1 = along the length of each piece, each at its own spot and tone (boards, beams, iron); 2 = the length goes down the picture (tiles, corrugated sheets)
export const MATS={sol_fonte:['Beton',[.88,.81,.72],.24,.9],brique:['Brique rouge',[.90,.85,.80],.5],brique_noire:['Brique brune',[1.12,1.0,.94],.75],pierre:['Pierre de mur',[1.10,1.05,.95],.5],pierre_taille:['Beton',[1.42,1.26,1.0],.55,.9,0,0,1],
 fer:['Acier galvanise',[.20,.195,.195],.8,.55,.45,0,1],fonte:['Acier galvanise',[.34,.32,.31],.8,.5,.5,0,1],larme:['Acier sombre',[1.75,1.85,2.1],1,.5,.45,0,1],fer_clair:['Acier galvanise',[.80,.80,.80],1,.42,.6,0,1],fer_rouille:['Metal rouille',[.66,.50,.40],.7,.8,.25,0,1],rouille:['Metal rouille',[.50,.33,.23],.6,.85,.2,0,1],
 bleu:['Acier galvanise',[.17,.27,.36],.7,.55,.25,0,1],vert_machine:['Acier galvanise',[.24,.37,.27],.8,.55,.25,0,1],ocre:['Acier galvanise',[.62,.38,.10],.7,.55,.25,0,1],rouge:['Acier galvanise',[.46,.085,.055],.7,.5,.25,0,1],
 bronze:['Acier galvanise',[.80,.50,.20],.8,.38,.8],bronze_vif:['Acier galvanise',[1.2,.82,.36],1,.28,.85],cuivre:['Acier galvanise',[.85,.42,.24],1,.42,.75,0,1],
 sable:['Terreau',[.72,.62,.52],.8],tole:['Tole depot',[.74,.75,.75],.5,.55,.35,0,2],zinc:['Acier galvanise',[.62,.66,.70],.6,.45,.5,0,1],
 planches:['Plancher brut',[.94,.80,.62],.55,.88,0,0,1],planches_claires:['Plancher brut',[1.18,1.04,.84],.55,.88,0,0,1],planches_mouillees:['Planches de mur',[.62,.56,.48],.7,.45,0,0,2],planches_grises:['Planches de mur',[1.15,1.05,.92],.6,.9,0,0,2],bois_sombre:['Bois sombre',[1.35,1.05,.80],.7,.85,0,0,1],plancher:['Plancher brut',[.74,.60,.46],.5,.8,0,0,0],
 tuiles:['Vieilles tuiles',[1.25,.92,.78],.42,.9,0,0,2],toile:['Toile de sac',[2.05,1.12,.44],1.6,.95,0,0,1],ecorce:['Bois n_arbre_chene',[1.15,1.0,.85],.8,.95,0,0,1],bout:['*cernes',[1,1,1],1,.9,0,0,3],
 paves:['Paves',[1.05,1.0,.92],.42],sciure:['Terreau',[2.6,1.95,1.05],.5],lit:['Pierre ruine',[.78,.84,.66],.6],suie:['Beton',[.16,.145,.135],.4],sable_sol:['Terreau',[1.05,.82,.62],.55],volet:['Planches de mur',[.42,.78,.70],.7,.8,0,0,2],paille:['Terreau',[3.0,2.2,.95],.9,.95,0,0,1],herbe_terre:null,
 fonte_vive:[null,[.25,.06,.01],1,1,0,[3.6,1.05,.16]],lampe:[null,[.3,.24,.16],1,.4,0,[2.6,1.7,.8]],braise:[null,[.2,.05,.01],1,1,0,[1.5,.32,.04]]};
// ---------- pictures drawn here, once ----------
