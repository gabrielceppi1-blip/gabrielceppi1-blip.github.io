import re
I='/tmp/claude-0/s/676820219990/scratchpad/v191/mouvement/Ile/'
N='/tmp/claude-0/s/676820219990/scratchpad/v191/mouvement/neuf/'
j=open(I+'jeu.js',encoding='utf8').read()
a=j.index('let blocked=false,blocker=null,jammed=0;');b=j.index('function fall(dt)');legs=j[a:b]
i=j.index('const MV=mouvement({');k=j.index('Object.assign(beds,{quad_lent');mv=j[i:k]
m=open(N+'mouvement.js',encoding='utf8').read().replace("import {v3} from './monde.js';","const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);")
open('mouvement.mjs','w',encoding='utf8').write(m)
open('legs.mjs','w',encoding='utf8').write("""import * as T from 'three';import {Capsule} from 'three/examples/jsm/math/Capsule.js';import {mouvement} from './mouvement.mjs';
export function jeu(W,opt={}){const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),R=.28,TALL=1.8,body=new Capsule(v3(0,20,0),v3(0,21.2,0),R),speed=v3(),t1=v3(),keys={},pad={f:0,s:0,fire:0,aim:0,jump:0,low:0,run:0},phone=false,loops={},audio=null,noise=null;
Object.assign(opt,{secousse:1,...opt});let mode='sol',ride=null,climb=null,shake=0,yaw=0,ground=false,tall=TALL,aim=0,reload=0,wait=0,bob=0,run=0,foot=0,eyeFix=0,arm={mob:.62},wet=false,stand=null,standT=0,crushed=0;
const C_=[];const axis=()=>{let f=(keys.KeyW?1:0)-(keys.KeyS?1:0),s=(keys.KeyD?1:0)-(keys.KeyA?1:0);const l=Math.hypot(f,s);if(l>1){f/=l;s/=l}return{f,s}},setBody=(x,y,z)=>{body.start.set(x,y+R,z);body.end.set(x,y+tall-R,z)},play=n=>C_.push(n),at=()=>0,puff=()=>C_.poudre=(C_.poudre??0)+1,buzz=()=>0;
const BR={G:{pin:0,arene:false},AM:{V:{phase:''},X:{vite:1}},CO:{has:()=>false},Q:{is:()=>false},lvl:()=>0,hurt(d,w){C_.mal=(C_.mal??0)+d},log(t){C_.log=t}},EN={leger:1},NAGE={pas:()=>false},TR={cars:[]},SOL={pente:1.1},GE={start(){C_.gestes=(C_.gestes??0)+1}},CINE={on:false},MENU={keyName:()=>'C'},AI={actors:[],player:{noise:0},ix:(x,z)=>[x,z],free:()=>!globalThis.MUR_,straight:()=>!globalThis.MUR_},camera={position:v3()};
"""+mv+legs+"""
return{MV,keys,pad,body,speed,opt,BR,C_,walk,look(y){yaw=y},go(x,y,z){tall=TALL;climb=null;setBody(x,y+.01,z);speed.set(0,0,0)},arme(a){arm=a},get tall(){return tall},get ground(){return ground},get climb(){return climb},get yaw(){return yaw},T(s,g,f=100){for(let i=0;i<Math.round(s*f);i++){walk(1/f);if(i%2===0)MV.image(2/f);if(g&&g(i/f)===false)break}}}}
""")
