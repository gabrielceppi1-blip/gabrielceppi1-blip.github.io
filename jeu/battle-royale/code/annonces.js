// The big words in the middle of a match: one at a time, the most important first.
/** 0: a word of comfort, 1: the usual, 2: changes what one does now (zone, duel), 3: at once, always (countdown). */
const TEMPS=2.5,VIEUX=9,MAX=3;
/** G.say: seconds left, read by the others. montre(text): writes it, '' hides it. */
export function annonces(G,montre){const L=[];let en=null,vu=0;
 const va=q=>{en=q;vu=0;G.say=L.length?Math.min(q.s,TEMPS):q.s;montre(q.t)};
 return{L,dit(t,s=3.2,r=1){const q={t,s,r,age:0},libre=!(G.say>0)||!en;
   if(libre||t===en.t||r>en.r||r===3){/* cut before it could be read: it comes back */if(!libre&&t!==en.t&&en.r<3&&vu<1.2&&r<3){L.unshift(en);L.sort((a,b)=>b.r-a.r)}va(q);return}
   const i=L.findIndex(o=>o.t===t);if(i>=0)L.splice(i,1);L.push(q);L.sort((a,b)=>b.r-a.r);if(L.length>MAX)L.pop();G.say=Math.min(G.say,Math.max(.05,TEMPS-vu))},
  tick(dt){for(let i=L.length;i--;)if((L[i].age+=dt)>VIEUX)L.splice(i,1);if(G.say>0){vu+=dt;G.say-=dt}if(G.say>0)return;const q=L.shift();if(q)va(q);else if(en||G.say){en=null;G.say=0;montre('')}},
  vide(){L.length=0;en=null;G.say=0;montre('')}}}
