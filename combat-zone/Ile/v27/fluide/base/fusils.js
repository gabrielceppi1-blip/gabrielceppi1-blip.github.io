// Weapons seen by the player: models, attachments, gloved hands with real fingers, movements of the parts.
// Distances in metres from the origin of each model: [forward, up]. In three.js that is (0, up, -forward).
import * as T from 'three';
import {EN} from './atouts.js';
import {charge} from './explosif.js';
import {recharges,DOIGTS} from './recharges.js';
import {plus} from './forge.js';
import {tient,allonge,recolle,BOUT,loin} from './montures.js';
import {NEUVES,TOUT} from './armes_neuves.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),ease=t=>t*t*(3-2*t);
export const ARMS=[
 {n:'M4A1',m:'m4',mag:'m4_chargeur',stock:'m4_crosse',autour:['m4_levier'],grip:[-.066,-.096,.42],hand:['garde',.245,-.002,.026],well:[.078,-.14],muzzle:[.5097,0],port:[.055,.004],rail:[.040,.030],side:[.32,.0,.029],under:[.27,-.026],opt:'opt_point',cal:'556',size:30,wait:.078,auto:1,snd:'tir1',up:.0062,wob:.0036,wide:.011,zoom:26,load:2.1,mob:.62},
 {n:'AK-47',m:'akm',mag:'akm_chargeur',stock:'akm_crosse',bolt:'akm_culasse',grip:[-.053,-.090,.18],hand:['garde',.285,-.004,.036],well:[.125,-.14],muzzle:[.615,0],port:[.115,.022],rail:[.07,.0455],side:[.30,.0,.022],under:[.30,-.040],opt:'',iron:[.0605,-.10],cal:'762',size:30,wait:.1,auto:1,snd:'tir2',up:.0088,wob:.0055,wide:.014,zoom:24,load:2.4,mob:.55},
 {n:'M2010',m:'ksr',mag:'ksr_chargeur',bolt:'ksr_culasse',grip:[-.075,-.080,.34],hand:['garde',.27,-.028,.022],well:[.107,-.080],muzzle:[.746,0],port:[.10,.006],rail:[.10,.0232],side:[.36,-.014,.022],under:[.33,-.050],opt:'ksr_lunette',cal:'762',size:5,wait:1.35,hand2:1,snd:'tir5',up:.034,wob:.008,wide:.05,zoom:63,load:2.8,mob:.35},
 {n:'M9',m:'pistolet',slide:'pistolet_culasse',mag:'pistolet_chargeur',grip:[-.062,-.052,.26],hand:['appui',-.045,-.062,.03],well:[-.05,-.13],muzzle:[.119,.0125],port:[.03,.018],rail:[-.035,.0205],side:[.075,-.020,0],under:null,opt:'',iron:[.0238,-.36],cal:'9',size:15,wait:.13,snd:'tir0',up:.0085,wob:.004,wide:.013,zoom:14,load:1.6,mob:.95,small:1},
 {n:'Desert Eagle',m:'lourd',slide:'lourd_culasse',mag:'lourd_chargeur',grip:[-.066,-.058,.26],hand:['appui',-.050,-.066,.032],well:[-.045,-.13],muzzle:[.166,.004],port:[.03,.012],rail:[.05,.0165],side:[.085,-.030,0],under:null,opt:'',iron:[.0205,-.34],cal:'9',size:7,big:14,wait:.24,snd:'tir5',rate:1.35,up:.026,wob:.009,wide:.018,zoom:16,load:1.9,mob:.86,small:1,hand1:1},
 {n:'Magnum 357',m:'revolver',drum:'revolver_barillet',axis:.0128,autour:['revolver_potence'],grip:[-.060,-.044,.30],hand:['appui',-.043,-.052,.032],well:[.03,-.02],muzzle:[.1863,.0262],port:[.0,.02],rail:[.075,.0405],side:[.12,-.008,0],under:null,opt:'',iron:[.0475,-.34],cal:'9',size:6,six:1,wait:.42,snd:'tir5',rate:1.2,up:.030,wob:.010,wide:.016,zoom:18,load:2.6,mob:.84,small:1},
 {n:'Vector',m:'pm',mag:'pm_chargeur',stock:'pm_crosse',extra:'pm_poignee',iron3:'pm_mire',grip:[-.108,-.055,.30],hand:['poing',.166,-.078,.018],well:[.03,-.2],muzzle:[.246,.005],port:[.085,.004],rail:[.03,.0265],side:[.13,.0,.028],under:0,opt:'opt_holo',cal:'9',size:33,wait:.055,auto:1,snd:'tir1',rate:1.22,up:.0046,wob:.0042,wide:.016,zoom:20,load:1.9,mob:.85},
 {n:'M870',m:'pompe',pump:'pompe_garde',grip:[-.105,-.060,.22],hand:['garde',.375,-.030,.030],well:[.12,-.05],muzzle:[.6346,.0],port:[.12,.004],rail:[.09,.0160],side:[.53,-.028,.020],under:null,opt:'opt_point',cal:'12',size:7,wait:.92,shell:1,shot:9,snd:'tir5',rate:1.25,up:.030,wob:.009,wide:.034,spread:.030,zoom:14,load:.55,mob:.60},
 {n:'M249',m:'mg',mag:'mg_chargeur',autour:['mg_couvercle','mg_levier'],grip:[-.072,-.135,.36],hand:['garde',.265,-.040,.036],well:[.10,-.12],muzzle:[.656,0],port:[.08,-.010],rail:[.025,.0580],side:[.40,-.010,.030],under:[.30,-.078],opt:'opt_holo',cal:'556',size:100,wait:.072,auto:1,snd:'tir2',rate:1.12,up:.0056,wob:.0062,wide:.030,zoom:22,load:4.6,mob:.2,hipz:-.06,hipy:-.02},
 {n:'MP5',m:'kp',mag:'kp_chargeur',stock:'kp_crosse',autour:['kp_levier'],grip:[-.048,-.096,.40],hand:['garde',.180,-.004,.036],well:[.10,-.13],muzzle:[.319,0],port:[.045,.016],rail:[.042,.0395],side:[.16,.0,.027],under:0,opt:'opt_point',cal:'9',size:30,wait:.068,auto:1,snd:'tir1',rate:1.3,up:.0042,wob:.0036,wide:.014,zoom:20,load:1.75,mob:.92},
 {n:'UMP45',m:'ur',mag:'ur_chargeur',stock:'ur_crosse',grip:[-.050,-.092,.34],hand:['garde',.20,-.006,.030],well:[.12,-.165],muzzle:[.3068,0],port:[.07,.006],rail:[.02,.051],side:[.19,.0,.030],under:[.21,-.041],opt:'opt_holo',cal:'9',size:25,wait:.098,auto:1,snd:'tir2',rate:1.25,up:.0066,wob:.0044,wide:.013,zoom:21,load:1.95,mob:.82},
 {n:'L96A1',m:'bl',mag:'bl_chargeur',bolt:'bl_culasse',grip:[-.066,-.082,.36],hand:['garde',.27,-.018,.030],well:[.090,-.090],muzzle:[.8056,0],port:[.085,.006],rail:[.09,.0150],side:[.34,-.020,.022],under:[.32,-.050],opt:'bl_lunette',cal:'762',size:7,wait:1.02,hand2:1,snd:'tir5',rate:1.12,up:.028,wob:.0072,wide:.045,zoom:60,load:2.4,mob:.46},
 {n:'SCAR-L',m:'sl',mag:'sl_chargeur',stock:'sl_crosse',grip:[-.048,-.095,.42],hand:['garde',.27,-.002,.035],well:[.104,-.122],muzzle:[.5865,0],port:[.05,.010],rail:[.04,.0443],side:[.30,.0,.030],under:[.30,-.037],opt:'opt_point',cal:'556',size:30,wait:.094,auto:1,snd:'tir2',rate:.96,up:.0074,wob:.0042,wide:.0125,zoom:27,load:2.2,mob:.58},
 {n:'AUG A3',m:'ax',mag:'ax_chargeur',autour:['ax_levier'],grip:[-.066,-.080,.24],hand:['poing',.182,-.098,.016],well:[-.185,-.150],muzzle:[.3376,0],port:[-.17,.012],rail:[.03,.0495],side:[.215,-.016,.016],under:0,opt:'opt_holo',cal:'556',size:30,wait:.082,auto:1,snd:'tir1',rate:.94,up:.0056,wob:.0034,wide:.0125,zoom:28,load:2.45,mob:.68},
 {n:'M1014',m:'sa',autour:['sa_levier'],grip:[-.058,-.092,.34],hand:['garde',.270,-.024,.024],well:[.10,-.05],muzzle:[.6155,0],port:[.10,.004],rail:[.105,.0222],side:[.44,-.030,.020],under:null,opt:'opt_point',cal:'12',size:8,wait:.30,shell:1,shot:8,snd:'tir5',rate:1.4,up:.024,wob:.0085,wide:.040,spread:.036,zoom:14,load:.50,mob:.58},
 // Against the dead only: six barrels that must first gather speed.
 {n:'Minigun',m:'mini',barrels:'mini_canons',spin:1,grip:[-.166,.093,.10],hand:['garde',.085,.118,.018],well:[.02,-.10],muzzle:[.655,0],port:[.05,-.02],rail:[.0,.11],side:[.2,.0,.05],under:null,opt:'',iron:[.16,-.1],cal:'762',size:400,wait:.036,auto:1,snd:'tir2',rate:1.35,up:.0026,wob:.0040,wide:.030,zoom:4,load:5.2,mob:.12,hipz:-.22,hipy:-.02},
 // Against the dead only, from the grenade stand: what they fire flies and blows up (explosif.js).
 {n:'MGL',m:'lance6',drum:'lance6_barillet',axis:-.0468,obus:'g',six:1,shell:1,gros:1,hipy:-.032,hipz:-.07,grip:[-.040,-.100,.62],hand:['poing',.338,-.108,.018],well:[.10,-.06],muzzle:[.4447,0],port:[.05,0],rail:[.13,.0695],side:[.30,0,.03],under:null,opt:'opt_point',cal:'40',size:6,wait:.40,snd:'tir5',up:.026,wob:.008,wide:.010,zoom:14,load:.66,mob:.5,dit:'Lance-grenades à barillet. Six coups en cloche, rechargés un par un. Contre les zombies seulement.'},
 {n:'RPG',m:'rk',mag:'rk_fusee',obus:'r',six:1,hipy:-.010,grip:[-.036,-.124,.10],hand:['garde',.115,0,.024],well:[.30,-.04],muzzle:[.1915,0],port:[0,0],rail:[0,.045],side:[.1,0,.03],under:null,opt:'',iron:[.072,-.10],oeil:.031,cal:'85',size:1,wait:.9,snd:'tir5',up:.045,wob:.012,wide:.008,zoom:16,load:3.0,mob:.32,dit:'Lance-roquettes à un coup. Il vide une rue et fait plier un mastodonte. Ne tire jamais à tes pieds.'},...NEUVES.map(q=>q.arme)];
const LIST=ARMS;
/** Bigger magazines, against the dead. */
export const BOOST={size:1};
/** Fresh weapons, for a display that must not touch those of the player. */
const RAW=ARMS.map(a=>({...a}));/** Between the two pistols, in metres. */
const GAP=.27;export const gap=GAP;
export const spare=()=>RAW.map(a=>({...a}));
/** Every piece of a weapon as it lies on the ground or hangs on a soldier: [asset, x, y, z]. */
export const pieces=a=>loin([[a.m],...(a.autour??[]).map(k=>[k]),...['mag','slide','bolt','pump','stock','extra','iron3','barrels'].filter(k=>a[k]&&!(k==='iron3'&&a.opt)).map(k=>[a[k]]),...a.drum?[[a.drum,0,a.axis,0]]:[],...a.opt?/_lunette$/.test(a.opt)?[[a.opt]]:(q=>q?[[a.opt,0,q.y,-q.x],...q.m?[[q.m]]:[]]:[[a.opt,0,a.rail[1],-a.rail[0]]])(tient(a,'o',PARTS[a.opt]?.vu||a.opt)):[]]);
/** What a weapon found on the island already carries, from its rarity. */
export function found(a,lv,mine={}){const s={optique:mine.optique??a.opt};const put=(k,v)=>{if(fits(a,v))s[k]=v};if(lv>=1){put('dessous','poignee');put('chargeur','rapide')}if(lv>=2){put('museau',a.cal==='9'?'silencieux':'compensateur');put('chargeur','grand');put('laser','laser');if(!s.optique)put('optique','opt_point')}return s}
/** What can be fitted. e: effects, multiplied (or added for size and zoom). lv: level of the weapon needed. */
export const PLACES=[['museau','Museau'],['canon','Canon'],['optique','Optique'],['laser','Laser'],['dessous','Sous le canon'],['chargeur','Chargeur'],['balles','Munitions'],['detente','Poignée arrière'],['crosse','Crosse']];
export const PARTS={
 silencieux:{t:'Silencieux',p:'museau',lv:2,d:'Tir étouffé, presque pas de flamme. Les ennemis t’entendent beaucoup moins.',e:{quiet:1,range:.9,up:.92,mob:.95}},
 compensateur:{t:'Compensateur',p:'museau',lv:4,d:'Retient l’arme pendant les rafales.',e:{up:.72,wob:.85}},
 frein:{t:'Frein de bouche',p:'museau',lv:6,vu:'compensateur',d:'L’arme ne monte presque plus. Elle est un peu moins précise sans viser.',e:{up:.62,wide:1.12}},
 silencieux_lourd:{t:'Silencieux lourd',p:'museau',lv:9,vu:'silencieux',d:'Discret sans perdre de portée, mais long et lourd.',e:{quiet:1,range:1.06,up:.88,mob:.86}},
 cache_flamme:{t:'Cache-flamme',p:'museau',lv:3,vu:'compensateur',d:'Ton tir se voit moins et part plus droit, mais l’arme remonte un peu plus.',e:{wide:.88,range:1.06,up:1.06}},
 etrangleur:{t:'Étrangleur',p:'museau',lv:3,vu:'compensateur',d:'Les plombs restent groupés : tu tues de plus loin. L’arme est moins vive.',e:{spread:.66,range:1.22,mob:.93}},
 canon_long:{t:'Canon long',p:'canon',lv:2,d:'Tes balles gardent leur force bien plus loin. L’arme est plus lente à lever.',e:{range:1.3,up:.93,mob:.88}},
 canon_court:{t:'Canon court',p:'canon',lv:3,d:'Arme vive et maniable de près. Elle perd de la portée.',e:{range:.8,up:1.08,mob:1.18,wide:.86}},
 canon_lourd:{t:'Canon lourd',p:'canon',lv:7,d:'Épais et stable : parfait pour les longues rafales.',e:{range:1.14,up:.82,wob:.74,mob:.84}},
 opt_point:{t:'Point rouge',p:'optique',lv:1,d:'Vitre ouverte et point rouge. Ton arme se lève vite, elle grossit peu.',e:{zoom:0,mob:1.03,wide:1.03}},
 opt_holo:{t:'Holographique',p:'optique',lv:3,d:'Grand cercle lumineux, très lisible en mouvement. Un peu plus lourd.',e:{zoom:3,wob:.95,mob:.97}},
 opt_mini:{t:'Mini point rouge',p:'optique',lv:2,vu:'opt_point',d:'Minuscule et léger : l’arme se lève plus vite, mais elle secoue un peu plus.',e:{zoom:-3,mob:1.09,up:1.05}},
 opt_x2:{t:'Holo ×2',p:'optique',lv:4,vu:'opt_holo',d:'Le cercle lumineux qui grossit deux fois. Bon partout, un peu lourd.',e:{zoom:11,range:1.05,wob:.93,mob:.93}},
 opt_x3:{t:'Lunette ×3',p:'optique',lv:4,vu:'opt_x4',d:'Compacte, idéale à moyenne distance.',e:{zoom:14,range:1.06,up:.96,mob:.93,wide:1.03},scope:3},
 opt_x4:{t:'Lunette ×4',p:'optique',lv:5,d:'Pour les collines et les toits. Plus lente à lever.',e:{zoom:20,range:1.10,up:.95,mob:.88,wide:1.08},scope:4},
 opt_x6:{t:'Lunette ×6',p:'optique',lv:7,d:'Très longue distance. Lourde, et mauvaise de près.',e:{zoom:32,range:1.18,up:.92,wide:1.18,mob:.80},scope:6},
 ksr_lunette:{t:'Lunette ×8',p:'optique',lv:1,d:'La grande lunette du fusil de précision.',e:{zoom:0},scope:8,only:['M2010']},
 bl_lunette:{t:'Lunette ×7',p:'optique',lv:1,d:'La lunette d’origine, large et lumineuse.',e:{zoom:0},scope:8,only:['L96A1']},
 laser:{t:'Laser',p:'laser',lv:3,d:'Bien plus précis sans viser. Attention, on voit le point rouge.',e:{wide:.62,mob:.97}},
 laser_tactique:{t:'Laser tactique',p:'laser',lv:6,vu:'lampe',d:'Tu vises et tu dégaines plus vite, et tu tires mieux sans viser. Il pousse l’arme sur le côté.',e:{wide:.78,mob:1.10,wob:1.08}},
 poignee:{t:'Poignée verticale',p:'dessous',lv:2,d:'Mieux tenue, mieux contrôlée.',e:{up:.86,wob:.72,mob:.97}},
 poignee_angle:{t:'Poignée inclinée',p:'dessous',lv:4,vu:'mt_angle',d:'Tu vises et tu sors ton arme plus vite.',e:{mob:1.13,up:.95}},
 poignee_courte:{t:'Poignée courte',p:'dessous',lv:6,vu:'poignee',d:'Légère : tu restes précis en tirant sans viser et l’arme reste vive.',e:{wide:.86,mob:1.05,up:.95}},
 bipied:{t:'Bipied',p:'dessous',lv:8,vu:'mt_bipied',d:'L’arme est posée, solide comme un roc. Lourd à transporter.',e:{up:.66,wob:.55,mob:.82}},
 petit:{t:'Chargeur léger',p:'chargeur',lv:2,vu:'',d:'Moins de balles, mais une arme plus vive et une recharge plus courte.',e:{size:.67,load:.86,mob:1.13}},
 grand:{t:'Grande capacité',p:'chargeur',lv:6,d:'Beaucoup plus de balles, mais recharge et visée plus lentes.',e:{size:1.5,load:1.18,mob:.90}},
 double_tambour:{t:'Double tambour',p:'chargeur',lv:10,vu:'grand',d:'Deux fois plus de balles. Très lourd et très long à changer.',e:{size:2,load:1.42,mob:.80}},
 sans_crosse:{t:'Sans crosse',p:'crosse',lv:3,d:'Bien plus rapide à sortir et à viser. L’arme bouge beaucoup plus.',e:{up:1.38,wob:1.45,mob:1.22}},
 crosse_lourde:{t:'Crosse lestée',p:'crosse',lv:6,vu:'',d:'L’arme ne bouge presque plus, mais elle est lourde.',e:{up:.84,wob:.70,mob:.86}},
 crosse_legere:{t:'Crosse évidée',p:'crosse',lv:2,d:'Tu vises plus vite. L’arme secoue un peu plus.',e:{mob:1.13,up:1.09}},
 akimbo:{t:'Akimbo',p:'crosse',lv:5,vu:'',d:'Une arme dans chaque main : deux fois plus de balles et de tirs. Impossible de viser, moins précis, recharge longue.',e:{size:2,load:1.35,wide:1.9,range:.82,mob:.94}},
 adhesif:{t:'Grip en caoutchouc',p:'detente',lv:2,vu:'',d:'La main ne glisse plus : l’arme monte moins, mais elle se lève moins vite.',e:{up:.90,wob:.92,mob:.96}},
 bande:{t:'Bande adhésive',p:'detente',lv:3,vu:'',d:'Tu vises plus vite. L’arme bouge un peu plus.',e:{mob:1.08,wob:1.08}},
 detente_legere:{t:'Détente légère',p:'detente',lv:5,vu:'',d:'L’arme tire plus vite, mais elle est plus difficile à tenir.',e:{wait:.91,up:1.08,wob:1.06}},
 detente_lourde:{t:'Détente lourde',p:'detente',lv:7,vu:'',d:'Chaque balle frappe plus fort, à un rythme plus lent.',e:{wait:1.12,flesh:1.12,pierce:1.12}},
 rapide:{t:'Recharge rapide',p:'chargeur',lv:4,d:'Chargeur avec tirette : recharge un tiers plus vite.',e:{load:.68}},
 perforantes:{t:'Perforantes',p:'balles',lv:7,d:'Traversent les plaques et blessent les véhicules.',e:{pierce:1.35,up:1.06}},
 expansives:{t:'Expansives',p:'balles',lv:5,d:'Plus de dégâts sur la chair, moins sur les plaques.',e:{flesh:1.18,pierce:.8}},
 haute_vitesse:{t:'Haute vitesse',p:'balles',lv:4,d:'Balles plus rapides : elles frappent plus fort de loin.',e:{range:1.24,up:1.07}},
 subsoniques:{t:'Subsoniques',p:'balles',lv:6,d:'Un tir étouffé, même sans silencieux. Moins de portée.',e:{quiet:1,range:.78,up:.9}},
 lourdes:{t:'Balles lourdes',p:'balles',lv:8,d:'Elles frappent plus fort partout, mais secouent l’arme et portent moins loin.',e:{flesh:1.10,pierce:1.10,up:1.14,range:.9}},
 ...TOUT('pieces'),
 tracantes:{t:'Traçantes',p:'balles',lv:2,d:'Tu vois chaque balle partir : facile de corriger ton tir. Les ennemis aussi te voient.',e:{trace:1,wob:.95}}};
const OPT={opt_point:{z:.0445,at:.036,eye:.15,r:.016},opt_holo:{z:.0465,at:-.012,eye:.13,r:.017,holo:1},opt_x4:{z:.054,at:-.08,eye:.06},opt_x3:{z:.054*.86,at:-.08*.86,eye:.06},opt_mini:{z:.0445*.74,at:.036*.74,eye:.15,r:.016*.74},opt_x2:{z:.0465,at:-.012,eye:.12,r:.017,holo:1},opt_x6:{z:.0445,at:-.139,eye:.06},ksr_lunette:{z:.0090,at:-.0826,eye:.06},bl_lunette:{z:.0170,at:-.1205,eye:.06},...TOUT('optiques')};
/** Bare barrel in front of each weapon, in metres: what can be made longer or shorter. Measured on the models. */
const TUBE={};export const tube=a=>TUBE[a.n]??1;
/** Submachine guns and shotguns only take the small sights. */
const COURTES=/^(Vector|MP5|UMP45|MP9|Scorpion EVO|M870|M1014|KS7|SPAS-12|Saiga-12|Thompson)$/;
export const fits=(a,k)=>{const d=PARTS[k];if((d.scope||k==='opt_x2')&&COURTES.test(a.n))return false;if(d.only)return d.only.includes(a.n);if(a.spin||a.obus||a.calme&&(d.p==='museau'||d.p==='canon'))return false;if(k==='akimbo')return!!a.small;if(d.p==='detente')return!(k==='detente_legere'||k==='detente_lourde')||!a.hand2&&!a.pump;if(k==='etrangleur')return!!a.shot;if(k==='cache_flamme')return!a.six&&!a.small&&!a.shot;if(k==='double_tambour')return!!a.auto&&(a.base?.size??a.size)<70;if(k==='crosse_lourde'||k==='crosse_legere')return!a.small;if(d.p==='dessous')return!!a.under;if(d.p==='canon')return!a.small&&!a.six&&tube(a)>0;if((k==='silencieux_lourd'||k==='frein')&&(a.six||a.small))return false;if(k==='petit')return!a.six&&!a.shell;if(k==='bipied')return!!a.under&&(a.auto||a.hand2);if(d.p==='crosse')return!!a.stock;if(a.six&&(k==='grand'||k==='silencieux'||k==='compensateur'))return false;if(k==='rapide'||k==='grand')return!a.shell||k==='grand';if(a.small&&(k==='opt_x4'||k==='opt_x6'||k==='opt_holo'||k==='opt_x2'||k==='opt_x3'))return false;return true};
// ---------- Hands ----------
// Fingers: bend of each joint in degrees, index first. Thumb: turns of its first bone, then bends.
const D=Math.PI/180,CURL={...DOIGTS,
 tir:{f:[[1,10,6],[40,82,50],[42,84,50],[44,84,50]],p:[-10,38,-8,18,14]},
 tire:{f:[[14,58,40],[40,82,50],[42,84,50],[44,84,50]],p:[-10,38,-8,18,14]},
 gros:{f:[[14,40,26],[24,62,46],[26,64,46],[28,64,46]],p:[-14,30,-4,14,10]},
 poing:{f:[[38,80,48],[40,82,50],[42,84,50],[44,84,50]],p:[-8,40,-10,20,16]},
 garde:{f:[[30,52,34],[32,56,36],[33,58,36],[34,58,34]],p:[-28,16,10,14,10]},
 charg:{f:[[30,55,30],[32,58,30],[34,58,30],[36,58,30]],p:[-6,26,-6,12,8]},
 ouvert:{f:[[14,22,14],[12,20,12],[14,22,12],[18,24,14]],p:[-4,6,0,6,4]},
 appui:{f:[[34,66,40],[36,68,40],[38,68,40],[40,68,40]],p:[-14,34,-2,8,6]}};
function curls(name){const c=CURL[name],q=[],e=new T.Euler;for(const f of c.f)for(const a of f)q.push(new T.Quaternion().setFromEuler(e.set(0,-a*D,0)));const[a,b,z,m,n]=c.p;q.push(new T.Quaternion().setFromEuler(e.set(a*D,b*D,z*D)),new T.Quaternion().setFromEuler(e.set(0,-m*D*.4,-m*D*.6)),new T.Quaternion().setFromEuler(e.set(0,-n*D*.4,-n*D*.6)));return q}
const mirror=q=>new T.Quaternion(q.x,-q.y,-q.z,q.w);
export function gloves(info,raw,material){const n=info.n,S=16,mk=side=>{const p=new Float32Array(n*3),q=new Float32Array(n*3),u=new Float32Array(n*2),b=new Uint8Array(n*4),w=new Float32Array(n*4),x=new Uint16Array(info.i),m=side<0?1:-1;
  for(let i=0;i<n;i++){const o=i*S;for(let k=0;k<3;k++){const s=k?1:m;p[i*3+k]=raw[o+k]*s;q[i*3+k]=raw[o+3+k]*s}u[i*2]=raw[o+6];u[i*2+1]=raw[o+7];for(let k=0;k<4;k++){b[i*4+k]=raw[o+8+k];w[i*4+k]=raw[o+12+k]}}
  for(let i=0;i<info.i;i+=3){x[i]=raw[n*S+i];x[i+1]=raw[n*S+i+(m>0?1:2)];x[i+2]=raw[n*S+i+(m>0?2:1)]}
  const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(q,3));g.setAttribute('uv',new T.BufferAttribute(u,2));g.setAttribute('skinIndex',new T.BufferAttribute(b,4));g.setAttribute('skinWeight',new T.BufferAttribute(w,4));g.setIndex(new T.BufferAttribute(x,1));
  const bones=info.os.map(([h,par])=>{const o=new T.Bone,a=par<0?[0,0,0]:info.os[par][0];o.position.set((h[0]-a[0])*m,h[1]-a[1],h[2]-a[2]);return o});info.os.forEach(([,par],i)=>{if(par>=0)bones[par].add(bones[i])});
  const o=new T.SkinnedMesh(g,material);o.add(bones[0]);o.updateMatrixWorld(true);o.bind(new T.Skeleton(bones));o.frustumCulled=false;const C={};for(const k in CURL)C[k]=curls(k).map(r=>m>0?r:mirror(r));return{o,bones,side,C}};return{'1':mk(1),'-1':mk(-1)}}
const b1=V(),b2=V(),b3=V(),e1=V(),m1=new T.Matrix4,m2=new T.Matrix4,qa=new T.Quaternion;
/** A grip: point p in the palm, fingers towards f, palm turned to n, off: how far the palm stays from p, c: fingers. */
function grab(side,p,f,n,off,c){const F=b1.copy(f).normalize(),P=b2.copy(n).addScaledVector(F,-n.dot(F)).normalize(),t=side>0?b3.crossVectors(F,P):b3.crossVectors(P,F);m1.makeBasis(e1.copy(F).negate(),t,P);
  // Rest: fingers -z, thumb +y, palm +x (left) or -x (right).
  m2.makeBasis(V(0,0,1),V(0,1,0),V(side>0?-1:1,0,0)).transpose();const q=new T.Quaternion().setFromRotationMatrix(m1.multiply(m2));return{w:p.clone().addScaledVector(F,-.093).addScaledVector(P,-off),q,c}}
const mix=(a,b,k,o)=>{o.w.copy(a.w).lerp(b.w,k);o.q.copy(a.q).slerp(b.q,k);o.a=a.c;o.b=b.c;o.k=k;return o};
export function arsenal({single,gants,material,group,reticle=true,arms:ARMS=LIST}){const own=ARMS===LIST;
const G=gants?gloves(gants.info,gants.raw,material):null;if(G)for(const k in G)group.add(G[k].o);const RC=recharges({group,single,grab,own:own&&!!G});
const at=(o,p,z=0)=>{o.position.set(0,p[1],-p[0]);return o},parts={};
const ring=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{h:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float h;void main(){float r=length(u),w=fwidth(r)*1.2,d=1.-smoothstep(.035,.035+w,r),c=h*(1.-smoothstep(.022,.022+w,abs(r-.52))),t=h*(1.-smoothstep(.02,.02+w,min(abs(u.x),abs(u.y))))*step(.52,r)*step(r,.68);float k=max(d,max(c,t));gl_FragColor=vec4(vec3(7.,.42,.16)*k,k);}'});
const glass=new T.MeshBasicMaterial({color:0x7fb0c8,transparent:true,opacity:.055,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending});
const beamM=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){float a=1.-abs(u.x*2.-1.);gl_FragColor=vec4(vec3(2.6,.10,.05)*a*a*(1.-u.y)*.30,1.);}'});
for(const a of ARMS){a.base={size:a.size,up:a.up,wob:a.wob,wide:a.wide,zoom:a.zoom,load:a.load,mob:a.mob,wait:a.wait,spread:a.spread??0};a.o=new T.Group;a.core=single(a.m);a.o.add(a.core);RC.coupe(a);if(a.extra)a.o.add(single(a.extra));a.fit={};
  for(const[k,f]of[['mag','mo'],['slide','so'],['bolt','bo'],['pump','po'],['drum','dr'],['stock','st'],['barrels','ro']])if(a[k]){a[f]=single(a[k]);if(a.obus&&k==='mag')a[f].userData.acc=1;a.o.add(a[f])}
  a.opts={};a.kind='';recolle(a);bore(a);a.o.visible=false;group.add(a.o);a.set={optique:a.opt}}
/** The barrel itself: the bare tube before the muzzle is stretched, shortened or thickened. The model stays one piece. */
function read(a){a.core.updateMatrixWorld(true);const I=new T.Matrix4().copy(a.core.matrixWorld).invert(),L=[];a.core.traverse(m=>{if(m.isMesh)L.push({m,g:m.geometry,M:new T.Matrix4().multiplyMatrices(I,m.matrixWorld)})});return L};
function bore(a){if(a.small||a.six){TUBE[a.n]=0;return}const L=a.raw=read(a),p=V(),w=new Float32Array(80),[f0,y0]=a.muzzle;for(const{g,M}of L){const q=g.attributes.position;for(let i=0;i<q.count;i++){p.fromBufferAttribute(q,i).applyMatrix4(M);const k=Math.floor((f0+p.z)*100);if(k<0||k>79)continue;const e=Math.max(Math.abs(p.x),y0-p.y);w[k]=Math.max(w[k],e)}}
  let k=5;while(k<40&&w[k]<.0215)k++;const l=(k-.5)/100;a.tube=l>=.075?l:0;TUBE[a.n]=a.tube}
var shapes={};
function forge(a,kind){if(!a.raw)return 0;const[f0,y0]=a.muzzle,l=a.tube,s=-(f0-l),e=-(f0-.045),k=kind==='canon_long'?1+Math.min(.13,l*.7+.03)/(l-.045):kind==='canon_court'?Math.max(.12,1-.12/(l-.045)):1,add=(e-s)*(k-1),fat=kind==='canon_lourd'?1.42:1;
  for(const{m,g,M}of a.raw){if(!kind){m.geometry=g;continue}const id=a.m+kind+g.id;if(!shapes[id]){const q=g.attributes.position,n=new Float32Array(q.count*3),p=V(),B=new T.Matrix4().copy(M).invert(),h=g.clone();for(let i=0;i<q.count;i++){p.fromBufferAttribute(q,i).applyMatrix4(M);const z=p.z;if(z<s){if(fat>1&&z>e){const r=Math.hypot(p.x,p.y-y0);if(r<.022){const u=1+(fat-1)*Math.min(1,(s-z)*60,(z-e)*60);p.x*=u;p.y=y0+(p.y-y0)*u}}p.z=z>e?s+(z-s)*k:z+add}p.applyMatrix4(B).toArray(n,i*3)}h.setAttribute('position',new T.BufferAttribute(n,3));h.computeBoundingSphere();h.computeBoundingBox();shapes[id]=h}m.geometry=shapes[id]}return-add}
/** Mounts a choice {museau, optique, …} on a weapon and works out what it changes. */
function fitOut(a,set={}){a.set={optique:a.opt,...set};for(const k in a.set)if(a.set[k]&&(!PARTS[a.set[k]]||!fits(a,a.set[k])||PARTS[a.set[k]].p!==k))a.set[k]=k==='optique'?a.opt:'';
  const e={quiet:a.calme??0,range:1,pierce:1,flesh:1,trace:0};Object.assign(a,a.base,e);let zoom=0;
  for(const k in a.set){const d=PARTS[a.set[k]];if(!d)continue;for(const s in d.e){const v=d.e[s];if(s==='zoom')zoom=v;else if(s==='quiet'||s==='trace')a[s]=v;else a[s]*=v}}a.two=a.set.crosse==='akimbo';
  a.size=a.set.chargeur==='grand'&&a.big?a.big*(a.two?2:1):Math.round(a.size);if(own){a.size=Math.round(a.size*BOOST.size);plus(a)}if(a.st)a.st.visible=a.set.crosse!=='sans_crosse';if(a.dr)a.dr.position.set(0,a.axis,0);/* a sniper rifle's own zoom is the one of its own scope: with another sight one starts again from an ordinary rifle (the two added together went below zero: everything was upside down) */if(a.set.optique!==a.opt)a.zoom=(a.base.zoom>45?26:a.zoom)+zoom;a.zoom=Math.min(a.zoom,66);if(a.set.optique&&a.set.optique===a.opt){const d=PARTS[a.opt].e;for(const s in d)if(s!=='zoom')a[s]/=d[s]}a.max=a.size;{const k=a.set.canon||'';if(k!==a.kind){a.longer=forge(a,k);a.kind=k}}const MZ=[a.muzzle[0]+(a.kind?a.longer:0),a.muzzle[1]];if(own){if(EN.mains)a.load*=.75;if(EN.dexterite)a.wide*=.65}
  for(const k in a.fit)a.fit[k].visible=false;const show=(k,p,s=1)=>{let o=a.fit[k];if(!o){o=a.fit[k]=single(/^laser/.test(k)?'lampe':PARTS[k]?.vu||k);o.userData.acc=1;(a.so&&(PARTS[k]?.p==='optique'||/^mt_.*_o$/.test(k))?a.so:a.o).add(o);group.userData.fresh?.(o)}o.visible=true;at(o,p).scale.setScalar(s);return o},cale=(c,k,s)=>{const q=tient(a,c,k,s);if(q?.m)show(q.m,[0,0]);return q};
  const mu=a.set.museau;a.tip=[...MZ];if(mu){const k=/^silencieux/.test(mu),s=(mu==='silencieux_lourd'?1.22:mu==='frein'?1.12:mu==='cache_flamme'?.86:mu==='etrangleur'?1.1:1)*(k?(a.small?.72:a.scope0?1:.92):a.small?.8:a.cal==='12'?1.3:1.05),B_=BOUT[a.n],y=(B_?B_[0]+(a.kind?a.longer:0):MZ[0])-(k?.012:.03);show(mu,[y,B_?B_[1]:MZ[1]],s).position.x=B_?B_[2]:0;a.tip[0]=y+(k?.189:.06)*s}
  const op=a.set.optique,O=OPT[op];a.scope=PARTS[op]?.scope??0;a.dot=null;if(a.iron3){(a.irons??=a.o.children[a.o.children.length]??single(a.iron3));if(!a.irons.parent)a.o.add(a.irons);a.irons.visible=!op}
  if(op){const s=(a.small?.62:1)*(op==='opt_mini'?.74:op==='opt_x3'?.86:1),lu=/_lunette$/.test(op),q_=lu?null:cale('o',PARTS[op].vu||op,s),h=q_?q_.y:a.rail[1];show(op,lu?[0,0]:[q_?q_.x:a.rail[0],h],s);if(op==='opt_x6')show('mt_semelle',[q_?q_.x:a.rail[0],h],s);const y0=lu?.034:h,x0=lu?.04:q_?q_.x:a.rail[0];const q=op==='opt_mini'?s/.74:op==='opt_x3'?s/.86:s;a.sight=y0+O.z*q;a.eye=-(O.eye+(a.small?.16:0))-(-(x0+O.at*q));a.dot=O.r?{p:[x0+O.at*q,a.sight],r:O.r*q,holo:O.holo??0}:null}
  else{a.sight=a.iron?.[0]??a.rail[1]+.035;a.eye=a.iron?.[1]??-.12}
  if(a.fit.laser)a.fit.laser.visible=false;if(a.set.laser){const s=a.small?1:.86,q=cale('l','lampe',s);show('laser',q?[q.x,q.y]:a.small?[a.side[0],a.side[1]]:[a.side[0],a.side[1]+.004],s).position.x=q?q.z:a.side[2]?a.side[2]+.008:0}if(a.fit.laser)a.fit.laser.rotation.z=a.side[2]?Math.PI/2:0;
  const sd=a.set.dessous,U_=sd&&cale(sd==='bipied'?'b':'d',PARTS[sd].vu||sd,sd==='poignee_courte'?.72:1),U=U_?[U_.x,U_.y]:a.under;if(sd)show(sd,U,sd==='poignee_courte'?.72:1);if(a.mo){const d=a.set.chargeur==='double_tambour',g=d||a.set.chargeur==='grand';a.mo.scale.set(d?1.9:1,g?1.34:a.set.chargeur==='petit'?.80:1,1);a.mo.userData.y=0;if(!own||a.n==='M249'){const b=RC.FICHE?.[a.n]?.bas;if(b!==undefined)allonge(a.mo,b,a.mo.scale.x,a.mo.scale.y)}}
  // Where the hands go.
  const[gx,gy,gt]=a.grip,F=V(0,-Math.sin(gt*.75),-Math.cos(gt*.75));if(a.small)F.set(-.10,.26,-.96).normalize();a.right=grab(1,V(0,gy+(a.small?-.016:.012),-gx-(a.small?.0:.006)),F,V(-1,0,0),a.gros?.035:.030,a.gros?'gros':'tir');a.rightPull={...a.right,c:a.gros?'gros':'tire'};
  const L=a.set.dessous==='poignee'?['poing',U[0],U[1]-.055,.018]:a.set.dessous==='poignee_courte'?['poing',U[0],U[1]-.038,.018]:a.set.dessous==='poignee_angle'?['garde',U[0]-.006,U[1]-.030,.012]:a.hand,[how,lx0,ly,lr]=L,lp=how==='garde'&&L===a.hand&&a.side[2]&&a.set.laser?a.fit.laser.position:null,lx=lp&&Math.abs(-lp.z-lx0)<.074?lx0+(-lp.z>lx0?Math.max(-.034,-lp.z-.074-lx0):Math.min(.034,-lp.z+.074-lx0)):lx0;
  a.left=how==='garde'?grab(-1,V(0,ly-lr,-lx),V(.80,.10,-.60),V(.02,1,.10),.013,'garde'):how==='poing'?grab(-1,V(0,ly,-lx+.008),V(.05,-.05,-1),V(1,0,.05),lr+.014,'poing'):grab(-1,V(.0,ly-.026,-lx-.006),V(.24,.16,-.95),V(1,0,.22),.040,'appui');
  a.atMag=grab(-1,V(a.dr?-.045:0,a.well[1]-(a.small?0:.02),-a.well[0]),V(.05,.10,-1),V(1,.05,.05),a.cal==='556'&&a.size>=100?.05:.030,'charg');a.away={w:a.atMag.w.clone().add(V(-.10,-.34,.16)),q:a.atMag.q,c:'charg'};
  const bx=a.slide?[-.045,.022]:a.n==='AK-47'?[.13,.10]:[-.02,.03];a.atBolt=grab(-1,V(-.012,bx[1]+.012,-bx[0]),V(.55,-.25,-.75),V(.45,-.85,0),.028,'charg');
  a.hip=[a.small?.105:.125,-.150-a.grip[1]*(a.small?.35:.62)+(a.hipy??(a.small?.035:0))-(a.rail[1]-.03)*.6,(a.small?-.365:-.275)+a.grip[0]*.72+(a.hipz??0)];if(a.two){a.hip[0]=GAP/2;a.hip[2]+=.02;a.dot=null}pair(a,gx,gy,F);RC.poigne(a);return a}
// ---------- One in each hand ----------
/** The second one: a copy of all the pieces of the first, that follows their movements. */
function pair(a,gx,gy,F){if(a.twin){a.o.remove(a.twin);a.twin=null}if(!a.two)return;const g=a.twin=new T.Group,L=a.o.children.slice();a.pairs=L.map(o=>{const c=RC.jumeau(o);g.add(c);return[o,c]});a.o.add(g);if(own)g.position.x=-GAP;else{g.position.set(-.05,.052,-.055);g.rotation.x=.10}
  group.userData.fresh?.(g);a.left=grab(-1,V(-GAP,gy-.016,-gx),V(-F.x,F.y,F.z),V(1,0,0),.030,'tir');a.leftPull={...a.left,c:'tire'}}
const now={1:{w:V(),q:new T.Quaternion},[-1]:{w:V(),q:new T.Quaternion}},ELBOW={1:V(.19,-.36,.34),[-1]:V(-.24,-.36,.26)},LOW={1:V(.13,-.50,.22),[-1]:V(-.20,-.48,.18)};let low=false;const SIDE={1:V(.52,-.20,.12),[-1]:V(-.55,-.16,.06)};let apart=false;
const inv=new T.Quaternion,dir=V(),out=V(),z0=V(0,0,1);
/** Puts a hand in its place: fingers, wrist, and a forearm that goes down to the elbow. */
function pose(side){const h=G[side],s=now[side],B=h.bones;h.o.position.copy(s.w);h.o.quaternion.copy(s.q);const A=h.C[s.a],C=h.C[s.b];for(let i=0;i<15;i++)B[i+3].quaternion.copy(A[i]).slerp(C[i],s.k);
  RC.coude(dir.copy((apart?SIDE:low?LOW:ELBOW)[side]),side);group.updateMatrix();out.copy(s.w);dir.sub(out).normalize();inv.copy(s.q).invert();dir.applyQuaternion(inv);b1.fromArray([B[2-1].position.x,B[1].position.y,B[1].position.z]).normalize();B[0].quaternion.identity();
  // The wrist takes the bend: the bone of the forearm hangs from the hand.
  B[1].position.copy(h.arm??=B[1].position.clone());qa.setFromUnitVectors(b1.copy(h.arm).normalize(),dir);B[1].position.applyQuaternion(qa);B[1].quaternion.copy(qa);h.bend=qa}
const KEYS=[[0,'left'],[.17,'atMag'],[.24,'atMag'],[.40,'away'],[.50,'away'],[.66,'atMag'],[.74,'atMag'],[.83,'atBolt'],[.90,'atBolt',1],[1,'left']],SHELL=[[0,'left'],[.35,'away'],[.75,'atMag'],[.85,'atMag'],[1,'left']];
const DRUM=[[0,'left'],[.10,'atMag'],[.22,'atMag'],[.36,'away'],[.52,'away'],[.66,'atMag'],[.86,'atMag'],[1,'left']],tmp=V();
/** One picture of the weapon in hand. s: {reload 0..1 or -1, kick, bolt 0..1, pull, empty}. */
function show(a,s){const s0=s;if(a&&!a.obus&&(s.reload>=0||a.hand2&&s.bolt>0))s={...s,reload:-1,kick:s.reload>=0?0:s.kick,bolt:0};for(const b of ARMS)b.o.visible=b===a;if(G)for(const k in G)G[k].o.visible=!!a;if(!a)return;low=!!a.small;apart=!!a.spin;let L=a.two&&s.pullL?a.leftPull:a.left,R=s.pull?a.rightPull:a.right,magK=0;
  const left=a.two&&a.last<0;if(a.so)a.so.position.z=s.kick>.25&&!left||s.empty&&s.reload<.86?.030:0;if(a.ro)a.ro.rotation.z=a.angle??0;const dip=a.two&&s.reload>=0?ease(clamp(Math.min(s.reload,1-s.reload)*4.5,0,1))*.42:0;a.o.position.y=-dip;
  const l=now[-1],r=now[1];mix(R,R,0,r);mix(L,L,0,l);
  if(a.pump){const k=s.bolt>0?Math.sin(clamp((s.bolt-.28)/.5,0,1)*Math.PI):0;a.po.position.z=k*.085;l.w.z+=k*.085}
  if(a.dr){const t=a.obus?-1:s.reload,o=t>=0?ease(clamp(Math.min(t-.10,.88-t)*9,0,1)):0,want=((a.turn??0)*Math.PI/3);a.tourne=(a.tourne??0)+(want-(a.tourne??0))*.35;a.dr.rotation.z=a.tourne+(t>.80?(t-.80)*22*(t<.95):0);a.dr.position.set(-.034*o,a.axis-.014*o,.004*o)}
  if(a.hand2&&s.bolt>0){const t=clamp((s.bolt-.12)/.76,0,1),go=ease(clamp(Math.min(t,1-t)*5,0,1)),turn=ease(clamp(Math.min(t-.18,.86-t)*9,0,1)),slip=ease(clamp(Math.min(t-.30,.74-t)*7,0,1));a.bo.rotation.z=turn*.9;a.bo.position.z=slip*.075;
    const b=a.atKnob??=grab(1,V(.052,.0,-.03),V(-.35,.25,-.9),V(-.8,-.5,0),.03,'charg');mix(R,b,go,r);r.w.z+=slip*.075;r.w.y+=turn*.03}else if(a.hand2){a.bo.rotation.z=0;a.bo.position.z=0}
  else if(a.bo)a.bo.position.z=s.kick>.35?.07:0;
  if(dip){l.w.y-=dip;r.w.y-=dip}if(a.obus)charge(a,s,l,mix,grab,single);else if(s.reload>=0&&!a.two){const K=a.shell?SHELL:a.dr?DRUM:KEYS,t=s.reload;let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const k=ease(clamp((t-K[i][0])/(K[i+1][0]-K[i][0]),0,1));mix(a[K[i][1]],a[K[i+1][1]],k,l);
    if(!a.shell){if(a.hand2||a.slide===undefined&&!a.bo&&t>.74){/* handle on the side */}
      const pulled=t>.235&&t<.67;if(a.mo){a.mo.visible=!(t>.40&&t<.47);if(pulled)a.mo.position.copy(tmp.copy(l.w).sub(a.atMag.w));else a.mo.position.set(0,0,0)}
      const c=t>.83&&t<.90?ease((t-.83)/.07):t>=.90&&t<.93?1-(t-.90)/.03:0;if(t>.80&&!a.dr){l.w.z+=c*.07;if(a.so&&c>0)a.so.position.z=c*.030;else if(a.bo&&!a.hand2)a.bo.position.z=c*.07}}}
  else if(a.mo){a.mo.visible=true;a.mo.position.set(0,0,0)}
  if(a.twin)for(const[o,c]of a.pairs){c.position.copy(o.position);c.quaternion.copy(o.quaternion);c.scale.copy(o.scale);if(c!==o)c.visible=o.visible;if(o===a.so)c.position.z=s.kick>.25&&left||s.empty&&s.reload<.86?.030:0}
  RC.tick(a,s0,l,r);if(G){pose(1);pose(-1)}}
const mark=new T.Mesh(new T.PlaneGeometry(1,1),ring),pane=new T.Mesh(new T.CircleGeometry(1,24),glass),beam=new T.Mesh(new T.PlaneGeometry(.0035,1).translate(0,.5,0).rotateX(-Math.PI/2),beamM);for(const o of[mark,pane,beam]){o.visible=false;o.frustumCulled=false;group.add(o)}mark.renderOrder=6;
/** Red dot and laser. */
function light(a,aim){mark.visible=!!(a?.dot&&aim>.35);if(mark.visible){mark.position.set(0,a.dot.p[1],-a.dot.p[0]-.004);mark.scale.setScalar(a.dot.holo?.021:.013);ring.uniforms.h.value=a.dot.holo}pane.visible=!!a?.dot&&!a.leve;if(pane.visible){pane.position.set(0,a.dot.p[1],-a.dot.p[0]);pane.scale.setScalar(a.dot.r)}
  beam.visible=!!a?.set.laser&&!a.two;pane.visible&&=!a.two;if(beam.visible){{const l=a.fit.laser.position;beam.position.set(a.side[2]?l.x+.014:0,l.y+(a.side[2]?0:-.014),l.z-.03)}beam.scale.set(1,1,9)}}
for(const a of ARMS)fitOut(a);
/** The left hand leaves the weapon and holds something else: p in the axes of the group. */
function free(p,f,n,off,c,side=-1,k=1,elbow){if(!G)return;const l=now[side],g=grab(side,p,f,n,off,c);if(k>=.999)mix(g,g,0,l);else{l.w.lerp(g.w,k);l.q.slerp(g.q,k);if(l.k>.5)l.a=l.b;l.b=c;l.k=k}
 if(elbow){const E=low?LOW:ELBOW,old=E[side];E[side]=old.clone().lerp(elbow,k);pose(side);E[side]=old}else pose(side)}
function sink(d){for(const k of[1,-1])now[k].w.y-=d}
return{RC,bouge:RC.bouge,fitOut,show,light,free,sink,G,ARMS}}
