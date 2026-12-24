"""python3 fais_corr.py : writes corr.json (each old text found once in Base, with the earlier changes on it).
python3 fais_corr.py corps : writes corr_avec_corps.json, the same for a page where the changes of « corps » are already in: vue3.js has its 29 bones from them, so mine are left out."""
import json,os,sys
P=os.path.dirname(os.path.abspath(__file__));B=P+'/../Base/';T={};C=[];AVEC=len(sys.argv)>1
if AVEC:
    for w in sys.argv[1:]:
        for f,a,b in json.load(open(P+'/../'+w+'/corr.json',encoding='utf8')): t=T.setdefault(f,open(B+f,encoding='utf8').read());assert t.count(a)==1,(w,f,t.count(a),a[:80]);T[f]=t.replace(a,b)
def r(f,a,b):
    t=T.setdefault(f,open(B+f,encoding='utf8').read());n=t.count(a);assert n==1,(f,n,a[:100]);T[f]=t.replace(a,b);C.append([f,a,b])
F='perso.js'
r(F,"import {vif,atelier} from './eclats.js';","import {vif,atelier} from './eclats.js';\nimport {squelette,ligne,tord,humain,limite} from './squelette.js';")
r(F,"const MAX=phone?40:70,kinds={},GUN=NB-1;","const MAX=phone?40:70,kinds={},GUN=NB-1,guns={},SQ=squelette({raw,NB,D,kinds,guns,monde:W});")
r(F,"vec4 ligne(float f,float b,int r){return texelFetch(anim,ivec2(int(b)*3+r,int(f)),0);}","${ligne(typeof NOS==='undefined'?NB:NOS)}")
r(F,"m.onBeforeCompile=s=>{s.uniforms.anim={value:anim};","m.onBeforeCompile=s=>{s.uniforms.anim={value:anim};s.uniforms.pres={value:SQ.tex};")
r(F,"deep.onBeforeCompile=s=>{s.uniforms.anim={value:anim};","deep.onBeforeCompile=s=>{s.uniforms.anim={value:anim};s.uniforms.pres={value:SQ.tex};")
r(F,"dark=g[Math.min(2,g.length-1)],","dark=(humain(n)&&g.forEach(h=>tord(h)),g[Math.min(2,g.length-1)]),")
r(F,"kinds[n]={ech:G.ech??1,","kinds[n]={hum:humain(n),ech:G.ech??1,")
r(F,"const guns={};function gun(","function gun(")
r(F,"B.array[i]=a.f0;B.array[i+1]=a.f1;B.array[i+2]=a.mix;B.array[i+3]=a.pitch;","const h=a.sqS>=0,o=h&&a.sqM===1;/* near the eye: the bones of squelette.js */B.array[i]=h?-a.sqS-1:a.f0;B.array[i+1]=a.f1;B.array[i+2]=h?0:a.mix;B.array[i+3]=o?0:a.pitch;")
r(F,"D.array[i+2]=a.jambes??0;D.array[i+3]=a.recul??0;E.array[i]=a.penX??0;E.array[i+1]=a.penZ??0;","D.array[i+2]=o?0:a.jambes??0;D.array[i+3]=o?0:a.recul??0;E.array[i]=o?0:a.penX??0;E.array[i+1]=o?0:a.penZ??0;")
r(F,"far=(phone?170:320)*zoom;","far=(phone?170:320)*zoom;if(!phone)SQ.choisit(list,cam,f,zoom);")
r(F,"function step(a,dt){","function step(a,dt){a.sqdt=(a.sqdt??0)+dt;")
r(F,"own,clips:CL,","own,os:SQ.os,bouche:SQ.bouche,SQ,clips:CL,")
r(F,"if(!only)for(const a of ARMS)gun(a.n,pieces(a),a.grip);","if(!only)for(const a of ARMS)gun(a.n,pieces(a),a.grip);if(!phone)SQ.prepare();")
r(F,"function hold(a,out,bone=GUN){","function hold(a,out,bone=GUN){if(a.sqS>=0&&SQ.n-a.sqN<2)return SQ.os(a,bone,out);")
r(F,"D.array[i+2]=o?0:a.jambes??0;","D.array[i+2]=o?0:limite(a);")
# The far ones: the hips follow the look sooner, so that the chest never turns much against them.
F='ia.js'
r(F,"if(Math.abs(o)>.75)a.pivot=true;","if(Math.abs(o)>.50)a.pivot=true;")
r(F,"a.y+(a.low?.95:1.42),a.z-Math.cos(y)*.95+Math.sin(y)*-.12);","a.y+(a.low?.95:1.42),a.z-Math.cos(y)*.95+Math.sin(y)*-.12);PP.bouche?.(a,mz);")
r(F,"a.plant=ang(a.plant-o*.14);","a.plant=ang(a.plant-o*(Math.abs(o)>.8?.3:.16));")
# The body of the player in third person: the bones that share the turns, and the same arms as the others.
F='vue3.js'
r(F,"import {TENUES} from './vitrine.js';","import {TENUES} from './vitrine.js';\nimport {"+("" if AVEC else "VERS as SUITE,torsions,")+"K as MEMBRES,avec,tient} from './squelette.js';")
r(F,"bras(K.R,wR,gR,pole.set(.62,-.78,.30).applyQuaternion(ch),k);bras(K.L,wL,gL,pole.set(-.66,-.74,.06).applyQuaternion(ch),k)}","avec(R,X);st.neuf=0;tient(MEMBRES.R,wR,gR,pole.set(.60,-.90,.14).applyQuaternion(ch),st,dt,st.sr??=[0,0],.36,.18,k);tient(MEMBRES.L,wL,gL,pole.set(-.56,-.80,.06).applyQuaternion(ch),st,dt,st.sl??=[0,0],.36,.18,k)}")
if not AVEC:
  r(F,"squelette=new T.Skeleton(os,H.map(p=>new T.Matrix4().makeTranslation(-p.x,-p.y,-p.z)));","reel=b=>b>22?SUITE[b-23]:b,/* the bones that share the turn of the hands and of the arms */tors=[0,...SUITE].map(j=>{const b=new T.Bone;b.position.copy(H[j]);M.add(b);return b}),RT=SUITE.map(Q),squelette=new T.Skeleton([...os,...tors],[...H,...[0,...SUITE].map(j=>H[j])].map(p=>new T.Matrix4().makeTranslation(-p.x,-p.y,-p.z)));")
  r(F,"const b=A.os.array[i*2],e=L[A.os.array[i*2+1]],","const b=reel(A.os.array[i*2]),e=L[reel(A.os.array[i*2+1])],")
  r(F,"q2.premultiply(q1.identity().slerp(q4,.5))}","}/* the turn of the hand runs along the forearm: torsions() */")
  r(F,"os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}","os[i].quaternion.copy(R[i]);Rb[i].copy(R[i])}torsions(R,RT).forEach((q,i)=>{tors[i+1].position.copy(X[SUITE[i]]);tors[i+1].quaternion.copy(q)});")
N=P+'/'+('corr_avec_'+'_'.join(sys.argv[1:]) if AVEC else 'corr')+'.json';json.dump(C,open(N+'.n','w',encoding='utf8'),ensure_ascii=False,indent=0);os.replace(N+'.n',N);print(len(C),'corrections',os.path.basename(N))
