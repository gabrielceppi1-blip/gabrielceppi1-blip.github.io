# ---------- 1. Maps ----------
# the body, for everybody and everywhere: never more than 15 cm at a time, and never thrown to the other side of a wall or of a roof
C('jeu.js', "body.translate(t1.copy(speed).multiplyScalar(dt));for(let i=0;i<3;i++)if(!collide())break;if(blocked&&was", "avancee(dt);if(blocked&&was")
C('jeu.js', "function collide(){let any=false;W.touch(body,(n,d,o)=>{any=true;", """/** The way of one picture, never more than 15 cm at a time: a slow machine (30 or 40 pictures a second) went through thin walls. And whoever a corner throws further than he was going stays where he was: that is how one fell through a roof or came into a shut house. */
let refus=0,pousse=false,reste=0;const profond=()=>{let d=0;W.touch(body,(n,e)=>{if(n.y<.45&&e>d)d=e});return d};
function avancee(dt){const p=body.start,ns=clamp(Math.ceil(speed.length()*dt/.15),1,5),q=dt/ns;for(let i=0;i<ns;i++){const x=p.x,y=p.y,z=p.z,h=body.end.y-y,va=(X,Y,Z)=>{p.set(X,Y,Z);body.end.set(X,Y+h,Z)},pas=v=>{body.translate(v);for(let j=0;j<3;j++)if(!collide())return 0;return profond()};pousse=false;const L=Math.hypot(speed.x,speed.z)*q+.3,B=Math.max(0,-speed.y)*q+.35,r=pas(t1.copy(speed).multiplyScalar(q));if(pousse||Math.hypot(p.x-x,p.z-z)<=L&&p.y-y>=-B&&(r<.1||r<reste+.02)){refus=0;reste=r;continue}
  const X=p.x,Y=p.y,Z=p.z;va(x,y,z);if(++refus>8&&profond()>.12){/* born inside a thing: he may come out of it */refus=0;reste=r;va(X,Y,Z);return}
  speed.x=speed.z=0;blocked=true;const v=Math.min(0,speed.y)*q;pas(t1.set(0,v,0));if(Math.hypot(p.x-x,p.z-z)>.3||p.y-y<v-.35){va(x,y,z);speed.y=0;ground=true}return}}
function collide(){let any=false;W.touch(body,(n,d,o)=>{any=true;if(o.wagon||W.movers.includes(o))pousse=true;""")

# Dépôt 9: between the racks of the two sheds one fell from the top (3,7 m) into a shaft half a metre wide and stayed there: a lid under the top boards
C('monde.js', "  let r=0;const lo=v3(1e9,1e9,1e9),hi=v3(-1e9,-1e9,-1e9),q=v3();", """  if(COUVERCLE[a.name]){const L=[];for(const[x0,z0,x1,z1,h]of COUVERCLE[a.name])L.push(x0,h,z0,x0,h,z1,x1,h,z1,x0,h,z0,x1,h,z1,x1,h,z0);const m=new Float32Array(o.f.length+L.length);m.set(o.f);m.set(L,o.f.length);yield;o=yield*Solid.doux(m)}
  let r=0;const lo=v3(1e9,1e9,1e9),hi=v3(-1e9,-1e9,-1e9),q=v3();""")
C('monde.js', "/** What is seen more than a hand away from all that stops. */", "/** Lids on gaps where one fell without a way out: [x0, z0, x1, z1, height] in the frame of the object. */\nconst COUVERCLE={depot:[[-12.9,-.1,-5,3.9,3.42],[5,-.1,12.9,3.9,3.42]]},/** Rough boxes that stood out of what one sees (the racks of the sheds: 1.05 m of invisible wall at each end; wardrobes: 30 cm; a cupboard: 1 m): [axis, where it was, where it is seen, low and high of the two other axes]. */RETOUCHE={stere:[[0,1.64,1.3,-1,1,-1,1],[0,-1.64,-1.3,-1,1,-1,1]],depot:[[2,-1.1,-.05,-13,13,.05,3.9],[2,4.1,3.06,-13,13,.05,3.9]],cabane:[[2,-1.58,-1.88,-.3,.8,.1,2.5]],baraque:[[2,-1.61,-1.9,1,2.2,.1,2.5]],cabane_tole:[[2,-.91,-1.2,-.3,.7,.4,2.6]],cabanon:[[2,-1.41,-1.68,-.9,.2,.6,2.8]],residence:[[0,4.26,5.25,-2.9,-1.7,.1,2.2],[1,2.09,.97,4.2,5.7,-2.9,-1.7]]},retouche=(n,q)=>{for(const[a,v,w,l0,l1,m0,m1]of RETOUCHE[n]){const o=a?q.x:q.z,h=a===1?q.z:q.y;if(Math.abs(q.getComponent(a)-v)<.02&&o>l0&&o<l1&&h>m0&&h<m1){q.setComponent(a,w);return}}};\n/** What is seen more than a hand away from all that stops. */")
# births: more places looked at, and when everything is seen, the one that the fewest see
C('modes.js', "let L=[];for(let i=0;i<46;i++){const p=pick(cells);", "let L=[];for(let i=0;i<110;i++){const p=pick(cells);")
C('modes.js', "for(const[,p]of L.slice(0,8)){const q={x:p.x,y:p.y??W.floor(p.x,p.z,20),z:p.z,eye:1.5};if(!E.some(a=>Math.hypot(a.x-p.x,a.z-p.z)<45&&AI.sight(a,q)))return p}return L[0]?.[1]??", "let moins=null,mn=99;for(const[,p]of L.slice(0,30)){const q={x:p.x,y:p.y??W.floor(p.x,p.z,20),z:p.z,eye:1.5},n=E.reduce((s,a)=>s+(Math.hypot(a.x-p.x,a.z-p.z)<45&&AI.sight(a,q)?1:0),0);if(!n)return p;if(n<mn){mn=n;moins=p}}return moins??")

# houses shut for everybody on the small maps of the matches: all that one sees of their walls stops the body (one climbed in by a window of the first floor and stayed inside)
C('monde.js', "function*formes(a){const c=a.col;if(!c.n)return null;if(solid[a.name])return solid[a.name];const v=a.plein===1?null:skinOf(", "function*formes(a,clos){const c=a.col,cle=clos?a.name+'*':a.name;if(!c.n)return null;if(solid[cle])return solid[cle];const v=clos?skinOf(a.name,BRUT):a.plein===1?null:skinOf(")
C('monde.js', "return solid[a.name]={o,r,lo:lo.y,hi:hi.y,box:new T.Box3(lo,hi)}}", "return solid[cle]={o,r,lo:lo.y,hi:hi.y,box:new T.Box3(lo,hi)}}")
C('monde.js', "async function octreeDoux(a){const g=formes(a);", "async function octreeDoux(a,clos){const g=formes(a,clos);")
C('monde.js', "const col=cols[n]??=await octreeDoux(a),k=", "const shut=petite&&closes&&a.ferme&&L.some(m=>closes(m[0],-m[1])<4),col=cols[shut?n+'*':n]??=await octreeDoux(a,shut),k=")
C('monde.js', "let doors=[],petite=false;", "let doors=[],petite=false,closes=null;/* how far up the walls of a shut house matter */const c_bas=o=>{let y=1e9;for(let i=1;i<o.f.length;i+=3)y=Math.min(y,o.f[i]);return Math.max(y,-1)+6.5};")
C('monde.js', "const I=NAT.bois(m,terrain,r);await build(I);", "const I=NAT.bois(m,terrain,r);closes=!m.K.zom&&!m.K.esc&&m.edge;await build(I);closes=null;")
C('monde.js', "exact=v&&EXACT.test(a.name)", "exact=v&&!clos&&EXACT.test(a.name)")
C('monde.js', "yield*missing(o,v.f,more,a);yield;", "yield*missing(o,v.f,more,a,...(clos?[.1,.05,c_bas(o)]:[]));yield;")
C('monde.js', "function*missing(o,f,out,a){", "function*missing(o,f,out,a,petit=8e-4,pres=.13,haut=1e9){")
C('monde.js', "if(N.length()<8e-4||", "if(N.length()<petit||A.y>haut&&B.y>haut&&C.y>haut||haut<1e9&&Math.abs(N.y)>.7*N.length()||")
C('monde.js', "return only?new Solid(f,true):a.vue=new Solid(f,true)}", "return only?only.brut?{f}:new Solid(f,true):a.vue=new Solid(f,true)}/* only the triangles, nobody aims at them */const BRUT=Object.assign(['near','abri'],{brut:1});")
C('monde.js', ".flatMap(l=>a.parts[l]??[]).filter(p=>!p.geo&&!CLEAR.test(p.m)),", ".flatMap(l=>a.parts[l]??[]).filter(p=>!p.geo&&(!CLEAR.test(p.m)||only?.brut&&/^Vitrage/.test(p.m))),")
C('monde.js', "q.set(f[i+k*3],f[i+k*3+2],-f[i+k*3+1]);q.toArray(g,n+k*3)});", "q.set(f[i+k*3],f[i+k*3+2],-f[i+k*3+1]);if(RETOUCHE[a.name])retouche(a.name,q);q.toArray(g,n+k*3)});")
C('monde.js', "if(!o.near(P,.13)&&++k>2)break}", "if(!o.near(P,pres)&&++k>2)break}")
# ---------- 4. The screen ----------
C('modes.js', "$('tableau').style.display=c.tab()||V.phase==='bilan'?'block':'none'}", "const tb=c.tab()||V.phase==='bilan';$('tableau').style.display=tb?'block':'none';document.body.classList.toggle('scores',tb)}")
C('modes.js', "document.body.classList.remove('dur','oeil');", "document.body.classList.remove('dur','oeil','scores');")
C('modes.js', "body.arene #zone,body.arene #vivants,", "/* nothing under the scores */body.scores :is(#morts,#journal,#reperes,#viseur){visibility:hidden!important}body.arene #zone,body.arene #vivants,")
# starts and bomb sites that stood in a shut house: the second start of the factory was inside the workshop, site A of the sawmill and of the farm inside a shut barn
C('cartes.js', "A:[-6,-30],B:[4,32],sites:[[-33,8],[32,-2]]", "A:[-6,-30],B:[12,32],sites:[[-33,8],[32,-2]]")
C('cartes.js', "A:[-2,-31],B:[4,32],sites:[[-15,14],[21,4]]", "A:[-2,-31],B:[4,32],sites:[[-21.8,16.6],[21,4]]")
C('cartes.js', "A:[4,-31],B:[-4,31],sites:[[-20,14],[22,9]]", "A:[4,-31],B:[-4,31],sites:[[-12.5,14],[22,9]]")
# ---------- 2. Infecté: the balance tried by the workshop « gilet », measured here ----------
L += [tuple(x) for x in json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v191/gilet/log/infecte_a_essayer.json', encoding='utf8'))]
# « Encore une » (key N, Y on a gamepad) at the end of every match of the small maps, not only after an escarmouche
C('jeu.js', "?/tournoi/i.test(t.mode)?'tournoi':'esc':'';const mn=", "?/tournoi/i.test(t.mode)?'tournoi':'esc':MODES.find(m=>t.mode?.startsWith(m.t))?.id??'';const mn=")
C('modes_plus.js', "1.5,.62,1.2,2.2,1.5,2,2,3];", "1.5,.62,1.2,4,2,2.5,2,2];")
C('modes_plus.js', " for(const a of bots())if(a.arm&&!a.rec?.inf){if(a.reload>0){", " /* an infected who does not get anywhere (once in fifteen matches the first one did, and nothing happened) starts again from elsewhere */for(const a of bots())if(a.rec?.inf&&V.phase==='jeu'){const q=a.fige??={x:a.x,z:a.z,t:0};if(Math.hypot(a.x-q.x,a.z-q.z)>2.5||[AI.player,...AI.actors].some(b=>b.alive&&b.team!==a.team&&Math.hypot(b.x-a.x,b.z-a.z)<3.5)){q.x=a.x;q.z=a.z;q.t=0}else if((q.t+=dt)>10){const p=o.birth(a.team,false);if(p){a.x=p.x;a.z=p.z;a.y=a.sol=o.under(p);a.path=null;a.slip=null}V.figes=(V.figes??0)+1;q.t=0}}\n for(const a of bots())if(a.arm&&!a.rec?.inf){if(a.reload>0){")
