"""All the bodies and all the movements in three files: perso.bin, perso.json, anim.bin (the names the game knows)."""
import json,numpy as np,os
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'; P='/tmp/claude-0/s/676820219990/scratchpad/v15/donnees/petit/'; b=bytearray(); G={}; LOOP=json.load(open(P+'perso.json'))['clips']
def met(n,bin_,L,**k):
    global b
    while len(b)%4: b+=b'\0'
    at=len(b); b+=bin_; G[n]={'lod':[{**{q:v for q,v in r.items()},'v':r['v']+at,'i':r['i']+at} for r in L],**k}
for n in('soldat','soldat2','raid','zombie1','zombie2','zombie3','zombie4','zombie5','zombie6','toxique','mutant','garde','gonfle','colosse','behemoth'):
    j=json.load(open(D+f'sortie/{n}.json')); met(n,open(D+f'sortie/{n}.bin','rb').read(),j['lod'],**({'trou':1} if j['trou'] else {}),**({'ech':.84} if n=='gonfle' else {}))
C=json.load(open(D+'sortie/chien.json')) if os.path.exists(D+'sortie/chien.json') else None
if C: met('chien',open(D+'sortie/chien.bin','rb').read(),C['lod'])
else:
    E=json.load(open(P+'chien.json')); q=E['gens']['chien']; met('chien',open(P+'perso_chien.bin','rb').read(),[q['pres'],q['loin']])
A=[np.load(D+'sortie/anim.npy').astype('<f2')]; CL=json.load(open(D+'sortie/clips.json')); at=len(A[0])
VR={'marche':1.40,'recule':-1.40,'gauche':1.40,'droite':1.40,'court':2.41,'courtg':2.41,'courtd':2.41,'sprint':3.07}
for k,v in VR.items(): CL[k][2]=v
for f in('b_','m_'):
    a=np.load(D+f'sortie/{f}anim.npy').astype('<f2')
    for k,v in json.load(open(D+f'sortie/{f}clips.json')).items(): CL[k]=[v[0]+at,*v[1:]]
    A.append(a); at+=len(a)
E=json.load(open(P+'chien.json')); a=np.fromfile(P+'anim_chien.bin','<f2').reshape(E['images'],-1,4); A.append(a)
for k,v in E['clips'].items(): CL[k]=[v[0]+at,*v[1:]]
at+=len(a); T=np.concatenate(A); open(D+'f/anim.bin','wb').write(T.tobytes()); open(D+'f/perso.bin','wb').write(bytes(b)); CL={k:[v[0],v[1],round(v[2],3),v[3]] for k,v in CL.items()}
json.dump({'os':23,'images':at,'clips':CL,'gens':G,'tete':[0,1.587,-.008]},open(D+'f/perso.json','w'),separators=(',',':')); print('images',at,'corps %.1f Mo'%(len(b)/1e6),'mouvements %.1f Mo'%(T.nbytes/1e6),'photos %.1f Mo'%(sum(os.path.getsize(D+'f/'+x) for x in os.listdir(D+'f') if x.startswith('p_'))/1e6)); print({k:[round(r['ni']/3) for r in g['lod']] for k,g in G.items()})
