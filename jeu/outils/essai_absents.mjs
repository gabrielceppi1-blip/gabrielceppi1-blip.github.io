// node jeu/outils/essai_absents.mjs [DOSSIER_DU_CODE], après construire.sh : tout ce que le programme lit encore sur un mode absent (sans/) existe-t-il ?
// Une valeur oubliée renvoie une fonction, donc « vrai » ; un maillon vide (MA:null) plante. C'est arrivé : plus aucune touche ne marchait.
import {createRequire} from 'module';import {fileURLToPath} from 'url';import path from 'path';
const O=path.dirname(fileURLToPath(import.meta.url)),D=path.resolve(process.argv[2]??O+'/../sortie/code'),{buildSync}=createRequire(O+'/node_modules/')('esbuild');
const m=async(f,n)=>(await import(O+'/sans/'+f+'.js'))[n],G={},c={G,NONE:{}},RACINES={SV:(await m('survie','survival'))(c),AM:(await m('modes','versus'))(c),GF:(await m('finales','finales'))(c),VO:(await m('vote','vote'))(c),SALON:(await m('salon','salon'))(c)};
const t=buildSync({entryPoints:[D+'/jeu.js'],bundle:true,minifySyntax:true,write:false,logLevel:'silent',nodePaths:[O+'/node_modules']}).outputFiles[0].text,mal=new Set;let n=0;
for(const q of t.matchAll(/(?<![\w$])(SV|AM|GF|VO|SALON)\d*((?:\??\.[\w$]+)+)(\??\.?\(| = (?!=))?/g)){n++;let o=RACINES[q[1]];const L=[...q[2].matchAll(/(\??)\.([\w$]+)/g)];
 L.every(([,doux,k],i)=>{const fin=i===L.length-1;if(o==null){if(!doux)mal.add(q[0]+' : maillon vide');return false}/* a plain value or a list: what is missing there is undefined, as it should be */
  if(typeof o==='function'||!(k in Object(o))){if(!(fin&&q[3])&&typeof o[k]==='function')mal.add(q[0]+' : lu, pas écrit dans sans/');return false}o=o[k];return true})}
mal.delete('GF.prepare : lu, pas écrit dans sans/');/* jeu.js : « !!prepare », puis l'appel ne rend rien et s'arrête */
console.log(n,'lectures,',mal.size,'défaut');for(const q of mal)console.log(' ',q);process.exit(n>50&&!mal.size?0:1);
