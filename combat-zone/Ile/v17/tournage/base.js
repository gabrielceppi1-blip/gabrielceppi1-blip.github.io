// Three enemies left, the player on his feet where the zone ends; then the last one falls. A.x A.z: where; A.amis: friends.
const W=cz.W,AI=cz.AI,B=cz.BR,G=B.G,FV=B.FV,x=A?.x??93,z=A?.z??229,j=AI.nearFree(x,z),X=AI.X(j),Z=AI.Z(j);
cz.C.a.nom=A?.nom??'Gabriel';cz.C.a.tenue=A?.tenue??'ombre';cz.C.a.xp=A?.xp??9200;
G.zone={x,z,r:22};G.next=null;G.end=true;G.phase=5;G.t=A?.t??1122;G.kills=A?.kills??11;G.degats=A?.degats??2384;G.hp=100;G.armor=100;
cz.go(X,W.floor(X,Z,W.terrain(X,Z)+2),Z);cz.look(.4,-.05);
AI.actors.length=0;const k=[];for(let i=0;i<3;i++){const g=1.1+i*.5,r=[13,24,36][i];let q=AI.nearFree(X+Math.sin(g)*r,Z+Math.cos(g)*r);const a=AI.add(['soldat','soldat2','raid'][i],{x:AI.X(q),z:AI.Z(q),y:W.floor(AI.X(q),AI.Z(q),W.terrain(AI.X(q),AI.Z(q))+2),yaw:g,look:g,team:'b'+i,name:['Rocher','Loup-Gris','Mistral'][i],hp:100,armor:0,max:100,sure:.1,brain(){}});AI.arm(a,i);k.push(a)}
if(A?.amis){G.duo=true;const a=AI.add('soldat2',{x:X+2,z:Z+1,y:W.floor(X+2,Z+1,W.terrain(X,Z)+2),yaw:0,team:0,ally:true,name:'Nadia',hp:100,armor:50,brain(){}});AI.arm(a,1);G.mate=a}
G.safe=1e9;window.K_=k;window.rejoue=async()=>{if(FV.S.on){calm(0);FV.stop();await new Promise(q=>setTimeout(q,3400))}const v=K_[0];if(!AI.actors.includes(v))AI.actors.push(v);v.dead=0;v.alive=false;cz.PP.play(v,'mort2',1.15,true);v.mix=1;G.kills=12;G.degats=2384;G.t=1122;FV.joue()};
for(let i=0;i<70;i++){go(.12);await new Promise(q=>setTimeout(q,18))}const r=[FV.todo,!!FV.st?.pret,!!FV.st?.man];AI.damage(K_[2],999,AI.player);AI.damage(K_[1],999,AI.player);go(.3);AI.damage(K_[0],999,AI.player,true);cz.tick(1/30);const P=FV.st.P;return[...r,'pret',FV.S.on,'lieu',Math.round(P.x),Math.round(P.z),'clair',+P.clair.toFixed(1),'long',+P.long.toFixed(1)]
