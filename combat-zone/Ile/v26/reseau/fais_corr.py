"""Writes corr.json: [file, exact text found once in Final25, new text]. Nothing is written when a text does not fit."""
import json,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';B=S+'v25/Final25/';L=[];mal=0
def c(f,o,n):
    global mal
    k=open(B+f,encoding='utf8').read().count(o)
    if k!=1:mal+=1;print('PAS UNE FOIS',f,k,o[:110])
    L.append([f,o,n])
R='reseau.js';E='echauffe.js'
# ---------- coming in by the code after the start ----------
c(R," if(R.etat==='partie'||R.etat==='compte'&&R.force)return bye('partie');if(!roomy())return bye('plein');"," /* a room with a code stays open: whoever comes before the plane has left joins the warm-up; later he waits in the room for the next match */const cours=R.etat==='partie';if(!R.prive&&(cours||R.etat==='compte'&&R.force))return bye('partie');if(R.prive?R.J.length>=MAX:!roomy())return bye('plein');")
c(R,"hubb.send({k:'bienvenue',p:pid},link);","hubb.send({k:'bienvenue',p:pid,l:cours?1:0},link);")
c(R,"if(R.J.length>=MAX&&!R.prive){hubb.shutDoor()}}","if(R.J.length>=MAX&&!R.prive){hubb.shutDoor()}if(cours)rejoint(R.J.find(j=>j.pid===pid))}\n/** Host: he has come in while a match runs. Before the plane he is one of us at once, and we wait for his map (90 s at most); after it he stays in the room. Against the dead he comes in at any time. */\nfunction rejoint(j){const m=N.mode,n0=N.crew.length,Z=g.BR.G,mort=m==='survie'&&Z.on&&Z.survie&&!N.ech&&!g.film?.()&&!g.BR.EX.S.on&&!g.BR.GF.S.on&&!(Z.dead&&R.solo),tot=N.on&&N.ech===1&&/^(duo|trio)$/.test(m);if(!mort&&!tot||n0>=MAX){(Z.on?t=>g.BR.shout(t,5):t=>crie(t,5))(j.nom+' attend dans la salle, pour la prochaine partie');return}\n /* against the dead one comes in whenever one wants; whoever had begun alone is not alone any more */if(!N.on){ids.clear();told.clear();CLK.clear();N.others=[];N.crew=N.crew.filter(c=>!c.pid);N.guet=0;N.seul=N.roster=R.solo=coming=false;t0=0;VT.neuf();N.on=true}\n const n=N.match,r=R,k=n0+1,q={pid:j.pid,nom:j.nom,te:j.te||''};if(tot&&k>2)R.mode=N.mode=k>3?'duo':'trio';hubb.send({k:'plus',x:n,m:N.mode,q:[q.pid,q.nom,q.te]},crewLinks());N.crew.push(q);j.la=true;j.ici=false;if(!coming)friend(q);hubb.send({k:'go',m:N.mode,e:tot?1:0,d:N.dur?1:0,c:N.carte,x:n,b:R.bots,L:N.crew.map(c=>[c.pid,c.nom,c.te||''])},j.link);\n if(mort){g.BR.shout(j.nom+' arrive dans la partie',4);if(R.bots)g.BR.SV.recruit?.(Math.min(R.bots,MAX-N.crew.length));publish();return}(need??=new Set).add(j.pid);setTimeout(()=>{if(R===r&&N.ech===1&&N.match===n&&need?.delete(j.pid))ripe()},90000);ripe();publish()}")
c(R,"R={host:false,me:o.p,etat:'salon',prive:","R={host:false,me:o.p,out:!!o.l,etat:o.l?'partie':'salon',prive:")
c(R,"r.k&&r.e!=='partie'&&!(N.seul","r.k&&(r.e!=='partie'||R.out&&!N.on)&&!(N.seul")
c(R,"if(R.etat!=='partie')R.out=false;publish();if(R.ami","if(R.etat!=='partie')R.out=false;if(N.on&&g.BR.G.on)for(const j of R.J)if(j.pid!==R.me&&!j.la&&avant_&&!avant_.has(j.pid))crie(j.nom+' attend dans la salle, pour la prochaine partie',5);publish();if(R.ami")
c(R,"Object.assign(R,{etat:r.e,prive:!!r.p,","const avant_=R.J.length?new Set(R.J.map(j=>j.pid)):null;Object.assign(R,{etat:r.e,prive:!!r.p,")
c(R,"'encore','vote','voix','elu','arrive','vol']);","'encore','vote','voix','elu','arrive','vol','plus']);")
c(R,"  case'vol':if(N.on&&N.ech&&o.x===N.match){","  case'plus':if(N.on&&(N.ech||N.mode==='survie')&&o.x===N.match&&Array.isArray(o.q)&&!N.crew.some(c=>c.pid===o.q[0])){const q={pid:o.q[0]|0,nom:clean(o.q[1]),te:mot(o.q[2])};N.crew.push(q);N.mode=o.m;if(!coming)friend(q)}break;\n  case'vol':if(N.on&&N.ech&&o.x===N.match){")
c(R,"function retire(pid,why){const a=body(pid);","function retire(pid,why){const a=body(pid);CLK.delete(pid);")
# alone with an open room: the warm-up too, so that the friends who come late find it
c(R,"const tot=!!g.ech&&need.size>0&&/^(duo|trio)$/.test(m);","const tot=!!g.ech&&(need.size>0||R.prive&&!!R.code)&&/^(duo|trio)$/.test(m);")
c(R," if(!need.size){need=null;enter();return}if(tot){avant();return}"," if(tot){avant();return}if(!need.size){need=null;enter();return}")
c(R,"tombe:by=>N.died(by),vol,la(){","tombe:by=>N.died(by),vol,/* nobody else yet: the clock may wait for me */seul:()=>N.host&&N.crew.length<2,code:()=>R?.prive&&R.code&&N.crew.length<MAX?R.code:'',la(){")
c(R,"j.la&&r.etat==='partie'?'en jeu':","j.la&&R?.etat==='partie'?'en jeu':")
c(R,"message:last,libre:MAX,hote:false};","message:last,libre:MAX,hote:false,attend:false};")
c(R,":r.message,libre:MAX-J.length,hote:r.host}}",":r.message,libre:MAX-J.length,hote:r.host,attend:!!r.out&&r.etat==='partie'}}")
c(R,"'Leur partie continue. Tu pourras rejouer avec eux quand elle sera finie.'","'Leur partie est en cours. Reste ici : tu joueras avec eux à la prochaine.'")
c(R,"   else if(chosen&&!me?.pret)h+=","   else if(r.attend)h+=`<section class=\"ok\"><h2>${chosen??'Leur partie est en cours'}</h2><p>Ils jouent en ce moment. Reste ici : tu joueras avec eux à la prochaine partie.</p></section></div>`;\n   else if(chosen&&!me?.pret)h+=")
c(R,"   h+=line(r.etat==='partie'?'':r.message)","   h+=line(r.etat==='partie'||r.attend?'':r.message)")
c('salon.js',"const T=r.etat==='recherche'?","const T=r.attend?'Ils jouent en ce moment':r.etat==='recherche'?")
c('salon.js',"L:[r.etat!=='recherche'&&['pret',","L:[r.etat!=='recherche'&&!r.attend&&['pret',")
c(E,"E.attend=t=>{E.att=t};","E.attend=t=>{E.att=t;if(t&&E.on&&E.fin!==Infinity)E.fin=now()+1e7};")
c(E,"if(!E.A&&(c.dehors()||document.hidden)){","if((!E.A||!E.att&&E.A.seul?.())&&(c.dehors()||document.hidden)){")
c(E,"q(t5,now()<motT?mot:'');","{const k=now()<motT?'':E.A?.code?.();q(t5,now()<motT?mot:k?'Code pour tes amis : '+k:'')}")
# ---------- a cut of a few seconds ----------
# whoever was standing when his line went dumb may come back: those who lie on the ground do not lose the match before it is known that he is gone (45 s at most)
c(R,"if(!a.muet&&d>(a.venu?6000:N.ech?9e9:25000)){a.muet=true;","if(!a.muet&&d>(a.venu?6000:N.ech?9e9:25000)){a.muet=true;a.tenait=a.alive&&a.venu?n:0;")
c(R,"(N.guest&&!a.pid?'on attend encore un peu…':'tu continues sans lui')","(N.guest&&!a.pid||g.BR.G.dead>1e6?'on attend encore un peu…':'tu continues sans lui')")
c(R,"pending:{get:()=>N.others.some(a=>a.pend)},","pending:{get:()=>N.others.some(a=>a.pend)},/* somebody who was up says nothing any more, and may be back in a moment */espoir:{get:()=>N.others.some(a=>a.muet&&a.tenait&&performance.now()-a.tenait<45000)},")
# he whose line was lost learns how to come back
c(R,",was=N.on,ech=N.ech;N.ech=0;hostLink=0;R=null;hubb.reset();",",was=N.on,ech=N.ech,code=R.prive&&R.code||'';N.ech=0;hostLink=0;R=null;hubb.reset();")
c(R,"}else{last=t;publish()}}\n// ---------- The room","}else{last=t+(was&&code&&/^Connexion/.test(t)?' Pour le retrouver, rejoins avec le code '+code+'.':'');publish()}}\n// ---------- The room")
c('regles.js',"&&G.lie<=0){G.lost=","&&G.lie<=0&&!c.net.espoir){G.lost=")
# a map that does not come: the others must know it, and nobody stays between two chairs
c('jeu.js',"MENU.wait(false);MENU.dit?.(coupee(e))}","MENU.wait(false);try{NET.lache()}catch{}MENU.dit?.(coupee(e))}")
c('jeu.js',"zmaps:()=>ZOM.map(k=>k.id),","zmaps:()=>ZOM.map(k=>k.id),film:()=>CINE.on,")
if mal:sys.exit(1)
json.dump(L,open(os.path.dirname(os.path.abspath(__file__))+'/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'corrections')
