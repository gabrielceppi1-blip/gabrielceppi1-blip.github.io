"""python3 fais_corr.py : corr.json of this folder; every old text found once in Final26 (with the ten weapons) and in v25/Final25 (without them)."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';B=[S+'v26/Final26/',S+'v25/Final25/'];C=[]
def c(f,o,n):C.append([f,o,n])
F='fusils.js'
c(F,"import {plus} from './forge.js';","import {plus} from './forge.js';\nimport {tient,allonge,recolle,BOUT,loin} from './montures.js';")
c(F,"...a.opt?[/_lunette$/.test(a.opt)?[a.opt]:[a.opt,0,a.rail[1],-a.rail[0]]]:[]];","...a.opt?/_lunette$/.test(a.opt)?[[a.opt]]:(q=>q?[[a.opt,0,q.y,-q.x],...q.m?[[q.m]]:[]]:[[a.opt,0,a.rail[1],-a.rail[0]]])(tient(a,'o',PARTS[a.opt]?.vu||a.opt)):[]]);")
c(F,"poignee_angle:{t:'Poignée inclinée',p:'dessous',lv:4,","poignee_angle:{t:'Poignée inclinée',p:'dessous',lv:4,vu:'mt_angle',")
c(F,"bipied:{t:'Bipied',p:'dessous',lv:8,","bipied:{t:'Bipied',p:'dessous',lv:8,vu:'mt_bipied',")
c(F,"export const pieces=a=>[[a.m],...(a.autour??[]).map(k=>[k]),","export const pieces=a=>loin([[a.m],...(a.autour??[]).map(k=>[k]),")
# the pieces are put on what holds them
c(F,"(a.so&&PARTS[k]?.p==='optique'?a.so:a.o).add(o)","(a.so&&(PARTS[k]?.p==='optique'||/^mt_.*_o$/.test(k))?a.so:a.o).add(o)")
c(F,"o.visible=true;at(o,p).scale.setScalar(s);return o};\n","o.visible=true;at(o,p).scale.setScalar(s);return o},cale=(c,k,s)=>{const q=tient(a,c,k,s);if(q?.m)show(q.m,[0,0]);return q};\n")
c(F,"h=a.rail[1];show(op,/_lunette$/.test(op)?[0,0]:[a.rail[0],h],s);const y0=/_lunette$/.test(op)?.034:h,x0=/_lunette$/.test(op)?.04:a.rail[0];","lu=/_lunette$/.test(op),q_=lu?null:cale('o',PARTS[op].vu||op,s),h=q_?q_.y:a.rail[1];show(op,lu?[0,0]:[q_?q_.x:a.rail[0],h],s);if(op==='opt_x6')show('mt_semelle',[q_?q_.x:a.rail[0],h],s);const y0=lu?.034:h,x0=lu?.04:q_?q_.x:a.rail[0];")
c(F,"if(a.set.laser)show('laser',a.small?[a.side[0],a.side[1]]:[a.side[0],a.side[1]+.004],a.small?1:.86).position.x=a.side[2]?a.side[2]+.008:0;","if(a.set.laser){const s=a.small?1:.86,q=cale('l','lampe',s);show('laser',q?[q.x,q.y]:a.small?[a.side[0],a.side[1]]:[a.side[0],a.side[1]+.004],s).position.x=q?q.z:a.side[2]?a.side[2]+.008:0}")
c(F,"if(a.set.dessous)show(a.set.dessous,a.under,a.set.dessous==='poignee_courte'?.72:1);","const sd=a.set.dessous,U_=sd&&cale(sd==='bipied'?'b':'d',PARTS[sd].vu||sd,sd==='poignee_courte'?.72:1),U=U_?[U_.x,U_.y]:a.under;if(sd)show(sd,U,sd==='poignee_courte'?.72:1);")
c(F,"a.mo.userData.y=g?(a.well[1]+.10)*-.34*(a.small?.1:1)*.0:0}","a.mo.userData.y=0;if(!own||a.n==='M249'){const b=RC.FICHE?.[a.n]?.bas;if(b!==undefined)allonge(a.mo,b,a.mo.scale.x,a.mo.scale.y)}}")
c(F,"['poing',a.under[0],a.under[1]-.055,.018]","['poing',U[0],U[1]-.055,.018]")
c(F,"['poing',a.under[0],a.under[1]-.038,.018]","['poing',U[0],U[1]-.038,.018]")
c(F,"['garde',a.under[0]-.01,a.under[1]-.008,.026]","['garde',U[0]-.006,U[1]-.030,.012]")
# the fingers of the left hand leave the lamp alone
c(F,"[how,lx,ly,lr]=L;","[how,lx0,ly,lr]=L,lp=how==='garde'&&L===a.hand&&a.side[2]&&a.set.laser?a.fit.laser.position:null,lx=lp&&Math.abs(-lp.z-lx0)<.074?lx0+(-lp.z>lx0?Math.max(-.034,-lp.z-.074-lx0):Math.min(.034,-lp.z+.074-lx0)):lx0;")
c(F,"beam.position.set(a.side[2]?a.side[2]+.022:0,a.side[1]+(a.side[2]?0:-.014),-a.side[0]-.03);","{const l=a.fit.laser.position;beam.position.set(a.side[2]?l.x+.014:0,l.y+(a.side[2]?0:-.014),l.z-.03)}")
c('recharges.js',"if(!own)return{jumeau,coupe(){}","if(!own)return{jumeau,FICHE,coupe(a){for(const k of a.autour??[])a.o.add(single(k))}")
c('etabli.js',"rayon.position.set(a.side[2]?a.side[2]+.022:0,a.side[1]+(a.side[2]?0:-.014),-a.side[0]-.03);","{const l=a.fit.laser.position;rayon.position.set(a.side[2]?l.x+.014:0,l.y+(a.side[2]?0:-.014),l.z-.03)}")
c(F,"a.opts={};a.kind='';bore(a);","a.opts={};a.kind='';recolle(a);bore(a);")
c(F,"y=MZ[0]-(k?.012:.03);show(mu,[y,MZ[1]],s);","B_=BOUT[a.n],y=(B_?B_[0]+(a.kind?a.longer:0):MZ[0])-(k?.012:.03);show(mu,[y,B_?B_[1]:MZ[1]],s).position.x=B_?B_[2]:0;")
for b in B:
    T={}
    for f,o,n in C:
        t=T.setdefault(f,open(b+f,encoding='utf8').read());assert t.count(o)==1,(b[-10:],f,t.count(o),o[:90]);T[f]=t.replace(o,n)
json.dump(C,open(S+'v26/poignees/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(len(C),'corrections')
