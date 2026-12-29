# neuf_gm.py (29 dec.) : FABRIQUE par assemble.py (gm_tete.py + fonctions de l'hopital + gm_formes.py) ; ne pas corriger ici. Trois couleurs : brique, pierre creme, vert bouteille.
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA
import kit31 as _k31
FA_='ind_gm_faience';PIB,PIR,_tri,_bo,ARD,PEI=FA.PIERRE,FA.ROUGE_B,FA._tri,FA._bo,FA.ARD,FA.PEINT;ENT,SAU,PLF,OCB='ind_im_enduit','ind_im_sauge','ind_im_plafond','ind_im_ocre'
[COTE.setdefault(m,2.5) for m in(ENT,SAU,PLF,OCB)];COTE.setdefault(ARD,1.);VB,RB,CB,WB=FA.T_VERT,FA.T_ROUGE,FA.T_CREME,FA.T_BLANC;BR=PIR;BLC=PIB;S_EN={};W14=lambda a,b_:(b_-a-.14)/2;rideau=lambda *a,**k:None
_co=base.couleurs;PROPRE={PIB:(.45,.3),PIR:(.6,.45),ENT:(.2,.1),SAU:(.2,.1),OCB:(.2,.1),PLF:(.2,.1)}      # moins de coulures noires
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*.85
    return K,C
base.couleurs=_coul
_s=lambda k,**o:{**FA.STYLES[k],'bandeau':(),**o}
S_GA=_s('rouge',bois=VB,linteau='arc',carreaux=2,corniche=PIB,chaine=True);S_CH=_s('rouge',bois=CB,linteau='cle',carreaux=2,corniche=PIB,chaine=True);S_AT=_s('rouge',bois=VB,linteau='arc',carreaux=3,corniche=VB,chaine=False);S_PI=_s('pierre',bois=VB,linteau='cle',carreaux=2,corniche=VB,chaine=True);S_TR=_s('rouge',bois=VB,linteau='chapeau',carreaux=2,corniche=PIB,chaine=True)
S_BL=S_GA;FAS=dict(aile_o=S_GA,aile_e=S_GA,cheminots=S_CH,maison=S_PI,atelier=S_AT,lampes=S_AT,cantine=S_PI,tri=S_TR,consigne=S_CH);DEDANS=dict(aile_o=ENT,aile_e=SAU,cheminots=OCB,maison=SAU,atelier=ENT,lampes=ENT,cantine=OCB,tri=ENT,consigne=SAU)
PORCHE=dict(cheminots=(0,1),cantine=(0,1),maison=(0,1));CUR=[''];STORE=dict(cantine=0,consigne=0)
def horloge(B,r,x,y,d,dz=.0):
    """a clock in its stone ring"""
    n=20 if B.pres else 10;W=[2*math.pi*i/n for i in range(n)];h=d/2;c=lambda k,z:[(x+k*h*math.cos(w),y+k*h*math.sin(w),z) for w in W];O,I,J=c(1.18,dz+.15),c(.97,dz+.15),c(1.18,dz-.02)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIB);B.face(r,[O[i],J[i],J[j],O[j]],PIB)
    sn(B,r,'horloge',x,y,d,None,dz+.13)
