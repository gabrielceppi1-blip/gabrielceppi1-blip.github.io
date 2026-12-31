"""butin_clos.py <pret> <data> : ote de butin_m (m2_placements.json) les armes, caisses et coffres poses dans un endroit CLOS (mur creux, conteneur ferme) : un corps qui grimpe 2 m n'en sort pas de 8 m. Apres butin3.py (et butin_route.py). Relancable. VOIR=1 : dit seulement. Les coffres poses a la main (cachettes voulues) sont dits, jamais otes ; les lieux des quetes (entrepot_qt_*) restent."""
import sys,os,json,tempfile;W=os.path.dirname(os.path.abspath(__file__))+'/';P_,D_=[a.rstrip('/')+'/' for a in sys.argv[1:3]];sys.argv=sys.argv[:1]
GARDE=os.environ.get('SORT');tmp=GARDE or tempfile.mkdtemp(dir=W);os.environ.update(PRET=P_,DATA=D_,CARTE=P_,SORT=tmp);sys.path[:0]=[W+'../chasse3']
from marche import *
@njit
def sort_(x0,y0,z0,T,K,c,L,H,tr,ro,saut):
    """une inondation par cases de 25 cm et etages de 1,5 m (60 : une tour entiere, son escalier) : vrai si on s'eloigne de 8 m"""
    W=65;vu=np.zeros((W,W,60),np.bool_);Q=[(32,32,z0)]
    while len(Q):
        i,j,z=Q.pop()
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            k,l=i+u,j+v
            if k<0 or l<0 or k>=W or l>=W: return True
            x,y=x0+(k-32)*PAS,y0+(l-32)*PAS;f=appui(x,y,z+saut,T,c,L,H,tr)
            if f<-1e8: continue
            e=min(59,max(0,int((f-z0)/1.5+45)))
            if vu[k,l,e]: continue
            vu[k,l,e]=True
            if touche(x,y,f+.5,f+1.65,RA-.03,T,K,c,L,ro,-1)[0]>=RA-.03: Q.append((k,l,f))
    return False
def libre_(q,A,ro,saut=2.0):
    z=appui(q[0],q[1],q[2]+.5,A[0],A[2],A[3],A[4],A[5]);return z<q[2]-1.3 or sort_(q[0],q[1],z,*A,ro,saut)
def quete(q):      # cave, abri, labo des quetes : fermes expres, on y entre avec une carte
    for n,I in INST.items():
        if n.startswith('entrepot_qt'):
            t=KIT[n][1]['assets'][n]['taille']
            for w in I:
                p=local(np.array([q[:3]],float),w)[0][0]
                if all(t[k]-.5<p[k]<t[k+3]+.5 for k in range(3)): return True
    return False
if __name__=='__main__':
    if not os.path.exists(S_+'T.npy'): prepare()
    A=charge();ro=len(json.load(open(S_+'OB.json')))-1;n=0;L=[]
    r=next(q for q in PL['coffres_fixes'] if libre_(q,A,ro));mur=np.array([[[r[0]+a*1.2,r[1]+b*1.2,r[2]-2],[r[0]+c*1.2,r[1]+d*1.2,r[2]-2],[r[0]+c*1.2,r[1]+d*1.2,r[2]+9]] for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]+[[[r[0]+a*1.2,r[1]+b*1.2,r[2]-2],[r[0]+c*1.2,r[1]+d*1.2,r[2]+9],[r[0]+a*1.2,r[1]+b*1.2,r[2]+9]] for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))],np.float32)
    c_,L_=range_(mur);assert not libre_(r,[mur,np.zeros(8,np.int32),c_,L_,*A[4:]],9),'controle : une boite fermee de 2,4 m doit etre close'      # petit controle
    for l,v in PL['butin_m'].items():      # les listes gardent leurs rangs (les groupes les citent) : la place close sort seulement de son groupe
        for c,k,nb in(('coffres','c','n'),('butin','a','m')):
            ko={i for g in v['groupes'] for i in g[k] if not libre_(v[c][i],A,ro) and not quete(v[c][i])};L+=[(l,c,*[round(x,1) for x in v[c][i][:3]]) for i in sorted(ko)]
            for g in v['groupes']: g[k]=[i for i in g[k] if i not in ko];g[nb]=min(g[nb],len(g[k]))
    print('clos',len(L),'otes',L);print('coffres a la main clos (laisses)',[q[:3] for q in PL['coffres_fixes'] if not libre_(q,A,ro)])
    if L and not os.environ.get('VOIR'):
        f=D_+'m2_placements.json';json.dump(PL,open(f+'.tmp','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));os.replace(f+'.tmp',f)
    if not GARDE: import shutil;shutil.rmtree(tmp)
