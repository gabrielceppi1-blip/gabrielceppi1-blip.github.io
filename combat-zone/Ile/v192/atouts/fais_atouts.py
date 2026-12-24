"""neuf/atouts.js : the old one with 24 perks, their drawings (ours), and what becomes of the choices of the older accounts."""
import re
S='/tmp/claude-0/s/676820219990/scratchpad/';o=open(S+'v191/Tout/atouts.js',encoding='utf8').read()
old=o[o.index('const D={')+len('const D={'):o.index("};\nexport const signe")]
A=[ # key, colour, name, sentence
('leger',0,'Poids plume','Tu cours 8 % plus vite et tes glissades vont plus loin.'),
('fonceur',0,'Fonceur','Tu tires sans t’arrêter de courir, et tu vas plus vite quand tu recharges.'),
('dexterite',0,'Dextérité','Tu tires droit sans viser, même en glissade ou en plein saut, et tu tombes de plus haut sans te faire mal.'),
('froid',0,'Sang-froid','Drones et frappes ennemis ne te visent jamais, et les lunettes te repèrent de bien moins loin.'),
('spectre',0,'Fantôme','Les drones ennemis ne te voient pas, et les ennemis te repèrent de moins loin.'),
('ninja',0,'Ninja','Tes pas ne s’entendent plus, même dans leur dos, et tes tirs attirent beaucoup moins de monde.'),
('balistique',0,'Protection balistique','Les explosions te font deux fois moins mal.'),
('obscurite',0,'Obscurité','Les mines ennemies ne sautent plus sous tes pieds.'),
('pillard',1,'Pillard','Tes victimes laissent une sacoche : passe dessus pour reprendre des balles et une grenade.'),
('mains',1,'Main leste','Tu recharges un quart plus vite et tu changes d’arme presque deux fois plus vite.'),
('vigilance',1,'Vigilance','Le bord de l’écran rougit du côté d’où un ennemi hors de ta vue te vise.'),
('ingenieur',1,'Ingénieur','Tu vois les mines et les engins ennemis à travers les murs.'),
('instinct',1,'Instinct de chasseur','Après chaque élimination, une flèche te montre l’ennemi le plus proche.'),
('surarmement',1,'Surarmement','Ta classe peut porter deux armes principales.'),
('endurci',1,'Endurci au combat','Les explosions ne secouent presque plus ta vue, et le gaz te fait deux fois moins mal.'),
('lien',1,'Lien explosif','Un ennemi touché par ton explosion reste marqué six secondes, même derrière un mur.'),
('traqueur',2,'Traqueur','Les pas des ennemis proches restent au sol et sur ta carte.'),
('tenace',2,'Régénération rapide','Une élimination te rend de la vie tout de suite, et elle remonte plus tôt après une blessure.'),
('presse',2,'Détermination','Tes récompenses de série demandent une élimination de moins. En Battle Royale, la troisième donne un drone.'),
('sprinteur',2,'Sprinteur tactique','Ton sprint dure deux fois plus longtemps.'),
('quartier',2,'Quartier-maître','Tes grenades reviennent toutes seules, une à la fois.'),
('vendetta',2,'Vendetta','Quand tu reviens, tu vois où est celui qui t’a tué. L’éliminer rapporte plus.'),
('colosse',2,'Colosse','Abattre un ennemi à moins de six mètres te rend 60 points de vie.'),
('concentration',2,'Concentration','Quand tu vises, ton arme se cabre bien moins et tes balles restent groupées, même en marchant.')]
k0='#0d1215';F='<path d="M-21-3.200h13l1.500-3h11l1.500 3h15v3.400H8.500l-1.600 2.400 2.300 7.400H4.600L2.600 3h-6l-2.400 4.800h-5.400L-9.600 3-21 6z" transform="translate(%s) rotate(%s) scale(%s)"/>'
N={
'fonceur':'<path d="M13 16h13l2-4h10v4h9v5H37.500l-2 3 3.500 11h-6.500l-3.500-10h-4l-3 6h-7l2-6.500-6.500 4z"/><path d="M1 9h11v4H1zM3 18h6.500v4H3zM0 33h12v4H0zM6 41h17v4H6z"/>',
'dexterite':'<path d="M11 26V11a2.700 2.700 0 0 1 5.400 0v9V6.500a2.700 2.700 0 0 1 5.400 0V19V5a2.700 2.700 0 0 1 5.400 0v14.500V9a2.700 2.700 0 0 1 5.400 0v18l2.800-4.600c2-3 6.400-.6 5.200 2.600L34 39.500C32.200 43.600 29 46 24 46c-8 0-13-5.500-13-14z"/><path d="M15.500 36c6-.5 10.500-4 12-10M19 40.500c5-1 8.500-3.500 10.500-7.500" fill="none" stroke="#0d1215" stroke-width="2" opacity=".55"/>',
'froid':'<path d="M24 2a8.500 9.500 0 1 1 0 19 8.500 9.500 0 0 1 0-19zM4 46c0-14 8-21.500 20-21.500S44 32 44 46z"/><path d="M24 28v15M17.500 31.700l13 7.600M30.500 31.700l-13 7.600M21.700 29l2.300 2 2.300-2M21.700 42l2.300-2 2.300 2" fill="none" stroke="#0d1215" stroke-width="2.200" opacity=".75"/>',
'spectre':'<path d="M24 2C13 2 8.500 11.500 8.500 22.500c0 10-1.800 15-4.500 20.500 4.500-1.400 7 .2 9.500 3 3-3.600 7-3.600 10.500 0 3.500-3.600 7.500-3.600 10.500 0 2.500-2.800 5-4.400 9.500-3-2.700-5.500-4.500-10.500-4.500-20.500C39.500 11.500 35 2 24 2z"/><path d="M24 9.500c-6 0-9.500 4.500-9.500 10.700 0 5.800 4 9.300 9.500 9.300s9.500-3.500 9.500-9.300C33.500 14 30 9.500 24 9.500z" fill="#0d1215" opacity=".72"/><path d="M17.500 19.500l5 1.800-4 1.700zM30.500 19.500l-5 1.800 4 1.700z"/>',
'ninja':'<path d="M22 4C11.500 4 6.500 12 6.500 22.500 6.500 35 13.500 45 22 45s15.500-10 15.500-22.500C37.500 12 32.500 4 22 4z"/><path d="M36 11l10-7-3 9 4 6-10-3z"/><path d="M8.500 17.500c8 2.500 19 2.500 27 0 .8 5.500-2 9.500-6.500 9.500-3 0-5-1.200-7-3-2 1.800-4 3-7 3-4.500 0-7.300-4-6.500-9.500z" fill="#0d1215" opacity=".75"/><path d="M12.500 21l6.500 1.500-4.500 1.800zM31.500 21L25 22.500l4.500 1.800z"/>',
'balistique':'<path d="M13 3l5 1c1.500 5 10.500 5 12 0l5-1 4 9.500c-3 4-3 8 0 12V42c0 2-1 3-3 3H12c-2 0-3-1-3-3V24.500c3-4 3-8 0-12z"/><path d="M16 15.500h16V26H16zM14 30h8.500v9.500H14zM25.500 30H34v9.500h-8.500z" fill="#0d1215" opacity=".55"/><path d="M16 19h16M16 22.500h16" stroke="currentColor" stroke-width="1.300"/>',
'obscurite':'<path d="M29 2a14 14 0 1 0 11.500 20A16 16 0 0 1 29 2z"/><path d="M19 33.500h10V37c5 .5 10 1.600 14 3.200V46H5v-5.800C9 38.600 14 37.500 19 37z"/><path d="M12 42h24" stroke="#0d1215" stroke-width="2" opacity=".6"/><path d="M41 5l1.200 3 3 1.200-3 1.200L41 13.500l-1.200-3.100-3-1.200 3-1.200z"/>',
'vigilance':'<path fill-rule="evenodd" d="M24 14C13 14 6 20.500 2 28c4 7.500 11 14 22 14s18-6.500 22-14c-4-7.500-11-14-22-14zm0 4.500a9.500 9.500 0 1 1 0 19 9.500 9.500 0 0 1 0-19z"/><circle cx="24" cy="28" r="4.800"/><path d="M22 2h4v8h-4zM8.500 6.500l3.300-2.200 4.200 6.500-3.300 2.200zM39.500 6.500l-3.300-2.200-4.200 6.500 3.300 2.200z"/>',
'ingenieur':'<path d="M40 11.500l-6.500 6-5-1-1.200-5L33.500 5C27 2.500 20 7.500 21 15L4.500 31a5.600 5.600 0 0 0 8 8L29 23c7.500 1.200 13-5 11-11.500z"/><path fill-rule="evenodd" d="M33.500 27.500h4l.6 2.700 2 .9 2.500-1.500 2.800 2.800-1.500 2.500.9 2 2.700.6v4l-2.700.6-.9 2 .6 1.400H28.300l-.9-3-2.400-.9v-4l2.400-1 .9-2-1.500-2.400 2.800-2.800 2.500 1.500 1-.7zm2 8.300a4.200 4.200 0 1 0 0 8.400 4.200 4.200 0 0 0 0-8.400z"/>',
'instinct':'<path d="M9 3c6 13 5 28-3.500 41C17.500 33 20 16.500 9 3zM23 2c6.500 14 5.500 30-4.500 44C32 34.500 34.500 16.500 23 2zM37 3c6 13 4.500 28-6 41.500C44.500 34 48 16.500 37 3z"/>',
'surarmement':F%('24 14','-10','1.06 1.35')+F%('24 34.5','-10','-1.06 1.35'),
'endurci':'<path d="M4 29.500C4 14 12.500 5 24 5s20 9 20 24.500v3H4z"/><path d="M2.500 34.500h43V38c-8.500-.8-13 1.600-16.500 7H19c-3.500-5.400-8-7.800-16.500-7z"/><path d="M24 5.500v12l-4.500 4.500 7 3.500-3.500 7" fill="none" stroke="#0d1215" stroke-width="2.600" opacity=".7"/>',
'lien':'<path d="M24 1l4.500 10.500L38 5l-2.500 11.500L47 18l-9.500 7 7.500 9.500-11.500-1L35 46l-11-8-11 8 1.500-12.500-11.500 1L10.500 25 1 18l11.500-1.500L10 5l9.500 6.500z"/><path fill-rule="evenodd" d="M24 13a10 10 0 1 1 0 20 10 10 0 0 1 0-20z" fill="#0d1215" opacity=".7"/><path d="M24 16.500l6.500 6.500-6.500 6.500-6.500-6.500z"/>',
'traqueur':'<path d="M17 4c5 0 7 6 7 12 0 5-2 8-2 11h-9c0-4-3-7-3-12C10 9 12 4 17 4zM13 30h9c0 5-1 9-5 9s-5-4-4-9zM33 14c4 0 6 5 6 10s-3 7-3 10h-7c0-3-2-6-2-10 0-5 2-10 6-10zM29 37h7c0 4-1 7-4 7s-4-3-3-7z"/>',
'sprinteur':'<path d="M2 8h9.500L23 24 11.500 40H2l11.500-16zM16.500 8H26l11.500 16L26 40h-9.500L28 24zM31 8h6.500L47 24l-9.500 16H31l10-16z"/>',
'quartier':'<path d="M24 2a22 22 0 0 1 20.500 14l2.500-1-3.500 10-9-5.500 4.500-1.700A17 17 0 0 0 9 18.500l-4.700-1.700A22 22 0 0 1 24 2zM24 46A22 22 0 0 1 3.500 32L1 33l3.500-10 9 5.500L9 30.200a17 17 0 0 0 30-.7l4.700 1.700A22 22 0 0 1 24 46z"/><path d="M21.500 12h5v3.500h-5zM27 11.500l5 3-1 4-4-3z"/><path d="M24 17c4.600 0 7 3.600 7 8.200S28 34.500 24 34.500s-7-4.700-7-9.300S19.400 17 24 17z"/>',
'vendetta':'<path d="M24 1l6 9v19H18V10zM10 29.500h28v5H10zM21 36h6v7.500a3 3 0 0 1-6 0z"/><path d="M24 7v21" stroke="#0d1215" stroke-width="2.200" opacity=".6"/><path d="M39 6c3 4.500 4.500 7 4.500 9.500a4.500 4.500 0 0 1-9 0C34.500 13 36 10.500 39 6zM9.500 13c2.200 3.300 3.300 5 3.300 7a3.300 3.300 0 0 1-6.600 0c0-2 1.100-3.700 3.300-7z"/>',
'colosse':'<path d="M24 2a6 6.500 0 1 1 0 13 6 6.500 0 0 1 0-13z"/><path d="M8 17.500c4.500-2.500 10-2.500 16 .5 6-3 11.500-3 16-.5l6 14-6.500 11.500-6-3 3-8.500-3.500-6v20.500H15V25.500l-3.500 6 3 8.500-6 3L2 31.500z"/><path d="M24 19v9M17 31h14M18 36h12" stroke="#0d1215" stroke-width="2" opacity=".55"/>',
'concentration':'<path d="M24 6a18 18 0 1 0 0 36 18 18 0 0 0 0-36zm0 5a13 13 0 1 1 0 26 13 13 0 0 1 0-26z" fill-rule="evenodd"/><path d="M22 2h4v13h-4zM22 33h4v13h-4zM2 22h13v4H2zM33 22h13v4H33z"/><circle cx="24" cy="24" r="3"/>'}
import json
q=lambda t:"'"+t.replace("'","\\'")+"'"
t='''// Perks: three to choose, one of each colour, before a match. What each one does is in the files of the match and in effets.js.
export const ATOUTS={
'''+',\n'.join(f" {k}:{{r:{r},t:{q(n)},d:{q(d)}}}" for k,r,n,d in A)+'''};
export const COULEURS=[['Bleu','#4a97dd'],['Rouge','#e0523c'],['Vert','#63b94c']];
const D={'''+old+',\n'+',\n'.join(f" {k}:{q(v)}" for k,v in N.items())+'''};
export const signe=(k,s=44)=>`<svg viewBox="0 0 48 48" width="${s}" height="${s}" fill="currentColor">${D[k]}</svg>`;
/** The ones in use now. */
export const EN={};
export function choisir(L){for(const k in ATOUTS)EN[k]=(L??[]).includes(k)}
// ---------- The choices made before 1.9.2 ----------
/** The nine old ones and what they are called now; when two of them want the same colour, the first keeps it and the other becomes its nearest of a colour that is still free. */
const SUITE={blinde:'balistique',demineur:'balistique',sang:'dexterite',discret:'ninja'},PRES={leger:['','mains','sprinteur'],balistique:['','endurci','tenace'],dexterite:['','mains','concentration'],ninja:['','vigilance','traqueur'],tenace:['balistique','endurci',''],presse:['fonceur','instinct',''],mains:['fonceur','','quartier'],pillard:['balistique','','quartier']};
/** Three perks, one of each colour, whatever the account held. m: what fills a hole. */
export function reprend(L,m=['leger','pillard','tenace']){L=Array.isArray(L)?L:[];if([0,1,2].every(r=>Object.hasOwn(ATOUTS,L[r]??'')&&ATOUTS[L[r]].r===r))return[L[0],L[1],L[2]];const o=['','',''],reste=[];for(const k0 of L){const k=SUITE[k0]??k0;if(!Object.hasOwn(ATOUTS,k??'')||o.includes(k))continue;const r=ATOUTS[k].r;if(o[r])reste.push(k);else o[r]=k}for(const k of reste)for(const r of[0,1,2])if(!o[r]&&PRES[k]?.[r]){o[r]=PRES[k][r];break}return o.map((k,r)=>k||m[r])}
'''
open(S+'v192/atouts/neuf/atouts.js','w',encoding='utf8').write(t);print(len(t))
