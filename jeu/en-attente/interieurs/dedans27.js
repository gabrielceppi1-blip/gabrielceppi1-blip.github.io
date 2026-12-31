// DEDANS27 : l'interieur des maisons de MONTAMBRE 2, clair et propre. Peau des matieres ind_d_* (platre, papiers, carreaux, parquets) et memes images pour les vieilles maisons.
import * as T from 'three';
import {PAL} from './meubles27.js';
const SOLS=/^ind_d_(parquet|chevron|plancher)/,CARREAUX=/^ind_d_(carreau|faience)/;
/** m: MeshStandardMaterial avec son image ; uP: la palette d'industrie.js (33 couleurs), adoucie ici. Les points portent leur ombre (color.b), leur teinte (color.a) et la lumiere des lampes (eclat). */
export function interieur(m,n,uP){m.normalMap=null;m.roughnessMap=null;m.metalnessMap=null;m.metalness=0;m.vertexColors=false;const laque=/laque/.test(n);m.roughness=laque?.48:CARREAUX.test(n)?.32:SOLS.test(n)?.50:.93;m.envMapIntensity=CARREAUX.test(n)?.7:SOLS.test(n)?.55:.5;
 m.onBeforeCompile=s=>{s.uniforms.teintes=uP;s.vertexShader='attribute vec4 eclat;attribute vec4 color;uniform vec3 teintes[33];varying vec4 vE;varying float vO;varying vec3 vT;\n'+s.vertexShader.replace('#include <project_vertex>',`vE=eclat;vO=color.b;{int i=int(color.a*255.+.5);vec3 t=i>0&&i<33?teintes[i]:vec3(1.);vT=${laque?'t':'mix(vec3(1.),pow(t,vec3(.62)),.80)'};}\n#include <project_vertex>`);
  s.fragmentShader='varying vec4 vE;varying float vO;varying vec3 vT;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb*=vT*.86;').replace('#include <aomap_fragment>',`{float o=1.-.52*vO;reflectedLight.indirectDiffuse*=o;reflectedLight.indirectSpecular*=o;vec3 l=vE.rgb;l*=l*2.5;l/=1.+.45*l;reflectedLight.indirectDiffuse+=diffuseColor.rgb*(l+vec3(.085,.080,.072)*o*(1.+1.5*smoothstep(-.4,-.9,inverseTransformDirection(normal,viewMatrix).y)));}`)};
 m.customProgramCacheKey=()=>'ind_d'+(laque?'l':'');return m}
/** Vieilles maisons : [image, teinte]. L'image garde l'echelle de l'ancienne (1,1 m pour les papiers, 2 m pour les parquets). */
const N={
 'Plafond':['dd_platre',[1.02,1.01,.98]],'Plafond bois':['plus_dedans_white_planks_clean_d',[1.45,1.50,1.42]],'Planches blanches':[null,[1.32,1.36,1.30]],
 'Parquet use':['dd_parquet',[1,.98,.94]],'Parquet clair':['dd_parquet',[1.12,1.10,1.06]],'Parquet':['dd_chevron',[1.04,1.02,.98]],'Vieux plancher':['dd_plancher',[.92,.90,.86]],'Plancher brut':['dd_plancher',[1.02,1,.96]],'Plancher sombre':['dd_parquet',[.94,.90,.84]],
 'Papier fleurs':['dd_papier_fleurs',[1,.98,.93]],'Papier fleurs bleu':['dd_papier_fleurs',[.80,.90,1]],'Papier raye creme':['dd_papier_raies',[1,.94,.80]],'Papier raye vert':['dd_papier_raies',[.76,.90,.72]],'Papier damas bleu':['dd_papier_losanges',[.72,.86,1]],'Papier damas brun':['dd_papier_feuilles',[1,.90,.70]],'Papier damas rouge':['dd_papier_feuilles',[1,.76,.68]],
 'Mur creme':['dd_platre',[1,.93,.76]],'Mur bleu':['dd_platre',[.64,.82,.94]],'Mur blanc':['dd_platre',[1,.98,.94]],'Mur use':['dd_platre',[.98,.86,.72]],'Mur couloir':['dd_platre',[.80,.92,.76]],
 'Carreaux':['dd_carreau_motif',[1,1,.97]],'Carrelage':['dd_carreau_uni',[1.04,1.02,.98]],'Lambris':['plus_dedans_white_planks_clean_d',[2.0,1.8,1.42]],'Bois clair':['dd_plancher',[1.16,1.06,.88]],
 /* escaliers, plinthes, cadres : brun-rouge tres fonce, devenu chene clair */'Bois sombre':['dd_plancher',[1.06,.96,.80]],'Rondins':[null,[4.6,4.1,3.3]],'Carreaux uses':['dd_carreau_uni',[1.0,.95,.86]],'Tomettes':[null,[2.15,1.80,1.45]],'Planches de mur':['plus_dedans_white_planks_clean_d',[1.02,1.16,1.04]],
 /* fenetres, portes : la photo de peinture ecaillee faisait de la pierre grise */'Bois peint':['dd_platre',[1.02,.99,.92]],
 /* tapis et meubles : l'ombre bleue du ciel les tirait vers le violet, on rend du chaud */'Meubles a':[null,[1.34,1.18,.92]],'Meubles b':[null,[1.34,1.12,.82]]};
/** d: la liste des matieres d'un paquet, changee sur place. Rend d. */
export function clair(d){for(let i=1;i<4;i++)for(const[a,b]of[['Feuilles','feuilles'],['Loin','loin']]){const n=a+' n_sapin_n'+i;if(d?.[n])d[n]={...d[n],couleur:`sapin27_n${i}_${b}.webp`}}for(const n in N){const o=d?.[n];if(!o||o.dedans27)continue;const[c,t]=N[n],e={...o,teinte:t,dedans27:1};if(c){e.couleur=c+'.webp';delete e.relief;delete e.rugosite_metal}if(/Parquet|lancher/.test(n))e.rugosite=.55;d[n]=e}return d}

/** Les meubles recoivent une vraie couleur, morceau par morceau (chene, tissu, peinture claire) ; le dessin du bois reste. Sans couleur : seulement les ombres trop noires remontees. s : le shader de piece() (pieces.js), eclat.a = couleur*16+clarte. */
export function couleurs27(s){s.uniforms.pal={value:PAL.map(c=>new T.Vector3(...c))};s.vertexShader=s.vertexShader.replace('attribute vec4 eclat;','attribute vec4 eclat;uniform vec3 pal[16];varying vec4 vF;').replace('vE=eclat.rgb;','vE=eclat.rgb;{int k=int(eclat.a*255.+.5),c=k/16;vF=c>0&&c<15?vec4(pal[c],exp2(float(k-c*16)*.5-7.5)):vec4(0.);}');
 s.fragmentShader=('varying vec4 vF;'+s.fragmentShader).replace('#include <map_fragment>',`#include <map_fragment>
{float L=dot(diffuseColor.rgb,vec3(.3,.59,.11));if(vF.a>0.)diffuseColor.rgb=vF.rgb*(.12+.88*pow(clamp(L/vF.a,.05,4.),.72));else diffuseColor.rgb*=pow(clamp(max(L,.004)/.18,.001,1.),-.25);}`)}
