import {jeu} from './legs.mjs';import {monde} from './monde.mjs';const f2=v=>+(+v).toFixed(2);
// Bots that run and see somebody: how many slide, how long, how far, and do they get up again?
const J=jeu(monde([])),MV=J.MV,AI=J.AI_??null;let mur=false;const S={};
for(const n of[0,1,2,3])for(const w of[0,1]){globalThis.MUR_=!!w;let part=0,dur=0,lon=0,bas=0,N=400,nan=0;for(let i=0;i<N;i++){const a={id:i,hu:{n},arm:{},alive:true,x:0,y:0,z:0,vx:0,vz:-5,v:5,wx:0,wz:-5,low:false,state:'combat',target:null,gl_t:0,size:1};let on=0,z0=0;for(let k=0;k<75;k++){if(k===5)a.target={x:0,z:-22,alive:true};a.wx=0;a.wz=-(k<40?4.7:2.5);a.low=false;MV.bot(a,1/30,true);const m=34/30,ex=a.wx-a.vx,ez=a.wz-a.vz,e=Math.hypot(ex,ez),q=e>m?m/e:1;a.vx+=ex*q;a.vz+=ez*q;a.v=Math.hypot(a.vx,a.vz);a.x+=a.vx/30;a.z+=a.vz/30;if(!Number.isFinite(a.x+a.z+a.v))nan++;if(a.glisse>0){if(!on){on=1;part++;z0=a.z}dur+=1/30;if(!a.low)nan++}else if(on===1){on=2;lon+=Math.abs(a.z-z0);if(a.low)bas++}}}
 S[`niveau ${n}${w?', mur devant':''}`]=`${part}/${N} glissent, ${f2(dur/Math.max(1,part))} s, ${f2(lon/Math.max(1,part))} m, restés bas ${bas}, fautes ${nan}`}
console.log(JSON.stringify(S,null,1));
// a friend, a puppet, one who swims, one in a house: never
globalThis.MUR_=false;for(const o of[{remote:1},{puppet:1},{nage:1},{inside:true},{air:1},{hu:null}]){const a={hu:{n:3},arm:{},alive:true,x:0,y:0,z:0,vx:0,vz:-5,v:5,wx:0,wz:-5,gl_t:0,target:{x:0,z:-20},...o};let g=0;for(let i=0;i<60;i++){a.gl_c=null;MV.bot(a,1/30,true);if(a.glisse>0)g=1}console.log(JSON.stringify(o),g?'GLISSE':'non')}
