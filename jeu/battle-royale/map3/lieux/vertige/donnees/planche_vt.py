"""planche_vt.py : la planche de 6 vues du quartier assemble (tout pose a plat, sol simplifie).  py.sh planche_vt.py [out] [vues…]"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees')
from lib_vt import *
import plan_vt as PB,bat_vt
def sol_(B):
    for P,w in PB.RUES:
        for a,b_ in zip(P,P[1:]): r,L=repere(a,b_);n=N3(np.cross(r.x,(0,0,1)));q=lambda t,s:(a[0]+r.x[0]*t+n[0]*s,a[1]+r.x[1]*t+n[1]*s,.015);quad(B,[q(-1.2,-w),q(L+1.2,-w),q(L+1.2,w),q(-1.2,w)],(0,0,1),MS);[quad(B,[(x[0],x[1],.022) for x in(q(t,-.06),q(t+1.4,-.06),q(t+1.4,.06),q(t,.06))],(0,0,1),PE,BL_) for t in np.arange(0,L,3.4)]
    P=PB.PLACE;dalle_poly(B,P,.03,0,(),DL,DL,3.)
    for i in range(12):
        for j in range(9): quad(B,[(x,y,.005) for x,y in((-125+i*20,-95+j*20),(-105+i*20,-95+j*20),(-105+i*20,-75+j*20),(-125+i*20,-75+j*20))],(0,0,1),'ind_tf_creme' if 0 else 'ind_bf_terre' if (i*3+j*5)%7==0 else DL) if -110<-115+i*20<70 and -45<-85+j*20<70 else None
P_=Paquet();fab(P_,'vt_solrendu',sol_,4);P_.ecrit(D+'essai/vt_solrendu',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
j=json.load(open(D+'donnees/bots_vt.json'));aj=json.load(open(D+'donnees/ajouts_vt.json'));B_=PB.BAT;out=['vt_solrendu@0,0,0,0']
for n,q in B_.items(): out.append('entrepot_vt_%s@%g,%g,0.17,%g'%(n,q['u'],q['v'],q['a']))
u,v,z,a,_=bat_vt.PONT;out.append('entrepot_vt_pont@%g,%g,%g,%g'%(u,v,z+.17,a))
ZB=json.load(open(D+'donnees/zb.json'))
for n,u,v,z,a in j['garde']+aj:
    if n.startswith(('auto2','buisson')): continue
    k=min(B_,key=lambda m:float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(m))));out.append('%s@%g,%g,%g,%g'%(n,u,v,0 if z is None else z-ZB[k]+.17,a))
V=A[1:] or ['-44,-10,1.75>2,22,9,72','20,-3,1.75>27,40,8,75','-62,-75,16>-20,0,6,62','118,-88,9>78,-55,5,58','-6,16,1.75>-60,-22,6,75','40,88,30>10,10,4,60']
OUT=D+(A[0] if A else 'planche.jpg');src=open(D+'donnees/rendu_vt.py').read().replace("glob.glob(D+'pret/vt_*.json')","glob.glob(D+'pret/vt_*.json')+glob.glob(D+'essai/vt_solrendu.json')");sys.argv=['x','scene',OUT,'3','640','420',*out,'spp=14','--',*V];exec(compile(src,'rendu_vt','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_vt.py'})
