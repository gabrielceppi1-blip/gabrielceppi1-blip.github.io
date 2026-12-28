// What a shot and a hit sound like on top of the recorded shots: everything here is computed once into small buffers, then one source for each time it is heard.
const R=Math.random,TAU=Math.PI*2;
/** f0 to f1: how the low blow falls (Hz), T: how long it lasts, b: how loud, c: the snap of the action, q: the tail outside [seconds, brightness 0..1, loudness], e: the echoes that come back. */
const COUPS={
 fusil:{f0:170,f1:58,T:.050,b:.80,c:.55,q:[.42,.12,.34]},
 pm:{f0:210,f1:86,T:.034,b:.55,c:.60,q:[.26,.17,.24]},
 mitrailleuse:{f0:150,f1:50,T:.058,b:.95,c:.50,q:[.55,.10,.40]},
 pistolet:{f0:230,f1:92,T:.036,b:.60,c:.70,q:[.28,.18,.26]},
 gros:{f0:165,f1:46,T:.080,b:1.0,c:.60,q:[.60,.13,.42]},
 pompe:{f0:135,f1:38,T:.105,b:1.1,c:.45,q:[.70,.10,.46]},
 precision:{f0:150,f1:42,T:.095,b:1.0,c:.65,q:[1.05,.11,.48],e:[.21,.36]},
 verrou:{f0:140,f1:33,T:.140,b:1.2,c:.70,q:[1.55,.095,.62],e:[.20,.37,.61,.92]}};
/** How loud, for each family: the recorded shot, the crack made here, the low blow. */
const NIV={fusil:[.33,.40,.21],pm:[.31,.30,.19],mitrailleuse:[.36,.38,.25],pistolet:[.38,.38,.24],gros:[.44,.58,.36],pompe:[.44,.74,.42],precision:[.46,.76,.38],verrou:[.50,.98,.46],lance:[.4,.2,.4]},/* the recorded shots begin with a little nothing */DEB=.0;
/** One pole filters: enough for bangs. */
const bas=()=>{let y=0;return(x,a)=>y+=(x-y)*a};
function juste(d,k=.92){let m=1e-6;for(const v of d)m=Math.max(m,Math.abs(v));for(let i=0;i<d.length;i++)d[i]*=k/m;/* never a click at the end */const n=Math.min(256,d.length);for(let i=0;i<n;i++)d[d.length-1-i]*=i/n;return d}
function coup(sr,p){const n=Math.ceil(sr*Math.min(.42,p.T*4.6+.03)),d=new Float32Array(n),l=bas(),m=bas();let f=0;for(let i=0;i<n;i++){const t=i/sr,x=R()*2-1,h=x-l(x,.42),k=m(x,.16);f+=TAU*(p.f1+(p.f0-p.f1)*Math.exp(-t/(p.T*.55)))/sr;
  d[i]=Math.tanh(2.8*(Math.sin(f)+.22)*Math.exp(-t/p.T))*p.b/* flattened on one side: its overtones are what a phone can play */+h*p.c*(Math.exp(-t/.0032)+.30*Math.exp(-Math.max(0,t-.026)/.004)*(t>.026))+k*.55*Math.exp(-t/.020)}return juste(d)}
function queue(sr,p){const[T,cl]=p.q,n=Math.ceil(sr*T*1.7),d=new Float32Array(n),a=bas(),b=bas(),E=p.e??[];for(let i=0;i<n;i++){const t=i/sr,c=cl*(.22+.78*Math.exp(-t/(T*.45)));let v=(1-Math.exp(-t/.018))*Math.exp(-t/(T*.42));for(const[j,e]of E.entries())if(t>e)v+=(.36-.07*j)*(1-Math.exp(-(t-e)/.012))*Math.exp(-(t-e)/.16);d[i]=b(a(R()*2-1,c),c)*v}return juste(d,.80)}
/** The answers to a hit. P: [Hz, loudness, seconds] of each clear note, b: a dry knock [Hz, loudness, s], n: a grain of noise [brightness, loudness, s], r: the moments at which the whole comes back. */
const TOUCHES={
 corps:{T:.10,P:[[1180,.34,.020]],b:[235,.95,.026],n:[.55,.75,.0045]},
 tete:{T:.24,P:[[2090,.62,.060],[3140,.34,.045],[4230,.16,.030]],b:[260,.70,.024],n:[.8,.9,.004]},
 plaque:{T:.13,P:[[1730,.30,.018],[2590,.42,.026],[3870,.28,.020]],b:[330,.55,.018],n:[.9,1,.007]},
 brise:{T:.34,P:[[3350,.42,.060],[2480,.40,.075],[4700,.24,.045]],b:[190,.85,.040],n:[.95,1.2,.016],r:[0,.045,.095]},
 elim:{T:.36,P:[[587,.55,.085],[1175,.26,.060]],Q:[.062,[[880,.62,.105],[1760,.24,.070]]],b:[104,1.25,.062],n:[.5,.8,.006]},
 elimtete:{T:.46,P:[[587,.45,.080],[2090,.42,.055]],Q:[.062,[[880,.60,.110],[1760,.34,.090],[2640,.24,.120]]],b:[104,1.25,.062],n:[.8,.9,.005]},
 elimz:{T:.15,P:[[440,.22,.030]],b:[128,1.1,.044],n:[.35,.8,.010]}};
function touche(sr,p){const n=Math.ceil(sr*p.T),d=new Float32Array(n),l=bas();for(let i=0;i<n;i++){const t=i/sr;let v=0;for(const[j,o]of(p.r??[0]).entries()){const u=t-o;if(u<0)continue;const w=1-.28*j;for(const[f,a,s]of p.P)v+=w*a*Math.sin(TAU*f*(1+.05*j)*u)*Math.exp(-u/s)*Math.min(1,u*2500);const x=R()*2-1;v+=w*p.n[1]*(x-l(x,1-p.n[0]))*Math.exp(-u/p.n[2])}if(p.Q){const u=t-p.Q[0];if(u>0)for(const[f,a,s]of p.Q[1])v+=a*Math.sin(TAU*f*u)*Math.exp(-u/s)*Math.min(1,u*900)}{const[f,a,s]=p.b;v+=a*Math.sin(TAU*f*t*(1+.5*Math.exp(-t/.012)))*Math.exp(-t/s)}d[i]=Math.tanh(v*1.1)}return juste(d)}
// ---------- The voice of each weapon ----------
/** Joules (thousands) of each cartridge, and does its bullet crack the air (faster than sound)? */
const POUDRE={'9':[.5,0],'45':[.55,0],'50':[1.9,1],'357':[.95,1],'545':[1.35,1],'556':[1.75,1],'762':[2.1,1],'308':[3.4,1],'762R':[3.5,1],'338':[6.4,1],'127':[15,1],'12':[2.9,0]};
const graine=n=>{let h=2166136261;for(const c of n)h=Math.imul(h^c.charCodeAt(0),16777619);return()=>((h=Math.imul(h^h>>>15,2246822507)+0x9e3779b9|0)>>>0)/4294967296};
/** What makes a weapon recognisable with closed eyes, from its cartridge, the length of its barrel and its own mechanism (its name draws the rest, always the same). */
export function voix(n,fam,cal,L,wait){const r=graine(n),[E,sup]=POUDRE[cal]??POUDRE['556'],e=Math.log2(E),k=Math.pow(.42/Math.max(.12,Math.min(.85,L)),.62),v=q=>1+(r()*2-1)*q,lourd=fam==='verrou'||fam==='precision'||fam==='pompe'||fam==='gros';
 return{E,sup,lourd,/* the blast: how high it speaks and how long it lasts */ton:Math.max(300,Math.min(1700,860*k*v(.30)*Math.pow(2,-.30*e))),T:(.019+.0085*Math.max(0,e+1))*v(.20)*(fam==='pompe'?1.75:fam==='verrou'?1.5:fam==='gros'?1.3:1),/* the crack of the air */sec:(sup?.80+.10*e:.40)*(fam==='pompe'?.55:1),/* the steel: two notes of the bolt */ac:[1500*v(.34)*Math.pow(k,.5),2750*v(.30)*Math.pow(k,.5)],at:(.011+.013*r()),av:(fam==='pm'?.42:fam==='pistolet'?.34:.24)*v(.4),/* the bolt comes home before the next round */retour:lourd||!(wait<.25)?0:Math.min(.060,wait*.62)*v(.12),
 /* on the recorded shot: a colour of its own */r:v(.085),pic:[Math.max(900,Math.min(4200,1900*k*v(.35))),5+5*r()],creux:[420*v(.45),-7+10*r()],clair:4+7*r(),grave:Math.max(-5,Math.min(6,2*e-2+3*(r()*2-1))),/* how the three parts of the shot share the room, and how low the blow falls */part:[v(.18),v(.26),Math.max(.6,Math.min(1.35,(.62+.24*e)*v(.28)))],bas:Math.max(.72,Math.min(1.35,1.16*Math.pow(2,-.16*e)*v(.16)))}}
/** The part of the shot that the recordings do not have: the crack, the blast one feels in the chest, the steel. Another draw each time. */
export function claque(sr,q){const n=Math.ceil(sr*Math.min(.34,.05+q.T*5.5+q.retour)),d=new Float32Array(n),a=bas(),b=bas(),h=bas(),g=bas(),w=1-Math.exp(-TAU*q.ton*1.9/sr),w2=1-Math.exp(-TAU*q.ton*.38/sr),z=1+.10*(R()*2-1),p1=R()*TAU,p2=R()*TAU,T=q.T*(1+.16*(R()*2-1)),s=q.sup?.0011:.0024,ac=.85+.3*R();
 for(let i=0;i<n;i++){const t=i/sr,x=R()*2-1,m=b(a(x,w),w),c=m-g(m,w2),k=x-h(x,.30);let v=2.6*c*z*(1-Math.exp(-t/.0005))*(Math.exp(-t/T)+.20*Math.exp(-t/(T*2.8)));
  v+=q.sec*k*(Math.exp(-t/s)+.42*Math.exp(-t/.0085));if(q.sup&&t<.0009)v+=q.sec*.9*(1-t/.00045);/* the wave of the bullet: up, then down */
  for(const o of q.retour?[.0015,q.retour]:[.0015]){const u=t-o;if(u<0)continue;const l=q.av*ac*(o>.01?.62:1);v+=l*(Math.sin(TAU*q.ac[0]*u+p1)*Math.exp(-u/q.at)+.7*Math.sin(TAU*q.ac[1]*u+p2)*Math.exp(-u/(q.at*.6)))*Math.min(1,u*3000)+l*.8*k*Math.exp(-u/.0016)}
  d[i]=Math.tanh(1.35*v)}return juste(d)}
// ---------- What the bullet hits ----------
/** P: [Hz, loudness, seconds]; b: the knock; n: [brightness, loudness, seconds] of the burst; m: crumbs that fall back [how many, brightness, loudness, until when]. */
const CHOCS={
 pierre:{T:.26,P:[[640,.20,.010]],b:[190,.75,.018],n:[.60,1.15,.010],m:[9,.55,.34,.22]},
 metal:{T:.42,P:[[1130,.42,.070],[1870,.40,.095],[2960,.30,.060],[4410,.20,.040]],b:[310,.50,.014],n:[.92,1.0,.004],m:[0]},
 bois:{T:.17,P:[[420,.55,.020],[735,.42,.015],[1290,.22,.009]],b:[215,.70,.020],n:[.70,.70,.0055],m:[4,.6,.22,.10]},
 terre:{T:.18,P:[],b:[105,1.0,.030],n:[.10,1.3,.026],m:[7,.18,.30,.16]},
 verre:{T:.46,P:[[3170,.26,.045],[5230,.24,.060],[7410,.16,.040]],b:[260,.30,.010],n:[.97,1.1,.012],m:[16,.98,.42,.40]},
 mou:{T:.11,P:[],b:[150,.60,.020],n:[.16,.9,.018],m:[0]}};
function choc(sr,p){const n=Math.ceil(sr*p.T),d=new Float32Array(n),l=bas(),z=.90+.20*R(),[N,mc,mv,mt]=p.m,M=Array.from({length:N},()=>[.03+(mt-.03)*Math.pow(R(),1.4),mv*(.3+.7*R()),.0015+.004*R(),900+3600*mc*R()]);for(let i=0;i<n;i++){const t=i/sr,x=R()*2-1,y=l(x,p.n[0]>.5?1-p.n[0]:p.n[0]*.55),h=p.n[0]>.5?x-y:y*4.5;let v=p.n[1]*h*Math.exp(-t/p.n[2]);for(const[f,a,s]of p.P)v+=a*Math.sin(TAU*f*z*t)*Math.exp(-t/s)*Math.min(1,t*4000);const[f,a,s]=p.b;v+=a*Math.sin(TAU*f*z*t*(1+.6*Math.exp(-t/.010)))*Math.exp(-t/s);for(const[o,a,s,g]of M){const u=t-o;if(u>0&&u<.03)v+=a*(.6*h+.7*Math.sin(TAU*g*u))*Math.exp(-u/s)}d[i]=Math.tanh(v*1.1)}return juste(d)}
/** The bullet that leaves again: a note that falls and trembles. */
function ricochet(sr){const T=.46,n=Math.ceil(sr*T),d=new Float32Array(n),f0=2600+1500*R(),f1=f0*(.36+.14*R()),l=bas();let f=0;for(let i=0;i<n;i++){const t=i/sr,u=t/T;f+=TAU*(f1+(f0-f1)*Math.pow(1-u,1.7))*(1+.012*Math.sin(TAU*38*t))/sr;d[i]=(Math.sin(f)*.7+.35*l(R()*2-1,.35)*Math.sin(f*.5))*Math.min(1,t*160)*Math.pow(1-u,2.1)}return juste(d,.8)}
/** The kill of a long rifle: the blow comes from far away and stays in the chest. */
const LOIN={T:.95,P:[[294,.42,.200],[587,.40,.120]],Q:[.085,[[440,.46,.260],[880,.44,.200],[1760,.20,.120]]],b:[62,1.6,.150],n:[.35,1.0,.012]};
/** c: {audio, loops, opt, sourd} read each time: the sound is opened by the first click of the player. */
export function sonsTir(c){const B={},faits=[];let A=null,bC,bQ,bT,bA,bI,dern=-1,derI=-1,enI=0;const V={};
 const L=[...Object.keys(TOUCHES).map(k=>['t_'+k,sr=>touche(sr,TOUCHES[k])]),...Object.keys(COUPS).flatMap(k=>[['c_'+k,sr=>coup(sr,COUPS[k])],['q_'+k,sr=>queue(sr,COUPS[k])]]),['t_loin',sr=>touche(sr,LOIN)],...Object.keys(CHOCS).flatMap(k=>[0,1].map(i=>['i'+i+'_'+k,sr=>choc(sr,CHOCS[k])])),['i0_rico',ricochet],['i1_rico',ricochet]],F=Object.fromEntries(L);
 const pret=()=>{const a=c.audio;if(!a||!c.loops.sfx||!c.loops.vol)return null;if(a!==A){A=a;for(const k in B)delete B[k];bC=a.createGain();bQ=a.createGain();bT=a.createGain();bC.gain.value=bQ.gain.value=bT.gain.value=1;bC.connect(c.loops.sfx);bQ.connect(c.loops.sfx);/* the answers to a hit go round the limiter that every shot pushes down: one always hears them */bT.connect(c.loops.vol);
  /* the weapon in the hands goes round it too: squeezed with everything else, a long rifle was no louder than a pistol. Its own guard only holds the long bursts */bA=a.createGain();const g=a.createDynamicsCompressor();g.threshold.value=-7;g.knee.value=5;g.ratio.value=9;g.attack.value=.0035;g.release.value=.075;/* and a soft ceiling: never a crackle */const h=a.createWaveShaper(),C=new Float32Array(1025);for(let i=0;i<1025;i++){const x=(i-512)/512*2,y=Math.abs(x);C[i]=Math.sign(x)*(y<.5?y:.5+.40*Math.tanh((y-.5)/.40))}h.curve=C;const z=a.createGain();z.gain.value=.5;/* the curve is read from -1 to 1: it holds twice that */bA.connect(g).connect(z).connect(h).connect(c.loops.vol);bI=a.createGain();bI.connect(c.loops.vol);for(const k in V)delete V[k]}return a};
 /** The way of one weapon: its colours, made once. */
 const voie=(a,k,q)=>V[k]??=(()=>{const f=(t,h,g,Q)=>{const b=a.createBiquadFilter();b.type=t;b.frequency.value=h;b.gain.value=g;if(Q)b.Q.value=Q;return b},e=f('lowshelf',150,q.grave),x=f('peaking',q.creux[0],q.creux[1],.9),y=f('peaking',q.pic[0],q.pic[1],1.1),z=f('highshelf',3200,q.clair);e.connect(x).connect(y).connect(z).connect(bA);return{e,q,C:[],n:0}})();
 const joue=(a,b,o,v,r,t=0,off=0)=>{const s=a.createBufferSource(),g=a.createGain();s.buffer=b;s.playbackRate.value=r;g.gain.value=v;s.connect(g).connect(o);s.start(t,off);return s};
 function son(k,bus,v,r){if(c.sourd)return;const a=pret();if(!a||!F[k])return;const b=B[k]??=met(a,k),s=a.createBufferSource();s.buffer=b;s.playbackRate.value=r;const g=bus();g.gain.value=v;s.connect(g);s.start()}
 const met=(a,k)=>{const d=F[k](a.sampleRate),b=a.createBuffer(1,d.length,a.sampleRate);b.copyToChannel(d,0);return b};
 return{/** One buffer at a time; true when all of them are there. */prepare(){const a=pret();if(!a)return false;const n=L.find(([k])=>!B[k]);if(!n)return true;B[n[0]]=met(a,n[0]);return false},
  coup(f,quiet,big){if(quiet)return;son('c_'+f,()=>bC,big?.62:.40,.97+R()*.06)},
  /** Ahead of the first shot: the draws of the weapon one has just taken, one at a time. True when there is nothing left to do. */
  arme(k,q){const a=pret();if(!a)return false;const v=voie(a,k,q());if(v.C.length>=4)return true;const d=claque(a.sampleRate,v.q),b=a.createBuffer(1,d.length,a.sampleRate);b.copyToChannel(d,0);v.C.push(b);return false},
  /** One shot of the player's weapon. k: its name, q: its voice, son: the recorded shot, r: its speed, n: which round of the burst (1 = the first), f: its family. */
  tire(k,q,rec,r,n,f){if(c.sourd)return;const a=pret();if(!a)return;const v=voie(a,k,q()),t=a.currentTime;q=v.q;if(!v.C.length)this.arme(k,()=>q);bA.gain.value=c.loops.sfx.gain.value;
   /* the first round speaks louder and lower; then none is quite like the one before */const un=n<2,s=un?1:.80+.12*R()-(n&1?.05:0),i=v.C.length>1?(v.n=(v.n+1+(R()*(v.C.length-1)|0))%v.C.length):0;const w=NIV[f]??NIV.fusil;
   if(rec)joue(a,rec,v.e,w[0]*q.part[0]*s,r*q.r*(.975+R()*.05)*(un?.985:1),0,DEB);joue(a,v.C[i],bA,w[1]*(q.lourd?1:q.part[1])*(un?1:.84+.16*R()),.97+R()*.06);const b=B['c_'+f]??=met(a,'c_'+f);joue(a,b,bA,w[2]*q.part[2]*(un?1.12:.70+.2*R()),(.96+R()*.08)*q.bas);
   /* the bullet of a long rifle comes back from the houses across: a dry slap */if(f==='verrou'||f==='precision'){const o=.085+.05*R();joue(a,v.C[(i+1)%v.C.length],v.e,w[1]*.30,.62,t+o);if(f==='verrou')joue(a,v.C[(i+2)%v.C.length],v.e,w[1]*.16,.50,t+o*2.3)}},
  /** What the bullet has met. m: matter, d: metres, pan: -1..1, rase: it only grazed. */
  choc(m,d,pan=0,rase=false,v=1){if(c.sourd||!CHOCS[m])return;const a=pret();if(!a||d>75)return;const t=a.currentTime;if(t-derI<.028||enI>9)return;derI=t;const x=(k,g,o)=>{const j='i'+(R()*2|0)+'_'+k,b=B[j]??=met(a,j),l=a.createBiquadFilter(),p=a.createStereoPanner();l.type='lowpass';l.frequency.value=Math.max(1400,15000/(1+d*.05));p.pan.value=Math.max(-.8,Math.min(.8,pan));l.connect(p).connect(bI);enI++;joue(a,b,l,g*v*c.loops.sfx.gain.value/(1+d*.055),.90+R()*.2,t+o+d/340).onended=()=>{enI--}};/* a moment after the shot, or the shot would cover it */x(m,.62,.034);if(rase&&(m==='metal'||m==='pierre')&&R()<.45)x('rico',.24,.050)},
  queue(f,quiet,toit,v=1){if(quiet)return;son('q_'+f,()=>bQ,(COUPS[f]?.q[2]??.3)*v*(toit?.72:1),(toit?1.42:1)*(.96+R()*.08))},
  touche(k,v=1,r=1){const a=c.audio;if(!a)return;const t=a.currentTime;if(k==='corps'&&t-dern<.034)return;dern=t;son('t_'+k,()=>bT,.34*v*c.opt.effets,r)},
  get faits(){return Object.keys(B).length},total:L.length,rend:(k,sr=48000)=>F[k](sr),noms:L.map(q=>q[0]),get bus(){return{bA,bI,bT}}}}
