"""lod.py noms… : pour les grandes formes courbes (coque, phare, wagon penche…) : la version de loin du modele sert de solide si elle suit mieux que les boites -> cols.json {n:{lod}}"""
from refaire_col import *
V=lambda t:float(np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])).sum()/6)
SO=ICI+'cols.json';O=json.load(open(SO))
print('sens boites : fichier %.1f, les miennes %.1f'%(V(col('rp_police')),V(tris([[0,1,0,1,0,1]]))))
L=sys.argv[1:] or [n for n,v in O.items() if 'boites' in v and (sum(v['apres'])>.8 or len(v['boites'])>80)]
for n in L:
    if n in GARDE+('ev_cabane',) and not n.startswith('id_'): O.pop(n,None);continue
    TV=vis(n);av=som(etudie(n,TV=TV));B=None
    for c in('far','moyen'):
        t,m=vis(n,(c,));t=t[np.array([not tendre(q) for q in m],bool)]
        if not 0<len(t)<=(9000 if len(INST[n])==1 else 4200): continue
        s=som(etudie(n,t,TV))
        if B is None or sum(s)<.6*sum(B[1])-.1: B=(c,s,len(t),round(V(t),1))
    x=O.get(n);ref=sum(x['apres']) if x else sum(av);bon=B and sum(B[1])<.6*ref and ref-sum(B[1])>.8 or B and x and 'boites' in x and B[2]<9*len(x['boites']) and sum(B[1])<=ref+.1
    print(n,'x%d'%len(INST[n]),av,'col',len(col(n)),'->',B,'boites',x and x['apres'],'PRIS' if bon else '')
    if bon: O[n]=dict(lod=B[0],taille=KIT[n][1]['assets'][n].get('taille'),avant=av,apres=B[1],nb=len(INST[n]))
json.dump(O,open(SO,'w'),separators=(',',':'))
