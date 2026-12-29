import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
from outil import *
z=np.load(S+'remplit/routes/lieu.npz');print({k:(z[k].shape,z[k].dtype,float(z[k].mean())) for k in z.files})
X=Map(D+'/essai/pret',D+'/essai/data')
for n in ('arbre_bouleau','arbre_chene','arbre_hetre','arbre_erable','sapin_n1','sapin_n2','sapin_n3','sapin_pin','buisson_0','buisson_1','buisson_3','buisson_or','buisson_roux','souche_1','rocher_0','rocher_1','rocher_2'):
    l=X.C['inst'][n];q=np.array([[a[0],a[1],a[2],a[4]] for a in l if a[2]>-100 and math.hypot(a[0]-JX,a[1]-JY)<800]);o=q[:,2]-np.array([X.sol(*a[:2]) for a in q]);p=np.array([X.pente(*a[:2]) for a in q]);print(n,len(q),'enfonce',np.round(np.percentile(o,[10,50,90]),2),'taille',np.round(np.percentile(q[:,3],[2,50,98]),2),'lien pente',round(float(np.polyfit(p,o,1)[0]),2),len(l[0]),[a[5:] for a in l[:2]])
print({n:[round(X.DI[n][1][i]-X.DI[n][0][i],1) for i in range(3)] for n in ('ca_buisson_a','ca_buisson_b','ca_buisson_c','ca_buisson_d','ca_buches','ca_banc','ca_tablepique','ca_brouette','ca_ruche_a')},{n:len(X.C['inst'][n]) for n in ('ca_buisson_a','ca_buisson_b','ca_buisson_c','ca_buisson_d')})
L=np.load(D+'/libre_foret.npz');ec=L['bot'];o=(L['voie']>3)&(L['dur']>3)&(L['eau']>2)&(L['pente']<.75);print('cercle>4',(o&(L['cercle']>4)).sum(),'bot>1.5',(o&(L['cercle']>4)&(ec>1.5)).sum(),'bot>1',(o&(L['cercle']>4)&(ec>1)).sum())
