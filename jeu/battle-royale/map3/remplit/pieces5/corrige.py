"""corrige.py : applique les fautes vues par verif2.py : objet ou ensemble absurde retire, puis un autre pose dans la MEME piece et revu avec les memes yeux -> c.json {gardes,ote_bat,neufs,compte}. Reuni par reunit5.py"""
import sys,fcntl,time;AC=sys.argv[:];SO_=__import__('os').environ.get('SORTIE','c');VR=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/calcul.lock','a');fcntl.flock(VR,fcntl.LOCK_EX)      # le verrou commun, rendu toutes les 45 s
from verif2 import *
from meuble import mural,poids
sys.path.insert(0,I5)
MUR=re.compile('lavabo|m_wc|laveuse|frigo|cuisin|fontaine|etag|livres|vestiaire|casier|armoire|console|plante|monstera|horloge|patere|distrib|boissons|biblio|piano')      # doit avoir un vrai mur derriere
PLEIN=re.compile('_lit|canape|sofa|vestiaire|casier|etag|livres|armoire|cuisin|frigo|lavabo|laveuse|patere|console|piano|horloge|m_wc|biblio')                       # pas devant une vitrine
UN=re.compile('distrib|fontaine|mb_horloge|console|carte|generateur|piano|radio');VERT=re.compile('plante|monstera|patere')
CHIC=re.compile('cadre|livres|plante|monstera|pilea|console|horloge|patere|lampe|fauteuil|tapis|armoire');RUDE=re.compile('fs_couloir|fs_tour|cave|souterr|tunnel|egout|ml_ecuries|bergerie|grange|sechoir')
OUTIL=re.compile('etabli|_fut|coffre_out|chariot_outil|etag_fer|tour_met|vestiaire|caisses|_diable|pneus|generateur|ht_armoires|dt_outils|gu_|rp_lit|tf_|escabeau|poste$|nu_bureau');MAISON=re.compile('entrepot_cl_|qt_cave')
DEDANS=re.compile('_lit|bureau|poste|vestiaire|canape|livres|armoire|laveuse|lavabo|fontaine|patere|console|piano|cuisin|frigo|m_wc')
def grave(m,ty,ob,r_,a,f):
    """la raison de retirer, ou None"""
    n=a[0];fam=famille(m)
    if 'flotte' in f or 'cache' in f: return 'cadre ou horloge sans mur derriere'
    cave='qt_cave' in m and a[3]<25      # ses etages sont ceux de la maison cl_bois1
    if RUDE.search(m) and (cave or 'qt_cave' not in m) and CHIC.search(n): return 'pas a sa place (cadre, livres, plante dans un souterrain ou une etable)'
    if MAISON.search(m) and not cave and OUTIL.search(n): return 'atelier dans une maison'
    if fam in('magasin','cafe','atelier','garage') and 'laveuse' in n: return 'machine a laver dans un commerce'
    if n=='sf_m_wc' and f.get('_large',0)>2.3: return 'WC au milieu d une grande salle'
    if f.get('dans_batiment',0)>.1: return 'dans un mur ou un meuble du batiment'
    if sum(x[1] for x in f.get('dans_objet',[]))>.15: return 'dans un autre objet'
    if 'sol' in f: return 'flotte ou deborde du sol'
    if 'pas_de_mur' in f and MUR.search(n): return 'dos a un meuble ou au vide, pas a un mur'
    if 'vitrine' in f and PLEIN.search(n): return 'devant une vitrine'
    if f.get('bouche',9)<.4: return 'colle face a un mur'
    if 'porte' in f: return 'devant une porte'
    if f.get('butin',9)<.12: return 'sur un butin'
    if 'double' in f and (UN.search(n) or VERT.search(n) and f['double']<2.5): return 'deux fois le meme cote a cote'
    if f.get('_clos',1)<.7 and DEDANS.search(n): return 'meuble d interieur dehors'
def juge(X_,m,ty,ob):
    """-> (raisons, objets gardes)"""
    L=lot5(X_,ob);la=next((f['_large'] for _,_,f in L if '_large' in f),0);J=[(r_,a,grave(m,ty,ob,r_,a,{**f,'_large':la})) for r_,a,f in L];w=[j[2] for j in J if j[2]]
    if not w: return [],ob
    mort={r_ for r_,_,j in J if j}
    if 0 in mort and not ob[0][0].startswith(MURAL): return w,[]
    for r_,a,_ in J:      # ce qui etait pose sur un objet retire
        if any(k in mort and ob[k][3]<a[3]-.05 and math.hypot(ob[k][1]-a[1],ob[k][2]-a[2])<.8 for k in range(len(ob)) if k!=r_) and not a[0].startswith(MURAL): mort.add(r_)
    return w,[a for r_,a in enumerate(ob) if r_ not in mort]
RUDES=['pile','caisse','coffre_g','fut1','stock','pile_b','seau1','sac_s']
def refait(X_,m,q,ty,perdu,B,NV,pris):
    """un autre ensemble dans la meme piece, verifie ; perdu : l'ensemble retire"""
    u=loc(np.array(perdu[0][1:4]),q);mur=perdu[0][0].startswith(MURAL);best=None
    for L,M,F in NV['niv']:
        if not(-.4<u[2]-L<(2.2 if mur else .4)): continue
        if L not in NV: N=Niveau(B,L,M,F,None);NV[L]=(N,pieces(B,N,L,M,F,atteint(B,L,'%s|%.2f|%.2f'%(m,q[0],q[1]))))
        for k,(z,ar,la0,pa) in enumerate(NV[L][1]):
            if pa<.15: continue
            c=np.argwhere(z)*CEL+B.o[:2]+CEL/2;d=np.hypot(*(c-u[:2]).T).min()
            if d<1.6 and (best is None or d<best[0]): best=(d,L,z,ar,la0)
    if best is None: return None
    _,L,z,ar,la0=best;N=NV[L][0];rng=np.random.default_rng(zlib.crc32(('p5 %s %.1f %.1f'%(m,perdu[0][1],perdu[0][2])).encode()));noms={k for k,_ in la0}
    if mur: K_=['cadre1','horloge1'] if 'cadre' in perdu[0][0] else ['horloge1','cadre1']
    else: K_=[k for x in ([x for x in T4.get(ty,PIECES.get(ty,T4['reserve']))]) for k in x.lstrip('>').split('|')];mm=[k for k,v in LOTS.items() if [a[0] for a in v]==[a[0] for a in perdu]];K_=mm[:1]+[k for k in K_ if k not in mm]
    if RUDE.search(m): K_=RUDES[:]
    if MAISON.search(m) and not mur: K_=[k for t_ in('chambre','salon') for x in T4[t_] for k in x.split('|')];rng.shuffle(K_)
    for k in K_[:9]:
        nom,lo=existe(k)
        if not lo or k in pris or poids(lo)>max(poids([(a[0],) for a in perdu])+2500,4000) or (lo[0][0] in noms and k not in SERIE and lo[0][0]!=perdu[0][0]): continue
        mu=all(a[0].startswith(MURAL) for a in lo)
        if mu!=mur: continue
        for _ in range(5 if mu else 3):
            r=mural(N,nom,lo,z,rng) if mu else N.pose(nom,lo,z,rng,None,1.2 if ar>7 else .8,.85)
            if not r: break
            o=[[a,*[round(float(v),3) for v in (*monde(x,y,q),h_+q[2])],round((t+q[3])%360,2)] for a,x,y,h_,t in r]
            if len(o)==len(lo) and not juge(X_,m,ty,o)[0] and min(TV.query([a[1:3] for a in o])[0])>25: pris.append(k);return o
            if mu: i,j=((np.array(r[0][1:3])-B.o[:2])/CEL).astype(int);N.Xm[max(i-3,0):i+4,max(j-3,0):j+4]=True      # pas deux fois au meme endroit
if __name__=='__main__':
    from meuble import TV
    LV=lots5();t0=t=time.time();G=[];OB=[];NE=[];K_=collections.Counter();DET=[]
    def ecrit(nk):
        reste=[[k,ty,o] for k in sorted(LV,key=lambda k:(not LV[k][0],k))[nk:] for ty,o in LV[k][0]]
        json.dump(dict(gardes=G+reste,ote_bat=OB,neufs=NE,compte=K_,detail=DET,vus=nk,sur=len(LV)),open(I5+SO_+'.tmp','w'),default=float);os.replace(I5+SO_+'.tmp',I5+SO_+'.json');print(nk,'/',len(LV),dict(K_),round(time.time()-t0),'s',flush=True)
    def verrou():
        fcntl.flock(VR,fcntl.LOCK_UN);time.sleep(1);fcntl.flock(VR,fcntl.LOCK_EX)
    for nk,k in enumerate(sorted(LV,key=lambda k:(not LV[k][0],k))):
        if time.time()-t>45:      # rend le verrou commun, ecrit, le reprend
            ecrit(nk);verrou();t=time.time()
        try: X_=contexte(k[0],k[1:3])
        except Exception as e: print(k,repr(e)[:90]);X_=None
        if X_ is None: G+=[[k,ty,o] for ty,o in LV[k][0]];continue
        m,q=k[0],X_[0];PE=[]
        for s in(0,1):
            for ty,o in LV[k][s]:
                w,ga=juge(X_,m,ty,o);K_['ensembles '+'vb'[s]]+=1
                if w:
                    for x in w: K_['vb'[s]+' '+x]+=1
                    DET.append(['vb'[s],m,ty,[b[0] for b in o],o[0][1:4],w,len(ga)]);mo=[b for b in o if b not in ga];OTES.extend(mo)
                    if s: OB+=[[b[0],*b[1:4]] for b in mo]
                    if not ga or mo[0] is o[0]: PE.append((s,ty,mo))
                if s==0 and ga: G.append([k,ty,ga])
        if PE and not os.environ.get('SANS'):      # SANS=1 : compte seulement
            tb=time.time();B=Bat(m,q);NV={'niv':B.niveaux()};pris=[]
            for s,ty,mo in PE:
                try: o=refait(X_,m,q,ty,mo,B,NV,pris)
                except Exception as e: print('refait',m,repr(e)[:120]);o=None
                K_['remplaces' if o else 'pas remplaces']+=1
                if o: NE.append([[m,*[round(v,2) for v in q[:3]]],ty,o])
            K_['s refaire']+=time.time()-tb
    ecrit(len(LV));print('FINI')
