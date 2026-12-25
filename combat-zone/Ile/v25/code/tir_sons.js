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
/** One pole filters: enough for bangs. */
const bas=()=>{let y=0;return(x,a)=>y+=(x-y)*a};
function juste(d,k=.92){let m=1e-6;for(const v of d)m=Math.max(m,Math.abs(v));for(let i=0;i<d.length;i++)d[i]*=k/m;/* never a click at the end */const n=Math.min(256,d.length);for(let i=0;i<n;i++)d[d.length-1-i]*=i/n;return d}
function coup(sr,p){const n=Math.ceil(sr*Math.min(.42,p.T*4.6+.03)),d=new Float32Array(n),l=bas(),m=bas();let f=0;for(let i=0;i<n;i++){const t=i/sr,x=R()*2-1,h=x-l(x,.42),k=m(x,.16);f+=TAU*(p.f1+(p.f0-p.f1)*Math.exp(-t/(p.T*.55)))/sr;
  d[i]=Math.tanh(1.7*Math.sin(f)*Math.exp(-t/p.T))*p.b+h*p.c*(Math.exp(-t/.0032)+.30*Math.exp(-Math.max(0,t-.026)/.004)*(t>.026))+k*.55*Math.exp(-t/.020)}return juste(d)}
function queue(sr,p){const[T,cl]=p.q,n=Math.ceil(sr*T*2.1),d=new Float32Array(n),a=bas(),b=bas(),E=p.e??[];for(let i=0;i<n;i++){const t=i/sr,c=cl*(.22+.78*Math.exp(-t/(T*.45)));let v=(1-Math.exp(-t/.018))*Math.exp(-t/(T*.42));for(const[j,e]of E.entries())if(t>e)v+=(.36-.07*j)*(1-Math.exp(-(t-e)/.012))*Math.exp(-(t-e)/.16);d[i]=b(a(R()*2-1,c),c)*v}return juste(d,.80)}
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
/** c: {audio, loops, opt, sourd} read each time: the sound is opened by the first click of the player. */
export function sonsTir(c){const B={},faits=[];let A=null,bC,bQ,bT,dern=-1;
 const L=[...Object.keys(TOUCHES).map(k=>['t_'+k,sr=>touche(sr,TOUCHES[k])]),...Object.keys(COUPS).flatMap(k=>[['c_'+k,sr=>coup(sr,COUPS[k])],['q_'+k,sr=>queue(sr,COUPS[k])]])],F=Object.fromEntries(L);
 const pret=()=>{const a=c.audio;if(!a||!c.loops.sfx||!c.loops.vol)return null;if(a!==A){A=a;for(const k in B)delete B[k];bC=a.createGain();bQ=a.createGain();bT=a.createGain();bC.gain.value=bQ.gain.value=bT.gain.value=1;bC.connect(c.loops.sfx);bQ.connect(c.loops.sfx);/* the answers to a hit go round the limiter that every shot pushes down: one always hears them */bT.connect(c.loops.vol)}return a};
 function son(k,bus,v,r){if(c.sourd)return;const a=pret();if(!a||!F[k])return;const b=B[k]??=met(a,k),s=a.createBufferSource();s.buffer=b;s.playbackRate.value=r;const g=bus();g.gain.value=v;s.connect(g);s.start()}
 const met=(a,k)=>{const d=F[k](a.sampleRate),b=a.createBuffer(1,d.length,a.sampleRate);b.copyToChannel(d,0);return b};
 return{/** One buffer at a time while nothing happens: all of them are there before the first shot. */prepare(){const a=pret();if(!a)return false;const n=L.find(([k])=>!B[k]);if(!n)return true;B[n[0]]=met(a,n[0]);return false},
  coup(f,quiet,big){if(quiet)return;son('c_'+f,()=>bC,big?.62:.40,.97+R()*.06)},
  queue(f,quiet,toit,v=1){if(quiet)return;son('q_'+f,()=>bQ,(COUPS[f]?.q[2]??.3)*v*(toit?.72:1),(toit?1.42:1)*(.96+R()*.08))},
  touche(k,v=1,r=1){const a=c.audio;if(!a)return;const t=a.currentTime;if(k==='corps'&&t-dern<.034)return;dern=t;son('t_'+k,()=>bT,.34*v*c.opt.effets,r)},
  get faits(){return Object.keys(B).length},total:L.length,rend:(k,sr=48000)=>F[k](sr),noms:L.map(q=>q[0])}}
