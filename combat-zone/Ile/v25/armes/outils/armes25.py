import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/armes/outils')
from cadres import *
R=lambda a,b:set(range(a,b+1))
def X(u,m,**k):
    p=f'{D}/dl/{u}/t/{m}';return dict(col=p+'_col.png',nor=p+'_nor.png' if os.path.exists(p+'_nor.png') else None,arm=p+'_arm.png',**k)
def prends(n,dy=0,dz=0):
    d=DEF[n];L=ouvre(d['u']);M=np.array(cadre(L,d['tube'],d['gach'],d['sens'],d['k'],d.get('cote'),d.get('haut',(0,0,1)),d.get('axe')));M[1,3]+=dy;M[2,3]+=dz
    B=[]
    for P,N,U,m in L:q=P@M[:3,:3].T+M[:3,3];B.append((q.min(0)*100,q.max(0)*100))
    return L,M,B
def boite(B,x=(-99,99),y=(-99,99),z=(-99,99)):return {i for i,(a,b) in enumerate(B) if all(a[k]>=r[0] and b[k]<=r[1] for k,r in enumerate((x,y,z)))}
def efface(c,r):
    """Small light words on a dark part take the colour around them."""
    im=Image.fromarray(c.astype(np.uint8));s=np.asarray(im.filter(ImageFilter.MedianFilter(13))).astype(np.float32);l,m=c.max(2),s.max(2);w=Image.fromarray((((l-m>22)&(m<120))*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1));w=np.asarray(w).astype(np.float32)[...,None]/255;return c*(1-w)+s*w,r
def verre(c,r):
    c,r=efface(c,r);b=np.clip((c[...,2:]-c[...,:1]-6)/10,0,1);return c*(1-b)+(np.array([52,92,104],np.float32)*(.8+c.mean(2,keepdims=True)/90))*b,r
def noyer(c,r):
    s=np.clip((c[...,:1]-c[...,2:]-14)/22,0,1);b=np.asarray(Image.fromarray(c.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32);w=np.array([118,72,42],np.float32)*(.62+.9*np.clip(c.mean(2,keepdims=True)/np.maximum(b.mean(2,keepdims=True),6)-.55,0,.9));return c*(1-s)+w*s,r
def olive(c,r):
    """The yellow plates of the file, with their drawing, become plain olive green."""
    j=np.clip((c[...,0]-c[...,2]-18)/22,0,1)*(c[...,2]<150);m=np.asarray(Image.fromarray((j*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)[...,None]/255
    n=np.asarray(Image.fromarray((np.random.default_rng(4).random(c.shape[:2])*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32);n=(n-n.mean())/n.std();l=c.max(2);e=l-np.asarray(Image.fromarray(l.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32);e=np.where(e>0,e,0)*.5;f=np.array([86,92,58],np.float32)*(1+.035*n[...,None])+e[...,None];return c*(1-m)+f*m,r
quoi=set(sys.argv[1:]) or set(DEF)
if 'm4' in quoi:
    L,M,B=prends('m4');A=set(range(len(L)));lev={1,8};mag={27};butt=(R(0,20)-{1,8,19})
    no=R(109,139)|boite(B,y=(24.5,37),z=(2.2,9))|({26,33,56}|R(72,75)|R(81,85))|{36,41,44,50}
    m={k:matiere('Arme M4 '+n,**X('1b858701',k,**w)) for k,n,w in(('material_3','crosse',dict(gain=1.0)),('lambert1','pieces',dict(gain=.95)),('material_4','garde',dict(gain=1.)),('material_2','corps',dict(gain=1.35,lisse=[(.10,.80,.20,.945),(.59,.03,.72,.10)])))}
    objet('m4',place(L,M,A-no-lev-mag-butt),m,23000,1400);objet('m4_crosse',place(L,M,butt),m,2600,260);objet('m4_chargeur',place(L,M,mag),m,1016,120);objet('m4_levier',place(L,M,lev),m,696,60)
if 'kp' in quoi:
    L,M,B=prends('kp');A=set(range(len(L)));m={'material':matiere('Arme MP5 corps',**X('a73b6193','material',gain=1.5,mots=[(0,.86,.10,1)])),'Maglow':matiere('Arme MP5 chargeur',**X('a73b6193','Maglow',gain=1.5))}
    objet('kp',place(L,M,A-{13,14,30,31,9,10}),m,12000,1300);objet('kp_crosse',place(L,M,{30,31}),m,2482,220);objet('kp_chargeur',place(L,M,{13,14}),m,556,100);objet('kp_levier',place(L,M,{9,10}),m,234,40)
if 'akm' in quoi:
    L,M,B=prends('akm');A=set(range(len(L)));m=matiere('Arme AK47',**X('dc581444','AK_47_MAT',gain=1.05))
    objet('akm',place(L,M,A-{27,28,2,3,33,4}),m,9000,1300);objet('akm_crosse',place(L,M,{33,4}),m,212,120);objet('akm_chargeur',place(L,M,{27}),m,2046,160);objet('akm_culasse',place(L,M,{28,2,3}),m,284,60)
if 'revolver' in quoi:
    L,M,B=prends('revolver',0,.0128);m={'Revolver':matiere('Arme 357',**X('3b81c991','Revolver',gain=1.,lisse=[(.355,.115,.425,.18),(.785,.56,.845,.695)],fait=lambda c,r:noyer(*(lambda c,r:(np.where((c[...,:1]-c[...,2:])>14,c,c*.80),r))(c,r)))),'SpeedLoader':matiere('Arme 357 chargette',size=512,**X('3b81c991','SpeedLoader',gain=1.6))}
    objet('revolver',place(L,M,{1,3,4,5,7,8,9,12,13}),m,9600,900);objet('revolver_barillet',place(L,M@np.eye(4),{2}),m,1666,200);ASSETS['revolver_barillet']={k:[(a,P-np.array([0,0,.0128],np.float32),N,U) for a,P,N,U in v] for k,v in ASSETS['revolver_barillet'].items()}
    objet('revolver_potence',place(L,M,{6,10,11}),m,1712,120)
    # the ring that brings six rounds at once: laid on the axis of the drum
    P,N,U,k=L[0];Q=P@M[:3,:3].T+M[:3,3];f=np.linalg.eigh(np.cov((Q-Q.mean(0)).T));w=f[1];ax=min(range(3),key=lambda i:abs(np.ptp((Q-Q.mean(0))@w[:,i])-.0288*1.0));f=w[:,ax];h=np.array([0,0,1.]);r=np.cross(f,h);r/=np.linalg.norm(r);h=np.cross(r,f);T3=np.stack([r,f,h]);q=(Q-Q.mean(0))@T3.T;print('chargette',np.ptp(q,0).round(4));ASSETS['revolver_charge']={'near':[(m['SpeedLoader'],*moins([(q.astype(np.float32),N@np.linalg.inv(M[:3,:3])*np.linalg.det(M[:3,:3])**(1/3)@T3.T,U)],1568))]}
if 'pompe' in quoi:
    L,M,B=prends('pompe');m={'01_-_Default':matiere('Arme 870 acier',**X('7e9700e7','01_-_Default',gain=1.25)),'02_-_Default_0':matiere('Arme 870 crosse',**X('7e9700e7','02_-_Default_0',gain=1.1)),'02_-_Default':matiere('Arme 870 garde',**X('7e9700e7','02_-_Default',gain=1.1))}
    m['02_-_Default']=m['02_-_Default_0'];objet('pompe',place(L,M,{1}|R(13,23)),m,3700,1100);objet('pompe_garde',place(L,M,{25}),m,4162,220)
if 'ax' in quoi:
    L,M,B=prends('ax');A=set(range(len(L)));no=R(20,25)|R(39,44)|{52,53}|R(61,68);mag={26,27,28};lev={32,55};m=matiere('Arme AUG',**X('62ca412c','01_-_Default',gain=1.,lisse=[(.54,.82,.66,.865)]))
    objet('ax',place(L,M,A-no-mag-lev),m,14000,1500);objet('ax_chargeur',place(L,M,mag),m,1782,150);objet('ax_levier',place(L,M,lev),m,188,40)
if 'sa' in quoi:
    L,M,B=prends('sa');A=set(range(len(L)));lev={1,5};m={k:matiere('Arme M1014 '+n,**X('a4cb85eb',k,gain=1.05,mots=w,lisse=[(.13,.08,.38,.14),(.13,.295,.27,.34)] if n=='b' else None)) for k,n,w in(('Part_1','a',None),('Part_2','b',[(.0,.0,.14,.09),(.84,0,1,.07)]))}
    objet('sa',place(L,M,A-lev-R(17,24)),m,17000,1500);objet('sa_levier',place(L,M,lev),m,1026,60)
if 'mg' in quoi:
    L,M,B=prends('mg');A=set(range(len(L)));no=R(123,125)|{40,48,49,50,51,128,129};mag={118,119};couv={26,27,130,43,30,31}|R(32,37)|{39}|boite(B,y=(-17,16.3),z=(3.5,8))-no;lev={98};bis=R(1,2)|{28,29}
    m=matiere('Arme M249',**X('631d0a61','M249gun',gain=1.15));objet('mg',place(L,M,A-no-mag-couv-lev-{99}),m,19000,1500);objet('mg_chargeur',place(L,M,mag),m,396,140);objet('mg_couvercle',place(L,M,couv),m,6500,260);V=M.copy();V[1,3]+=.10;objet('mg_levier',place(L,V,lev),m,396,50)
if 'ksr' in quoi:
    L,M,B=prends('ksr');A=set(range(len(L)));bolt={65,66,67,68,69,70,73,74,89};mag={36,37,38}
    m={'spr_a3g':matiere('Arme M2010 corps',**X('9931c4b2','spr_a3g',gain=1.25,lisse=[(.66,.285,.83,.39),(.69,.53,.80,.575)])),'leupold_scope':matiere('Arme M2010 lunette',**X('9931c4b2','leupold_scope',gain=1.5,fait=verre)),'magazine':matiere('Arme M2010 chargeur',size=512,**X('9931c4b2','magazine',gain=1.4))};m['leupold_scope_NONE']=m['leupold_scope']
    objet('ksr',place(L,M,R(64,90)-bolt-{84,85,90}),m,13000,1500);objet('ksr_culasse',place(L,M,bolt),m,4200,120);objet('ksr_chargeur',place(L,M,mag),m,1300,60);objet('ksr_lunette',place(L,M,R(0,23)),m,9000,260)
if 'bl' in quoi:
    L,M,B=prends('bl');A=set(range(len(L)));bolt=R(40,44);mag={2,3};opt=R(8,18)|{59,61};no=R(27,35)|{38,53,54,19,20,4,63}|R(45,52)|{60}
    m=matiere('Arme L96',**X('f73982bd','material',gain=.95,fait=olive,lisse=[(.54,.10,.75,.15),(.19,.20,.32,.39),(.60,.54,.75,.69),(.0,.35,.07,.56),(.14,.24,.22,.45)],mots=[(.0,.35,.07,.56),(.14,.24,.22,.45),(0,0,.06,.25)]));objet('bl',place(L,M,A-no-bolt-mag-opt),m,17000,1500);objet('bl_culasse',place(L,M,bolt),m,2400,100);objet('bl_chargeur',place(L,M,mag),m,1200,60);MATS['Arme L96 lunette']=dict(MATS[m]);objet('bl_lunette',place(L,M,opt),'Arme L96 lunette',6000,260)
ecrit('plus_armes_v25')
