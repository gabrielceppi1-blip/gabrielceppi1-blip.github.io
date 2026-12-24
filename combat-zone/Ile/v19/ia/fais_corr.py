"""Builds corr.json and checks each old text against Base with the earlier changes applied."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); B=D+'/../Base/'; L=[]; T={}
def ch(f,o,n):
    t=T.setdefault(f,open(B+f,encoding='utf8').read()); k=t.count(o); assert k==1,(f,k,o[:100]); T[f]=t.replace(o,n); L.append([f,o,n])
I='ia.js'
ch(I,"import {ILE,sentiers} from './iles.js';","import {ILE,sentiers} from './iles.js';\nimport {humains} from './humains.js';")
ch(I,"a.sol=a.y;PP.play(a,o.clip0??'repos');","a.sol=a.y;H.naitre(a);PP.play(a,o.clip0??'repos');")
# feet: a jump
ch(I,"W.floor(a.x,a.z,a.y+1));if(a.y>g+.5)","W.floor(a.x,a.z,a.y+1));if(a.air&&near){H.vol(a,g,dt);return}a.air=0;if(a.y>g+.5)")
ch(I,"brasser(a,PP);return}const v=a.v;","brasser(a,PP);return}if(a.air&&a.vy>-3.2){PP.play(a,'saut');return}const v=a.v;")
# way
ch(I,"a.path=way(a.x,a.z,...a.want,main&&N>200?40000:14000,a)??[a.want];","const m=a.hu&&H.detour(a,...a.want),A=m&&way(a.x,a.z,...m,14000,a),B=A&&way(...m,...a.want,14000);a.path=B?[...A,...B]:way(a.x,a.z,...a.want,main&&N>200?40000:14000,a)??[a.want];")
# fire
ch(I,"a.recul=1;const far=arm.scope?190:95,p=clamp(","a.recul=1;const far=arm.scope?190:95,p=a.hu?H.chance(a,t,d,run):clamp(")
ch(I,"(Math.random()<.1?1.7:1)","(Math.random()<(a.hu?.tete??.1)?1.7:1)")
ch(I,"a.look=Math.atan2(a.x-by.x,a.z-by.z);a.alarm=by}","a.look=Math.atan2(a.x-by.x,a.z-by.z);a.alarm=by}if(a.hu)H.touche(a,by);")
ch(I,"a.alive=false;a.killer=by;","a.alive=false;if(a.h_long){a.arm=a.h_long;a.gun=a.arm.n;a.h_long=null}a.killer=by;")
# eyes
ch(I,"range=((a.arm?.scope?135:78)+(b.noise>0?45:0))","range=((a.arm?.scope?135:78)+(b.noise>0?45:0))*(a.hu?.vue??1)")
ch(I,"if(k>1.15&&d>9&&b!==a.alarm&&!(b.noise>0&&d<55))continue;","if(a.hu?H.ignore(a,b,d,k):k>1.15&&d>9&&b!==a.alarm&&!(b.noise>0&&d<55))continue;")
ch(I,"if(best&&!sight(a,best))best=null;if(best){if(a.target!==best){a.react=","if(best&&!sight(a,best))best=null;if(best&&a.hu&&a.target!==best&&H.tarde(a,best,bd))return;if(best){if(a.target!==best){a.react=a.hu?H.trouve(a,best,bd):")
ch(I,"function lost(a,t){a.last=","function lost(a,t){if(a.hu)return H.perdu(a,t);a.last=")
ch(I,"if(d<o.noise*(S.arene?34:40)&&d<bd)","if(d<o.noise*(S.arene?34:40)*(a.hu?.oreille??1)&&d<bd)")
# fights
ch(I,"function shoot(a,t,d,dt){","function shoot(a,t,d,dt){if(a.hu)return H.tire(a,t,d,dt);")
ch(I,"function fight(a,dt){const t=a.target","function fight(a,dt){if(a.hu&&mine(a))return H.combat(a,dt);const t=a.target")
ch(I,"if(grenade(a,dt))return;","if(grenade(a,dt))return;if(a.hu&&H.avant(a,dt))return;")
ch(I,"else if(a.last){a.wx=a.wz=0;a.look+=dt*1.6}","else if(a.last){a.wx=a.wz=0;if(a.hu)H.cherche(a,dt);else a.look+=dt*1.6}")
ch(I,"&&a.path===null&&!a.asked){a.look+=dt*1.6;","&&a.path===null&&!a.asked){if(a.hu)H.cherche(a,dt);else a.look+=dt*1.6;")
ch(I,"if(a.arm||!i||(a.i_ramT-=dt)<0","if(a.arm&&!a.i_mieux||!i||(a.i_ramT-=dt)<0")
ch(I,"const i=a.i_prend;a.look=","const i=a.i_prend;if(a.i_prend0!==i){a.i_prend0=i;if(!a.arm)a.i_mieux=0}a.look=")
ch(I,"function arm(a,i){","function arm(a,i){a.h_long=null;")
ch(I,"a.heal>.35&&a.reload<=0&&a.hp>25)","a.heal>.35&&a.reload<=0&&(a.hp>25||a.hu))")
# every picture
ch(I,"let turn=0;const alive=","const H=humains({S,W,ST,wall,ix,X,Z,free,linked,line,ang,way,flank,shelter,reach,fire,rival,mine,wants,c,actors});\nlet turn=0;const alive=")
ch(I,"function tick(dt){turn++;","function tick(dt){turn++;H.tick(dt);")
ch(I,"live(a,q);slipping(a);","live(a,q);if(a.hu)H.allure(a,q,near);slipping(a);")
ch(I,"a.yaw+=ang(a.look-a.yaw)*Math.min(1,q*(a.target?8:6));","if(a.hu)H.regard(a,q,near);else a.yaw+=ang(a.look-a.yaw)*Math.min(1,q*(a.target?8:6));")
ch(I,"function gaze(a,q){","function gaze(a,q){if(a.hu)return H.oeil(a,q);")
ch(I,"const clear=()=>{c.propre?.();","const clear=()=>{H.vide();c.propre?.();")
ch('regles.js',"AI.clear();AI.S.skill=1;","AI.clear();AI.S.skill=1;AI.S.hu=!survie;AI.S.neuf=(c.compte?.a.stats.parties??99)<6;")
json.dump(L,open(D+'/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0); print(len(L),'corrections')
