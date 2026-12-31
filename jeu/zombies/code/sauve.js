// A match against the dead played alone is kept every five rounds, one for each map, in the player's account. It can be taken up again from the menu as often as one likes.
const copy=o=>o===undefined?undefined:JSON.parse(JSON.stringify(o));
const KEEP=['cash','armor','plates','kits','nades','mines','missiles','revive','risen','bag','at','jus','kills','deaths','cur','t','deja','essai'];
export function keeper(c){const{G,ARMS,V}=c,parts={},EVERY=5;let done=0,sure=0;
const all=()=>c.compte.a.parties??={};
/** What another module must remember: get() gives plain data, set(data) puts it back. */
const add=(k,get,set)=>{parts[k]={get,set}};
function keep(){const id=c.carte();if(!id)return false;const o={v:1,carte:id,nom:c.nom?.(id)??id,manche:V.wave,date:Date.now(),tues:V.kills,tetes:V.heads,armes:G.slots.map((s,i)=>s&&{...copy(s),n:ARMS[s.a].ammo,arme:ARMS[s.a].n}),plus:{}};for(const k of KEEP)o[k]=copy(G[k]);o.tourelles=G.tourelles+(c.posees?.()??0);
 for(const k in parts)try{o.plus[k]=copy(parts[k].get())}catch(e){console.warn('sauvegarde',k,e)}all()[id]=o;c.compte.save();return true}
/** Puts everything back; the match has just begun on the right map. */
function take(o){if(!o||!G.on)return false;for(const k of KEEP)if(o[k]!==undefined)G[k]=copy(o[k]);G.tourelles=o.tourelles??0;G.slots=[null,null];Object.assign(V,{wave:o.manche,wait:30,kills:o.tues??0,heads:o.tetes??0});
 (o.armes??[]).forEach((s,i)=>{const a=s?ARMS.findIndex(x=>x.n===s.arme):-1;if(a>=0&&i<2)c.put(i,{...copy(s),a})});if(!G.slots.some(Boolean))c.put(1,{a:3,lv:1,n:12});G.cur=G.slots[o.cur??0]?o.cur??0:G.slots.findIndex(Boolean);c.after(o);for(const k in parts)try{parts[k].set(copy(o.plus?.[k]))}catch(e){console.warn('reprise',k,e)}c.equip(G.cur);done=o.manche;
 c.say(`PARTIE REPRISE · manche ${o.manche+1} dans 30 secondes`,4.5);return true}
const list=()=>Object.values(all()).filter(o=>o?.v===1&&o.manche>0).sort((a,b)=>b.date-a.date),get=id=>{const o=all()[id];return o?.v===1?o:null};
/** The match is over and its reward given: the game kept from it must not pay the same rounds again. */
function paye(){const o=all()[c.carte()];if(o&&done&&o.manche===done){o.deja={t:o.t??0,k:o.kills??0,w:o.manche};c.compte.save()}}
function drop(id){delete all()[id];c.compte.save()}
/** A little after the end of the round, once its money has been paid. */
function tick(dt){if(c.net?.on||G.dead||!(V.wait>0)||!V.wave||V.wave%EVERY||done===V.wave){sure=0;return}if((sure+=dt)<1.2)return;sure=0;/* rounds jumped to with the test menu never replace a true game */{const r=get(c.carte());if(G.essai&&r&&!r.essai)return}done=V.wave;if(keep())c.log('Partie sauvegardée · manche '+V.wave)}
return{add,keep,take,list,get,drop,paye,tick,begin(){done=0;sure=0}}}
