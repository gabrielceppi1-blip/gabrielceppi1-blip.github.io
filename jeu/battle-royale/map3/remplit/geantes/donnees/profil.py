import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/donnees')
import bat_gt as T,collections,kit31
for nom in('ainee','cadette'):
    B=T.Kit(3,False,False) if hasattr(T,'Kit') else kit31.Kit(3,False,False);C=collections.Counter();pile=[]
    def suivi(n,f):
        def g(B_,*a,**k):
            d=B_.compte();pile.append(0);r=f(B_,*a,**k);e=B_.compte()-d;s=pile.pop();C[n]+=e-s
            if pile: pile[-1]+=e
            return r
        return g
    G=T.__dict__;av={}
    for n in('fac','fen','cage','volee','objet','plante','velo','rez','entree','parapet','rebord','lignes','allege','avancee','edicule','appart','bureau','baie_cage','battant','fermee','cadre_t','lampe_p','mur2','etagere','souche','clim_t','radiateur','lettre','toit_pente'): av[n]=G[n];G[n]=suivi(n,G[n])
    C['total']=0;G[nom](B);C['total']=B.compte();G.update(av);print(nom,C.most_common(24))
