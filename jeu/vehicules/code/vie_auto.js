// What a damaged vehicle can still do, and how it is mended: a plate kept in hand for three seconds beside it, or a stop at a petrol station.
/** Seconds beside it, part of its life one plate gives back, how far a station reaches (m), under what life the engine suffers. */
export const POSE=3,PART=.40,PORTEE=15,FAIBLE=.40;
/** The strength an engine still has: whole above 40 % of life, a little over half at the end; under 20 % it misses now and then. t: seconds. */
export const force=(k,t=0)=>k>=FAIBLE?1:(.55+.45*Math.max(0,k)/FAIBLE)*(k<.2&&Math.sin(t*5.3)+Math.sin(t*3.1)>1.3?.35:1);
/** Damage and pain of a fall that ends at v m/s: nothing under 3 m, a car keeps going after 5 m, not after 20. */
export const chute=v=>({auto:Math.max(0,v-10)*45,corps:Math.max(0,v-14)*7});
/** c: {cars, FULL, stations, ride, pied: the feet or null, tient: the key of the plates, plates, prend(): one plate less, dit, son, jauge?}. */
export function atelier(c){let t=0,q=null,mode='';const abime=o=>!o.dead&&!o.noye&&o.hp<c.FULL[o.kind]-.5,arret=o=>o.kind==='helico'?o.vel.length()<.6:Math.abs(o.v)<.6;
 const pompe=p=>c.stations.some(([x,y])=>Math.hypot(p.x-x,p.z+y)<PORTEE);
 /** The damaged vehicle within reach of who stands there. */
 function pres(){const p=c.pied;if(!p)return null;let b=null,d=3.8;for(const o of c.cars){if(!abime(o)||!arret(o)||o.bot||o.other>0)continue;const e=Math.hypot(o.p.x-p.x,o.p.z-p.z)-(o.kind==='helico'?1.8:0);if(e<d&&Math.abs(o.p.y-p.y)<2.5){d=e;b=o}}return b}
 function tick(dt){const r=c.ride,o=r??pres();let m='';if(o&&abime(o)&&arret(o)){if(pompe(o.p)&&(o.kind!=='helico'||!r||o.rpm<.2||o.vel.length()<.1))m='pompe';else if(!r&&c.tient&&c.plates>0)m='plaque'}
  if(!m||o!==q||m!==mode){t=0;q=o;mode=m;if(!m)return}const a=t;t+=dt;if(Math.floor(a*2)!==Math.floor(t*2))c.son(false);if(t<POSE)return;t=0;const F=c.FULL[o.kind];if(m==='plaque'){c.prend();o.hp=Math.min(F,o.hp+F*PART)}else o.hp=F;o.dirty=6;c.son(true);c.dit(m==='pompe'?'Véhicule remis à neuf':'Véhicule réparé : '+Math.round(o.hp/F*100)+' %')}
 return{tick,/** 0 to 1 while it goes on. */get part(){return mode?t/POSE:0},/** What the bar of the vehicle adds. */mot(o){return mode&&q===o?` · RÉPARATION ${Math.round(t/POSE*100)} %`:abime(o)&&pompe(o.p)&&!arret(o)?' · ARRÊTE-TOI : RÉPARATION':''},
  /** What the key of the way in says too. */aide(o,touche){return mode&&q===o?` · réparation ${Math.round(t/POSE*100)} %`:abime(o)&&o.hp<c.FULL[o.kind]*.9&&c.plates>0?` · ${touche} maintenu : réparer`:''}}}
