"""python3 fais_corr.py : écrit ../corr.json ; chaque ancien texte doit être trouvé UNE fois dans v26/Final26."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';J=S+'v27/tir/'
R=[
["jeu.js","if(side<0)wait2=a.wait;else wait=a.wait;","/* the part of the picture already gone counts for the next round: the same rate on every screen */if(side<0)wait2=a.wait;else wait=a.wait+(a.auto&&held?Math.max(-.034,Math.min(0,wait)):0);"],
["jeu.js","import {ressenti,OUVRE} from './tir_main.js';","import {ressenti,OUVRE,famille} from './tir_main.js';import {recul,reticule} from './tir_recul.js';"],
["jeu.js","back={x:0,y:0}","back={x:0,y:0};let gach=0"],
["jeu.js","function shoot(side=1){","const RE=recul(back),CX=reticule($('viseur')),ecart=()=>(1-aim)*arm.wide+Math.hypot(speed.x,speed.z)*.0016*(1-.6*aim)*(BR.G.survie?1:BR.EF.marche(MV.on||!ground,aim))+(arm.shot?(arm.spread??0)*(1-.35*aim):0);function shoot(side=1){"],
["jeu.js","pitch=Math.min(1.5,pitch+up);yaw+=sway;back.y+=up*.42;back.x+=sway*.35;","const vif_=RE.coup(famille(a),up,sway,a.wait);pitch=Math.min(1.5,pitch+up*vif_);yaw+=sway*vif_;CX.coup(a.auto?.45:1);"],
["jeu.js","TI.coup(a,side,aim,up,sway)","TI.coup(a,side,aim,up*vif_,sway*vif_)"],
["jeu.js","{const k=Math.min(1,dt*7);pitch=clamp(pitch-back.y*k,-1.5,1.5);yaw-=back.x*k;back.y*=1-k;back.x*=1-k}","if(!RL?.vu){if(mode==='sol'){const o=RE.image(dt,pitch,yaw);pitch=o.p;yaw=o.y}else{RE.zero();back.x=back.y=0}}"],
["jeu.js","wait2-=dt*qk;if(a.spin){","wait2-=dt*qk;/* a click a moment too early is kept: it goes off as soon as the weapon is ready, never sooner */if(fire&&!held&&!a.auto&&!a.two&&!a.spin&&a.ammo>0&&(wait>0||swap>0)&&mode==='sol')gach=.16;else gach=Math.max(0,gach-dt);if(a.spin){"],
["jeu.js","else if(go&&fire&&wait<=0&&(a.auto||!held))shoot()}}held=fire;","else if(go&&wait<=0&&(fire&&(a.auto||!held)||gach>0)){gach=0;shoot()}}}held=fire;"],
["jeu.js","$('viseur').className=ride?.kind==='helico'?'canon':'';","$('viseur').className=ride?.kind==='helico'?'canon':'';CX.image(dt,opt.viseurT,armed,armed?ecart():0,fov,innerHeight);"],
["tir_main.js","let feu=0,feuT=.04,","let vif=false,roul=0,feu=0,feuT=.04,"],
["tir_main.js","flash.material.uniforms.g.value=R()*6.283;flash.visible=true;","flash.material.uniforms.g.value=R()*6.283;flash.visible=true;vif=!CAL;"],
["tir_main.js","feu-=dt;const on=feu>0&&armed;","/* the first picture has the whole flame, whatever the machine; then it dies fast */if(vif)vif=false;else feu-=dt;const on=feu>0&&armed;"],
["tir_main.js","const u=clamp(feu/feuT,0,1);flash.material","const u=Math.pow(clamp(feu/feuT,0,1),1.4);flash.material"],
["tir_main.js","d=dt*r/2.35;s=s<q?Math.min(q,s+d):Math.max(q,s-d);","d=dt*r/2.35;/* it goes down a little faster than it came up */s=s<q?Math.min(q,s+d):Math.max(q,s-d*1.25);"],
["tir_main.js","k_.pas(dt);e_.pas(dt);o_.pas(dt);","k_.pas(dt);e_.pas(dt);o_.pas(dt);/* the eye leans with each stride, more when one sprints; never on the sights, and the middle of the picture does not move */{const q=mode==='sol'&&c.sol&&!c.MV?.on&&!CAL?Math.min(1,Math.hypot(c.speed.x,c.speed.z)/6)*opt.balance*(1-.93*aim):0;roul+=(Math.sin(c.bob||0)*(.0032+.0058*(run??0))*q-roul)*(1-Math.exp(-dt*20))}"],
["tir_main.js","get roulis(){return e_.x[0]}","get roulis(){return e_.x[0]+roul}"],
["tir_main.js",".34+.16*q.n*(1+i*.4),.34*q.n",".50+.24*q.n*(1+i*.4),.34*q.n"],
["tir_main.js","glow.intensity=feuL*u}","glow.intensity=feuL*u*(1-.35*aim)}"],
["jeu.js","glow.position.copy(Number.isFinite(t1.x+t1.y+t1.z)?t1:e)","glow.position.copy(Number.isFinite(t1.x+t1.y+t1.z)?t1:e);/* on the sights the light goes ahead of the weapon: it lights the walls, not the glass one looks through */if(aim>.05)glow.position.addScaledVector(t2.set(0,0,-1).applyQuaternion(camera.quaternion),1.1*aim)"],
]
ko=0;T={}
for f,a,b in R:
    t=T.setdefault(f,open(S+'v26/Final26/'+f,encoding='utf8').read())
    if t.count(a)!=1:ko+=1;print('KO',f,t.count(a),a[:90]);continue
    T[f]=t.replace(a,b)
open(J+'corr.json','w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in R)+'\n]\n');print(len(R),'textes,',ko,'ratés')
