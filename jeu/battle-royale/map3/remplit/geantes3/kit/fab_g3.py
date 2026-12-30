"""fab_g3.py : kit g3_ (pied des Geantes, entrees du metro), avec le constructeur du metro. Ecrit pret/g3_* et dims_g3.json"""
import sys,os,json,glob
I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[I+'../../metro'];import fab_mt as F;from fab_mt import *
I=os.path.dirname(os.path.abspath(__file__))+'/';T=F.FA;SG_='ind_signes_g3';FE_='ind_vt_feuille';A_=1024
SOL=R((0,0,0),(1,0,0),(0,1,0));MATL[SG_]=dict(couleur='g3_signes_col.webp',rugosite=.6,metal=0.,verre=False);COTE[SG_]=1.
MATL[FE_]=json.load(open(F.ET+'ml_kit.json'))['mats'][FE_];COTE[FE_]=1.;SA=F._m('g3_sab',dict(couleur='bf_sable_col.webp',rugosite=.95,metal=0.,verre=False),2.)
NAV,CR,BV=(22,52,96),(240,236,224),(24,66,48)
ZON={'tot':(0,0,240,1024),'md':(256,0,1024,190),'mg':(256,192,1024,382),'res':(256,384,1024,766),'GARDIEN':(256,768,640,894),'AIRE DE JEUX':(640,768,1024,894),'JARDIN PARTAGÉ':(256,896,640,1022),'PARKING':(640,896,1024,1022)}
def signes():
    m=Image.new('RGB',(A_,A_),NAV);d=ImageDraw.Draw(m);f=glob.glob(P.S+'batir/polices/Bebas*.ttf')[0];Fo=lambda n:ImageFont.truetype(f,n)
    def cadre(z,c): d.rectangle((z[0],z[1],z[2]-1,z[3]-1),fill=c);d.rectangle((z[0]+6,z[1]+6,z[2]-7,z[3]-7),outline=CR,width=4)
    for z in ZON: cadre(ZON[z],NAV if z in('tot','md','mg') else BV)
    for i,c in enumerate('METRO'): d.text((120,110+i*201),c,CR,Fo(210),anchor='mm')
    for k,s in(('md',1),('mg',-1)):
        a,b,c,e=ZON[k];y=(b+e)/2;d.text(((a+c)/2-s*110,y+4),'METRO',CR,Fo(170),anchor='mm');x=(a+c)/2+s*250;d.rectangle((min(x-s*80,x),y-16,max(x-s*80,x),y+16),fill=CR);d.polygon([(x,y-52),(x+s*78,y),(x,y+52)],fill=CR)
    d.text((640,460),'LES GÉANTES',CR,Fo(130),anchor='mm');d.text((640,560),'RÉSIDENCE ET BUREAUX',CR,Fo(58),anchor='mm');d.text((280,680),'< L’AÎNÉE',CR,Fo(72),anchor='lm');d.text((1000,680),'LA CADETTE >',CR,Fo(72),anchor='rm')
    for t in list(ZON)[4:]: a,b,c,e=ZON[t];d.text(((a+c)/2,(b+e)/2+3),t,CR,Fo(66),anchor='mm')
    m.save(I+'pret/g3_signes_col.webp',quality=88)
def ec(B,z,larg,haut,z0,rec,face=0,mat=SG_):
    """l'image z sur un panneau droit : face 0 = vers -y, 1 = +x, 2 = +y, 3 = -x ; rec = distance a l'axe"""
    c,s=((1,0),(0,1),(-1,0),(0,-1))[face];r=R((-c*larg/2+s*rec,-s*larg/2-c*rec,z0),(c,s,0),(0,0,1));a,b,g,h=[v/A_ for v in ZON[z]] if z else (0,0,1,1);B.face(r,[(0,0,0),(larg,0,0),(larg,haut,0),(0,haut,0)],mat,0,uv=np.array([(a,h),(g,h),(g,b),(a,b)]))
def muret(L):
    def f(B):
        bx(B,SOL,-L/2,L/2,-.17,.17,-.9,.55,F.BQ,'xXyY',0,True);bx(B,SOL,-L/2,L/2,-.23,.23,.55,.63,F.BT,'xXyYzZ',0,True);B.bloc(SOL,-L/2,L/2,-.05,.05,.63,1.55)
        for z in(.74,1.42): bx(B,SOL,-L/2,L/2,-.02,.02,z,z+.045,PE,'yYzZ',T.T_VERT)
        for x in(-L/2+.03,L/2-.03): bx(B,SOL,x-.03,x+.03,-.03,.03,.63,1.55,PE,'xXyYZ',T.T_VERT)
        if not B.loin: [bx(B,SOL,x-.011,x+.011,-.011,.011,.63,1.52,PE,'xXyY',T.T_VERT) for x in np.arange(-L/2+.16,L/2-.1,.16 if B.pres else .32)]
    return f
def pilier(B): bx(B,SOL,-.3,.3,-.3,.3,-.9,1.95,F.BQ,'xXyY',0,True);bx(B,SOL,-.37,.37,-.37,.37,1.95,2.07,F.BT,'xXyYzZ',0,True);bx(B,SOL,-.2,.2,-.2,.2,2.07,2.2,F.BT,'xXyYZ')
def totem(B):
    bx(B,SOL,-.6,.6,-.6,.6,-.4,.22,F.BT,'xXyYZ',0,True);bx(B,SOL,-.13,.13,-.13,.13,.22,2.35,PE,'xXyY',T.T_BLEU,True);bx(B,SOL,-.52,.52,-.52,.52,2.35,6.85,PE,'xXyYzZ',T.T_BLEU,True)
    for k in range(4): ec(B,'tot',1.,4.27,2.46,.535,k)
def pans(larg,haut,z0,av,ar,mat=SG_,h=None):
    def f(B):
        e=.06;P_=[0] if larg<1.9 else [-larg/2+.1,larg/2-.1]
        for x in P_: bx(B,SOL,x-.04,x+.04,-.04,.04,-.3,(h or z0+haut)+.05,PE,'xXyYZ',T.T_NOIR,True)
        bx(B,SOL,-larg/2-.03,larg/2+.03,-.075,-.041,z0-.03,z0+haut+.03,PE,'xXyYzZ',T.T_NOIR,True);bx(B,SOL,-larg/2-.03,larg/2+.03,.041,.075,z0-.03,z0+haut+.03,PE,'xXyYzZ',T.T_NOIR)
        ec(B,av,larg,haut,z0,.082,0,mat);ec(B,ar,larg,haut,z0,.082,2,mat)
    return f
def barriere(B):
    B.bloc(SOL,-1,1,-.04,.04,0,.75)
    for z in(.18,.6): bx(B,SOL,-1,1,-.02,.02,z,z+.05,PE,'xXyYzZ',T.T_ACIER)
    [bx(B,SOL,x-.045,x+.045,-.035,.035,.02,.78,PE,'xXyYZ',(T.T_ROUGE,T.T_CREME,T.T_VERTCL,T.T_BLEUCL)[i%4]) for i,x in enumerate(np.arange(-.9,1,.2))]
def cadre_(B,l,p,h,m,e=.16):
    for s in(1,-1): bx(B,SOL,-l/2,l/2,*sorted((s*p/2,s*(p/2-e))),-.4,h,m,'xXyYZ',0,True);bx(B,SOL,*sorted((s*l/2,s*(l/2-e))),-p/2+e,p/2-e,-.4,h,m,'xXyYZ',0,True)
def bac(B):
    cadre_(B,3.2,3.2,.32,PL_);bx(B,SOL,-1.44,1.44,-1.44,1.44,-.2,.17,SA,'Z',0,True)
    if not B.loin:
        for x,y,h in((-.5,.3,.2),(.1,.5,.14),(.6,-.4,.24)): V=[(x-.3,y-.3,.17),(x+.3,y-.3,.17),(x+.3,y+.3,.17),(x-.3,y+.3,.17)];[B.face(R(V[i],(1,0,0),(0,1,0)),[(0,0,0),tuple(np.subtract(V[(i+1)%4],V[i])),tuple(np.subtract((x,y,.17+h),V[i]))],SA,0) for i in range(4)]
        bx(B,SOL,-.9,-.7,-.8,-.6,.17,.38,PE,'xXyYZ',T.T_ROUGE)
def abri(B):
    for x in(-2.5,0,2.5): bx(B,SOL,x-.05,x+.05,.95,1.05,-.3,2.3,PE,'xXyY',T.T_VERT,True);bx(B,SOL,x-.05,x+.05,-1.05,-.95,-.3,2.5,PE,'xXyY',T.T_VERT,True)
    r=R((0,0,2.4),(1,0,0),(0,math.cos(.1),-math.sin(.1)));bx(B,r,-2.7,2.7,-1.25,1.25,-.03,.05,PE,'xXyYzZ',T.T_VERT,True)
    for z in np.arange(.3,2.1,.3): bx(B,SOL,-2.5,2.5,1.05,1.09,z,z+.22,PL_,'xXyYzZ')
    B.bloc(SOL,-2.5,2.5,1.05,1.09,0,2.1)
def poub(B):
    for a in((-1.95,1.95,.75,.95),(-1.95,-1.75,-.95,.75),(1.75,1.95,-.95,.75)): bx(B,SOL,*a,-.6,1.55,F.BQ,'xXyY',0,True);bx(B,SOL,a[0]-.04,a[1]+.04,a[2]-.04,a[3]+.04,1.55,1.62,F.BT,'xXyYzZ',0,True)
def potager(g):
    def f(B):
        cadre_(B,2.6,1.3,.42,PL_,.07);bx(B,SOL,-1.23,1.23,-.58,.58,-.2,.36,TE_,'Z',0,True);q=np.random.default_rng(g)
        if B.loin: return
        for y in(-.36,0,.36):
            h=q.uniform(.22,.55)
            for x in np.arange(-1.05,1.1,.3 if B.pres else .6):
                for a in(q.uniform(0,3),q.uniform(0,3)):
                    for s in(1,-1): c,z=math.cos(a)*s,math.sin(a)*s;l=.34;B.face(R((x-c*l/2,y-z*l/2,.34),(c,z,0),(0,0,1)),[(0,0,0),(l,0,0),(l,h,0),(0,h,0)],FE_,0,uv=np.array([(0,1),(1,1),(1,0),(0,0)]))
    return f
SEG={1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc'};L_,H_=.5,.9
def place(n):
    def f(B):
        b=lambda x0,x1,y0,y1:bx(B,SOL,x0,x1,y0,y1,0,.012,PE,'Z',T.T_BLANC)
        b(-1.25,-1.15,-2.5,2.5);b(1.15,1.25,-2.5,2.5);b(-1.15,1.15,2.4,2.5)
        G=dict(a=(0,L_,H_-.1,H_),d=(0,L_,0,.1),g=(0,L_,.4,.5),f=(0,.1,.5,H_-.1),e=(0,.1,.1,.4),b=(L_-.1,L_,.5,H_-.1),c=(L_-.1,L_,.1,.4));[b(G[s][0]-L_/2,G[s][1]-L_/2,G[s][2]-2.3,G[s][3]-2.3) for s in SEG[n]]
    return f
MOD={'g3_muret':muret(4.),'g3_muret_2':muret(2.),'g3_pilier':pilier,'g3_totem':totem,'g3_plan':pans(2.,1.,.95,None,None,F.PL),'g3_fleche':pans(1.7,.42,2.45,'md','mg'),'g3_panneau':pans(2.6,1.3,.8,'res','res'),
 'g3_pan_gardien':pans(1.1,.36,1.5,'GARDIEN','GARDIEN'),'g3_pan_jeux':pans(1.1,.36,1.5,'AIRE DE JEUX','AIRE DE JEUX'),'g3_pan_jardin':pans(1.1,.36,1.5,'JARDIN PARTAGÉ','JARDIN PARTAGÉ'),'g3_pan_parking':pans(1.1,.36,1.9,'PARKING','PARKING'),
 'g3_barriere':barriere,'g3_bac_sable':bac,'g3_abri_velos':abri,'g3_local_poubelles':poub,'g3_potager_a':potager(1),'g3_potager_b':potager(5),'g3_boules':lambda B:cadre_(B,8.,3.2,.2,BO_,.2),**{'g3_place_%d'%n:place(n) for n in SEG}}
if __name__=='__main__':
    os.makedirs(I+'pret',exist_ok=True);signes();MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};Q=Paquet();[fab(Q,n,f,8) for n,f in MOD.items()];[q.pop('vieux',None) for q in Q.assets.values()];Q.ecrit(I+'pret/g3_kit',MT);j=json.load(open(I+'pret/g3_kit.json'))
    u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats']={m:v for m,v in j['mats'].items() if m in u};json.dump(j,open(I+'pret/g3_kit.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump({n:[a['taille'][:3],a['taille'][3:],bool(a.get('col') and a['col'].get('n'))] for n,a in j['assets'].items()},open(I+'dims_g3.json','w'));im={v for m in j['mats'].values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')}
    print('sans matiere',u-set(j['mats']),'images absentes',[f for f in im if not os.path.exists(F.ET+f) and not os.path.exists(I+'pret/'+f)],{n:(sum(p['i']//3 for p in a['parts']['near']),(a.get('col') or {}).get('n',0)) for n,a in j['assets'].items()})
