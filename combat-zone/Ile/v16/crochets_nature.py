# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys,os; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
def cut(p,start,end,new):
    """From one mark to the next: the old ground and the old grass are long lines of mine."""
    s=open(p,encoding='utf8',newline='').read(); assert s.count(start)==1,(start,s.count(start)); a=s.index(start); b=s.index(end,a); open(p,'w',encoding='utf8',newline='').write(s[:a]+new+s[b:])
M=R+'monde.js'
cut(M,"ground.onBeforeCompile=s=>{","let chunks=[];","NAT.sol(ground);\n")
cut(M,"let blades;function grass(count,size){","const eye={value:v3()};","let blades;const grass=(n,l)=>{blades=NAT.grass(n,l,eye)};\n")
ed(M,[
 ("import {plan} from './cartes.js';","import {plan} from './cartes.js';\nimport {nature} from './nature.js';"),
 ("const [sol,ombre,herbe,herbe2,terre,sable,roche,terreN]=","const [sol,ombre,terre,roche]="),
 ("tex('sol_herbe.webp',1),tex('sol_herbe2.webp',1),",""),("tex('sol_sable.webp',1),",""),(",tex('sol_relief.webp',0,{full:1})",""),
 ("uHaut={value:hauteur};","uHaut={value:hauteur};\nconst NAT=nature({gl,scene,temps,phone,light:LEGER,N,uSol,uOmbre,uHaut,FOG,SUN,bytes,picture,tex,small:sizes});await NAT.load();"),
 ("phone?50:75]","phone?50:44]"),
 ("if(M[key])return M[key];","if(M[key])return M[key];if(/ n_/.test(n))return M[key]=NAT.arbre(base[n],n,key);"),
 ("s.fragmentShader=FR(s.fragmentShader,head,ao)};","s.fragmentShader=FR(s.fragmentShader,head,ao);if(/^(rock|Mousse)/.test(n))NAT.mousse(s)};"),
 ("g.setIndex(new T.BufferAttribute(p.w?","if(/ n_/.test(p.m)){const w=new Float32Array(p.n*2);for(let i=0;i<p.n;i++){w[i*2]=Math.max(0,r[i*4+3])/127;w[i*2+1]=q[i*4+3]/65535}g.setAttribute('nat',new T.BufferAttribute(w,2))}\n  g.setIndex(new T.BufferAttribute(p.w?"),
 ("async function build(inst){","async function build(inst){inst=NAT.especes(inst,A);"),
 ("k.tint.set(c,i*3)","k.tint.set(k.tree&&NAT.teinte(n,x,y)||c,i*3)"),
 ("(k.house?D.big*.55:0)","(k.house?D.big*.55:k.tree?near*1.4:0)"),
 ("await build(PL.inst);\n","await build(PL.inst);NAT.masque(H,PL.inst,A,PL.routes,HOUSE,null);\n"),
 ("uHaut.value=hauteur;visible(true);","uHaut.value=hauteur;NAT.ile();visible(true);"),
 ("relief(3,11);await build(m.inst);","relief(3,11);{const r={};for(const n in m.inst)if(A[n]?.col?.n)r[n]=octree(A[n]).r;const I=NAT.bois(m,terrain,r);await build(I);NAT.masque(H,I,A,m.routes,HOUSE,m.K)}"),
 ("else if(a.name!=='guet')missing","else if(!/^(guet|souche_|arbre_|sapin_)/.test(a.name))missing"),
 ("(/^rock/.test(n)?'r':'')","(/^rock/.test(n)?'r':/^Mousse/.test(n)?'m':'')"),
 ("o.castShadow=l==='near'&&","o.castShadow=l===(k.tree&&a.parts.far?'far':'near')&&"),
 ("if(L.l==='near')for(let i=0;i<k.count;i++)add(L,k,i)","if(L.l===(k.tree&&k.has.far?'far':'near'))for(let i=0;i<k.count;i++)add(L,k,i)"),
 ("smoothstep(.72,.98,e+(n-.3)*.3)*.6);}`)};","smoothstep(.72,.98,e+(n-.3)*.3)*.6);}`);NAT.usure(s,'abs(vB)')};"),
 ("smoothstep(1.4,.1,e+(n-.4)*1.5)*.7);}`)};","smoothstep(1.4,.1,e+(n-.4)*1.5)*.7);}`);NAT.usure(q,'0.')};"),
 ("names=Object.keys(all);","names=Object.keys(all).filter(n=>!all['Feuilles n_sapin_n1']||!/^(Bois|Feuilles) (sapin|arbre_[ab])|^Loin arbre/.test(n));"),
 ("k.r>2.4?D.near:D.prop)*zoom","k.n==='bois_arbre'?14:k.r>2.4?D.near:D.prop)*zoom"),
 ("function choose(cam){","function choose(cam){NAT.suit(cam);"),
 ("return{get ic()","return{nat:NAT,get ic()"),
 ("diffuseColor.a=smoothstep(1.,.86,e+(n-.3)*.22);","diffuseColor.a=smoothstep(1.,.88,e+(n-.3)*.26+max(0.,texture2D(d1,vW.xz*.061).g*2.6-.62)*.55);"),
])
ed(R+'jeu.js',[("W.eye.value.copy(e);brassMove(dt)","W.eye.value.copy(e);W.nat.marche(AI.actors,e);brassMove(dt)")])

if os.environ.get('ESSAI'):
    # Only for my own trials: the module can be put again in the open page without loading everything (essais/chaud.sh).
    ed(M,[("await NAT.load();","NAT.T=T;NAT.ctx={gl,scene,temps,phone,light:LEGER,N,uSol,uOmbre,uHaut,FOG,SUN,bytes,picture,tex,small:sizes};await NAT.load();")])
