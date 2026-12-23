# The bridge: the ravine under it no longer pushes the player back; the parapets follow the slope of the road.
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';B=S+'v171/Tout/'
L=[["jeu.js","if(steep>(W.here?4:SOL.pente)&&!wet){","if(steep>(W.here?4:SOL.pente)&&!wet&&g-W.terrain(p.x,p.z)<.3/* on the ground, not on the deck of a bridge */){"],
["monde.js","m4.compose(v3(x,z,-y),q4.setFromAxisAngle(UP,ang),v3(s,s,s)).toArray(k.mats,i*16);","m4.compose(v3(x,z,-y),q4.setFromAxisAngle(UP,ang),v3(s,s,s)).toArray(k.mats,i*16);if(n==='parapet')k.mats[i*16+1]+=s*leans(x,y,ang);"],
["monde.js","/** Puts the objects of a map in the world. */","/** How much the deck of a bridge climbs along a parapet: it leans with the road, no steps. */\nconst leans=(x,y,a)=>{let b=0,D=36;(PL.routes??[]).forEach((r,i)=>{const f=PL.ponts?.[i]??[];for(let j=0;j<r.length-1;j++){if(!f[j]&&!f[j+1])continue;const p=r[j],q=r[j+1],u=q[0]-p[0],v=q[1]-p[1],l=Math.hypot(u,v)||1,d=(x-(p[0]+q[0])/2)**2+(y-(p[1]+q[1])/2)**2;if(d<D){D=d;b=(q[2]-p[2])/l*(u*Math.cos(a)+v*Math.sin(a))/l}}});return b};\n/** Puts the objects of a map in the world. */"]]
for f,o,n in L:
    t=open(B+f,encoding='utf8').read();print(f,t.count(o))
json.dump(L,open(S+'v171/moi/corr_pont.json','w'),ensure_ascii=False,indent=0)
